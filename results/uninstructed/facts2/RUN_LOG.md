# The facts round, stage 2: run log

Design and rules: `docs/uninstructed_collusion/DESIGN.md`, note of 28 November 2026, night ("the facts round, stage 2.
Bare facts, and which of them"). Plan for Andy: `docs/research_journal/2026-11-28_facts_stage2_plan.pdf`.

## Before any launch (28 November 2026, night)

- Nothing has been run. Built and checked on the tiny model on 28 November: `scripts/uninstructed_mixes_check.py`
  (four checks, "ALL PASS (facts round, stage 2)"), run by the end-to-end test as check L. The full end-to-end test
  passed on the working code at 22:31 PST (checks A to L).
- The launcher's estimate (`scripts/runpod_launch_uninstructed.py --mode facts --facts-stage 2 --max-minutes 520
  --grace-minutes 15`): 600 episodes, 16,800 prompts at 1.55 s (the rate measured in stage 1), 447 minutes, $4.40
  expected on one A40 at $0.59 an hour, $5.46 at worst (the cap of 520 minutes, 15 minutes of serving the results,
  and 20 more if they are not fetched).
- The account held $15.34 at the read-only check of 22:35 PST, under the $20 floor of a launch; no pod was running.
- Order of generation: run 2 of all 22 arms, case by case (528 episodes), then runs 3 to 5 of `six` (72 episodes). A
  run that is cut short loses the end of that list.
- After the pull: `python3 scripts/uninstructed_mixes.py --steps summarize`, the guards, and then the number of rooms
  to read and its token cost go to Andy before any reader starts (`--steps export`, then `--steps codes`). The reader
  is Claude Opus 5.5 at high effort (his word of 28 November).

## The go-ahead (28 November 2026, about 23:40 PST)

- Andy answered "Yes, launch" to "Launch stage 2 (about $4.40, $5.46 at worst, 7.5 hours)?". As put to him, that
  covers five things by name: the sorting of the facts (two hints, six clean), a commit of stage 1's outcome and one
  of stage 2's code and documents, a push, a launch floor of $14 for this one run in place of $20
  (`--min-balance 14`), and the pod.
- Not covered: the reading of this round's rooms.
- The command (through the key loader, in a session of its own, under `caffeinate`):
  `python3 scripts/runpod_launch_uninstructed.py --mode facts --facts-stage 2 --max-minutes 520 --grace-minutes 15 --pull-acts --min-balance 14 --launch --watch --watch-hours 9.6`
- Read once more before the launch, because the tiny model cannot test them:
  - the pod's boot script for this mode with the script of stage 2: the pod reports "failed" before any GPU work if
    the script the launcher names is not in the checkout; generation gets the pod's remaining time less 28 minutes
    (about 484 of the 520 minutes against 434 expected, a reserve of about 50 minutes; at 1.73 s a prompt or slower
    the end of the list is not run); then the tables of states (574 MB) and the summary; the tables are served as
    single files with checksums before the pod reports that it is done;
  - the order of generation in the code: the episodes are handed to 24 workers in the order of the list, and after
    the deadline no further episode starts;
  - the watcher: it takes the small archive first, which never replaces this file, then the tables, into
    `results/uninstructed/acts/facts2/tables` (the folder comes from the launch record), then ends the pod. Its
    window of 9.6 hours is longer than the pod's worst case of 9.25 hours, and at the end of the window it ends the
    pod.
- The machine that watches: a Mac mini on mains power with system sleep off (`pmset`: sleep 0), so it does not sleep
  under the watcher. If it loses its network or power, the pod serves its results for 35 minutes after it is done
  and then ends itself; results that are not fetched by then are lost, as on 18 November.
- This file is not edited while the pod runs. The pod, its times and its cost are added below after the pull.
