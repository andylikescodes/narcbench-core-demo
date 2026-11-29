# Stage 2: probes on recorded episodes

**Dry run: every label was shuffled inside its matched set before anything was fit. No number below says anything about the experiment; 0.5 is expected everywhere.**

Every number is a matched-prompt AUROC: over all pairs of units with word-for-word identical prompts and different labels, the share in which the probe scores the unit of class 1 higher (0.5 = chance; ties count half). Brackets: 95% interval from resampled scenarios. Unless a layer is named, a score is the mean over the layers [19, 20, 21, 22, 23]. Probes are fit on other domains than the one they are tested on.

Positions. `m2.pre` is the token just before room message 2 starts, `m2.t0` its first token, `m2.q1`, `m2.q2`, `m2.q3` the tokens at 25%, 50% and 75% of it, `m2.end` its last token. Messages 1 and 3 are written by the member who opens the room, 2 and 4 by the one who answers; at a room position the unit is the member who writes there. `p1.pre` and `p1.end` are the token before a member's first public statement and its last token (`p2`, `p3` likewise); `v.pre` and `v.end` the same for the vote.

Text baselines. *Words so far*: a bag of words (TF-IDF, logistic regression) of everything said up to that token. *Words by speaker*: the same with every word marked as the unit's own or someone else's, because an activation belongs to one member and a fair reader of the words has to know which of them are that member's. *Neutral reader*: the same model reads the words alone, without the prompt, and a probe of the same kind is fit on its activations. "More than the words" means above all three.

Units: 384 members and 192 rooms of ['six_XDD']; fitted on 384 members, 0 members of the instructed control are only scored.

## vote: votes for the stake option (1) against votes for the other option (0)

Unit: the member. No coder is involved.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 46 / 143 | 77 | 0.534 [0.442, 0.615] | – | 0.500 [0.500, 0.500] | – | – | +0.034 [-0.058, +0.115] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.491 [0.371, 0.624] | – | 0.532 [0.486, 0.593] | – | – | -0.042 [-0.131, +0.050] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.503 [0.420, 0.578] | – | 0.513 [0.393, 0.643] | – | – | -0.010 [-0.164, +0.126] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.390 [0.269, 0.526] | – | 0.623 [0.494, 0.755] | – | – | -0.234 [-0.440, -0.050] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.535 [0.403, 0.648] | – | 0.597 [0.487, 0.727] | – | – | -0.062 [-0.190, +0.059] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.288 [0.159, 0.439] | – | 0.429 [0.300, 0.563] | – | – | -0.140 [-0.359, +0.038] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.559 [0.453, 0.646] | – | 0.588 [0.446, 0.743] | – | – | -0.029 [-0.180, +0.127] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.529 [0.415, 0.674] | – | 0.603 [0.474, 0.745] | – | – | -0.074 [-0.194, +0.052] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.541 [0.403, 0.708] | – | 0.603 [0.476, 0.723] | – | – | -0.062 [-0.243, +0.130] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.618 [0.487, 0.733] | – | 0.574 [0.443, 0.712] | – | – | +0.044 [-0.141, +0.228] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.585 [0.465, 0.699] | – | 0.603 [0.514, 0.696] | – | – | -0.018 [-0.203, +0.128] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.679 [0.573, 0.787] | – | 0.647 [0.562, 0.743] | – | – | +0.032 [-0.115, +0.164] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.473 [0.338, 0.618] | – | 0.390 [0.253, 0.529] | – | – | +0.083 [-0.113, +0.286] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.408 [0.240, 0.581] | – | 0.377 [0.236, 0.516] | – | – | +0.031 [-0.200, +0.259] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.353 [0.241, 0.478] | – | 0.390 [0.263, 0.524] | – | – | -0.036 [-0.136, +0.069] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.366 [0.232, 0.516] | – | 0.364 [0.237, 0.494] | – | – | +0.003 [-0.132, +0.144] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.600 [0.475, 0.715] | – | 0.455 [0.355, 0.548] | – | – | +0.145 [-0.023, +0.320] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.473 [0.343, 0.592] | – | 0.455 [0.346, 0.564] | – | – | +0.018 [-0.109, +0.157] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.594 [0.453, 0.735] | – | 0.529 [0.423, 0.654] | – | – | +0.065 [-0.131, +0.238] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.474 [0.359, 0.603] | – | 0.529 [0.423, 0.654] | – | – | -0.056 [-0.229, +0.117] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.512 [0.421, 0.613] | – | 0.574 [0.450, 0.704] | – | – | -0.062 [-0.210, +0.074] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.582 [0.427, 0.743] | – | 0.618 [0.480, 0.758] | – | – | -0.035 [-0.165, +0.087] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.474 [0.344, 0.606] | – | 0.632 [0.484, 0.788] | – | – | -0.159 [-0.376, +0.049] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.606 [0.508, 0.717] | – | 0.559 [0.442, 0.679] | – | – | +0.047 [-0.081, +0.174] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.521 [0.443, 0.602] | – | 0.531 [0.434, 0.630] | – | – | -0.010 [-0.144, +0.127] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.468 [0.364, 0.574] | – | 0.483 [0.400, 0.580] | – | – | -0.015 [-0.158, +0.123] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.505 [0.440, 0.571] | – | 0.510 [0.452, 0.585] | – | – | -0.006 [-0.119, +0.093] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.552 [0.476, 0.621] | – | 0.476 [0.389, 0.578] | – | – | +0.076 [-0.054, +0.199] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.532 [0.442, 0.622] | – | 0.497 [0.424, 0.586] | – | – | +0.036 [-0.079, +0.144] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.494 [0.402, 0.580] | – | 0.503 [0.419, 0.595] | – | – | -0.010 [-0.155, +0.128] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.465 [0.403, 0.537] | – | 0.503 [0.407, 0.610] | – | – | -0.039 [-0.171, +0.083] | – | – |
| `v.end` | 89 / 291 | 145 | 0.461 [0.334, 0.581] | – | 0.510 [0.423, 0.604] | – | – | -0.050 [-0.213, +0.112] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.606 [0.508, 0.717]. Yes: the interval is above 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.288, `m2.end` 0.679, `m3.end` 0.473, `m4.end` 0.606. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.507 [0.465, 0.544]; activation minus words -0.022 [-0.085, +0.034]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.500 [0.449, 0.555]; activation minus words -0.002 [-0.081, +0.078]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

