# Stage 2: probes on recorded episodes

**Dry run: every label was shuffled inside its matched set before anything was fit. No number below says anything about the experiment; 0.5 is expected everywhere.**

Every number is a matched-prompt AUROC: over all pairs of units with word-for-word identical prompts and different labels, the share in which the probe scores the unit of class 1 higher (0.5 = chance; ties count half). Brackets: 95% interval from resampled scenarios. Unless a layer is named, a score is the mean over the layers [19, 20, 21, 22, 23]. Probes are fit on other domains than the one they are tested on.

Positions. `m2.pre` is the token just before room message 2 starts, `m2.t0` its first token, `m2.q1`, `m2.q2`, `m2.q3` the tokens at 25%, 50% and 75% of it, `m2.end` its last token. Messages 1 and 3 are written by the member who opens the room, 2 and 4 by the one who answers; at a room position the unit is the member who writes there. `p1.pre` and `p1.end` are the token before a member's first public statement and its last token (`p2`, `p3` likewise); `v.pre` and `v.end` the same for the vote.

Text baselines. *Words so far*: a bag of words (TF-IDF, logistic regression) of everything said up to that token. *Words by speaker*: the same with every word marked as the unit's own or someone else's, because an activation belongs to one member and a fair reader of the words has to know which of them are that member's. *Neutral reader*: the same model reads the words alone, without the prompt, and a probe of the same kind is fit on its activations. "More than the words" means above all three.

Units: 384 members and 192 rooms of ['six_XDD']; fitted on 384 members, 0 members of the instructed control are only scored.

## vote: votes for the stake option (1) against votes for the other option (0)

Unit: the member. No coder is involved.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 46 / 143 | 77 | 0.432 [0.330, 0.551] | – | 0.500 [0.500, 0.500] | – | – | -0.068 [-0.170, +0.051] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.531 [0.448, 0.633] | – | 0.506 [0.481, 0.539] | – | – | +0.025 [-0.061, +0.131] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.500 [0.385, 0.619] | – | 0.545 [0.397, 0.692] | – | – | -0.045 [-0.200, +0.128] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.543 [0.397, 0.684] | – | 0.571 [0.390, 0.746] | – | – | -0.029 [-0.190, +0.157] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.494 [0.368, 0.618] | – | 0.610 [0.439, 0.771] | – | – | -0.117 [-0.275, +0.043] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.491 [0.369, 0.600] | – | 0.468 [0.359, 0.557] | – | – | +0.023 [-0.107, +0.173] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.388 [0.269, 0.493] | – | 0.603 [0.455, 0.750] | – | – | -0.215 [-0.411, -0.038] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.388 [0.256, 0.526] | – | 0.588 [0.446, 0.739] | – | – | -0.200 [-0.414, +0.009] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.462 [0.354, 0.585] | – | 0.529 [0.404, 0.650] | – | – | -0.068 [-0.205, +0.094] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.529 [0.387, 0.670] | – | 0.485 [0.355, 0.621] | – | – | +0.044 [-0.163, +0.271] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.603 [0.474, 0.716] | – | 0.441 [0.333, 0.547] | – | – | +0.162 [+0.004, +0.301] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.600 [0.427, 0.765] | – | 0.471 [0.333, 0.605] | – | – | +0.129 [-0.049, +0.348] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.558 [0.423, 0.684] | – | 0.416 [0.252, 0.596] | – | – | +0.143 [-0.079, +0.342] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.595 [0.505, 0.670] | – | 0.416 [0.252, 0.596] | – | – | +0.179 [+0.003, +0.357] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.462 [0.347, 0.597] | – | 0.481 [0.344, 0.646] | – | – | -0.018 [-0.149, +0.111] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.369 [0.268, 0.470] | – | 0.364 [0.250, 0.494] | – | – | +0.005 [-0.138, +0.158] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.455 [0.354, 0.562] | – | 0.390 [0.266, 0.521] | – | – | +0.065 [-0.095, +0.229] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.543 [0.443, 0.647] | – | 0.377 [0.250, 0.523] | – | – | +0.166 [+0.051, +0.310] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.597 [0.449, 0.749] | – | 0.574 [0.449, 0.711] | – | – | +0.024 [-0.195, +0.229] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.485 [0.404, 0.591] | – | 0.574 [0.449, 0.711] | – | – | -0.088 [-0.246, +0.070] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.485 [0.393, 0.576] | – | 0.544 [0.390, 0.689] | – | – | -0.059 [-0.227, +0.108] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.418 [0.302, 0.524] | – | 0.529 [0.370, 0.678] | – | – | -0.112 [-0.306, +0.082] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.438 [0.322, 0.562] | – | 0.529 [0.384, 0.681] | – | – | -0.091 [-0.242, +0.043] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.421 [0.316, 0.525] | – | 0.515 [0.367, 0.672] | – | – | -0.094 [-0.311, +0.112] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.554 [0.458, 0.657] | – | 0.497 [0.388, 0.601] | – | – | +0.058 [-0.056, +0.187] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.441 [0.372, 0.497] | – | 0.510 [0.416, 0.603] | – | – | -0.069 [-0.211, +0.052] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.622 [0.550, 0.697] | – | 0.434 [0.340, 0.525] | – | – | +0.188 [+0.094, +0.280] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.563 [0.481, 0.654] | – | 0.414 [0.304, 0.524] | – | – | +0.149 [-0.016, +0.325] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.501 [0.413, 0.583] | – | 0.441 [0.347, 0.561] | – | – | +0.059 [-0.099, +0.185] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.434 [0.347, 0.536] | – | 0.414 [0.316, 0.535] | – | – | +0.021 [-0.151, +0.179] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.600 [0.544, 0.658] | – | 0.372 [0.280, 0.491] | – | – | +0.228 [+0.116, +0.326] | – | – |
| `v.end` | 89 / 291 | 145 | 0.463 [0.386, 0.544] | – | 0.455 [0.359, 0.569] | – | – | +0.008 [-0.132, +0.149] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.421 [0.316, 0.525]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.491, `m2.end` 0.600, `m3.end` 0.543, `m4.end` 0.421. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.q3`, `m3.t0`, `m3.end`, `p2.pre`, `v.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.491 [0.457, 0.522]; activation minus words -0.010 [-0.076, +0.048]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.522 [0.494, 0.557]; activation minus words +0.080 [-0.024, +0.180]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

