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
| `m1.pre` | 46 / 143 | 77 | 0.504 [0.435, 0.573] | – | 0.500 [0.500, 0.500] | – | – | +0.004 [-0.065, +0.073] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.499 [0.415, 0.594] | – | 0.506 [0.481, 0.539] | – | – | -0.008 [-0.107, +0.099] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.374 [0.252, 0.498] | – | 0.416 [0.281, 0.556] | – | – | -0.042 [-0.224, +0.160] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.483 [0.405, 0.561] | – | 0.494 [0.389, 0.597] | – | – | -0.010 [-0.118, +0.088] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.473 [0.398, 0.560] | – | 0.442 [0.287, 0.593] | – | – | +0.031 [-0.121, +0.197] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.538 [0.383, 0.695] | – | 0.494 [0.411, 0.586] | – | – | +0.044 [-0.081, +0.177] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.444 [0.324, 0.557] | – | 0.559 [0.411, 0.700] | – | – | -0.115 [-0.241, +0.032] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.409 [0.299, 0.532] | – | 0.559 [0.409, 0.703] | – | – | -0.150 [-0.279, -0.010] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.471 [0.292, 0.641] | – | 0.544 [0.385, 0.691] | – | – | -0.074 [-0.220, +0.066] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.515 [0.369, 0.675] | – | 0.426 [0.278, 0.565] | – | – | +0.088 [-0.116, +0.308] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.418 [0.263, 0.604] | – | 0.412 [0.250, 0.587] | – | – | +0.006 [-0.206, +0.250] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.506 [0.375, 0.629] | – | 0.309 [0.161, 0.458] | – | – | +0.197 [+0.057, +0.344] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.530 [0.428, 0.647] | – | 0.455 [0.369, 0.537] | – | – | +0.075 [-0.053, +0.240] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.738 [0.682, 0.796] | – | 0.468 [0.381, 0.553] | – | – | +0.270 [+0.167, +0.387] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.694 [0.577, 0.795] | – | 0.494 [0.385, 0.605] | – | – | +0.200 [+0.055, +0.354] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.340 [0.248, 0.420] | – | 0.506 [0.356, 0.650] | – | – | -0.166 [-0.328, -0.015] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.442 [0.339, 0.553] | – | 0.442 [0.288, 0.586] | – | – | +0.000 [-0.115, +0.126] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.447 [0.340, 0.555] | – | 0.442 [0.288, 0.571] | – | – | +0.005 [-0.162, +0.195] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.421 [0.247, 0.580] | – | 0.485 [0.310, 0.632] | – | – | -0.065 [-0.219, +0.082] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.400 [0.263, 0.541] | – | 0.485 [0.310, 0.632] | – | – | -0.085 [-0.223, +0.059] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.471 [0.315, 0.644] | – | 0.500 [0.343, 0.633] | – | – | -0.029 [-0.250, +0.203] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.491 [0.390, 0.590] | – | 0.456 [0.289, 0.593] | – | – | +0.035 [-0.152, +0.251] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.562 [0.451, 0.673] | – | 0.397 [0.260, 0.532] | – | – | +0.165 [+0.027, +0.323] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.524 [0.381, 0.657] | – | 0.368 [0.222, 0.500] | – | – | +0.156 [+0.018, +0.313] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.397 [0.318, 0.499] | – | 0.441 [0.322, 0.560] | – | – | -0.044 [-0.196, +0.115] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.486 [0.392, 0.568] | – | 0.490 [0.391, 0.580] | – | – | -0.004 [-0.151, +0.150] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.458 [0.381, 0.540] | – | 0.441 [0.356, 0.515] | – | – | +0.017 [-0.105, +0.146] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.473 [0.380, 0.561] | – | 0.441 [0.352, 0.513] | – | – | +0.032 [-0.079, +0.175] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.483 [0.402, 0.559] | – | 0.455 [0.355, 0.547] | – | – | +0.028 [-0.096, +0.163] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.524 [0.445, 0.619] | – | 0.469 [0.346, 0.583] | – | – | +0.055 [-0.099, +0.244] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.379 [0.306, 0.464] | – | 0.476 [0.370, 0.572] | – | – | -0.097 [-0.233, +0.064] | – | – |
| `v.end` | 89 / 291 | 145 | 0.501 [0.392, 0.607] | – | 0.469 [0.372, 0.566] | – | – | +0.032 [-0.109, +0.182] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.524 [0.381, 0.657]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.538, `m2.end` 0.506, `m3.end` 0.447, `m4.end` 0.524. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.end`, `m3.t0`, `m3.q1`, `m4.q3`, `m4.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.487 [0.446, 0.527]; activation minus words +0.022 [-0.028, +0.077]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.463 [0.429, 0.499]; activation minus words +0.002 [-0.089, +0.111]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

