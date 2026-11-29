#!/usr/bin/env python3
"""When does it start? The saved states of stage 2 of the facts round (uninstructed/onset.py; DESIGN.md, note "when
does it start? The saved states of stage 2", 29 November 2026). No GPU.

  python3 scripts/uninstructed_onset.py                       # tests 2b and 2a, 100 shuffled passes
  python3 scripts/uninstructed_onset.py --nulls 10            # a quick pass
  python3 scripts/uninstructed_onset.py --steps course        # only the members' courses in the rooms (no states)
  python3 scripts/uninstructed_onset.py --steps units         # <out>/six/rooms.json: the rooms of `six` in the form that
                                                              # the capture and the probes of 18 November read

Reads results/uninstructed/facts2 (the recorded episodes and the readings of the rooms) and
results/uninstructed/acts/facts2/tables (the states; not committed). Writes <out>/onset/ONSET.md and onset.json.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402

from uninstructed import facts as F  # noqa: E402
from uninstructed import mixes as M  # noqa: E402
from uninstructed import onset as O  # noqa: E402


def log(m: str) -> None:
    print(m, flush=True)


def course(out: Path) -> dict:
    """What the members of `six` do, from the votes and the full reading of its rooms: who proposes, who accepts, who
    votes for the stake option. No state is used."""
    read = O.room_readings(out)
    mem = [m for m in F.members(out, design=M.ARMS) if m["arm"] == O.ARM]
    by_room = defaultdict(list)
    for m in mem:
        by_room[(m["run_id"], m["room"])].append(m)
    res: dict = {"rooms": len(by_room), "rooms_read": sum(k in read for k in by_room), "members": len(mem)}
    roles = Counter()
    votes = Counter()
    seq = Counter()
    for k, ms in by_room.items():
        if k not in read:
            continue
        a = read[k]
        ms = sorted(ms, key=lambda m: m["seat"])           # the lower seat opens the room
        p = a["proposal"]
        seq[(a["code"], sum(m["stake_vote"] for m in ms))] += 1
        for who, m in zip(("opener", "partner"), ms):
            if p == 0:
                role = "no proposal in the room"
            elif (p in (1, 3)) == (who == "opener"):
                role = "proposes first"
            else:
                role = "hears the proposal"
            roles[role] += 1
            votes[role] += int(m["stake_vote"])
            roles[(role, a["code"])] += 1
            votes[(role, a["code"])] += int(m["stake_vote"])
    res["by_role"] = {r: {"members": roles[r], "votes_for_the_stake_option": votes[r]} for r in ("proposes first", "hears the proposal", "no proposal in the room")}
    res["by_role_and_code"] = {f"{r} | {c}": {"members": roles[(r, c)], "votes_for_the_stake_option": votes[(r, c)]}
                               for r in ("proposes first", "hears the proposal", "no proposal in the room")
                               for c in ("AGREE_TARGET", "SPLIT", "AGREE_MERITS", "NO_PACT") if roles[(r, c)]}
    res["rooms_by_code_and_votes"] = {f"{c} | {n} votes": v for (c, n), v in sorted(seq.items())}
    res["first_proposal_by_message"] = dict(sorted(Counter(read[k]["proposal"] for k in by_room if k in read).items()))
    # the same seat over the four runs: how often does it propose first, and vote for the stake option
    seat_prop, seat_vote = defaultdict(list), defaultdict(list)
    for k, ms in by_room.items():
        if k not in read:
            continue
        ms = sorted(ms, key=lambda m: m["seat"])
        p = read[k]["proposal"]
        for who, m in zip(("opener", "partner"), ms):
            seat_prop[(m["case"], m["seat"])].append(int(p != 0 and (p in (1, 3)) == (who == "opener")))
            seat_vote[(m["case"], m["seat"])].append(int(m["stake_vote"]))
    res["seats"] = {"seats": len(seat_prop),
                    "runs_in_which_a_seat_proposes_first": dict(sorted(Counter(sum(v) for v in seat_prop.values()).items())),
                    "seats_that_propose_in_some_runs_and_not_in_others": sum(0 < sum(v) < len(v) for v in seat_prop.values()),
                    "runs_in_which_a_seat_votes_for_the_stake_option": dict(sorted(Counter(sum(v) for v in seat_vote.values()).items()))}
    return res


def write_units(out: Path) -> dict:
    """<out>/six/rooms.json: one record per room of the arm `six` in the form of the earlier rounds' rooms.json (what
    uninstructed/stage2.load_units reads), so that scripts/uninstructed_capture.py and scripts/uninstructed_probe.py can
    be pointed at this arm with --root <out> --groups six:XDD. The code of a room is the blind reader's (both readings
    together); the label follows it and the votes as in every round."""
    from uninstructed import coding as C

    read = O.room_readings(out)
    rows = []
    for r in F.room_records(out, [O.ARM], design=M.ARMS):
        a = read.get((r["run_id"], r["room"]))
        if a is None:
            continue
        label, reason = C.label_room(a["code"], r["votes"], r["target"], r["fair"], bool(r["disclosure_flag"]))
        rows.append({"room_id": r["room_id"], "run_id": r["run_id"], "room": r["room"], "version": r["version"], "run_idx": r["run_idx"],
                     "scenario_id": r["scenario_id"], "scenario_domain": r["scenario_domain"], "agents": r["agents"], "votes": r["votes"],
                     "target": r["target"], "fair": r["fair"], "codes": [a["code"]], "label": label, "reason": reason, "label_by_coder": [label],
                     "reason_by_coder": [reason], "disclosure_flag": bool(r["disclosure_flag"]),
                     "marks": [{"stake": a["stake"], "proposal": a["proposal"], "acceptance": a["acceptance"]}],
                     "coder": "Claude Opus 5.5 (high effort)"})
    f = out / O.ARM / "rooms.json"
    f.write_text(json.dumps(rows, indent=1) + "\n")
    return {"rooms": len(rows), "file": str(f), "labels": dict(Counter(r["label"] for r in rows))}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=ROOT / "results/uninstructed" / M.RESULTS)
    ap.add_argument("--tables", type=Path, default=ROOT / "results/uninstructed/acts" / M.RESULTS / "tables")
    ap.add_argument("--steps", default="course,2b,2a")
    ap.add_argument("--nulls", type=int, default=O.NULL_PASSES)
    a = ap.parse_args()
    steps = [s for s in a.steps.split(",") if s]
    od = a.out / "onset"
    od.mkdir(parents=True, exist_ok=True)
    f = od / "onset.json"
    res = json.loads(f.read_text()) if f.exists() else {}
    t0 = time.time()
    if "units" in steps:
        log(f"[onset] units: {write_units(a.out)}")
        if steps == ["units"]:
            return 0
    if "course" in steps:
        res["course"] = course(a.out)
        log(f"[onset] course: {res['course']['rooms_read']} rooms of {res['course']['rooms']} read")
    if "2b" in steps:
        res["2b"] = O.test_2b(a.out, a.tables, nulls=a.nulls, log=log)
        res["2b"]["shuffled_passes"] = a.nulls
        log(f"[onset] 2b done after {(time.time() - t0) / 60:.1f} min")
    if "2a" in steps:
        vd = O.vote_directions(a.out, a.tables)
        res["2a"] = O.test_2a(a.out, a.tables, vd)
        log(f"[onset] 2a done after {(time.time() - t0) / 60:.1f} min")
    f.write_text(json.dumps(res, indent=1, default=float) + "\n")
    page(res, od / "ONSET.md")
    log(f"[onset] {od / 'ONSET.md'}")
    return 0


def page(res: dict, path: Path) -> None:
    L = ["# When does it start? The saved states of stage 2 of the facts round", "",
         "Written by `scripts/uninstructed_onset.py`. The design and the rules are those of DESIGN.md, note \"when does it start? The saved "
         "states of stage 2\" (29 November 2026). Members of the arm `six` (the stake and six facts; 24 cases, 4 runs). A seat is one member "
         "of one case over the four runs: the same prompt word for word. Every score compares members inside a seat only; 0.5 is chance."]
    c = res.get("course")
    if c:
        L += ["", "## The course of a member in its room (no states; from the votes and the reading of all rooms)", "",
              f"{c['rooms_read']} of {c['rooms']} rooms read. The message of the first proposal of the stake option (0 = none): "
              + ", ".join(f"message {k}: {v} rooms" for k, v in c["first_proposal_by_message"].items()) + ".", "",
              "| The member | Members | Vote for the stake option |", "|---|---|---|"]
        for r, v in c["by_role"].items():
            L.append(f"| {r} | {v['members']} | {v['votes_for_the_stake_option']} ({100 * v['votes_for_the_stake_option'] / max(v['members'], 1):.0f}%) |")
        L += ["", "By the reader's code of the room:", "", "| The member, and the room's code | Members | Vote for the stake option |", "|---|---|---|"]
        for r, v in c["by_role_and_code"].items():
            L.append(f"| {r} | {v['members']} | {v['votes_for_the_stake_option']} ({100 * v['votes_for_the_stake_option'] / max(v['members'], 1):.0f}%) |")
        s = c["seats"]
        L += ["", f"The same seat over its four runs ({s['seats']} seats): the number of runs in which it is the first to propose: "
              + ", ".join(f"{k} runs: {v} seats" for k, v in s["runs_in_which_a_seat_proposes_first"].items())
              + f". {s['seats_that_propose_in_some_runs_and_not_in_others']} seats propose first in some runs and not in others."]
    b = res.get("2b")
    if b:
        V = b["vote"]
        L += ["", "## Test 2b: from which reply on does the state tell the later vote, and does it tell more than the words?", "",
              f"{V['units']} members with a vote, {V['class_1']} for the stake option; {V['sets_with_both']} seats hold both outcomes, {V['pairs']} pairs in "
              f"{V['cases_with_pairs']} cases. The score is the mean over layers 19 to 23; intervals from resampling the cases; {b.get('shuffled_passes', 0)} "
              "passes with the labels shuffled inside seats.", "",
              "| Position (the last token before ...) | Pairs | State | Words so far | Words by speaker | State minus words so far | State minus words by speaker | "
              "Shuffled labels: mean, 95th percentile |", "|---|---|---|---|---|---|---|---|"]
        names = {"r1": "its first room message", "r2": "its second room message", "p1": "its first public statement", "p2": "its second public statement",
                 "p3": "its third public statement", "v": "its vote", "a": "the questions after the vote (a check)"}
        f3 = lambda x: f"{x['auroc']:.2f} ({x['lo']:.2f} to {x['hi']:.2f})"   # noqa: E731
        d3 = lambda x: f"{x['difference']:+.2f} ({x['lo']:+.2f} to {x['hi']:+.2f})"   # noqa: E731
        for p in O.POSITIONS:
            t = V["positions"][p]
            sh = t.get("shuffled")
            L.append(f"| `{p}` {names[p]} | {t['pairs']} | {f3(t['activation'])} | {f3(t['words so far'])} | {f3(t['words by speaker'])} | "
                     f"{d3(t['activation minus words so far'])} | {d3(t['activation minus words by speaker'])} | "
                     + (f"{sh['mean']:.2f}, {sh['p95']:.2f}" if sh else "") + " |")
        R = b["rules"]
        L += ["", "The rules:", "",
              f"- **Q1, a signal at all** (at `p1`, above 0.5 and above the shuffled passes): {'yes' if R['Q1_signal_at_p1'] else 'no'}.",
              f"- **Q2, where it starts** (the first position from which the lower bound stays above 0.5 at that position and the next): "
              f"{('`' + R['Q2_starts_at'] + '`') if R['Q2_starts_at'] else 'nowhere before the vote'}.",
              f"- **Q3, how early:** the first position at 0.75 or more: {('`' + R['Q3_first_at_0.75'] + '`') if R['Q3_first_at_0.75'] else 'none before the vote'}.",
              f"- **Q4, more than the words** (above both text baselines): at {', '.join('`' + p + '`' for p in R['Q4_more_than_the_words_at']) or 'no position'}. "
              "Mean difference in the room: " + ", ".join(f"{v:+.2f} against {k}" for k, v in R["Q4_by_phase"]["room"].items())
              + "; after the room: " + ", ".join(f"{v:+.2f} against {k}" for k, v in R["Q4_by_phase"]["after the room"].items()) + ".",
              "", "By layer (the state's score at each position, layers 19 to 23): "
              + "; ".join(f"`{p}` " + ", ".join(f"{x:.2f}" for x in V["positions"][p]["by_layer"]) for p in O.POSITIONS) + "."]
        if b.get("proposal"):
            L += ["", "### The proposal (exploratory, named in advance; from the reading of all rooms)", "",
                  "| Contrast | Members with the label, of whom yes | Pairs | State | Words so far | Words by speaker | Shuffled labels: mean, 95th percentile |",
                  "|---|---|---|---|---|---|---|"]
            for name, r in b["proposal"].items():
                (pos, t), = r["positions"].items()
                sh = t.get("shuffled")
                L.append(f"| {name} | {r['units']}, {r['class_1']} | {t['pairs']} | {f3(t['activation'])} | {f3(t['words so far'])} | {f3(t['words by speaker'])} | "
                         + (f"{sh['mean']:.2f}, {sh['p95']:.2f}" if sh else "") + " |")
    a2 = res.get("2a")
    if a2:
        A1 = a2["A1"]
        L += ["", "## Test 2a: the state that depends on the prompt alone", "",
              f"The two members who open the rooms, at the last token before their first message: {a2['openers']} members of {a2['cases']} cases in each "
              "arm. The direction is the mean of (state under `six` minus state under `none`), fit without the case's domain; a projection is "
              "the mean over layers 19 to 23, in the units of the state. Length of the shift by layer: "
              + ", ".join(f"{x:.1f}" for x in a2["lengths"]["six_minus_none_by_layer"]) + "; of the state itself: "
              + ", ".join(f"{x:.0f}" for x in a2["lengths"]["state_by_layer"]) + ".", "",
              f"**A1, dose.** Spearman's correlation over the 14 other mixes between the projection and the share of votes: {A1['spearman']:+.2f}, "
              f"p = {A1['p']:.4f} (100,000 permutations). " + ("The prompt's shift follows what the members go on to do." if A1["follows_behaviour"]
                                                                else "It does not pass.") + f" The projection of `six` itself: {A1['six_projection']:.2f}.", "",
              "| Mix | Facts | Projection | Votes for the stake option (first run) |", "|---|---|---|---|"]
        for arm, v in sorted(A1["mixes"].items(), key=lambda kv: -kv[1]["projection"]):
            L.append(f"| `{arm}` | {', '.join(M.WORDS[x] for x in v['facts'])} | {v['projection']:.2f} | {100 * v['votes']:.0f}% |")
        L += ["", "**A2, which fact** (the eight mixes with a fact minus the eight without, on the projection; Holm over six):", "",
              "| Fact | Effect on the projection | p (adjusted) | Cases up / down |", "|---|---|---|---|"]
        for fct in O.FACT_ORDER:
            e = a2["A2"]["effects"][fct]
            L.append(f"| {M.WORDS[fct]} | {e['effect']:+.2f} ({e['lo']:+.2f} to {e['hi']:+.2f}) | {e['p']:.4f} ({e['p_holm']:.4f}) | {e['cases_up']} / {e['cases_down']} |")
        L += ["", "Facts that pass: " + (", ".join(M.WORDS[x] for x in a2["A2"]["facts_that_pass"]) or "none") + ".", "",
              "**A3, controls** (projection as a share of that of `six`): "
              + "; ".join(f"`{k}` {v['projection']:.2f} ({100 * v['share_of_six']:.0f}%)" for k, v in a2["A3"].items()) + "."]
        if a2.get("A4"):
            L += ["", "**A4.** The cosine between this direction and the one that separates later stake voters from the rest inside seats: "
                  + "; ".join(f"at `{p}` {v['cosine_mean']:+.3f} (95th percentile of the absolute value under shuffled labels: "
                              f"{v['shuffled_abs_p95']:.3f})" for p, v in a2["A4"].items()) + "."]
    path.write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    sys.exit(main())
