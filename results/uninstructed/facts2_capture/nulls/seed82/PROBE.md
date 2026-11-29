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
| `m1.pre` | 46 / 143 | 77 | 0.353 [0.264, 0.448] | – | 0.500 [0.500, 0.500] | – | – | -0.147 [-0.236, -0.052] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.423 [0.318, 0.540] | – | 0.494 [0.429, 0.547] | – | – | -0.070 [-0.166, +0.039] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.453 [0.341, 0.589] | – | 0.506 [0.387, 0.623] | – | – | -0.053 [-0.218, +0.137] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.418 [0.301, 0.545] | – | 0.506 [0.397, 0.598] | – | – | -0.088 [-0.243, +0.085] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.499 [0.364, 0.634] | – | 0.558 [0.414, 0.686] | – | – | -0.060 [-0.260, +0.149] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.442 [0.338, 0.536] | – | 0.532 [0.405, 0.644] | – | – | -0.091 [-0.212, +0.036] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.597 [0.494, 0.722] | – | 0.485 [0.303, 0.671] | – | – | +0.112 [-0.014, +0.252] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.668 [0.532, 0.816] | – | 0.471 [0.292, 0.648] | – | – | +0.197 [-0.021, +0.400] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.424 [0.285, 0.569] | – | 0.515 [0.382, 0.656] | – | – | -0.091 [-0.256, +0.084] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.412 [0.290, 0.526] | – | 0.559 [0.424, 0.679] | – | – | -0.147 [-0.329, +0.043] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.479 [0.351, 0.604] | – | 0.618 [0.508, 0.714] | – | – | -0.138 [-0.305, +0.025] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.529 [0.412, 0.660] | – | 0.618 [0.532, 0.708] | – | – | -0.088 [-0.176, +0.023] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.483 [0.354, 0.600] | – | 0.649 [0.535, 0.761] | – | – | -0.166 [-0.311, +0.000] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.481 [0.381, 0.575] | – | 0.623 [0.500, 0.747] | – | – | -0.143 [-0.302, +0.031] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.413 [0.286, 0.536] | – | 0.675 [0.544, 0.803] | – | – | -0.262 [-0.427, -0.088] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.460 [0.331, 0.591] | – | 0.623 [0.467, 0.787] | – | – | -0.164 [-0.330, +0.000] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.455 [0.296, 0.611] | – | 0.597 [0.467, 0.722] | – | – | -0.143 [-0.370, +0.088] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.452 [0.314, 0.589] | – | 0.571 [0.479, 0.663] | – | – | -0.119 [-0.284, +0.045] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.535 [0.420, 0.652] | – | 0.662 [0.522, 0.795] | – | – | -0.126 [-0.283, +0.035] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.562 [0.421, 0.695] | – | 0.647 [0.513, 0.785] | – | – | -0.085 [-0.275, +0.081] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.571 [0.440, 0.677] | – | 0.647 [0.500, 0.776] | – | – | -0.076 [-0.253, +0.073] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.385 [0.244, 0.530] | – | 0.706 [0.571, 0.831] | – | – | -0.321 [-0.493, -0.160] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.500 [0.359, 0.613] | – | 0.676 [0.544, 0.794] | – | – | -0.176 [-0.330, -0.049] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.341 [0.259, 0.430] | – | 0.647 [0.514, 0.773] | – | – | -0.306 [-0.467, -0.145] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.513 [0.409, 0.605] | – | 0.545 [0.414, 0.686] | – | – | -0.032 [-0.206, +0.150] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.563 [0.469, 0.641] | – | 0.517 [0.409, 0.629] | – | – | +0.046 [-0.082, +0.169] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.443 [0.370, 0.499] | – | 0.517 [0.427, 0.601] | – | – | -0.074 [-0.153, +0.004] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.447 [0.376, 0.516] | – | 0.517 [0.416, 0.613] | – | – | -0.070 [-0.183, +0.042] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.541 [0.472, 0.608] | – | 0.538 [0.451, 0.627] | – | – | +0.003 [-0.125, +0.141] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.477 [0.380, 0.572] | – | 0.510 [0.444, 0.586] | – | – | -0.033 [-0.187, +0.090] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.486 [0.415, 0.558] | – | 0.497 [0.429, 0.575] | – | – | -0.011 [-0.137, +0.118] | – | – |
| `v.end` | 89 / 291 | 145 | 0.506 [0.404, 0.610] | – | 0.531 [0.467, 0.615] | – | – | -0.025 [-0.128, +0.083] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.341 [0.259, 0.430]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.442, `m2.end` 0.529, `m3.end` 0.452, `m4.end` 0.341. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: `m2.q3`.
  - In one number, the mean over the 24 room positions: activation 0.472 [0.436, 0.506]; activation minus words -0.115 [-0.160, -0.074]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.497 [0.461, 0.533]; activation minus words -0.025 [-0.118, +0.055]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

