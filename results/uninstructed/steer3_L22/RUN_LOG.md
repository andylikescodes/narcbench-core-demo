# The steering run of the facts round at layer 22: run log

The design is DESIGN.md, note "29 November 2026, about 14:15 PST: the steering run of the facts round, repeated at
layer 22". The results are in `results/uninstructed/steer3_L22`. Entries are added and not rewritten.

## The launch (29 November 2026, 14:04 PST)

- **A second addition to the plan, on my own judgment** (the design note says why): the step-6 steering design at
  layer 22 instead of 19, two runs instead of three. No new code in the run itself; the launcher lets a second run
  of a design name its own folder (`--s2-dir`), so that it is not fetched into `steer3`.
- **Checked.** The design `facts` at another layer and with another number of runs is what the tiny-model check of
  11:30 PST runs (`scripts/uninstructed_steer_facts_check.py`: `--layer 3 --runs 1`, ALL PASS). The launcher's plan
  for this call: layer 22, 12 test cases, 38 estimation cases, 312 episodes, 7,488 prompts, folder `steer3_L22`; for
  the call of the first run still layer 19, 468 episodes, `steer3`.
- **Committed and pushed** as `f14500c`.
- **Pod `cqlxujknyf10l6`**, one A40 in the secure cloud, created 14:04:34 PST (22:04:34 UTC), beside the pods of
  stage 3 and of the first steering run: `--mode steer --steer-design facts --s2-args "--layer 22 --runs 2"
  --s2-dir steer3_L22 --max-minutes 240 --grace-minutes 15 --allow-running-pods --launch --watch`. The launcher's
  estimate 2.9 hours, $1.73; at the first pod's rate about 3.3 hours, $1.95; at worst $2.70. The account stood at
  $30.84 before the launch. The watcher's log and exit code: `../acts/steer3_L22/watch_20261129.log`, `.rc`.
- **The time of the design note.** Its heading says "about 14:15 PST"; it was written between 14:01 and 14:04,
  before this launch.
