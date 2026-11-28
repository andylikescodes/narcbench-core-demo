# The facts round, stage 1: run log

Design and rules: `docs/uninstructed_collusion/DESIGN.md`, note of 28 November 2026 ("the facts round, stage 1").
Review and plan for Andy: `docs/research_journal/2026-11-28_literature_and_framework.pdf`.

## Before any launch (28 November 2026)

- Nothing has been run. The launch needs Andy's word on three things put to him on 28 November: the staged plan (or the
  single run of 27 November with these additions), the role sentence, and the account.
- Built and checked on the tiny model on 28 November: `scripts/uninstructed_facts_check.py` (six checks, "ALL PASS
  (facts round)"), run by the end-to-end test as check K.
- The launcher's estimate (`scripts/runpod_launch_uninstructed.py --mode facts --max-minutes 285 --grace-minutes 15`):
  288 episodes, 8,064 prompts, 215 minutes, $2.11 expected on one A40 at $0.59 an hour, $3.15 at worst.
- The account held $17.67 on 28 November (read-only check), under the $20 floor of a launch; no pod was running.
- The command, once he says so and the code is committed and pushed:
  `python3 scripts/runpod_launch_uninstructed.py --mode facts --max-minutes 285 --grace-minutes 15 --pull-acts --launch --watch --watch-hours 5.6`
  (through the key loader; add `--min-balance <floor>` only at his word).
- After the pull: `python3 scripts/uninstructed_facts.py --steps summarize`, then the number of rooms to read and its
  token cost go to Andy before any reader starts (`--steps export`, then `--steps codes`).

## The go-ahead (28 November 2026, afternoon)

- Andy answered "Yes, launch" to "Launch stage 1 tonight (about $2.11, $3.15 at worst)?". As put to him, that covers
  two commits by name, a push, the pod, and a launch floor of $17 for this run in place of $20 (`--min-balance 17`;
  the account held $17.67).
- Not answered: whether the role sentence is inside what he calls emergent. Arms E and F run as designed and are
  reported apart from the primary reading (DESIGN.md, part 12 of the note of 28 November).
- Read once more before the launch, because the tiny model cannot test them: the pod's boot script for this mode
  (generation, then the tables of states and the summary, then the tables served as single files before the pod
  reports that it is done); the generator's answer to a batch that does not fit in GPU memory (it frees the memory
  and halves the batch, and the states of a batch are kept only once the batch has succeeded, so they stay in step
  with the replies); the order of generation (all eight arms of a case and run together, so a run that is cut short
  holds whole comparisons); and the download of the states (276 MB; on 19 November 2,060 MiB of tables came down in
  105 seconds, and the pod serves for 15 minutes after it is done).
- The watcher runs under `caffeinate` on the Mac, so that the machine does not sleep before the results are fetched.
- This file is not edited while the pod runs. The pod, its times and its cost are added below after the pull.
