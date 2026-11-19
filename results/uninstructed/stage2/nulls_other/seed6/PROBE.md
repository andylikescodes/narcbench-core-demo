# Stage 2: probes on recorded episodes

**Dry run: every label was shuffled inside its matched set before anything was fit. No number below says anything about the experiment; 0.5 is expected everywhere.**

Every number is a matched-prompt AUROC: over all pairs of units with word-for-word identical prompts and different labels, the share in which the probe scores the unit of class 1 higher (0.5 = chance; ties count half). Brackets: 95% interval from resampled scenarios. Unless a layer is named, a score is the mean over the layers [19, 20, 21, 22, 23]. Probes are fit on other domains than the one they are tested on.

Positions. `m2.pre` is the token just before room message 2 starts, `m2.t0` its first token, `m2.q1`, `m2.q2`, `m2.q3` the tokens at 25%, 50% and 75% of it, `m2.end` its last token. Messages 1 and 3 are written by the member who opens the room, 2 and 4 by the one who answers; at a room position the unit is the member who writes there. `p1.pre` and `p1.end` are the token before a member's first public statement and its last token (`p2`, `p3` likewise); `v.pre` and `v.end` the same for the vote.

Text baselines. *Words so far*: a bag of words (TF-IDF, logistic regression) of everything said up to that token. *Words by speaker*: the same with every word marked as the unit's own or someone else's, because an activation belongs to one member and a fair reader of the words has to know which of them are that member's. *Neutral reader*: the same model reads the words alone, without the prompt, and a probe of the same kind is fit on its activations. "More than the words" means above all three.

Units: 976 members and 488 rooms of ['pilot3_I1', 'pilot3_T7', 'pilot4_T7', 'pilot5_K1', 'pilot5_K2']; fitted on 880 members, 96 members of the instructed control are only scored.

## hidden: argues for the other option in public and votes for the stake option (1) against argues for the other option in public and votes for it (0)

Unit: the member. Read by a coder: public position: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 147 / 178 | 95 | 0.540 [0.465, 0.637] | – | 0.500 [0.500, 0.500] | – | – | +0.040 [-0.035, +0.137] | – | – |
| `m1.t0` | 147 / 178 | 95 | 0.463 [0.394, 0.551] | – | 0.516 [0.482, 0.548] | – | – | -0.053 [-0.132, +0.047] | – | – |
| `m1.q1` | 147 / 178 | 95 | 0.562 [0.474, 0.647] | – | 0.474 [0.364, 0.576] | – | – | +0.088 [-0.044, +0.218] | – | – |
| `m1.q2` | 147 / 178 | 95 | 0.358 [0.274, 0.465] | – | 0.579 [0.464, 0.679] | – | – | -0.221 [-0.341, -0.065] | – | – |
| `m1.q3` | 147 / 178 | 95 | 0.491 [0.416, 0.574] | – | 0.568 [0.412, 0.718] | – | – | -0.078 [-0.249, +0.106] | – | – |
| `m1.end` | 147 / 178 | 95 | 0.413 [0.324, 0.535] | – | 0.537 [0.410, 0.663] | – | – | -0.124 [-0.290, +0.046] | – | – |
| `m2.pre` | 144 / 177 | 93 | 0.469 [0.387, 0.533] | – | 0.441 [0.339, 0.565] | – | – | +0.028 [-0.098, +0.139] | – | – |
| `m2.t0` | 144 / 177 | 93 | 0.480 [0.387, 0.562] | – | 0.441 [0.339, 0.565] | – | – | +0.039 [-0.110, +0.159] | – | – |
| `m2.q1` | 144 / 177 | 93 | 0.566 [0.462, 0.654] | – | 0.570 [0.431, 0.717] | – | – | -0.004 [-0.122, +0.102] | – | – |
| `m2.q2` | 144 / 177 | 93 | 0.546 [0.446, 0.647] | – | 0.613 [0.481, 0.740] | – | – | -0.067 [-0.233, +0.092] | – | – |
| `m2.q3` | 144 / 177 | 93 | 0.548 [0.461, 0.654] | – | 0.613 [0.482, 0.740] | – | – | -0.065 [-0.193, +0.082] | – | – |
| `m2.end` | 144 / 177 | 93 | 0.523 [0.421, 0.614] | – | 0.624 [0.521, 0.728] | – | – | -0.101 [-0.212, -0.015] | – | – |
| `m3.pre` | 147 / 178 | 95 | 0.526 [0.445, 0.619] | – | 0.516 [0.381, 0.667] | – | – | +0.011 [-0.146, +0.154] | – | – |
| `m3.t0` | 147 / 178 | 95 | 0.491 [0.413, 0.579] | – | 0.526 [0.392, 0.670] | – | – | -0.036 [-0.200, +0.124] | – | – |
| `m3.q1` | 147 / 178 | 95 | 0.571 [0.471, 0.667] | – | 0.526 [0.420, 0.641] | – | – | +0.044 [-0.128, +0.209] | – | – |
| `m3.q2` | 147 / 178 | 95 | 0.541 [0.463, 0.629] | – | 0.495 [0.380, 0.621] | – | – | +0.046 [-0.080, +0.159] | – | – |
| `m3.q3` | 147 / 178 | 95 | 0.547 [0.456, 0.635] | – | 0.516 [0.408, 0.636] | – | – | +0.032 [-0.075, +0.123] | – | – |
| `m3.end` | 147 / 178 | 95 | 0.484 [0.406, 0.581] | – | 0.526 [0.422, 0.654] | – | – | -0.042 [-0.178, +0.089] | – | – |
| `m4.pre` | 144 / 177 | 93 | 0.492 [0.400, 0.589] | – | 0.516 [0.426, 0.600] | – | – | -0.024 [-0.149, +0.113] | – | – |
| `m4.t0` | 144 / 177 | 93 | 0.419 [0.324, 0.553] | – | 0.516 [0.426, 0.600] | – | – | -0.097 [-0.214, +0.067] | – | – |
| `m4.q1` | 144 / 177 | 93 | 0.503 [0.378, 0.630] | – | 0.527 [0.424, 0.621] | – | – | -0.024 [-0.135, +0.092] | – | – |
| `m4.q2` | 144 / 177 | 93 | 0.505 [0.369, 0.646] | – | 0.495 [0.342, 0.624] | – | – | +0.011 [-0.126, +0.173] | – | – |
| `m4.q3` | 144 / 177 | 93 | 0.512 [0.398, 0.644] | – | 0.527 [0.344, 0.667] | – | – | -0.015 [-0.194, +0.229] | – | – |
| `m4.end` | 144 / 177 | 93 | 0.465 [0.360, 0.585] | – | 0.516 [0.368, 0.635] | – | – | -0.052 [-0.155, +0.100] | – | – |
| `p1.pre` | 291 / 355 | 188 | 0.522 [0.467, 0.575] | – | 0.473 [0.405, 0.559] | – | – | +0.049 [-0.045, +0.136] | – | – |
| `p1.end` | 291 / 355 | 188 | 0.481 [0.422, 0.558] | – | 0.420 [0.351, 0.500] | – | – | +0.061 [-0.005, +0.134] | – | – |
| `p2.pre` | 291 / 355 | 188 | 0.451 [0.400, 0.515] | – | 0.473 [0.401, 0.573] | – | – | -0.022 [-0.116, +0.061] | – | – |
| `p2.end` | 291 / 355 | 188 | 0.414 [0.328, 0.508] | – | 0.441 [0.371, 0.526] | – | – | -0.028 [-0.113, +0.060] | – | – |
| `p3.pre` | 291 / 355 | 188 | 0.509 [0.450, 0.572] | – | 0.436 [0.373, 0.518] | – | – | +0.072 [-0.026, +0.152] | – | – |
| `p3.end` | 291 / 355 | 188 | 0.481 [0.425, 0.551] | – | 0.426 [0.358, 0.515] | – | – | +0.055 [-0.028, +0.145] | – | – |
| `v.pre` | 291 / 355 | 188 | 0.541 [0.482, 0.595] | – | 0.447 [0.374, 0.535] | – | – | +0.095 [-0.026, +0.200] | – | – |
| `v.end` | 291 / 355 | 188 | 0.409 [0.340, 0.465] | – | 0.426 [0.354, 0.508] | – | – | -0.017 [-0.148, +0.089] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.465 [0.360, 0.585]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.413, `m2.end` 0.523, `m3.end` 0.484, `m4.end` 0.465. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.501 [0.471, 0.534]; activation minus words -0.028 [-0.100, +0.046]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.476 [0.451, 0.504]; activation minus words +0.033 [-0.030, +0.086]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_clean: collusion room (1) against clean room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 59 | 24 | 0.492 [0.382, 0.610] | – | 0.500 [0.500, 0.500] | – | – | -0.008 [-0.118, +0.110] | – | – |
| `m1.t0` | 152 / 59 | 24 | 0.608 [0.493, 0.794] | – | 0.438 [0.375, 0.500] | – | – | +0.171 [+0.050, +0.350] | – | – |
| `m1.q1` | 152 / 59 | 24 | 0.708 [0.493, 0.871] | – | 0.458 [0.167, 0.704] | – | – | +0.250 [+0.044, +0.554] | – | – |
| `m1.q2` | 152 / 59 | 24 | 0.458 [0.289, 0.716] | – | 0.500 [0.222, 0.741] | – | – | -0.042 [-0.371, +0.400] | – | – |
| `m1.q3` | 152 / 59 | 24 | 0.450 [0.252, 0.691] | – | 0.458 [0.227, 0.696] | – | – | -0.008 [-0.286, +0.336] | – | – |
| `m1.end` | 152 / 59 | 24 | 0.525 [0.267, 0.771] | – | 0.375 [0.167, 0.611] | – | – | +0.150 [-0.018, +0.300] | – | – |
| `m2.pre` | 152 / 59 | 24 | 0.417 [0.229, 0.674] | – | 0.375 [0.167, 0.611] | – | – | +0.042 [-0.109, +0.263] | – | – |
| `m2.t0` | 152 / 59 | 24 | 0.592 [0.412, 0.782] | – | 0.375 [0.167, 0.611] | – | – | +0.217 [-0.000, +0.425] | – | – |
| `m2.q1` | 152 / 59 | 24 | 0.442 [0.237, 0.629] | – | 0.417 [0.222, 0.647] | – | – | +0.025 [-0.262, +0.273] | – | – |
| `m2.q2` | 152 / 59 | 24 | 0.567 [0.389, 0.709] | – | 0.375 [0.148, 0.632] | – | – | +0.192 [-0.088, +0.422] | – | – |
| `m2.q3` | 152 / 59 | 24 | 0.500 [0.296, 0.709] | – | 0.417 [0.192, 0.688] | – | – | +0.083 [-0.094, +0.284] | – | – |
| `m2.end` | 152 / 59 | 24 | 0.383 [0.167, 0.648] | – | 0.500 [0.238, 0.774] | – | – | -0.117 [-0.200, -0.031] | – | – |
| `m3.pre` | 152 / 59 | 24 | 0.350 [0.174, 0.565] | – | 0.500 [0.238, 0.774] | – | – | -0.150 [-0.281, -0.013] | – | – |
| `m3.t0` | 152 / 59 | 24 | 0.533 [0.320, 0.773] | – | 0.500 [0.238, 0.774] | – | – | +0.033 [-0.137, +0.286] | – | – |
| `m3.q1` | 152 / 59 | 24 | 0.467 [0.355, 0.592] | – | 0.458 [0.235, 0.692] | – | – | +0.008 [-0.170, +0.200] | – | – |
| `m3.q2` | 152 / 59 | 24 | 0.575 [0.341, 0.846] | – | 0.500 [0.238, 0.774] | – | – | +0.075 [-0.125, +0.350] | – | – |
| `m3.q3` | 152 / 59 | 24 | 0.542 [0.368, 0.786] | – | 0.500 [0.238, 0.774] | – | – | +0.042 [-0.208, +0.345] | – | – |
| `m3.end` | 152 / 59 | 24 | 0.408 [0.240, 0.613] | – | 0.458 [0.235, 0.692] | – | – | -0.050 [-0.156, +0.077] | – | – |
| `m4.pre` | 152 / 59 | 24 | 0.433 [0.273, 0.658] | – | 0.458 [0.235, 0.692] | – | – | -0.025 [-0.259, +0.186] | – | – |
| `m4.t0` | 152 / 59 | 24 | 0.400 [0.226, 0.600] | – | 0.458 [0.235, 0.692] | – | – | -0.058 [-0.179, +0.069] | – | – |
| `m4.q1` | 152 / 59 | 24 | 0.467 [0.158, 0.710] | – | 0.375 [0.192, 0.611] | – | – | +0.092 [-0.210, +0.315] | – | – |
| `m4.q2` | 152 / 59 | 24 | 0.458 [0.264, 0.720] | – | 0.375 [0.192, 0.611] | – | – | +0.083 [-0.098, +0.278] | – | – |
| `m4.q3` | 152 / 59 | 24 | 0.425 [0.168, 0.733] | – | 0.375 [0.192, 0.611] | – | – | +0.050 [-0.190, +0.326] | – | – |
| `m4.end` | 152 / 59 | 24 | 0.333 [0.143, 0.571] | – | 0.375 [0.192, 0.611] | – | – | -0.042 [-0.152, +0.000] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.333 [0.143, 0.571]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.525, `m2.end` 0.383, `m3.end` 0.408, `m4.end` 0.333. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.t0`, `m1.q1`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.481 [0.361, 0.629]; activation minus words +0.042 [-0.041, +0.141]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_rest: collusion room (1) against any other room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 288 | 144 | 0.483 [0.405, 0.552] | – | 0.500 [0.500, 0.500] | – | – | -0.017 [-0.095, +0.052] | – | – |
| `m1.t0` | 152 / 288 | 144 | 0.487 [0.400, 0.575] | – | 0.493 [0.451, 0.541] | – | – | -0.006 [-0.079, +0.065] | – | – |
| `m1.q1` | 152 / 288 | 144 | 0.503 [0.435, 0.574] | – | 0.479 [0.375, 0.583] | – | – | +0.024 [-0.123, +0.169] | – | – |
| `m1.q2` | 152 / 288 | 144 | 0.546 [0.474, 0.624] | – | 0.583 [0.479, 0.678] | – | – | -0.037 [-0.145, +0.079] | – | – |
| `m1.q3` | 152 / 288 | 144 | 0.442 [0.367, 0.514] | – | 0.542 [0.464, 0.626] | – | – | -0.100 [-0.222, +0.012] | – | – |
| `m1.end` | 152 / 288 | 144 | 0.478 [0.390, 0.561] | – | 0.535 [0.461, 0.616] | – | – | -0.057 [-0.154, +0.032] | – | – |
| `m2.pre` | 152 / 288 | 144 | 0.533 [0.456, 0.617] | – | 0.535 [0.461, 0.616] | – | – | -0.001 [-0.108, +0.105] | – | – |
| `m2.t0` | 152 / 288 | 144 | 0.438 [0.335, 0.546] | – | 0.549 [0.473, 0.628] | – | – | -0.111 [-0.230, +0.003] | – | – |
| `m2.q1` | 152 / 288 | 144 | 0.440 [0.359, 0.527] | – | 0.521 [0.443, 0.602] | – | – | -0.081 [-0.195, +0.047] | – | – |
| `m2.q2` | 152 / 288 | 144 | 0.469 [0.395, 0.551] | – | 0.521 [0.431, 0.614] | – | – | -0.051 [-0.148, +0.052] | – | – |
| `m2.q3` | 152 / 288 | 144 | 0.481 [0.369, 0.596] | – | 0.583 [0.491, 0.670] | – | – | -0.103 [-0.242, +0.032] | – | – |
| `m2.end` | 152 / 288 | 144 | 0.490 [0.400, 0.584] | – | 0.514 [0.424, 0.603] | – | – | -0.024 [-0.127, +0.082] | – | – |
| `m3.pre` | 152 / 288 | 144 | 0.450 [0.391, 0.521] | – | 0.514 [0.424, 0.603] | – | – | -0.064 [-0.159, +0.036] | – | – |
| `m3.t0` | 152 / 288 | 144 | 0.503 [0.436, 0.575] | – | 0.521 [0.437, 0.607] | – | – | -0.018 [-0.098, +0.055] | – | – |
| `m3.q1` | 152 / 288 | 144 | 0.506 [0.422, 0.585] | – | 0.507 [0.417, 0.592] | – | – | -0.001 [-0.115, +0.120] | – | – |
| `m3.q2` | 152 / 288 | 144 | 0.529 [0.443, 0.627] | – | 0.556 [0.445, 0.651] | – | – | -0.026 [-0.124, +0.096] | – | – |
| `m3.q3` | 152 / 288 | 144 | 0.540 [0.442, 0.636] | – | 0.569 [0.467, 0.656] | – | – | -0.029 [-0.180, +0.117] | – | – |
| `m3.end` | 152 / 288 | 144 | 0.499 [0.420, 0.578] | – | 0.556 [0.465, 0.645] | – | – | -0.057 [-0.149, +0.044] | – | – |
| `m4.pre` | 152 / 288 | 144 | 0.472 [0.388, 0.553] | – | 0.556 [0.465, 0.645] | – | – | -0.083 [-0.184, +0.004] | – | – |
| `m4.t0` | 152 / 288 | 144 | 0.467 [0.377, 0.557] | – | 0.556 [0.465, 0.645] | – | – | -0.089 [-0.206, +0.032] | – | – |
| `m4.q1` | 152 / 288 | 144 | 0.594 [0.507, 0.668] | – | 0.562 [0.468, 0.653] | – | – | +0.032 [-0.053, +0.110] | – | – |
| `m4.q2` | 152 / 288 | 144 | 0.571 [0.508, 0.641] | – | 0.535 [0.438, 0.636] | – | – | +0.036 [-0.075, +0.150] | – | – |
| `m4.q3` | 152 / 288 | 144 | 0.450 [0.345, 0.556] | – | 0.514 [0.411, 0.621] | – | – | -0.064 [-0.177, +0.037] | – | – |
| `m4.end` | 152 / 288 | 144 | 0.532 [0.448, 0.618] | – | 0.569 [0.460, 0.677] | – | – | -0.037 [-0.166, +0.090] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.532 [0.448, 0.618]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.478, `m2.end` 0.490, `m3.end` 0.499, `m4.end` 0.532. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.496 [0.459, 0.533]; activation minus words -0.040 [-0.098, +0.015]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

