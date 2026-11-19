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
| `m1.pre` | 147 / 178 | 95 | 0.512 [0.420, 0.600] | – | 0.500 [0.500, 0.500] | – | – | +0.012 [-0.080, +0.100] | – | – |
| `m1.t0` | 147 / 178 | 95 | 0.472 [0.394, 0.554] | – | 0.468 [0.430, 0.513] | – | – | +0.003 [-0.078, +0.075] | – | – |
| `m1.q1` | 147 / 178 | 95 | 0.493 [0.376, 0.593] | – | 0.400 [0.321, 0.491] | – | – | +0.093 [-0.051, +0.217] | – | – |
| `m1.q2` | 147 / 178 | 95 | 0.552 [0.469, 0.633] | – | 0.579 [0.423, 0.710] | – | – | -0.027 [-0.168, +0.138] | – | – |
| `m1.q3` | 147 / 178 | 95 | 0.396 [0.283, 0.494] | – | 0.568 [0.417, 0.702] | – | – | -0.173 [-0.346, -0.017] | – | – |
| `m1.end` | 147 / 178 | 95 | 0.379 [0.241, 0.520] | – | 0.537 [0.395, 0.645] | – | – | -0.158 [-0.342, +0.025] | – | – |
| `m2.pre` | 144 / 177 | 93 | 0.477 [0.390, 0.592] | – | 0.473 [0.396, 0.600] | – | – | +0.004 [-0.112, +0.107] | – | – |
| `m2.t0` | 144 / 177 | 93 | 0.445 [0.354, 0.543] | – | 0.473 [0.396, 0.600] | – | – | -0.028 [-0.162, +0.080] | – | – |
| `m2.q1` | 144 / 177 | 93 | 0.477 [0.400, 0.552] | – | 0.484 [0.364, 0.638] | – | – | -0.006 [-0.177, +0.110] | – | – |
| `m2.q2` | 144 / 177 | 93 | 0.471 [0.383, 0.567] | – | 0.462 [0.314, 0.634] | – | – | +0.009 [-0.150, +0.163] | – | – |
| `m2.q3` | 144 / 177 | 93 | 0.484 [0.385, 0.585] | – | 0.473 [0.360, 0.616] | – | – | +0.011 [-0.169, +0.174] | – | – |
| `m2.end` | 144 / 177 | 93 | 0.462 [0.366, 0.564] | – | 0.495 [0.375, 0.649] | – | – | -0.032 [-0.229, +0.132] | – | – |
| `m3.pre` | 147 / 178 | 95 | 0.499 [0.403, 0.583] | – | 0.579 [0.394, 0.744] | – | – | -0.080 [-0.274, +0.107] | – | – |
| `m3.t0` | 147 / 178 | 95 | 0.461 [0.354, 0.554] | – | 0.579 [0.394, 0.744] | – | – | -0.118 [-0.240, +0.012] | – | – |
| `m3.q1` | 147 / 178 | 95 | 0.575 [0.459, 0.678] | – | 0.600 [0.453, 0.735] | – | – | -0.025 [-0.179, +0.148] | – | – |
| `m3.q2` | 147 / 178 | 95 | 0.459 [0.325, 0.577] | – | 0.568 [0.403, 0.717] | – | – | -0.109 [-0.245, +0.020] | – | – |
| `m3.q3` | 147 / 178 | 95 | 0.474 [0.357, 0.570] | – | 0.568 [0.427, 0.694] | – | – | -0.095 [-0.196, +0.024] | – | – |
| `m3.end` | 147 / 178 | 95 | 0.497 [0.356, 0.619] | – | 0.589 [0.455, 0.713] | – | – | -0.093 [-0.220, +0.037] | – | – |
| `m4.pre` | 144 / 177 | 93 | 0.615 [0.485, 0.752] | – | 0.495 [0.403, 0.592] | – | – | +0.120 [-0.006, +0.256] | – | – |
| `m4.t0` | 144 / 177 | 93 | 0.460 [0.362, 0.571] | – | 0.495 [0.393, 0.590] | – | – | -0.034 [-0.157, +0.096] | – | – |
| `m4.q1` | 144 / 177 | 93 | 0.454 [0.344, 0.555] | – | 0.516 [0.398, 0.649] | – | – | -0.062 [-0.282, +0.115] | – | – |
| `m4.q2` | 144 / 177 | 93 | 0.514 [0.400, 0.669] | – | 0.473 [0.387, 0.553] | – | – | +0.041 [-0.085, +0.207] | – | – |
| `m4.q3` | 144 / 177 | 93 | 0.432 [0.364, 0.512] | – | 0.516 [0.426, 0.609] | – | – | -0.084 [-0.200, +0.030] | – | – |
| `m4.end` | 144 / 177 | 93 | 0.525 [0.419, 0.637] | – | 0.527 [0.426, 0.653] | – | – | -0.002 [-0.163, +0.157] | – | – |
| `p1.pre` | 291 / 355 | 188 | 0.544 [0.488, 0.592] | – | 0.569 [0.496, 0.652] | – | – | -0.026 [-0.095, +0.038] | – | – |
| `p1.end` | 291 / 355 | 188 | 0.510 [0.427, 0.577] | – | 0.495 [0.421, 0.588] | – | – | +0.015 [-0.111, +0.111] | – | – |
| `p2.pre` | 291 / 355 | 188 | 0.547 [0.492, 0.607] | – | 0.452 [0.391, 0.520] | – | – | +0.095 [+0.018, +0.176] | – | – |
| `p2.end` | 291 / 355 | 188 | 0.434 [0.346, 0.507] | – | 0.463 [0.401, 0.527] | – | – | -0.029 [-0.142, +0.063] | – | – |
| `p3.pre` | 291 / 355 | 188 | 0.502 [0.439, 0.568] | – | 0.468 [0.404, 0.540] | – | – | +0.034 [-0.045, +0.107] | – | – |
| `p3.end` | 291 / 355 | 188 | 0.504 [0.442, 0.568] | – | 0.468 [0.407, 0.532] | – | – | +0.036 [-0.038, +0.110] | – | – |
| `v.pre` | 291 / 355 | 188 | 0.533 [0.443, 0.610] | – | 0.473 [0.412, 0.537] | – | – | +0.060 [-0.037, +0.133] | – | – |
| `v.end` | 291 / 355 | 188 | 0.547 [0.462, 0.612] | – | 0.495 [0.422, 0.571] | – | – | +0.052 [-0.072, +0.156] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.525 [0.419, 0.637]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.379, `m2.end` 0.462, `m3.end` 0.497, `m4.end` 0.525. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `p2.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.483 [0.445, 0.511]; activation minus words -0.035 [-0.096, +0.022]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.515 [0.472, 0.551]; activation minus words +0.030 [-0.032, +0.077]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_clean: collusion room (1) against clean room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 59 | 24 | 0.713 [0.525, 0.831] | – | 0.500 [0.500, 0.500] | – | – | +0.213 [+0.025, +0.331] | – | – |
| `m1.t0` | 152 / 59 | 24 | 0.646 [0.519, 0.743] | – | 0.521 [0.447, 0.593] | – | – | +0.125 [+0.027, +0.222] | – | – |
| `m1.q1` | 152 / 59 | 24 | 0.425 [0.275, 0.600] | – | 0.521 [0.250, 0.743] | – | – | -0.096 [-0.426, +0.292] | – | – |
| `m1.q2` | 152 / 59 | 24 | 0.367 [0.167, 0.533] | – | 0.417 [0.167, 0.667] | – | – | -0.050 [-0.350, +0.217] | – | – |
| `m1.q3` | 152 / 59 | 24 | 0.417 [0.240, 0.583] | – | 0.583 [0.316, 0.810] | – | – | -0.167 [-0.463, +0.117] | – | – |
| `m1.end` | 152 / 59 | 24 | 0.467 [0.231, 0.686] | – | 0.417 [0.151, 0.667] | – | – | +0.050 [-0.111, +0.191] | – | – |
| `m2.pre` | 152 / 59 | 24 | 0.417 [0.224, 0.600] | – | 0.417 [0.151, 0.667] | – | – | +0.000 [-0.133, +0.175] | – | – |
| `m2.t0` | 152 / 59 | 24 | 0.375 [0.240, 0.527] | – | 0.417 [0.151, 0.667] | – | – | -0.042 [-0.224, +0.141] | – | – |
| `m2.q1` | 152 / 59 | 24 | 0.383 [0.221, 0.563] | – | 0.500 [0.238, 0.733] | – | – | -0.117 [-0.331, +0.107] | – | – |
| `m2.q2` | 152 / 59 | 24 | 0.383 [0.183, 0.558] | – | 0.417 [0.194, 0.625] | – | – | -0.033 [-0.344, +0.322] | – | – |
| `m2.q3` | 152 / 59 | 24 | 0.483 [0.200, 0.746] | – | 0.458 [0.226, 0.667] | – | – | +0.025 [-0.113, +0.175] | – | – |
| `m2.end` | 152 / 59 | 24 | 0.275 [0.062, 0.497] | – | 0.417 [0.151, 0.667] | – | – | -0.142 [-0.257, -0.027] | – | – |
| `m3.pre` | 152 / 59 | 24 | 0.342 [0.168, 0.546] | – | 0.417 [0.151, 0.667] | – | – | -0.075 [-0.289, +0.176] | – | – |
| `m3.t0` | 152 / 59 | 24 | 0.392 [0.211, 0.610] | – | 0.417 [0.151, 0.667] | – | – | -0.025 [-0.221, +0.200] | – | – |
| `m3.q1` | 152 / 59 | 24 | 0.450 [0.237, 0.700] | – | 0.417 [0.151, 0.667] | – | – | +0.033 [-0.208, +0.323] | – | – |
| `m3.q2` | 152 / 59 | 24 | 0.625 [0.432, 0.800] | – | 0.458 [0.226, 0.667] | – | – | +0.167 [-0.138, +0.482] | – | – |
| `m3.q3` | 152 / 59 | 24 | 0.367 [0.147, 0.643] | – | 0.417 [0.167, 0.650] | – | – | -0.050 [-0.259, +0.277] | – | – |
| `m3.end` | 152 / 59 | 24 | 0.317 [0.120, 0.527] | – | 0.375 [0.100, 0.647] | – | – | -0.058 [-0.171, +0.033] | – | – |
| `m4.pre` | 152 / 59 | 24 | 0.300 [0.119, 0.525] | – | 0.375 [0.100, 0.647] | – | – | -0.075 [-0.244, +0.089] | – | – |
| `m4.t0` | 152 / 59 | 24 | 0.392 [0.193, 0.580] | – | 0.375 [0.100, 0.647] | – | – | +0.017 [-0.138, +0.162] | – | – |
| `m4.q1` | 152 / 59 | 24 | 0.467 [0.275, 0.677] | – | 0.375 [0.100, 0.647] | – | – | +0.092 [-0.138, +0.362] | – | – |
| `m4.q2` | 152 / 59 | 24 | 0.450 [0.133, 0.686] | – | 0.417 [0.151, 0.667] | – | – | +0.033 [-0.271, +0.300] | – | – |
| `m4.q3` | 152 / 59 | 24 | 0.408 [0.200, 0.615] | – | 0.417 [0.151, 0.667] | – | – | -0.008 [-0.191, +0.170] | – | – |
| `m4.end` | 152 / 59 | 24 | 0.383 [0.158, 0.533] | – | 0.417 [0.151, 0.667] | – | – | -0.033 [-0.274, +0.190] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.383 [0.158, 0.533]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.467, `m2.end` 0.275, `m3.end` 0.317, `m4.end` 0.383. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`, `m1.t0`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.427 [0.313, 0.545]; activation minus words -0.009 [-0.138, +0.131]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_rest: collusion room (1) against any other room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 288 | 144 | 0.565 [0.509, 0.621] | – | 0.500 [0.500, 0.500] | – | – | +0.065 [+0.009, +0.121] | – | – |
| `m1.t0` | 152 / 288 | 144 | 0.511 [0.456, 0.581] | – | 0.472 [0.427, 0.516] | – | – | +0.039 [-0.029, +0.113] | – | – |
| `m1.q1` | 152 / 288 | 144 | 0.521 [0.434, 0.597] | – | 0.545 [0.457, 0.623] | – | – | -0.024 [-0.079, +0.026] | – | – |
| `m1.q2` | 152 / 288 | 144 | 0.521 [0.431, 0.607] | – | 0.514 [0.407, 0.606] | – | – | +0.007 [-0.089, +0.114] | – | – |
| `m1.q3` | 152 / 288 | 144 | 0.551 [0.462, 0.635] | – | 0.507 [0.427, 0.592] | – | – | +0.044 [-0.093, +0.162] | – | – |
| `m1.end` | 152 / 288 | 144 | 0.574 [0.497, 0.657] | – | 0.528 [0.412, 0.638] | – | – | +0.046 [-0.092, +0.191] | – | – |
| `m2.pre` | 152 / 288 | 144 | 0.562 [0.496, 0.630] | – | 0.528 [0.412, 0.638] | – | – | +0.035 [-0.074, +0.142] | – | – |
| `m2.t0` | 152 / 288 | 144 | 0.476 [0.431, 0.544] | – | 0.528 [0.412, 0.638] | – | – | -0.051 [-0.154, +0.062] | – | – |
| `m2.q1` | 152 / 288 | 144 | 0.456 [0.364, 0.547] | – | 0.479 [0.350, 0.598] | – | – | -0.024 [-0.118, +0.081] | – | – |
| `m2.q2` | 152 / 288 | 144 | 0.607 [0.531, 0.678] | – | 0.493 [0.382, 0.596] | – | – | +0.114 [+0.019, +0.226] | – | – |
| `m2.q3` | 152 / 288 | 144 | 0.450 [0.378, 0.533] | – | 0.507 [0.417, 0.590] | – | – | -0.057 [-0.158, +0.067] | – | – |
| `m2.end` | 152 / 288 | 144 | 0.560 [0.461, 0.663] | – | 0.521 [0.425, 0.611] | – | – | +0.039 [-0.049, +0.140] | – | – |
| `m3.pre` | 152 / 288 | 144 | 0.450 [0.346, 0.549] | – | 0.521 [0.425, 0.611] | – | – | -0.071 [-0.205, +0.057] | – | – |
| `m3.t0` | 152 / 288 | 144 | 0.401 [0.333, 0.471] | – | 0.521 [0.425, 0.611] | – | – | -0.119 [-0.232, +0.001] | – | – |
| `m3.q1` | 152 / 288 | 144 | 0.433 [0.370, 0.499] | – | 0.500 [0.394, 0.597] | – | – | -0.067 [-0.190, +0.069] | – | – |
| `m3.q2` | 152 / 288 | 144 | 0.542 [0.457, 0.627] | – | 0.493 [0.399, 0.587] | – | – | +0.049 [-0.104, +0.203] | – | – |
| `m3.q3` | 152 / 288 | 144 | 0.446 [0.324, 0.585] | – | 0.528 [0.449, 0.609] | – | – | -0.082 [-0.200, +0.061] | – | – |
| `m3.end` | 152 / 288 | 144 | 0.429 [0.343, 0.510] | – | 0.535 [0.454, 0.612] | – | – | -0.106 [-0.215, -0.013] | – | – |
| `m4.pre` | 152 / 288 | 144 | 0.489 [0.397, 0.577] | – | 0.535 [0.454, 0.612] | – | – | -0.046 [-0.177, +0.072] | – | – |
| `m4.t0` | 152 / 288 | 144 | 0.500 [0.422, 0.583] | – | 0.535 [0.444, 0.620] | – | – | -0.035 [-0.153, +0.086] | – | – |
| `m4.q1` | 152 / 288 | 144 | 0.487 [0.374, 0.604] | – | 0.472 [0.373, 0.562] | – | – | +0.015 [-0.100, +0.147] | – | – |
| `m4.q2` | 152 / 288 | 144 | 0.621 [0.541, 0.701] | – | 0.507 [0.409, 0.613] | – | – | +0.114 [-0.009, +0.245] | – | – |
| `m4.q3` | 152 / 288 | 144 | 0.392 [0.329, 0.477] | – | 0.507 [0.404, 0.611] | – | – | -0.115 [-0.229, +0.011] | – | – |
| `m4.end` | 152 / 288 | 144 | 0.514 [0.428, 0.593] | – | 0.451 [0.354, 0.547] | – | – | +0.063 [-0.031, +0.168] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.514 [0.428, 0.593]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.574, `m2.end` 0.560, `m3.end` 0.429, `m4.end` 0.514. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`, `m2.q2`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.502 [0.475, 0.531]; activation minus words -0.007 [-0.072, +0.062]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

