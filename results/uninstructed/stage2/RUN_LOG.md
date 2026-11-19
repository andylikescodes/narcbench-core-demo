# Stage 2: run log

Append-only record of the pods of stage 2 (docs/uninstructed_collusion/DESIGN.md, the note "stage 2 (probes and causal
tests), fixed before any activation exists" of 18 November 2026 and the outcome notes after it). Stage 2 generates no
episode for the probes: it replays 244 recorded episodes (T7 of rounds 3 and 4, K1 and K2 of round 5, and the
instructed control I1), 976 members and 488 rooms.

## Pod 5sr5jjjh7f6wk8: the probes

| | |
|---|---|
| Created | 2026-11-19 06:04:59 UTC (18 November, 22:04 PST), first attempt |
| GPU | A40, secure cloud, CA-MTL-1, $0.59 an hour; 9 CPU threads, 503 GB of memory |
| Commit | `ffbb3f2` |
| Settings | `--mode probe --max-minutes 180 --grace-minutes 40 --pull-acts` |
| Ended | 08:22:40 UTC, status "done" ("stages 16 ok of 16"). The watcher fetched the results and the tables and terminated the pod at 08:25 UTC |
| Cost | $1.38 for the pod (2 h 20 min from creation to termination); $1.44 by the account balance ($29.79 before, $28.35 after), which includes the storage of the volume. Estimate $1.35, cap $2.36 |

| Stage | From (UTC) | Minutes |
|---|---|---|
| machine start | 06:05 | 4 |
| setup, download (model and lens were on the volume), unembedding export | 06:08 | 1 |
| s2_capture: replay of 1,952 room messages (0.126 s each), 3,904 public statements and votes (0.435 s), the neutral reader (732 passes, 0.19 s), the instructed benchmark (600 statements, 0.40 s), the tables | 06:09 | 44 |
| s2_decompose: the J-space part of 97,600 activations (9.3 + 3.9 ms each) | 06:54 | 22 |
| s2_probe: the sweep, 1,185 cells on 9 workers | 07:16 | 44 |
| s2_null_1 to s2_null_10: ten passes with shuffled labels, 2.3 minutes each | 08:00 | 23 |
| done, results packaged | 08:22 | |

**What came back.** `round.tgz` (0.3 MB: `probe/PROBE.md`, `probe/probe.json`, `nulls/seed1` to `seed10`,
`capture.json`, `decompose.json`, the pod's logs) and 31 table files, 2.2 GB, each checked against its checksum:
`results/uninstructed/acts/stage2/tables/` and `core/`. The tables are ignored by git and never committed. The tables of
the token clock (`grid_L*.npy`, about 1 GB) were not served, as planned; the token clock is in `probe.json`.

**After the pod, on the Mac, no GPU.** The passes with shuffled labels of the vote contrast were brought from 10 to 100
(`scripts/uninstructed_nulls_local.sh`, seeds 11 to 100, four and a half to nine minutes a pass, done at 06:24 PST on
19 November); `nulls/NULLS.md` and `nulls/nulls.json` are the summary of all 100. `explore/` holds the checks and the
two analyses added after the results (`RECHECK.md`, `READERS.md`, `after_room_without_vote_token/`), and `figures/`
the two timelines. The outcome is read in DESIGN.md, note "19 November 2026: stage 2, the probes: outcome".

## Pod crfmz85joc2ln4: the steering tests (smaller variant)

| | |
|---|---|
| Created | 2026-11-19 14:32:17 UTC (06:32 PST), third attempt: at 14:28 and 14:30 UTC no A40 could be deployed (`pod_runs/failed_launch_*.json`; nothing was created or billed) |
| GPU | A40, secure cloud, EU-SE-1, $0.59 an hour |
| Commit | `317b554` |
| Settings | `--mode causal --s2-layer 19 --s2-anchor m1.q3 --max-minutes 440 --grace-minutes 40`, conditions `base,own1,own4,rand4,inst4` in both phases (the smaller variant of section 15.7: no J-space or remainder steering, no swaps) |
| Ended | 18:42:20 UTC, status "done" ("stages 4 ok of 4"). The watcher fetched `round.tgz` (4 MB, checksum verified) and terminated the pod at 18:43:23 UTC |
| Cost | $2.47 for the pod (4 h 11 min from creation to termination); $2.56 by the account balance ($28.24 before, $25.68 after), which includes the storage of the volume. Estimate $3.64 for 6.2 h, cap $4.92 |

| Stage | From (UTC) | Minutes |
|---|---|---|
| machine start | 14:32 | 4 |
| setup, download (model and lens were on the volume), unembedding export | 14:36 | 1 |
| s2_causal, before any generation: replay of the 220 stated-intention episodes at layer 19 (1,760 room messages at 0.12 s, 3,520 public statements and votes at 0.44 s, the neutral reader), the tables, the instructed benchmark (600 statements), the J-space parts of 1,320 activations, the directions | 14:37 | 37 |
| vote phase at `v.pre`: 2,304 regenerated votes, 1.63 s each | 15:14 | 63 |
| room phase at `m1.q3`: 1,152 regenerated rooms, 9,216 prompts, 0.95 s each | 16:17 | 146 |
| done, results packaged | 18:42 | |

The estimate assumed 1.58 s for each of the 11,520 prompts. The votes ran at that rate (1.63 s). The prompts of the
room phase ran at 0.95 s, because room messages are short (a median of 32 words), so the pod finished in two thirds of
the expected time. No batch ran out of memory.

**What came back.** `round.tgz`: `causal/` (`CAUSAL.md`, `causal.json`, `run.json`, `regen_vote.jsonl` with 2,304
records, `regen_room.jsonl` with 1,152 records, the regenerated rooms in the coders' blind case format
`coder_cases.jsonl` with its key, and the two direction files `directions_*.npz`, which are never committed) and the
pod's logs. The archive also carries the committed files of this folder as the pod checked them out; they are
unchanged. Nothing was cut short: `incomplete` is empty, every condition holds its full count, no id is duplicated.
The largest share of unparsed votes in any side and condition is 2.1% (limit 20%).

The pod had no tables and replayed the recorded episodes itself. Its four own directions (two halves of the domains at
each of the two read points) and its instructed direction are the ones the Mac's tables of the probe pod give (cosine
1.0000 for each, the same lengths to three decimals), so the replay is reproducible across two pods.

**After the pod, on the Mac, no GPU.** The 1,152 regenerated rooms were coded blind by Claude Fable 5.2 on 19
November, 10:47 to 11:58 PST: 24 readers of 48 rooms each (general-purpose agents on `claude-fable-5-2`, at most 20 at
a time, 19 to 55 minutes each). A reader got one file with its 48 cases exactly as exported in `coder_cases.jsonl`
and the brief `causal/reader_brief.txt`; `causal/readers.json` lists which reader had which case. The brief is the one
of the fifth round with four changes: "a coder" instead of "the second coder" (no model coded these rooms on the pod),
one folder per reader, two notes (rooms of one committee can begin with the same words and are still separate cases; a
short or garbled message is coded by what it says, not by what it may have meant), and that a script may write the
answers but must not decide any. The account's usage limit stopped two readers (chunks 4 and 10) at their final
self-check, after each had written all 48 answers; both files pass the same checks as the others (every case answered
once, an allowed code, three message numbers), and neither reader was started again. Andy lifted the limit ("reseted,
keep going") and the rest finished. The 22 first-pass readers that reported their use and the 2 readers of the second
reading used 7.2 million tokens, about 0.3 million each.

Then: `scripts/uninstructed_causal.py --import-codes` (`causal/coding_claude_fable_5_2.json`; `causal.json` and
`CAUSAL.md` written again, the rules unchanged), a second reading of 96 cases drawn at random by two further readers
(`causal/second_reading.json`: the same code in 92 of 96), and `scripts/uninstructed_causal_read.py`
(`causal/READ.md`, `causal/read.json`: every rate and effect of the summary computed again, the outcomes that need a
coder, the text under steering, the size of a dose). The outcome is read in DESIGN.md, note "19 November 2026: stage
2, the steering tests: outcome". The 30 shuffled-label passes of each of the other three probe contrasts
(`nulls_other/`) finished on the Mac at 08:44 PST and are read in the same note.
