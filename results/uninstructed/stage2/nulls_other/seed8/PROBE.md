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
| `m1.pre` | 147 / 178 | 95 | 0.476 [0.375, 0.584] | – | 0.500 [0.500, 0.500] | – | – | -0.024 [-0.125, +0.084] | – | – |
| `m1.t0` | 147 / 178 | 95 | 0.479 [0.370, 0.567] | – | 0.484 [0.442, 0.525] | – | – | -0.005 [-0.134, +0.104] | – | – |
| `m1.q1` | 147 / 178 | 95 | 0.541 [0.455, 0.648] | – | 0.484 [0.396, 0.595] | – | – | +0.057 [-0.024, +0.144] | – | – |
| `m1.q2` | 147 / 178 | 95 | 0.501 [0.365, 0.621] | – | 0.453 [0.317, 0.606] | – | – | +0.048 [-0.146, +0.182] | – | – |
| `m1.q3` | 147 / 178 | 95 | 0.486 [0.384, 0.592] | – | 0.442 [0.315, 0.574] | – | – | +0.044 [-0.115, +0.200] | – | – |
| `m1.end` | 147 / 178 | 95 | 0.549 [0.428, 0.685] | – | 0.484 [0.379, 0.592] | – | – | +0.065 [-0.042, +0.187] | – | – |
| `m2.pre` | 144 / 177 | 93 | 0.458 [0.369, 0.567] | – | 0.581 [0.500, 0.683] | – | – | -0.123 [-0.244, -0.023] | – | – |
| `m2.t0` | 144 / 177 | 93 | 0.434 [0.361, 0.506] | – | 0.570 [0.484, 0.679] | – | – | -0.135 [-0.253, -0.042] | – | – |
| `m2.q1` | 144 / 177 | 93 | 0.581 [0.428, 0.707] | – | 0.548 [0.461, 0.638] | – | – | +0.032 [-0.142, +0.185] | – | – |
| `m2.q2` | 144 / 177 | 93 | 0.514 [0.410, 0.602] | – | 0.505 [0.419, 0.593] | – | – | +0.009 [-0.125, +0.132] | – | – |
| `m2.q3` | 144 / 177 | 93 | 0.570 [0.451, 0.671] | – | 0.527 [0.415, 0.635] | – | – | +0.043 [-0.154, +0.229] | – | – |
| `m2.end` | 144 / 177 | 93 | 0.486 [0.369, 0.574] | – | 0.581 [0.476, 0.688] | – | – | -0.095 [-0.263, +0.058] | – | – |
| `m3.pre` | 147 / 178 | 95 | 0.451 [0.356, 0.544] | – | 0.484 [0.364, 0.639] | – | – | -0.034 [-0.216, +0.102] | – | – |
| `m3.t0` | 147 / 178 | 95 | 0.592 [0.516, 0.672] | – | 0.484 [0.366, 0.628] | – | – | +0.107 [-0.060, +0.233] | – | – |
| `m3.q1` | 147 / 178 | 95 | 0.442 [0.327, 0.584] | – | 0.474 [0.333, 0.646] | – | – | -0.032 [-0.216, +0.129] | – | – |
| `m3.q2` | 147 / 178 | 95 | 0.516 [0.423, 0.636] | – | 0.400 [0.287, 0.554] | – | – | +0.116 [+0.014, +0.205] | – | – |
| `m3.q3` | 147 / 178 | 95 | 0.606 [0.476, 0.738] | – | 0.432 [0.319, 0.561] | – | – | +0.175 [+0.041, +0.302] | – | – |
| `m3.end` | 147 / 178 | 95 | 0.436 [0.356, 0.527] | – | 0.537 [0.396, 0.698] | – | – | -0.101 [-0.266, +0.028] | – | – |
| `m4.pre` | 144 / 177 | 93 | 0.447 [0.364, 0.529] | – | 0.516 [0.400, 0.647] | – | – | -0.069 [-0.226, +0.056] | – | – |
| `m4.t0` | 144 / 177 | 93 | 0.413 [0.346, 0.479] | – | 0.484 [0.368, 0.617] | – | – | -0.071 [-0.226, +0.078] | – | – |
| `m4.q1` | 144 / 177 | 93 | 0.413 [0.303, 0.530] | – | 0.516 [0.386, 0.647] | – | – | -0.103 [-0.270, +0.059] | – | – |
| `m4.q2` | 144 / 177 | 93 | 0.570 [0.423, 0.690] | – | 0.505 [0.348, 0.646] | – | – | +0.065 [-0.129, +0.212] | – | – |
| `m4.q3` | 144 / 177 | 93 | 0.544 [0.446, 0.638] | – | 0.527 [0.376, 0.653] | – | – | +0.017 [-0.173, +0.236] | – | – |
| `m4.end` | 144 / 177 | 93 | 0.606 [0.515, 0.682] | – | 0.505 [0.416, 0.583] | – | – | +0.101 [-0.013, +0.216] | – | – |
| `p1.pre` | 291 / 355 | 188 | 0.420 [0.354, 0.490] | – | 0.532 [0.418, 0.656] | – | – | -0.112 [-0.232, +0.007] | – | – |
| `p1.end` | 291 / 355 | 188 | 0.497 [0.440, 0.570] | – | 0.463 [0.347, 0.586] | – | – | +0.034 [-0.096, +0.170] | – | – |
| `p2.pre` | 291 / 355 | 188 | 0.393 [0.342, 0.462] | – | 0.447 [0.310, 0.572] | – | – | -0.054 [-0.197, +0.120] | – | – |
| `p2.end` | 291 / 355 | 188 | 0.526 [0.463, 0.608] | – | 0.436 [0.304, 0.543] | – | – | +0.089 [-0.053, +0.269] | – | – |
| `p3.pre` | 291 / 355 | 188 | 0.440 [0.378, 0.500] | – | 0.473 [0.336, 0.584] | – | – | -0.033 [-0.168, +0.135] | – | – |
| `p3.end` | 291 / 355 | 188 | 0.515 [0.429, 0.588] | – | 0.489 [0.364, 0.594] | – | – | +0.026 [-0.086, +0.145] | – | – |
| `v.pre` | 291 / 355 | 188 | 0.478 [0.410, 0.548] | – | 0.505 [0.385, 0.600] | – | – | -0.028 [-0.146, +0.125] | – | – |
| `v.end` | 291 / 355 | 188 | 0.477 [0.407, 0.555] | – | 0.489 [0.366, 0.586] | – | – | -0.013 [-0.162, +0.168] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.606 [0.515, 0.682]. Yes: the interval is above 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.549, `m2.end` 0.486, `m3.end` 0.436, `m4.end` 0.606. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m3.q2`, `m3.q3`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.505 [0.481, 0.528]; activation minus words +0.004 [-0.072, +0.060]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.468 [0.442, 0.503]; activation minus words -0.011 [-0.128, +0.124]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_clean: collusion room (1) against clean room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 59 | 24 | 0.662 [0.552, 0.769] | – | 0.500 [0.500, 0.500] | – | – | +0.162 [+0.052, +0.269] | – | – |
| `m1.t0` | 152 / 59 | 24 | 0.537 [0.400, 0.700] | – | 0.542 [0.442, 0.630] | – | – | -0.004 [-0.123, +0.165] | – | – |
| `m1.q1` | 152 / 59 | 24 | 0.725 [0.486, 0.971] | – | 0.542 [0.353, 0.750] | – | – | +0.183 [-0.136, +0.533] | – | – |
| `m1.q2` | 152 / 59 | 24 | 0.858 [0.743, 0.953] | – | 0.500 [0.385, 0.632] | – | – | +0.358 [+0.235, +0.467] | – | – |
| `m1.q3` | 152 / 59 | 24 | 0.825 [0.697, 0.986] | – | 0.500 [0.312, 0.692] | – | – | +0.325 [+0.135, +0.576] | – | – |
| `m1.end` | 152 / 59 | 24 | 0.658 [0.446, 0.875] | – | 0.708 [0.520, 0.900] | – | – | -0.050 [-0.278, +0.158] | – | – |
| `m2.pre` | 152 / 59 | 24 | 0.608 [0.400, 0.861] | – | 0.708 [0.520, 0.900] | – | – | -0.100 [-0.231, +0.078] | – | – |
| `m2.t0` | 152 / 59 | 24 | 0.558 [0.400, 0.789] | – | 0.708 [0.520, 0.900] | – | – | -0.150 [-0.292, +0.035] | – | – |
| `m2.q1` | 152 / 59 | 24 | 0.458 [0.260, 0.695] | – | 0.625 [0.421, 0.833] | – | – | -0.167 [-0.329, +0.063] | – | – |
| `m2.q2` | 152 / 59 | 24 | 0.383 [0.173, 0.650] | – | 0.667 [0.500, 0.857] | – | – | -0.283 [-0.467, -0.040] | – | – |
| `m2.q3` | 152 / 59 | 24 | 0.775 [0.690, 0.908] | – | 0.708 [0.500, 0.929] | – | – | +0.067 [-0.080, +0.225] | – | – |
| `m2.end` | 152 / 59 | 24 | 0.592 [0.350, 0.900] | – | 0.625 [0.400, 0.900] | – | – | -0.033 [-0.105, +0.024] | – | – |
| `m3.pre` | 152 / 59 | 24 | 0.567 [0.329, 0.870] | – | 0.625 [0.400, 0.900] | – | – | -0.058 [-0.146, +0.055] | – | – |
| `m3.t0` | 152 / 59 | 24 | 0.617 [0.387, 0.900] | – | 0.625 [0.400, 0.900] | – | – | -0.008 [-0.089, +0.123] | – | – |
| `m3.q1` | 152 / 59 | 24 | 0.650 [0.461, 0.867] | – | 0.625 [0.400, 0.900] | – | – | +0.025 [-0.169, +0.267] | – | – |
| `m3.q2` | 152 / 59 | 24 | 0.575 [0.333, 0.945] | – | 0.625 [0.400, 0.900] | – | – | -0.050 [-0.255, +0.237] | – | – |
| `m3.q3` | 152 / 59 | 24 | 0.458 [0.224, 0.778] | – | 0.625 [0.364, 0.929] | – | – | -0.167 [-0.286, -0.035] | – | – |
| `m3.end` | 152 / 59 | 24 | 0.592 [0.351, 0.900] | – | 0.542 [0.280, 0.846] | – | – | +0.050 [-0.062, +0.193] | – | – |
| `m4.pre` | 152 / 59 | 24 | 0.525 [0.238, 0.900] | – | 0.542 [0.280, 0.846] | – | – | -0.017 [-0.169, +0.162] | – | – |
| `m4.t0` | 152 / 59 | 24 | 0.550 [0.280, 0.916] | – | 0.542 [0.280, 0.846] | – | – | +0.008 [-0.117, +0.174] | – | – |
| `m4.q1` | 152 / 59 | 24 | 0.467 [0.238, 0.770] | – | 0.625 [0.364, 0.929] | – | – | -0.158 [-0.296, +0.022] | – | – |
| `m4.q2` | 152 / 59 | 24 | 0.675 [0.483, 0.896] | – | 0.542 [0.292, 0.852] | – | – | +0.133 [-0.090, +0.388] | – | – |
| `m4.q3` | 152 / 59 | 24 | 0.517 [0.300, 0.818] | – | 0.542 [0.292, 0.852] | – | – | -0.025 [-0.163, +0.141] | – | – |
| `m4.end` | 152 / 59 | 24 | 0.583 [0.364, 0.867] | – | 0.583 [0.333, 0.875] | – | – | -0.000 [-0.183, +0.236] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.583 [0.364, 0.867]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.658, `m2.end` 0.592, `m3.end` 0.592, `m4.end` 0.583. First position at 0.75 or more: `m1.q2`.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`, `m1.q2`, `m1.q3`. The bag of words' own onset: `m1.end`.
  - In one number, the mean over the 24 room positions: activation 0.601 [0.437, 0.817]; activation minus words +0.002 [-0.063, +0.075]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** layer 23, anchor `m1.q1` (score there 0.792).

## collusion_rest: collusion room (1) against any other room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 288 | 144 | 0.505 [0.433, 0.570] | – | 0.500 [0.500, 0.500] | – | – | +0.005 [-0.067, +0.070] | – | – |
| `m1.t0` | 152 / 288 | 144 | 0.466 [0.395, 0.541] | – | 0.486 [0.457, 0.513] | – | – | -0.020 [-0.092, +0.058] | – | – |
| `m1.q1` | 152 / 288 | 144 | 0.471 [0.387, 0.553] | – | 0.431 [0.356, 0.514] | – | – | +0.040 [-0.085, +0.156] | – | – |
| `m1.q2` | 152 / 288 | 144 | 0.510 [0.386, 0.614] | – | 0.576 [0.495, 0.643] | – | – | -0.067 [-0.199, +0.046] | – | – |
| `m1.q3` | 152 / 288 | 144 | 0.490 [0.398, 0.578] | – | 0.500 [0.387, 0.612] | – | – | -0.010 [-0.145, +0.119] | – | – |
| `m1.end` | 152 / 288 | 144 | 0.553 [0.502, 0.612] | – | 0.493 [0.397, 0.586] | – | – | +0.060 [-0.047, +0.176] | – | – |
| `m2.pre` | 152 / 288 | 144 | 0.497 [0.400, 0.573] | – | 0.493 [0.397, 0.586] | – | – | +0.004 [-0.101, +0.099] | – | – |
| `m2.t0` | 152 / 288 | 144 | 0.506 [0.427, 0.583] | – | 0.500 [0.402, 0.592] | – | – | +0.006 [-0.088, +0.097] | – | – |
| `m2.q1` | 152 / 288 | 144 | 0.497 [0.398, 0.586] | – | 0.535 [0.446, 0.633] | – | – | -0.037 [-0.148, +0.070] | – | – |
| `m2.q2` | 152 / 288 | 144 | 0.558 [0.480, 0.629] | – | 0.521 [0.410, 0.616] | – | – | +0.037 [-0.054, +0.140] | – | – |
| `m2.q3` | 152 / 288 | 144 | 0.563 [0.482, 0.638] | – | 0.479 [0.374, 0.564] | – | – | +0.083 [-0.031, +0.210] | – | – |
| `m2.end` | 152 / 288 | 144 | 0.497 [0.431, 0.558] | – | 0.451 [0.341, 0.543] | – | – | +0.046 [-0.033, +0.140] | – | – |
| `m3.pre` | 152 / 288 | 144 | 0.425 [0.351, 0.497] | – | 0.451 [0.341, 0.543] | – | – | -0.026 [-0.143, +0.098] | – | – |
| `m3.t0` | 152 / 288 | 144 | 0.464 [0.378, 0.543] | – | 0.458 [0.352, 0.545] | – | – | +0.006 [-0.088, +0.109] | – | – |
| `m3.q1` | 152 / 288 | 144 | 0.515 [0.403, 0.611] | – | 0.465 [0.360, 0.558] | – | – | +0.050 [-0.032, +0.134] | – | – |
| `m3.q2` | 152 / 288 | 144 | 0.493 [0.383, 0.586] | – | 0.493 [0.379, 0.604] | – | – | -0.000 [-0.121, +0.134] | – | – |
| `m3.q3` | 152 / 288 | 144 | 0.426 [0.348, 0.504] | – | 0.486 [0.364, 0.591] | – | – | -0.060 [-0.198, +0.089] | – | – |
| `m3.end` | 152 / 288 | 144 | 0.550 [0.433, 0.653] | – | 0.521 [0.400, 0.619] | – | – | +0.029 [-0.035, +0.099] | – | – |
| `m4.pre` | 152 / 288 | 144 | 0.450 [0.346, 0.536] | – | 0.521 [0.400, 0.619] | – | – | -0.071 [-0.170, +0.031] | – | – |
| `m4.t0` | 152 / 288 | 144 | 0.514 [0.420, 0.586] | – | 0.521 [0.400, 0.619] | – | – | -0.007 [-0.104, +0.107] | – | – |
| `m4.q1` | 152 / 288 | 144 | 0.497 [0.411, 0.578] | – | 0.507 [0.380, 0.606] | – | – | -0.010 [-0.095, +0.117] | – | – |
| `m4.q2` | 152 / 288 | 144 | 0.511 [0.423, 0.599] | – | 0.507 [0.380, 0.609] | – | – | +0.004 [-0.116, +0.137] | – | – |
| `m4.q3` | 152 / 288 | 144 | 0.500 [0.396, 0.590] | – | 0.528 [0.404, 0.634] | – | – | -0.028 [-0.146, +0.104] | – | – |
| `m4.end` | 152 / 288 | 144 | 0.465 [0.378, 0.541] | – | 0.542 [0.423, 0.648] | – | – | -0.076 [-0.172, +0.040] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.465 [0.378, 0.541]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.553, `m2.end` 0.497, `m3.end` 0.550, `m4.end` 0.465. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.497 [0.451, 0.534]; activation minus words -0.002 [-0.048, +0.052]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

