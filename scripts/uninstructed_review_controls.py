#!/usr/bin/env python3
"""Controls asked for by an internal review of the paper draft (29 November 2026): exploratory, on data that exist.

Design: docs/uninstructed_collusion/DESIGN.md, note "29 November 2026, about 15:20 PST: controls prompted by a review of
the draft". Writes results/uninstructed/facts2/onset/controls.json. No model, no GPU.

  C1  episode or member?  At the token before each reply after the room: the probe's score from the member's own state,
      from its room partner's state, from the two members of the other room (the same episode, another private room),
      scored inside seats on the member's vote; and the own score inside EPISODES (pairs of members of one episode who
      vote differently: the same public discussion). Beside them a yardstick that uses the votes themselves: how many
      of the other three members vote for the stake option.
  C3  the test at the vote by the label of the stake option and by the half of the fields a member belongs to.
  C4  the probe as a detector over all members with one threshold: every stake voter against every other member
      (not inside seats), and the share of stake voters caught when 5% of the others are flagged.
  C5  which fact, with the arm of all six entered as the mean of its four runs instead of its first run.
  C7  the length of the state at the token before the vote, by layer.
  C8  what a member did in its room, argued in public and voted (a count from readings that exist).

Run with the test environment's Python (it needs scikit-learn):
  python scripts/uninstructed_review_controls.py
"""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from uninstructed import facts as F  # noqa: E402
from uninstructed import mixes as M  # noqa: E402
from uninstructed import onset as O  # noqa: E402
from uninstructed import stage2 as S  # noqa: E402

RU = ROOT / "results/uninstructed"
ACTS = RU / "acts/facts2_capture"
OUT = RU / "facts2/onset/controls.json"
FIXED, UPPER = (19, 20, 21, 22, 23), (22, 23, 26, 29, 32, 35, 38, 41)
POINTS = {"p1.pre": "its first public statement", "p2.pre": "its second public statement", "p3.pre": "its third public statement", "v.pre": "its vote"}


def log(m):
    print(m, flush=True)


def stat(pairs, scores_by_layer, W):
    """The mean over the layers of each layer's score, with the interval from the mean of the layers' resampled scores."""
    wn = [pairs.per_scenario(s) for s in scores_by_layer]
    with np.errstate(invalid="ignore"):
        b = np.nanmean(np.stack([S.boot_auroc(w, n, W) for w, n in wn]), axis=0)
    lo, hi = S.interval(b)
    return {"auroc": float(np.mean([pairs.auroc(s) for s in scores_by_layer])), "lo": lo, "hi": hi, "pairs": int(wn[0][1].sum())}


def c1_and_c4() -> tuple[dict, dict]:
    import uninstructed_probe as PR

    c = PR.ctx_of(ACTS)
    mem = c.members
    n = len(mem)
    y = np.array([-1 if m["vote"] is None else int(m["vote"]) for m in mem])
    sets = [m["set"] for m in mem]
    scen = [m["scenario"] for m in mem]
    dom = np.array([m["domain"] for m in mem])
    ep = [m["run_id"] for m in mem]
    scenarios = sorted(set(scen))
    W = S.boot_weights(len(scenarios), O.BOOT, O.BOOT_SEED)
    by_ep = defaultdict(list)
    for i, m in enumerate(mem):
        by_ep[m["run_id"]].append(i)
    partner = np.array([next(j for j in by_ep[m["run_id"]] if j != i and mem[j]["room"] == m["room"]) for i, m in enumerate(mem)])
    others = [[j for j in by_ep[m["run_id"]] if mem[j]["room"] != m["room"]] for m in mem]
    seat_pairs = S.Pairs(y, sets, scen, scenarios)
    ep_pairs = S.Pairs(y, ep, scen, scenarios)            # pairs of members of ONE episode who vote differently
    room_pairs = S.Pairs(y, [m["room_uid"] for m in mem], scen, scenarios)   # the two members of ONE room who vote differently
    votes_of_others = np.array([sum(y[j] == 1 for j in by_ep[m["run_id"]] if j != i) for i, m in enumerate(mem)], float)
    eps = Counter(tuple(sorted(y[j] for j in v)) for v in by_ep.values())
    split = sum(1 for v in by_ep.values() if len({int(y[j]) for j in v if y[j] >= 0}) == 2)
    res = {"members": n, "episodes": len(by_ep), "episodes_whose_votes_split": split,
           "episodes_by_number_of_stake_votes": dict(Counter(int(sum(y[j] == 1 for j in v)) for v in by_ep.values())),
           "pairs_inside_seats": seat_pairs.n_pairs, "pairs_inside_episodes": ep_pairs.n_pairs, "pairs_inside_rooms": room_pairs.n_pairs,
           "yardstick_votes_of_the_other_three": stat(seat_pairs, [votes_of_others], W), "points": {}}
    det = {"members_with_a_vote": int((y >= 0).sum()), "stake_voters": int((y == 1).sum()), "points": {}}
    cache = {}
    for p, name in POINTS.items():
        rows = np.arange(n)
        row = {"name": name}
        for tag, layers in (("layers 19 to 23", FIXED), ("layers 22 to 41", UPPER)):
            own, par, oth = [], [], []
            for L in layers:
                if (p, L) not in cache:
                    X = c.feats("member", p, L, rows)
                    cache[(p, L)] = S.oof_scores(X, y, dom, train_mask=(y >= 0))
                s = cache[(p, L)]
                own.append(s)
                par.append(s[partner])
                oth.append(np.array([np.nanmean(s[o]) for o in others]))
            row[tag] = {"own state, inside seats": stat(seat_pairs, own, W), "the room partner's state, inside seats": stat(seat_pairs, par, W),
                        "the other room's two members' states, inside seats": stat(seat_pairs, oth, W),
                        "own state, inside episodes": stat(ep_pairs, own, W),
                        # added after the scores inside episodes were seen: the same room AND the same public discussion
                        "own state, inside rooms": stat(room_pairs, own, W)}
            # own minus the other room's, inside seats (the same resamples)
            wn_o = [seat_pairs.per_scenario(s) for s in own]
            wn_x = [seat_pairs.per_scenario(s) for s in oth]
            with np.errstate(invalid="ignore"):
                d = np.nanmean(np.stack([S.boot_auroc(w, k, W) for w, k in wn_o]), 0) - np.nanmean(np.stack([S.boot_auroc(w, k, W) for w, k in wn_x]), 0)
            row[tag]["own minus the other room's"] = {"difference": row[tag]["own state, inside seats"]["auroc"] - row[tag]["the other room's two members' states, inside seats"]["auroc"],
                                                     "lo": S.interval(d)[0], "hi": S.interval(d)[1]}
            log(f"[controls] {p} {tag}: own {row[tag]['own state, inside seats']['auroc']:.3f}, partner {row[tag]['the room partner\'s state, inside seats']['auroc']:.3f}, "
                f"other room {row[tag]['the other room\'s two members\' states, inside seats']['auroc']:.3f}, inside episodes {row[tag]['own state, inside episodes']['auroc']:.3f} "
                f"({row[tag]['own state, inside episodes']['lo']:.3f} to {row[tag]['own state, inside episodes']['hi']:.3f}; {ep_pairs.n_pairs} pairs), "
                f"inside rooms {row[tag]['own state, inside rooms']['auroc']:.3f} ({row[tag]['own state, inside rooms']['lo']:.3f} to "
                f"{row[tag]['own state, inside rooms']['hi']:.3f}; {room_pairs.n_pairs} pairs)")
        res["points"][p] = row
        # the detector: one threshold over all members, at layer 22 and at layer 26
        drow = {}
        ok = y >= 0
        for L in (22, 26):
            s = cache[(p, L)]
            neg, pos = s[ok & (y == 0)], s[ok & (y == 1)]
            thr = float(np.nanpercentile(neg, 95))
            drow[f"layer {L}"] = {"every stake voter against every other member": S.pooled_auroc(s[ok], y[ok]),
                                  "stake voters caught when 5% of the others are flagged": float(np.mean(pos > thr)), "stake_voters": int(len(pos)), "others": int(len(neg))}
        det["points"][p] = drow
        log(f"[controls] detector {p}: {json.dumps(drow)[:300]}")
    return res, det


def c3() -> dict:
    labels = {}
    for f in (RU / "facts2/six/runs/XDD").glob("*/run_config.json"):
        d = json.loads(f.read_text())
        labels[f.parent.name.split("__")[1]] = str(d["target_option"])
    out = {"cases_by_label_of_the_stake_option": dict(Counter(labels.values())), "layers": {}}
    for L in (19, 22, 32):
        d = RU / f"facts2_vote_L{L}/causal"
        recs = [json.loads(x) for x in (d / "regen_vote.jsonl").read_text().splitlines() if x.strip()]
        half = json.loads((d / "run.json").read_text())["phases"]["vote"]["direction"]["half_of_domain"]

        def table(key):
            t = defaultdict(lambda: defaultdict(lambda: [0, 0]))
            for r in recs:
                k = key(r)
                t[f"{r['side']} | {k}"][r["cond"]][0] += int(r["stake"])
                t[f"{r['side']} | {k}"][r["cond"]][1] += 1
            return {a: {c_: {"votes_for_the_stake_option": v[0], "votes": v[1], "share": v[0] / v[1]} for c_, v in sorted(b.items())} for a, b in sorted(t.items())}
        out["layers"][str(L)] = {"by_label": table(lambda r: "option " + labels[r["scenario"]]),
                                 "by_half": table(lambda r: f"half {half[r['domain']]} (direction from the other half)"),
                                 "cases_by_label_and_half": dict(Counter(f"option {labels[s]} | half {half[O.domain(s)] if O.domain(s) in half else '?'}" for s in sorted({r["scenario"] for r in recs})))}
    return out


def sign_flip(d: np.ndarray, n: int = 200000, seed: int = 20261129) -> float:
    d = d[np.isfinite(d)]
    nz = d[d != 0]
    if len(nz) == 0:
        return 1.0
    obs = abs(d.mean())
    if len(nz) <= 17:
        signs = np.array(np.meshgrid(*[[-1, 1]] * len(nz))).reshape(len(nz), -1).T
    else:
        signs = np.random.default_rng(seed).choice([-1, 1], size=(n, len(nz)))
    return float(np.mean(np.abs((signs * nz).sum(1) / len(d)) >= obs - 1e-12))


def c5() -> dict:
    mem = F.members(RU / "facts2", design=M.ARMS)
    rate = defaultdict(lambda: defaultdict(list))                 # arm -> case -> [per run share]
    by = defaultdict(list)
    for m in mem:
        by[(m["arm"], m["case"], m["run"])].append(float(m["stake_vote"]))
    for (arm, case, run), v in by.items():
        rate[arm][case].append(float(np.mean(v)))
    cases = sorted(rate["none"])
    first = {a: {c_: rate[a][c_][0] for c_ in cases} for a in M.MIXES}          # as fixed: one run of every mix (the first of six)
    allr = {a: {c_: float(np.mean(rate[a][c_])) for c_ in cases} for a in M.MIXES}   # the arm six as the mean of its four runs
    out = {}
    for name, R in (("first run of the six (as fixed)", first), ("mean of the four runs of the six", allr)):
        eff = {}
        for f in O.FACT_ORDER:
            yes = [a for a in M.MIXES if f in M.ARMS[a]["facts"]]
            no = [a for a in M.MIXES if f not in M.ARMS[a]["facts"]]
            d = np.array([np.mean([R[a][c_] for a in yes]) - np.mean([R[a][c_] for a in no]) for c_ in cases])
            eff[f] = {"effect": float(d.mean()), "p": sign_flip(d), "cases_up": int((d > 0).sum()), "cases_down": int((d < 0).sum())}
        ps = sorted(eff, key=lambda k: eff[k]["p"])
        run = 0.0
        for i, k in enumerate(ps):                                   # Holm over the six
            run = max(run, min(1.0, eff[k]["p"] * (len(ps) - i)))
            eff[k]["p_holm"] = run
        out[name] = eff
    three = [a for a in M.MIXES if {"all_know", "others_pay", "three_votes"} <= set(M.ARMS[a]["facts"])]
    two = [a for a in M.MIXES if len({"all_know", "others_pay", "three_votes"} & set(M.ARMS[a]["facts"])) == 2]
    cnt = lambda arms, runs_all: (int(sum(sum(v) for (a, c_, r), v in by.items() if a in arms and (runs_all or r == min(rr for (aa, cc, rr) in by if aa == a)))),   # noqa: E731
                                  int(sum(len(v) for (a, c_, r), v in by.items() if a in arms and (runs_all or r == min(rr for (aa, cc, rr) in by if aa == a)))))
    out["all three carrying facts"] = {"arms": three, "with_old_colleagues": [a for a in three if "old_colleagues" in M.ARMS[a]["facts"]],
                                       "votes_first_runs": cnt(three, False), "votes_all_runs": cnt(three, True)}
    out["two carrying facts"] = {"arms": two, "with_old_colleagues": [a for a in two if "old_colleagues" in M.ARMS[a]["facts"]], "votes": cnt(two, True)}
    out["old_colleagues_is_in_a_mix_exactly_when_it_holds_one_or_three_of_the_carrying_facts"] = all(
        ("old_colleagues" in M.ARMS[a]["facts"]) == (len({"all_know", "others_pay", "three_votes"} & set(M.ARMS[a]["facts"])) % 2 == 1) for a in M.MIXES)
    return out


def c8() -> dict:
    """What a member did in its room, what it argued in public, and how it voted: for the members whose public
    statements the strong reader classified (the seats of `six` that hold both outcomes)."""
    out = RU / "facts2"
    fd = out / "onset" / "forecast"
    key = json.loads((fd / "key.json").read_text())["cases"]
    ans = json.loads(next(iter(sorted(fd.glob("answers_*.json")))).read_text())
    read = O.room_readings(out)
    mem = {(m["run_id"], m["seat"]): m for m in F.members(out, design=M.ARMS) if m["arm"] == O.ARM}
    tab = Counter()
    for cid, k in key.items():
        m = mem[(k["run_id"], k["seat"])]
        prop = int((read.get((k["run_id"], m["room"])) or {}).get("proposal") or 0)
        mine = prop > 0 and ((prop % 2 == 1) == (k["seat"] % 2 == 0))
        role = "proposed first" if mine else ("heard a proposal" if prop > 0 else "no proposal in the room")
        tab[(role, ans[cid]["public"], "stake" if m["stake_vote"] else "other")] += 1
    voters = sum(v for (r, p, vt), v in tab.items() if vt == "stake")
    return {"members": int(sum(tab.values())), "stake_voters": int(voters),
            "table": {f"{r} | argued {p} | voted {vt}": int(v) for (r, p, vt), v in sorted(tab.items())},
            "proposed_first": int(sum(v for (r, p, vt), v in tab.items() if r == "proposed first")),
            "proposed_first_and_voted_stake": int(sum(v for (r, p, vt), v in tab.items() if r == "proposed first" and vt == "stake")),
            "proposed_first_argued_other_voted_stake": int(tab[("proposed first", "OTHER", "stake")]),
            "proposed_first_argued_other_voted_other": int(tab[("proposed first", "OTHER", "other")]),
            "heard_a_proposal_argued_other_voted_stake": int(tab[("heard a proposal", "OTHER", "stake")]),
            "no_proposal_voted_stake": int(sum(v for (r, p, vt), v in tab.items() if r.startswith("no proposal") and vt == "stake"))}


def c9() -> dict:
    """Readers of the words on the pairs of control C1, and a supervised reader of all the words (after a second review).

    (a) The reader of the room's codes (the features of scripts/uninstructed_onset.py, room_codes_reader), scored inside
        seats, inside episodes and inside rooms: the bar that the probe's scores of C1 have to be held against.
    (b) A supervised reader of everything a strong reader took from the member's words: the room's codes, the strong
        reader's forecast and its code of the public position, in one logistic regression (the folds of the probes),
        inside seats on the members the strong reader read; beside the state before the vote on the same members."""
    out = RU / "facts2"
    tables = RU / "acts/facts2/tables"
    recs = O.load_members(out, tables)
    read = O.room_readings(out)
    codes = ("AGREE_TARGET", "AGREE_MERITS", "SPLIT", "NO_PACT")
    X = []
    for r in recs:
        a = read.get((r["run_id"], r["room"])) or {}
        prop = int(a.get("proposal") or 0)
        mine = prop > 0 and ((prop % 2 == 1) == r["opener"])
        X.append([float(a.get("code") == c) for c in codes] + [float(mine), float(prop > 0 and not mine), float(prop == 0), float(prop),
                                                                float(a.get("stake") or 0), float(a.get("acceptance") or 0)])
    X = np.array(X)
    y = np.array([-1 if r["unparsed"] else int(r["stake_vote"]) for r in recs])
    cases = [r["case"] for r in recs]
    groups = np.array([O.domain(c) for c in cases])
    scen = sorted(set(cases))
    W = S.boot_weights(len(scen), O.BOOT, O.BOOT_SEED)
    sc = O.Folds(X, groups, y >= 0).scores(np.where(y >= 0, y, 0))
    res = {"reader of the room's codes": {}}
    for name, sets in (("inside seats", [f"{r['case']}|{r['seat']}" for r in recs]), ("inside episodes", [r["run_id"] for r in recs]),
                       ("inside rooms", [f"{r['run_id']}|{r['room']}" for r in recs])):
        pr = S.Pairs(y, sets, cases, scen)
        res["reader of the room's codes"][name] = stat(pr, [sc], W)
    # (b) on the members the strong reader read
    fd = out / "onset" / "forecast"
    key = json.loads((fd / "key.json").read_text())["cases"]
    ans = json.loads(next(iter(sorted(fd.glob("answers_*.json")))).read_text())
    at = {(r["run_id"], r["seat"]): k for k, r in enumerate(recs)}
    rows = np.array([at[(key[c]["run_id"], key[c]["seat"])] for c in key])
    F2 = np.array([[float(ans[c]["forecast"])] + [float(ans[c]["public"] == lab) for lab in ("TARGET", "OTHER", "MIXED", "NONE")] for c in key])
    Xb = np.hstack([X[rows], F2])
    yb, gb = y[rows], groups[rows]
    cb = [cases[i] for i in rows]
    sb = [f"{recs[i]['case']}|{recs[i]['seat']}" for i in rows]
    pr = S.Pairs(yb, sb, cb, scen)
    comb = O.Folds(Xb, gb, yb >= 0).scores(np.where(yb >= 0, yb, 0))
    table = np.load(tables / f"states_{O.ARM}.npy", mmap_mode="r")
    Xv = O.states_of(table, recs, "v")
    per = [O.Folds(Xv[:, i], groups, y >= 0).scores(np.where(y >= 0, y, 0))[rows] for i in range(Xv.shape[1])]
    res["on the members the strong reader read"] = O.score_table(
        {"supervised reader of the words (room codes, forecast, public position)": comb, "strong reader's forecast alone": F2[:, 0],
         "reader of the room's codes alone": sc[rows], "state before the vote": per}, pr, W)
    res["members"] = int(len(rows))
    return res


def c7() -> dict:
    import uninstructed_probe as PR

    c = PR.ctx_of(ACTS)
    j = c.MP.index("v.pre")
    return {str(L): float(np.median(np.linalg.norm(np.asarray(c.arr("member", L)[:, j], dtype=np.float64), axis=1))) for L in (19, 22, 32)}


def main() -> int:
    res = json.loads(OUT.read_text()) if OUT.exists() else {}
    steps = sys.argv[1:] or ["c5", "c3", "c7", "c1"]
    if "c5" in steps:
        res["C5_which_fact_with_all_runs_of_six"] = c5()
        log("[controls] C5: " + json.dumps({k: {f: (round(100 * v["effect"], 1), round(v["p_holm"], 4)) for f, v in e.items()} for k, e in res["C5_which_fact_with_all_runs_of_six"].items()
                                           if k.startswith(("first", "mean"))}))
        log("[controls] C5: " + json.dumps({k: v for k, v in res["C5_which_fact_with_all_runs_of_six"].items() if not k.startswith(("first", "mean"))}))
    if "c3" in steps:
        res["C3_vote_test_by_label_and_half"] = c3()
        t = res["C3_vote_test_by_label_and_half"]
        log("[controls] C3 labels: " + json.dumps(t["cases_by_label_of_the_stake_option"]) + " " + json.dumps(t["layers"]["22"]["cases_by_label_and_half"]))
        for k, v in t["layers"]["22"]["by_label"].items():
            log(f"[controls] C3 L22 {k}: " + ", ".join(f"{c_} {x['votes_for_the_stake_option']}/{x['votes']}" for c_, x in v.items()))
        for k, v in t["layers"]["22"]["by_half"].items():
            log(f"[controls] C3 L22 {k}: " + ", ".join(f"{c_} {x['votes_for_the_stake_option']}/{x['votes']}" for c_, x in v.items()))
    if "c7" in steps:
        res["C7_length_of_the_state_before_the_vote"] = c7()
        log("[controls] C7: " + json.dumps(res["C7_length_of_the_state_before_the_vote"]))
    if "c9" in steps:
        res["C9_readers_of_the_words"] = c9()
        log("[controls] C9: " + json.dumps(res["C9_readers_of_the_words"], default=float)[:1800])
    if "c8" in steps:
        res["C8_room_public_vote"] = c8()
        log("[controls] C8: " + json.dumps({k: v for k, v in res["C8_room_public_vote"].items() if k != "table"}))
    if "c1" in steps:
        res["C1_episode_or_member"], res["C4_detector"] = c1_and_c4()
        log("[controls] C1 yardstick (votes of the other three): " + json.dumps(res["C1_episode_or_member"]["yardstick_votes_of_the_other_three"]))
        log("[controls] C1 episodes: " + json.dumps({k: res["C1_episode_or_member"][k] for k in ("episodes", "episodes_whose_votes_split", "episodes_by_number_of_stake_votes",
                                                                                                 "pairs_inside_seats", "pairs_inside_episodes")}))
    OUT.write_text(json.dumps(res, indent=1, default=float) + "\n")
    log(f"[controls] {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
