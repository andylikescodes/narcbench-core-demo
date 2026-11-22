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
