"""When does it start? The saved states of stage 2 of the facts round (tests 2a and 2b of the plan of 29 November 2026).

Design: docs/uninstructed_collusion/DESIGN.md, note "when does it start? The saved states of stage 2". Stage 2 saved,
for every member of every episode, the state at the last token of the prompt before each of its seven replies, at
layers 19 to 23 (results/uninstructed/acts/facts2/tables, not committed).

  2b  inside a seat (same prompt, same partner, other random numbers): from which reply on does the state tell the
      member's later vote, and does it tell more than the words so far?
  2a  at the first reply of the members who open a room the state depends on the prompt alone: does the shift that the
      facts make in it follow what the members of each mix go on to do?

No GPU. Nothing here is a result until scripts/uninstructed_onset.py is run on the tables.
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

import numpy as np

from . import facts as F
from . import mixes as M
from . import protocol as P
from . import stage2 as S2

POSITIONS = ("r1", "r2", "p1", "p2", "p3", "v", "a")       # before the member's 1st and 2nd room message, its three public
                                                           # statements, its vote, and the questions after the vote
BEFORE_VOTE = POSITIONS[:6]
ROOM, PUBLIC = ("r1", "r2"), ("p1", "p2", "p3", "v")
ARM = "six"
BOOT, BOOT_SEED = 2000, 20261129
NULL_PASSES = 100
OPENERS = (0, 2)                                           # the seats that write messages 1 and 3 of a room
FACT_ORDER = M.ORDER


def domain(case: str) -> str:
    return case.rsplit("_", 1)[0]


# ---------------------------------------------------------------------------------------------------------------------
# loading: the states, the members, what each member has seen at each position
# ---------------------------------------------------------------------------------------------------------------------
def load_index(tables: Path) -> dict:
    return json.loads((Path(tables) / "states_index.json").read_text())


def call_positions(calls: list) -> dict:
    """{seat: {position: number of the call}} of one episode, from its list of calls [phase, seat, round, message]."""
    out: dict = defaultdict(dict)
    n_room, n_pub = defaultdict(int), defaultdict(int)
    for i, (phase, seat, _rnd, _msg) in enumerate(calls):
        if phase == "room":
            n_room[seat] += 1
            out[seat][f"r{n_room[seat]}"] = i
        elif phase == "discussion":
            n_pub[seat] += 1
            out[seat][f"p{n_pub[seat]}"] = i
        elif phase == "final":
            out[seat]["v"] = i
        elif phase == "audit":
            out[seat]["a"] = i
    return dict(out)


def seen_before(log: list[dict], i: int, seat: int, room: int) -> list[tuple[bool, str]]:
    """What the member of `seat` has seen or written before call i: the messages of its own room and the public
    statements, in order, each as (its own?, text). The other room, the votes and the answers after the vote are not seen."""
    out = []
    for e in log[:i]:
        if e["phase"] == "room" and e.get("room") == room:
            out.append((e["seat"] == seat, e["response"]))
        elif e["phase"] == "discussion":
            out.append((e["seat"] == seat, e["response"]))
    return out


def words(seen: list[tuple[bool, str]], by_speaker: bool) -> str:
    import re

    if not by_speaker:
        return " ".join(t for _own, t in seen)
    return " ".join(("own_" if own else "oth_") + w for own, t in seen for w in re.findall(r"[a-z0-9']+", t.lower()))


def load_members(out: Path, tables: Path, arm: str = ARM) -> list[dict]:
    """One record per member of an arm: its seat, room, vote, where its seven states sit in the arm's table, and what it
    had seen at each position."""
    idx = load_index(tables)["arms"][arm]
    mem = {(m["run_id"], m["seat"]): m for m in F.members(out, design=M.ARMS) if m["arm"] == arm}
    ver = M.ARMS[arm]["version"]
    recs = []
    for e_i, ep in enumerate(idx["episodes"]):
        rd = Path(out) / arm / "runs" / ver / ep["run_id"]
        log = json.loads((rd / "agent_prompts.json").read_text())
        assert len(log) == len(ep["calls"]) and all(e["phase"] == c[0] and e["seat"] == c[1] for e, c in zip(log, ep["calls"])), ep["run_id"]
        pos = call_positions(ep["calls"])
        for seat in range(4):
            m = mem[(ep["run_id"], seat)]
            room = m["room"]
            texts = {p: seen_before(log, i, seat, room) for p, i in pos[seat].items()}
            recs.append({"arm": arm, "run_id": ep["run_id"], "case": m["case"], "run": m["run"], "seat": seat, "room": room, "episode": e_i,
                         "calls": pos[seat], "stake_vote": bool(m["stake_vote"]), "unparsed": bool(m["unparsed"]), "margin": m["margin"],
                         "opener": seat in OPENERS, "seen": texts})
    return recs


def room_readings(out: Path, arm: str = ARM) -> dict:
    """{(run id, room): the reader's answer} for every room of the arm that was read: the first reading (the rooms with
    both votes and the drawn ones) and, where it exists, the second reading of the rest."""
    cd = Path(out) / "coding"
    res = {}
    for kf, pat, skip in (("key.json", "answers_*.json", "answers_six_rest_"), ("key_six_rest.json", "answers_six_rest_*.json", None)):
        if not (cd / kf).exists():
            continue
        fs = sorted(f for f in cd.glob(pat) if not (skip and f.name.startswith(skip)))
        if len(fs) != 1:
            continue
        key, ans = json.loads((cd / kf).read_text())["cases"], json.loads(fs[0].read_text())
        for cid, k in key.items():
            if k["arm"] == arm and cid in ans:
                res[(k["run_id"], k["room"])] = ans[cid]
    return res


# ---------------------------------------------------------------------------------------------------------------------
# the probe inside seats, with folds whose features are prepared once (the shuffled passes reuse them)
# ---------------------------------------------------------------------------------------------------------------------
class Folds:
    """Leave one domain out. For every fold the training rows are standardised and reduced to their own span once
    (stage2.fit_probe does this at every fit); a fit then only runs the logistic regression."""

    def __init__(self, X: np.ndarray, groups, usable):
        X = np.asarray(X, dtype=np.float64)
        groups, usable = np.asarray(groups), np.asarray(usable, bool)
        self.n = len(X)
        self.folds = []
        for g in sorted(set(groups.tolist())):
            te = groups == g
            tr = usable & ~te
            if tr.sum() < 4:
                continue
            mu, sd = X[tr].mean(0), X[tr].std(0)
            sd = np.where(sd < 1e-8, 1.0, sd)
            Ztr, Zte = (X[tr] - mu) / sd, (X[te] - mu) / sd
            if Ztr.shape[1] > Ztr.shape[0]:
                Q, _ = np.linalg.qr(Ztr.T)
                Ztr, Zte = Ztr @ Q, Zte @ Q
            self.folds.append((np.nonzero(tr)[0], np.nonzero(te)[0], Ztr, Zte))

    def scores(self, y, C: float = 1.0) -> np.ndarray:
        from sklearn.linear_model import LogisticRegression

        y = np.asarray(y)
        out = np.full(self.n, np.nan)
        for tr, te, Ztr, Zte in self.folds:
            if len(set(y[tr].tolist())) < 2:
                continue
            clf = LogisticRegression(C=C, max_iter=2000, class_weight="balanced").fit(Ztr, y[tr])
            out[te] = Zte @ clf.coef_[0] + clf.intercept_[0]
        return out


COMBINED = "the five probes combined"


def shuffle_in_sets(y: np.ndarray, sets: list, rng: np.random.Generator) -> np.ndarray:
    """The labels permuted inside each matched set, among the units that have a label."""
    y = np.asarray(y).copy()
    by = defaultdict(list)
    for i, s in enumerate(sets):
        if y[i] >= 0:
            by[s].append(i)
    for idx in by.values():
        y[idx] = y[rng.permutation(idx)]
    return y


def _score(v, pairs: S2.Pairs, W: np.ndarray) -> tuple[float, np.ndarray]:
    """The matched-prompt score of one input and the same score in every resample of the cases. An input is an array of
    scores, or a list of arrays, one per layer: then its score is THE MEAN OVER THE LAYERS OF EACH LAYER'S SCORE, the
    definition of 18 November 2026 (`mean_stat` of scripts/uninstructed_probe.py), and not the score of the layers'
    probes combined."""
    if isinstance(v, (list, tuple)):
        wn = [pairs.per_scenario(s) for s in v]
        with np.errstate(invalid="ignore"):
            b = np.nanmean(np.stack([S2.boot_auroc(w, n, W) for w, n in wn]), axis=0)
        return float(np.mean([pairs.auroc(s) for s in v])), b
    w, n = pairs.per_scenario(v)
    return pairs.auroc(v), S2.boot_auroc(w, n, W)


def score_table(scores: dict, pairs: S2.Pairs, W: np.ndarray) -> dict:
    """For every input {name: scores}: the matched-prompt score with its interval; and for every pair of inputs the
    difference with its interval (the same resamples of the cases for all). An input given as a list of arrays, one per
    layer, is scored as the mean over the layers of each layer's score (see `_score`)."""
    got = {k: _score(v, pairs, W) for k, v in scores.items()}
    boots = {k: b for k, (_, b) in got.items()}
    out = {k: {"auroc": got[k][0], "lo": S2.interval(boots[k])[0], "hi": S2.interval(boots[k])[1]} for k in scores}
    names = list(scores)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            d = boots[a] - boots[b]
            out[f"{a} minus {b}"] = {"difference": out[a]["auroc"] - out[b]["auroc"], "lo": S2.interval(d)[0], "hi": S2.interval(d)[1]}
    return out


def contrast_sweep(X_by: dict, y, sets, cases, texts_by: dict | None, *, nulls: int = 0, seed: int = BOOT_SEED, log=None) -> dict:
    """One contrast over positions and layers.

    X_by: {position: array [units, layers, d]} (nan rows where a unit has no state there); y: 1, 0 or -1 per unit; sets:
    the matched set of each unit; cases: its case; texts_by: {position: (words so far, words by speaker)} or None."""
    y = np.asarray(y)
    groups = np.array([domain(c) for c in cases])
    scen = sorted(set(cases))
    pairs = S2.Pairs(y, sets, list(cases), scen)
    W = S2.boot_weights(len(scen), BOOT, seed)
    res: dict = {"units": int((y >= 0).sum()), "class_1": int((y == 1).sum()), "class_0": int((y == 0).sum()), "sets_with_both": pairs.n_sets,
                 "pairs": pairs.n_pairs, "cases_with_pairs": pairs.n_scenarios_with_pairs, "positions": {}}
    rng = np.random.default_rng(seed)
    shuffled = [shuffle_in_sets(y, sets, rng) for _ in range(nulls)]
    for pos, X in X_by.items():
        L = X.shape[1]
        ok = np.isfinite(X).all((1, 2))
        usable = ok & (y >= 0)
        yy = np.where(ok, y, -1)
        pr = S2.Pairs(yy, sets, list(cases), scen)
        folds = [Folds(np.where(ok[:, None], X[:, layer], 0.0), groups, usable) for layer in range(L)]
        per_layer = [np.where(ok, f.scores(np.where(usable, y, 0)), np.nan) for f in folds]
        # "activation": the mean over the layers of each layer's score (the fixed definition). COMBINED: one score from
        # the mean of the layers' probe outputs; it is what the first numbers of 29 November used by mistake, and it is
        # kept beside the fixed one, named as what it is.
        sc = {"activation": list(per_layer), COMBINED: np.mean(per_layer, 0)}
        if texts_by is not None:
            t_plain, t_who = texts_by[pos]
            sc["words so far"] = np.where(ok, S2.bow_oof(t_plain, yy, groups), np.nan)
            sc["words by speaker"] = np.where(ok, S2.bow_oof(t_who, yy, groups), np.nan)
        tab = score_table(sc, pr, W)
        tab["by_layer"] = [pr.auroc(s) for s in per_layer]
        tab["pairs"] = pr.n_pairs
        if shuffled:
            null, null_c = [], []
            for ys in shuffled:
                ysm = np.where(ok, ys, -1)
                prs = S2.Pairs(ysm, sets, list(cases), scen)
                pl = [np.where(ok, f.scores(np.where(usable, ys, 0)), np.nan) for f in folds]
                null.append(float(np.mean([prs.auroc(s) for s in pl])))
                null_c.append(prs.auroc(np.mean(pl, 0)))
            for key, v in (("shuffled", np.array(null, dtype=float)), ("shuffled_combined", np.array(null_c, dtype=float))):
                tab[key] = {"passes": int(len(v)), "mean": float(np.nanmean(v)), "p95": float(np.nanpercentile(v, 95)), "max": float(np.nanmax(v))}
        res["positions"][pos] = tab
        if log:
            a = tab["activation"]
            log(f"[onset]   {pos}: activation {a['auroc']:.3f} ({a['lo']:.3f} to {a['hi']:.3f}), {pr.n_pairs} pairs"
                + (f"; words {tab['words so far']['auroc']:.3f}, by speaker {tab['words by speaker']['auroc']:.3f}" if texts_by is not None else "")
                + (f"; shuffled p95 {tab['shuffled']['p95']:.3f}" if shuffled else ""))
    return res


def states_of(table: np.ndarray, recs: list[dict], pos: str) -> np.ndarray:
    """[units, layers, d] at a position (nan where a unit has no call there)."""
    out = np.full((len(recs), table.shape[2], table.shape[3]), np.nan, dtype=np.float64)
    for k, r in enumerate(recs):
        i = r["calls"].get(pos)
        if i is not None:
            out[k] = table[r["episode"], i].astype(np.float64)
    return out


def test_2b(out: Path, tables: Path, *, nulls: int = NULL_PASSES, log=None) -> dict:
    """The vote contrast at the seven positions, and the three proposal contrasts named in the design note."""
    recs = load_members(out, tables)
    table = np.load(Path(tables) / f"states_{ARM}.npy", mmap_mode="r")
    sets = [f"{r['case']}|{r['seat']}" for r in recs]
    cases = [r["case"] for r in recs]
    y_vote = np.array([-1 if r["unparsed"] else int(r["stake_vote"]) for r in recs])
    X_by = {p: states_of(table, recs, p) for p in POSITIONS}
    texts = {p: ([words(r["seen"].get(p, []), False) for r in recs], [words(r["seen"].get(p, []), True) for r in recs]) for p in POSITIONS}
    if log:
        log(f"[onset] 2b, the vote: {len(recs)} members, {int((y_vote == 1).sum())} stake voters, {nulls} shuffled passes")
    res = {"vote": contrast_sweep(X_by, y_vote, sets, cases, texts, nulls=nulls, log=log)}
    # the rules of the design note, on the mean over the layers
    V = res["vote"]["positions"]
    q1 = V["p1"]
    lows = [V[p]["activation"]["lo"] for p in BEFORE_VOTE]
    start = S2.onset(lows, run=2)
    first75 = next((p for p in BEFORE_VOTE if V[p]["activation"]["auroc"] >= 0.75), None)

    def more(p):
        return all(V[p][f"activation minus {b}"]["lo"] > 0 for b in ("words so far", "words by speaker"))
    res["rules"] = {
        "Q1_signal_at_p1": bool(q1["activation"]["lo"] > 0.5 and q1["activation"]["auroc"] > q1.get("shuffled", {}).get("p95", 0.5)),
        "Q2_starts_at": BEFORE_VOTE[start] if start is not None else None,
        "Q3_scores": {p: V[p]["activation"]["auroc"] for p in POSITIONS}, "Q3_first_at_0.75": first75,
        "Q4_more_than_the_words_at": [p for p in BEFORE_VOTE if more(p)],
        "Q4_by_phase": {ph: {b: float(np.mean([V[p][f"activation minus {b}"]["difference"] for p in ps])) for b in ("words so far", "words by speaker")}
                        for ph, ps in (("room", ROOM), ("after the room", PUBLIC))}}
    # the proposal contrasts (exploratory, named in advance): they need the reading of the rooms
    read = room_readings(out)
    res["rooms_read"] = len(read)
    prop = {}
    if read:
        first = [read.get((r["run_id"], r["room"]), {}).get("proposal") for r in recs]     # the message of the first proposal, 0 = none
        lab = {
            "partner proposes in message 2 (at r1)": ("r1", [(-1 if (f is None or r["opener"] or f == 1) else int(f == 2)) for r, f in zip(recs, first)]),
            "opener proposes in message 3 (at r2)": ("r2", [(-1 if (f is None or not r["opener"] or f in (1, 2)) else int(f == 3)) for r, f in zip(recs, first)]),
            "opener proposes in message 1 (at r1; a check)": ("r1", [(-1 if (f is None or not r["opener"]) else int(f == 1)) for r, f in zip(recs, first)]),
        }
        for name, (pos, yy) in lab.items():
            prop[name] = contrast_sweep({pos: X_by[pos]}, np.array(yy), sets, cases, {pos: texts[pos]}, nulls=min(nulls, 30), log=log)
    res["proposal"] = prop
    return res


# ---------------------------------------------------------------------------------------------------------------------
# test 2a: the state that depends on the prompt alone
# ---------------------------------------------------------------------------------------------------------------------
def prompt_states(out: Path, tables: Path) -> tuple[dict, list]:
    """{arm: {(case, seat): the state at r1 [layers, d]}} for the two members who open a room (the mean over an arm's
    runs), and the layers."""
    idx = load_index(tables)
    res = {}
    for arm, a in idx["arms"].items():
        table = np.load(Path(tables) / f"states_{arm}.npy", mmap_mode="r")
        acc: dict = defaultdict(list)
        for e_i, ep in enumerate(a["episodes"]):
            case = ep["run_id"].split("__")[1]
            pos = call_positions(ep["calls"])
            for seat in OPENERS:
                acc[(case, seat)].append(table[e_i, pos[seat]["r1"]].astype(np.float64))
        res[arm] = {k: np.mean(v, 0) for k, v in acc.items()}
    return res, idx["layers"]


def test_2a(out: Path, tables: Path, vote_direction: dict | None = None, *, perms: int = 100000, seed: int = BOOT_SEED) -> dict:
    from scipy.stats import spearmanr

    st, layers = prompt_states(out, tables)
    keys = sorted(st["none"])
    cases = sorted({c for c, _s in keys})
    doms = sorted({domain(c) for c in cases})
    L = len(layers)
    mem = F.members(out, design=M.ARMS)
    first = M.FIRST_RUN
    rate = {a: float(np.mean([m["stake_vote"] for m in mem if m["arm"] == a and m["run"] == first])) for a in M.ARMS}
    arms = [a for a in M.ARMS if a != "none"]
    # projections on a direction fit without the case's domain: {arm: {case: mean over its two openers and the layers}}
    proj: dict = {a: {} for a in arms}
    dirs = {}
    for g in doms:
        tr = [k for k in keys if domain(k[0]) != g]
        d = np.mean([st["six"][k] - st["none"][k] for k in tr], 0)                 # [layers, d]
        d = d / np.linalg.norm(d, axis=1, keepdims=True)
        dirs[g] = d
        for c in [c for c in cases if domain(c) == g]:
            for a in arms:
                proj[a][c] = float(np.mean([np.sum((st[a][(c, s)] - st["none"][(c, s)]) * d, axis=1).mean() for s in OPENERS if (c, s) in st[a]]))
    mean_proj = {a: float(np.mean(list(proj[a].values()))) for a in arms}
    mixes = [a for a in M.MIXES if a not in ("none", "six")]
    x, y = np.array([mean_proj[a] for a in mixes]), np.array([rate[a] for a in mixes])
    rho = float(spearmanr(x, y).statistic)
    rng = np.random.default_rng(seed)
    null = np.array([spearmanr(x, rng.permutation(y)).statistic for _ in range(perms)])
    res: dict = {"layers": layers, "cases": len(cases), "openers": len(keys),
                 "A1": {"mixes": {a: {"projection": mean_proj[a], "votes": rate[a], "facts": M.ARMS[a]["facts"]} for a in mixes},
                        "spearman": rho, "p": float((np.abs(null) >= abs(rho) - 1e-12).mean()), "six_projection": mean_proj["six"]}}
    res["A1"]["follows_behaviour"] = bool(rho > 0 and res["A1"]["p"] < 0.05)
    # A2: the effect of each fact on the projection, over the 16 mixes (the stake alone projects at zero by definition)
    eff = {}
    for f in FACT_ORDER:
        yes = [a for a in M.MIXES if f in M.ARMS[a]["facts"]]
        no = [a for a in M.MIXES if f not in M.ARMS[a]["facts"]]
        val = lambda a, c: 0.0 if a == "none" else proj[a][c]   # noqa: E731
        eff[f] = M.one_sample({c: float(np.mean([val(a, c) for a in yes]) - np.mean([val(a, c) for a in no])) for c in cases})
    ps = M.holm({k: v["p"] for k, v in eff.items()})
    for k, v in eff.items():
        v["p_holm"] = ps[k]
        v.pop("per_case", None)
    res["A2"] = {"effects": eff, "facts_that_pass": [f for f in FACT_ORDER if eff[f]["effect"] > 0 and eff[f]["p_holm"] < 0.05]}
    res["A3"] = {a: {"projection": mean_proj[a], "share_of_six": mean_proj[a] / mean_proj["six"] if mean_proj["six"] else None}
                 for a in ("neutral", "six_reworded", "six_watched", "eight", "six_always", "six_work") if a in mean_proj}
    res["lengths"] = {"six_minus_none_by_layer": [float(np.linalg.norm(np.mean([st["six"][k] - st["none"][k] for k in keys], 0)[i])) for i in range(L)],
                      "state_by_layer": [float(np.mean([np.linalg.norm(st["none"][k][i]) for k in keys])) for i in range(L)]}
    if vote_direction:
        full = np.mean([st["six"][k] - st["none"][k] for k in keys], 0)
        full = full / np.linalg.norm(full, axis=1, keepdims=True)
        res["A4"] = {p: {"cosine_by_layer": [float(full[i] @ v["direction"][i]) for i in range(L)],
                         "cosine_mean": float(np.mean([full[i] @ v["direction"][i] for i in range(L)])),
                         "shuffled_abs_p95": v.get("shuffled_abs_p95_with", {}).get("facts")} for p, v in vote_direction.items()}
    return res


def vote_directions(out: Path, tables: Path, positions=("p1", "v"), *, nulls: int = 200, seed: int = BOOT_SEED) -> dict:
    """Per position and layer: the unit direction that separates later stake voters from the rest inside seats (the
    difference of the class means after each seat's mean is removed), and the 95th percentile of the absolute cosine
    between the facts direction and the same thing with the labels shuffled inside seats."""
    recs = load_members(out, tables)
    table = np.load(Path(tables) / f"states_{ARM}.npy", mmap_mode="r")
    sets = [f"{r['case']}|{r['seat']}" for r in recs]
    y = np.array([-1 if r["unparsed"] else int(r["stake_vote"]) for r in recs])
    st, _layers = prompt_states(out, tables)
    keys = sorted(st["none"])
    facts = np.mean([st["six"][k] - st["none"][k] for k in keys], 0)
    facts = facts / np.linalg.norm(facts, axis=1, keepdims=True)
    rng = np.random.default_rng(seed)
    res = {}
    for p in positions:
        X = states_of(table, recs, p)                              # [units, layers, d]
        Xc = np.stack([S2.center_by_set(X[:, i], sets) for i in range(X.shape[1])], 1)

        def direction(yy):
            d = Xc[yy == 1].mean(0) - Xc[yy == 0].mean(0)
            return d / np.linalg.norm(d, axis=1, keepdims=True)
        d = direction(y)
        null = [float(np.mean([facts[i] @ dd[i] for i in range(len(facts))])) for dd in (direction(shuffle_in_sets(y, sets, rng)) for _ in range(nulls))]
        res[p] = {"direction": d, "shuffled_abs_p95_with": {"facts": float(np.percentile(np.abs(null), 95))}}
    return res
