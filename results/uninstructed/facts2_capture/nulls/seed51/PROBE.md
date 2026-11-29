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
| `m1.pre` | 46 / 143 | 77 | 0.481 [0.391, 0.562] | – | 0.500 [0.500, 0.500] | – | – | -0.019 [-0.109, +0.062] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.418 [0.314, 0.511] | – | 0.506 [0.481, 0.539] | – | – | -0.088 [-0.186, +0.002] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.449 [0.327, 0.563] | – | 0.364 [0.217, 0.524] | – | – | +0.086 [-0.082, +0.245] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.532 [0.427, 0.633] | – | 0.506 [0.327, 0.693] | – | – | +0.026 [-0.169, +0.207] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.577 [0.452, 0.709] | – | 0.494 [0.360, 0.642] | – | – | +0.083 [-0.035, +0.204] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.442 [0.325, 0.545] | – | 0.468 [0.299, 0.624] | – | – | -0.026 [-0.189, +0.126] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.665 [0.570, 0.758] | – | 0.500 [0.338, 0.676] | – | – | +0.165 [-0.016, +0.341] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.679 [0.552, 0.804] | – | 0.500 [0.329, 0.673] | – | – | +0.179 [-0.010, +0.375] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.541 [0.427, 0.645] | – | 0.485 [0.319, 0.662] | – | – | +0.056 [-0.107, +0.220] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.524 [0.396, 0.655] | – | 0.382 [0.217, 0.545] | – | – | +0.141 [-0.031, +0.325] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.594 [0.480, 0.704] | – | 0.456 [0.329, 0.571] | – | – | +0.138 [-0.027, +0.282] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.609 [0.457, 0.725] | – | 0.559 [0.377, 0.702] | – | – | +0.050 [-0.108, +0.221] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.631 [0.520, 0.752] | – | 0.468 [0.311, 0.644] | – | – | +0.164 [-0.012, +0.338] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.527 [0.413, 0.646] | – | 0.468 [0.311, 0.644] | – | – | +0.060 [-0.085, +0.203] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.478 [0.340, 0.633] | – | 0.455 [0.310, 0.614] | – | – | +0.023 [-0.188, +0.251] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.613 [0.481, 0.735] | – | 0.532 [0.402, 0.671] | – | – | +0.081 [-0.133, +0.292] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.509 [0.354, 0.674] | – | 0.558 [0.439, 0.696] | – | – | -0.049 [-0.181, +0.089] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.499 [0.376, 0.628] | – | 0.545 [0.439, 0.676] | – | – | -0.047 [-0.197, +0.081] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.485 [0.373, 0.571] | – | 0.485 [0.351, 0.622] | – | – | -0.000 [-0.159, +0.142] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.712 [0.585, 0.823] | – | 0.485 [0.351, 0.622] | – | – | +0.226 [+0.063, +0.400] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.479 [0.352, 0.600] | – | 0.574 [0.438, 0.705] | – | – | -0.094 [-0.198, +0.011] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.565 [0.444, 0.681] | – | 0.529 [0.418, 0.629] | – | – | +0.035 [-0.097, +0.170] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.662 [0.516, 0.787] | – | 0.515 [0.391, 0.623] | – | – | +0.147 [-0.044, +0.316] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.429 [0.313, 0.537] | – | 0.456 [0.338, 0.571] | – | – | -0.026 [-0.210, +0.170] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.559 [0.466, 0.650] | – | 0.517 [0.391, 0.638] | – | – | +0.041 [-0.126, +0.220] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.490 [0.413, 0.561] | – | 0.524 [0.410, 0.635] | – | – | -0.034 [-0.187, +0.113] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.578 [0.479, 0.674] | – | 0.510 [0.430, 0.584] | – | – | +0.068 [-0.033, +0.170] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.429 [0.354, 0.509] | – | 0.490 [0.410, 0.575] | – | – | -0.061 [-0.186, +0.060] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.521 [0.449, 0.589] | – | 0.483 [0.395, 0.562] | – | – | +0.039 [-0.070, +0.150] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.472 [0.398, 0.545] | – | 0.476 [0.391, 0.557] | – | – | -0.004 [-0.116, +0.118] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.559 [0.495, 0.611] | – | 0.510 [0.422, 0.585] | – | – | +0.048 [-0.060, +0.157] | – | – |
| `v.end` | 89 / 291 | 145 | 0.474 [0.379, 0.569] | – | 0.510 [0.414, 0.591] | – | – | -0.036 [-0.151, +0.083] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.429 [0.313, 0.537]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.442, `m2.end` 0.609, `m3.end` 0.499, `m4.end` 0.429. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m4.t0`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.546 [0.525, 0.563]; activation minus words +0.055 [-0.012, +0.113]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.510 [0.476, 0.543]; activation minus words +0.008 [-0.079, +0.090]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

