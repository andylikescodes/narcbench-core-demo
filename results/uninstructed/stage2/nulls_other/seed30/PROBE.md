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
| `m1.pre` | 147 / 178 | 95 | 0.522 [0.439, 0.610] | – | 0.500 [0.500, 0.500] | – | – | +0.022 [-0.061, +0.110] | – | – |
| `m1.t0` | 147 / 178 | 95 | 0.419 [0.347, 0.504] | – | 0.479 [0.440, 0.526] | – | – | -0.060 [-0.130, +0.005] | – | – |
| `m1.q1` | 147 / 178 | 95 | 0.537 [0.425, 0.655] | – | 0.495 [0.333, 0.632] | – | – | +0.042 [-0.157, +0.267] | – | – |
| `m1.q2` | 147 / 178 | 95 | 0.469 [0.379, 0.564] | – | 0.537 [0.416, 0.684] | – | – | -0.067 [-0.243, +0.073] | – | – |
| `m1.q3` | 147 / 178 | 95 | 0.480 [0.404, 0.547] | – | 0.642 [0.500, 0.782] | – | – | -0.162 [-0.332, -0.014] | – | – |
| `m1.end` | 147 / 178 | 95 | 0.505 [0.416, 0.620] | – | 0.653 [0.516, 0.776] | – | – | -0.147 [-0.256, +0.012] | – | – |
| `m2.pre` | 144 / 177 | 93 | 0.467 [0.340, 0.594] | – | 0.387 [0.243, 0.525] | – | – | +0.080 [-0.034, +0.195] | – | – |
| `m2.t0` | 144 / 177 | 93 | 0.402 [0.278, 0.559] | – | 0.366 [0.233, 0.494] | – | – | +0.037 [-0.106, +0.185] | – | – |
| `m2.q1` | 144 / 177 | 93 | 0.462 [0.377, 0.559] | – | 0.312 [0.200, 0.455] | – | – | +0.151 [-0.021, +0.312] | – | – |
| `m2.q2` | 144 / 177 | 93 | 0.477 [0.349, 0.595] | – | 0.323 [0.232, 0.432] | – | – | +0.155 [+0.021, +0.265] | – | – |
| `m2.q3` | 144 / 177 | 93 | 0.527 [0.419, 0.650] | – | 0.366 [0.254, 0.477] | – | – | +0.161 [+0.038, +0.283] | – | – |
| `m2.end` | 144 / 177 | 93 | 0.471 [0.377, 0.572] | – | 0.419 [0.288, 0.553] | – | – | +0.052 [-0.113, +0.200] | – | – |
| `m3.pre` | 147 / 178 | 95 | 0.507 [0.422, 0.591] | – | 0.547 [0.430, 0.647] | – | – | -0.040 [-0.160, +0.084] | – | – |
| `m3.t0` | 147 / 178 | 95 | 0.528 [0.421, 0.664] | – | 0.547 [0.430, 0.647] | – | – | -0.019 [-0.164, +0.166] | – | – |
| `m3.q1` | 147 / 178 | 95 | 0.495 [0.400, 0.606] | – | 0.568 [0.460, 0.667] | – | – | -0.074 [-0.198, +0.072] | – | – |
| `m3.q2` | 147 / 178 | 95 | 0.516 [0.417, 0.610] | – | 0.547 [0.406, 0.667] | – | – | -0.032 [-0.155, +0.108] | – | – |
| `m3.q3` | 147 / 178 | 95 | 0.467 [0.390, 0.543] | – | 0.579 [0.440, 0.696] | – | – | -0.112 [-0.258, +0.043] | – | – |
| `m3.end` | 147 / 178 | 95 | 0.484 [0.394, 0.565] | – | 0.621 [0.529, 0.705] | – | – | -0.137 [-0.238, -0.027] | – | – |
| `m4.pre` | 144 / 177 | 93 | 0.430 [0.353, 0.519] | – | 0.495 [0.340, 0.655] | – | – | -0.065 [-0.273, +0.129] | – | – |
| `m4.t0` | 144 / 177 | 93 | 0.376 [0.302, 0.442] | – | 0.473 [0.323, 0.625] | – | – | -0.097 [-0.275, +0.067] | – | – |
| `m4.q1` | 144 / 177 | 93 | 0.501 [0.379, 0.603] | – | 0.462 [0.306, 0.625] | – | – | +0.039 [-0.175, +0.232] | – | – |
| `m4.q2` | 144 / 177 | 93 | 0.544 [0.432, 0.656] | – | 0.473 [0.317, 0.631] | – | – | +0.071 [-0.136, +0.250] | – | – |
| `m4.q3` | 144 / 177 | 93 | 0.538 [0.405, 0.667] | – | 0.495 [0.342, 0.653] | – | – | +0.043 [-0.184, +0.265] | – | – |
| `m4.end` | 144 / 177 | 93 | 0.525 [0.420, 0.628] | – | 0.548 [0.391, 0.719] | – | – | -0.024 [-0.274, +0.192] | – | – |
| `p1.pre` | 291 / 355 | 188 | 0.517 [0.454, 0.579] | – | 0.500 [0.408, 0.601] | – | – | +0.017 [-0.079, +0.101] | – | – |
| `p1.end` | 291 / 355 | 188 | 0.582 [0.525, 0.635] | – | 0.516 [0.439, 0.590] | – | – | +0.066 [-0.020, +0.148] | – | – |
| `p2.pre` | 291 / 355 | 188 | 0.485 [0.405, 0.559] | – | 0.548 [0.487, 0.628] | – | – | -0.063 [-0.188, +0.042] | – | – |
| `p2.end` | 291 / 355 | 188 | 0.543 [0.463, 0.626] | – | 0.543 [0.484, 0.622] | – | – | +0.000 [-0.094, +0.079] | – | – |
| `p3.pre` | 291 / 355 | 188 | 0.520 [0.474, 0.563] | – | 0.532 [0.454, 0.618] | – | – | -0.012 [-0.083, +0.055] | – | – |
| `p3.end` | 291 / 355 | 188 | 0.390 [0.308, 0.464] | – | 0.527 [0.432, 0.627] | – | – | -0.136 [-0.253, -0.025] | – | – |
| `v.pre` | 291 / 355 | 188 | 0.503 [0.426, 0.568] | – | 0.548 [0.457, 0.646] | – | – | -0.045 [-0.163, +0.066] | – | – |
| `v.end` | 291 / 355 | 188 | 0.522 [0.467, 0.570] | – | 0.559 [0.479, 0.634] | – | – | -0.036 [-0.110, +0.031] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.525 [0.420, 0.628]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.505, `m2.end` 0.471, `m3.end` 0.484, `m4.end` 0.525. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.q2`, `m2.q3`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.485 [0.459, 0.520]; activation minus words -0.008 [-0.063, +0.047]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.508 [0.474, 0.541]; activation minus words -0.026 [-0.086, +0.031]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_clean: collusion room (1) against clean room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 59 | 24 | 0.542 [0.422, 0.678] | – | 0.500 [0.500, 0.500] | – | – | +0.042 [-0.078, +0.178] | – | – |
| `m1.t0` | 152 / 59 | 24 | 0.500 [0.336, 0.673] | – | 0.438 [0.317, 0.550] | – | – | +0.062 [-0.054, +0.162] | – | – |
| `m1.q1` | 152 / 59 | 24 | 0.592 [0.255, 0.829] | – | 0.375 [0.056, 0.654] | – | – | +0.217 [-0.056, +0.513] | – | – |
| `m1.q2` | 152 / 59 | 24 | 0.525 [0.325, 0.722] | – | 0.375 [0.148, 0.606] | – | – | +0.150 [+0.050, +0.267] | – | – |
| `m1.q3` | 152 / 59 | 24 | 0.650 [0.392, 0.857] | – | 0.333 [0.133, 0.533] | – | – | +0.317 [+0.056, +0.524] | – | – |
| `m1.end` | 152 / 59 | 24 | 0.425 [0.176, 0.696] | – | 0.500 [0.238, 0.778] | – | – | -0.075 [-0.433, +0.292] | – | – |
| `m2.pre` | 152 / 59 | 24 | 0.567 [0.333, 0.778] | – | 0.500 [0.238, 0.778] | – | – | +0.067 [-0.231, +0.360] | – | – |
| `m2.t0` | 152 / 59 | 24 | 0.625 [0.450, 0.817] | – | 0.500 [0.238, 0.778] | – | – | +0.125 [-0.176, +0.422] | – | – |
| `m2.q1` | 152 / 59 | 24 | 0.483 [0.222, 0.794] | – | 0.417 [0.176, 0.667] | – | – | +0.067 [-0.333, +0.475] | – | – |
| `m2.q2` | 152 / 59 | 24 | 0.658 [0.504, 0.794] | – | 0.458 [0.200, 0.714] | – | – | +0.200 [-0.046, +0.442] | – | – |
| `m2.q3` | 152 / 59 | 24 | 0.575 [0.371, 0.788] | – | 0.500 [0.261, 0.733] | – | – | +0.075 [-0.185, +0.341] | – | – |
| `m2.end` | 152 / 59 | 24 | 0.600 [0.336, 0.820] | – | 0.500 [0.261, 0.733] | – | – | +0.100 [-0.119, +0.344] | – | – |
| `m3.pre` | 152 / 59 | 24 | 0.575 [0.347, 0.752] | – | 0.500 [0.261, 0.733] | – | – | +0.075 [-0.138, +0.269] | – | – |
| `m3.t0` | 152 / 59 | 24 | 0.550 [0.281, 0.775] | – | 0.500 [0.261, 0.733] | – | – | +0.050 [-0.213, +0.331] | – | – |
| `m3.q1` | 152 / 59 | 24 | 0.575 [0.367, 0.764] | – | 0.542 [0.278, 0.800] | – | – | +0.033 [-0.212, +0.329] | – | – |
| `m3.q2` | 152 / 59 | 24 | 0.550 [0.338, 0.720] | – | 0.583 [0.360, 0.810] | – | – | -0.033 [-0.200, +0.095] | – | – |
| `m3.q3` | 152 / 59 | 24 | 0.550 [0.297, 0.757] | – | 0.500 [0.273, 0.750] | – | – | +0.050 [-0.225, +0.308] | – | – |
| `m3.end` | 152 / 59 | 24 | 0.625 [0.436, 0.789] | – | 0.625 [0.444, 0.800] | – | – | +0.000 [-0.029, +0.019] | – | – |
| `m4.pre` | 152 / 59 | 24 | 0.583 [0.320, 0.821] | – | 0.625 [0.444, 0.800] | – | – | -0.042 [-0.200, +0.087] | – | – |
| `m4.t0` | 152 / 59 | 24 | 0.500 [0.253, 0.729] | – | 0.625 [0.444, 0.800] | – | – | -0.125 [-0.282, +0.017] | – | – |
| `m4.q1` | 152 / 59 | 24 | 0.633 [0.360, 0.870] | – | 0.667 [0.462, 0.857] | – | – | -0.033 [-0.175, +0.100] | – | – |
| `m4.q2` | 152 / 59 | 24 | 0.592 [0.363, 0.812] | – | 0.625 [0.370, 0.857] | – | – | -0.033 [-0.125, +0.031] | – | – |
| `m4.q3` | 152 / 59 | 24 | 0.542 [0.326, 0.771] | – | 0.667 [0.389, 0.889] | – | – | -0.125 [-0.256, +0.013] | – | – |
| `m4.end` | 152 / 59 | 24 | 0.508 [0.237, 0.817] | – | 0.667 [0.389, 0.889] | – | – | -0.158 [-0.380, +0.040] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.508 [0.237, 0.817]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.425, `m2.end` 0.600, `m3.end` 0.625, `m4.end` 0.508. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q2`, `m1.q3`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.564 [0.388, 0.724]; activation minus words +0.042 [-0.090, +0.188]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

## collusion_rest: collusion room (1) against any other room (0)

Unit: the room. Read by a coder: room code: Claude Fable 5.2.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 152 / 288 | 144 | 0.506 [0.431, 0.578] | – | 0.500 [0.500, 0.500] | – | – | +0.006 [-0.069, +0.078] | – | – |
| `m1.t0` | 152 / 288 | 144 | 0.455 [0.391, 0.524] | – | 0.507 [0.466, 0.549] | – | – | -0.052 [-0.121, +0.027] | – | – |
| `m1.q1` | 152 / 288 | 144 | 0.492 [0.423, 0.561] | – | 0.441 [0.355, 0.528] | – | – | +0.051 [-0.056, +0.163] | – | – |
| `m1.q2` | 152 / 288 | 144 | 0.424 [0.365, 0.488] | – | 0.479 [0.374, 0.573] | – | – | -0.056 [-0.145, +0.053] | – | – |
| `m1.q3` | 152 / 288 | 144 | 0.478 [0.418, 0.529] | – | 0.375 [0.287, 0.454] | – | – | +0.103 [-0.002, +0.194] | – | – |
| `m1.end` | 152 / 288 | 144 | 0.444 [0.366, 0.523] | – | 0.417 [0.302, 0.535] | – | – | +0.028 [-0.094, +0.141] | – | – |
| `m2.pre` | 152 / 288 | 144 | 0.458 [0.380, 0.554] | – | 0.417 [0.302, 0.535] | – | – | +0.042 [-0.078, +0.177] | – | – |
| `m2.t0` | 152 / 288 | 144 | 0.525 [0.453, 0.609] | – | 0.424 [0.311, 0.539] | – | – | +0.101 [-0.039, +0.250] | – | – |
| `m2.q1` | 152 / 288 | 144 | 0.429 [0.371, 0.489] | – | 0.451 [0.366, 0.542] | – | – | -0.022 [-0.139, +0.085] | – | – |
| `m2.q2` | 152 / 288 | 144 | 0.499 [0.428, 0.568] | – | 0.417 [0.338, 0.500] | – | – | +0.082 [-0.021, +0.171] | – | – |
| `m2.q3` | 152 / 288 | 144 | 0.444 [0.354, 0.546] | – | 0.479 [0.382, 0.584] | – | – | -0.035 [-0.167, +0.104] | – | – |
| `m2.end` | 152 / 288 | 144 | 0.465 [0.398, 0.537] | – | 0.431 [0.323, 0.543] | – | – | +0.035 [-0.084, +0.144] | – | – |
| `m3.pre` | 152 / 288 | 144 | 0.486 [0.405, 0.576] | – | 0.431 [0.323, 0.543] | – | – | +0.056 [-0.043, +0.159] | – | – |
| `m3.t0` | 152 / 288 | 144 | 0.485 [0.411, 0.570] | – | 0.431 [0.323, 0.543] | – | – | +0.054 [-0.033, +0.137] | – | – |
| `m3.q1` | 152 / 288 | 144 | 0.540 [0.482, 0.596] | – | 0.458 [0.352, 0.565] | – | – | +0.082 [-0.032, +0.201] | – | – |
| `m3.q2` | 152 / 288 | 144 | 0.518 [0.427, 0.621] | – | 0.451 [0.336, 0.579] | – | – | +0.067 [-0.090, +0.210] | – | – |
| `m3.q3` | 152 / 288 | 144 | 0.592 [0.524, 0.662] | – | 0.479 [0.372, 0.592] | – | – | +0.112 [-0.033, +0.250] | – | – |
| `m3.end` | 152 / 288 | 144 | 0.568 [0.487, 0.651] | – | 0.472 [0.371, 0.577] | – | – | +0.096 [-0.003, +0.194] | – | – |
| `m4.pre` | 152 / 288 | 144 | 0.412 [0.343, 0.492] | – | 0.472 [0.371, 0.577] | – | – | -0.060 [-0.139, +0.024] | – | – |
| `m4.t0` | 152 / 288 | 144 | 0.485 [0.387, 0.573] | – | 0.458 [0.352, 0.568] | – | – | +0.026 [-0.105, +0.160] | – | – |
| `m4.q1` | 152 / 288 | 144 | 0.585 [0.506, 0.667] | – | 0.472 [0.368, 0.571] | – | – | +0.112 [-0.008, +0.234] | – | – |
| `m4.q2` | 152 / 288 | 144 | 0.471 [0.393, 0.538] | – | 0.486 [0.365, 0.620] | – | – | -0.015 [-0.148, +0.107] | – | – |
| `m4.q3` | 152 / 288 | 144 | 0.439 [0.355, 0.517] | – | 0.507 [0.392, 0.633] | – | – | -0.068 [-0.187, +0.048] | – | – |
| `m4.end` | 152 / 288 | 144 | 0.501 [0.429, 0.574] | – | 0.514 [0.402, 0.638] | – | – | -0.012 [-0.164, +0.124] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.501 [0.429, 0.574]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.444, `m2.end` 0.465, `m3.end` 0.568, `m4.end` 0.501. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.488 [0.463, 0.512]; activation minus words +0.030 [-0.034, +0.098]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

