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
| `m1.pre` | 46 / 143 | 77 | 0.505 [0.418, 0.591] | – | 0.500 [0.500, 0.500] | – | – | +0.005 [-0.082, +0.091] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.427 [0.367, 0.496] | – | 0.481 [0.451, 0.500] | – | – | -0.053 [-0.116, +0.016] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.523 [0.419, 0.616] | – | 0.481 [0.366, 0.589] | – | – | +0.043 [-0.045, +0.140] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.519 [0.417, 0.612] | – | 0.390 [0.260, 0.500] | – | – | +0.130 [+0.000, +0.286] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.558 [0.403, 0.712] | – | 0.442 [0.299, 0.578] | – | – | +0.117 [-0.089, +0.323] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.540 [0.450, 0.633] | – | 0.390 [0.246, 0.541] | – | – | +0.151 [-0.000, +0.289] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.432 [0.283, 0.571] | – | 0.485 [0.350, 0.619] | – | – | -0.053 [-0.208, +0.105] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.497 [0.362, 0.627] | – | 0.500 [0.377, 0.630] | – | – | -0.003 [-0.180, +0.174] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.394 [0.252, 0.527] | – | 0.471 [0.340, 0.600] | – | – | -0.076 [-0.255, +0.093] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.441 [0.262, 0.586] | – | 0.471 [0.309, 0.636] | – | – | -0.029 [-0.217, +0.106] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.529 [0.428, 0.642] | – | 0.441 [0.289, 0.590] | – | – | +0.088 [-0.026, +0.219] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.418 [0.297, 0.528] | – | 0.559 [0.416, 0.692] | – | – | -0.141 [-0.273, -0.002] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.390 [0.247, 0.531] | – | 0.506 [0.337, 0.682] | – | – | -0.117 [-0.323, +0.092] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.470 [0.346, 0.597] | – | 0.494 [0.325, 0.671] | – | – | -0.023 [-0.245, +0.185] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.525 [0.397, 0.653] | – | 0.519 [0.347, 0.692] | – | – | +0.005 [-0.211, +0.243] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.314 [0.221, 0.410] | – | 0.468 [0.292, 0.648] | – | – | -0.153 [-0.365, +0.035] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.610 [0.490, 0.739] | – | 0.545 [0.350, 0.733] | – | – | +0.065 [-0.177, +0.314] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.486 [0.329, 0.619] | – | 0.519 [0.344, 0.680] | – | – | -0.034 [-0.214, +0.117] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.421 [0.299, 0.548] | – | 0.544 [0.390, 0.681] | – | – | -0.124 [-0.290, +0.084] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.426 [0.331, 0.506] | – | 0.544 [0.390, 0.681] | – | – | -0.118 [-0.275, +0.036] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.576 [0.452, 0.694] | – | 0.529 [0.404, 0.648] | – | – | +0.047 [-0.088, +0.165] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.491 [0.361, 0.633] | – | 0.559 [0.455, 0.667] | – | – | -0.068 [-0.217, +0.080] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.518 [0.364, 0.664] | – | 0.500 [0.408, 0.609] | – | – | +0.018 [-0.167, +0.185] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.412 [0.293, 0.528] | – | 0.603 [0.486, 0.726] | – | – | -0.191 [-0.387, -0.019] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.491 [0.412, 0.579] | – | 0.545 [0.460, 0.624] | – | – | -0.054 [-0.144, +0.054] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.501 [0.423, 0.584] | – | 0.503 [0.410, 0.591] | – | – | -0.003 [-0.117, +0.131] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.534 [0.474, 0.594] | – | 0.490 [0.406, 0.579] | – | – | +0.044 [-0.051, +0.142] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.560 [0.482, 0.651] | – | 0.490 [0.408, 0.573] | – | – | +0.070 [-0.050, +0.190] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.486 [0.420, 0.549] | – | 0.510 [0.424, 0.607] | – | – | -0.025 [-0.145, +0.079] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.415 [0.350, 0.491] | – | 0.497 [0.387, 0.614] | – | – | -0.081 [-0.214, +0.056] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.497 [0.419, 0.577] | – | 0.531 [0.439, 0.634] | – | – | -0.034 [-0.164, +0.110] | – | – |
| `v.end` | 89 / 291 | 145 | 0.462 [0.396, 0.536] | – | 0.503 [0.429, 0.577] | – | – | -0.041 [-0.115, +0.040] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.412 [0.293, 0.528]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.540, `m2.end` 0.418, `m3.end` 0.486, `m4.end` 0.412. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q2`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.476 [0.433, 0.519]; activation minus words -0.021 [-0.084, +0.041]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.493 [0.459, 0.528]; activation minus words -0.016 [-0.100, +0.071]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

