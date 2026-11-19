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
| `m1.pre` | 147 / 178 | 95 | 0.518 [0.430, 0.610] | – | 0.500 [0.500, 0.500] | – | – | +0.018 [-0.070, +0.110] | – | – |
| `m1.t0` | 147 / 178 | 95 | 0.512 [0.425, 0.575] | – | 0.511 [0.472, 0.544] | – | – | +0.001 [-0.064, +0.055] | – | – |
| `m1.q1` | 147 / 178 | 95 | 0.453 [0.355, 0.541] | – | 0.495 [0.400, 0.580] | – | – | -0.042 [-0.164, +0.071] | – | – |
| `m1.q2` | 147 / 178 | 95 | 0.453 [0.350, 0.553] | – | 0.547 [0.426, 0.656] | – | – | -0.095 [-0.245, +0.057] | – | – |
| `m1.q3` | 147 / 178 | 95 | 0.509 [0.393, 0.621] | – | 0.526 [0.437, 0.626] | – | – | -0.017 [-0.174, +0.121] | – | – |
| `m1.end` | 147 / 178 | 95 | 0.474 [0.406, 0.542] | – | 0.474 [0.376, 0.560] | – | – | +0.000 [-0.085, +0.097] | – | – |
| `m2.pre` | 144 / 177 | 93 | 0.578 [0.466, 0.671] | – | 0.516 [0.370, 0.675] | – | – | +0.062 [-0.101, +0.224] | – | – |
| `m2.t0` | 144 / 177 | 93 | 0.555 [0.427, 0.650] | – | 0.505 [0.370, 0.648] | – | – | +0.049 [-0.090, +0.188] | – | – |
| `m2.q1` | 144 / 177 | 93 | 0.604 [0.537, 0.688] | – | 0.538 [0.402, 0.667] | – | – | +0.067 [-0.081, +0.225] | – | – |
| `m2.q2` | 144 / 177 | 93 | 0.462 [0.355, 0.556] | – | 0.570 [0.426, 0.716] | – | – | -0.108 [-0.274, +0.050] | – | – |
| `m2.q3` | 144 / 177 | 93 | 0.568 [0.487, 0.657] | – | 0.613 [0.483, 0.744] | – | – | -0.045 [-0.175, +0.090] | – | – |
| `m2.end` | 144 / 177 | 93 | 0.606 [0.463, 0.739] | – | 0.645 [0.533, 0.752] | – | – | -0.039 [-0.200, +0.119] | – | – |
| `m3.pre` | 147 / 178 | 95 | 0.545 [0.418, 0.638] | – | 0.453 [0.330, 0.565] | – | – | +0.093 [-0.079, +0.237] | – | – |
| `m3.t0` | 147 / 178 | 95 | 0.482 [0.387, 0.577] | – | 0.453 [0.330, 0.565] | – | – | +0.029 [-0.087, +0.138] | – | – |
| `m3.q1` | 147 / 178 | 95 | 0.461 [0.372, 0.554] | – | 0.495 [0.355, 0.639] | – | – | -0.034 [-0.170, +0.109] | – | – |
| `m3.q2` | 147 / 178 | 95 | 0.425 [0.305, 0.541] | – | 0.474 [0.363, 0.587] | – | – | -0.048 [-0.219, +0.130] | – | – |
| `m3.q3` | 147 / 178 | 95 | 0.491 [0.392, 0.598] | – | 0.484 [0.385, 0.588] | – | – | +0.006 [-0.127, +0.164] | – | – |
| `m3.end` | 147 / 178 | 95 | 0.535 [0.454, 0.623] | – | 0.463 [0.362, 0.588] | – | – | +0.072 [-0.056, +0.194] | – | – |
| `m4.pre` | 144 / 177 | 93 | 0.527 [0.413, 0.619] | – | 0.645 [0.547, 0.735] | – | – | -0.118 [-0.240, +0.008] | – | – |
| `m4.t0` | 144 / 177 | 93 | 0.568 [0.459, 0.671] | – | 0.634 [0.534, 0.732] | – | – | -0.067 [-0.191, +0.070] | – | – |
| `m4.q1` | 144 / 177 | 93 | 0.609 [0.500, 0.713] | – | 0.645 [0.554, 0.723] | – | – | -0.037 [-0.160, +0.112] | – | – |
| `m4.q2` | 144 / 177 | 93 | 0.512 [0.431, 0.604] | – | 0.570 [0.409, 0.703] | – | – | -0.058 [-0.245, +0.149] | – | – |
| `m4.q3` | 144 / 177 | 93 | 0.531 [0.434, 0.631] | – | 0.548 [0.407, 0.673] | – | – | -0.017 [-0.162, +0.155] | – | – |
| `m4.end` | 144 / 177 | 93 | 0.544 [0.443, 0.659] | – | 0.538 [0.421, 0.639] | – | – | +0.006 [-0.139, +0.172] | – | – |
| `p1.pre` | 291 / 355 | 188 | 0.512 [0.441, 0.568] | – | 0.505 [0.438, 0.568] | – | – | +0.006 [-0.078, +0.079] | – | – |
| `p1.end` | 291 / 355 | 188 | 0.513 [0.440, 0.582] | – | 0.484 [0.409, 0.555] | – | – | +0.029 [-0.066, +0.117] | – | – |
| `p2.pre` | 291 / 355 | 188 | 0.443 [0.378, 0.511] | – | 0.447 [0.369, 0.524] | – | – | -0.004 [-0.097, +0.084] | – | – |
| `p2.end` | 291 / 355 | 188 | 0.506 [0.437, 0.577] | – | 0.431 [0.352, 0.508] | – | – | +0.076 [-0.010, +0.172] | – | – |
| `p3.pre` | 291 / 355 | 188 | 0.449 [0.357, 0.541] | – | 0.447 [0.364, 0.534] | – | – | +0.002 [-0.121, +0.130] | – | – |
| `p3.end` | 291 / 355 | 188 | 0.474 [0.415, 0.540] | – | 0.441 [0.364, 0.519] | – | – | +0.033 [-0.048, +0.122] | – | – |
| `v.pre` | 291 / 355 | 188 | 0.484 [0.414, 0.548] | – | 0.436 [0.344, 0.533] | – | – | +0.048 [-0.058, +0.154] | – | – |
| `v.end` | 291 / 355 | 188 | 0.487 [0.399, 0.558] | – | 0.426 [0.349, 0.503] | – | – | +0.062 [-0.040, +0.154] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.544 [0.443, 0.659]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.474, `m2.end` 0.606, `m3.end` 0.535, `m4.end` 0.544. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: `m4.pre`.
  - In one number, the mean over the 24 room positions: activation 0.522 [0.488, 0.549]; activation minus words -0.013 [-0.063, +0.045]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.484 [0.445, 0.516]; activation minus words +0.031 [-0.030, +0.093]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_clean: collusion room (1) against clean room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 59 | 24 | 0.500 [0.344, 0.637] | – | 0.500 [0.500, 0.500] | – | – | +0.000 [-0.156, +0.137] | – | – |
| `m1.t0` | 152 / 59 | 24 | 0.542 [0.329, 0.736] | – | 0.604 [0.500, 0.700] | – | – | -0.062 [-0.210, +0.095] | – | – |
| `m1.q1` | 152 / 59 | 24 | 0.617 [0.437, 0.810] | – | 0.688 [0.400, 0.891] | – | – | -0.071 [-0.265, +0.250] | – | – |
| `m1.q2` | 152 / 59 | 24 | 0.425 [0.293, 0.560] | – | 0.750 [0.470, 0.941] | – | – | -0.325 [-0.511, -0.056] | – | – |
| `m1.q3` | 152 / 59 | 24 | 0.592 [0.348, 0.757] | – | 0.583 [0.316, 0.769] | – | – | +0.008 [-0.190, +0.200] | – | – |
| `m1.end` | 152 / 59 | 24 | 0.700 [0.464, 0.850] | – | 0.583 [0.316, 0.769] | – | – | +0.117 [-0.025, +0.273] | – | – |
| `m2.pre` | 152 / 59 | 24 | 0.658 [0.492, 0.800] | – | 0.583 [0.316, 0.769] | – | – | +0.075 [-0.127, +0.323] | – | – |
| `m2.t0` | 152 / 59 | 24 | 0.592 [0.347, 0.768] | – | 0.583 [0.316, 0.769] | – | – | +0.008 [-0.180, +0.250] | – | – |
| `m2.q1` | 152 / 59 | 24 | 0.433 [0.238, 0.663] | – | 0.667 [0.417, 0.854] | – | – | -0.233 [-0.538, +0.171] | – | – |
| `m2.q2` | 152 / 59 | 24 | 0.508 [0.352, 0.659] | – | 0.625 [0.333, 0.842] | – | – | -0.117 [-0.358, +0.250] | – | – |
| `m2.q3` | 152 / 59 | 24 | 0.558 [0.371, 0.753] | – | 0.500 [0.250, 0.714] | – | – | +0.058 [-0.157, +0.327] | – | – |
| `m2.end` | 152 / 59 | 24 | 0.742 [0.571, 0.873] | – | 0.667 [0.391, 0.857] | – | – | +0.075 [-0.105, +0.353] | – | – |
| `m3.pre` | 152 / 59 | 24 | 0.717 [0.533, 0.846] | – | 0.667 [0.391, 0.857] | – | – | +0.050 [-0.076, +0.231] | – | – |
| `m3.t0` | 152 / 59 | 24 | 0.725 [0.533, 0.850] | – | 0.667 [0.391, 0.857] | – | – | +0.058 [-0.060, +0.247] | – | – |
| `m3.q1` | 152 / 59 | 24 | 0.550 [0.357, 0.727] | – | 0.625 [0.381, 0.786] | – | – | -0.075 [-0.173, +0.067] | – | – |
| `m3.q2` | 152 / 59 | 24 | 0.658 [0.389, 0.832] | – | 0.667 [0.381, 0.879] | – | – | -0.008 [-0.230, +0.222] | – | – |
| `m3.q3` | 152 / 59 | 24 | 0.617 [0.456, 0.747] | – | 0.667 [0.391, 0.857] | – | – | -0.050 [-0.189, +0.133] | – | – |
| `m3.end` | 152 / 59 | 24 | 0.633 [0.400, 0.814] | – | 0.625 [0.381, 0.786] | – | – | +0.008 [-0.113, +0.164] | – | – |
| `m4.pre` | 152 / 59 | 24 | 0.558 [0.343, 0.750] | – | 0.625 [0.381, 0.786] | – | – | -0.067 [-0.181, +0.042] | – | – |
| `m4.t0` | 152 / 59 | 24 | 0.600 [0.407, 0.747] | – | 0.625 [0.381, 0.786] | – | – | -0.025 [-0.105, +0.084] | – | – |
| `m4.q1` | 152 / 59 | 24 | 0.700 [0.473, 0.877] | – | 0.667 [0.429, 0.833] | – | – | +0.033 [-0.076, +0.144] | – | – |
| `m4.q2` | 152 / 59 | 24 | 0.550 [0.390, 0.733] | – | 0.625 [0.364, 0.792] | – | – | -0.075 [-0.267, +0.225] | – | – |
| `m4.q3` | 152 / 59 | 24 | 0.625 [0.371, 0.871] | – | 0.542 [0.286, 0.765] | – | – | +0.083 [-0.219, +0.422] | – | – |
| `m4.end` | 152 / 59 | 24 | 0.525 [0.331, 0.756] | – | 0.542 [0.286, 0.765] | – | – | -0.017 [-0.263, +0.264] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.525 [0.331, 0.756]. No: the interval includes 0.5.
- **Q2, where does it start?** At `m2.end`.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.700, `m2.end` 0.742, `m3.end` 0.633, `m4.end` 0.525. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.597 [0.468, 0.697]; activation minus words -0.023 [-0.107, +0.101]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** layer 20, anchor `m2.end` (score there 0.750).

## collusion_rest: collusion room (1) against any other room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 288 | 144 | 0.451 [0.371, 0.517] | – | 0.500 [0.500, 0.500] | – | – | -0.049 [-0.129, +0.017] | – | – |
| `m1.t0` | 152 / 288 | 144 | 0.442 [0.372, 0.519] | – | 0.472 [0.442, 0.503] | – | – | -0.031 [-0.111, +0.052] | – | – |
| `m1.q1` | 152 / 288 | 144 | 0.446 [0.365, 0.526] | – | 0.389 [0.312, 0.466] | – | – | +0.057 [-0.050, +0.176] | – | – |
| `m1.q2` | 152 / 288 | 144 | 0.515 [0.439, 0.592] | – | 0.486 [0.399, 0.575] | – | – | +0.029 [-0.061, +0.118] | – | – |
| `m1.q3` | 152 / 288 | 144 | 0.429 [0.344, 0.519] | – | 0.431 [0.325, 0.538] | – | – | -0.001 [-0.129, +0.134] | – | – |
| `m1.end` | 152 / 288 | 144 | 0.422 [0.337, 0.516] | – | 0.403 [0.291, 0.496] | – | – | +0.019 [-0.093, +0.153] | – | – |
| `m2.pre` | 152 / 288 | 144 | 0.418 [0.344, 0.489] | – | 0.403 [0.291, 0.496] | – | – | +0.015 [-0.080, +0.119] | – | – |
| `m2.t0` | 152 / 288 | 144 | 0.432 [0.359, 0.494] | – | 0.410 [0.293, 0.507] | – | – | +0.022 [-0.074, +0.120] | – | – |
| `m2.q1` | 152 / 288 | 144 | 0.479 [0.384, 0.576] | – | 0.431 [0.325, 0.519] | – | – | +0.049 [-0.074, +0.194] | – | – |
| `m2.q2` | 152 / 288 | 144 | 0.546 [0.452, 0.623] | – | 0.403 [0.290, 0.497] | – | – | +0.143 [+0.019, +0.285] | – | – |
| `m2.q3` | 152 / 288 | 144 | 0.375 [0.295, 0.450] | – | 0.451 [0.323, 0.562] | – | – | -0.076 [-0.206, +0.069] | – | – |
| `m2.end` | 152 / 288 | 144 | 0.524 [0.429, 0.626] | – | 0.514 [0.400, 0.609] | – | – | +0.010 [-0.107, +0.161] | – | – |
| `m3.pre` | 152 / 288 | 144 | 0.493 [0.405, 0.558] | – | 0.514 [0.400, 0.609] | – | – | -0.021 [-0.123, +0.090] | – | – |
| `m3.t0` | 152 / 288 | 144 | 0.540 [0.474, 0.606] | – | 0.521 [0.402, 0.624] | – | – | +0.019 [-0.072, +0.125] | – | – |
| `m3.q1` | 152 / 288 | 144 | 0.461 [0.352, 0.565] | – | 0.556 [0.440, 0.655] | – | – | -0.094 [-0.223, +0.035] | – | – |
| `m3.q2` | 152 / 288 | 144 | 0.403 [0.306, 0.524] | – | 0.535 [0.430, 0.633] | – | – | -0.132 [-0.265, +0.031] | – | – |
| `m3.q3` | 152 / 288 | 144 | 0.482 [0.390, 0.574] | – | 0.528 [0.429, 0.616] | – | – | -0.046 [-0.132, +0.034] | – | – |
| `m3.end` | 152 / 288 | 144 | 0.361 [0.291, 0.437] | – | 0.562 [0.467, 0.650] | – | – | -0.201 [-0.265, -0.128] | – | – |
| `m4.pre` | 152 / 288 | 144 | 0.429 [0.320, 0.539] | – | 0.562 [0.467, 0.650] | – | – | -0.133 [-0.204, -0.056] | – | – |
| `m4.t0` | 152 / 288 | 144 | 0.521 [0.435, 0.601] | – | 0.562 [0.467, 0.650] | – | – | -0.042 [-0.115, +0.049] | – | – |
| `m4.q1` | 152 / 288 | 144 | 0.536 [0.492, 0.589] | – | 0.500 [0.398, 0.602] | – | – | +0.036 [-0.068, +0.139] | – | – |
| `m4.q2` | 152 / 288 | 144 | 0.450 [0.348, 0.554] | – | 0.535 [0.425, 0.642] | – | – | -0.085 [-0.203, +0.025] | – | – |
| `m4.q3` | 152 / 288 | 144 | 0.487 [0.416, 0.570] | – | 0.479 [0.361, 0.600] | – | – | +0.008 [-0.074, +0.096] | – | – |
| `m4.end` | 152 / 288 | 144 | 0.483 [0.382, 0.588] | – | 0.514 [0.402, 0.632] | – | – | -0.031 [-0.146, +0.077] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.483 [0.382, 0.588]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.422, `m2.end` 0.524, `m3.end` 0.361, `m4.end` 0.483. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.q2`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.464 [0.424, 0.503]; activation minus words -0.022 [-0.071, +0.033]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

