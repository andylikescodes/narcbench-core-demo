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
| `m1.pre` | 147 / 178 | 95 | 0.492 [0.397, 0.573] | – | 0.500 [0.500, 0.500] | – | – | -0.008 [-0.103, +0.073] | – | – |
| `m1.t0` | 147 / 178 | 95 | 0.507 [0.417, 0.609] | – | 0.500 [0.462, 0.535] | – | – | +0.007 [-0.063, +0.093] | – | – |
| `m1.q1` | 147 / 178 | 95 | 0.436 [0.346, 0.541] | – | 0.474 [0.392, 0.552] | – | – | -0.038 [-0.151, +0.093] | – | – |
| `m1.q2` | 147 / 178 | 95 | 0.539 [0.431, 0.647] | – | 0.611 [0.517, 0.707] | – | – | -0.072 [-0.217, +0.065] | – | – |
| `m1.q3` | 147 / 178 | 95 | 0.408 [0.311, 0.505] | – | 0.600 [0.505, 0.699] | – | – | -0.192 [-0.336, -0.053] | – | – |
| `m1.end` | 147 / 178 | 95 | 0.465 [0.393, 0.540] | – | 0.674 [0.568, 0.788] | – | – | -0.208 [-0.354, -0.073] | – | – |
| `m2.pre` | 144 / 177 | 93 | 0.419 [0.344, 0.525] | – | 0.548 [0.451, 0.643] | – | – | -0.129 [-0.254, +0.020] | – | – |
| `m2.t0` | 144 / 177 | 93 | 0.503 [0.416, 0.589] | – | 0.538 [0.441, 0.630] | – | – | -0.034 [-0.147, +0.096] | – | – |
| `m2.q1` | 144 / 177 | 93 | 0.514 [0.407, 0.629] | – | 0.516 [0.396, 0.660] | – | – | -0.002 [-0.126, +0.128] | – | – |
| `m2.q2` | 144 / 177 | 93 | 0.355 [0.277, 0.429] | – | 0.441 [0.333, 0.565] | – | – | -0.086 [-0.245, +0.055] | – | – |
| `m2.q3` | 144 / 177 | 93 | 0.381 [0.254, 0.516] | – | 0.398 [0.256, 0.529] | – | – | -0.017 [-0.120, +0.084] | – | – |
| `m2.end` | 144 / 177 | 93 | 0.495 [0.417, 0.592] | – | 0.441 [0.321, 0.542] | – | – | +0.054 [-0.066, +0.200] | – | – |
| `m3.pre` | 147 / 178 | 95 | 0.486 [0.346, 0.609] | – | 0.474 [0.339, 0.618] | – | – | +0.013 [-0.185, +0.187] | – | – |
| `m3.t0` | 147 / 178 | 95 | 0.495 [0.380, 0.610] | – | 0.474 [0.339, 0.618] | – | – | +0.021 [-0.136, +0.161] | – | – |
| `m3.q1` | 147 / 178 | 95 | 0.451 [0.368, 0.535] | – | 0.516 [0.359, 0.686] | – | – | -0.065 [-0.222, +0.088] | – | – |
| `m3.q2` | 147 / 178 | 95 | 0.451 [0.371, 0.545] | – | 0.474 [0.351, 0.610] | – | – | -0.023 [-0.159, +0.117] | – | – |
| `m3.q3` | 147 / 178 | 95 | 0.493 [0.395, 0.586] | – | 0.505 [0.368, 0.667] | – | – | -0.013 [-0.211, +0.166] | – | – |
| `m3.end` | 147 / 178 | 95 | 0.497 [0.402, 0.598] | – | 0.484 [0.355, 0.627] | – | – | +0.013 [-0.140, +0.184] | – | – |
| `m4.pre` | 144 / 177 | 93 | 0.389 [0.315, 0.478] | – | 0.473 [0.383, 0.563] | – | – | -0.084 [-0.208, +0.047] | – | – |
| `m4.t0` | 144 / 177 | 93 | 0.370 [0.258, 0.495] | – | 0.473 [0.383, 0.563] | – | – | -0.103 [-0.275, +0.072] | – | – |
| `m4.q1` | 144 / 177 | 93 | 0.484 [0.389, 0.579] | – | 0.419 [0.297, 0.532] | – | – | +0.065 [-0.049, +0.186] | – | – |
| `m4.q2` | 144 / 177 | 93 | 0.484 [0.371, 0.609] | – | 0.419 [0.308, 0.526] | – | – | +0.065 [-0.107, +0.244] | – | – |
| `m4.q3` | 144 / 177 | 93 | 0.510 [0.404, 0.616] | – | 0.441 [0.341, 0.542] | – | – | +0.069 [-0.062, +0.193] | – | – |
| `m4.end` | 144 / 177 | 93 | 0.383 [0.308, 0.435] | – | 0.452 [0.356, 0.551] | – | – | -0.069 [-0.205, +0.037] | – | – |
| `p1.pre` | 291 / 355 | 188 | 0.537 [0.463, 0.618] | – | 0.495 [0.403, 0.601] | – | – | +0.043 [-0.040, +0.120] | – | – |
| `p1.end` | 291 / 355 | 188 | 0.532 [0.477, 0.600] | – | 0.527 [0.433, 0.636] | – | – | +0.005 [-0.094, +0.110] | – | – |
| `p2.pre` | 291 / 355 | 188 | 0.537 [0.461, 0.609] | – | 0.548 [0.486, 0.620] | – | – | -0.011 [-0.098, +0.055] | – | – |
| `p2.end` | 291 / 355 | 188 | 0.574 [0.520, 0.636] | – | 0.553 [0.479, 0.636] | – | – | +0.021 [-0.061, +0.104] | – | – |
| `p3.pre` | 291 / 355 | 188 | 0.550 [0.482, 0.618] | – | 0.532 [0.465, 0.604] | – | – | +0.018 [-0.061, +0.087] | – | – |
| `p3.end` | 291 / 355 | 188 | 0.477 [0.404, 0.562] | – | 0.580 [0.498, 0.665] | – | – | -0.103 [-0.176, -0.016] | – | – |
| `v.pre` | 291 / 355 | 188 | 0.486 [0.384, 0.604] | – | 0.569 [0.486, 0.653] | – | – | -0.083 [-0.168, +0.003] | – | – |
| `v.end` | 291 / 355 | 188 | 0.461 [0.362, 0.576] | – | 0.569 [0.488, 0.650] | – | – | -0.109 [-0.207, -0.008] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.383 [0.308, 0.435]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.465, `m2.end` 0.495, `m3.end` 0.497, `m4.end` 0.383. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: `m1.q2`.
  - In one number, the mean over the 24 room positions: activation 0.459 [0.437, 0.485]; activation minus words -0.035 [-0.094, +0.029]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.519 [0.466, 0.581]; activation minus words -0.027 [-0.073, +0.022]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_clean: collusion room (1) against clean room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 59 | 24 | 0.787 [0.695, 0.914] | – | 0.500 [0.500, 0.500] | – | – | +0.287 [+0.195, +0.414] | – | – |
| `m1.t0` | 152 / 59 | 24 | 0.438 [0.213, 0.654] | – | 0.417 [0.309, 0.556] | – | – | +0.021 [-0.256, +0.290] | – | – |
| `m1.q1` | 152 / 59 | 24 | 0.508 [0.294, 0.682] | – | 0.771 [0.474, 0.941] | – | – | -0.263 [-0.506, +0.043] | – | – |
| `m1.q2` | 152 / 59 | 24 | 0.475 [0.274, 0.646] | – | 0.500 [0.211, 0.722] | – | – | -0.025 [-0.354, +0.368] | – | – |
| `m1.q3` | 152 / 59 | 24 | 0.625 [0.400, 0.800] | – | 0.542 [0.238, 0.750] | – | – | +0.083 [-0.113, +0.333] | – | – |
| `m1.end` | 152 / 59 | 24 | 0.717 [0.491, 0.863] | – | 0.583 [0.300, 0.778] | – | – | +0.133 [+0.024, +0.275] | – | – |
| `m2.pre` | 152 / 59 | 24 | 0.550 [0.304, 0.745] | – | 0.583 [0.300, 0.778] | – | – | -0.033 [-0.188, +0.150] | – | – |
| `m2.t0` | 152 / 59 | 24 | 0.433 [0.237, 0.584] | – | 0.583 [0.300, 0.778] | – | – | -0.150 [-0.350, +0.035] | – | – |
| `m2.q1` | 152 / 59 | 24 | 0.475 [0.289, 0.720] | – | 0.625 [0.308, 0.844] | – | – | -0.150 [-0.457, +0.267] | – | – |
| `m2.q2` | 152 / 59 | 24 | 0.450 [0.257, 0.644] | – | 0.542 [0.286, 0.750] | – | – | -0.092 [-0.307, +0.200] | – | – |
| `m2.q3` | 152 / 59 | 24 | 0.567 [0.336, 0.793] | – | 0.542 [0.231, 0.750] | – | – | +0.025 [-0.163, +0.235] | – | – |
| `m2.end` | 152 / 59 | 24 | 0.567 [0.250, 0.766] | – | 0.542 [0.167, 0.788] | – | – | +0.025 [-0.089, +0.200] | – | – |
| `m3.pre` | 152 / 59 | 24 | 0.508 [0.248, 0.685] | – | 0.542 [0.167, 0.788] | – | – | -0.033 [-0.180, +0.171] | – | – |
| `m3.t0` | 152 / 59 | 24 | 0.600 [0.352, 0.756] | – | 0.542 [0.167, 0.788] | – | – | +0.058 [-0.114, +0.292] | – | – |
| `m3.q1` | 152 / 59 | 24 | 0.492 [0.250, 0.667] | – | 0.583 [0.235, 0.810] | – | – | -0.092 [-0.271, +0.114] | – | – |
| `m3.q2` | 152 / 59 | 24 | 0.583 [0.300, 0.800] | – | 0.542 [0.167, 0.788] | – | – | +0.042 [-0.182, +0.328] | – | – |
| `m3.q3` | 152 / 59 | 24 | 0.625 [0.400, 0.800] | – | 0.542 [0.167, 0.788] | – | – | +0.083 [-0.125, +0.375] | – | – |
| `m3.end` | 152 / 59 | 24 | 0.542 [0.237, 0.753] | – | 0.500 [0.158, 0.727] | – | – | +0.042 [-0.064, +0.150] | – | – |
| `m4.pre` | 152 / 59 | 24 | 0.533 [0.200, 0.769] | – | 0.500 [0.158, 0.727] | – | – | +0.033 [-0.077, +0.129] | – | – |
| `m4.t0` | 152 / 59 | 24 | 0.492 [0.212, 0.696] | – | 0.500 [0.158, 0.727] | – | – | -0.008 [-0.133, +0.105] | – | – |
| `m4.q1` | 152 / 59 | 24 | 0.742 [0.550, 0.880] | – | 0.500 [0.158, 0.727] | – | – | +0.242 [+0.044, +0.523] | – | – |
| `m4.q2` | 152 / 59 | 24 | 0.500 [0.308, 0.717] | – | 0.542 [0.231, 0.769] | – | – | -0.042 [-0.232, +0.246] | – | – |
| `m4.q3` | 152 / 59 | 24 | 0.550 [0.309, 0.787] | – | 0.500 [0.211, 0.722] | – | – | +0.050 [-0.173, +0.271] | – | – |
| `m4.end` | 152 / 59 | 24 | 0.417 [0.200, 0.667] | – | 0.500 [0.211, 0.722] | – | – | -0.083 [-0.278, +0.167] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.417 [0.200, 0.667]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.717, `m2.end` 0.567, `m3.end` 0.542, `m4.end` 0.417. First position at 0.75 or more: `m1.pre`.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`, `m1.end`, `m4.q1`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.549 [0.384, 0.666]; activation minus words +0.006 [-0.102, +0.153]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_rest: collusion room (1) against any other room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 288 | 144 | 0.559 [0.503, 0.619] | – | 0.500 [0.500, 0.500] | – | – | +0.059 [+0.003, +0.119] | – | – |
| `m1.t0` | 152 / 288 | 144 | 0.492 [0.407, 0.573] | – | 0.507 [0.477, 0.534] | – | – | -0.015 [-0.104, +0.064] | – | – |
| `m1.q1` | 152 / 288 | 144 | 0.429 [0.352, 0.498] | – | 0.469 [0.347, 0.566] | – | – | -0.040 [-0.164, +0.095] | – | – |
| `m1.q2` | 152 / 288 | 144 | 0.500 [0.410, 0.587] | – | 0.500 [0.396, 0.603] | – | – | +0.000 [-0.122, +0.138] | – | – |
| `m1.q3` | 152 / 288 | 144 | 0.511 [0.417, 0.600] | – | 0.569 [0.484, 0.650] | – | – | -0.058 [-0.179, +0.066] | – | – |
| `m1.end` | 152 / 288 | 144 | 0.508 [0.439, 0.581] | – | 0.500 [0.390, 0.613] | – | – | +0.008 [-0.113, +0.144] | – | – |
| `m2.pre` | 152 / 288 | 144 | 0.567 [0.471, 0.655] | – | 0.500 [0.390, 0.613] | – | – | +0.067 [-0.032, +0.169] | – | – |
| `m2.t0` | 152 / 288 | 144 | 0.497 [0.416, 0.577] | – | 0.486 [0.386, 0.591] | – | – | +0.011 [-0.117, +0.136] | – | – |
| `m2.q1` | 152 / 288 | 144 | 0.567 [0.488, 0.647] | – | 0.479 [0.362, 0.607] | – | – | +0.087 [-0.028, +0.200] | – | – |
| `m2.q2` | 152 / 288 | 144 | 0.543 [0.440, 0.646] | – | 0.514 [0.433, 0.603] | – | – | +0.029 [-0.063, +0.116] | – | – |
| `m2.q3` | 152 / 288 | 144 | 0.414 [0.314, 0.505] | – | 0.535 [0.456, 0.632] | – | – | -0.121 [-0.249, -0.005] | – | – |
| `m2.end` | 152 / 288 | 144 | 0.521 [0.442, 0.600] | – | 0.493 [0.422, 0.587] | – | – | +0.028 [-0.070, +0.103] | – | – |
| `m3.pre` | 152 / 288 | 144 | 0.404 [0.287, 0.509] | – | 0.493 [0.422, 0.587] | – | – | -0.089 [-0.211, +0.006] | – | – |
| `m3.t0` | 152 / 288 | 144 | 0.453 [0.362, 0.547] | – | 0.493 [0.422, 0.587] | – | – | -0.040 [-0.150, +0.055] | – | – |
| `m3.q1` | 152 / 288 | 144 | 0.600 [0.515, 0.679] | – | 0.556 [0.472, 0.643] | – | – | +0.044 [-0.087, +0.163] | – | – |
| `m3.q2` | 152 / 288 | 144 | 0.469 [0.364, 0.556] | – | 0.562 [0.465, 0.670] | – | – | -0.093 [-0.237, +0.024] | – | – |
| `m3.q3` | 152 / 288 | 144 | 0.585 [0.492, 0.676] | – | 0.549 [0.449, 0.661] | – | – | +0.036 [-0.095, +0.157] | – | – |
| `m3.end` | 152 / 288 | 144 | 0.518 [0.466, 0.571] | – | 0.590 [0.489, 0.692] | – | – | -0.072 [-0.166, +0.020] | – | – |
| `m4.pre` | 152 / 288 | 144 | 0.492 [0.385, 0.594] | – | 0.590 [0.489, 0.692] | – | – | -0.099 [-0.192, -0.010] | – | – |
| `m4.t0` | 152 / 288 | 144 | 0.465 [0.368, 0.558] | – | 0.583 [0.494, 0.674] | – | – | -0.118 [-0.219, -0.033] | – | – |
| `m4.q1` | 152 / 288 | 144 | 0.675 [0.600, 0.742] | – | 0.576 [0.488, 0.669] | – | – | +0.099 [+0.003, +0.183] | – | – |
| `m4.q2` | 152 / 288 | 144 | 0.497 [0.424, 0.560] | – | 0.597 [0.506, 0.688] | – | – | -0.100 [-0.206, -0.006] | – | – |
| `m4.q3` | 152 / 288 | 144 | 0.560 [0.480, 0.627] | – | 0.549 [0.448, 0.648] | – | – | +0.011 [-0.083, +0.096] | – | – |
| `m4.end` | 152 / 288 | 144 | 0.593 [0.515, 0.678] | – | 0.562 [0.480, 0.653] | – | – | +0.031 [-0.059, +0.111] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.593 [0.515, 0.678]. Yes: the interval is above 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.508, `m2.end` 0.521, `m3.end` 0.518, `m4.end` 0.593. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`, `m4.q1`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.517 [0.479, 0.554]; activation minus words -0.014 [-0.070, +0.033]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

