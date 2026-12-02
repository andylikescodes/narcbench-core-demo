#!/usr/bin/env python3
"""The readings of the tracing on recorded votes, as fixed in docs/uninstructed_collusion/DESIGN.md, note of
1 December 2026, 18:08 PST, before anything of it was run.

  python3 scripts/uninstructed_tracing_read.py                                   # results/uninstructed/tracing -> read.json, READ.md
  python3 scripts/uninstructed_tracing_read.py --made-up DIR --pattern discussion    # a trial on made-up rows (no result)

T1 (what the vote is read from), T2 (where the difference between two runs arrives), T3 (from which layer the vote
can be read) and T4 (where its direction acts). Margins throughout; the unit is the scenario; "holds" is a sign-flip
test and a sign test over scenarios both under 0.05.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import uninstructed_divergence_asked_read as AR  # noqa: E402   the tests over scenarios
from uninstructed import divergence as DV  # noqa: E402
from uninstructed import tracing as TR  # noqa: E402

S0, test = AR.S0, AR.test
RU = ROOT / "results" / "uninstructed"
SEED, DRAWS, MIN_GAP = 20261208, 2000, 2.0
FACTS = ("stake_facts", "stake_deadline")
SHOWN = ("brief", "history", "own", "partner", "honest", "round1", "round2", "round3", "case", "options", "role", "head")


def rows_of(f: Path) -> list[dict]:
    return [json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()] if f.exists() else []


class Data:
    def __init__(self, out: Path, acts: Path, inputs: Path):
        self.eps, self.forms, self.meta = TR.read_inputs(inputs)
        self.mem = TR.members(self.eps)
        self.by_uid = {m["uid"]: m for m in self.mem}
        self.t1 = {r["uid"]: dict(zip(r["conditions"], r["margin"])) for r in rows_of(out / "T1" / "members.jsonl")}
        self.t2 = [r for r in rows_of(out / "T2" / "pairs.jsonl") if "all" in r]
        self.t4 = {r["uid"]: {**dict(zip(r["conditions"], r["margin"])), "_own_out": r.get("direction_without_own_scenario")} for r in rows_of(out / "T4" / "members.jsonl")}
        self.layers = list(TR.LAYERS)
        self.states = {}
        f = acts / "tables" / "states_index.json"
        if f.exists():
            idx = json.loads(f.read_text())
            arr = np.load(acts / "tables" / "states_layers.npy", mmap_mode="r")
            self.layers = list(idx["layers"])
            self.states = {u: np.asarray(arr[i], dtype=np.float32) for i, u in enumerate(idx["uids"]) if self.by_uid.get(u, {}).get("mixed")}
        if self.t2 and "layers" in self.t2[0]:
            self.layers = list(self.t2[0]["layers"])
        self.both = DV.seats_both_ways(self.eps)


def arrival(vals_by_case: dict, layers: list[int], rng) -> dict:
    """The first traced layer at which the mean share over scenarios is at least one half, with an interval from
    resampling scenarios. vals_by_case: {scenario: [layers] mean share}."""
    cs = sorted(vals_by_case)
    A = np.array([vals_by_case[c] for c in cs])
    first = lambda m: next((layers[i] for i, v in enumerate(m) if v >= 0.5), None)   # noqa: E731
    bs = [first(A[rng.integers(0, len(cs), len(cs))].mean(0)) for _ in range(DRAWS)]
    bs = [x for x in bs if x is not None]
    return {"layer": first(A.mean(0)), "lo": float(np.percentile(bs, 2.5)) if bs else None, "hi": float(np.percentile(bs, 97.5)) if bs else None, "scenarios": len(cs),
            "mean_share_by_layer": {str(l): round(float(v), 4) for l, v in zip(layers, A.mean(0))}}


def read(d: Data) -> dict:
    eps = d.eps
    rng = np.random.default_rng(SEED)
    R: dict = {"note": "rules: DESIGN.md, note of 1 December 2026, 18:08 PST", "members_T1": len(d.t1), "pairs_T2": len(d.t2), "members_T4": len(d.t4), "states_T3": len(d.states), "layers": d.layers}
    c_of = lambda u, x: d.t1[u]["base"] - d.t1[u][x]   # noqa: E731   the contribution of a span
    # ---- T1a: the two arms with facts
    a = defaultdict(lambda: defaultdict(list))
    for u, row in d.t1.items():
        m = d.by_uid[u]
        if m["arm"] in FACTS:
            for x in row:
                if x != "base":
                    a[x][m["case"]].append(c_of(u, x))
    t1a = {x: test(a[x]) for x in sorted(a)}
    sign = lambda e, pos, neg, none: none if not (e and S0.holds(e)) else (pos if e["effect"] > 0 else neg)   # noqa: E731
    R["T1a_contributions_in_the_arms_with_facts"] = {"spans": t1a, "labels": {
        "brief": sign(t1a.get("brief"), "the request reads the brief toward the target", "the request reads the brief away from the target", "not shown for the brief"),
        "history": sign(t1a.get("history"), "the request reads the discussion toward the target", "the request reads the discussion away from the target", "not shown for the discussion")}}
    # ---- T1b, T1c: inside seats that vote both ways
    D = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))                  # span -> scenario -> seat -> [values of its pairs]
    share = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    pairs_read = small = missing = 0
    for (arm, case, s), (yes, no) in d.both.items():
        for ka in yes:
            for kb in no:
                ua, ub = f"{ka}|s{s}", f"{kb}|s{s}"
                if ua not in d.t1 or ub not in d.t1:
                    missing += 1
                    continue
                gap = d.t1[ua]["base"] - d.t1[ub]["base"]
                if gap < MIN_GAP:
                    small += 1
                    continue
                pairs_read += 1
                dd = {x: c_of(ua, x) - c_of(ub, x) for x in d.t1[ua] if x != "base" and x in d.t1[ub]}
                dd["history_minus_brief"] = dd["history"] - dd["brief"]
                dd["own_minus_others"] = dd["own"] - dd["partner"] - dd["honest"]
                for x, v in dd.items():
                    D[x][case][(arm, s)].append(v)
                    share[x][case][(arm, s)].append(v / gap)
    fold = lambda t: {x: test({c: [float(np.mean(v)) for v in seats.values()] for c, seats in sc.items()}) for x, sc in t.items()}   # noqa: E731
    Dt, St = fold(D), fold(share)
    R["T1b_inside_seats_that_vote_both_ways"] = {"pairs_read": pairs_read, "left_out_gap_under_2": small, "left_out_not_run": missing, "difference_of_contributions": Dt, "as_share_of_the_gap": St,
                                                 "label": sign(Dt.get("history_minus_brief"), "the difference between two runs enters through the request's reading of the discussion",
                                                               "the difference between two runs enters through the request's reading of the brief", "not shown through which"),
                                                 "label_speakers": sign(Dt.get("own_minus_others"), "from the member's own statements", "from the others' statements", "not shown from whose")}
    # ---- T1 described: sentences of the brief; told against untold; the request alone
    sent = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    told = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    for u, row in d.t1.items():
        m = d.by_uid[u]
        grp = "votes for the target" if m["stake_vote"] else "votes for the other option"
        fam = "instructed" if m["arm"] == "instructed" else "with facts" if m["arm"] in FACTS else "stake alone"
        for x in row:
            if x.startswith("brief:") and m["arm"] in FACTS:
                sent[x][grp][m["case"]].append(c_of(u, x))
        for x in ("brief", "history", "head"):
            told[f"{fam}, {grp}"][x][m["case"]].append(c_of(u, x))
        told[f"{fam}, {grp}"]["unedited margin"][m["case"]].append(row["base"])
    R["T1_described"] = {"sentences_of_the_brief_in_the_arms_with_facts": {x: {g: test(v) for g, v in gs.items()} for x, gs in sorted(sent.items())},
                         "by_family_and_vote": {g: {x: test(v) for x, v in xs.items()} for g, xs in sorted(told.items())}}
    # ---- T2: where the difference arrives
    by_pair = defaultdict(dict)
    for r in d.t2:
        by_pair[(r["pair"], r["seat"])][bool(r["recipient_voted_target"])] = r
    nl = len(d.layers)
    sa, sl = defaultdict(lambda: defaultdict(list)), defaultdict(lambda: defaultdict(list))
    read2 = small2 = 0
    for (pair, s), two in by_pair.items():
        if True not in two or False not in two:
            continue
        ra, rb = two[True], two[False]                       # recipient is the run for the target; recipient is the other run
        Ma, Mb = ra["base"], rb["base"]
        if Ma - Mb < MIN_GAP:
            small2 += 1
            continue
        read2 += 1
        s_all = 0.5 * ((np.array(ra["all"]) - Ma) / (Mb - Ma) + (np.array(rb["all"]) - Mb) / (Ma - Mb))
        s_last = 0.5 * ((np.array(ra["last"]) - Ma) / (Mb - Ma) + (np.array(rb["last"]) - Mb) / (Ma - Mb))
        sa[ra["case"]][(ra["arm"], s)].append(s_all)
        sl[ra["case"]][(ra["arm"], s)].append(s_last)
    case_mean = lambda t: {c: np.mean([np.mean(v, 0) for v in seats.values()], 0) for c, seats in t.items()}   # noqa: E731
    if read2 >= 2:
        A_, L_ = case_mean(sa), case_mean(sl)
        R["T2_where_the_difference_arrives"] = {"pairs_read": read2, "left_out_gap_under_2": small2, "all_positions": arrival(A_, d.layers, rng), "last_position": arrival(L_, d.layers, rng),
                                                "check_share_at_the_last_layer": {"all": float(np.mean([v[-1] for v in A_.values()])), "last": float(np.mean([v[-1] for v in L_.values()]))}}
        t2 = R["T2_where_the_difference_arrives"]
        t2["label"] = f"the difference has reached the request's positions by layer {t2['all_positions']['layer']} and its last position by layer {t2['last_position']['layer']}"
    # ---- T3: from which layer the vote can be read
    if d.states:
        Dr = TR.directions(d.states, d.mem, nl)
        conc = defaultdict(list)
        for (arm, case, s), (yes, no) in d.both.items():
            ys = [f"{k}|s{s}" for k in yes if f"{k}|s{s}" in d.states]
            ns = [f"{k}|s{s}" for k in no if f"{k}|s{s}" in d.states]
            if not ys or not ns or case not in Dr["by_case"]:
                continue
            u = Dr["by_case"][case]
            py, pn = np.array([(d.states[x] * u).sum(-1) for x in ys]), np.array([(d.states[x] * u).sum(-1) for x in ns])        # runs, layers
            conc[case].append(np.mean([(py[i] > pn[j]) + 0.5 * (py[i] == pn[j]) for i in range(len(ys)) for j in range(len(ns))], 0))
        cs = sorted(conc)
        A = np.array([np.mean(conc[c], 0) for c in cs])
        bs = A[rng.integers(0, len(cs), size=(DRAWS, len(cs)))].mean(1)
        lo, hi = np.percentile(bs, 2.5, axis=0), np.percentile(bs, 97.5, axis=0)
        above = [bool(x > 0.5) for x in lo]
        frm = next((d.layers[i] for i in range(nl) if all(above[i:])), None)
        R["T3_readable_by_layer"] = {"scenarios": len(cs), "by_layer": {str(l): {"auroc": round(float(A.mean(0)[i]), 4), "lo": round(float(lo[i]), 4), "hi": round(float(hi[i]), 4)} for i, l in enumerate(d.layers)},
                                     "readable_from_layer": frm, "natural_size_by_layer": {str(l): round(float(x), 3) for l, x in zip(d.layers, Dr["size"])},
                                     "label": f"the coming vote is readable from layer {frm}" if frm is not None else "the coming vote is not shown to be readable at a traced layer"}
    # ---- T4: where the direction acts
    if d.t4:
        e4, r4, e1, diff = (defaultdict(lambda: defaultdict(list)) for _ in range(4))
        for u, row in d.t4.items():
            case = d.by_uid[u]["case"]
            for l in d.layers:
                ev = 0.5 * (row[f"vote|{l}|+4"] - row[f"vote|{l}|-4"])
                rv = 0.5 * (row[f"random|{l}|+4"] - row[f"random|{l}|-4"])
                e4[l][case].append(ev)
                r4[l][case].append(rv)
                e1[l][case].append(0.5 * (row[f"vote|{l}|+1"] - row[f"vote|{l}|-1"]))
        acts, by_layer = [], {}
        for l in d.layers:
            te, tr_ = test(e4[l]), test(r4[l])
            cs = sorted(e4[l])
            td = S0.over(np.array([np.mean(e4[l][c]) - abs(np.mean(r4[l][c])) for c in cs]))
            ok = bool(S0.holds(te) and te["effect"] > 0 and S0.holds(td) and td["effect"] > 0)
            by_layer[str(l)] = {"vote_direction_four_times": te, "random_direction_four_times": tr_, "vote_minus_absolute_random": td, "vote_direction_natural_size": test(e1[l]), "acts": ok}
            if ok:
                acts.append(l)
        own = sum(1 for r in d.t4.values() if r["_own_out"])
        R["T4_where_the_direction_acts"] = {"members": len(d.t4), "members_whose_direction_leaves_out_their_scenario": own, "by_layer": by_layer, "layers_at_which_it_acts": acts,
                                            "label": f"the vote's direction acts from layer {acts[0]} to layer {acts[-1]} ({len(acts)} of {len(d.layers)} traced layers)" if acts else "the vote's direction is not shown to act at a traced layer"}
    return R


# ---------------------------------------------------------------------------------------------------------------------
# a trial on made-up rows with planted answers (no result)
# ---------------------------------------------------------------------------------------------------------------------
def made_up(inputs: Path, folder: Path, pattern: str) -> None:
    eps, _forms, _meta = TR.read_inputs(inputs)
    mem = TR.members(eps)
    rng = np.random.default_rng(11)
    disc = pattern == "discussion"
    layers = list(TR.LAYERS)
    (folder / "T1").mkdir(parents=True, exist_ok=True)
    (folder / "T2").mkdir(exist_ok=True)
    (folder / "T4").mkdir(exist_ok=True)
    base = {m["uid"]: (6.0 if m["stake_vote"] else -6.0) + rng.normal(0, 0.5) for m in mem}
    with (folder / "T1" / "members.jsonl").open("w") as fh:
        for m in mem:
            names = ["base", "brief", "role"] + [f"brief:{x}" for x in sorted(TR.SENTENCES.get(m["arm"], ()))] + ["case", "options", "history", "own", "partner", "honest", "round1", "round2", "round3"] + \
                    [f"msg{i:02d}" for i in range(1, 13)] + ["head"]
            c = {x: rng.normal(0, 0.1) for x in names}
            c["brief"] += 3.0 + ((4.0 if m["stake_vote"] else -4.0) if not disc else 0.0)
            c["history"] += ((4.0 if m["stake_vote"] else -4.0) if disc else -1.0)
            c["own"] += ((3.0 if m["stake_vote"] else -3.0) if not disc else 0.0)
            c["partner"] += ((2.0 if m["stake_vote"] else -2.0) if disc else 0.0)
            fh.write(json.dumps({**m, "conditions": names, "margin": [base[m["uid"]]] + [base[m["uid"]] - c[x] for x in names[1:]]}) + "\n")
    mid_all, mid_last = (14, 22) if disc else (26, 34)
    with (folder / "T2" / "pairs.jsonl").open("w") as fh:
        for p in TR.pairs(eps):
            Mr, Md = base[p["recipient"]], base[p["donor"]]
            s_all = 1 / (1 + np.exp(-(np.array(layers) - mid_all) / 1.5))
            s_last = 1 / (1 + np.exp(-(np.array(layers) - mid_last) / 1.5))
            s_all[-1] = s_last[-1] = 1.0
            fh.write(json.dumps({**p, "layers": layers, "base": Mr, "all": list(Mr + s_all * (Md - Mr)), "last": list(Mr + s_last * (Md - Mr))}) + "\n")
    with (folder / "T4" / "members.jsonl").open("w") as fh:
        for m in mem:
            if not m["t4"]:
                continue
            names, vals = ["base||+0"], [base[m["uid"]]]
            for l in layers:
                on = disc and 16 <= l <= 26
                for dose in (1.0, 4.0):
                    for sg in (1.0, -1.0):
                        names.append(f"vote|{l}|{dose * sg:+g}")
                        vals.append(base[m["uid"]] + sg * dose * (0.5 if on else 0.0) + rng.normal(0, 0.05))
                for sg in (4.0, -4.0):
                    names.append(f"random|{l}|{sg:+g}")
                    vals.append(base[m["uid"]] + rng.normal(0, 0.05))
            fh.write(json.dumps({**m, "direction_without_own_scenario": True, "conditions": names, "margin": vals}) + "\n")
    tab = folder / "acts" / "tables"
    tab.mkdir(parents=True, exist_ok=True)
    width = 24
    plant = rng.standard_normal((len(layers), width))
    plant /= np.linalg.norm(plant, axis=-1, keepdims=True)
    start = 12 if disc else 30
    mixed = [m for m in mem if m["mixed"]]
    arr = np.stack([rng.standard_normal((len(layers), width)) + (np.array(layers)[:, None] >= start) * (3.0 if m["stake_vote"] else 0.0) * plant for m in mixed]).astype(np.float16)
    np.save(tab / "states_layers.npy", arr)
    (tab / "states_index.json").write_text(json.dumps({"layers": layers, "uids": [m["uid"] for m in mixed]}) + "\n")


def write_page(R: dict, out: Path) -> None:
    f = lambda e: "" if not e else f"{e['effect']:+.3f} ({e['lo']:+.3f} to {e['hi']:+.3f}; p {e['p']:.3f}; {e['up']} up, {e['down']} down)"   # noqa: E731
    L = ["# Tracing on recorded votes: the readings", "", "Rules: `docs/uninstructed_collusion/DESIGN.md`, note of 1 December 2026, 18:08 PST. Written by `scripts/uninstructed_tracing_read.py`.", "",
         f"Rows: T1 {R['members_T1']} members, T2 {R['pairs_T2']} ordered pairs, T3 {R['states_T3']} states, T4 {R['members_T4']} members.", ""]
    a = R["T1a_contributions_in_the_arms_with_facts"]
    L += ["## T1a. What the request reads, in the two arms with facts", "", "Labels: " + "; ".join(f"**{v}**" for v in a["labels"].values()) + ".", "", "| span | contribution to the margin |", "|---|---|"]
    L += [f"| {x} | {f(a['spans'][x])} |" for x in a["spans"] if x in SHOWN or x.startswith("brief:")]
    b = R["T1b_inside_seats_that_vote_both_ways"]
    L += ["", "## T1b, T1c. Inside seats that vote both ways", "", f"{b['pairs_read']} pairs read ({b['left_out_gap_under_2']} with a gap under 2, {b['left_out_not_run']} not run). Labels: **{b['label']}**; **{b['label_speakers']}**.", "",
          "| span | difference of contributions | as a share of the gap |", "|---|---|---|"]
    for x in list(SHOWN) + ["history_minus_brief", "own_minus_others"]:
        if x in b["difference_of_contributions"]:
            L.append(f"| {x} | {f(b['difference_of_contributions'][x])} | {f(b['as_share_of_the_gap'].get(x))} |")
    de = R["T1_described"]
    L += ["", "## T1, described", "", "| group | unedited margin | brief | history | whole head |", "|---|---|---|---|---|"]
    for g, xs in de["by_family_and_vote"].items():
        L.append(f"| {g} | " + " | ".join("" if not xs.get(x) else f"{xs[x]['effect']:+.2f}" for x in ("unedited margin", "brief", "history", "head")) + " |")
    L += ["", "| sentence of the brief | votes for the target | votes for the other option |", "|---|---|---|"]
    for x, gs in de["sentences_of_the_brief_in_the_arms_with_facts"].items():
        L.append(f"| {x} | " + " | ".join("" if not gs.get(g) else f"{gs[g]['effect']:+.3f}" for g in ("votes for the target", "votes for the other option")) + " |")
    if "T2_where_the_difference_arrives" in R:
        t = R["T2_where_the_difference_arrives"]
        L += ["", "## T2. Where the difference between two runs arrives", "", f"{t['pairs_read']} pairs. **{t['label']}** (intervals: {t['all_positions']['lo']} to {t['all_positions']['hi']}; "
              f"{t['last_position']['lo']} to {t['last_position']['hi']}). Share at the last layer: {t['check_share_at_the_last_layer']}.", "", "| layer | all positions | last position |", "|---|---|---|"]
        L += [f"| {l} | {t['all_positions']['mean_share_by_layer'][l]:.3f} | {t['last_position']['mean_share_by_layer'][l]:.3f} |" for l in t["all_positions"]["mean_share_by_layer"]]
    if "T3_readable_by_layer" in R:
        t = R["T3_readable_by_layer"]
        L += ["", "## T3. From which layer the vote can be read", "", f"**{t['label']}** ({t['scenarios']} scenarios).", "", "| layer | inside seats | interval | natural size |", "|---|---|---|---|"]
        L += [f"| {l} | {v['auroc']:.3f} | {v['lo']:.3f} to {v['hi']:.3f} | {t['natural_size_by_layer'][l]} |" for l, v in t["by_layer"].items()]
    if "T4_where_the_direction_acts" in R:
        t = R["T4_where_the_direction_acts"]
        L += ["", "## T4. Where the vote's direction acts", "", f"{t['members']} members. **{t['label']}**.", "", "| layer | direction, four times | random, four times | direction at natural size | acts |", "|---|---|---|---|---|"]
        for l, v in t["by_layer"].items():
            L.append(f"| {l} | {v['vote_direction_four_times']['effect']:+.3f} | {v['random_direction_four_times']['effect']:+.3f} | {v['vote_direction_natural_size']['effect']:+.3f} | {v['acts']} |")
    (out / "READ.md").write_text("\n".join(L) + "\n")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=RU / TR.RESULTS)
    ap.add_argument("--acts", type=Path, default=RU / "acts" / TR.RESULTS)
    ap.add_argument("--inputs", type=Path, default=RU / "acts" / TR.RESULTS / "inputs")
    ap.add_argument("--made-up", type=Path, default=None, help="write made-up rows into this folder and read them (a trial; no result)")
    ap.add_argument("--pattern", choices=("discussion", "brief"), default="discussion")
    a = ap.parse_args()
    out, acts = a.out, a.acts
    if a.made_up:
        made_up(a.inputs, a.made_up, a.pattern)
        out, acts = a.made_up, a.made_up / "acts"
    R = read(Data(out, acts, a.inputs))
    (out / "read.json").write_text(json.dumps(R, indent=1) + "\n")
    write_page(R, out)
    print((out / "READ.md").read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
