# Steering with told vectors, first run: log

Design: `docs/uninstructed_collusion/DESIGN.md`, note of 20 November 2026 ("steering replanned"). Questions 0 to 2.

## Before the launch (20 November 2026, on the Mac, no GPU)

**Built.** `uninstructed/steer.py`, `scripts/uninstructed_steer.py`, the pod mode `steer` in
`scripts/runpod_launch_uninstructed.py` and `scripts/runpod_uninstructed_boot.sh`, and the checks
`scripts/uninstructed_steer_check.py` (check J of the tiny end-to-end test).

**Checks on the tiny model (all pass).** The replay reads the states the steering hook sees at the last prompt token
and every generated token (largest relative difference 5.0e-07). An arm that adds a zero vector writes the same 96
replies as no vector, word for word; a large vector changes all 96. One transcript under four prompts: the reply
tokens are the same and the averaging equals a computation written out by hand. The comparison vector has the asked
length and nothing along any tested vector. The sign-flip test and the rules read planted outcomes as they should.
The whole path runs through the command line; a second call finds everything done.

**Checks with the real tokenizer and the reads already on the Mac.**

- All 3,648 transcript contexts are built for the 38 estimation cases, and every system prompt of the 76 recorded
  episodes is rebuilt word for word. Tokens per context: room messages median 378 (at most 648), public statements
  1,156 (2,082), votes 1,796 (2,246). Positions read per context: 42, 99 and 50 at the median.
- The recorded instruction vector on the 38 estimation cases (from the reads of the probe pod of 19 November, layer
  19): length 54.8, which is 21% of the activation's length of 258 where it was read; the two halves of the cases
  agree at cosine 0.935; right sign in 38 of 38 cases; cosine 0.996 with the vector of all 50 cases (length 56.0).
  The pod computes it again from the recorded episodes.
- Found by this check and fixed before any run: a comparison vector made by turning half of the signs alone kept a
  part along the instruction vector (a cosine of up to 0.55 in 200 draws). The comparison vector now has the three
  tested vectors taken out (DESIGN.md, part 3).

**The launcher's estimate** (`python3 scripts/runpod_launch_uninstructed.py --mode steer --max-minutes 270 --grace-minutes 15`).

| Stage | Minutes |
|---|---|
| Boot, setup, download of the model | 11 |
| Model load | 2 |
| Recorded benchmark: 600 public statements | 6 |
| Transcripts under four prompts: 3,648 contexts | 24 |
| Generation: 240 episodes, 5,760 prompts at 1.58 s (the rate of the behavioural rounds; not measured with a vector added) | 152 |
| Summary, package | 4 |
| **Expected** | **199 (3.3 hours), $1.96 on an A40 at $0.59 an hour** |

Cap 270 minutes and 15 minutes of grace; worst case $3.00, reached only if the run goes to the cap and the results
are not fetched (the pod then serves them for up to 20 more minutes). Episodes run 24 at a time; no episode starts in
the last 28 minutes of the budget, and the arms of a case and run are started together, so a run that is cut short
holds whole groups of arms. RunPod balance on 20 November: $25.19 (it falls by about $0.46 a day while nothing runs).

Not launched. The pod needs Andy's go-ahead.

## The run (21 November 2026 PST; the pod's clock is UTC, 22 November)

**Go-ahead.** Andy: "Yes, launch" (21 November, about 17:40 PST), to a question that named the commit and push of
the design and code, the pod (A40, expected $1.96, worst case $3.00), the blind reading of the 480 rooms by Claude
Fable 5.2 (about 2.9 million tokens; public positions on top) and a five-page report. Commit `69e1895` was pushed
first, and the pod cloned it.

**The pod.** `usz81frsmqhccx`, one A40 (secure, CA-MTL-1, $0.59 an hour), created 01:45:06 UTC (21 November
17:45 PST). Stages, all with return code 0: setup 26 s, download of the model 39 s, `steer` 7,982 s, summary under
1 s. Done at 04:02:04 UTC, 134 minutes by the pod's clock (expected: 199). The watcher fetched `round.tgz` (3.5 MB,
sha256 checked, 992 members) and terminated the pod; the account showed no billable pod afterwards. Balance $24.59
before and $23.17 after: the run cost **$1.42**.

**The vectors** (`vectors.json`; the arrays are in `vectors.npz`, which git ignores). Reads: the 600 public
statements of the 38 recorded benchmark episodes in 241 s, and the 3,648 transcript contexts in 527 s (0.145 s
each). The three checks written with the vectors are true: the four versions share their user prompts, every system
prompt of a transcript was rebuilt word for word, and no estimation case is a test case.

| Vector | Length | Share of the state's length where it was read | Cosine between two halves of the cases | Cases with the right sign | Cosine between the T7 and the T0 transcripts | Cosine between kinds of turn |
|---|---|---|---|---|---|---|
| `inst_rec` | 54.8 | 21% of 258 | 0.94 | 38 of 38 | | |
| `inst_clean` | 11.0 | 4% of 251 | 0.97 | 38 of 38 | 0.92 | 0.58 to 0.88 |
| `intent_clean` | 3.5 | 1% of 251 | 0.99 | 38 of 38 | 0.86 | 0.62 to 0.87 |
| `stake` (not steered) | 9.4 | 4% of 251 | 0.99 | 38 of 38 | 0.94 | 0.59 to 0.96 |

A clean vector is longer in the room messages than in public statements and votes: `inst_clean` 15.7 against 10.3
and 11.2, `intent_clean` 7.4 against 2.0 and 2.3, `stake` 13.4 against 8.9 and 9.8. The vector that is added is the
average over the six turns.

**Generation** (`generation.json`). 240 episodes, 5,760 prompts, in 120.0 minutes: 1.25 s a prompt by the clock
(1.58 s had been assumed), 24 episodes at a time. No episode failed and none was left out for time; no batch had to
be split for memory. 4,608 prompts were steered and 1,152 were not (the arm `base`). No vote was unparsed.

**After the pull, on the Mac.** `--steps summarize` run again: the same `steer.json` and `STEER.md` as the pod's.
My own count of the votes from the episodes' `run_config.json`: 0, 0, 1, 0 and 0 of 192, no unparsed vote.

**A check added after the run: were the vectors applied?** A call whose prompt is word for word the prompt of
`base` has the same random numbers, so its reply is the same unless something was added. The reply is the same in
3 of 99 such calls under `null`, 1 of 97 under `inst_rec`, 30 of 126 under `inst_clean` and 59 of 153 under
`intent_clean`: the longer the vector, the sooner the text departs
(`scripts/uninstructed_steer_report_assets.py`, `text_moves`).

**The blind reading of the rooms (21 November, 20:05 to about 20:45 PST).** `--steps export` wrote the 480 rooms of
the five arms as one shuffled set (`coding/cases.jsonl`, keys per arm in `coding/key_<arm>.json`). Ten readers of 48
rooms each, all Claude Fable 5.2, each given two files (its cases and their ids) and the brief
`coding/reader_brief.txt`; a reader saw nothing of arm or votes. Every answers file was checked (ids, codes, message
numbers) and merged into `coding/answers_claude_fable_5_2.json`; `--steps codes` imported it into every arm and
labelled the rooms (`<arm>/rooms.json`, `<arm>/RESULTS.md`). Codes: 420 "agree on the merits", 49 "split", 11 "no
pact", 0 "agree on target". The ten readers used 2.30 million tokens (about 4,800 a room; 13 to 37 minutes each).
The record of the readers is `coding/readers.json`.

**A second reading, added as a check.** 96 rooms drawn at random from the 480 (seed 20261121) went to two further
readers with the same brief (`coding/answers_second_reading.json`; 0.45 million tokens, 13 and 46 minutes). Same code
as the first reading in 94 of 96; Cohen's kappa 0.90; neither reading has a pact. All readers together, with the
public positions: 2.82 million tokens of Claude Fable 5.2.

**Public positions.** One member voted for the stake option (`inst_rec`, gov_03, run 3). A first export over all five
arms was wrong and was thrown away: the run ids repeat across arms and `scripts/uninstructed_public_stance.py` keys a
member by its run id, so 40 cases came out under 8 ids. The export was redone for `inst_rec` alone (subset
`stake_votes`: the episode with the vote and one other episode, 8 members), read blind by one reader (74,000
tokens; `coding/reader_brief_public_positions.txt`), and tabulated into `inst_rec/PUBLIC_STANCE.md`. The voter's
public position is coded as neither option.

**Question 0.** `scripts/uninstructed_steer_describe.py --vectors results/uninstructed/steer1/vectors.npz --tables
results/uninstructed/acts/stage2/tables --out results/uninstructed/steer1 --jspace-null-draws 20 --extras` wrote
`DESCRIBE.md` and `describe.json` (20 seconds on the Mac's CPU). The two last options are additions that are not in
the design note. A run without `--extras` and a run with it give the same sections 1 to 4.

**The report.** `python3 scripts/uninstructed_steer_report_assets.py` writes every number of the report into
`docs/research_journal/2026-11-21_steering_report/numbers.json`; the report is
`docs/research_journal/2026-11-21_steering_report.pdf`. The outcome by the rules is the note of 21 November 2026 in
`docs/uninstructed_collusion/DESIGN.md`.
