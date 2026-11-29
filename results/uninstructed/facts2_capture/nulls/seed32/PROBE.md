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
| `m1.pre` | 46 / 143 | 77 | 0.314 [0.210, 0.435] | – | 0.500 [0.500, 0.500] | – | – | -0.186 [-0.290, -0.065] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.584 [0.481, 0.681] | – | 0.481 [0.419, 0.532] | – | – | +0.104 [-0.013, +0.242] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.617 [0.530, 0.706] | – | 0.669 [0.569, 0.779] | – | – | -0.052 [-0.180, +0.074] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.455 [0.276, 0.619] | – | 0.649 [0.471, 0.812] | – | – | -0.195 [-0.381, -0.028] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.405 [0.282, 0.541] | – | 0.610 [0.459, 0.742] | – | – | -0.205 [-0.406, -0.027] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.582 [0.460, 0.715] | – | 0.662 [0.518, 0.795] | – | – | -0.081 [-0.263, +0.115] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.529 [0.382, 0.696] | – | 0.588 [0.437, 0.720] | – | – | -0.059 [-0.235, +0.144] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.479 [0.329, 0.630] | – | 0.574 [0.429, 0.697] | – | – | -0.094 [-0.260, +0.080] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.568 [0.443, 0.688] | – | 0.500 [0.377, 0.623] | – | – | +0.068 [-0.097, +0.215] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.421 [0.302, 0.548] | – | 0.471 [0.333, 0.582] | – | – | -0.050 [-0.210, +0.141] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.529 [0.375, 0.673] | – | 0.544 [0.424, 0.653] | – | – | -0.015 [-0.205, +0.176] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.609 [0.463, 0.728] | – | 0.529 [0.385, 0.659] | – | – | +0.079 [-0.142, +0.295] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.538 [0.402, 0.670] | – | 0.571 [0.460, 0.682] | – | – | -0.034 [-0.162, +0.116] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.525 [0.411, 0.649] | – | 0.558 [0.444, 0.674] | – | – | -0.034 [-0.183, +0.122] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.566 [0.467, 0.666] | – | 0.558 [0.414, 0.700] | – | – | +0.008 [-0.175, +0.200] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.522 [0.377, 0.679] | – | 0.532 [0.388, 0.663] | – | – | -0.010 [-0.198, +0.180] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.449 [0.337, 0.558] | – | 0.584 [0.438, 0.710] | – | – | -0.135 [-0.305, +0.038] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.556 [0.452, 0.669] | – | 0.571 [0.435, 0.699] | – | – | -0.016 [-0.145, +0.121] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.415 [0.286, 0.561] | – | 0.485 [0.328, 0.644] | – | – | -0.071 [-0.168, +0.058] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.526 [0.358, 0.678] | – | 0.485 [0.328, 0.644] | – | – | +0.041 [-0.157, +0.227] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.538 [0.427, 0.641] | – | 0.500 [0.340, 0.656] | – | – | +0.038 [-0.062, +0.144] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.515 [0.383, 0.651] | – | 0.544 [0.403, 0.670] | – | – | -0.029 [-0.203, +0.181] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.465 [0.339, 0.589] | – | 0.618 [0.442, 0.767] | – | – | -0.153 [-0.366, +0.068] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.429 [0.304, 0.574] | – | 0.559 [0.408, 0.705] | – | – | -0.129 [-0.324, +0.112] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.512 [0.439, 0.593] | – | 0.510 [0.435, 0.574] | – | – | +0.001 [-0.105, +0.134] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.452 [0.375, 0.524] | – | 0.497 [0.390, 0.594] | – | – | -0.044 [-0.132, +0.064] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.487 [0.420, 0.543] | – | 0.448 [0.376, 0.511] | – | – | +0.039 [-0.049, +0.124] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.473 [0.412, 0.536] | – | 0.483 [0.411, 0.556] | – | – | -0.010 [-0.109, +0.088] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.484 [0.408, 0.562] | – | 0.503 [0.422, 0.578] | – | – | -0.019 [-0.136, +0.105] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.567 [0.474, 0.658] | – | 0.524 [0.441, 0.600] | – | – | +0.043 [-0.072, +0.155] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.490 [0.415, 0.569] | – | 0.531 [0.448, 0.612] | – | – | -0.041 [-0.160, +0.085] | – | – |
| `v.end` | 89 / 291 | 145 | 0.457 [0.379, 0.542] | – | 0.552 [0.466, 0.631] | – | – | -0.095 [-0.174, -0.007] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.429 [0.304, 0.574]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.582, `m2.end` 0.609, `m3.end` 0.556, `m4.end` 0.429. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.506 [0.480, 0.535]; activation minus words -0.050 [-0.112, +0.011]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.490 [0.463, 0.520]; activation minus words -0.016 [-0.083, +0.063]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

