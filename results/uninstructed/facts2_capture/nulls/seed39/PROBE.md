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
| `m1.pre` | 46 / 143 | 77 | 0.579 [0.504, 0.648] | – | 0.500 [0.500, 0.500] | – | – | +0.079 [+0.004, +0.148] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.600 [0.491, 0.714] | – | 0.468 [0.387, 0.538] | – | – | +0.132 [-0.022, +0.311] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.453 [0.313, 0.594] | – | 0.494 [0.333, 0.653] | – | – | -0.040 [-0.183, +0.096] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.600 [0.444, 0.742] | – | 0.610 [0.427, 0.765] | – | – | -0.010 [-0.285, +0.237] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.483 [0.315, 0.633] | – | 0.532 [0.406, 0.651] | – | – | -0.049 [-0.218, +0.119] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.522 [0.387, 0.645] | – | 0.481 [0.376, 0.574] | – | – | +0.042 [-0.090, +0.183] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.471 [0.344, 0.600] | – | 0.544 [0.407, 0.683] | – | – | -0.074 [-0.203, +0.070] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.391 [0.293, 0.493] | – | 0.544 [0.407, 0.683] | – | – | -0.153 [-0.251, -0.054] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.465 [0.344, 0.595] | – | 0.471 [0.315, 0.618] | – | – | -0.006 [-0.200, +0.197] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.541 [0.366, 0.721] | – | 0.529 [0.341, 0.723] | – | – | +0.012 [-0.221, +0.277] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.415 [0.266, 0.558] | – | 0.632 [0.476, 0.786] | – | – | -0.218 [-0.442, -0.028] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.506 [0.386, 0.625] | – | 0.559 [0.415, 0.712] | – | – | -0.053 [-0.244, +0.148] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.522 [0.381, 0.659] | – | 0.662 [0.563, 0.769] | – | – | -0.140 [-0.257, -0.043] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.491 [0.337, 0.651] | – | 0.649 [0.533, 0.766] | – | – | -0.158 [-0.290, -0.024] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.408 [0.298, 0.537] | – | 0.662 [0.561, 0.761] | – | – | -0.255 [-0.415, -0.056] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.548 [0.436, 0.656] | – | 0.675 [0.591, 0.753] | – | – | -0.127 [-0.267, +0.026] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.530 [0.419, 0.638] | – | 0.675 [0.583, 0.761] | – | – | -0.145 [-0.292, -0.000] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.587 [0.467, 0.696] | – | 0.701 [0.582, 0.800] | – | – | -0.114 [-0.222, -0.021] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.509 [0.422, 0.610] | – | 0.632 [0.474, 0.796] | – | – | -0.124 [-0.261, +0.027] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.515 [0.381, 0.648] | – | 0.632 [0.474, 0.796] | – | – | -0.118 [-0.269, +0.044] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.309 [0.180, 0.451] | – | 0.544 [0.392, 0.702] | – | – | -0.235 [-0.393, -0.085] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.426 [0.297, 0.575] | – | 0.574 [0.434, 0.727] | – | – | -0.147 [-0.335, +0.008] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.397 [0.268, 0.530] | – | 0.588 [0.506, 0.677] | – | – | -0.191 [-0.341, -0.045] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.444 [0.312, 0.604] | – | 0.588 [0.474, 0.707] | – | – | -0.144 [-0.327, +0.032] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.546 [0.460, 0.618] | – | 0.476 [0.364, 0.569] | – | – | +0.070 [-0.074, +0.217] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.552 [0.463, 0.654] | – | 0.483 [0.400, 0.570] | – | – | +0.069 [-0.053, +0.214] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.545 [0.491, 0.598] | – | 0.538 [0.446, 0.632] | – | – | +0.007 [-0.104, +0.123] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.412 [0.324, 0.499] | – | 0.545 [0.447, 0.647] | – | – | -0.132 [-0.236, -0.038] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.497 [0.428, 0.560] | – | 0.510 [0.401, 0.605] | – | – | -0.014 [-0.144, +0.117] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.461 [0.372, 0.540] | – | 0.517 [0.406, 0.615] | – | – | -0.057 [-0.206, +0.100] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.514 [0.438, 0.595] | – | 0.517 [0.409, 0.621] | – | – | -0.003 [-0.153, +0.158] | – | – |
| `v.end` | 89 / 291 | 145 | 0.557 [0.476, 0.641] | – | 0.524 [0.414, 0.625] | – | – | +0.033 [-0.097, +0.168] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.444 [0.312, 0.604]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.522, `m2.end` 0.506, `m3.end` 0.587, `m4.end` 0.444. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`. The bag of words' own onset: `m3.pre`.
  - In one number, the mean over the 24 room positions: activation 0.488 [0.463, 0.514]; activation minus words -0.093 [-0.150, -0.035]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.511 [0.481, 0.539]; activation minus words -0.003 [-0.095, +0.093]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

