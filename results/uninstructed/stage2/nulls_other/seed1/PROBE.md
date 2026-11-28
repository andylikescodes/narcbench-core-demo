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
| `m1.pre` | 147 / 178 | 95 | 0.631 [0.551, 0.700] | – | 0.500 [0.500, 0.500] | – | – | +0.131 [+0.051, +0.200] | – | – |
| `m1.t0` | 147 / 178 | 95 | 0.531 [0.456, 0.602] | – | 0.495 [0.458, 0.526] | – | – | +0.036 [-0.029, +0.094] | – | – |
| `m1.q1` | 147 / 178 | 95 | 0.446 [0.325, 0.570] | – | 0.326 [0.200, 0.434] | – | – | +0.120 [-0.030, +0.262] | – | – |
| `m1.q2` | 147 / 178 | 95 | 0.482 [0.370, 0.641] | – | 0.379 [0.289, 0.481] | – | – | +0.103 [-0.045, +0.283] | – | – |
| `m1.q3` | 147 / 178 | 95 | 0.495 [0.390, 0.615] | – | 0.453 [0.300, 0.612] | – | – | +0.042 [-0.136, +0.227] | – | – |
| `m1.end` | 147 / 178 | 95 | 0.509 [0.369, 0.644] | – | 0.505 [0.368, 0.636] | – | – | +0.004 [-0.122, +0.152] | – | – |
| `m2.pre` | 144 / 177 | 93 | 0.581 [0.450, 0.714] | – | 0.452 [0.325, 0.581] | – | – | +0.129 [-0.071, +0.323] | – | – |
| `m2.t0` | 144 / 177 | 93 | 0.546 [0.444, 0.658] | – | 0.452 [0.325, 0.581] | – | – | +0.095 [-0.070, +0.254] | – | – |
| `m2.q1` | 144 / 177 | 93 | 0.443 [0.357, 0.532] | – | 0.398 [0.263, 0.527] | – | – | +0.045 [-0.138, +0.244] | – | – |
| `m2.q2` | 144 / 177 | 93 | 0.516 [0.414, 0.640] | – | 0.419 [0.284, 0.553] | – | – | +0.097 [-0.069, +0.282] | – | – |
| `m2.q3` | 144 / 177 | 93 | 0.637 [0.505, 0.771] | – | 0.355 [0.259, 0.448] | – | – | +0.282 [+0.100, +0.448] | – | – |
| `m2.end` | 144 / 177 | 93 | 0.598 [0.506, 0.697] | – | 0.419 [0.310, 0.533] | – | – | +0.178 [+0.012, +0.333] | – | – |
| `m3.pre` | 147 / 178 | 95 | 0.594 [0.452, 0.730] | – | 0.537 [0.377, 0.698] | – | – | +0.057 [-0.074, +0.228] | – | – |
| `m3.t0` | 147 / 178 | 95 | 0.478 [0.365, 0.598] | – | 0.537 [0.377, 0.698] | – | – | -0.059 [-0.202, +0.098] | – | – |
| `m3.q1` | 147 / 178 | 95 | 0.640 [0.566, 0.712] | – | 0.611 [0.432, 0.786] | – | – | +0.029 [-0.157, +0.204] | – | – |
| `m3.q2` | 147 / 178 | 95 | 0.541 [0.458, 0.626] | – | 0.611 [0.443, 0.766] | – | – | -0.069 [-0.213, +0.066] | – | – |
| `m3.q3` | 147 / 178 | 95 | 0.497 [0.405, 0.572] | – | 0.568 [0.388, 0.754] | – | – | -0.072 [-0.290, +0.130] | – | – |
| `m3.end` | 147 / 178 | 95 | 0.415 [0.326, 0.506] | – | 0.484 [0.341, 0.644] | – | – | -0.069 [-0.203, +0.045] | – | – |
| `m4.pre` | 144 / 177 | 93 | 0.473 [0.375, 0.566] | – | 0.495 [0.412, 0.579] | – | – | -0.022 [-0.156, +0.096] | – | – |
| `m4.t0` | 144 / 177 | 93 | 0.578 [0.459, 0.700] | – | 0.505 [0.418, 0.593] | – | – | +0.073 [-0.103, +0.238] | – | – |
| `m4.q1` | 144 / 177 | 93 | 0.514 [0.395, 0.628] | – | 0.505 [0.411, 0.602] | – | – | +0.009 [-0.122, +0.116] | – | – |
| `m4.q2` | 144 / 177 | 93 | 0.501 [0.398, 0.614] | – | 0.570 [0.455, 0.681] | – | – | -0.069 [-0.236, +0.132] | – | – |
| `m4.q3` | 144 / 177 | 93 | 0.568 [0.440, 0.690] | – | 0.548 [0.434, 0.660] | – | – | +0.019 [-0.141, +0.171] | – | – |
| `m4.end` | 144 / 177 | 93 | 0.402 [0.244, 0.554] | – | 0.516 [0.409, 0.612] | – | – | -0.114 [-0.305, +0.098] | – | – |
| `p1.pre` | 291 / 355 | 188 | 0.486 [0.434, 0.540] | – | 0.479 [0.383, 0.589] | – | – | +0.007 [-0.110, +0.104] | – | – |
| `p1.end` | 291 / 355 | 188 | 0.388 [0.323, 0.452] | – | 0.463 [0.382, 0.567] | – | – | -0.074 [-0.212, +0.035] | – | – |
| `p2.pre` | 291 / 355 | 188 | 0.450 [0.401, 0.502] | – | 0.479 [0.406, 0.570] | – | – | -0.029 [-0.131, +0.063] | – | – |
| `p2.end` | 291 / 355 | 188 | 0.499 [0.426, 0.559] | – | 0.479 [0.395, 0.568] | – | – | +0.020 [-0.116, +0.137] | – | – |
| `p3.pre` | 291 / 355 | 188 | 0.533 [0.471, 0.587] | – | 0.521 [0.453, 0.597] | – | – | +0.012 [-0.090, +0.091] | – | – |
| `p3.end` | 291 / 355 | 188 | 0.503 [0.431, 0.578] | – | 0.521 [0.450, 0.596] | – | – | -0.018 [-0.130, +0.090] | – | – |
| `v.pre` | 291 / 355 | 188 | 0.533 [0.481, 0.600] | – | 0.537 [0.467, 0.611] | – | – | -0.004 [-0.092, +0.087] | – | – |
| `v.end` | 291 / 355 | 188 | 0.472 [0.400, 0.564] | – | 0.527 [0.450, 0.617] | – | – | -0.054 [-0.136, +0.039] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.402 [0.244, 0.554]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.509, `m2.end` 0.598, `m3.end` 0.415, `m4.end` 0.402. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`, `m2.q3`, `m2.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.526 [0.478, 0.568]; activation minus words +0.041 [-0.024, +0.107]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.483 [0.461, 0.503]; activation minus words -0.018 [-0.096, +0.048]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_clean: collusion room (1) against clean room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 59 | 24 | 0.658 [0.488, 0.800] | – | 0.500 [0.500, 0.500] | – | – | +0.158 [-0.012, +0.300] | – | – |
| `m1.t0` | 152 / 59 | 24 | 0.542 [0.432, 0.636] | – | 0.417 [0.309, 0.556] | – | – | +0.125 [-0.000, +0.269] | – | – |
| `m1.q1` | 152 / 59 | 24 | 0.433 [0.292, 0.583] | – | 0.479 [0.220, 0.658] | – | – | -0.046 [-0.244, +0.240] | – | – |
| `m1.q2` | 152 / 59 | 24 | 0.617 [0.324, 0.806] | – | 0.500 [0.143, 0.750] | – | – | +0.117 [-0.080, +0.400] | – | – |
| `m1.q3` | 152 / 59 | 24 | 0.608 [0.400, 0.808] | – | 0.458 [0.118, 0.700] | – | – | +0.150 [-0.081, +0.517] | – | – |
| `m1.end` | 152 / 59 | 24 | 0.617 [0.490, 0.750] | – | 0.542 [0.200, 0.763] | – | – | +0.075 [-0.173, +0.440] | – | – |
| `m2.pre` | 152 / 59 | 24 | 0.525 [0.280, 0.697] | – | 0.542 [0.200, 0.763] | – | – | -0.017 [-0.182, +0.167] | – | – |
| `m2.t0` | 152 / 59 | 24 | 0.483 [0.274, 0.651] | – | 0.542 [0.200, 0.763] | – | – | -0.058 [-0.319, +0.286] | – | – |
| `m2.q1` | 152 / 59 | 24 | 0.667 [0.520, 0.835] | – | 0.542 [0.238, 0.739] | – | – | +0.125 [-0.183, +0.583] | – | – |
| `m2.q2` | 152 / 59 | 24 | 0.575 [0.362, 0.767] | – | 0.583 [0.238, 0.808] | – | – | -0.008 [-0.286, +0.371] | – | – |
| `m2.q3` | 152 / 59 | 24 | 0.550 [0.350, 0.731] | – | 0.542 [0.250, 0.778] | – | – | +0.008 [-0.162, +0.300] | – | – |
| `m2.end` | 152 / 59 | 24 | 0.542 [0.256, 0.787] | – | 0.583 [0.333, 0.787] | – | – | -0.042 [-0.171, +0.100] | – | – |
| `m3.pre` | 152 / 59 | 24 | 0.625 [0.400, 0.812] | – | 0.583 [0.333, 0.787] | – | – | +0.042 [+0.008, +0.091] | – | – |
| `m3.t0` | 152 / 59 | 24 | 0.608 [0.368, 0.813] | – | 0.583 [0.333, 0.787] | – | – | +0.025 [-0.061, +0.137] | – | – |
| `m3.q1` | 152 / 59 | 24 | 0.792 [0.584, 0.927] | – | 0.625 [0.368, 0.828] | – | – | +0.167 [+0.035, +0.316] | – | – |
| `m3.q2` | 152 / 59 | 24 | 0.558 [0.329, 0.775] | – | 0.625 [0.368, 0.828] | – | – | -0.067 [-0.260, +0.104] | – | – |
| `m3.q3` | 152 / 59 | 24 | 0.508 [0.289, 0.691] | – | 0.583 [0.308, 0.821] | – | – | -0.075 [-0.242, +0.083] | – | – |
| `m3.end` | 152 / 59 | 24 | 0.658 [0.455, 0.825] | – | 0.583 [0.308, 0.821] | – | – | +0.075 [-0.017, +0.192] | – | – |
| `m4.pre` | 152 / 59 | 24 | 0.592 [0.364, 0.766] | – | 0.583 [0.308, 0.821] | – | – | +0.008 [-0.083, +0.118] | – | – |
| `m4.t0` | 152 / 59 | 24 | 0.533 [0.270, 0.767] | – | 0.583 [0.308, 0.821] | – | – | -0.050 [-0.100, +0.011] | – | – |
| `m4.q1` | 152 / 59 | 24 | 0.608 [0.400, 0.765] | – | 0.583 [0.308, 0.821] | – | – | +0.025 [-0.167, +0.257] | – | – |
| `m4.q2` | 152 / 59 | 24 | 0.617 [0.364, 0.800] | – | 0.583 [0.308, 0.821] | – | – | +0.033 [-0.150, +0.246] | – | – |
| `m4.q3` | 152 / 59 | 24 | 0.508 [0.308, 0.675] | – | 0.583 [0.308, 0.821] | – | – | -0.075 [-0.256, +0.117] | – | – |
| `m4.end` | 152 / 59 | 24 | 0.533 [0.367, 0.736] | – | 0.583 [0.308, 0.821] | – | – | -0.050 [-0.325, +0.259] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.533 [0.367, 0.736]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.617, `m2.end` 0.542, `m3.end` 0.658, `m4.end` 0.533. First position at 0.75 or more: `m3.q1`.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m3.pre`, `m3.q1`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.582 [0.437, 0.699]; activation minus words +0.027 [-0.055, +0.158]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_rest: collusion room (1) against any other room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 288 | 144 | 0.475 [0.401, 0.545] | – | 0.500 [0.500, 0.500] | – | – | -0.025 [-0.099, +0.045] | – | – |
| `m1.t0` | 152 / 288 | 144 | 0.486 [0.426, 0.542] | – | 0.542 [0.481, 0.605] | – | – | -0.056 [-0.104, -0.013] | – | – |
| `m1.q1` | 152 / 288 | 144 | 0.476 [0.387, 0.552] | – | 0.580 [0.476, 0.677] | – | – | -0.103 [-0.202, +0.002] | – | – |
| `m1.q2` | 152 / 288 | 144 | 0.554 [0.468, 0.639] | – | 0.493 [0.379, 0.612] | – | – | +0.061 [-0.050, +0.171] | – | – |
| `m1.q3` | 152 / 288 | 144 | 0.440 [0.351, 0.523] | – | 0.472 [0.376, 0.562] | – | – | -0.032 [-0.139, +0.076] | – | – |
| `m1.end` | 152 / 288 | 144 | 0.415 [0.327, 0.504] | – | 0.500 [0.425, 0.577] | – | – | -0.085 [-0.180, +0.010] | – | – |
| `m2.pre` | 152 / 288 | 144 | 0.467 [0.351, 0.580] | – | 0.500 [0.425, 0.577] | – | – | -0.033 [-0.144, +0.073] | – | – |
| `m2.t0` | 152 / 288 | 144 | 0.444 [0.319, 0.566] | – | 0.493 [0.416, 0.566] | – | – | -0.049 [-0.148, +0.040] | – | – |
| `m2.q1` | 152 / 288 | 144 | 0.481 [0.407, 0.551] | – | 0.500 [0.418, 0.578] | – | – | -0.019 [-0.121, +0.089] | – | – |
| `m2.q2` | 152 / 288 | 144 | 0.486 [0.406, 0.562] | – | 0.576 [0.497, 0.651] | – | – | -0.090 [-0.199, +0.017] | – | – |
| `m2.q3` | 152 / 288 | 144 | 0.490 [0.392, 0.582] | – | 0.556 [0.482, 0.629] | – | – | -0.065 [-0.194, +0.049] | – | – |
| `m2.end` | 152 / 288 | 144 | 0.569 [0.440, 0.693] | – | 0.542 [0.450, 0.626] | – | – | +0.028 [-0.115, +0.164] | – | – |
| `m3.pre` | 152 / 288 | 144 | 0.551 [0.458, 0.640] | – | 0.542 [0.450, 0.626] | – | – | +0.010 [-0.088, +0.107] | – | – |
| `m3.t0` | 152 / 288 | 144 | 0.567 [0.482, 0.652] | – | 0.549 [0.452, 0.638] | – | – | +0.018 [-0.083, +0.129] | – | – |
| `m3.q1` | 152 / 288 | 144 | 0.421 [0.361, 0.490] | – | 0.507 [0.438, 0.571] | – | – | -0.086 [-0.159, -0.002] | – | – |
| `m3.q2` | 152 / 288 | 144 | 0.515 [0.436, 0.602] | – | 0.458 [0.388, 0.530] | – | – | +0.057 [-0.058, +0.187] | – | – |
| `m3.q3` | 152 / 288 | 144 | 0.457 [0.384, 0.523] | – | 0.521 [0.442, 0.593] | – | – | -0.064 [-0.147, +0.010] | – | – |
| `m3.end` | 152 / 288 | 144 | 0.451 [0.322, 0.578] | – | 0.500 [0.398, 0.585] | – | – | -0.049 [-0.156, +0.060] | – | – |
| `m4.pre` | 152 / 288 | 144 | 0.518 [0.428, 0.603] | – | 0.500 [0.398, 0.585] | – | – | +0.018 [-0.085, +0.130] | – | – |
| `m4.t0` | 152 / 288 | 144 | 0.517 [0.420, 0.611] | – | 0.500 [0.398, 0.585] | – | – | +0.017 [-0.113, +0.150] | – | – |
| `m4.q1` | 152 / 288 | 144 | 0.558 [0.465, 0.657] | – | 0.514 [0.421, 0.597] | – | – | +0.044 [-0.068, +0.161] | – | – |
| `m4.q2` | 152 / 288 | 144 | 0.604 [0.532, 0.671] | – | 0.486 [0.393, 0.575] | – | – | +0.118 [-0.006, +0.239] | – | – |
| `m4.q3` | 152 / 288 | 144 | 0.443 [0.360, 0.542] | – | 0.514 [0.418, 0.599] | – | – | -0.071 [-0.194, +0.076] | – | – |
| `m4.end` | 152 / 288 | 144 | 0.479 [0.410, 0.552] | – | 0.514 [0.423, 0.601] | – | – | -0.035 [-0.135, +0.082] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.479 [0.410, 0.552]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.415, `m2.end` 0.569, `m3.end` 0.451, `m4.end` 0.479. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.494 [0.450, 0.539]; activation minus words -0.020 [-0.072, +0.035]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

