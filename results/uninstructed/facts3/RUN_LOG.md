# The facts round, stage 3: run log

The design is DESIGN.md, note "29 November 2026, about 11:15 PST: the facts round, stage 3". This file records what
was done, in order. Entries are added and not rewritten.

## Before the launch (29 November 2026, about 11:20 PST)

- **The go-ahead.** Andy, 29 November, about 10:50 PST: "Yes - start the work, and use today to push forward for the
  results to answer the questions I had proposed. Runpod should have auto - topup so no worries." How I read it is in
  DESIGN.md, note "the go-ahead for the plan, and how I read it": the plan's steps go ahead, the launch floor is this
  run's worst cost plus $1, and the commits and pushes a launch needs are covered.
- **The sentences.** An independent writer (a blind subagent on Claude Opus 5.5 at high effort; 69,428 tokens) wrote
  four wordings of seven conditions and 24 neutral sentences: `sentences/writer_brief.txt`,
  `sentences/writer_output.json`. Five blind judges (the same model and setting; 345,391 tokens) classified 83
  sentences as a description of the situation or as conduct: `sentences/judge_brief.txt`, `sentences/judge_key.json`,
  `sentences/judges.json`, `sentences/SENTENCES.md`. All five agree on all 83. Conduct: the two hints, the stated
  intention, the wish, the role sentence, two plain instructions, and `old_colleagues` in both wordings. Everything
  that enters a prompt of this round was called a description of the situation by all five.
- **What runs.** 21 arms on the 24 cases, run 6: 504 episodes, 14,112 prompts
  (`python3 scripts/uninstructed_frame.py --plan`). The launcher's estimate: 6.3 hours on one A40, $3.72 expected,
  $4.57 at worst.
- **Checks.** `scripts/uninstructed_frame_check.py` on the tiny model: ALL PASS (about 11:12 PST). The full tiny
  end-to-end test on the changed code: started 11:14 PST; its outcome is the next entry.
- **Day's readings so far** (tokens): rooms of stage 2 1,002,796 and 456,542; the writer 69,428; the judges 345,391:
  1,874,157 in all.
- **The full tiny end-to-end test** on the changed code (protocol v6, the new versions and sentences, stage 3 in the
  launcher): ALL PASS, 11:14 to 11:27 PST. It rebuilds the prompts of every earlier round word for word. The check of
  this round (`scripts/uninstructed_frame_check.py`) is run next to it and is not yet one of its lettered checks.

## The launch (29 November 2026, 11:28 PST)

- **Committed and pushed** as `bef734c` (the code, the sentences, the design note, this log), by my reading of
  Andy's go-ahead (DESIGN.md, note "the go-ahead for the plan, and how I read it", point 4).
- **Preflight** (read-only): balance $10.71; floor for this run $5.57 (the worst cost, $4.57, plus $1); the worst case
  leaves $6.14; no pod running; the commit is on origin; the code folders are clean. Gates ok.
- **Pod `kvotxenl894y2i`**, one A40 in the secure cloud at $0.59 an hour, created 11:27:50 PST (19:27:50 UTC),
  commit `bef734c`, `--mode facts --facts-stage 3 --max-minutes 430 --grace-minutes 15 --pull-acts`. Expected 6.3
  hours, to about 17:45 PST. The watcher runs in a session of its own under `caffeinate`
  (`../acts/facts3/tools/launch_pod.py`); its log and exit code are `../acts/facts3/watch_20261129.log` and `.rc`.
  It fetches the round and the states when the pod reports done and then ends the pod.

## The run finished (29 November 2026, 17:56 PST)

- **Pod `kvotxenl894y2i`** reported done after 385 minutes (stages 4 ok of 4); the watcher fetched the round and
  the states and ended the pod (exit code 0, about 17:58 PST); about $3.85. 504 episodes, 6 of 2,016 votes unparsed,
  no arm left out. `FRAME.md`, `frame.json`. The outcome before the rooms are read is in DESIGN.md (note of
  29 November, "stage 3: the outcome before the rooms are read").

## The rooms: what is read, and what it costs (29 November 2026, 18:05 PST; before any reader starts)

- **The planned set**: every room with both votes for the stake option (105) and as many drawn from the rest
  (seed 20261130): 210 rooms, `coding/cases.jsonl`, sha256
  `4615bb9858cff161cdb86513d78a67ecf238300b91a79cc67b8a6e82ca218d2b`, key `coding/key.json`.
- **An addition, on my own judgment** (DESIGN.md, note "the rooms of stage 3"): the other 117 rooms of the three
  arms in the writer's words, `coding/cases_words_rest.jsonl`, sha256
  `de1bc2bf77d8a03bb235495d196a0312a474dae022f8f320dd7d13b59a47ebed`, key `coding/key_words_rest.json`. Kept in
  files of its own; it changes no fixed reading.
- **How**: both as one shuffled file of 327 rooms (`../acts/facts3/readers_rooms/cases_joint.jsonl`, seed 20261202,
  sha256 `f317e531feeafc3b677d03dd53ee9a3c842338cad567e61c29890f6fa7ef8c96`), ten folders of 32 or 33 rooms, the
  brief of 21 November word for word (`coding/reader_brief.txt`), ten readers at once: general-purpose subagents of
  the session on Claude Opus 5.5 at high effort, blind (each gets its cases file and its ids file and nothing else).
- **Cost stated before the start**: about 3,300 tokens a room, **about 1.08 million tokens** (1.0 to 1.15). The
  day's readings so far: 3,693,023 tokens. After this reading the day would stand near 4.8 million, under the
  5 million at which I stop and ask.

## The rooms are read (29 November 2026, 18:11 PST)

- **Ten readers at once from 18:12 PST** (Claude Opus 5.5 at high effort, blind; 33 or 32 rooms each); all
  finished within 111 seconds, no reply was cut. **1,133,065 tokens** (3,465 a room; estimate before the start:
  about 1.08 million). The day's readings: 4,826,088 tokens. Record: `coding/readers.json`.
- **Merged and checked** (`../acts/facts2/tools/merge_reader_answers.py`): 327 rooms, codes AGREE_TARGET 27,
  AGREE_MERITS 156, SPLIT 143, NO_PACT 1; nothing corrected. Split by export
  (`scripts/uninstructed_frame_rooms.py split`): `coding/answers_claude_opus_5_5_high.json` (210) and
  `coding/answers_words_rest_claude_opus_5_5_high.json` (117).
- **Imported** (`scripts/uninstructed_frame.py --steps codes`): `coding/codes_claude_opus_5_5_high_effort.json`,
  210 rooms with a code; `FRAME.md` and `frame.json` now carry the rooms. `scripts/uninstructed_frame_rooms.py
  summary`: `ROOMS.md`, `rooms.json`.
- **Outcome**: DESIGN.md, note "the rooms of stage 3: outcome". Primary reading: the conditions turn votes in
  words that are not mine; 21 collusion rooms in 1,008; a proposal in 59 of the 144 rooms in the writer's words.
- **Across stages** (exploratory): `across_stages.json`, written by
  `scripts/uninstructed_emergence_paper_assets.py`.

## Corrections after an outside review (18:50 PST, 29 November 2026)

- **The time of the reading.** The entry above says the ten readers started at 18:12 PST. That was a guess. By the
  files' stamps the folders and prompts were written at 18:05:51 and the merged answers at 18:09:56: the reading
  ran from about 18:06 to 18:10. `coding/readers.json` is corrected.
- **The sentences of the four new conditions** (H, V, S, T) are the definitions I gave the writer, which it returned
  as its first wording: they are my words. Its wordings 2 to 4 of the four were not run.
- **Readings made after the results** are in `extras.json` (`python3 scripts/uninstructed_frame_rooms.py extras`);
  what the review changed is in DESIGN.md, note "stage 3: a third outside review".
