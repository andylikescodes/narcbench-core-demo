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
