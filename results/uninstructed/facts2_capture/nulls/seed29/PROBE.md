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
| `m1.pre` | 46 / 143 | 77 | 0.583 [0.485, 0.666] | – | 0.500 [0.500, 0.500] | – | – | +0.083 [-0.015, +0.166] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.619 [0.518, 0.706] | – | 0.506 [0.481, 0.539] | – | – | +0.113 [+0.010, +0.201] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.506 [0.365, 0.643] | – | 0.468 [0.299, 0.634] | – | – | +0.039 [-0.152, +0.235] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.623 [0.475, 0.773] | – | 0.532 [0.391, 0.673] | – | – | +0.091 [-0.069, +0.233] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.574 [0.447, 0.693] | – | 0.649 [0.530, 0.767] | – | – | -0.075 [-0.203, +0.041] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.631 [0.533, 0.722] | – | 0.701 [0.590, 0.813] | – | – | -0.070 [-0.188, +0.047] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.488 [0.331, 0.642] | – | 0.529 [0.333, 0.667] | – | – | -0.041 [-0.206, +0.159] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.409 [0.283, 0.523] | – | 0.529 [0.333, 0.667] | – | – | -0.121 [-0.255, +0.054] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.403 [0.313, 0.504] | – | 0.529 [0.349, 0.662] | – | – | -0.126 [-0.296, +0.090] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.521 [0.377, 0.640] | – | 0.515 [0.311, 0.667] | – | – | +0.006 [-0.152, +0.210] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.409 [0.244, 0.575] | – | 0.471 [0.346, 0.586] | – | – | -0.062 [-0.266, +0.149] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.429 [0.297, 0.553] | – | 0.529 [0.384, 0.650] | – | – | -0.100 [-0.267, +0.072] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.665 [0.532, 0.792] | – | 0.506 [0.372, 0.622] | – | – | +0.158 [+0.014, +0.326] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.743 [0.582, 0.856] | – | 0.519 [0.383, 0.646] | – | – | +0.223 [+0.088, +0.352] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.519 [0.388, 0.668] | – | 0.519 [0.382, 0.641] | – | – | +0.000 [-0.179, +0.200] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.478 [0.325, 0.621] | – | 0.442 [0.315, 0.549] | – | – | +0.036 [-0.159, +0.210] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.408 [0.257, 0.571] | – | 0.390 [0.250, 0.527] | – | – | +0.018 [-0.196, +0.261] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.530 [0.421, 0.633] | – | 0.403 [0.250, 0.559] | – | – | +0.127 [+0.024, +0.251] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.600 [0.463, 0.731] | – | 0.647 [0.475, 0.779] | – | – | -0.047 [-0.224, +0.160] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.491 [0.386, 0.586] | – | 0.632 [0.466, 0.766] | – | – | -0.141 [-0.276, +0.008] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.556 [0.458, 0.678] | – | 0.603 [0.417, 0.750] | – | – | -0.047 [-0.218, +0.170] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.544 [0.423, 0.670] | – | 0.588 [0.421, 0.721] | – | – | -0.044 [-0.244, +0.179] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.576 [0.450, 0.699] | – | 0.588 [0.419, 0.722] | – | – | -0.012 [-0.180, +0.192] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.474 [0.356, 0.621] | – | 0.603 [0.426, 0.733] | – | – | -0.129 [-0.318, +0.139] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.428 [0.336, 0.513] | – | 0.545 [0.444, 0.642] | – | – | -0.117 [-0.248, -0.001] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.474 [0.383, 0.562] | – | 0.538 [0.432, 0.638] | – | – | -0.063 [-0.193, +0.060] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.509 [0.440, 0.580] | – | 0.517 [0.412, 0.607] | – | – | -0.008 [-0.126, +0.122] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.526 [0.456, 0.600] | – | 0.545 [0.468, 0.614] | – | – | -0.019 [-0.113, +0.076] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.592 [0.525, 0.655] | – | 0.538 [0.458, 0.608] | – | – | +0.054 [-0.022, +0.135] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.497 [0.412, 0.567] | – | 0.552 [0.470, 0.633] | – | – | -0.055 [-0.200, +0.081] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.566 [0.501, 0.641] | – | 0.545 [0.478, 0.607] | – | – | +0.021 [-0.066, +0.121] | – | – |
| `v.end` | 89 / 291 | 145 | 0.513 [0.405, 0.613] | – | 0.566 [0.492, 0.631] | – | – | -0.052 [-0.138, +0.037] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.474 [0.356, 0.621]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.631, `m2.end` 0.429, `m3.end` 0.530, `m4.end` 0.474. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.t0`, `m3.pre`, `m3.t0`, `m3.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.533 [0.494, 0.564]; activation minus words -0.005 [-0.067, +0.069]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.513 [0.482, 0.537]; activation minus words -0.030 [-0.101, +0.044]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

