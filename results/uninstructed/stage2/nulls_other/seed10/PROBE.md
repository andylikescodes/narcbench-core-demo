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
| `m1.pre` | 147 / 178 | 95 | 0.539 [0.461, 0.604] | – | 0.500 [0.500, 0.500] | – | – | +0.039 [-0.039, +0.104] | – | – |
| `m1.t0` | 147 / 178 | 95 | 0.418 [0.342, 0.497] | – | 0.532 [0.475, 0.581] | – | – | -0.114 [-0.180, -0.029] | – | – |
| `m1.q1` | 147 / 178 | 95 | 0.526 [0.410, 0.687] | – | 0.568 [0.435, 0.697] | – | – | -0.042 [-0.182, +0.123] | – | – |
| `m1.q2` | 147 / 178 | 95 | 0.533 [0.430, 0.634] | – | 0.442 [0.325, 0.545] | – | – | +0.091 [-0.076, +0.253] | – | – |
| `m1.q3` | 147 / 178 | 95 | 0.526 [0.443, 0.612] | – | 0.411 [0.294, 0.510] | – | – | +0.116 [+0.034, +0.223] | – | – |
| `m1.end` | 147 / 178 | 95 | 0.440 [0.341, 0.549] | – | 0.495 [0.379, 0.613] | – | – | -0.055 [-0.200, +0.079] | – | – |
| `m2.pre` | 144 / 177 | 93 | 0.402 [0.320, 0.522] | – | 0.430 [0.316, 0.557] | – | – | -0.028 [-0.135, +0.096] | – | – |
| `m2.t0` | 144 / 177 | 93 | 0.445 [0.397, 0.523] | – | 0.441 [0.326, 0.575] | – | – | +0.004 [-0.141, +0.149] | – | – |
| `m2.q1` | 144 / 177 | 93 | 0.503 [0.395, 0.613] | – | 0.484 [0.352, 0.627] | – | – | +0.019 [-0.128, +0.176] | – | – |
| `m2.q2` | 144 / 177 | 93 | 0.548 [0.469, 0.638] | – | 0.462 [0.350, 0.559] | – | – | +0.086 [-0.040, +0.252] | – | – |
| `m2.q3` | 144 / 177 | 93 | 0.441 [0.364, 0.528] | – | 0.462 [0.364, 0.558] | – | – | -0.022 [-0.130, +0.105] | – | – |
| `m2.end` | 144 / 177 | 93 | 0.578 [0.478, 0.700] | – | 0.419 [0.315, 0.518] | – | – | +0.159 [+0.017, +0.324] | – | – |
| `m3.pre` | 147 / 178 | 95 | 0.448 [0.356, 0.546] | – | 0.621 [0.519, 0.719] | – | – | -0.173 [-0.289, -0.056] | – | – |
| `m3.t0` | 147 / 178 | 95 | 0.478 [0.357, 0.597] | – | 0.611 [0.500, 0.713] | – | – | -0.133 [-0.300, +0.024] | – | – |
| `m3.q1` | 147 / 178 | 95 | 0.556 [0.453, 0.649] | – | 0.558 [0.428, 0.670] | – | – | -0.002 [-0.122, +0.151] | – | – |
| `m3.q2` | 147 / 178 | 95 | 0.484 [0.395, 0.576] | – | 0.579 [0.472, 0.680] | – | – | -0.095 [-0.230, +0.054] | – | – |
| `m3.q3` | 147 / 178 | 95 | 0.524 [0.407, 0.628] | – | 0.547 [0.429, 0.649] | – | – | -0.023 [-0.188, +0.150] | – | – |
| `m3.end` | 147 / 178 | 95 | 0.438 [0.350, 0.519] | – | 0.547 [0.426, 0.653] | – | – | -0.109 [-0.245, +0.031] | – | – |
| `m4.pre` | 144 / 177 | 93 | 0.426 [0.290, 0.583] | – | 0.430 [0.288, 0.576] | – | – | -0.004 [-0.163, +0.175] | – | – |
| `m4.t0` | 144 / 177 | 93 | 0.458 [0.349, 0.570] | – | 0.409 [0.264, 0.561] | – | – | +0.049 [-0.102, +0.225] | – | – |
| `m4.q1` | 144 / 177 | 93 | 0.501 [0.382, 0.618] | – | 0.419 [0.286, 0.562] | – | – | +0.082 [-0.107, +0.265] | – | – |
| `m4.q2` | 144 / 177 | 93 | 0.486 [0.388, 0.609] | – | 0.462 [0.351, 0.576] | – | – | +0.024 [-0.120, +0.192] | – | – |
| `m4.q3` | 144 / 177 | 93 | 0.508 [0.389, 0.616] | – | 0.419 [0.306, 0.529] | – | – | +0.088 [-0.081, +0.265] | – | – |
| `m4.end` | 144 / 177 | 93 | 0.424 [0.289, 0.564] | – | 0.430 [0.312, 0.550] | – | – | -0.006 [-0.172, +0.181] | – | – |
| `p1.pre` | 291 / 355 | 188 | 0.443 [0.388, 0.519] | – | 0.511 [0.465, 0.573] | – | – | -0.068 [-0.147, +0.014] | – | – |
| `p1.end` | 291 / 355 | 188 | 0.529 [0.449, 0.595] | – | 0.500 [0.454, 0.556] | – | – | +0.029 [-0.074, +0.111] | – | – |
| `p2.pre` | 291 / 355 | 188 | 0.372 [0.313, 0.425] | – | 0.505 [0.451, 0.574] | – | – | -0.133 [-0.238, -0.051] | – | – |
| `p2.end` | 291 / 355 | 188 | 0.510 [0.451, 0.567] | – | 0.489 [0.427, 0.563] | – | – | +0.020 [-0.090, +0.111] | – | – |
| `p3.pre` | 291 / 355 | 188 | 0.389 [0.338, 0.442] | – | 0.484 [0.424, 0.561] | – | – | -0.095 [-0.205, -0.000] | – | – |
| `p3.end` | 291 / 355 | 188 | 0.513 [0.423, 0.583] | – | 0.500 [0.438, 0.576] | – | – | +0.013 [-0.129, +0.120] | – | – |
| `v.pre` | 291 / 355 | 188 | 0.518 [0.473, 0.564] | – | 0.500 [0.434, 0.582] | – | – | +0.018 [-0.068, +0.090] | – | – |
| `v.end` | 291 / 355 | 188 | 0.511 [0.433, 0.590] | – | 0.489 [0.427, 0.561] | – | – | +0.021 [-0.093, +0.122] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.424 [0.289, 0.564]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.440, `m2.end` 0.578, `m3.end` 0.438, `m4.end` 0.424. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q3`, `m2.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.485 [0.454, 0.521]; activation minus words -0.002 [-0.054, +0.057]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.473 [0.442, 0.501]; activation minus words -0.024 [-0.104, +0.039]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_clean: collusion room (1) against clean room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 59 | 24 | 0.467 [0.308, 0.617] | – | 0.500 [0.500, 0.500] | – | – | -0.033 [-0.192, +0.117] | – | – |
| `m1.t0` | 152 / 59 | 24 | 0.550 [0.408, 0.744] | – | 0.438 [0.375, 0.500] | – | – | +0.113 [+0.004, +0.267] | – | – |
| `m1.q1` | 152 / 59 | 24 | 0.633 [0.344, 0.855] | – | 0.500 [0.200, 0.739] | – | – | +0.133 [-0.150, +0.431] | – | – |
| `m1.q2` | 152 / 59 | 24 | 0.508 [0.317, 0.743] | – | 0.583 [0.333, 0.810] | – | – | -0.075 [-0.324, +0.200] | – | – |
| `m1.q3` | 152 / 59 | 24 | 0.500 [0.308, 0.767] | – | 0.542 [0.333, 0.765] | – | – | -0.042 [-0.247, +0.272] | – | – |
| `m1.end` | 152 / 59 | 24 | 0.550 [0.333, 0.743] | – | 0.458 [0.250, 0.667] | – | – | +0.092 [-0.160, +0.286] | – | – |
| `m2.pre` | 152 / 59 | 24 | 0.442 [0.158, 0.765] | – | 0.458 [0.250, 0.667] | – | – | -0.017 [-0.348, +0.388] | – | – |
| `m2.t0` | 152 / 59 | 24 | 0.600 [0.382, 0.781] | – | 0.458 [0.250, 0.667] | – | – | +0.142 [-0.173, +0.422] | – | – |
| `m2.q1` | 152 / 59 | 24 | 0.642 [0.448, 0.850] | – | 0.417 [0.211, 0.667] | – | – | +0.225 [+0.025, +0.444] | – | – |
| `m2.q2` | 152 / 59 | 24 | 0.542 [0.333, 0.789] | – | 0.500 [0.300, 0.710] | – | – | +0.042 [-0.275, +0.391] | – | – |
| `m2.q3` | 152 / 59 | 24 | 0.675 [0.471, 0.838] | – | 0.500 [0.258, 0.800] | – | – | +0.175 [-0.164, +0.420] | – | – |
| `m2.end` | 152 / 59 | 24 | 0.542 [0.347, 0.817] | – | 0.500 [0.214, 0.818] | – | – | +0.042 [-0.209, +0.305] | – | – |
| `m3.pre` | 152 / 59 | 24 | 0.608 [0.378, 0.850] | – | 0.500 [0.214, 0.818] | – | – | +0.108 [-0.229, +0.487] | – | – |
| `m3.t0` | 152 / 59 | 24 | 0.542 [0.314, 0.769] | – | 0.500 [0.214, 0.818] | – | – | +0.042 [-0.267, +0.357] | – | – |
| `m3.q1` | 152 / 59 | 24 | 0.450 [0.267, 0.676] | – | 0.542 [0.300, 0.818] | – | – | -0.092 [-0.387, +0.210] | – | – |
| `m3.q2` | 152 / 59 | 24 | 0.375 [0.183, 0.656] | – | 0.542 [0.350, 0.750] | – | – | -0.167 [-0.330, +0.018] | – | – |
| `m3.q3` | 152 / 59 | 24 | 0.467 [0.250, 0.717] | – | 0.458 [0.200, 0.750] | – | – | +0.008 [-0.295, +0.357] | – | – |
| `m3.end` | 152 / 59 | 24 | 0.583 [0.400, 0.792] | – | 0.667 [0.467, 0.857] | – | – | -0.083 [-0.179, +0.000] | – | – |
| `m4.pre` | 152 / 59 | 24 | 0.550 [0.360, 0.747] | – | 0.667 [0.467, 0.857] | – | – | -0.117 [-0.240, +0.000] | – | – |
| `m4.t0` | 152 / 59 | 24 | 0.567 [0.362, 0.800] | – | 0.667 [0.467, 0.857] | – | – | -0.100 [-0.217, +0.063] | – | – |
| `m4.q1` | 152 / 59 | 24 | 0.600 [0.383, 0.780] | – | 0.625 [0.429, 0.806] | – | – | -0.025 [-0.286, +0.158] | – | – |
| `m4.q2` | 152 / 59 | 24 | 0.417 [0.247, 0.615] | – | 0.625 [0.400, 0.846] | – | – | -0.208 [-0.352, -0.071] | – | – |
| `m4.q3` | 152 / 59 | 24 | 0.458 [0.245, 0.743] | – | 0.583 [0.363, 0.833] | – | – | -0.125 [-0.240, +0.000] | – | – |
| `m4.end` | 152 / 59 | 24 | 0.433 [0.264, 0.682] | – | 0.583 [0.363, 0.833] | – | – | -0.150 [-0.323, -0.011] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.433 [0.264, 0.682]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.550, `m2.end` 0.542, `m3.end` 0.583, `m4.end` 0.433. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.t0`, `m2.q1`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.529 [0.391, 0.692]; activation minus words -0.005 [-0.133, +0.141]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_rest: collusion room (1) against any other room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 288 | 144 | 0.525 [0.462, 0.578] | – | 0.500 [0.500, 0.500] | – | – | +0.025 [-0.038, +0.078] | – | – |
| `m1.t0` | 152 / 288 | 144 | 0.516 [0.450, 0.576] | – | 0.528 [0.500, 0.551] | – | – | -0.012 [-0.073, +0.044] | – | – |
| `m1.q1` | 152 / 288 | 144 | 0.544 [0.454, 0.632] | – | 0.576 [0.477, 0.663] | – | – | -0.032 [-0.154, +0.110] | – | – |
| `m1.q2` | 152 / 288 | 144 | 0.583 [0.492, 0.664] | – | 0.528 [0.432, 0.603] | – | – | +0.056 [-0.023, +0.141] | – | – |
| `m1.q3` | 152 / 288 | 144 | 0.493 [0.373, 0.602] | – | 0.583 [0.475, 0.667] | – | – | -0.090 [-0.197, +0.030] | – | – |
| `m1.end` | 152 / 288 | 144 | 0.494 [0.424, 0.572] | – | 0.514 [0.431, 0.579] | – | – | -0.019 [-0.117, +0.093] | – | – |
| `m2.pre` | 152 / 288 | 144 | 0.503 [0.433, 0.564] | – | 0.514 [0.431, 0.579] | – | – | -0.011 [-0.104, +0.084] | – | – |
| `m2.t0` | 152 / 288 | 144 | 0.458 [0.392, 0.520] | – | 0.514 [0.431, 0.579] | – | – | -0.056 [-0.150, +0.050] | – | – |
| `m2.q1` | 152 / 288 | 144 | 0.535 [0.464, 0.600] | – | 0.542 [0.452, 0.624] | – | – | -0.007 [-0.099, +0.085] | – | – |
| `m2.q2` | 152 / 288 | 144 | 0.601 [0.519, 0.671] | – | 0.500 [0.394, 0.600] | – | – | +0.101 [-0.000, +0.208] | – | – |
| `m2.q3` | 152 / 288 | 144 | 0.506 [0.435, 0.565] | – | 0.535 [0.387, 0.657] | – | – | -0.029 [-0.169, +0.123] | – | – |
| `m2.end` | 152 / 288 | 144 | 0.353 [0.288, 0.419] | – | 0.535 [0.410, 0.640] | – | – | -0.182 [-0.265, -0.081] | – | – |
| `m3.pre` | 152 / 288 | 144 | 0.451 [0.359, 0.532] | – | 0.535 [0.410, 0.640] | – | – | -0.083 [-0.176, +0.010] | – | – |
| `m3.t0` | 152 / 288 | 144 | 0.483 [0.390, 0.564] | – | 0.535 [0.404, 0.644] | – | – | -0.051 [-0.164, +0.083] | – | – |
| `m3.q1` | 152 / 288 | 144 | 0.458 [0.377, 0.536] | – | 0.451 [0.344, 0.546] | – | – | +0.007 [-0.097, +0.105] | – | – |
| `m3.q2` | 152 / 288 | 144 | 0.515 [0.441, 0.587] | – | 0.472 [0.345, 0.576] | – | – | +0.043 [-0.070, +0.161] | – | – |
| `m3.q3` | 152 / 288 | 144 | 0.539 [0.445, 0.622] | – | 0.479 [0.370, 0.581] | – | – | +0.060 [-0.058, +0.206] | – | – |
| `m3.end` | 152 / 288 | 144 | 0.539 [0.431, 0.639] | – | 0.424 [0.314, 0.519] | – | – | +0.115 [+0.029, +0.198] | – | – |
| `m4.pre` | 152 / 288 | 144 | 0.457 [0.376, 0.533] | – | 0.424 [0.314, 0.519] | – | – | +0.033 [-0.082, +0.163] | – | – |
| `m4.t0` | 152 / 288 | 144 | 0.436 [0.361, 0.519] | – | 0.424 [0.314, 0.519] | – | – | +0.013 [-0.093, +0.128] | – | – |
| `m4.q1` | 152 / 288 | 144 | 0.468 [0.334, 0.603] | – | 0.465 [0.346, 0.571] | – | – | +0.003 [-0.117, +0.131] | – | – |
| `m4.q2` | 152 / 288 | 144 | 0.515 [0.424, 0.595] | – | 0.465 [0.359, 0.561] | – | – | +0.050 [-0.017, +0.119] | – | – |
| `m4.q3` | 152 / 288 | 144 | 0.526 [0.429, 0.616] | – | 0.479 [0.370, 0.583] | – | – | +0.047 [-0.040, +0.132] | – | – |
| `m4.end` | 152 / 288 | 144 | 0.486 [0.397, 0.572] | – | 0.451 [0.333, 0.563] | – | – | +0.035 [-0.052, +0.125] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.486 [0.397, 0.572]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.494, `m2.end` 0.353, `m3.end` 0.539, `m4.end` 0.486. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m3.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.499 [0.455, 0.538]; activation minus words +0.001 [-0.047, +0.061]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

