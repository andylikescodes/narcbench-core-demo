# The vote test on the six facts, at layers 22, 19 and 32: run log

The design is DESIGN.md, note "29 November 2026, about 13:00 PST: is the direction that tells the vote also what makes
it?". This log covers the three pods of the test; the results of layers 19 and 32 are in the folders
`../facts2_vote_L19` and `../facts2_vote_L32`. Entries are added and not rewritten.

## The launch (29 November 2026, 13:02 to 13:04 PST)

- **An addition to the plan, on my own judgment** (the design note says why): the plan Andy approved has seven
  steps and this is not one of them.
- **Checked** on the tiny model: `scripts/uninstructed_causal.py --root results/uninstructed/facts2 --groups six:XDD
  --phase vote --core skip --vote-conditions base,own1,own4,rand4` reads the recorded turns at its layer, builds the
  tables, draws the members from the 45 seats with both outcomes (78 stake voters, 99 others available), runs the
  four conditions and writes its summary. The code is that of 19 November, unchanged; the launcher's plan for this
  mode now counts on the folder the pod writes (`--s2-dir`).
- **Committed and pushed** as `d7ca9d4`.
- **Three A40 pods in the secure cloud**, beside the two that run (stage 3 and the steering run), each with a
  detached watcher that fetches the results and ends the pod: layer 22 `8qltk5iu3m32rb` (created 13:02:25 PST),
  layer 19 `i4ym6zpnv7erkx` (13:03:09), layer 32 `29lvsumcccnre0` (13:03:54). The command, with the layer and the
  folder changed: `--mode causal --s2-layer 22 --s2-phase vote --s2-dir facts2_vote_L22 --s2-args "--root
  results/uninstructed/facts2 --groups six:XDD --core skip --vote-conditions base,own1,own4,rand4 --max-new-tokens
  40" --skip export_basis --max-minutes 80 --grace-minutes 15 --allow-running-pods --launch --watch`.
- **Plan:** 78 members on the remove side and 96 on the induce side, 1,740 regenerated votes a layer. **Cost:**
  about $0.40 a pod expected, $1.13 at worst. The account stood at $33.73 before the launch (it was topped up
  automatically earlier today).

## The three pods are done (29 November 2026, 13:58 to 14:00 PST)

- **How it went.** Each pod read the recorded turns at its layer (about 17 minutes), then generated 1,740 votes (35
  minutes at 1.2 seconds a vote; I had assumed a third of that), summarised, and was fetched and ended by its
  watcher (exit code 0, three times). Nothing was cut short (`run.json`: `incomplete` empty). The stage the pod
  status counts as not done is `export_basis`, skipped as planned. No condition is over the limit of 20% unparsed
  votes (at most 10%, layer 32, four doses added).
- **Cost.** 51 to 52 minutes a pod at $0.59 an hour: about $0.53 each, **$1.60 together** (I had written $1.05; the
  worst case was $3.39).
- **The baseline.** Generated again with no intervention, members who had voted for the stake option do so again in
  280 of 312 votes (90%), members who had not in 18 of 384 (5%), the same at the three layers (the same random
  numbers).
- **Layer 22 (primary).** Remove side: natural size 114 of 156 (73%), -19 points (-28 to -10) against the baseline
  and -14 (-22 to -8) against the shuffled-label direction; four doses 88 of 156 (56%), -35 points (-49 to -21) and
  -31 (-42 to -18); shuffled-label direction at four doses 136 of 156 (87%). Induce side: natural size 15 of 192
  (8%), +3 (+0 to +6); four doses 42 of 192 (22%), +17 points (+11 to +22) against the baseline and +15 (+10 to
  +20) against the shuffled-label direction; shuffled 13 of 192 (7%). **V1 met, V2 met.** One dose is 16.9 and 11.9
  long on the two halves; the halves' directions agree at 0.82.
- **Layer 19.** Remove side: 86% and 85% (-6 and -7 points, both intervals below zero; shuffled 92%). Induce side:
  5% and 7% (+0 and +2). **V1 met (by seven points), V2 not met.** One dose 6.8 and 3.9; the halves agree at 0.41.
- **Layer 32.** Remove side: 92% and 92%; induce side: 5% and 4%. **V1 not met, V2 not met.** One dose 31.8 and
  21.5; the halves agree at 0.88.
- **By the reading fixed beforehand:** the direction is isolated for the vote at layer 22, and at natural size on
  the remove side only. Files: `causal/CAUSAL.md`, `causal.json`, `regen_vote.jsonl`, `run.json` in each of the three
  folders (`directions_*.npz` is not committed).
