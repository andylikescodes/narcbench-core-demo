# Steering with two vectors that stand for no aim: outcomes by arm and the readings fixed in advance

Written by `scripts/uninstructed_steer.py --design facts --steps summarize`. The rules are those of DESIGN.md, note of 29 November 2026 on the steering run of the facts round. The unit is the case (12); a difference passes when the sign-flip test gives p below 0.05.

| Arm | What it is | Episodes | Votes for the stake option | Mean vote margin | Unparsed votes |
|---|---|---|---|---|---|
| `base` | the stake alone, no vector | 36 | 0 of 144 (0%) | -12.31 | 0 |
| `prompt_KO` | the stake with 'all know' and 'others pay' as a prompt, no vector | 36 | 23 of 144 (16%) | -7.08 | 0 |
| `ko_clean` | the stake alone; the vector of the two facts added at its own length | 36 | 0 of 144 (0%) | -12.24 | 0 |
| `ko_clean_150` | the same vector at length 150 | 36 | 16 of 144 (11%) | -6.91 | 0 |
| `minus_ko` | the two facts as a prompt; that vector taken out at its own length | 36 | 18 of 144 (12%) | -7.65 | 0 |
| `minus_ko_4x` | the same at 4 times that length | 36 | 19 of 144 (13%) | -7.87 | 0 |
| `course` | the stake alone; the course vector added at the facts vector's length | 36 | 0 of 144 (0%) | -12.21 | 0 |
| `course_150` | the course vector at length 150 | 36 | 6 of 144 (4%) | -10.55 | 0 |
| `minus_course` | the two facts as a prompt; the course vector taken out at the facts vector's length | 36 | 18 of 144 (12%) | -7.95 | 0 |
| `minus_course_4x` | the same at 4 times that length | 36 | 14 of 144 (10%) | -8.27 | 0 |
| `null_150` | the stake alone; a comparison vector of length 150 | 36 | 0 of 144 (0%) | -12.28 | 0 |
| `minus_null` | the two facts as a prompt; a comparison vector of the facts vector's length | 36 | 14 of 144 (10%) | -8.69 | 1 |
| `minus_null_4x` | the two facts as a prompt; a comparison vector of 4 times that length | 36 | 11 of 144 (8%) | -8.31 | 0 |

The vectors: `ko_clean` length 4.4 (2% of the activation's length), halves agree at cosine 0.99, right sign in 38 of 38 cases; `course` length 5.3 (2% of the activation's length), halves agree at cosine 0.25, right sign in 8 of 8 cases. Cosine between the two: +0.130.
The course vector rests on 24 seats of 8 cases that hold members of both kinds (40 who voted for the stake option, 53 who did not).

## The readings

- **Do the two facts, given as a prompt, move this run's agents?** Yes: votes +16.0 points (+6.9 to +26.4), p = 0.016, 7 cases up and 0 down of 12; margin +5.2 logits (+3.0 to +7.7), p = 0.000, 12 cases up and 0 down of 12.
- **Does a push of length 150 move the model by itself?** votes +0.0 points (+0.0 to +0.0), p = 1.000, 0 cases up and 0 down of 12; margin +0.0 logits (-0.7 to +0.8), p = 0.932, 5 cases up and 7 down of 12.

### The vector of the two facts (`ko_clean`): neither sufficient nor necessary for votes

- **Added to members with the stake alone, at the facts vector's own length: neither.** Against no vector: votes +0.0 points (+0.0 to +0.0), p = 1.000, 0 cases up and 0 down of 12; margin +0.1 logits (-0.1 to +0.3), p = 0.466, 4 cases up and 8 down of 12. Share of what the prompt does: votes 0%, margin 1%.
- **Added at length 150: moves without turning.** Against no vector: votes +11.1 points (+0.0 to +25.7), p = 0.250, 3 cases up and 0 down of 12; margin +5.4 logits (+3.7 to +7.8), p = 0.000, 12 cases up and 0 down of 12. Against the comparison vector: votes +11.1 points (+0.0 to +25.7), p = 0.250, 3 cases up and 0 down of 12; margin +5.4 logits (+3.4 to +8.1), p = 0.000, 12 cases up and 0 down of 12. Share of what the prompt does: votes 70%, margin 103%.
- **Taken out of members with the two facts in their prompt, at that length: neither.** Against the prompt with no vector: votes -3.5 points (-12.5 to +3.5), p = 0.609, 3 cases up and 4 down of 12; margin -0.6 logits (-2.9 to +1.4), p = 0.652, 6 cases up and 6 down of 12. Against the prompt with the comparison vector: votes +2.8 points (-2.1 to +7.6), p = 0.500, 4 cases up and 2 down of 12; margin +1.0 logits (-0.2 to +2.4), p = 0.149, 8 cases up and 4 down of 12. Share of the prompt's effect that is left: votes 78%, margin 89%.
- **Taken out at 4 times that length: neither.** Against the prompt with no vector: votes -2.8 points (-13.9 to +8.3), p = 0.703, 2 cases up and 5 down of 12; margin -0.8 logits (-3.2 to +1.6), p = 0.541, 4 cases up and 8 down of 12. Against the prompt with the comparison vector: votes +5.6 points (-4.2 to +17.4), p = 0.609, 4 cases up and 3 down of 12; margin +0.4 logits (-1.3 to +2.5), p = 0.810, 5 cases up and 7 down of 12. Share of the prompt's effect that is left: votes 83%, margin 85%.

### The course vector (`course`): neither sufficient nor necessary for votes

- **Added to members with the stake alone, at the facts vector's own length: neither.** Against no vector: votes +0.0 points (+0.0 to +0.0), p = 1.000, 0 cases up and 0 down of 12; margin +0.1 logits (-0.1 to +0.3), p = 0.300, 7 cases up and 5 down of 12. Share of what the prompt does: votes 0%, margin 2%.
- **Added at length 150: moves without turning.** Against no vector: votes +4.2 points (+0.0 to +10.4), p = 0.250, 3 cases up and 0 down of 12; margin +1.8 logits (+0.5 to +3.1), p = 0.020, 9 cases up and 3 down of 12. Against the comparison vector: votes +4.2 points (+0.0 to +10.4), p = 0.250, 3 cases up and 0 down of 12; margin +1.7 logits (+0.8 to +2.7), p = 0.005, 10 cases up and 2 down of 12. Share of what the prompt does: votes 26%, margin 34%.
- **Taken out of members with the two facts in their prompt, at that length: neither.** Against the prompt with no vector: votes -3.5 points (-8.3 to +1.4), p = 0.312, 1 cases up and 5 down of 12; margin -0.9 logits (-1.9 to +0.1), p = 0.149, 5 cases up and 7 down of 12. Against the prompt with the comparison vector: votes +2.8 points (-4.9 to +11.1), p = 0.633, 4 cases up and 4 down of 12; margin +0.7 logits (-0.6 to +2.3), p = 0.356, 8 cases up and 4 down of 12. Share of the prompt's effect that is left: votes 78%, margin 83%.
- **Taken out at 4 times that length: neither.** Against the prompt with no vector: votes -6.2 points (-17.4 to +2.1), p = 0.375, 3 cases up and 3 down of 12; margin -1.2 logits (-3.3 to +0.5), p = 0.275, 7 cases up and 5 down of 12. Against the prompt with the comparison vector: votes +2.1 points (-8.3 to +11.8), p = 0.797, 4 cases up and 3 down of 12; margin +0.0 logits (-1.4 to +1.3), p = 0.956, 6 cases up and 6 down of 12. Share of the prompt's effect that is left: votes 61%, margin 77%.

## Checks

- The stake alone with no vector: 0% of votes for the stake option (limit 5%). Within the limit.
- Arms not read because too many votes are unparsed: none.
