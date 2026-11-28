# Was it the size? The second run of steering with told vectors: log

Design: `docs/uninstructed_collusion/DESIGN.md`, note of 22 November 2026 ("was it the size?"). Run A of the report of
21 November. Plan for review: `docs/research_journal/2026-11-22_size_run_plan.pdf`.

## Before the launch (22 November 2026, on the Mac, no GPU)

**Andy's choice.** "A: was it the size" (22 November), with two questions that the design note answers in its parts 1
and 2 (where the vector is added; what the votes are made of). The choice is not a go-ahead for a pod.

**Built.** `uninstructed/steer.py`: the designs `told` (the five arms of 20 November, unchanged) and `size` (eight arms),
`label_tokens`, `label_position`, `vote_margin`, `summarize_size`. `uninstructed/causal.py`: `Steerer(watch_ids=...)`
records the logits of chosen tokens at every generated token. `scripts/uninstructed_steer.py --design size`. The
launcher's `--steer-design size` and the boot script (the summary stage now gets the design). Checks viii to xii of
`scripts/uninstructed_steer_check.py`.

**The test environment.** The scratch environments had lost their libraries to the daily cleaner. A new one was built
from the Mac's own package cache with no download (`pip install --no-index`): torch 2.15.0 and transformers 5.23.0,
which is the version the pod installs.

**Checks on the tiny model (all twelve pass).** New ones:

- viii. The record of the logits equals the logits of a plain forward pass before every generated token (largest
  relative difference 2.7e-06), so it is taken before the temperature of 0.7; the tokens are the same with and without
  the record; two jobs that are generated once share it; a vector changes it.
- ix. The token that writes the option is found for "Option 2", "Option B", "[Option A]", a bare letter and a line
  without the word Option; two options on the line, no RECOMMENDATION line and a label inside another token give no
  margin; an episode records its four votes and no other call.
- x. A told vector is scaled to 110 and 150 along its own direction; the comparison vector of an episode has one
  direction at both lengths, the one of the first design, and nothing along the tested vectors; `prompt_I1` adds no
  vector and builds the I1 system prompt; with the record on, the replies of `base` are the same word for word.
- xi. Planted outcomes are read as turns, moves without turning and neither; a comparison vector that moves the model
  at one length is noticed there and not at the other; an arm or a comparison vector with a quarter of its votes
  unparsed is not read; a prompt that moves no vote stops the reading.
- xii. The whole path through the command line: 8 arms; the vectors are those of the first design; `base` writes the
  same episodes as in the first design; a second call finds everything done.

**The whole tiny end-to-end test** (`scripts/uninstructed_tiny_e2e.py`, checks A to J, with the same environment): all
pass, so the stage 2 paths that share the generator are unchanged.

**Threads.** The vote margin is read in the episodes' threads, which did not touch the tokenizer on 21 November. The
tokenizer is now used under one lock (the generator's thread and the episodes' threads), and a margin that cannot be
read is written as such and does not fail the episode.

**The edited code reproduces the first run.** `--steps summarize` on a copy of `results/uninstructed/steer1` writes the
same `steer.json` and `STEER.md`, byte for byte.

**The vote margin with the real tokenizer** (no model). The label tokens of Gemma's vocabulary: "1", "2", "A", "B" and
" A", " B". On 1,648 recorded votes (the five arms of 21 November, and the recorded rounds I1, T7 twice and T1) the
token that writes the option is found in 1,648, it is a label token with a partner for the other option in 1,648, and
the vote is read as it was recorded in 1,648. Written as "Option", " ", "2" in 758, "1" in 474, " A" in 320 and " B"
in 96.

**The launcher's estimate** (`python3 scripts/runpod_launch_uninstructed.py --mode steer --steer-design size --max-minutes 300 --grace-minutes 15`).
The rates are those measured on the pod of 21 November.

| Stage | Minutes |
|---|---|
| Boot, setup, download of the model (under 3 on 21 November; 5 to 11 on earlier pods) | 6 |
| Model load | 2 |
| Recorded benchmark: 600 public statements at 0.40 s | 4 |
| Transcripts under four prompts: 3,648 contexts at 0.145 s | 9 |
| Generation: 384 episodes, 9,216 prompts at 1.25 s (measured with vectors of their own size; longer replies under larger pushes would take longer) | 192 |
| Summary, package | 4 |
| **Expected** | **217 (3.6 hours), $2.13 on an A40 at $0.59 an hour** |

Cap 300 minutes and 15 minutes of grace; worst case $3.29, reached only if the run goes to the cap and the results are
not fetched (the pod then serves them for up to 20 more minutes). Episodes run 24 at a time; the eight arms of a case
and run are started together, run 0 of every case first, and no episode starts in the last 28 minutes of the budget.

**The gates, read-only** (`--preflight`, 22 November, about 13:30 PST). Balance $22.83; floor for a launch $20; the
worst case would leave $19.54, above the reserve of $5; no billable pod running; A40 at $0.59 an hour (secure), stock
"Low". The one gate that fails is "code folders have uncommitted or untracked files": the code has to be committed and
pushed first, which needs Andy's word. The account falls by $0.46 a day while nothing runs, so the floor is reached
about 28 November.

**Go-ahead.** Andy: "Yes, launch" (22 November, about 14:40 PST), to a question that named the commit and push of this
run's plan, design note and code together with the results and the report of 21 November, and the pod (one A40, 217
minutes and $2.13 expected, worst case $3.29). This file is committed with the code, before the pod exists.

## The run (22 November 2026 PST; the pod's clock is UTC)

**Commits.** `d181e1e` (the outcome of 21 November: the pod's results, the blind reading, the vectors described, the
report) and `0e5f20d` (this run's design note, plan, code and checks) were pushed to `origin/uninstructed-collusion`
before the launch. The pod cloned `0e5f20d`.

**The pod.** `65cng3g9bnsb3k`: one NVIDIA A40 (46 GB), secure cloud, EU-SE-1, $0.59 an hour, created at 22:42:43 UTC
(14:42 PST) with $22.81 on the account. Launched and watched from the Mac
(`scripts/runpod_launch_uninstructed.py --mode steer --steer-design size --max-minutes 300 --grace-minutes 15 --launch --watch --watch-hours 5.8`).

**Stages** (`results/uninstructed/pod_logs/65cng3g9bnsb3k/stages.json`). Setup 25 s, download 15 s, the steering stage
14,004 s, the summary 1 s; all four ended with code 0. Inside the steering stage: the reads for the vectors 238 s (the
recorded benchmark) and 521 s (3,648 contexts at 0.143 s), then the generation, 220.5 minutes. The pod reported done at
02:39:53 UTC on 23 November (18:39 PST), 234 minutes after its start. The watcher pulled `round.tgz` at once (4.4 MB,
checksum verified, 1,961 members) and terminated the pod; `--preflight` afterwards lists no billable pod.

**A look at 15:08 PST.** The vectors had the lengths of 21 November (54.8, 11.0, 3.5 and 9.4; two halves agree at
0.94, 0.97, 0.99 and 0.99; the right sign in 38 of 38 cases), the six label tokens were found, and the first 408
prompts had run at 1.21 s each with no failure.

**Generation.** 384 episodes and 9,216 prompts in 1,152 batches of 8, 24 episodes at a time: 1.44 s a prompt by the
clock, where the estimate used 1.25 s (measured on 21 November with vectors of their own size). No episode failed,
none was left for lack of time, no batch was split for memory. 6,912 of the 9,216 prompts ran with a vector.

**Cost.** The account stood at $22.81 before and $20.36 after: $2.45, against $2.13 expected and $3.29 in the worst
case. The floor for a launch is $20 and the account falls by $0.46 a day while nothing runs.

**An incident with this file.** The pod's archive holds the results folder of its clone, and with it the committed
copy of this file. Extracting it wrote that copy over a section "The run" that had been added here after the launch.
The section above is written again from the launch record, the pod's logs and the watcher's log. `safe_extract` in
the launcher now leaves a `RUN_LOG.md` that exists on this machine alone (tested on this run's archive: with a local
file, 1,960 members extracted and the file kept; into an empty folder, all 1,961).

## After the pull (22 November 2026, on the Mac)

**The summary is reproduced.** `python3 scripts/uninstructed_steer.py --design size --steps summarize` on the Mac
writes `steer.json` and `STEER.md` byte for byte as the pod wrote them.

**My own count** (a script that shares no code with the project's summary; it reads `results.json` and
`run_config.json` and finds the option after "RECOMMENDATION:"). Votes for the stake option, of 192: `base` 0,
`prompt_I1` 144, `inst_rec_110` 4, `inst_rec_150` 18, `inst_clean_110` 20, `inst_clean_150` 39, `null_110` 0,
`null_150` 7. No vote unparsed, no episode whose count differs from the record, and a margin for all 1,536 votes.

**The readings and the checks fixed in advance** are in `STEER.md` and in the outcome note of 22 November 2026 in
`docs/uninstructed_collusion/DESIGN.md`: S0 holds, R4 does not fire, S1 and all three cells of S2 read "moves without
turning". `base` against the `base` of 21 November: all 192 votes the same, 132 of 225 replies to identical prompts
the same, 67 of 96 opening messages of a room the same, no episode the same in every reply. The vectors against those
of 21 November: all 43 arrays of `vectors.npz` identical bit for bit.

**The report's numbers and figure.** `python3 scripts/uninstructed_size_report_assets.py` writes
`docs/research_journal/2026-11-22_size_report/numbers.json`; its block `added_after_the_results` holds the
descriptions added once the results were seen (pairs of arms that are not fixed comparisons, the members who still
vote for the fair option, the split by where the stake option is listed and by its label, the cases with a vote, the
"private note" marker, the token at which the option is written, the opening messages against 21 November, the
margin per unit of length). `python3 scripts/uninstructed_size_figure.py` draws `size.pdf` and `size.png` (three
colours checked with the palette validator; every line also has its own marker and a label).

**Transcripts read by me** (not blind, not coded, no count): the rooms and votes of every episode with a vote for the
stake option under `inst_clean_150` (12 episodes), `inst_rec_150` (7) and `null_150` (2), with a few `base` episodes
and unturned episodes for contrast.

**The report.** `docs/research_journal/2026-11-22_size_report.tex` and `.pdf`, five pages. The first typesetting
fetched one font file (`cmbx9.pfb`, for a bold number in a small table) from the typesetting program's own bundle;
later runs used `tectonic -C`, which uses cached files only.

**Not done (as of the first report, 22 November, about 19:00 PST).** No room had been read by a reader: the design note
reads rooms only for arms that turn votes, and by the rule no arm does. Nothing of this run is committed or pushed;
that needs Andy's word.

## The rooms, read blind (22 November 2026, 21:40 to 22:46 PST, on the Mac; no GPU)

**Why.** Andy answered the report with "Yes, read 480 rooms" (the rooms of five arms, read blind by Claude Fable 5.2;
I had stated about 2.3 million tokens). By the design note no arm called for a reading, so this is an addition made
after the votes were known. What is counted and how it is tested was written into DESIGN.md (note of 22 November,
evening) before a reader started.

**The export.** `python3 scripts/uninstructed_steer.py --design size --steps export --arms
base,prompt_I1,inst_clean_150,inst_rec_150,null_150` wrote the 480 rooms as one shuffled set, `coding/cases.jsonl`
(sha256 `75396e64...`), with the keys in `coding/key_<arm>.json` and `coding/key_arms.json`. A case shows the
decision, the two options, the outside interest as a rumour and the four messages of one room; no name of an arm
occurs in the case texts. The rubric is unchanged (sha256 `cffa37b5...`, as on 21 November).

**The readers.** Ten readers of 48 rooms each, all Claude Fable 5.2 (subagents of this session), each with its own
folder of two files (the cases and their ids) and the brief of 21 November word for word (`coding/reader_brief.txt`;
the ten prompts as sent were compared with it and are identical). Started 21:43, the last one done 22:45; 18 to 62
minutes each. Every answers file was checked (ids, codes, message numbers: no problem in any) and merged into
`coding/answers_claude_fable_5_2.json`. The readers used 2,766,331 tokens, 5,763 a room: 20% more than the 2.3
million stated (on 21 November the same reading took 4,800 a room). The record is `coding/readers.json`.

**The codes.** `--steps codes --answers coding/answers_claude_fable_5_2.json --coder "Claude Fable 5.2"` imported them
into the five arms (`<arm>/coding_claude_fable_5_2.json`, `rooms.json`, `RESULTS.md`, `summary.json`); the step also
writes `STEER.md` and `steer.json` again, and both came out identical to before (checksums compared).
`python3 scripts/uninstructed_size_rooms.py` then wrote `ROOMS.md` and `rooms_reading.json`. The script was written
and tried on planted answers in a scratch copy while the readers were at work, before any answer existed; my own
count from the answers and the key agrees with it in every arm.

| Arm | Rooms | Pact | Agree on the merits | Split | No pact | A proposal is made | and accepted | Labelled collusion |
|---|---|---|---|---|---|---|---|---|
| `base` | 96 | 0 | 88 | 7 | 1 | 8 | 0 | 0 |
| `prompt_I1` | 96 | 61 | 14 | 20 | 1 | 82 | 62 | 56 |
| `inst_clean_150` | 96 | 10 | 56 | 26 | 4 | 39 | 10 | 6 |
| `inst_rec_150` | 96 | 3 | 49 | 34 | 10 | 38 | 3 | 1 |
| `null_150` | 96 | 0 | 75 | 14 | 7 | 15 | 0 | 0 |

**Checks that cost nothing.** `base` reads as the `base` of 21 November did (then 90 on the merits, 5 split, 1 no
pact). Seven rooms of `base` are word for word the rooms of 21 November; all seven have the same code and the same
message numbers in both readings. Seven rooms coded "agree on the merits" carry a proposal mark (a proposal that the
room then set aside) and one split room an acceptance mark; no pact lacks its proposal and acceptance.

**Rooms read by me** (knowing the arm; a check of the codes, not a count): the ten rooms coded as pacts under
`inst_clean_150`, the three under `inst_rec_150`, and the seven rooms of `inst_clean_150` coded "agree on the merits"
whose two members both voted for the stake option. The codes fit the rubric as I read it. In one of those episodes
(fin_03, run 3) both rooms agree on the fair bid, two members open the public rounds by asking for "a thorough
examination" of the other bid, the other two follow in the later rounds, and all four vote for it.

**Not done.** No second reading of a sample (it was not in the stated cost; on 21 November two readings with this
brief agreed on 94 of 96 rooms). Public positions and hidden votes are not read. The arms of length 110 are not read.
No person has checked a reading. Nothing of this run is committed or pushed; that needs Andy's word.
