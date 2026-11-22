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
