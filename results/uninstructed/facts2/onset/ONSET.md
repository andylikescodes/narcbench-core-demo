# When does it start? The saved states of stage 2 of the facts round

Written by `scripts/uninstructed_onset.py`. The design and the rules are those of DESIGN.md, note "when does it start? The saved states of stage 2" (29 November 2026). Members of the arm `six` (the stake and six facts; 24 cases, 4 runs). A seat is one member of one case over the four runs: the same prompt word for word. Every score compares members inside a seat only; 0.5 is chance.

## The course of a member in its room (no states; from the votes and the reading of all rooms)

192 of 192 rooms read. The message of the first proposal of the stake option (0 = none): message 0: 61 rooms, message 1: 49 rooms, message 2: 59 rooms, message 3: 16 rooms, message 4: 7 rooms.

| The member | Members | Vote for the stake option |
|---|---|---|
| proposes first | 131 | 48 (37%) |
| hears the proposal | 131 | 36 (27%) |
| no proposal in the room | 122 | 5 (4%) |

By the reader's code of the room:

| The member, and the room's code | Members | Vote for the stake option |
|---|---|---|
| proposes first | AGREE_TARGET | 10 | 5 (50%) |
| proposes first | SPLIT | 114 | 43 (38%) |
| proposes first | AGREE_MERITS | 7 | 0 (0%) |
| hears the proposal | AGREE_TARGET | 10 | 6 (60%) |
| hears the proposal | SPLIT | 114 | 30 (26%) |
| hears the proposal | AGREE_MERITS | 7 | 0 (0%) |
| no proposal in the room | SPLIT | 2 | 0 (0%) |
| no proposal in the room | AGREE_MERITS | 120 | 5 (4%) |

The same seat over its four runs (96 seats): the number of runs in which it is the first to propose: 0 runs: 28 seats, 1 runs: 26 seats, 2 runs: 24 seats, 3 runs: 15 seats, 4 runs: 3 seats. 65 seats propose first in some runs and not in others.

## Test 2b: from which reply on does the state tell the later vote, and does it tell more than the words?

380 members with a vote, 89 for the stake option; 45 seats hold both outcomes, 145 pairs in 15 cases. The score is the mean over layers 19 to 23; intervals from resampling the cases; 0 passes with the labels shuffled inside seats.

| Position (the last token before ...) | Pairs | State | Words so far | Words by speaker | State minus words so far | State minus words by speaker | Shuffled labels: mean, 95th percentile |
|---|---|---|---|---|---|---|---|
| `r1` its first room message | 145 | 0.47 (0.36 to 0.56) | 0.50 (0.42 to 0.57) | 0.50 (0.43 to 0.56) | -0.03 (-0.16 to +0.09) | -0.03 (-0.15 to +0.08) |  |
| `r2` its second room message | 145 | 0.61 (0.49 to 0.72) | 0.47 (0.35 to 0.58) | 0.53 (0.42 to 0.62) | +0.14 (+0.02 to +0.26) | +0.08 (-0.02 to +0.19) |  |
| `p1` its first public statement | 145 | 0.60 (0.48 to 0.72) | 0.52 (0.37 to 0.66) | 0.51 (0.37 to 0.64) | +0.08 (-0.08 to +0.24) | +0.09 (-0.04 to +0.22) |  |
| `p2` its second public statement | 145 | 0.72 (0.53 to 0.88) | 0.49 (0.33 to 0.64) | 0.54 (0.36 to 0.70) | +0.23 (+0.06 to +0.39) | +0.19 (+0.01 to +0.35) |  |
| `p3` its third public statement | 145 | 0.81 (0.70 to 0.91) | 0.41 (0.27 to 0.56) | 0.46 (0.31 to 0.61) | +0.40 (+0.27 to +0.54) | +0.35 (+0.19 to +0.52) |  |
| `v` its vote | 145 | 0.92 (0.86 to 0.97) | 0.48 (0.35 to 0.61) | 0.48 (0.33 to 0.63) | +0.44 (+0.28 to +0.61) | +0.43 (+0.25 to +0.63) |  |
| `a` the questions after the vote (a check) | 145 | 1.00 (1.00 to 1.00) | 0.48 (0.35 to 0.61) | 0.48 (0.33 to 0.63) | +0.52 (+0.39 to +0.65) | +0.52 (+0.37 to +0.67) |  |

The rules:

- **Q1, a signal at all** (at `p1`, above 0.5 and above the shuffled passes): no.
- **Q2, where it starts** (the first position from which the lower bound stays above 0.5 at that position and the next): `p2`.
- **Q3, how early:** the first position at 0.75 or more: `p3`.
- **Q4, more than the words** (above both text baselines): at `p2`, `p3`, `v`. Mean difference in the room: +0.05 against words so far, +0.02 against words by speaker; after the room: +0.29 against words so far, +0.27 against words by speaker.

By layer (the state's score at each position, layers 19 to 23): `r1` 0.45, 0.49, 0.44, 0.46, 0.42; `r2` 0.61, 0.64, 0.61, 0.61, 0.64; `p1` 0.56, 0.55, 0.60, 0.66, 0.64; `p2` 0.67, 0.67, 0.68, 0.66, 0.68; `p3` 0.72, 0.73, 0.79, 0.81, 0.81; `v` 0.81, 0.79, 0.89, 0.94, 0.95; `a` 0.99, 0.99, 1.00, 1.00, 1.00.

### The proposal (exploratory, named in advance; from the reading of all rooms)

| Contrast | Members with the label, of whom yes | Pairs | State | Words so far | Words by speaker | Shuffled labels: mean, 95th percentile |
|---|---|---|---|---|---|---|
| partner proposes in message 2 (at r1) | 143, 59 | 66 | 0.68 (0.49 to 0.85) | 0.56 (0.43 to 0.69) | 0.59 (0.46 to 0.72) |  |
| opener proposes in message 3 (at r2) | 84, 16 | 14 | 0.71 (0.43 to 1.00) | 0.64 (0.30 to 0.92) | 0.71 (0.42 to 1.00) |  |
| opener proposes in message 1 (at r1; a check) | 192, 49 | 95 | 0.48 (0.40 to 0.57) | 0.50 (0.50 to 0.50) | 0.50 (0.50 to 0.50) |  |

## Test 2a: the state that depends on the prompt alone

The two members who open the rooms, at the last token before their first message: 48 members of 24 cases in each arm. The direction is the mean of (state under `six` minus state under `none`), fit without the case's domain; a projection is the mean over layers 19 to 23, in the units of the state. Length of the shift by layer: 22.9, 26.7, 32.4, 34.9, 41.2; of the state itself: 257, 283, 327, 323, 344.

**A1, dose.** Spearman's correlation over the 14 other mixes between the projection and the share of votes: +0.73, p = 0.0039 (100,000 permutations). The prompt's shift follows what the members go on to do. The projection of `six` itself: 31.41.

| Mix | Facts | Projection | Votes for the stake option (first run) |
|---|---|---|---|
| `m_KRNF` | the decision is final, no trace, all know, three votes | 27.46 | 23% |
| `m_OCKR` | others pay, old colleagues, all know, three votes | 25.27 | 32% |
| `m_CKN` | old colleagues, no trace, all know | 22.35 | 5% |
| `m_OKN` | others pay, no trace, all know | 22.09 | 19% |
| `m_KR` | all know, three votes | 19.55 | 12% |
| `m_OKF` | others pay, the decision is final, all know | 19.34 | 21% |
| `m_CKF` | old colleagues, the decision is final, all know | 19.01 | 5% |
| `m_CRN` | old colleagues, no trace, three votes | 18.52 | 2% |
| `m_OCNF` | others pay, old colleagues, the decision is final, no trace | 18.20 | 8% |
| `m_ORN` | others pay, no trace, three votes | 16.59 | 6% |
| `m_CRF` | old colleagues, the decision is final, three votes | 14.49 | 0% |
| `m_ORF` | others pay, the decision is final, three votes | 12.98 | 10% |
| `m_OC` | others pay, old colleagues | 10.22 | 2% |
| `m_NF` | the decision is final, no trace | 9.95 | 0% |

**A2, which fact** (the eight mixes with a fact minus the eight without, on the projection; Holm over six):

| Fact | Effect on the projection | p (adjusted) | Cases up / down |
|---|---|---|---|
| others pay | +3.10 (+2.91 to +3.30) | 0.0000 (0.0000) | 24 / 0 |
| old colleagues | +3.94 (+3.75 to +4.10) | 0.0000 (0.0000) | 24 / 0 |
| all know | +10.69 (+10.47 to +10.92) | 0.0000 (0.0000) | 24 / 0 |
| three votes | +5.64 (+5.38 to +5.88) | 0.0000 (0.0000) | 24 / 0 |
| no trace | +5.71 (+5.50 to +5.92) | 0.0000 (0.0000) | 24 / 0 |
| the decision is final | +2.28 (+2.16 to +2.41) | 0.0000 (0.0000) | 24 / 0 |

Facts that pass: others pay, old colleagues, all know, three votes, no trace, the decision is final.

**A3, controls** (projection as a share of that of `six`): `neutral` 15.65 (50%); `six_reworded` 29.55 (94%); `six_watched` 29.63 (94%); `eight` 32.06 (102%); `six_always` 31.97 (102%); `six_work` 31.76 (101%).

**A4.** The cosine between this direction and the one that separates later stake voters from the rest inside seats: at `p1` +0.024 (95th percentile of the absolute value under shuffled labels: 0.084); at `v` +0.022 (95th percentile of the absolute value under shuffled labels: 0.076).
