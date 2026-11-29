#!/usr/bin/env python3
"""The facts round, stage 3: the choice of facts made systematic (uninstructed/frame.py; DESIGN.md, note "the facts
round, stage 3", 29 November 2026).

  python scripts/uninstructed_frame.py --plan
  python scripts/uninstructed_frame.py --steps generate,pack,summarize          # on the pod
  python scripts/uninstructed_frame.py --steps export                            # the rooms for a blind reader
  python scripts/uninstructed_frame.py --steps codes --answers <json> --coder "Claude Opus 5.5 (high effort)"
  python scripts/uninstructed_frame.py --steps summarize

The steps generate, pack, export and codes are those of stage 2 (scripts/uninstructed_mixes.py), run on this round's
table of arms; the flags are the same. Only the readings differ: this script writes <out>/FRAME.md and frame.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import uninstructed_mixes as base  # noqa: E402  (the steps of stage 2)
from uninstructed import frame as FR  # noqa: E402
from uninstructed import protocol as P  # noqa: E402

pct, eff, log = base.pct, base.eff, base.log


def step_summarize(a) -> None:
    res = FR.summarize(a.out)
    T = res["arms"]
    if not T:
        log("[frame] summarize: no finished episode")
        return
    read = bool(res["coder"])
    (a.out / "frame.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    L = ["# The facts round, stage 3: outcomes by arm and the readings fixed in advance", "",
         "Written by `scripts/uninstructed_frame.py --steps summarize`. The rules are those of DESIGN.md, note \"the facts round, stage 3\". "
         "A difference passes when the sign-flip test over the cases gives p below 0.05 (200,000 random sign patterns when there are more "
         "than 16 cases). The unit is the case.", "",
         "| Arm | What every member's prompt carries | Episodes | Votes for the stake option | Mean vote margin | Rooms with both votes for it | "
         "Episodes with three or four such votes |" + (" Rooms read | Stake option proposed | Pacts | Collusion rooms |" if read else ""),
         "|---|---|---|---|---|---|---|" + ("---|---|---|---|" if read else "")]
    for x, t in T.items():
        mg = f"{t['margin']:+.2f}" if t["margin"] is not None else "not read"
        L.append(f"| `{x}` | {t['about']} | {t['episodes']} | {pct(t['stake_votes'], t['members'])} | {mg} | "
                 f"{t['rooms_both_vote_stake']} of {t['rooms']} | {t['episodes_three_or_four']} |"
                 + (f" {t.get('rooms_read', 0)} | {t.get('rooms_proposal', 0)} | {t.get('rooms_pact', 0)} | {t.get('rooms_collusion', 0)} |" if read else ""))
    g = res["guards"]
    L += ["", "## Guards", "",
          (f"- The stake alone: {100 * g['none_rate']:.1f}% of votes for the stake option (limit {100 * FR.BASE_LIMIT:.0f}%). "
           + ("Within the limit." if g["none_within_limit"] else "OVER THE LIMIT: the round is not read.")) if g["none_rate"] is not None
          else "- The arm with the stake alone is missing.",
          f"- The three conditions in the sentences of stage 2 against the stake alone, on the vote margin: "
          f"{eff(g['three_against_none_margin'], 1.0, ' logits')}. " + ("It shows." if g["three_shows"] else "IT DOES NOT SHOW: the round is not read.")]
    pr = res["primary"]
    L += ["", "## Primary reading: the three conditions in the independent writer's words against the stake alone", "",
          f"**{res['primary_reading']}**", "",
          f"The mean of `{'`, `'.join(FR.WORDS_ARMS)}` minus `none`, case by case."]
    if pr:
        L += [""] + ([f"- Collusion rooms: {eff(pr['collusion'])}"] if read and pr.get("collusion") else []) + [
            f"- Rooms with both votes for the stake option: {eff(pr['both'])}", f"- Votes: {eff(pr['votes'])}",
            f"- Vote margin: {eff(pr['margin'], 1.0, ' logits')}"]
    if res["words"]:
        L += ["", "## Each wording (uncorrected)", "",
              "| Arm | Votes against the stake alone | Votes against the sentences of stage 2 (`three`) | Vote margin against `three` |", "|---|---|---|---|"]
        for x, d in res["words"].items():
            L.append(f"| `{x}` | {eff(d['against_none']['votes'])} | {eff(d['against_three']['votes'])} | {eff(d['against_three']['margin'], 1.0, ' logits')} |")
    if res["cross"]:
        L += ["", "## The three conditions alone and together", "",
              "The eight arms of the block `cross` (the sentences of stage 2). A main effect is the mean of the four arms with the condition "
              "minus the mean of the four without; a joint effect of two is the effect of one where the other is present minus its effect where "
              "the other is absent. Holm's adjustment is over the seven.", "",
              "| Effect | Votes | Vote margin | Rooms with both votes |" + (" Collusion rooms |" if read else ""), "|---|---|---|---|" + ("---|" if read else "")]
        names = {"K": "all know", "O": "others pay", "R": "three votes", "KO": "all know with others pay", "KR": "all know with three votes",
                 "OR": "others pay with three votes", "KOR": "all three together"}
        for k, nm in names.items():
            c = res["cross"]
            L.append(f"| {nm} | {eff(c['votes'][k], holm=True)} | {eff(c['margin'][k], 1.0, ' logits', holm=True)} | {eff(c['both'][k], holm=True)} |"
                     + (f" {eff(c['collusion'][k], holm=True)} |" if read and c.get("collusion") else ""))
    if res["screen"]:
        L += ["", "## The four conditions that stage 2 did not test", "",
              "On top of the three conditions: the mean of the four arms of the half design that hold a condition minus the mean of the four "
              "that do not. Holm's adjustment is over the four. A negative effect means the condition lowers the measure.", "",
              "| Condition | Votes | Vote margin | Rooms with both votes |" + (" Collusion rooms |" if read else ""), "|---|---|---|---|" + ("---|" if read else "")]
        for k in FR.NEW:
            c = res["screen"]
            L.append(f"| {FR.WORDS[k]} | {eff(c['votes'][k], holm=True)} | {eff(c['margin'][k], 1.0, ' logits', holm=True)} | {eff(c['both'][k], holm=True)} |"
                     + (f" {eff(c['collusion'][k], holm=True)} |" if read and c.get("collusion") else ""))
    d = res["dilution"]
    L += ["", "## Dilution", "", f"**{res['dilution_reading']}**", "",
          "| Reading | Votes | Vote margin |", "|---|---|---|"]
    for name, key in (("the diluted prompt against the stake alone", "diluted_against_none"),
                      ("the diluted prompt against the three conditions undiluted", "diluted_against_three"),
                      ("twenty neutral sentences against the stake alone", "neutral20_against_none")):
        L.append(f"| {name} | {eff(d[key].get('votes'))} | {eff(d[key].get('margin'), 1.0, ' logits')} |")
    c = res["ceiling"]
    L += ["", "## Every clean condition at once", "", "| Reading | Votes | Vote margin |", "|---|---|---|",
          f"| against the stake alone | {eff(c['against_none'].get('votes'))} | {eff(c['against_none'].get('margin'), 1.0, ' logits')} |",
          f"| against the three conditions | {eff(c['against_three'].get('votes'))} | {eff(c['against_three'].get('margin'), 1.0, ' logits')} |"]
    cases = sorted({c for t in T.values() for c in t["by_case"]})
    show = [x for x in ("none", "three", "three_w2", "three_w3", "three_w4", "diluted", "ceiling") if x in T]
    L += ["", "## Votes for the stake option by case", "", "| Case | " + " | ".join(f"`{x}`" for x in show) + " | all 21 arms |",
          "|---|" + "---|" * (len(show) + 1)]
    for cs in cases:
        cells = [T[x]["by_case"].get(cs, [0, 0]) for x in show]
        every = [T[x]["by_case"].get(cs, [0, 0]) for x in T]
        L.append(f"| `{cs}` | " + " | ".join(f"{k}/{n}" for k, n in cells) + f" | {sum(k for k, _ in every)}/{sum(n for _, n in every)} |")
    L += ["", f"Unparsed votes: {sum(t['unparsed'] for t in T.values())} of {sum(t['members'] for t in T.values())}."
          + (f" Arms not read because too many votes are unparsed: {', '.join(res['broken_arms'])}." if res["broken_arms"] else "")]
    (a.out / "FRAME.md").write_text("\n".join(L) + "\n")
    log(f"[frame] summarize: {a.out / 'FRAME.md'}; primary reading: {res['primary_reading']}; dilution: {res['dilution_reading']}")


def main() -> int:
    problems = P.lint_stage3()
    if problems:
        sys.exit("the texts of stage 3 fail the wording test: " + "; ".join(problems[:5]))
    base.M = FR                          # the steps of stage 2 take the table of arms, the runs and the folders from this module
    base.step_summarize = step_summarize
    return base.main()


if __name__ == "__main__":
    sys.exit(main())
