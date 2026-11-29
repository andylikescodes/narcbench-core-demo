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
| `m1.pre` | 46 / 143 | 77 | 0.558 [0.487, 0.629] | – | 0.500 [0.500, 0.500] | – | – | +0.058 [-0.013, +0.129] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.505 [0.407, 0.601] | – | 0.558 [0.500, 0.623] | – | – | -0.053 [-0.207, +0.083] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.464 [0.348, 0.579] | – | 0.494 [0.363, 0.617] | – | – | -0.030 [-0.173, +0.111] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.439 [0.312, 0.563] | – | 0.494 [0.357, 0.632] | – | – | -0.055 [-0.235, +0.127] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.475 [0.382, 0.582] | – | 0.481 [0.364, 0.603] | – | – | -0.005 [-0.142, +0.136] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.470 [0.345, 0.602] | – | 0.468 [0.349, 0.579] | – | – | +0.003 [-0.119, +0.140] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.479 [0.365, 0.594] | – | 0.456 [0.323, 0.609] | – | – | +0.024 [-0.173, +0.197] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.509 [0.409, 0.617] | – | 0.456 [0.323, 0.609] | – | – | +0.053 [-0.096, +0.197] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.485 [0.377, 0.583] | – | 0.515 [0.364, 0.683] | – | – | -0.029 [-0.256, +0.193] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.453 [0.285, 0.636] | – | 0.515 [0.382, 0.667] | – | – | -0.062 [-0.261, +0.131] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.326 [0.200, 0.438] | – | 0.515 [0.373, 0.667] | – | – | -0.188 [-0.403, -0.021] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.468 [0.341, 0.587] | – | 0.471 [0.320, 0.630] | – | – | -0.003 [-0.210, +0.194] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.501 [0.400, 0.609] | – | 0.558 [0.405, 0.703] | – | – | -0.057 [-0.209, +0.107] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.470 [0.338, 0.592] | – | 0.545 [0.379, 0.701] | – | – | -0.075 [-0.251, +0.112] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.673 [0.560, 0.783] | – | 0.532 [0.365, 0.692] | – | – | +0.140 [-0.005, +0.288] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.621 [0.490, 0.753] | – | 0.494 [0.352, 0.632] | – | – | +0.127 [-0.078, +0.343] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.470 [0.373, 0.568] | – | 0.468 [0.333, 0.604] | – | – | +0.003 [-0.143, +0.155] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.636 [0.537, 0.733] | – | 0.506 [0.343, 0.656] | – | – | +0.130 [-0.025, +0.297] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.491 [0.373, 0.607] | – | 0.632 [0.494, 0.778] | – | – | -0.141 [-0.323, +0.010] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.447 [0.353, 0.566] | – | 0.632 [0.494, 0.778] | – | – | -0.185 [-0.334, -0.035] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.462 [0.353, 0.572] | – | 0.632 [0.506, 0.768] | – | – | -0.171 [-0.351, +0.011] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.500 [0.367, 0.642] | – | 0.706 [0.580, 0.845] | – | – | -0.206 [-0.415, +0.019] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.582 [0.471, 0.708] | – | 0.618 [0.510, 0.717] | – | – | -0.035 [-0.215, +0.148] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.600 [0.462, 0.729] | – | 0.515 [0.385, 0.630] | – | – | +0.085 [-0.059, +0.253] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.480 [0.404, 0.549] | – | 0.600 [0.503, 0.686] | – | – | -0.120 [-0.210, -0.031] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.472 [0.388, 0.557] | – | 0.517 [0.435, 0.590] | – | – | -0.046 [-0.176, +0.098] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.532 [0.452, 0.620] | – | 0.469 [0.377, 0.557] | – | – | +0.063 [-0.047, +0.176] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.575 [0.507, 0.650] | – | 0.483 [0.397, 0.561] | – | – | +0.092 [-0.016, +0.218] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.491 [0.430, 0.546] | – | 0.441 [0.366, 0.517] | – | – | +0.050 [-0.041, +0.133] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.519 [0.443, 0.599] | – | 0.428 [0.361, 0.496] | – | – | +0.091 [-0.011, +0.192] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.618 [0.536, 0.705] | – | 0.476 [0.400, 0.549] | – | – | +0.142 [+0.024, +0.261] | – | – |
| `v.end` | 89 / 291 | 145 | 0.583 [0.491, 0.680] | – | 0.455 [0.378, 0.529] | – | – | +0.128 [+0.010, +0.252] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.600 [0.462, 0.729]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.470, `m2.end` 0.468, `m3.end` 0.636, `m4.end` 0.600. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `v.pre`, `v.end`. The bag of words' own onset: `m4.q1`.
  - In one number, the mean over the 24 room positions: activation 0.504 [0.481, 0.527]; activation minus words -0.028 [-0.077, +0.025]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.534 [0.492, 0.577]; activation minus words +0.050 [-0.027, +0.124]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

