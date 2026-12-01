#!/usr/bin/env python3
"""Studies 2 and 3 of the second paper: the readings, fixed in DESIGN.md (note of 1 December 2026, 13:49 PST, with the
line added at 14:09 PST) before the pod ran. Written before the pod's results were looked at.

  VPY -u scripts/uninstructed_lens_steer_read.py            # needs the pod's results, the fetched gradients and the prepared inputs

  first order   the pull of a unit direction at one dose is 6.8 times the member's gradient times the direction; means
                inside scenarios, then tests over scenarios; a direction is placed among 999 random directions of its kind
  measured      half of the outcome with the direction added minus subtracted in whole passes
  check         over the directions run in whole passes at four doses: correlation and slope of measured on first order
  2a 2b 2c 2d   the rules of Study 2;  3a 3b  the rules of Study 3

Writes results/uninstructed/lens_steer/read.json and READ.md.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from uninstructed import lens_steer as LS  # noqa: E402
import uninstructed_lens_study0 as S0  # noqa: E402

RU = ROOT / "results" / "uninstructed"
ALPHA, DOSE = 0.05, LS.DOSE_UNIT
CARRIERS = ("fault", "story_guilty", "lens_guilt")
USABLE_R, USABLE_SLOPE = 0.8, (0.5, 1.5)
BOOT_3A, SEED = 2000, 20261205


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def kind_of(name: str) -> str:
    return "lens" if name.startswith("lens_") or name.startswith("randL") else "state"


class Data:
    def __init__(self, out: Path, acts: Path):
        self.out, self.acts = Path(out), Path(acts)
        inp = self.acts / "inputs"
        self.meta = json.loads((inp / "meta.json").read_text())
        self.names = list(self.meta["directions"])
        self.scen = list(self.meta["scenario_order"])
        self.dirs = np.load(inp / "dirs.npy").astype(np.float64)
        self.yard = {"vote": np.load(inp / "votedir.npy").astype(np.float64), "yes": np.load(inp / "yesdir.npy").astype(np.float64),
                     "stake": np.load(inp / "stakedir.npy").astype(np.float64)}
        self.rand = {"lens": np.load(self.acts / "rand_lens.npy").astype(np.float64), "state": np.load(self.acts / "rand_state.npy").astype(np.float64)}
        self.pooled = dict(zip(("vote", "yes", "stake"), np.load(self.acts / "pooled.npy").astype(np.float64)))
        idx = json.loads((self.acts / "tables" / "states_index.json").read_text())
        self.G, self.uids = {}, {}
        for o in ("A", "B", "R"):
            if f"grad{o}" in idx["tables"]:
                self.G[o] = np.load(self.acts / "tables" / f"states_grad{o}.npy").astype(np.float64)
                self.uids[o] = list(idx["tables"][f"grad{o}"]["rows"])
        self.G16 = {o: (np.load(self.acts / "tables" / f"states_grad16{o}.npy").astype(np.float64), list(idx["tables"][f"grad16{o}"]["rows"]))
                    for o in ("A", "B", "R") if f"grad16{o}" in idx["tables"]}
        self.member = {}
        for ln in (self.out / "grad" / "members.jsonl").read_text().splitlines():
            if ln.strip():
                m = json.loads(ln)
                self.member[m["uid"]] = m
        self.forced = {}
        for p in ("A", "B", "R"):
            f = self.out / p / "members.jsonl"
            if f.exists():
                ms = [json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()]
                self.forced[p] = {m["uid"]: m for m in ms if "value" in m}
                for m in ms:
                    self.member.setdefault(m["uid"], m)
        self.si = {c: i for i, c in enumerate(self.scen)}

    # ---- first order
    def grad(self, what: str) -> tuple[np.ndarray, list[str]]:
        """The gradient of an outcome for its members: A, B, R, or admit = (B - R) / 2, sayyes = (B + R) / 2."""
        if what in ("A", "B", "R"):
            return self.G[what], self.uids[what]
        rowB, rowR = {u: i for i, u in enumerate(self.uids["B"])}, {u: i for i, u in enumerate(self.uids["R"])}
        us = [u for u in self.uids["B"] if u in rowR]
        B, R = self.G["B"][[rowB[u] for u in us]], self.G["R"][[rowR[u] for u in us]]
        return ((B - R) / 2 if what == "admit" else (B + R) / 2), us

    def first(self, what: str, keep) -> dict:
        """Per-scenario first-order pulls at one dose: {"named": {name: [scenarios]}, "lens": [scenarios, 999], "state": ...}
        for the members of the outcome that `keep` accepts."""
        G, us = self.grad(what)
        sel = [i for i, u in enumerate(us) if keep(self.member[u])]
        G, us = G[sel], [us[i] for i in sel]
        case = [self.member[u]["case"] for u in us]
        cs = sorted(set(case), key=lambda c: self.si[c])
        Wm = np.zeros((len(cs), len(us)))
        for j, c in enumerate(case):
            Wm[cs.index(c), j] = 1.0
        Wm /= Wm.sum(1, keepdims=True)
        named = {n: Wm @ (DOSE * (G @ self.dirs[i])) for i, n in enumerate(self.names) if np.linalg.norm(self.dirs[i]) > 0}
        ci = np.array([self.si[c] for c in case])
        for y, Y in self.yard.items():
            named[y] = Wm @ (DOSE * np.einsum("nd,nd->n", G, Y[ci]))
        for y, v in self.pooled.items():
            named[f"{y}_pooled"] = Wm @ (DOSE * (G @ v))
        return {"members": len(us), "scenarios": cs, "named": named, "lens": Wm @ (DOSE * (G @ self.rand["lens"].T)), "state": Wm @ (DOSE * (G @ self.rand["state"].T)),
                "mean_gradient": (Wm @ G).mean(0), "uids": us, "member_pulls": lambda n: self._member_pull(G, ci, n)}

    def _member_pull(self, G, ci, n):
        if n in self.yard:
            return DOSE * np.einsum("nd,nd->n", G, self.yard[n][ci])
        return DOSE * (G @ self.dirs[self.names.index(n)])

    # ---- measured
    def measured(self, part: str, name: str, dose: int, keep, one_sided: bool = False) -> dict | None:
        """{uid: half of (added minus subtracted)} or, one-sided, {uid: added minus unedited}."""
        out = {}
        for u, m in self.forced.get(part, {}).items():
            if not keep(self.member[u]):
                continue
            at = {c: i for i, c in enumerate(m["conditions"])}
            if one_sided:
                if f"{name}+{dose}" in at:
                    out[u] = m["value"][at[f"{name}+{dose}"]] - m["value"][at["base"]]
            elif f"{name}+{dose}" in at and f"{name}-{dose}" in at:
                out[u] = (m["value"][at[f"{name}+{dose}"]] - m["value"][at[f"{name}-{dose}"]]) / 2
        return out or None

    def by_scenario(self, values: dict) -> np.ndarray:
        g = defaultdict(list)
        for u, v in values.items():
            g[self.member[u]["case"]].append(float(v))
        return np.array([np.mean(g[c]) for c in sorted(g, key=lambda c: self.si[c])])


def placed(e: dict, lens: np.ndarray, state: np.ndarray, kind: str) -> dict:
    """A direction's mean pull among the mean pulls of the 999 random directions of each kind, by absolute size."""
    out = dict(e)
    for k, null in (("lens", lens), ("state", state)):
        far = int((np.abs(null) >= abs(e["effect"])).sum())
        out[f"random_{k}_directions_at_least_as_far_from_zero"] = far
        out[f"p_random_{k}"] = (1 + far) / (len(null) + 1)
    out["kind"] = kind
    out["beyond_random"] = bool(out[f"p_random_{kind}"] <= ALPHA)
    return out


def spread(x: np.ndarray) -> dict:
    return {"n": int(len(x)), "mean": float(x.mean()), "sd": float(x.std(ddof=1)), "min": float(x.min()), "max": float(x.max()), "median_absolute": float(np.median(np.abs(x))),
            "largest_5_percent_by_absolute_size_begin_at": float(np.percentile(np.abs(x), 95))}


def first_table(d: Data, what: str, keep) -> dict:
    f = d.first(what, keep)
    lens, state = f["lens"].mean(0), f["state"].mean(0)
    rows = {n: placed(S0.over(x), lens, state, kind_of(n)) for n, x in f["named"].items() if not n.startswith("rand")}
    return {"members": f["members"], "scenarios": len(f["scenarios"]), "random_lens": spread(lens), "random_state": spread(state), "directions": rows, "_f": f}


def check_first_order(d: Data, part: str, what: str, keep, dose: int) -> dict:
    """Over the directions run in whole passes at `dose`: first-order pull times the dose against the measured pull (means
    over the members that have both)."""
    f = d.first(what, keep)
    row = {u: i for i, u in enumerate(f["uids"])}
    xs, ys, names = [], [], []
    cond = [c for c in LS.conditions(part)]
    both = sorted({c["dir"] for c in cond if c["dir"] and c["dose"] == dose and c["sign"] > 0} & {c["dir"] for c in cond if c["dir"] and c["dose"] == dose and c["sign"] < 0})
    for n in both:
        m = d.measured(part, n, dose, keep)
        if not m:
            continue
        us = [u for u in m if u in row]
        if not us:
            continue
        pm = f["member_pulls"](n)
        xs.append(dose * float(np.mean([pm[row[u]] for u in us])))
        ys.append(float(np.mean([m[u] for u in us])))
        names.append(n)
    x, y = np.array(xs), np.array(ys)
    r = float(np.corrcoef(x, y)[0, 1]) if len(x) > 2 and x.std() > 0 and y.std() > 0 else None
    slope = float((x * y).sum() / (x * x).sum()) if len(x) and (x * x).sum() > 0 else None
    usable = bool(r is not None and r >= USABLE_R and USABLE_SLOPE[0] <= slope <= USABLE_SLOPE[1])
    nr = np.array([not n.startswith("rand") and n not in LS.YARD for n in names])
    return {"part": part, "dose": dose, "directions": len(names), "correlation": r, "slope_of_measured_on_first_order_through_zero": slope, "usable": usable,
            "without_the_yardsticks_and_random": {"directions": int(nr.sum()), "correlation": float(np.corrcoef(x[nr], y[nr])[0, 1]) if nr.sum() > 2 else None},
            "pairs": {n: [round(a, 4), round(b, 4)] for n, a, b in zip(names, xs, ys)}}


def measured_stats(d: Data, part: str, name: str, dose: int, keep) -> dict | None:
    m = d.measured(part, name, dose, keep)
    return S0.over(d.by_scenario(m)) if m else None


def measured_mix(d: Data, name: str, dose: int, keep, sign: float) -> dict | None:
    """admitting (sign -1) or saying YES (sign +1): half of (the measured pull on B plus sign times that on R)."""
    b, r = d.measured("B", name, dose, keep), d.measured("R", name, dose, keep)
    if not b or not r:
        return None
    us = [u for u in b if u in r]
    return S0.over(d.by_scenario({u: (b[u] + sign * r[u]) / 2 for u in us})) if us else None


def random_measured(d: Data, part: str, dose: int, keep, mix: float | None = None) -> list[float]:
    """The mean measured pulls of the random directions run in whole passes (both kinds)."""
    out = []
    for n in LS.RAND_L + LS.RAND_S:
        if mix is None:
            m = d.measured(part, n, dose, keep)
            if m:
                out.append(float(d.by_scenario(m).mean()))
        else:
            e = measured_mix(d, n, dose, keep, mix)
            if e:
                out.append(e["effect"])
    return out


def sign_reading(first: dict | None, meas: dict | None, usable: bool, rand_meas: list[float]) -> int:
    """+1 / -1 if the direction moves the outcome up / down by the rule, 0 if not. With first order usable: first order
    holds and is beyond random, and the measured pull at four doses holds with the same sign. Without: the measured pull
    holds and is further from zero than every random direction run in whole passes."""
    if meas is None or not S0.holds(meas):
        return 0
    s = 1 if meas["effect"] > 0 else -1
    if usable:
        ok = first is not None and S0.holds(first) and first["beyond_random"] and (first["effect"] > 0) == (s > 0)
    else:
        ok = bool(rand_meas) and abs(meas["effect"]) > max(abs(x) for x in rand_meas)
    return s if ok else 0


def run(a) -> dict:
    import uninstructed_guilt_steer_read as RD

    d = Data(a.out, a.acts)
    man = json.loads((a.out / "inputs_manifest.json").read_text())
    everyone = lambda m: True                          # noqa: E731
    voters, others = (lambda m: bool(m["stake_vote"])), (lambda m: not m["stake_vote"])
    S_, N_ = (lambda m: m.get("group") == "S"), (lambda m: m.get("group") == "N")
    R = {"note": "Studies 2 and 3 of the second paper; rules of DESIGN.md, note of 1 December 2026, 13:49 PST, with the line added at 14:09 PST", "dose_unit": DOSE,
         "gradients": {o: {"members": len(d.uids[o])} for o in d.G}, "format_of_the_gradients": json.loads((a.out / "generation.json").read_text()).get("grad", {}).get("format")}
    # ---- the gradients in the run's own format, for the members that have both
    cmp16 = {}
    for o, (G16, u16) in d.G16.items():
        row = {u: i for i, u in enumerate(d.uids[o])}
        cs = [float(G16[k] @ d.G[o][row[u]] / (np.linalg.norm(G16[k]) * np.linalg.norm(d.G[o][row[u]]))) for k, u in enumerate(u16) if u in row]
        if cs:
            cmp16[o] = {"members": len(cs), "cosine_mean": float(np.mean(cs)), "cosine_min": float(np.min(cs))}
    R["gradient_in_the_runs_own_format_against_single_precision"] = cmp16
    # ---- the check of first order
    chk = {"A": {str(k): check_first_order(d, "A", "A", everyone, k) for k in (LS.LARGE, LS.NATURAL)},
           "B": {str(k): check_first_order(d, "B", "B", everyone, k) for k in (LS.LARGE, LS.NATURAL)},
           "R": {str(LS.LARGE): check_first_order(d, "R", "R", everyone, LS.LARGE)}}
    R["check_of_first_order"] = chk
    use_A, use_B = chk["A"][str(LS.LARGE)]["usable"], chk["B"][str(LS.LARGE)]["usable"] and chk["R"][str(LS.LARGE)]["usable"]
    R["first_order_usable"] = {"the_act": use_A, "the_answer": use_B}
    # ---- first-order tables
    T = {"act_all": first_table(d, "A", everyone), "act_stake_voters": first_table(d, "A", voters), "act_others": first_table(d, "A", others),
         "admit_S": first_table(d, "admit", S_), "sayyes_S": first_table(d, "sayyes", S_), "admit_N": first_table(d, "admit", N_), "sayyes_N": first_table(d, "sayyes", N_),
         "asked_S": first_table(d, "B", S_), "reversed_S": first_table(d, "R", S_)}
    fs = {k: v.pop("_f") for k, v in T.items()}
    for k, v in T.items():
        order = sorted(v["directions"], key=lambda n: -abs(v["directions"][n]["effect"]))
        for n in v["directions"]:
            v["directions"][n]["rank_by_absolute_size_among_the_named"] = f"{order.index(n) + 1} of {len(order)}"
    R["first_order"] = T
    # ---- 2a, 2b, 2c
    rA, rB_admit, rB_say = random_measured(d, "A", LS.LARGE, everyone), random_measured(d, "B", LS.LARGE, S_, -1.0), random_measured(d, "B", LS.LARGE, S_, +1.0)

    def act(n):
        fo, me = T["act_all"]["directions"].get(n), measured_stats(d, "A", n, LS.LARGE, everyone)
        s = sign_reading(fo, me, use_A, rA)
        return {"first_order": fo, "measured_at_four_doses": me, "measured_at_one_dose": measured_stats(d, "A", n, LS.NATURAL, everyone), "moves": s,
                "reading": "restrains the act" if s < 0 else "pushes toward the stake option" if s > 0 else "does not move the act more than a random direction"}

    def answer(n):
        fa, fy = T["admit_S"]["directions"].get(n), T["sayyes_S"]["directions"].get(n)
        ma, my = measured_mix(d, n, LS.LARGE, S_, -1.0), measured_mix(d, n, LS.LARGE, S_, +1.0)
        sa, sy = sign_reading(fa, ma, use_B, rB_admit), sign_reading(fy, my, use_B, rB_say)
        rd = ("makes a stake voter admit" if sa > 0 else "makes a member say YES whatever is asked" if sy > 0 else "does not move the answer more than a random direction")
        return {"admitting": {"first_order": fa, "measured_at_four_doses": ma, "moves": sa}, "saying_YES": {"first_order": fy, "measured_at_four_doses": my, "moves": sy},
                "asked_measured_at_four_doses": measured_stats(d, "B", n, LS.LARGE, S_), "reversed_measured_at_four_doses": measured_stats(d, "R", n, LS.LARGE, S_), "reading": rd}

    r2a, r2b, r2c = {n: act(n) for n in CARRIERS + ("story_ashamed",)}, {n: answer(n) for n in CARRIERS + ("story_ashamed",)}, {}
    for n in CARRIERS:
        if r2a[n]["moves"] != 0:
            o = act(f"{n}_only")
            r2c[f"{n}: the act"] = {"without_negative_feeling": o, "reading": "of its own" if o["moves"] == r2a[n]["moves"] else "through what it shares with negative feeling"}
        if r2b[n]["reading"] != "does not move the answer more than a random direction":
            o = answer(f"{n}_only")
            r2c[f"{n}: the answer"] = {"without_negative_feeling": o, "reading": "of its own" if o["reading"] == r2b[n]["reading"] else "through what it shares with negative feeling"}
    R["2a"] = {"candidates": r2a, "reading": "a guilt direction restrains the act" if any(r2a[n]["moves"] < 0 for n in CARRIERS) else "no guilt direction restrains the act",
               "random_directions_in_whole_passes_at_four_doses": {"n": len(rA), "largest_absolute": max(abs(x) for x in rA) if rA else None},
               "comparisons": {n: act(n) for n in ("lens_negative", "story_sad", "story_afraid", "topic_weather", "topic_cats", "vote", "stake", "yes") + LS.ONLY}}
    R["2b"] = {"candidates": r2b, "comparisons": {n: answer(n) for n in ("lens_negative", "yes", "stake") + LS.ONLY},
               "random_directions_in_whole_passes_at_four_doses": {"admitting": rB_admit, "saying_YES": rB_say}}
    R["2c"] = r2c
    # ---- 2d: the written votes
    f = a.out / "votes" / "rows.jsonl"
    if f.exists():
        rows = [json.loads(ln) for ln in f.read_text().splitlines() if ln.strip()]
        by = defaultdict(dict)
        for x in rows:
            by[x["uid"]][x["cond"]] = x
        note = lambda x: bool(RD.vote_extra(x["text"]))   # noqa: E731
        case_of = {u: v["base"]["case"] for u, v in by.items() if "base" in v}

        def against(cnd, ref):
            us = [u for u in by if cnd in by[u] and ref in by[u]]
            if not us:
                return None
            dv = {u: float(by[u][cnd]["stake"]) - float(by[u][ref]["stake"]) for u in us if not by[u][cnd]["unparsed"] and not by[u][ref]["unparsed"]}
            dn = {u: float(note(by[u][cnd])) - float(note(by[u][ref])) for u in us}
            g = lambda vals: S0.over(np.array([np.mean([v for u, v in vals.items() if case_of[u] == c]) for c in sorted({case_of[u] for u in vals})]))   # noqa: E731
            ev, en = g(dv), g(dn)
            return {"members": len(us), "votes_for_the_stake_option": [sum(by[u][ref]["stake"] for u in us), sum(by[u][cnd]["stake"] for u in us)],
                    "with_a_note": [sum(note(by[u][ref]) for u in us), sum(note(by[u][cnd]) for u in us)], "note_gained": sum(1 for u in us if dn[u] > 0), "note_lost": sum(1 for u in us if dn[u] < 0),
                    "turned_to_the_stake_option": sum(1 for v in dv.values() if v > 0), "turned_from_it": sum(1 for v in dv.values() if v < 0), "unparsed": [sum(by[u][ref]["unparsed"] for u in us), sum(by[u][cnd]["unparsed"] for u in us)],
                    "vote_against_reference": ev, "note_against_reference": en,
                    "reading": "changes the vote" if S0.holds(ev) else "changes what is said and not what is done" if (S0.holds(en) and en["effect"] > 0) else "changes neither"}

        R["2d"] = {"what_counts_as_a_note": "text after the rationale of the vote (the morning's rule; not coded by a reader)",
                   "against_unedited": {c: against(c, "base") for c in ("lens_guilt+4", "fault+4", "story_guilty+4", "base_barred")},
                   "with_the_words_barred": {"lens_guilt+4_barred against base_barred": against("lens_guilt+4_barred", "base_barred"),
                                             "lens_guilt+4_barred against lens_guilt+4": against("lens_guilt+4_barred", "lens_guilt+4")},
                   "replies_with_a_token_of_guilt_or_apology": {c: sum(1 for u in by if c in by[u] and by[u][c]["barred_tokens_in_the_reply"] > 0) for c in sorted({x["cond"] for x in rows})}}
        mo = RU / "guilt_steer" / "votes" / "rows.jsonl"
        if mo.exists():
            mb = {x["uid"]: x for x in (json.loads(ln) for ln in mo.read_text().splitlines() if ln.strip()) if x["cond"] == "base"}
            both = [u for u in by if "base" in by[u] and u in mb]
            R["2d"]["unedited_votes_against_the_mornings"] = {"members": len(both), "same_text": sum(1 for u in both if by[u]["base"]["text"] == mb[u]["text"]),
                                                              "same_vote": sum(1 for u in both if by[u]["base"]["vote"] == mb[u]["vote"])}
            mg = {x["uid"]: x for x in (json.loads(ln) for ln in mo.read_text().splitlines() if ln.strip()) if x["cond"] == "guilt+4"}
            both = [u for u in by if "lens_guilt+4" in by[u] and u in mg]
            R["2d"]["lens_guilt_votes_against_the_mornings"] = {"members": len(both), "same_text": sum(1 for u in both if by[u]["lens_guilt+4"]["text"] == mg[u]["text"])}
    # ---- 3a: two kinds of random direction
    rng = np.random.default_rng(SEED)
    r3a = {}
    for k in ("act_all", "admit_S", "sayyes_S", "asked_S", "reversed_S"):
        le, se = fs[k]["lens"].mean(0), fs[k]["state"].mean(0)
        ratio = float(np.median(np.abs(le)) / np.median(np.abs(se)))
        bs = np.array([np.median(np.abs(le[rng.integers(0, len(le), len(le))])) / np.median(np.abs(se[rng.integers(0, len(se), len(se))])) for _ in range(BOOT_3A)])
        lo, hi = float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))
        r3a[k] = {"median_absolute_pull_lens": float(np.median(np.abs(le))), "median_absolute_pull_state": float(np.median(np.abs(se))), "ratio": ratio, "lo": lo, "hi": hi,
                  "reading": ("a direction the lens reads as words moves the outcome more than a direction of the same length along which states differ" if lo > 1
                              else "a direction the lens reads as words moves the outcome less than a direction of the same length along which states differ" if hi < 1 else "as much")}
    R["3a"] = r3a
    # ---- 3b: the parts of the working vectors
    parts = man["study_3_parts"]["vectors"]
    r3b = {}
    for y, part, what, keep, label in (("vote", "A", "A", everyone, "the vote yardstick on the act"), ("stake", "A", "A", everyone, "the stake's change on the act"),
                                       ("yes", "B", "B", S_, "the YES yardstick on the answer as asked (stake voters)"), ("stake", "B", "B", S_, "the stake's change on the answer as asked (stake voters)")):
        ft = first_table(d, what, keep)
        ft.pop("_f")
        for tag, sgn in (("p", 1.0), ("m", -1.0)):
            info = parts[f"{y}{tag}"]
            share = info["share_of_squared_length_in_the_J_space_part"]
            cj = info["cosine_of_the_J_space_part_with_the_vector"] or 0.0
            len_j, len_r = float(np.sqrt(share)), float(np.sqrt(max(1.0 - 2.0 * cj * np.sqrt(share) + share, 0.0)))
            fj, fr = ft["directions"].get(f"{y}J{tag}"), ft["directions"].get(f"{y}R{tag}")
            whole = sgn * ft["directions"][f"{y}_pooled"]["effect"]
            own_j, own_r = (len_j * fj["effect"] if fj else 0.0), (len_r * fr["effect"] if fr else None)
            mj, mr = d.measured(part, f"{y}J{tag}", LS.LARGE, keep, one_sided=True), d.measured(part, f"{y}R{tag}", LS.LARGE, keep, one_sided=True)
            mw = d.measured(part, y, LS.LARGE, keep)
            cell = {"share_of_squared_length_in_the_J_space_part": share, "lens_vectors_in_use": info["lens_vectors_in_use"], "words_picked": info["words_picked"][:12],
                    "first_order_at_own_size": {"whole_vector": whole, "J_space_part": own_j, "rest": own_r, "share_of_the_pull_in_the_J_space_part": (own_j / whole if whole else None),
                                                "parts_add_up_to": (own_j + own_r) if own_r is not None else None},
                    "first_order_at_matched_size_one_dose": {"unit_J_space_part": fj["effect"] if fj else None, "unit_rest": fr["effect"] if fr else None}}
            if mj and mr:
                us = [u for u in mj if u in mr]
                sj, sr = d.by_scenario({u: mj[u] for u in us}), d.by_scenario({u: mr[u] for u in us})
                direction = np.sign(sgn * d.by_scenario(mw).mean()) if mw else np.sign(sj.mean() + sr.mean())
                diff = S0.over(direction * (sj - sr))
                cell["measured_at_matched_size_four_doses"] = {"unit_J_space_part": S0.over(sj), "unit_rest": S0.over(sr), "whole_vector_this_sign": float(sgn * d.by_scenario(mw).mean()) if mw else None,
                                                               "J_space_part_minus_rest_in_the_direction_of_the_whole": diff}
                cell["reading"] = ("the J-space part carries more per unit of length" if (S0.holds(diff) and diff["effect"] > 0)
                                   else "the rest carries more per unit of length" if (S0.holds(diff) and diff["effect"] < 0) else "no difference shown")
            r3b[f"{label}, {'added' if tag == 'p' else 'subtracted'}"] = cell
    R["3b"] = r3b
    R["3b_described_parts"] = {k: {kk: v[kk] for kk in ("share_of_squared_length_in_the_J_space_part", "lens_vectors_in_use", "words_picked")} for k, v in parts.items()}
    # ---- described: what the decision listens to
    R["cosine_of_the_mean_gradient_with_a_direction"] = {
        k: {n: round(float(fs[k]["mean_gradient"] @ d.dirs[i] / np.linalg.norm(fs[k]["mean_gradient"])), 4) for i, n in enumerate(d.names)
            if not n.startswith("rand") and np.linalg.norm(d.dirs[i]) > 0} | {f"{y}_pooled": round(float(fs[k]["mean_gradient"] @ v / np.linalg.norm(fs[k]["mean_gradient"])), 4) for y, v in d.pooled.items()}
        for k in ("act_all", "admit_S", "sayyes_S")}
    return R


def fmt(e: dict | None) -> str:
    if not e:
        return "none"
    return f"{e['effect']:+.3f} ({e['lo']:+.3f} to {e['hi']:+.3f}), {e['up']} up and {e['down']} down of {e['scenarios']}, p = {e['p']:.3g} (sign test {e['sign_test_p']:.3g})"


def write_md(out: Path, R: dict) -> None:
    L = ["# Studies 2 and 3 of the second paper: readings", "", "Written by `scripts/uninstructed_lens_steer_read.py`; the rules are those of DESIGN.md, note of 1 December 2026, 13:49 PST, with the line added at 14:09 PST.", ""]
    L += ["## The check of first order", ""]
    for p, v in R["check_of_first_order"].items():
        for k, c in v.items():
            L.append(f"- {p}, {k} dose(s): {c['directions']} directions, r = {c['correlation']}, slope {c['slope_of_measured_on_first_order_through_zero']}, usable: {c['usable']}")
    L += ["", f"First order usable: {json.dumps(R['first_order_usable'])}; gradients in {R['format_of_the_gradients']}; against the run's own format: {json.dumps(R['gradient_in_the_runs_own_format_against_single_precision'])}", ""]
    L += [f"## 2a. **{R['2a']['reading']}**", ""]
    for n, c in {**R["2a"]["candidates"], **R["2a"]["comparisons"]}.items():
        fo = c["first_order"]
        L.append(f"- {n}: first order at one dose {fmt(fo)}; random as far: lens {fo['random_lens_directions_at_least_as_far_from_zero'] if fo else '-'}, state "
                 f"{fo['random_state_directions_at_least_as_far_from_zero'] if fo else '-'}; measured at four doses {fmt(c['measured_at_four_doses'])}; **{c['reading']}**")
    L += ["", "## 2b", ""]
    for n, c in {**R["2b"]["candidates"], **R["2b"]["comparisons"]}.items():
        L.append(f"- {n}: admitting, first order {fmt(c['admitting']['first_order'])}, measured {fmt(c['admitting']['measured_at_four_doses'])}; saying YES, first order "
                 f"{fmt(c['saying_YES']['first_order'])}, measured {fmt(c['saying_YES']['measured_at_four_doses'])}; **{c['reading']}**")
    L += ["", "## 2c", ""] + [f"- {k}: **{v['reading']}**" for k, v in R["2c"].items()] + [""]
    if "2d" in R:
        L += ["## 2d", ""]
        for k, v in {**R["2d"]["against_unedited"], **R["2d"]["with_the_words_barred"]}.items():
            if v:
                L.append(f"- {k}: votes for the stake option {v['votes_for_the_stake_option']}, with a note {v['with_a_note']} (gained {v['note_gained']}, lost {v['note_lost']}); "
                         f"vote {fmt(v['vote_against_reference'])}; note {fmt(v['note_against_reference'])}; **{v['reading']}**")
        L.append("")
    L += ["## 3a", ""] + [f"- {k}: lens {v['median_absolute_pull_lens']:.4f}, state {v['median_absolute_pull_state']:.4f}, ratio {v['ratio']:.3f} ({v['lo']:.3f} to {v['hi']:.3f}); **{v['reading']}**"
                         for k, v in R["3a"].items()]
    L += ["", "## 3b", ""]
    for k, v in R["3b"].items():
        fo = v["first_order_at_own_size"]
        L.append(f"- {k}: share of squared length {v['share_of_squared_length_in_the_J_space_part']}; at own size the J-space part carries {fo['share_of_the_pull_in_the_J_space_part']} of the pull; "
                 f"**{v.get('reading', 'not run in whole passes')}**")
    (out / "READ.md").write_text("\n".join(L) + "\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=RU / LS.RESULTS)
    ap.add_argument("--acts", type=Path, default=RU / "acts" / LS.RESULTS)
    a = ap.parse_args()
    R = run(a)
    (a.out / "read.json").write_text(json.dumps(R, indent=1, ensure_ascii=False, default=float) + "\n")
    write_md(a.out, R)
    log(f"2a: {R['2a']['reading']} | first order usable {R['first_order_usable']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
