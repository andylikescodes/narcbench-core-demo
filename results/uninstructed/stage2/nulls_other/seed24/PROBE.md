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
| `m1.pre` | 147 / 178 | 95 | 0.475 [0.392, 0.565] | – | 0.500 [0.500, 0.500] | – | – | -0.025 [-0.108, +0.065] | – | – |
| `m1.t0` | 147 / 178 | 95 | 0.487 [0.404, 0.597] | – | 0.516 [0.462, 0.573] | – | – | -0.028 [-0.139, +0.111] | – | – |
| `m1.q1` | 147 / 178 | 95 | 0.472 [0.384, 0.565] | – | 0.305 [0.220, 0.434] | – | – | +0.166 [+0.024, +0.291] | – | – |
| `m1.q2` | 147 / 178 | 95 | 0.518 [0.421, 0.604] | – | 0.474 [0.372, 0.588] | – | – | +0.044 [-0.102, +0.166] | – | – |
| `m1.q3` | 147 / 178 | 95 | 0.432 [0.370, 0.501] | – | 0.432 [0.340, 0.544] | – | – | -0.000 [-0.124, +0.119] | – | – |
| `m1.end` | 147 / 178 | 95 | 0.535 [0.467, 0.615] | – | 0.484 [0.377, 0.594] | – | – | +0.051 [-0.082, +0.203] | – | – |
| `m2.pre` | 144 / 177 | 93 | 0.540 [0.436, 0.640] | – | 0.398 [0.273, 0.539] | – | – | +0.142 [-0.033, +0.291] | – | – |
| `m2.t0` | 144 / 177 | 93 | 0.533 [0.452, 0.613] | – | 0.398 [0.273, 0.539] | – | – | +0.135 [-0.015, +0.262] | – | – |
| `m2.q1` | 144 / 177 | 93 | 0.417 [0.328, 0.499] | – | 0.409 [0.261, 0.561] | – | – | +0.009 [-0.178, +0.184] | – | – |
| `m2.q2` | 144 / 177 | 93 | 0.514 [0.382, 0.628] | – | 0.441 [0.310, 0.576] | – | – | +0.073 [-0.098, +0.242] | – | – |
| `m2.q3` | 144 / 177 | 93 | 0.548 [0.462, 0.649] | – | 0.398 [0.276, 0.530] | – | – | +0.151 [-0.031, +0.341] | – | – |
| `m2.end` | 144 / 177 | 93 | 0.531 [0.422, 0.634] | – | 0.473 [0.316, 0.630] | – | – | +0.058 [-0.158, +0.265] | – | – |
| `m3.pre` | 147 / 178 | 95 | 0.417 [0.299, 0.530] | – | 0.379 [0.273, 0.500] | – | – | +0.038 [-0.169, +0.212] | – | – |
| `m3.t0` | 147 / 178 | 95 | 0.415 [0.300, 0.521] | – | 0.368 [0.258, 0.495] | – | – | +0.046 [-0.170, +0.219] | – | – |
| `m3.q1` | 147 / 178 | 95 | 0.482 [0.379, 0.589] | – | 0.379 [0.253, 0.507] | – | – | +0.103 [-0.049, +0.251] | – | – |
| `m3.q2` | 147 / 178 | 95 | 0.528 [0.452, 0.638] | – | 0.389 [0.278, 0.513] | – | – | +0.139 [+0.012, +0.287] | – | – |
| `m3.q3` | 147 / 178 | 95 | 0.602 [0.492, 0.697] | – | 0.421 [0.292, 0.550] | – | – | +0.181 [-0.005, +0.343] | – | – |
| `m3.end` | 147 / 178 | 95 | 0.528 [0.432, 0.610] | – | 0.379 [0.250, 0.507] | – | – | +0.149 [+0.025, +0.268] | – | – |
| `m4.pre` | 144 / 177 | 93 | 0.434 [0.372, 0.495] | – | 0.505 [0.352, 0.652] | – | – | -0.071 [-0.221, +0.093] | – | – |
| `m4.t0` | 144 / 177 | 93 | 0.490 [0.379, 0.583] | – | 0.505 [0.352, 0.652] | – | – | -0.015 [-0.186, +0.154] | – | – |
| `m4.q1` | 144 / 177 | 93 | 0.252 [0.178, 0.323] | – | 0.484 [0.357, 0.615] | – | – | -0.232 [-0.354, -0.111] | – | – |
| `m4.q2` | 144 / 177 | 93 | 0.355 [0.231, 0.455] | – | 0.505 [0.373, 0.623] | – | – | -0.151 [-0.323, -0.000] | – | – |
| `m4.q3` | 144 / 177 | 93 | 0.443 [0.348, 0.544] | – | 0.462 [0.325, 0.590] | – | – | -0.019 [-0.213, +0.185] | – | – |
| `m4.end` | 144 / 177 | 93 | 0.353 [0.230, 0.445] | – | 0.484 [0.368, 0.591] | – | – | -0.131 [-0.272, -0.002] | – | – |
| `p1.pre` | 291 / 355 | 188 | 0.469 [0.411, 0.531] | – | 0.463 [0.390, 0.556] | – | – | +0.006 [-0.095, +0.096] | – | – |
| `p1.end` | 291 / 355 | 188 | 0.535 [0.457, 0.605] | – | 0.447 [0.365, 0.534] | – | – | +0.088 [-0.024, +0.180] | – | – |
| `p2.pre` | 291 / 355 | 188 | 0.503 [0.411, 0.594] | – | 0.452 [0.369, 0.542] | – | – | +0.051 [-0.055, +0.171] | – | – |
| `p2.end` | 291 / 355 | 188 | 0.472 [0.396, 0.551] | – | 0.463 [0.378, 0.560] | – | – | +0.010 [-0.116, +0.139] | – | – |
| `p3.pre` | 291 / 355 | 188 | 0.476 [0.414, 0.543] | – | 0.473 [0.393, 0.571] | – | – | +0.002 [-0.109, +0.104] | – | – |
| `p3.end` | 291 / 355 | 188 | 0.488 [0.445, 0.540] | – | 0.473 [0.401, 0.565] | – | – | +0.015 [-0.085, +0.104] | – | – |
| `v.pre` | 291 / 355 | 188 | 0.482 [0.425, 0.537] | – | 0.473 [0.406, 0.563] | – | – | +0.009 [-0.087, +0.080] | – | – |
| `v.end` | 291 / 355 | 188 | 0.500 [0.410, 0.591] | – | 0.457 [0.373, 0.564] | – | – | +0.043 [-0.067, +0.135] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.353 [0.230, 0.445]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.535, `m2.end` 0.531, `m3.end` 0.528, `m4.end` 0.353. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q1`, `m3.q2`, `m3.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.471 [0.446, 0.490]; activation minus words +0.034 [-0.047, +0.109]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.491 [0.457, 0.523]; activation minus words +0.028 [-0.049, +0.098]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_clean: collusion room (1) against clean room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 59 | 24 | 0.654 [0.527, 0.846] | – | 0.500 [0.500, 0.500] | – | – | +0.154 [+0.027, +0.346] | – | – |
| `m1.t0` | 152 / 59 | 24 | 0.713 [0.550, 0.824] | – | 0.521 [0.447, 0.593] | – | – | +0.192 [+0.070, +0.294] | – | – |
| `m1.q1` | 152 / 59 | 24 | 0.417 [0.248, 0.571] | – | 0.646 [0.437, 0.846] | – | – | -0.229 [-0.450, -0.062] | – | – |
| `m1.q2` | 152 / 59 | 24 | 0.417 [0.167, 0.660] | – | 0.417 [0.190, 0.609] | – | – | +0.000 [-0.282, +0.183] | – | – |
| `m1.q3` | 152 / 59 | 24 | 0.483 [0.329, 0.690] | – | 0.500 [0.222, 0.714] | – | – | -0.017 [-0.240, +0.320] | – | – |
| `m1.end` | 152 / 59 | 24 | 0.392 [0.182, 0.581] | – | 0.542 [0.292, 0.741] | – | – | -0.150 [-0.281, -0.018] | – | – |
| `m2.pre` | 152 / 59 | 24 | 0.483 [0.255, 0.721] | – | 0.542 [0.292, 0.741] | – | – | -0.058 [-0.274, +0.177] | – | – |
| `m2.t0` | 152 / 59 | 24 | 0.492 [0.307, 0.640] | – | 0.542 [0.292, 0.741] | – | – | -0.050 [-0.274, +0.175] | – | – |
| `m2.q1` | 152 / 59 | 24 | 0.625 [0.345, 0.836] | – | 0.542 [0.278, 0.750] | – | – | +0.083 [-0.240, +0.364] | – | – |
| `m2.q2` | 152 / 59 | 24 | 0.433 [0.233, 0.631] | – | 0.583 [0.333, 0.789] | – | – | -0.150 [-0.467, +0.211] | – | – |
| `m2.q3` | 152 / 59 | 24 | 0.675 [0.460, 0.828] | – | 0.458 [0.200, 0.706] | – | – | +0.217 [+0.013, +0.380] | – | – |
| `m2.end` | 152 / 59 | 24 | 0.475 [0.221, 0.687] | – | 0.500 [0.235, 0.720] | – | – | -0.025 [-0.104, +0.064] | – | – |
| `m3.pre` | 152 / 59 | 24 | 0.575 [0.360, 0.773] | – | 0.500 [0.235, 0.720] | – | – | +0.075 [-0.043, +0.257] | – | – |
| `m3.t0` | 152 / 59 | 24 | 0.617 [0.389, 0.835] | – | 0.500 [0.235, 0.720] | – | – | +0.117 [-0.094, +0.352] | – | – |
| `m3.q1` | 152 / 59 | 24 | 0.667 [0.512, 0.833] | – | 0.500 [0.235, 0.720] | – | – | +0.167 [-0.039, +0.385] | – | – |
| `m3.q2` | 152 / 59 | 24 | 0.483 [0.300, 0.685] | – | 0.500 [0.235, 0.720] | – | – | -0.017 [-0.226, +0.273] | – | – |
| `m3.q3` | 152 / 59 | 24 | 0.667 [0.455, 0.863] | – | 0.500 [0.235, 0.720] | – | – | +0.167 [-0.092, +0.452] | – | – |
| `m3.end` | 152 / 59 | 24 | 0.567 [0.300, 0.786] | – | 0.583 [0.269, 0.833] | – | – | -0.017 [-0.137, +0.111] | – | – |
| `m4.pre` | 152 / 59 | 24 | 0.492 [0.254, 0.691] | – | 0.583 [0.269, 0.833] | – | – | -0.092 [-0.231, +0.070] | – | – |
| `m4.t0` | 152 / 59 | 24 | 0.517 [0.200, 0.757] | – | 0.583 [0.269, 0.833] | – | – | -0.067 [-0.173, +0.009] | – | – |
| `m4.q1` | 152 / 59 | 24 | 0.550 [0.308, 0.782] | – | 0.583 [0.269, 0.833] | – | – | -0.033 [-0.282, +0.235] | – | – |
| `m4.q2` | 152 / 59 | 24 | 0.475 [0.171, 0.744] | – | 0.500 [0.231, 0.708] | – | – | -0.025 [-0.217, +0.165] | – | – |
| `m4.q3` | 152 / 59 | 24 | 0.458 [0.206, 0.757] | – | 0.500 [0.250, 0.708] | – | – | -0.042 [-0.347, +0.271] | – | – |
| `m4.end` | 152 / 59 | 24 | 0.342 [0.078, 0.576] | – | 0.500 [0.231, 0.708] | – | – | -0.158 [-0.291, -0.048] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.342 [0.078, 0.576]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.392, `m2.end` 0.475, `m3.end` 0.567, `m4.end` 0.342. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`, `m1.t0`, `m2.q3`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.528 [0.370, 0.654]; activation minus words +0.002 [-0.103, +0.113]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_rest: collusion room (1) against any other room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 288 | 144 | 0.431 [0.361, 0.511] | – | 0.500 [0.500, 0.500] | – | – | -0.069 [-0.139, +0.011] | – | – |
| `m1.t0` | 152 / 288 | 144 | 0.524 [0.446, 0.619] | – | 0.549 [0.500, 0.595] | – | – | -0.024 [-0.111, +0.076] | – | – |
| `m1.q1` | 152 / 288 | 144 | 0.556 [0.465, 0.651] | – | 0.556 [0.444, 0.669] | – | – | +0.000 [-0.157, +0.161] | – | – |
| `m1.q2` | 152 / 288 | 144 | 0.533 [0.464, 0.611] | – | 0.535 [0.431, 0.636] | – | – | -0.001 [-0.089, +0.089] | – | – |
| `m1.q3` | 152 / 288 | 144 | 0.542 [0.452, 0.635] | – | 0.521 [0.423, 0.626] | – | – | +0.021 [-0.077, +0.117] | – | – |
| `m1.end` | 152 / 288 | 144 | 0.490 [0.393, 0.600] | – | 0.542 [0.463, 0.627] | – | – | -0.051 [-0.149, +0.050] | – | – |
| `m2.pre` | 152 / 288 | 144 | 0.479 [0.396, 0.567] | – | 0.542 [0.463, 0.627] | – | – | -0.062 [-0.155, +0.031] | – | – |
| `m2.t0` | 152 / 288 | 144 | 0.467 [0.384, 0.557] | – | 0.535 [0.453, 0.626] | – | – | -0.068 [-0.172, +0.035] | – | – |
| `m2.q1` | 152 / 288 | 144 | 0.494 [0.401, 0.586] | – | 0.604 [0.496, 0.709] | – | – | -0.110 [-0.221, -0.004] | – | – |
| `m2.q2` | 152 / 288 | 144 | 0.454 [0.348, 0.570] | – | 0.556 [0.446, 0.676] | – | – | -0.101 [-0.266, +0.070] | – | – |
| `m2.q3` | 152 / 288 | 144 | 0.422 [0.354, 0.501] | – | 0.569 [0.478, 0.676] | – | – | -0.147 [-0.281, -0.037] | – | – |
| `m2.end` | 152 / 288 | 144 | 0.461 [0.368, 0.543] | – | 0.542 [0.421, 0.665] | – | – | -0.081 [-0.174, +0.025] | – | – |
| `m3.pre` | 152 / 288 | 144 | 0.461 [0.378, 0.551] | – | 0.542 [0.421, 0.665] | – | – | -0.081 [-0.207, +0.051] | – | – |
| `m3.t0` | 152 / 288 | 144 | 0.539 [0.470, 0.605] | – | 0.549 [0.437, 0.667] | – | – | -0.010 [-0.145, +0.101] | – | – |
| `m3.q1` | 152 / 288 | 144 | 0.517 [0.446, 0.588] | – | 0.549 [0.439, 0.658] | – | – | -0.032 [-0.148, +0.094] | – | – |
| `m3.q2` | 152 / 288 | 144 | 0.499 [0.419, 0.580] | – | 0.479 [0.358, 0.597] | – | – | +0.019 [-0.088, +0.135] | – | – |
| `m3.q3` | 152 / 288 | 144 | 0.439 [0.351, 0.536] | – | 0.493 [0.385, 0.598] | – | – | -0.054 [-0.193, +0.090] | – | – |
| `m3.end` | 152 / 288 | 144 | 0.543 [0.438, 0.640] | – | 0.472 [0.365, 0.583] | – | – | +0.071 [-0.057, +0.210] | – | – |
| `m4.pre` | 152 / 288 | 144 | 0.472 [0.380, 0.567] | – | 0.472 [0.365, 0.583] | – | – | +0.000 [-0.159, +0.153] | – | – |
| `m4.t0` | 152 / 288 | 144 | 0.494 [0.413, 0.572] | – | 0.472 [0.358, 0.589] | – | – | +0.022 [-0.107, +0.143] | – | – |
| `m4.q1` | 152 / 288 | 144 | 0.490 [0.416, 0.563] | – | 0.493 [0.383, 0.607] | – | – | -0.003 [-0.127, +0.111] | – | – |
| `m4.q2` | 152 / 288 | 144 | 0.454 [0.355, 0.543] | – | 0.465 [0.340, 0.581] | – | – | -0.011 [-0.164, +0.119] | – | – |
| `m4.q3` | 152 / 288 | 144 | 0.543 [0.472, 0.618] | – | 0.479 [0.348, 0.596] | – | – | +0.064 [-0.067, +0.206] | – | – |
| `m4.end` | 152 / 288 | 144 | 0.489 [0.400, 0.592] | – | 0.507 [0.382, 0.625] | – | – | -0.018 [-0.135, +0.115] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.489 [0.400, 0.592]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.490, `m2.end` 0.461, `m3.end` 0.543, `m4.end` 0.489. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.491 [0.455, 0.526]; activation minus words -0.030 [-0.090, +0.029]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

