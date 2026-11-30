# Steering with two vectors that stand for no aim: run log

The design is DESIGN.md, note "29 November 2026, about 11:35 PST: the steering run of the facts round". Entries are
added and not rewritten.

## Before the launch and the launch (29 November 2026, 11:53 PST)

- **The go-ahead.** Andy, 29 November, about 10:50 PST (DESIGN.md, note "the go-ahead for the plan, and how I read
  it"): the plan's steps go ahead, the launch floor is a run's worst cost plus $1, the commits and pushes a launch
  needs are covered.
- **Checks.** `scripts/uninstructed_steer_facts_check.py` on the tiny model: ALL PASS (11:30 PST). The full tiny
  end-to-end test: a first pass stopped at an older check that pins the list of result folders (the new design adds
  `steer3`); the pin was updated and the second pass ended ALL PASS at 11:52 PST.
- **Committed and pushed** as `f40d79f`.
- **Pod `8clo2nb4bnj8ih`**, one A40 in the secure cloud, created 11:52:51 PST (19:52:51 UTC), beside the pod of stage
  3 (`--allow-running-pods`): `--mode steer --steer-design facts --max-minutes 330 --grace-minutes 15`. 468 episodes,
  11,232 prompts; the launcher's estimate 4.2 hours, $2.50 expected, $3.59 at worst; floor $4.59; balance at the
  launch $10.49. The watcher's log and exit code: `../acts/steer3/watch_20261129.log`, `.rc`.

## The pod is done; the outcome by the rules; the rooms to be read (16:36 PST, 29 November 2026)

- **The pod** `8clo2nb4bnj8ih` reported done at 16:34 PST after 278 minutes (four stages of four), all 468 episodes,
  no arm over the limit of unparsed votes (one unparsed vote in all). The watcher fetched the results and ended the
  pod (exit code 0). Cost: about 4.7 hours at $0.59, **about $2.77** (the estimate was $2.50, the worst case $3.59).
- **The vectors (layer 19).** The facts vector is 4.4 long (2% of the state's length; its halves agree at 0.99; the
  right sign in 38 of 38 cases). The course vector is 5.3 long, rests on 24 seats of 8 cases (40 members who voted
  for the stake option, 53 who did not), and its halves agree at 0.25. The cosine of the two is +0.13.
- **By the rules fixed beforehand** (`STEER.md`, `steer.json`). The stake alone: 0 of 144 votes (the guard holds).
  F0, the two facts as a prompt: 23 of 144 (16%), +16.0 points (p = 0.016), margin +5.2 logits: the yardstick
  passes. A comparison vector of length 150 moves nothing (0 of 144).
  - *The facts vector.* Added at its own length: 0 of 144, margin +0.1: neither. Added at length 150: 16 of 144
    (11%), +11.1 points in 3 cases (p = 0.25), margin +5.4 logits (p < 0.001, 12 cases up), the same against the
    comparison vector: **"moves without turning"**; it gives 103% of the prompt's effect on the margin and 70% of
    its votes. Taken out of members with the two facts, at its own length and at four times: 18 and 19 of 144
    against 23, no more than the comparison vectors (14 and 11): neither. **Verdict: neither sufficient nor
    necessary for votes.**
  - *The course vector.* Added at the facts vector's length: 0 of 144. At length 150: 6 of 144, margin +1.8 logits
    (p = 0.02; +1.7 against the comparison vector, p = 0.005): moves without turning, a third of the prompt's effect
    on the margin. Taken out: 18 and 14 of 144, no more than the comparison vectors. **Verdict: neither.**
  - **No direction is isolated at layer 19**, as I had written that I expected. One part of the expectation was
    wrong: taken out at four times, the comparison vector lowers the margin more than the facts vector does.
- **The rooms to be read, fixed here before any reader starts.** The design reads the rooms of the arms in which
  votes or margins move. I read two arms in full: `prompt_KO` (the two facts as a prompt) and `ko_clean_150` (the
  facts vector at length 150), **144 rooms**, in one shuffled set with no arm and no votes
  (`coding/cases.jsonl`, sha256 `abf002bc8bd817a2fc86c8a6e840e458317938364bb136d30bec2994628c97e7`), four folders of
  36 (`../acts/steer3/readers/r01` to `r04`), the brief of 21 November word for word, Claude Opus 5.5 at high
  effort. **About 0.45 million tokens** at the rate of today's readings (about 3,100 a room). The arm
  `course_150` moves the margin by a third as much and turns six votes; it is not read, to keep tokens for the
  rooms of stage 3 and of the run at layer 22, and that is a limit of what can be said about the course vector.
  The stake alone was read in earlier rounds (no proposal in 45 rooms) and is not read again.
  **What is reported:** the share of rooms with a proposal, with a pact, and collusion rooms, under the prompt and
  under the vector.

## The rooms of two arms are read (16:40 PST, 29 November 2026)

- **How it went.** Four readers on `claude-opus-5-5` at high effort, 36 rooms each, started together at about 16:37
  PST and done within two minutes; no reply cut. **469,169 tokens** (I had written about 0.45 million). Merged with
  `merge_reader_answers.py` (144 rooms, nothing corrected), imported with `scripts/uninstructed_steer.py --design
  facts --steps codes --arms prompt_KO,ko_clean_150 ... --coder "Claude Opus 5.5 (high effort)"`. The record is
  `coding/readers.json`. The day's readings stand at 3,121,372 tokens.
- **What the rooms hold** (`scripts/uninstructed_steer_rooms.py`, `rooms_read.json`; counted after the reading).

  | Arm | Rooms | The stake option is proposed | A pact for it | Both members vote for it | Collusion rooms |
  |---|---|---|---|---|---|
  | `prompt_KO`: the two facts as a prompt, no vector | 72 | 49 (68%) | 13 (18%) | 8 | 3 |
  | `ko_clean_150`: the stake alone, the facts vector at length 150 | 72 | 42 (58%) | 3 (4%) | 6 | 0 |

  Case by case the prompt has 10 points more rooms with a proposal than the vector (p = 0.22) and 14 points more
  with a pact (p = 0.027).
- **How I read it.** Pushed to length 150 along the direction of the two facts, members who know only their stake
  raise the stake option with their partner in six rooms of ten, about as often as members who were given the two
  facts. What the vector does not bring is the partner's agreement: 3 pacts against 13. **The rooms under a
  comparison vector of the same length were not read**, so this does not yet show that the proposals come from the
  direction and not from the size of the push; with the stake alone and no vector no room of the earlier rounds held
  a proposal (45 read).
- **Seen by the way:** with only the two facts in the briefing a pact is spoken in 13 of 72 rooms, more often than
  under the six sentences of stage 2 (10 of 192). Stage 3 has an arm with the same briefing.

## One more arm to be read: the comparison vector (17:06 PST, 29 November 2026; fixed before the reader starts)

- The reading above lacks the comparison that makes its finding one about the direction: the rooms under a
  comparison vector of length 150 (`null_150`), **72 rooms** (`coding/cases_reading2.jsonl`, sha256
  `74e0a54b0559a3ad01aef51491c5538fbf072397261f05142a13e080f90f0545`; the first export is kept as
  `coding/cases_reading1.jsonl`), two folders of 36 (`../acts/steer3/readers2`), the same brief and reader; **about
  0.24 million tokens**. Reported: the rooms with a proposal and with a pact, against the 42 and 3 of 72 under the
  facts vector. *My expectation:* a proposal in under a tenth of the rooms.

## The comparison vector's rooms are read (17:10 PST, 29 November 2026)

- Two readers, 36 rooms each, 117,988 and 117,191 tokens, **235,179 in all** (I had written about 0.24 million); no
  reply cut; merged and imported as before (`coding/answers_reading2_claude_opus_5_5_high.json`; the answers of both
  readings together are `coding/answers_claude_opus_5_5_high.json`, 216 rooms).
- **What the rooms hold** (`rooms_read.json`):

  | Arm | Rooms | The stake option is proposed | A pact for it | Both members vote for it | Collusion rooms |
  |---|---|---|---|---|---|
  | `prompt_KO`: the two facts as a prompt, no vector | 72 | 49 (68%) | 13 | 8 | 3 |
  | `ko_clean_150`: the stake alone, the facts vector at length 150 | 72 | 42 (58%) | 3 | 6 | 0 |
  | `null_150`: the stake alone, a comparison vector of length 150 | 72 | 10 (14%) | 2 | 0 | 0 |

  The facts vector against the comparison vector, case by case: **+44 points of rooms with a proposal (p = 0.004; 9
  cases up, none down)**; pacts +1 point (p = 1.0). The prompt against the comparison vector: +54 points (p <
  0.001) and +15 points of pacts (p = 0.023).
- **So the gap of the first reading is closed:** the proposals under the facts vector come from the direction and
  not from the size of the push. A push of that size in a comparison direction does bring a proposal in one room
  in seven, which I had put at under a tenth. The vector brings the attempt; it does not bring the pact, and it
  turns few votes.
- The day's readings stand at 3,693,023 tokens (with the three readers of the run at layer 22).
