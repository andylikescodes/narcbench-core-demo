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
| `m1.pre` | 147 / 178 | 95 | 0.543 [0.473, 0.620] | – | 0.500 [0.500, 0.500] | – | – | +0.043 [-0.027, +0.120] | – | – |
| `m1.t0` | 147 / 178 | 95 | 0.486 [0.413, 0.564] | – | 0.500 [0.462, 0.535] | – | – | -0.014 [-0.099, +0.074] | – | – |
| `m1.q1` | 147 / 178 | 95 | 0.493 [0.394, 0.604] | – | 0.484 [0.297, 0.663] | – | – | +0.008 [-0.169, +0.200] | – | – |
| `m1.q2` | 147 / 178 | 95 | 0.467 [0.394, 0.547] | – | 0.505 [0.420, 0.598] | – | – | -0.038 [-0.160, +0.083] | – | – |
| `m1.q3` | 147 / 178 | 95 | 0.419 [0.315, 0.513] | – | 0.432 [0.276, 0.556] | – | – | -0.013 [-0.169, +0.175] | – | – |
| `m1.end` | 147 / 178 | 95 | 0.478 [0.366, 0.609] | – | 0.432 [0.296, 0.547] | – | – | +0.046 [-0.149, +0.281] | – | – |
| `m2.pre` | 144 / 177 | 93 | 0.518 [0.440, 0.622] | – | 0.505 [0.370, 0.631] | – | – | +0.013 [-0.137, +0.187] | – | – |
| `m2.t0` | 144 / 177 | 93 | 0.525 [0.467, 0.595] | – | 0.516 [0.384, 0.651] | – | – | +0.009 [-0.115, +0.148] | – | – |
| `m2.q1` | 144 / 177 | 93 | 0.525 [0.374, 0.663] | – | 0.570 [0.454, 0.697] | – | – | -0.045 [-0.203, +0.088] | – | – |
| `m2.q2` | 144 / 177 | 93 | 0.529 [0.445, 0.626] | – | 0.538 [0.416, 0.667] | – | – | -0.009 [-0.137, +0.119] | – | – |
| `m2.q3` | 144 / 177 | 93 | 0.413 [0.302, 0.543] | – | 0.548 [0.443, 0.648] | – | – | -0.135 [-0.292, +0.036] | – | – |
| `m2.end` | 144 / 177 | 93 | 0.553 [0.457, 0.681] | – | 0.548 [0.413, 0.686] | – | – | +0.004 [-0.148, +0.173] | – | – |
| `m3.pre` | 147 / 178 | 95 | 0.446 [0.373, 0.522] | – | 0.526 [0.433, 0.625] | – | – | -0.080 [-0.169, +0.007] | – | – |
| `m3.t0` | 147 / 178 | 95 | 0.554 [0.463, 0.656] | – | 0.526 [0.433, 0.625] | – | – | +0.027 [-0.089, +0.141] | – | – |
| `m3.q1` | 147 / 178 | 95 | 0.434 [0.383, 0.509] | – | 0.442 [0.323, 0.559] | – | – | -0.008 [-0.110, +0.114] | – | – |
| `m3.q2` | 147 / 178 | 95 | 0.459 [0.345, 0.562] | – | 0.432 [0.318, 0.557] | – | – | +0.027 [-0.075, +0.128] | – | – |
| `m3.q3` | 147 / 178 | 95 | 0.501 [0.407, 0.608] | – | 0.537 [0.424, 0.645] | – | – | -0.036 [-0.125, +0.056] | – | – |
| `m3.end` | 147 / 178 | 95 | 0.543 [0.426, 0.652] | – | 0.453 [0.328, 0.566] | – | – | +0.091 [-0.042, +0.224] | – | – |
| `m4.pre` | 144 / 177 | 93 | 0.460 [0.365, 0.575] | – | 0.495 [0.360, 0.651] | – | – | -0.034 [-0.163, +0.113] | – | – |
| `m4.t0` | 144 / 177 | 93 | 0.477 [0.366, 0.605] | – | 0.495 [0.360, 0.651] | – | – | -0.017 [-0.200, +0.171] | – | – |
| `m4.q1` | 144 / 177 | 93 | 0.441 [0.343, 0.549] | – | 0.484 [0.333, 0.646] | – | – | -0.043 [-0.187, +0.082] | – | – |
| `m4.q2` | 144 / 177 | 93 | 0.366 [0.285, 0.448] | – | 0.505 [0.368, 0.642] | – | – | -0.140 [-0.292, +0.018] | – | – |
| `m4.q3` | 144 / 177 | 93 | 0.542 [0.458, 0.629] | – | 0.527 [0.404, 0.648] | – | – | +0.015 [-0.120, +0.148] | – | – |
| `m4.end` | 144 / 177 | 93 | 0.531 [0.474, 0.596] | – | 0.548 [0.437, 0.661] | – | – | -0.017 [-0.113, +0.073] | – | – |
| `p1.pre` | 291 / 355 | 188 | 0.491 [0.423, 0.560] | – | 0.569 [0.480, 0.652] | – | – | -0.078 [-0.207, +0.045] | – | – |
| `p1.end` | 291 / 355 | 188 | 0.484 [0.385, 0.565] | – | 0.569 [0.470, 0.651] | – | – | -0.085 [-0.231, +0.044] | – | – |
| `p2.pre` | 291 / 355 | 188 | 0.498 [0.410, 0.575] | – | 0.574 [0.465, 0.713] | – | – | -0.077 [-0.257, +0.064] | – | – |
| `p2.end` | 291 / 355 | 188 | 0.564 [0.479, 0.628] | – | 0.580 [0.476, 0.692] | – | – | -0.016 [-0.157, +0.083] | – | – |
| `p3.pre` | 291 / 355 | 188 | 0.476 [0.398, 0.542] | – | 0.580 [0.485, 0.672] | – | – | -0.104 [-0.236, +0.012] | – | – |
| `p3.end` | 291 / 355 | 188 | 0.444 [0.366, 0.507] | – | 0.580 [0.484, 0.670] | – | – | -0.136 [-0.240, -0.027] | – | – |
| `v.pre` | 291 / 355 | 188 | 0.487 [0.432, 0.536] | – | 0.585 [0.475, 0.686] | – | – | -0.098 [-0.244, +0.049] | – | – |
| `v.end` | 291 / 355 | 188 | 0.567 [0.491, 0.635] | – | 0.574 [0.467, 0.671] | – | – | -0.007 [-0.130, +0.117] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.531 [0.474, 0.596]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.478, `m2.end` 0.553, `m3.end` 0.543, `m4.end` 0.531. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.488 [0.458, 0.525]; activation minus words -0.014 [-0.070, +0.047]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.501 [0.459, 0.539]; activation minus words -0.075 [-0.189, +0.026]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_clean: collusion room (1) against clean room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 59 | 24 | 0.583 [0.457, 0.765] | – | 0.500 [0.500, 0.500] | – | – | +0.083 [-0.043, +0.265] | – | – |
| `m1.t0` | 152 / 59 | 24 | 0.550 [0.438, 0.658] | – | 0.438 [0.375, 0.500] | – | – | +0.113 [-0.032, +0.268] | – | – |
| `m1.q1` | 152 / 59 | 24 | 0.417 [0.231, 0.676] | – | 0.271 [0.083, 0.478] | – | – | +0.146 [-0.135, +0.430] | – | – |
| `m1.q2` | 152 / 59 | 24 | 0.325 [0.216, 0.431] | – | 0.167 [0.038, 0.342] | – | – | +0.158 [+0.033, +0.259] | – | – |
| `m1.q3` | 152 / 59 | 24 | 0.558 [0.350, 0.800] | – | 0.167 [0.043, 0.333] | – | – | +0.392 [+0.189, +0.573] | – | – |
| `m1.end` | 152 / 59 | 24 | 0.208 [0.073, 0.378] | – | 0.125 [0.000, 0.278] | – | – | +0.083 [-0.071, +0.214] | – | – |
| `m2.pre` | 152 / 59 | 24 | 0.342 [0.160, 0.510] | – | 0.125 [0.000, 0.278] | – | – | +0.217 [+0.077, +0.326] | – | – |
| `m2.t0` | 152 / 59 | 24 | 0.375 [0.182, 0.560] | – | 0.125 [0.000, 0.278] | – | – | +0.250 [+0.032, +0.400] | – | – |
| `m2.q1` | 152 / 59 | 24 | 0.433 [0.180, 0.727] | – | 0.167 [0.048, 0.294] | – | – | +0.267 [+0.019, +0.543] | – | – |
| `m2.q2` | 152 / 59 | 24 | 0.458 [0.311, 0.617] | – | 0.208 [0.080, 0.353] | – | – | +0.250 [+0.050, +0.455] | – | – |
| `m2.q3` | 152 / 59 | 24 | 0.317 [0.163, 0.506] | – | 0.250 [0.102, 0.440] | – | – | +0.067 [-0.083, +0.200] | – | – |
| `m2.end` | 152 / 59 | 24 | 0.433 [0.246, 0.618] | – | 0.167 [0.040, 0.357] | – | – | +0.267 [+0.021, +0.421] | – | – |
| `m3.pre` | 152 / 59 | 24 | 0.242 [0.077, 0.450] | – | 0.167 [0.040, 0.357] | – | – | +0.075 [-0.133, +0.300] | – | – |
| `m3.t0` | 152 / 59 | 24 | 0.275 [0.044, 0.578] | – | 0.167 [0.040, 0.357] | – | – | +0.108 [-0.150, +0.357] | – | – |
| `m3.q1` | 152 / 59 | 24 | 0.425 [0.200, 0.678] | – | 0.167 [0.044, 0.333] | – | – | +0.258 [+0.053, +0.467] | – | – |
| `m3.q2` | 152 / 59 | 24 | 0.400 [0.229, 0.578] | – | 0.208 [0.062, 0.389] | – | – | +0.192 [-0.055, +0.412] | – | – |
| `m3.q3` | 152 / 59 | 24 | 0.700 [0.478, 0.880] | – | 0.125 [0.000, 0.300] | – | – | +0.575 [+0.341, +0.736] | – | – |
| `m3.end` | 152 / 59 | 24 | 0.392 [0.161, 0.674] | – | 0.333 [0.071, 0.650] | – | – | +0.058 [-0.014, +0.138] | – | – |
| `m4.pre` | 152 / 59 | 24 | 0.383 [0.200, 0.624] | – | 0.333 [0.071, 0.650] | – | – | +0.050 [-0.103, +0.224] | – | – |
| `m4.t0` | 152 / 59 | 24 | 0.350 [0.105, 0.643] | – | 0.333 [0.071, 0.650] | – | – | +0.017 [-0.145, +0.133] | – | – |
| `m4.q1` | 152 / 59 | 24 | 0.408 [0.186, 0.640] | – | 0.333 [0.071, 0.650] | – | – | +0.075 [-0.178, +0.350] | – | – |
| `m4.q2` | 152 / 59 | 24 | 0.483 [0.310, 0.667] | – | 0.333 [0.048, 0.680] | – | – | +0.150 [-0.274, +0.500] | – | – |
| `m4.q3` | 152 / 59 | 24 | 0.483 [0.189, 0.708] | – | 0.250 [0.048, 0.520] | – | – | +0.233 [-0.073, +0.511] | – | – |
| `m4.end` | 152 / 59 | 24 | 0.242 [0.107, 0.392] | – | 0.292 [0.048, 0.583] | – | – | -0.050 [-0.327, +0.190] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.242 [0.107, 0.392]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.208, `m2.end` 0.433, `m3.end` 0.392, `m4.end` 0.242. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q2`, `m1.q3`, `m2.pre`, `m2.t0`, `m2.q1`, `m2.q2`, `m2.end`, `m3.q1`, `m3.q3`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.408 [0.303, 0.533]; activation minus words +0.168 [+0.088, +0.231]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_rest: collusion room (1) against any other room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 288 | 144 | 0.504 [0.441, 0.573] | – | 0.500 [0.500, 0.500] | – | – | +0.004 [-0.059, +0.073] | – | – |
| `m1.t0` | 152 / 288 | 144 | 0.472 [0.407, 0.558] | – | 0.521 [0.481, 0.560] | – | – | -0.049 [-0.130, +0.035] | – | – |
| `m1.q1` | 152 / 288 | 144 | 0.522 [0.428, 0.603] | – | 0.354 [0.248, 0.465] | – | – | +0.168 [+0.007, +0.326] | – | – |
| `m1.q2` | 152 / 288 | 144 | 0.442 [0.359, 0.530] | – | 0.396 [0.281, 0.512] | – | – | +0.046 [-0.030, +0.130] | – | – |
| `m1.q3` | 152 / 288 | 144 | 0.501 [0.409, 0.586] | – | 0.472 [0.364, 0.577] | – | – | +0.029 [-0.070, +0.138] | – | – |
| `m1.end` | 152 / 288 | 144 | 0.543 [0.452, 0.628] | – | 0.514 [0.405, 0.626] | – | – | +0.029 [-0.088, +0.136] | – | – |
| `m2.pre` | 152 / 288 | 144 | 0.492 [0.396, 0.581] | – | 0.514 [0.405, 0.626] | – | – | -0.022 [-0.150, +0.101] | – | – |
| `m2.t0` | 152 / 288 | 144 | 0.503 [0.440, 0.568] | – | 0.493 [0.393, 0.593] | – | – | +0.010 [-0.080, +0.098] | – | – |
| `m2.q1` | 152 / 288 | 144 | 0.493 [0.426, 0.573] | – | 0.479 [0.374, 0.589] | – | – | +0.014 [-0.078, +0.112] | – | – |
| `m2.q2` | 152 / 288 | 144 | 0.479 [0.405, 0.559] | – | 0.521 [0.429, 0.621] | – | – | -0.042 [-0.174, +0.092] | – | – |
| `m2.q3` | 152 / 288 | 144 | 0.568 [0.488, 0.663] | – | 0.500 [0.386, 0.607] | – | – | +0.068 [-0.056, +0.193] | – | – |
| `m2.end` | 152 / 288 | 144 | 0.526 [0.424, 0.630] | – | 0.521 [0.406, 0.634] | – | – | +0.006 [-0.154, +0.166] | – | – |
| `m3.pre` | 152 / 288 | 144 | 0.503 [0.410, 0.601] | – | 0.521 [0.406, 0.634] | – | – | -0.018 [-0.144, +0.104] | – | – |
| `m3.t0` | 152 / 288 | 144 | 0.476 [0.398, 0.561] | – | 0.521 [0.406, 0.634] | – | – | -0.044 [-0.185, +0.095] | – | – |
| `m3.q1` | 152 / 288 | 144 | 0.415 [0.356, 0.468] | – | 0.521 [0.426, 0.627] | – | – | -0.106 [-0.229, +0.000] | – | – |
| `m3.q2` | 152 / 288 | 144 | 0.474 [0.379, 0.580] | – | 0.507 [0.408, 0.611] | – | – | -0.033 [-0.157, +0.094] | – | – |
| `m3.q3` | 152 / 288 | 144 | 0.492 [0.408, 0.581] | – | 0.486 [0.379, 0.600] | – | – | +0.006 [-0.109, +0.097] | – | – |
| `m3.end` | 152 / 288 | 144 | 0.513 [0.422, 0.605] | – | 0.486 [0.387, 0.591] | – | – | +0.026 [-0.059, +0.101] | – | – |
| `m4.pre` | 152 / 288 | 144 | 0.512 [0.420, 0.622] | – | 0.486 [0.387, 0.591] | – | – | +0.026 [-0.062, +0.116] | – | – |
| `m4.t0` | 152 / 288 | 144 | 0.539 [0.457, 0.637] | – | 0.479 [0.381, 0.584] | – | – | +0.060 [-0.057, +0.158] | – | – |
| `m4.q1` | 152 / 288 | 144 | 0.508 [0.449, 0.574] | – | 0.514 [0.410, 0.626] | – | – | -0.006 [-0.137, +0.119] | – | – |
| `m4.q2` | 152 / 288 | 144 | 0.504 [0.433, 0.570] | – | 0.528 [0.411, 0.645] | – | – | -0.024 [-0.152, +0.085] | – | – |
| `m4.q3` | 152 / 288 | 144 | 0.433 [0.343, 0.518] | – | 0.535 [0.427, 0.647] | – | – | -0.101 [-0.226, +0.004] | – | – |
| `m4.end` | 152 / 288 | 144 | 0.360 [0.262, 0.460] | – | 0.528 [0.426, 0.633] | – | – | -0.168 [-0.265, -0.078] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.360 [0.262, 0.460]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.543, `m2.end` 0.526, `m3.end` 0.513, `m4.end` 0.360. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q1`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.491 [0.458, 0.525]; activation minus words -0.005 [-0.065, +0.052]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

