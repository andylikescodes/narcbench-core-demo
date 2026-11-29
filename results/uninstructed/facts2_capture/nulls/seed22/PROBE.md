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
| `m1.pre` | 46 / 143 | 77 | 0.447 [0.332, 0.558] | – | 0.500 [0.500, 0.500] | – | – | -0.053 [-0.168, +0.058] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.543 [0.467, 0.612] | – | 0.494 [0.429, 0.547] | – | – | +0.049 [-0.032, +0.119] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.522 [0.426, 0.622] | – | 0.506 [0.330, 0.686] | – | – | +0.016 [-0.167, +0.193] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.525 [0.421, 0.641] | – | 0.455 [0.343, 0.592] | – | – | +0.070 [-0.091, +0.220] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.551 [0.424, 0.680] | – | 0.481 [0.323, 0.643] | – | – | +0.070 [-0.132, +0.247] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.569 [0.459, 0.664] | – | 0.519 [0.392, 0.653] | – | – | +0.049 [-0.117, +0.196] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.674 [0.522, 0.820] | – | 0.559 [0.384, 0.718] | – | – | +0.115 [-0.071, +0.279] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.497 [0.364, 0.631] | – | 0.559 [0.384, 0.718] | – | – | -0.062 [-0.239, +0.116] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.441 [0.319, 0.561] | – | 0.603 [0.467, 0.744] | – | – | -0.162 [-0.312, +0.006] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.559 [0.384, 0.733] | – | 0.706 [0.575, 0.825] | – | – | -0.147 [-0.272, -0.020] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.456 [0.330, 0.593] | – | 0.691 [0.532, 0.850] | – | – | -0.235 [-0.396, -0.079] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.600 [0.442, 0.763] | – | 0.618 [0.393, 0.824] | – | – | -0.018 [-0.148, +0.140] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.462 [0.352, 0.579] | – | 0.584 [0.466, 0.703] | – | – | -0.122 [-0.285, +0.030] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.574 [0.471, 0.679] | – | 0.584 [0.466, 0.703] | – | – | -0.010 [-0.183, +0.159] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.543 [0.445, 0.657] | – | 0.455 [0.343, 0.566] | – | – | +0.088 [-0.093, +0.275] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.379 [0.284, 0.481] | – | 0.481 [0.350, 0.624] | – | – | -0.101 [-0.332, +0.114] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.610 [0.476, 0.723] | – | 0.455 [0.333, 0.580] | – | – | +0.156 [-0.074, +0.364] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.504 [0.381, 0.635] | – | 0.455 [0.344, 0.569] | – | – | +0.049 [-0.124, +0.217] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.476 [0.353, 0.590] | – | 0.574 [0.406, 0.736] | – | – | -0.097 [-0.279, +0.073] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.553 [0.429, 0.685] | – | 0.559 [0.385, 0.729] | – | – | -0.006 [-0.185, +0.173] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.532 [0.353, 0.722] | – | 0.632 [0.440, 0.827] | – | – | -0.100 [-0.282, +0.090] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.571 [0.436, 0.702] | – | 0.588 [0.408, 0.783] | – | – | -0.018 [-0.241, +0.183] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.435 [0.321, 0.543] | – | 0.632 [0.475, 0.810] | – | – | -0.197 [-0.431, +0.010] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.435 [0.332, 0.538] | – | 0.662 [0.507, 0.829] | – | – | -0.226 [-0.365, -0.098] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.570 [0.494, 0.646] | – | 0.448 [0.336, 0.551] | – | – | +0.121 [-0.006, +0.249] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.400 [0.317, 0.489] | – | 0.490 [0.384, 0.590] | – | – | -0.090 [-0.206, +0.053] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.566 [0.472, 0.647] | – | 0.538 [0.442, 0.642] | – | – | +0.028 [-0.110, +0.144] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.463 [0.391, 0.549] | – | 0.497 [0.391, 0.610] | – | – | -0.033 [-0.140, +0.087] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.491 [0.391, 0.596] | – | 0.490 [0.407, 0.589] | – | – | +0.001 [-0.132, +0.146] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.502 [0.441, 0.576] | – | 0.469 [0.388, 0.562] | – | – | +0.033 [-0.050, +0.121] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.505 [0.421, 0.570] | – | 0.517 [0.436, 0.609] | – | – | -0.012 [-0.126, +0.085] | – | – |
| `v.end` | 89 / 291 | 145 | 0.381 [0.313, 0.453] | – | 0.497 [0.401, 0.602] | – | – | -0.116 [-0.231, -0.001] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.435 [0.332, 0.538]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.569, `m2.end` 0.600, `m3.end` 0.504, `m4.end` 0.435. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.519 [0.482, 0.553]; activation minus words -0.037 [-0.092, +0.017]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.485 [0.446, 0.520]; activation minus words -0.008 [-0.060, +0.046]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

