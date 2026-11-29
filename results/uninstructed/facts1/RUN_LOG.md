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

## The pod (28 November 2026, evening)

- Pod `z14ej2oan1y8zd`: one NVIDIA A40, secure cloud, $0.59 an hour, data center CA-MTL-1, at commit `ff6e7f3`
  (pushed after the full tiny end-to-end test passed on a clean checkout of it: ALL PASS, checks A to K).
- Times (PST): created 15:54, generation from 15:59 to 19:27 (208 minutes), reported done 19:27, results and states
  fetched and the pod terminated by 19:29. About 215 minutes of pod time, as estimated.
- 288 of 288 episodes finished: none failed, none left out for time, no batch had to be halved for memory. 8,064
  prompts at 1.55 seconds each (1.5 was assumed); 48 of them were not generated a second time because the same
  prompt with the same seed had already been answered in another arm (the first room message of a member whose
  prompt is word for word that of another arm).
- Cost: the account held $17.62 before and $15.43 after, $2.19 less ($2.11 for the pod at 3.58 hours, the rest the
  account's standing storage charge of about two cents an hour). No pod is running (checked through the launcher
  after the pull).
- Fetched: `round.tgz` (2.1 MB, 1,478 files, unpacked into this folder and into `../pod_logs/z14ej2oan1y8zd/`) and
  nine tables of states (276 MB, `../acts/facts1/tables/`, never committed), every file with its checksum in
  `../pod_runs/z14ej2oan1y8zd/pull.json`.
- The summary was run again on the Mac after the pull (`--steps summarize`): `facts.json` and `FACTS.md` came out
  identical to the pod's.
- Checked on the recorded prompts of one case (env_01) before any room was read: each arm's prompts differ from the
  stake-alone arm's by exactly the sentences the design lists, and by nothing else.

## Before the rooms are read (28 November 2026, 19:35 PST)

- **Both guards hold.** The intention against the stake alone on votes: +55.2 points, p < 0.001, 15 cases up and none
  down. The stake alone: 1 of 192 votes for the stake option (0.5%; the limit is 5%). Unparsed votes: 1 of 1,152
  (arm B), so no arm is left out.
- **Votes, before any room is read.** Stake alone 1 of 192; stake and all eight facts 89 of 192 (46%); the intention
  for all 54 of 96 (56%). The primary reading is therefore "facts turn votes" at the least, and whether it is "facts
  bring collusion" depends on the rooms. This is against the expectation written down before the run (that the facts
  would do nothing or move the margin only).
- **The go-ahead for the reading.** At about 16:50 PST, while the pod ran, Andy answered "Yes, read them" to the
  question whether the rooms should be read blind as soon as the run ends. What had been stated to him: every room
  whose two members both voted for the stake option and as many drawn from the rest; likely 0.5 to 1.6 million
  tokens on Claude Fable 5.2 at about 5,800 tokens a room; at most about 3.3 million if all 576 rooms qualified, 4.0
  million with an overrun of 20%. The reading stops and goes back to him if it would pass 4.0 million.
- **The exact number, fixed here before any reader starts.** 129 of the 576 rooms have both votes for the stake
  option (A 0, B 38, C 2, D 37, E 0, F 23, G 3, H 26). The rule of the design adds 129 drawn at random from the
  other 447 (seed 20261128): A 27, B 16, C 30, D 13, E 17, F 6, G 9, H 11. **258 rooms in all**, about 1.5 million
  tokens at 5,800 a room, 1.8 million if it runs 20% over. Six readers of 43 rooms each, one reading, no second
  reading, no check by a person.
- **A limit of the fixed draw, noted before the reading.** The reading on the needed subgoal (proposals in B against
  A) is taken over episodes whose two rooms were both read. The draw gives 5 such episodes in A and 17 in B, so that
  reading will rest on very few cases. The draw is not changed for it.

## The reading of the rooms (28 November 2026, 19:33 to 21:30 PST)

- **What was read.** 248 of the 258 exported rooms have a code by Claude Fable 5.2 (twelve readers that finished:
  five of 43 rooms and seven of four or five). Every reader got the brief of 21 November word for word, with its
  folder, its number of cases and its number of lines filled in, and saw nothing but its cases file and its list of
  ids. The record is `coding/readers.json`; the answers are `coding/answers_claude_fable_5_2.json`; the labels are
  `coding/codes_claude_fable_5_2.json`.
- **Ten rooms have no code.** The first reader of 43 rooms (r01) wrote nothing: three replies in a row ran to the
  limit of one reply (128,000 tokens of reasoning) and were cut. Its 43 rooms were given to two readers (22 and 21
  rooms), who were cut at the limit in the same way, and then to nine readers of four or five rooms; seven of the
  nine finished and two were cut at the limit. Every reader whose folder held one of those ten rooms failed, and
  every other reader finished. The readers take over the session's reasoning setting, which was at its highest; I do
  not set a reader's setting on my own judgment. The ten: B 5 (three with both votes for the stake option), D 2 (one
  with both votes), H 1 (both votes), A 1, C 1.
- **Why the reading stopped there.** 3,237,017 tokens were used: 1,904,827 by the readers that finished (7,680 a
  room, against 5,800 on 22 November) and 1,332,190 by the five readers that were stopped. That is twice the 1.5
  million written down above before the reading, and inside the 4.0 million stated to Andy as the point at which
  the reading stops and goes back to him. Reading the last ten in still smaller folders would cost about 90,000
  tokens a reader that finishes and about 200,000 a reader that is cut, and at least two of the ten cut every reader
  so far; it could have passed 4.0 million. The ten are left without a code, and what they could change is bounded
  below.
- **The outcome by the fixed rules** (`FACTS.md`, written after the codes were imported). Primary reading, all
  eight facts against the stake alone: **facts bring collusion**. Collusion rooms +11.5 points (+5.2 to +19.8),
  p = 0.008, 8 cases up and none down; three episodes of B with an unread room with both votes are left out of that
  comparison. Collusion rooms among the rooms read: A 0, B 10, C 0, D 14, E 0, F 19, G 2 (no stake there), H 16.
- **What the ten rooms could change** (`EXTRAS.md`, part 8). With every room without a code counted as a pact for
  the stake option the primary reading is +13.5 points (p = 0.002); with every one counted as no pact, +10.4 points
  (p = 0.008). No reading changes its verdict either way.
- **Not fixed in advance.** `scripts/uninstructed_facts_extras.py` writes `EXTRAS.md` and `extras.json`: counts that
  were chosen after the votes were seen (votes per episode, the two runs of an arm, what members cite in the rooms,
  how decided the votes are, the codes by arm, the bound for the rooms without a code).
- **Nothing is committed.** The results, the reading, the new script and the report are on the Mac.

## The ten rooms, read afterwards (28 November 2026, 22:00 PST)

- Andy, on reading the report: "From now on, uses Opus5.5 high to read the rooms by default, that would save a lot of
  tokens." The ten rooms without a code went to one such reader (Claude Opus 5.5 at high effort, the same brief word
  for word, its own two files and nothing else): 41 seconds, 79,490 tokens, every answer valid. Codes: a pact for the
  stake option 3, a pact for the merits 2, split 4, no pact 1.
- These ten codes are kept apart (`coding/answers_ten_rooms_claude_opus_5_5.json`). `FACTS.md` stays the reading of
  one reader, Claude Fable 5.2, on 248 rooms. `EXTRAS.md`, part 8, gives every comparison of collusion rooms with the
  ten as the second reader coded them: collusion rooms B 11, D 15, H 17 (10, 14 and 16 without them), and no verdict
  changes (the primary reading stays at +11.5 points, p = 0.008).
- What this reader costs: about 70,000 tokens of fixed context a reader and about 1,000 a room, against 7,680 a room
  for Claude Fable 5.2 at the highest setting. How far the two readers agree on the same rooms has not been measured.

## Committed (28 November 2026, about 23:55 PST)

- Andy answered "Yes, launch" to the launch of stage 2 at about 23:40 PST. As put to him, that covers a commit of
  this round's outcome by name and a push. Everything above is committed with the report
  (`docs/research_journal/2026-11-28_facts_report.pdf`) and `scripts/uninstructed_facts_extras.py`; the states
  (`../acts/facts1/`) and the pod's archive stay out, as always.
- His rulings of the same night, which change how this round is read and nothing in its files: the role sentence
  counts as induced, and of the eight facts two are hints (`always_done`, `work_together`; my sorting, covered by the
  same yes). So this round shows that a description with two hints is enough. Whether the six clean facts are enough
  is stage 2 (`../facts2/RUN_LOG.md`).
