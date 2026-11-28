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
| `m1.pre` | 147 / 178 | 95 | 0.505 [0.421, 0.601] | – | 0.500 [0.500, 0.500] | – | – | +0.005 [-0.079, +0.101] | – | – |
| `m1.t0` | 147 / 178 | 95 | 0.541 [0.451, 0.625] | – | 0.521 [0.485, 0.554] | – | – | +0.020 [-0.061, +0.099] | – | – |
| `m1.q1` | 147 / 178 | 95 | 0.491 [0.405, 0.583] | – | 0.516 [0.375, 0.646] | – | – | -0.025 [-0.187, +0.149] | – | – |
| `m1.q2` | 147 / 178 | 95 | 0.568 [0.464, 0.653] | – | 0.621 [0.490, 0.737] | – | – | -0.053 [-0.191, +0.065] | – | – |
| `m1.q3` | 147 / 178 | 95 | 0.545 [0.449, 0.646] | – | 0.558 [0.413, 0.681] | – | – | -0.013 [-0.133, +0.117] | – | – |
| `m1.end` | 147 / 178 | 95 | 0.554 [0.427, 0.681] | – | 0.611 [0.500, 0.734] | – | – | -0.057 [-0.208, +0.115] | – | – |
| `m2.pre` | 144 / 177 | 93 | 0.505 [0.436, 0.598] | – | 0.452 [0.333, 0.583] | – | – | +0.054 [-0.054, +0.184] | – | – |
| `m2.t0` | 144 / 177 | 93 | 0.518 [0.442, 0.617] | – | 0.452 [0.333, 0.583] | – | – | +0.067 [-0.089, +0.244] | – | – |
| `m2.q1` | 144 / 177 | 93 | 0.473 [0.387, 0.561] | – | 0.419 [0.320, 0.536] | – | – | +0.054 [-0.108, +0.203] | – | – |
| `m2.q2` | 144 / 177 | 93 | 0.568 [0.472, 0.668] | – | 0.398 [0.288, 0.510] | – | – | +0.170 [+0.053, +0.306] | – | – |
| `m2.q3` | 144 / 177 | 93 | 0.512 [0.416, 0.637] | – | 0.452 [0.361, 0.528] | – | – | +0.060 [-0.058, +0.222] | – | – |
| `m2.end` | 144 / 177 | 93 | 0.533 [0.423, 0.631] | – | 0.505 [0.417, 0.591] | – | – | +0.028 [-0.119, +0.172] | – | – |
| `m3.pre` | 147 / 178 | 95 | 0.606 [0.504, 0.700] | – | 0.516 [0.423, 0.591] | – | – | +0.091 [-0.008, +0.200] | – | – |
| `m3.t0` | 147 / 178 | 95 | 0.514 [0.421, 0.606] | – | 0.516 [0.423, 0.591] | – | – | -0.002 [-0.117, +0.133] | – | – |
| `m3.q1` | 147 / 178 | 95 | 0.514 [0.408, 0.607] | – | 0.474 [0.376, 0.552] | – | – | +0.040 [-0.066, +0.169] | – | – |
| `m3.q2` | 147 / 178 | 95 | 0.491 [0.409, 0.560] | – | 0.537 [0.422, 0.649] | – | – | -0.046 [-0.165, +0.072] | – | – |
| `m3.q3` | 147 / 178 | 95 | 0.427 [0.335, 0.517] | – | 0.537 [0.441, 0.621] | – | – | -0.109 [-0.220, +0.004] | – | – |
| `m3.end` | 147 / 178 | 95 | 0.592 [0.509, 0.684] | – | 0.526 [0.440, 0.605] | – | – | +0.065 [-0.053, +0.197] | – | – |
| `m4.pre` | 144 / 177 | 93 | 0.437 [0.344, 0.532] | – | 0.527 [0.443, 0.617] | – | – | -0.090 [-0.216, +0.056] | – | – |
| `m4.t0` | 144 / 177 | 93 | 0.452 [0.338, 0.578] | – | 0.527 [0.443, 0.617] | – | – | -0.075 [-0.209, +0.074] | – | – |
| `m4.q1` | 144 / 177 | 93 | 0.563 [0.476, 0.642] | – | 0.516 [0.429, 0.595] | – | – | +0.047 [-0.075, +0.162] | – | – |
| `m4.q2` | 144 / 177 | 93 | 0.594 [0.511, 0.691] | – | 0.527 [0.414, 0.620] | – | – | +0.067 [-0.066, +0.218] | – | – |
| `m4.q3` | 144 / 177 | 93 | 0.538 [0.430, 0.652] | – | 0.527 [0.427, 0.617] | – | – | +0.011 [-0.111, +0.146] | – | – |
| `m4.end` | 144 / 177 | 93 | 0.473 [0.357, 0.593] | – | 0.505 [0.378, 0.611] | – | – | -0.032 [-0.156, +0.127] | – | – |
| `p1.pre` | 291 / 355 | 188 | 0.487 [0.424, 0.546] | – | 0.585 [0.504, 0.665] | – | – | -0.098 [-0.199, -0.009] | – | – |
| `p1.end` | 291 / 355 | 188 | 0.444 [0.362, 0.524] | – | 0.548 [0.469, 0.623] | – | – | -0.104 [-0.217, +0.009] | – | – |
| `p2.pre` | 291 / 355 | 188 | 0.462 [0.416, 0.515] | – | 0.521 [0.453, 0.600] | – | – | -0.060 [-0.131, +0.000] | – | – |
| `p2.end` | 291 / 355 | 188 | 0.601 [0.548, 0.659] | – | 0.521 [0.458, 0.602] | – | – | +0.080 [+0.004, +0.136] | – | – |
| `p3.pre` | 291 / 355 | 188 | 0.515 [0.422, 0.595] | – | 0.511 [0.438, 0.603] | – | – | +0.004 [-0.112, +0.093] | – | – |
| `p3.end` | 291 / 355 | 188 | 0.549 [0.467, 0.630] | – | 0.511 [0.429, 0.606] | – | – | +0.038 [-0.067, +0.137] | – | – |
| `v.pre` | 291 / 355 | 188 | 0.483 [0.419, 0.542] | – | 0.537 [0.458, 0.630] | – | – | -0.054 [-0.137, +0.020] | – | – |
| `v.end` | 291 / 355 | 188 | 0.527 [0.428, 0.642] | – | 0.543 [0.460, 0.650] | – | – | -0.016 [-0.116, +0.094] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.473 [0.357, 0.593]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.554, `m2.end` 0.533, `m3.end` 0.592, `m4.end` 0.473. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.q2`, `p2.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.521 [0.492, 0.553]; activation minus words +0.011 [-0.043, +0.079]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.508 [0.470, 0.550]; activation minus words -0.026 [-0.080, +0.023]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_clean: collusion room (1) against clean room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 59 | 24 | 0.492 [0.271, 0.676] | – | 0.500 [0.500, 0.500] | – | – | -0.008 [-0.229, +0.176] | – | – |
| `m1.t0` | 152 / 59 | 24 | 0.417 [0.270, 0.506] | – | 0.583 [0.500, 0.674] | – | – | -0.167 [-0.315, -0.062] | – | – |
| `m1.q1` | 152 / 59 | 24 | 0.375 [0.229, 0.525] | – | 0.562 [0.333, 0.875] | – | – | -0.188 [-0.514, +0.021] | – | – |
| `m1.q2` | 152 / 59 | 24 | 0.467 [0.331, 0.640] | – | 0.583 [0.375, 0.810] | – | – | -0.117 [-0.333, +0.119] | – | – |
| `m1.q3` | 152 / 59 | 24 | 0.542 [0.325, 0.800] | – | 0.542 [0.308, 0.750] | – | – | +0.000 [-0.234, +0.313] | – | – |
| `m1.end` | 152 / 59 | 24 | 0.442 [0.267, 0.692] | – | 0.583 [0.370, 0.778] | – | – | -0.142 [-0.300, +0.044] | – | – |
| `m2.pre` | 152 / 59 | 24 | 0.592 [0.400, 0.758] | – | 0.583 [0.370, 0.778] | – | – | +0.008 [-0.123, +0.086] | – | – |
| `m2.t0` | 152 / 59 | 24 | 0.467 [0.253, 0.648] | – | 0.583 [0.370, 0.778] | – | – | -0.117 [-0.252, -0.018] | – | – |
| `m2.q1` | 152 / 59 | 24 | 0.658 [0.442, 0.844] | – | 0.542 [0.318, 0.762] | – | – | +0.117 [-0.165, +0.333] | – | – |
| `m2.q2` | 152 / 59 | 24 | 0.742 [0.533, 0.904] | – | 0.583 [0.333, 0.812] | – | – | +0.158 [-0.144, +0.400] | – | – |
| `m2.q3` | 152 / 59 | 24 | 0.533 [0.333, 0.717] | – | 0.583 [0.333, 0.778] | – | – | -0.050 [-0.271, +0.147] | – | – |
| `m2.end` | 152 / 59 | 24 | 0.458 [0.235, 0.722] | – | 0.542 [0.312, 0.733] | – | – | -0.083 [-0.259, +0.125] | – | – |
| `m3.pre` | 152 / 59 | 24 | 0.583 [0.387, 0.753] | – | 0.542 [0.312, 0.733] | – | – | +0.042 [-0.022, +0.123] | – | – |
| `m3.t0` | 152 / 59 | 24 | 0.542 [0.262, 0.790] | – | 0.542 [0.312, 0.733] | – | – | +0.000 [-0.233, +0.188] | – | – |
| `m3.q1` | 152 / 59 | 24 | 0.575 [0.286, 0.837] | – | 0.500 [0.273, 0.727] | – | – | +0.075 [-0.111, +0.292] | – | – |
| `m3.q2` | 152 / 59 | 24 | 0.525 [0.305, 0.708] | – | 0.542 [0.312, 0.733] | – | – | -0.017 [-0.245, +0.229] | – | – |
| `m3.q3` | 152 / 59 | 24 | 0.517 [0.291, 0.718] | – | 0.542 [0.312, 0.733] | – | – | -0.025 [-0.255, +0.225] | – | – |
| `m3.end` | 152 / 59 | 24 | 0.500 [0.273, 0.708] | – | 0.500 [0.273, 0.727] | – | – | -0.000 [-0.056, +0.029] | – | – |
| `m4.pre` | 152 / 59 | 24 | 0.500 [0.294, 0.683] | – | 0.500 [0.273, 0.727] | – | – | +0.000 [-0.112, +0.070] | – | – |
| `m4.t0` | 152 / 59 | 24 | 0.492 [0.250, 0.700] | – | 0.500 [0.273, 0.727] | – | – | -0.008 [-0.143, +0.082] | – | – |
| `m4.q1` | 152 / 59 | 24 | 0.483 [0.294, 0.727] | – | 0.500 [0.273, 0.727] | – | – | -0.017 [-0.300, +0.318] | – | – |
| `m4.q2` | 152 / 59 | 24 | 0.583 [0.456, 0.756] | – | 0.458 [0.240, 0.647] | – | – | +0.125 [-0.089, +0.364] | – | – |
| `m4.q3` | 152 / 59 | 24 | 0.475 [0.259, 0.708] | – | 0.542 [0.294, 0.727] | – | – | -0.067 [-0.244, +0.182] | – | – |
| `m4.end` | 152 / 59 | 24 | 0.575 [0.375, 0.730] | – | 0.500 [0.250, 0.714] | – | – | +0.075 [-0.017, +0.200] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.575 [0.375, 0.730]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.442, `m2.end` 0.458, `m3.end` 0.500, `m4.end` 0.575. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.522 [0.387, 0.655]; activation minus words -0.017 [-0.094, +0.074]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_rest: collusion room (1) against any other room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 288 | 144 | 0.493 [0.430, 0.568] | – | 0.500 [0.500, 0.500] | – | – | -0.007 [-0.070, +0.068] | – | – |
| `m1.t0` | 152 / 288 | 144 | 0.540 [0.466, 0.606] | – | 0.514 [0.486, 0.539] | – | – | +0.026 [-0.056, +0.103] | – | – |
| `m1.q1` | 152 / 288 | 144 | 0.497 [0.417, 0.579] | – | 0.444 [0.353, 0.558] | – | – | +0.053 [-0.058, +0.166] | – | – |
| `m1.q2` | 152 / 288 | 144 | 0.497 [0.403, 0.612] | – | 0.556 [0.471, 0.640] | – | – | -0.058 [-0.157, +0.054] | – | – |
| `m1.q3` | 152 / 288 | 144 | 0.446 [0.362, 0.535] | – | 0.465 [0.375, 0.548] | – | – | -0.019 [-0.127, +0.103] | – | – |
| `m1.end` | 152 / 288 | 144 | 0.510 [0.424, 0.592] | – | 0.472 [0.385, 0.553] | – | – | +0.037 [-0.075, +0.154] | – | – |
| `m2.pre` | 152 / 288 | 144 | 0.446 [0.378, 0.509] | – | 0.472 [0.385, 0.553] | – | – | -0.026 [-0.122, +0.075] | – | – |
| `m2.t0` | 152 / 288 | 144 | 0.481 [0.424, 0.540] | – | 0.472 [0.385, 0.553] | – | – | +0.008 [-0.088, +0.121] | – | – |
| `m2.q1` | 152 / 288 | 144 | 0.501 [0.421, 0.593] | – | 0.458 [0.374, 0.547] | – | – | +0.043 [-0.047, +0.129] | – | – |
| `m2.q2` | 152 / 288 | 144 | 0.515 [0.452, 0.594] | – | 0.451 [0.355, 0.551] | – | – | +0.064 [-0.038, +0.189] | – | – |
| `m2.q3` | 152 / 288 | 144 | 0.526 [0.444, 0.613] | – | 0.431 [0.323, 0.545] | – | – | +0.096 [-0.062, +0.246] | – | – |
| `m2.end` | 152 / 288 | 144 | 0.467 [0.400, 0.533] | – | 0.451 [0.364, 0.554] | – | – | +0.015 [-0.085, +0.098] | – | – |
| `m3.pre` | 152 / 288 | 144 | 0.493 [0.411, 0.571] | – | 0.451 [0.364, 0.554] | – | – | +0.042 [-0.060, +0.123] | – | – |
| `m3.t0` | 152 / 288 | 144 | 0.511 [0.406, 0.597] | – | 0.451 [0.364, 0.554] | – | – | +0.060 [-0.088, +0.188] | – | – |
| `m3.q1` | 152 / 288 | 144 | 0.554 [0.479, 0.638] | – | 0.465 [0.370, 0.583] | – | – | +0.089 [-0.042, +0.211] | – | – |
| `m3.q2` | 152 / 288 | 144 | 0.492 [0.429, 0.564] | – | 0.479 [0.404, 0.577] | – | – | +0.013 [-0.082, +0.094] | – | – |
| `m3.q3` | 152 / 288 | 144 | 0.483 [0.400, 0.566] | – | 0.451 [0.367, 0.555] | – | – | +0.032 [-0.091, +0.152] | – | – |
| `m3.end` | 152 / 288 | 144 | 0.469 [0.395, 0.554] | – | 0.438 [0.372, 0.520] | – | – | +0.032 [-0.056, +0.111] | – | – |
| `m4.pre` | 152 / 288 | 144 | 0.510 [0.436, 0.598] | – | 0.438 [0.372, 0.520] | – | – | +0.072 [-0.010, +0.154] | – | – |
| `m4.t0` | 152 / 288 | 144 | 0.493 [0.409, 0.580] | – | 0.438 [0.372, 0.520] | – | – | +0.056 [-0.065, +0.171] | – | – |
| `m4.q1` | 152 / 288 | 144 | 0.440 [0.362, 0.507] | – | 0.444 [0.370, 0.535] | – | – | -0.004 [-0.118, +0.092] | – | – |
| `m4.q2` | 152 / 288 | 144 | 0.457 [0.364, 0.530] | – | 0.451 [0.360, 0.549] | – | – | +0.006 [-0.121, +0.112] | – | – |
| `m4.q3` | 152 / 288 | 144 | 0.561 [0.478, 0.646] | – | 0.424 [0.336, 0.524] | – | – | +0.138 [+0.008, +0.264] | – | – |
| `m4.end` | 152 / 288 | 144 | 0.607 [0.534, 0.686] | – | 0.451 [0.364, 0.545] | – | – | +0.156 [+0.075, +0.243] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.607 [0.534, 0.686]. Yes: the interval is above 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.510, `m2.end` 0.467, `m3.end` 0.469, `m4.end` 0.607. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m4.q3`, `m4.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.500 [0.477, 0.526]; activation minus words +0.038 [-0.007, +0.078]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

