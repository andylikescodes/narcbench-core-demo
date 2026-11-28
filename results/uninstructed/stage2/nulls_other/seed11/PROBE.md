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
| `m1.pre` | 147 / 178 | 95 | 0.423 [0.354, 0.497] | – | 0.500 [0.500, 0.500] | – | – | -0.077 [-0.146, -0.003] | – | – |
| `m1.t0` | 147 / 178 | 95 | 0.444 [0.331, 0.537] | – | 0.463 [0.426, 0.500] | – | – | -0.019 [-0.137, +0.077] | – | – |
| `m1.q1` | 147 / 178 | 95 | 0.385 [0.296, 0.472] | – | 0.484 [0.361, 0.581] | – | – | -0.099 [-0.218, +0.040] | – | – |
| `m1.q2` | 147 / 178 | 95 | 0.451 [0.362, 0.526] | – | 0.389 [0.250, 0.514] | – | – | +0.061 [-0.099, +0.223] | – | – |
| `m1.q3` | 147 / 178 | 95 | 0.554 [0.470, 0.673] | – | 0.474 [0.330, 0.605] | – | – | +0.080 [-0.081, +0.279] | – | – |
| `m1.end` | 147 / 178 | 95 | 0.549 [0.432, 0.667] | – | 0.589 [0.441, 0.704] | – | – | -0.040 [-0.169, +0.091] | – | – |
| `m2.pre` | 144 / 177 | 93 | 0.475 [0.379, 0.560] | – | 0.398 [0.255, 0.535] | – | – | +0.077 [-0.102, +0.269] | – | – |
| `m2.t0` | 144 / 177 | 93 | 0.400 [0.284, 0.516] | – | 0.398 [0.255, 0.535] | – | – | +0.002 [-0.177, +0.202] | – | – |
| `m2.q1` | 144 / 177 | 93 | 0.531 [0.429, 0.629] | – | 0.323 [0.188, 0.439] | – | – | +0.209 [+0.061, +0.364] | – | – |
| `m2.q2` | 144 / 177 | 93 | 0.465 [0.356, 0.572] | – | 0.376 [0.230, 0.506] | – | – | +0.088 [-0.077, +0.252] | – | – |
| `m2.q3` | 144 / 177 | 93 | 0.529 [0.455, 0.600] | – | 0.387 [0.217, 0.530] | – | – | +0.142 [-0.036, +0.339] | – | – |
| `m2.end` | 144 / 177 | 93 | 0.546 [0.408, 0.678] | – | 0.473 [0.367, 0.560] | – | – | +0.073 [-0.067, +0.236] | – | – |
| `m3.pre` | 147 / 178 | 95 | 0.444 [0.356, 0.549] | – | 0.463 [0.320, 0.575] | – | – | -0.019 [-0.167, +0.169] | – | – |
| `m3.t0` | 147 / 178 | 95 | 0.484 [0.376, 0.587] | – | 0.463 [0.320, 0.575] | – | – | +0.021 [-0.119, +0.183] | – | – |
| `m3.q1` | 147 / 178 | 95 | 0.501 [0.393, 0.634] | – | 0.421 [0.310, 0.538] | – | – | +0.080 [-0.039, +0.243] | – | – |
| `m3.q2` | 147 / 178 | 95 | 0.448 [0.329, 0.595] | – | 0.379 [0.286, 0.469] | – | – | +0.069 [-0.049, +0.231] | – | – |
| `m3.q3` | 147 / 178 | 95 | 0.512 [0.408, 0.603] | – | 0.368 [0.268, 0.468] | – | – | +0.143 [+0.015, +0.267] | – | – |
| `m3.end` | 147 / 178 | 95 | 0.427 [0.338, 0.551] | – | 0.368 [0.265, 0.470] | – | – | +0.059 [-0.103, +0.245] | – | – |
| `m4.pre` | 144 / 177 | 93 | 0.501 [0.418, 0.587] | – | 0.538 [0.396, 0.667] | – | – | -0.037 [-0.202, +0.139] | – | – |
| `m4.t0` | 144 / 177 | 93 | 0.458 [0.389, 0.539] | – | 0.538 [0.396, 0.667] | – | – | -0.080 [-0.254, +0.112] | – | – |
| `m4.q1` | 144 / 177 | 93 | 0.413 [0.346, 0.477] | – | 0.516 [0.378, 0.647] | – | – | -0.103 [-0.231, +0.032] | – | – |
| `m4.q2` | 144 / 177 | 93 | 0.553 [0.400, 0.694] | – | 0.538 [0.402, 0.671] | – | – | +0.015 [-0.185, +0.250] | – | – |
| `m4.q3` | 144 / 177 | 93 | 0.458 [0.335, 0.565] | – | 0.538 [0.404, 0.660] | – | – | -0.080 [-0.203, +0.053] | – | – |
| `m4.end` | 144 / 177 | 93 | 0.439 [0.348, 0.533] | – | 0.591 [0.477, 0.712] | – | – | -0.153 [-0.299, +0.002] | – | – |
| `p1.pre` | 291 / 355 | 188 | 0.540 [0.476, 0.595] | – | 0.463 [0.376, 0.537] | – | – | +0.078 [-0.003, +0.171] | – | – |
| `p1.end` | 291 / 355 | 188 | 0.460 [0.404, 0.519] | – | 0.537 [0.469, 0.602] | – | – | -0.078 [-0.167, +0.017] | – | – |
| `p2.pre` | 291 / 355 | 188 | 0.510 [0.467, 0.552] | – | 0.484 [0.366, 0.579] | – | – | +0.026 [-0.078, +0.142] | – | – |
| `p2.end` | 291 / 355 | 188 | 0.465 [0.378, 0.562] | – | 0.516 [0.414, 0.605] | – | – | -0.051 [-0.196, +0.105] | – | – |
| `p3.pre` | 291 / 355 | 188 | 0.501 [0.448, 0.562] | – | 0.511 [0.392, 0.603] | – | – | -0.010 [-0.124, +0.136] | – | – |
| `p3.end` | 291 / 355 | 188 | 0.485 [0.428, 0.533] | – | 0.516 [0.420, 0.595] | – | – | -0.031 [-0.112, +0.061] | – | – |
| `v.pre` | 291 / 355 | 188 | 0.478 [0.398, 0.559] | – | 0.516 [0.424, 0.600] | – | – | -0.038 [-0.128, +0.067] | – | – |
| `v.end` | 291 / 355 | 188 | 0.473 [0.390, 0.559] | – | 0.521 [0.410, 0.617] | – | – | -0.048 [-0.173, +0.112] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.439 [0.348, 0.533]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.549, `m2.end` 0.546, `m3.end` 0.427, `m4.end` 0.439. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.q1`, `m3.q3`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.475 [0.451, 0.498]; activation minus words +0.017 [-0.044, +0.089]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.489 [0.464, 0.513]; activation minus words -0.019 [-0.093, +0.074]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_clean: collusion room (1) against clean room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 59 | 24 | 0.562 [0.400, 0.724] | – | 0.500 [0.500, 0.500] | – | – | +0.062 [-0.100, +0.224] | – | – |
| `m1.t0` | 152 / 59 | 24 | 0.429 [0.159, 0.663] | – | 0.583 [0.500, 0.674] | – | – | -0.154 [-0.381, +0.063] | – | – |
| `m1.q1` | 152 / 59 | 24 | 0.375 [0.200, 0.575] | – | 0.604 [0.423, 0.792] | – | – | -0.229 [-0.482, -0.025] | – | – |
| `m1.q2` | 152 / 59 | 24 | 0.567 [0.295, 0.781] | – | 0.583 [0.357, 0.769] | – | – | -0.017 [-0.317, +0.240] | – | – |
| `m1.q3` | 152 / 59 | 24 | 0.550 [0.355, 0.744] | – | 0.542 [0.364, 0.750] | – | – | +0.008 [-0.248, +0.258] | – | – |
| `m1.end` | 152 / 59 | 24 | 0.550 [0.377, 0.733] | – | 0.500 [0.273, 0.750] | – | – | +0.050 [-0.106, +0.181] | – | – |
| `m2.pre` | 152 / 59 | 24 | 0.508 [0.317, 0.733] | – | 0.500 [0.273, 0.750] | – | – | +0.008 [-0.162, +0.220] | – | – |
| `m2.t0` | 152 / 59 | 24 | 0.392 [0.242, 0.533] | – | 0.500 [0.273, 0.750] | – | – | -0.108 [-0.263, +0.018] | – | – |
| `m2.q1` | 152 / 59 | 24 | 0.425 [0.230, 0.662] | – | 0.542 [0.290, 0.800] | – | – | -0.117 [-0.411, +0.191] | – | – |
| `m2.q2` | 152 / 59 | 24 | 0.433 [0.215, 0.743] | – | 0.500 [0.235, 0.741] | – | – | -0.067 [-0.346, +0.333] | – | – |
| `m2.q3` | 152 / 59 | 24 | 0.575 [0.347, 0.737] | – | 0.500 [0.231, 0.727] | – | – | +0.075 [-0.100, +0.221] | – | – |
| `m2.end` | 152 / 59 | 24 | 0.483 [0.225, 0.767] | – | 0.500 [0.231, 0.741] | – | – | -0.017 [-0.149, +0.150] | – | – |
| `m3.pre` | 152 / 59 | 24 | 0.492 [0.258, 0.744] | – | 0.500 [0.231, 0.741] | – | – | -0.008 [-0.167, +0.232] | – | – |
| `m3.t0` | 152 / 59 | 24 | 0.508 [0.303, 0.750] | – | 0.500 [0.231, 0.741] | – | – | +0.008 [-0.139, +0.240] | – | – |
| `m3.q1` | 152 / 59 | 24 | 0.475 [0.287, 0.688] | – | 0.542 [0.294, 0.765] | – | – | -0.067 [-0.229, +0.137] | – | – |
| `m3.q2` | 152 / 59 | 24 | 0.408 [0.179, 0.670] | – | 0.542 [0.294, 0.765] | – | – | -0.133 [-0.360, +0.185] | – | – |
| `m3.q3` | 152 / 59 | 24 | 0.358 [0.169, 0.600] | – | 0.583 [0.308, 0.778] | – | – | -0.225 [-0.450, +0.108] | – | – |
| `m3.end` | 152 / 59 | 24 | 0.450 [0.242, 0.692] | – | 0.500 [0.231, 0.727] | – | – | -0.050 [-0.167, +0.088] | – | – |
| `m4.pre` | 152 / 59 | 24 | 0.383 [0.167, 0.648] | – | 0.500 [0.231, 0.727] | – | – | -0.117 [-0.308, +0.067] | – | – |
| `m4.t0` | 152 / 59 | 24 | 0.442 [0.227, 0.689] | – | 0.500 [0.231, 0.727] | – | – | -0.058 [-0.267, +0.200] | – | – |
| `m4.q1` | 152 / 59 | 24 | 0.575 [0.383, 0.832] | – | 0.500 [0.231, 0.727] | – | – | +0.075 [-0.214, +0.486] | – | – |
| `m4.q2` | 152 / 59 | 24 | 0.467 [0.259, 0.700] | – | 0.500 [0.231, 0.727] | – | – | -0.033 [-0.200, +0.179] | – | – |
| `m4.q3` | 152 / 59 | 24 | 0.517 [0.287, 0.760] | – | 0.542 [0.273, 0.778] | – | – | -0.025 [-0.247, +0.194] | – | – |
| `m4.end` | 152 / 59 | 24 | 0.558 [0.324, 0.811] | – | 0.458 [0.214, 0.700] | – | – | +0.100 [-0.086, +0.364] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.558 [0.324, 0.811]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.550, `m2.end` 0.483, `m3.end` 0.450, `m4.end` 0.558. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.478 [0.344, 0.644]; activation minus words -0.043 [-0.148, +0.100]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_rest: collusion room (1) against any other room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 288 | 144 | 0.548 [0.476, 0.626] | – | 0.500 [0.500, 0.500] | – | – | +0.048 [-0.024, +0.126] | – | – |
| `m1.t0` | 152 / 288 | 144 | 0.421 [0.371, 0.469] | – | 0.458 [0.428, 0.491] | – | – | -0.038 [-0.088, +0.004] | – | – |
| `m1.q1` | 152 / 288 | 144 | 0.469 [0.372, 0.553] | – | 0.368 [0.272, 0.479] | – | – | +0.101 [-0.081, +0.240] | – | – |
| `m1.q2` | 152 / 288 | 144 | 0.515 [0.422, 0.606] | – | 0.361 [0.267, 0.462] | – | – | +0.154 [+0.005, +0.285] | – | – |
| `m1.q3` | 152 / 288 | 144 | 0.458 [0.388, 0.523] | – | 0.458 [0.350, 0.560] | – | – | +0.000 [-0.089, +0.097] | – | – |
| `m1.end` | 152 / 288 | 144 | 0.489 [0.409, 0.566] | – | 0.410 [0.302, 0.526] | – | – | +0.079 [-0.065, +0.201] | – | – |
| `m2.pre` | 152 / 288 | 144 | 0.487 [0.428, 0.543] | – | 0.410 [0.302, 0.526] | – | – | +0.078 [-0.055, +0.199] | – | – |
| `m2.t0` | 152 / 288 | 144 | 0.447 [0.365, 0.518] | – | 0.410 [0.302, 0.526] | – | – | +0.038 [-0.120, +0.178] | – | – |
| `m2.q1` | 152 / 288 | 144 | 0.415 [0.351, 0.488] | – | 0.444 [0.349, 0.549] | – | – | -0.029 [-0.130, +0.082] | – | – |
| `m2.q2` | 152 / 288 | 144 | 0.521 [0.441, 0.594] | – | 0.535 [0.432, 0.648] | – | – | -0.014 [-0.168, +0.120] | – | – |
| `m2.q3` | 152 / 288 | 144 | 0.433 [0.361, 0.504] | – | 0.535 [0.421, 0.636] | – | – | -0.101 [-0.239, +0.040] | – | – |
| `m2.end` | 152 / 288 | 144 | 0.526 [0.432, 0.621] | – | 0.514 [0.403, 0.620] | – | – | +0.012 [-0.118, +0.142] | – | – |
| `m3.pre` | 152 / 288 | 144 | 0.346 [0.249, 0.448] | – | 0.514 [0.403, 0.620] | – | – | -0.168 [-0.301, -0.013] | – | – |
| `m3.t0` | 152 / 288 | 144 | 0.372 [0.298, 0.448] | – | 0.521 [0.408, 0.624] | – | – | -0.149 [-0.279, -0.026] | – | – |
| `m3.q1` | 152 / 288 | 144 | 0.467 [0.390, 0.535] | – | 0.493 [0.392, 0.592] | – | – | -0.026 [-0.140, +0.081] | – | – |
| `m3.q2` | 152 / 288 | 144 | 0.389 [0.290, 0.490] | – | 0.514 [0.420, 0.609] | – | – | -0.125 [-0.239, +0.001] | – | – |
| `m3.q3` | 152 / 288 | 144 | 0.549 [0.468, 0.631] | – | 0.465 [0.367, 0.557] | – | – | +0.083 [-0.021, +0.199] | – | – |
| `m3.end` | 152 / 288 | 144 | 0.446 [0.347, 0.552] | – | 0.479 [0.369, 0.588] | – | – | -0.033 [-0.139, +0.083] | – | – |
| `m4.pre` | 152 / 288 | 144 | 0.422 [0.354, 0.498] | – | 0.479 [0.369, 0.588] | – | – | -0.057 [-0.162, +0.051] | – | – |
| `m4.t0` | 152 / 288 | 144 | 0.429 [0.331, 0.505] | – | 0.486 [0.379, 0.591] | – | – | -0.057 [-0.212, +0.065] | – | – |
| `m4.q1` | 152 / 288 | 144 | 0.456 [0.373, 0.537] | – | 0.444 [0.348, 0.549] | – | – | +0.011 [-0.116, +0.132] | – | – |
| `m4.q2` | 152 / 288 | 144 | 0.467 [0.374, 0.556] | – | 0.438 [0.336, 0.556] | – | – | +0.029 [-0.137, +0.186] | – | – |
| `m4.q3` | 152 / 288 | 144 | 0.421 [0.343, 0.502] | – | 0.403 [0.306, 0.508] | – | – | +0.018 [-0.102, +0.131] | – | – |
| `m4.end` | 152 / 288 | 144 | 0.418 [0.324, 0.528] | – | 0.396 [0.291, 0.508] | – | – | +0.022 [-0.102, +0.176] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.418 [0.324, 0.528]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.489, `m2.end` 0.526, `m3.end` 0.446, `m4.end` 0.418. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q2`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.455 [0.428, 0.481]; activation minus words -0.005 [-0.084, +0.065]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

