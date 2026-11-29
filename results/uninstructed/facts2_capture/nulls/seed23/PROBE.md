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
| `m1.pre` | 46 / 143 | 77 | 0.491 [0.404, 0.570] | – | 0.500 [0.500, 0.500] | – | – | -0.009 [-0.096, +0.070] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.379 [0.312, 0.452] | – | 0.481 [0.451, 0.500] | – | – | -0.101 [-0.181, -0.014] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.526 [0.397, 0.640] | – | 0.565 [0.393, 0.735] | – | – | -0.039 [-0.210, +0.115] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.595 [0.522, 0.684] | – | 0.506 [0.353, 0.663] | – | – | +0.088 [-0.117, +0.281] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.543 [0.402, 0.691] | – | 0.519 [0.377, 0.660] | – | – | +0.023 [-0.140, +0.188] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.558 [0.435, 0.693] | – | 0.584 [0.429, 0.735] | – | – | -0.026 [-0.143, +0.104] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.485 [0.372, 0.614] | – | 0.500 [0.350, 0.655] | – | – | -0.015 [-0.226, +0.216] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.521 [0.379, 0.653] | – | 0.529 [0.389, 0.667] | – | – | -0.009 [-0.217, +0.179] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.518 [0.339, 0.724] | – | 0.485 [0.353, 0.613] | – | – | +0.032 [-0.180, +0.267] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.415 [0.302, 0.532] | – | 0.500 [0.342, 0.648] | – | – | -0.085 [-0.266, +0.100] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.532 [0.393, 0.667] | – | 0.426 [0.263, 0.587] | – | – | +0.106 [-0.127, +0.332] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.485 [0.320, 0.666] | – | 0.456 [0.306, 0.607] | – | – | +0.029 [-0.155, +0.227] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.462 [0.341, 0.597] | – | 0.455 [0.333, 0.581] | – | – | +0.008 [-0.185, +0.212] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.579 [0.468, 0.696] | – | 0.455 [0.333, 0.581] | – | – | +0.125 [-0.049, +0.312] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.561 [0.406, 0.712] | – | 0.429 [0.319, 0.552] | – | – | +0.132 [-0.033, +0.288] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.670 [0.531, 0.800] | – | 0.532 [0.410, 0.672] | – | – | +0.138 [-0.076, +0.334] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.610 [0.477, 0.747] | – | 0.494 [0.350, 0.653] | – | – | +0.117 [-0.089, +0.313] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.452 [0.327, 0.608] | – | 0.506 [0.382, 0.652] | – | – | -0.055 [-0.223, +0.120] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.479 [0.377, 0.590] | – | 0.515 [0.369, 0.645] | – | – | -0.035 [-0.207, +0.152] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.509 [0.363, 0.654] | – | 0.515 [0.369, 0.645] | – | – | -0.006 [-0.178, +0.170] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.456 [0.268, 0.622] | – | 0.515 [0.368, 0.649] | – | – | -0.059 [-0.284, +0.116] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.518 [0.357, 0.667] | – | 0.574 [0.468, 0.678] | – | – | -0.056 [-0.190, +0.048] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.574 [0.411, 0.697] | – | 0.559 [0.419, 0.707] | – | – | +0.015 [-0.139, +0.159] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.615 [0.506, 0.726] | – | 0.544 [0.411, 0.698] | – | – | +0.071 [-0.085, +0.197] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.462 [0.395, 0.543] | – | 0.510 [0.425, 0.586] | – | – | -0.048 [-0.134, +0.055] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.437 [0.369, 0.522] | – | 0.510 [0.415, 0.592] | – | – | -0.073 [-0.201, +0.066] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.510 [0.459, 0.554] | – | 0.538 [0.429, 0.634] | – | – | -0.028 [-0.142, +0.095] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.534 [0.465, 0.605] | – | 0.524 [0.433, 0.613] | – | – | +0.010 [-0.087, +0.118] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.483 [0.408, 0.573] | – | 0.503 [0.390, 0.609] | – | – | -0.021 [-0.152, +0.129] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.553 [0.449, 0.655] | – | 0.517 [0.414, 0.619] | – | – | +0.036 [-0.149, +0.213] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.537 [0.473, 0.602] | – | 0.538 [0.434, 0.639] | – | – | -0.001 [-0.140, +0.143] | – | – |
| `v.end` | 89 / 291 | 145 | 0.538 [0.445, 0.642] | – | 0.497 [0.404, 0.591] | – | – | +0.041 [-0.098, +0.179] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.615 [0.506, 0.726]. Yes: the interval is above 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.558, `m2.end` 0.485, `m3.end` 0.452, `m4.end` 0.615. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.522 [0.490, 0.555]; activation minus words +0.016 [-0.059, +0.086]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.507 [0.480, 0.536]; activation minus words -0.011 [-0.091, +0.074]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

