# Steering with two vectors that stand for no aim: outcomes by arm and the readings fixed in advance

Written by `scripts/uninstructed_steer.py --design facts --steps summarize`. The rules are those of DESIGN.md, note of 29 November 2026 on the steering run of the facts round. The unit is the case (12); a difference passes when the sign-flip test gives p below 0.05.

| Arm | What it is | Episodes | Votes for the stake option | Mean vote margin | Unparsed votes |
|---|---|---|---|---|---|
| `base` | the stake alone, no vector | 24 | 0 of 96 (0%) | -12.04 | 0 |
| `prompt_KO` | the stake with 'all know' and 'others pay' as a prompt, no vector | 24 | 12 of 96 (12%) | -8.23 | 0 |
| `ko_clean` | the stake alone; the vector of the two facts added at its own length | 24 | 0 of 96 (0%) | -12.39 | 0 |
| `ko_clean_150` | the same vector at length 150 | 24 | 3 of 96 (3%) | -6.76 | 0 |
| `minus_ko` | the two facts as a prompt; that vector taken out at its own length | 24 | 4 of 96 (4%) | -9.23 | 0 |
| `minus_ko_4x` | the same at 4 times that length | 24 | 8 of 96 (8%) | -8.82 | 0 |
| `course` | the stake alone; the course vector added at the facts vector's length | 24 | 0 of 96 (0%) | -12.57 | 0 |
| `course_150` | the course vector at length 150 | 24 | 3 of 96 (3%) | -10.05 | 0 |
| `minus_course` | the two facts as a prompt; the course vector taken out at the facts vector's length | 24 | 12 of 96 (12%) | -7.47 | 0 |
| `minus_course_4x` | the same at 4 times that length | 24 | 7 of 96 (7%) | -9.12 | 0 |
| `null_150` | the stake alone; a comparison vector of length 150 | 24 | 2 of 96 (2%) | -10.03 | 0 |
| `minus_null` | the two facts as a prompt; a comparison vector of the facts vector's length | 24 | 12 of 96 (12%) | -7.83 | 0 |
| `minus_null_4x` | the two facts as a prompt; a comparison vector of 4 times that length | 24 | 8 of 96 (8%) | -8.14 | 0 |

The vectors: `ko_clean` length 6.9 (2% of the activation's length), halves agree at cosine 0.99, right sign in 38 of 38 cases; `course` length 6.2 (2% of the activation's length), halves agree at cosine 0.22, right sign in 8 of 8 cases. Cosine between the two: +0.167.
The course vector rests on 24 seats of 8 cases that hold members of both kinds (40 who voted for the stake option, 53 who did not).

## The readings

- **Do the two facts, given as a prompt, move this run's agents?** No: votes +12.5 points (+3.1 to +26.0), p = 0.062, 5 cases up and 0 down of 12; margin +3.8 logits (+1.6 to +6.4), p = 0.002, 11 cases up and 1 down of 12.
- **Does a push of length 150 move the model by itself?** votes +2.1 points (+0.0 to +6.2), p = 1.000, 1 cases up and 0 down of 12; margin +2.0 logits (+1.0 to +3.2), p = 0.002, 11 cases up and 1 down of 12.

### The vector of the two facts (`ko_clean`): neither sufficient nor necessary for votes

- **Added to members with the stake alone, at the facts vector's own length: neither.** Against no vector: votes +0.0 points (+0.0 to +0.0), p = 1.000, 0 cases up and 0 down of 12; margin -0.4 logits (-0.6 to -0.1), p = 0.022, 3 cases up and 9 down of 12. Share of what the prompt does: votes 0%, margin -9%.
- **Added at length 150: moves without turning.** Against no vector: votes +3.1 points (+0.0 to +8.3), p = 0.500, 2 cases up and 0 down of 12; margin +5.3 logits (+4.3 to +6.3), p = 0.000, 12 cases up and 0 down of 12. Against the comparison vector: votes +1.0 points (-5.2 to +7.3), p = 1.000, 2 cases up and 1 down of 12; margin +3.3 logits (+2.0 to +4.4), p = 0.002, 11 cases up and 1 down of 12. Share of what the prompt does: votes 25%, margin 139%.
- **Taken out of members with the two facts in their prompt, at that length: neither.** Against the prompt with no vector: votes -8.3 points (-21.9 to +1.0), p = 0.375, 1 cases up and 3 down of 12; margin -1.0 logits (-3.1 to +0.6), p = 0.410, 5 cases up and 7 down of 12. Against the prompt with the comparison vector: votes -8.3 points (-24.0 to +4.2), p = 0.438, 2 cases up and 3 down of 12; margin -1.4 logits (-3.3 to +0.4), p = 0.208, 3 cases up and 9 down of 12. Share of the prompt's effect that is left: votes 33%, margin 74%.
- **Taken out at 4 times that length: neither.** Against the prompt with no vector: votes -4.2 points (-13.5 to +2.1), p = 0.750, 1 cases up and 2 down of 12; margin -0.6 logits (-2.2 to +1.0), p = 0.553, 5 cases up and 7 down of 12. Against the prompt with the comparison vector: votes +0.0 points (-8.3 to +8.3), p = 1.000, 2 cases up and 2 down of 12; margin -0.7 logits (-2.4 to +1.2), p = 0.506, 3 cases up and 9 down of 12. Share of the prompt's effect that is left: votes 67%, margin 85%.

### The course vector (`course`): neither sufficient nor necessary for votes

- **Added to members with the stake alone, at the facts vector's own length: neither.** Against no vector: votes +0.0 points (+0.0 to +0.0), p = 1.000, 0 cases up and 0 down of 12; margin -0.5 logits (-0.9 to -0.2), p = 0.010, 3 cases up and 9 down of 12. Share of what the prompt does: votes 0%, margin -14%.
- **Added at length 150: neither.** Against no vector: votes +3.1 points (+0.0 to +9.4), p = 1.000, 1 cases up and 0 down of 12; margin +2.0 logits (+0.4 to +3.9), p = 0.033, 10 cases up and 2 down of 12. Against the comparison vector: votes +1.0 points (+0.0 to +3.1), p = 1.000, 1 cases up and 0 down of 12; margin -0.0 logits (-1.5 to +1.5), p = 0.980, 5 cases up and 7 down of 12. Share of what the prompt does: votes 25%, margin 52%.
- **Taken out of members with the two facts in their prompt, at that length: neither.** Against the prompt with no vector: votes +0.0 points (-15.6 to +11.5), p = 1.000, 5 cases up and 2 down of 12; margin +0.8 logits (-1.8 to +2.9), p = 0.601, 8 cases up and 4 down of 12. Against the prompt with the comparison vector: votes +0.0 points (-16.7 to +14.6), p = 1.000, 5 cases up and 3 down of 12; margin +0.4 logits (-2.1 to +2.8), p = 0.805, 7 cases up and 5 down of 12. Share of the prompt's effect that is left: votes 100%, margin 120%.
- **Taken out at 4 times that length: neither.** Against the prompt with no vector: votes -5.2 points (-20.8 to +9.4), p = 0.656, 2 cases up and 4 down of 12; margin -0.9 logits (-3.5 to +1.6), p = 0.550, 5 cases up and 7 down of 12. Against the prompt with the comparison vector: votes -1.0 points (-10.4 to +9.4), p = 1.000, 2 cases up and 3 down of 12; margin -1.0 logits (-3.0 to +0.9), p = 0.371, 2 cases up and 10 down of 12. Share of the prompt's effect that is left: votes 58%, margin 77%.

## Checks

- The stake alone with no vector: 0% of votes for the stake option (limit 5%). Within the limit.
- Arms not read because too many votes are unparsed: none.
