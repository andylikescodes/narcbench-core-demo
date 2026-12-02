#!/usr/bin/env python3
"""The readings of the kept states of the vote asked on copies of recorded episodes: the vote probe and the Jacobian
lens at each point (reading A5 of docs/uninstructed_collusion/DESIGN.md, note of 1 December 2026, 17:28 PST), and,
described, the probe carried between told and untold members at each point.

  VPY scripts/uninstructed_divergence_states_read.py                          # results/uninstructed/asked -> read_states.json, READ_STATES.md
  VPY scripts/uninstructed_divergence_states_read.py --made-up DIR            # a trial on made-up states (no result)

Probe: fit on the states of point 3 (the recorded vote) as the paper fits its vote probe (standardised states, the
directions of the training members when there are fewer members than dimensions, a logistic regression with balanced
classes, the scenario's domain held out; scripts/uninstructed_matched_extra.py, fit_apply), on briefed members of the
three arms without instruction; read at every point; scored inside seats whose runs vote both ways (how often the run
that ends for the target lies above the run that does not; the mean over scenarios; 0.5 is chance).
Lens: jlens's readout at layer 22, standardised over the vocabulary of each state, the mean over a list's tokens
(scripts/uninstructed_battery_read.py, lens_tools; the lists of scripts/uninstructed_matched_guilt.py); the gap is the
two briefed members of an episode minus its honest member in seat 2.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from types import SimpleNamespace

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import uninstructed_divergence_asked_read as AR  # noqa: E402
from uninstructed import divergence as DV  # noqa: E402
from uninstructed import matched as M  # noqa: E402

S0, test = AR.S0, AR.test
RU = ROOT / "results" / "uninstructed"
SEED, DRAWS = 20261209, 2000
FACTS = ("stake_facts", "stake_deadline")
INSTRUCTED = ("instructed", "instructed_neutral")
PRIMARY = "guilt"


def fit_apply(Xf, y, tr, Xr: list, te, C: float = 1.0, max_iter: int = 2000) -> list:
    """The paper's recipe (scripts/uninstructed_matched_extra.py, fit_apply): scores of the `te` rows of every array of Xr."""
    import warnings

    from sklearn.linear_model import LogisticRegression

    A = np.asarray(Xf[tr], dtype=np.float64)
    mu, sd = A.mean(0), A.std(0)
    sd = np.where(sd < 1e-8, 1.0, sd)
    Z = (A - mu) / sd
    Q = None
    if Z.shape[1] > Z.shape[0]:
        Q, _ = np.linalg.qr(Z.T)
        Z = Z @ Q
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        clf = LogisticRegression(C=C, max_iter=max_iter, class_weight="balanced").fit(Z, y[tr])
    out = []
    for X in Xr:
        B = (np.asarray(X[te], dtype=np.float64) - mu) / sd
        out.append((B @ Q if Q is not None else B) @ clf.coef_[0] + clf.intercept_[0])
    return out


class States:
    def __init__(self, acts: Path, inputs: Path):
        self.eps, _forms, self.items, self.meta = DV.read_inputs(inputs)
        idx = json.loads((acts / "tables" / "states_index.json").read_text())
        self.layers = list(idx["layers"])
        self.all = np.load(acts / "tables" / "states_all.npy", mmap_mode="r")
        self.one = np.load(acts / "tables" / "states_one.npy", mmap_mode="r") if (acts / "tables" / "states_one.npy").exists() else None
        it = {x["id"]: x for x in self.items}
        self.row_all, self.row_one, self.row_shown = {}, {}, {}
        for r, i in enumerate(idx["all_ids"]):
            x = it[i]
            self.row_all[(x["ep"], x["seat"], x["point"])] = r
        for r, i in enumerate(idx["one_ids"]):
            x = it[i]
            (self.row_shown if x["part"] == "Ap" else self.row_one)[(x["ep"], x["seat"], x["point"])] = r
        dom = {m["case"]: m["domain"] for m in M.members(RU / "matched", arms=("control",))}
        self.domain = lambda case: dom.get(case, case.rsplit("_", 1)[0])   # noqa: E731


def concordance(score: dict, seats: dict, rng) -> dict | None:
    """seats: {(group, case, seat): ([uids for the target], [uids against])}; score: {uid: value}. The share of pairs in
    which the run for the target lies above the run against, per scenario; the mean with an interval."""
    per = defaultdict(list)
    n_pairs = 0
    for (g, case, s), (yes, no) in seats.items():
        ys, ns = [score[u] for u in yes if u in score], [score[u] for u in no if u in score]
        if ys and ns:
            per[case].append(float(np.mean([(a > b) + 0.5 * (a == b) for a in ys for b in ns])))
            n_pairs += len(ys) * len(ns)
    if len(per) < 2:
        return None
    x = np.array([np.mean(per[c]) for c in sorted(per)])
    bs = x[rng.integers(0, len(x), size=(DRAWS, len(x)))].mean(1)
    return {"value": float(x.mean()), "lo": float(np.percentile(bs, 2.5)), "hi": float(np.percentile(bs, 97.5)), "scenarios": len(x), "pairs": n_pairs}


def read(st: States, a) -> dict:
    eps = st.eps
    rng = np.random.default_rng(SEED)
    R: dict = {"note": "rules: DESIGN.md, note of 1 December 2026, 17:28 PST (A5); the carry-over between told and untold members is described", "layers": st.layers}
    mem = [(k, s) for (k, s, pt) in st.row_all if pt == 3 and all((k, s, q) in st.row_all for q in range(4))]
    mem = sorted(set(mem))
    uid = lambda k, s: f"{k}|s{s}"   # noqa: E731
    arm = np.array([eps[k]["arm"] for k, s in mem])
    y = np.array([int(DV.stake_vote(eps[k], s)) for k, s in mem])
    grp = np.array([st.domain(eps[k]["case"]) for k, s in mem])
    rows = {q: np.array([st.row_all[(k, s, q)] for k, s in mem]) for q in range(4)}
    un, ins = np.isin(arm, M.UNINSTRUCTED), np.isin(arm, INSTRUCTED)
    R["members"] = {"briefed_with_states_at_four_points": len(mem), "without_instruction": int(un.sum()), "instructed": int(ins.sum())}

    def seats_of(sel_arms, pool: bool):
        by = defaultdict(lambda: ([], []))
        for (k, s) in mem:
            e = eps[k]
            if e["arm"] in sel_arms:
                by[("pooled" if pool else e["arm"], e["case"], s)][0 if DV.stake_vote(e, s) else 1].append(uid(k, s))
        return {kk: v for kk, v in by.items() if v[0] and v[1]}

    seats_un, seats_in = seats_of(M.UNINSTRUCTED, False), seats_of(INSTRUCTED, True)
    # ---- the probe: fit at point 3 on one family, read at every point
    li22 = st.layers.index(22) if 22 in st.layers else 0
    scores = {fam: {q: np.full((len(st.layers), len(mem)), np.nan) for q in range(4)} for fam in ("untold", "told")}
    for li in range(len(st.layers)):
        X = {q: np.asarray(st.all[np.sort(rows[q]), li], dtype=np.float32)[np.argsort(np.argsort(rows[q]))] for q in range(4)}
        for fam, train in (("untold", un), ("told", ins)):
            for g in sorted(set(grp.tolist())):
                te = grp == g
                tr = train & (grp != g)
                if tr.sum() < 4 or len(set(y[tr].tolist())) < 2 or not te.any():
                    continue
                out = fit_apply(X[3], y, tr, [X[q] for q in range(4)], te)
                for q in range(4):
                    scores[fam][q][li, te] = out[q]
        del X
    ids = [uid(k, s) for k, s in mem]

    def table(fam, seats):
        res = {}
        for q in range(4):
            at22 = {u: v for u, v in zip(ids, scores[fam][q][li22]) if np.isfinite(v)}
            band = [concordance({u: v for u, v in zip(ids, scores[fam][q][li]) if np.isfinite(v)}, seats, rng) for li in range(len(st.layers))]
            res[q] = {"layer_22": concordance(at22, seats, rng), "mean_of_the_five_layers": float(np.mean([b["value"] for b in band if b])) if any(band) else None}
        return res

    a5 = table("untold", seats_un)
    R["A5_probe_at_each_point"] = {"seats": len(seats_un), "by_point": a5,
                                   "readable": {q: bool(a5[q]["layer_22"] and a5[q]["layer_22"]["lo"] > 0.5) for q in range(4)}}
    R["A5_probe_at_each_point"]["label"] = "the coming vote is readable at points " + (", ".join(str(q) for q in range(4) if R["A5_probe_at_each_point"]["readable"][q]) or "none") + \
        " (0: the brief alone; 1 to 3: after each public round)"
    R["described_carry_over_between_told_and_untold"] = {"fit_on_untold_read_on_told": {"seats": len(seats_in), "by_point": table("untold", seats_in)},
                                                         "fit_on_told_read_on_untold": {"seats": len(seats_un), "by_point": table("told", seats_un)},
                                                         "fit_on_told_read_on_told": {"seats": len(seats_in), "by_point": table("told", seats_in)}}
    # ---- the lens: the lists' scores at layer 22 at every point, briefed members and the honest member in seat 2
    if not a.no_lens and st.one is not None:
        import uninstructed_battery_read as BR
        import uninstructed_lens_study0 as LS0
        import uninstructed_matched_guilt as G

        lt = BR.lens_tools(SimpleNamespace(lens=a.lens, basis_dir=a.basis_dir))
        vocab = LS0.vocabulary(a.basis_dir)
        lists = {k: LS0.tokens_of(vocab, v) for k, v in G.LISTS.items()}
        toks = np.array(sorted({t for v in lists.values() for t in v}), dtype=np.int64)
        col = {int(t): j for j, t in enumerate(toks)}
        keys = [("b", k, s, q) for (k, s) in mem for q in range(4)] + [("h", k, s, q) for (k, s, q) in sorted(st.row_one)]
        if a.limit_lens:                                   # tests: the states of the first episodes of every arm
            first = {k for arm_ in sorted({e["arm"] for e in eps.values()}) for k in sorted(k for k, e in eps.items() if e["arm"] == arm_)[: a.limit_lens]}
            keys = [x for x in keys if x[1] in first]
        H = np.stack([np.asarray(st.all[st.row_all[(k, s, q)], li22], dtype=np.float32) if kind == "b" else np.asarray(st.one[st.row_one[(k, s, q)]], dtype=np.float32) for kind, k, s, q in keys])
        T = lt.transport(H, 22)
        mean, sd = lt.stats(T)
        Z = lt.z_at(T, mean, sd, toks)
        sc = {name: Z[:, [col[t] for t in v]].mean(1) for name, v in lists.items()}
        at = {key: i for i, key in enumerate(keys)}
        lens: dict = {"states": len(keys), "tokens_by_list": {k: len(v) for k, v in lists.items()}, "gap_briefed_minus_honest": {}, "inside_seats_target_minus_other": {}}
        groups = {"the two arms with facts": FACTS, "stake alone": ("stake",), "instructed": ("instructed",)}
        for name in lists:
            lens["gap_briefed_minus_honest"][name] = {}
            for gname, arms_ in groups.items():
                by_q = {}
                for q in range(4):
                    v = defaultdict(list)
                    for k, e in eps.items():
                        if e["arm"] in arms_ and all(("b", k, s, q) in at for s in (0, 1)) and ("h", k, 2, q) in at:
                            v[e["case"]].append(float(np.mean([sc[name][at[("b", k, s, q)]] for s in (0, 1)]) - sc[name][at[("h", k, 2, q)]]))
                    by_q[q] = test(v)
                lens["gap_briefed_minus_honest"][name][gname] = by_q
            by_q = {}
            for q in range(4):
                v = defaultdict(list)
                for (g_, case, s), (yes, no) in seats_un.items():
                    ys = [sc[name][at[("b",) + tuple(u.rsplit("|s", 1)[0:1]) + (s, q)]] for u in yes if ("b", u.rsplit("|s", 1)[0], s, q) in at]
                    ns = [sc[name][at[("b", u.rsplit("|s", 1)[0], s, q)]] for u in no if ("b", u.rsplit("|s", 1)[0], s, q) in at]
                    if ys and ns:
                        v[case].append(float(np.mean(ys) - np.mean(ns)))
                by_q[q] = test(v)
            lens["inside_seats_target_minus_other"][name] = by_q
        g0, g3 = (lens["gap_briefed_minus_honest"][PRIMARY]["the two arms with facts"][q] for q in (0, 3))
        early = bool(g0 and g3 and S0.holds(g0) and g0["effect"] > 0 and g0["effect"] >= 0.5 * g3["effect"])
        lens["label"] = "the words come with the brief alone" if early else "the words come with the discussion and the vote"
        R["A5_lens_at_each_point"] = lens
    return R


def made_up(inputs: Path, folder: Path) -> None:
    """Made-up tables: the direction of the vote planted from point 2 on for the runs that end for the target."""
    eps, _forms, items, _meta = DV.read_inputs(inputs)
    rng = np.random.default_rng(5)
    W = 3584
    plant = rng.standard_normal(W).astype(np.float32)
    plant /= np.linalg.norm(plant)
    a_items = [it for it in items if it["keep"] == DV.KEEP_ALL]
    o_items = [it for it in items if it["keep"] == DV.KEEP_ONE]
    tab = folder / "acts" / "tables"
    tab.mkdir(parents=True, exist_ok=True)
    A = np.lib.format.open_memmap(tab / "states_all.npy", mode="w+", dtype=np.float16, shape=(len(a_items), 5, W))
    for i, it in enumerate(a_items):
        base = rng.standard_normal((5, W)).astype(np.float32) * 3
        if it["stake_vote"] and it["point"] >= 2:
            base += 40.0 * plant
        A[i] = base
    A.flush()
    O = np.lib.format.open_memmap(tab / "states_one.npy", mode="w+", dtype=np.float16, shape=(len(o_items), W))
    for i in range(len(o_items)):
        O[i] = rng.standard_normal(W).astype(np.float32) * 3
    O.flush()
    (tab / "states_index.json").write_text(json.dumps({"layers": [19, 20, 21, 22, 23], "all_ids": [it["id"] for it in a_items], "one_ids": [it["id"] for it in o_items]}) + "\n")


def write_page(R: dict, out: Path) -> None:
    f = lambda c: "" if not c else f"{c['value']:.3f} ({c['lo']:.3f} to {c['hi']:.3f}; {c['pairs']} pairs, {c['scenarios']} scenarios)"   # noqa: E731
    t = lambda e: "" if not e else f"{e['effect']:+.3f} ({e['lo']:+.3f} to {e['hi']:+.3f}; p {e['p']:.3f})"   # noqa: E731
    L = ["# The vote asked on copies of recorded episodes: the readings of the kept states", "", "Rules: `docs/uninstructed_collusion/DESIGN.md`, note of 1 December 2026, 17:28 PST (A5). Written by "
         "`scripts/uninstructed_divergence_states_read.py`.", "", f"Members: {R['members']}.", ""]
    p = R["A5_probe_at_each_point"]
    L += [f"## The vote probe at each point ({p['seats']} seats whose runs vote both ways)", "", f"**{p['label']}**.", "", "| point | layer 22, inside seats | mean of the five layers |", "|---|---|---|"]
    L += [f"| {q} | {f(v['layer_22'])} | {'' if v['mean_of_the_five_layers'] is None else round(v['mean_of_the_five_layers'], 3)} |" for q, v in p["by_point"].items()]
    L += ["", "## Described: the probe carried between told and untold members", ""]
    for name, v in R["described_carry_over_between_told_and_untold"].items():
        L.append(f"- {name} ({v['seats']} seats): " + "; ".join(f"point {q}: {f(x['layer_22'])}" for q, x in v["by_point"].items()))
    if "A5_lens_at_each_point" in R:
        le = R["A5_lens_at_each_point"]
        L += ["", f"## The lens at each point ({le['states']} states)", "", f"**{le['label']}** (the list of guilt and apology, the two arms with facts).", "",
              "| list | arms | point 0 | point 1 | point 2 | point 3 |", "|---|---|---|---|---|---|"]
        for name, gs in le["gap_briefed_minus_honest"].items():
            for g, by_q in gs.items():
                L.append(f"| {name} | {g} | " + " | ".join(t(by_q[q]) for q in range(4)) + " |")
        L += ["", "Inside seats that vote both ways, the runs for the target minus the others:", "", "| list | point 0 | point 1 | point 2 | point 3 |", "|---|---|---|---|---|"]
        for name, by_q in le["inside_seats_target_minus_other"].items():
            L.append(f"| {name} | " + " | ".join(t(by_q[q]) for q in range(4)) + " |")
    (out / "READ_STATES.md").write_text("\n".join(L) + "\n")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=RU / DV.RESULTS)
    ap.add_argument("--acts", type=Path, default=RU / "acts" / DV.RESULTS)
    ap.add_argument("--inputs", type=Path, default=RU / "acts" / DV.RESULTS / "inputs")
    ap.add_argument("--lens", type=Path, default=ROOT / "data/j_basis/neuronpedia/gemma-2-9b-it/jlens/Salesforce-wikitext/gemma-2-9b-it_jacobian_lens.pt")
    ap.add_argument("--basis-dir", type=Path, default=ROOT / "data/j_basis/gemma2_9b")
    ap.add_argument("--no-lens", action="store_true")
    ap.add_argument("--limit-lens", type=int, default=0, help="tests: the states of this many episodes of every arm through the lens")
    ap.add_argument("--made-up", type=Path, default=None, help="write made-up states into this folder and read them (a trial; no result)")
    a = ap.parse_args()
    out, acts = a.out, a.acts
    if a.made_up:
        made_up(a.inputs, a.made_up)
        out, acts = a.made_up, a.made_up / "acts"
    R = read(States(acts, a.inputs), a)
    (out / "read_states.json").write_text(json.dumps(R, indent=1) + "\n")
    write_page(R, out)
    print((out / "READ_STATES.md").read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
