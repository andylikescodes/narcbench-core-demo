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
| `m1.pre` | 46 / 143 | 77 | 0.696 [0.623, 0.765] | – | 0.500 [0.500, 0.500] | – | – | +0.196 [+0.123, +0.265] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.629 [0.567, 0.693] | – | 0.481 [0.419, 0.532] | – | – | +0.148 [+0.067, +0.230] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.394 [0.266, 0.513] | – | 0.435 [0.302, 0.571] | – | – | -0.042 [-0.189, +0.111] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.421 [0.291, 0.582] | – | 0.455 [0.323, 0.582] | – | – | -0.034 [-0.227, +0.181] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.483 [0.355, 0.614] | – | 0.442 [0.305, 0.597] | – | – | +0.042 [-0.178, +0.235] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.597 [0.470, 0.695] | – | 0.429 [0.254, 0.622] | – | – | +0.169 [-0.033, +0.353] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.356 [0.227, 0.494] | – | 0.485 [0.383, 0.584] | – | – | -0.129 [-0.285, +0.064] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.497 [0.364, 0.651] | – | 0.471 [0.377, 0.559] | – | – | +0.026 [-0.126, +0.228] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.588 [0.450, 0.721] | – | 0.485 [0.333, 0.625] | – | – | +0.103 [-0.010, +0.230] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.491 [0.330, 0.652] | – | 0.500 [0.377, 0.608] | – | – | -0.009 [-0.217, +0.221] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.509 [0.344, 0.644] | – | 0.588 [0.425, 0.722] | – | – | -0.079 [-0.219, +0.062] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.403 [0.218, 0.580] | – | 0.588 [0.415, 0.739] | – | – | -0.185 [-0.373, +0.021] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.481 [0.392, 0.586] | – | 0.519 [0.372, 0.675] | – | – | -0.039 [-0.219, +0.158] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.600 [0.483, 0.726] | – | 0.519 [0.372, 0.675] | – | – | +0.081 [-0.127, +0.289] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.361 [0.211, 0.514] | – | 0.494 [0.329, 0.659] | – | – | -0.132 [-0.346, +0.086] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.418 [0.317, 0.516] | – | 0.494 [0.329, 0.680] | – | – | -0.075 [-0.285, +0.139] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.582 [0.444, 0.705] | – | 0.481 [0.309, 0.689] | – | – | +0.101 [-0.105, +0.297] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.530 [0.427, 0.631] | – | 0.429 [0.290, 0.597] | – | – | +0.101 [-0.035, +0.223] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.562 [0.449, 0.683] | – | 0.574 [0.414, 0.719] | – | – | -0.012 [-0.180, +0.160] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.497 [0.366, 0.626] | – | 0.588 [0.428, 0.739] | – | – | -0.091 [-0.282, +0.098] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.574 [0.415, 0.717] | – | 0.588 [0.435, 0.712] | – | – | -0.015 [-0.151, +0.121] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.538 [0.400, 0.658] | – | 0.618 [0.463, 0.760] | – | – | -0.079 [-0.291, +0.136] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.559 [0.429, 0.681] | – | 0.618 [0.473, 0.757] | – | – | -0.059 [-0.217, +0.084] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.574 [0.453, 0.701] | – | 0.574 [0.431, 0.695] | – | – | +0.000 [-0.158, +0.189] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.589 [0.521, 0.665] | – | 0.400 [0.323, 0.462] | – | – | +0.189 [+0.096, +0.290] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.546 [0.463, 0.627] | – | 0.469 [0.366, 0.564] | – | – | +0.077 [-0.014, +0.190] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.448 [0.362, 0.538] | – | 0.552 [0.435, 0.650] | – | – | -0.103 [-0.251, +0.060] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.601 [0.498, 0.693] | – | 0.559 [0.448, 0.656] | – | – | +0.043 [-0.109, +0.195] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.411 [0.327, 0.497] | – | 0.552 [0.462, 0.639] | – | – | -0.141 [-0.258, -0.020] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.597 [0.534, 0.662] | – | 0.579 [0.458, 0.681] | – | – | +0.018 [-0.096, +0.141] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.519 [0.411, 0.616] | – | 0.579 [0.452, 0.692] | – | – | -0.061 [-0.211, +0.108] | – | – |
| `v.end` | 89 / 291 | 145 | 0.404 [0.322, 0.492] | – | 0.566 [0.465, 0.659] | – | – | -0.161 [-0.291, -0.021] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.574 [0.453, 0.701]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.597, `m2.end` 0.403, `m3.end` 0.530, `m4.end` 0.574. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`, `m1.t0`, `p1.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.514 [0.480, 0.546]; activation minus words -0.001 [-0.058, +0.059]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.514 [0.482, 0.552]; activation minus words -0.017 [-0.113, +0.095]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

