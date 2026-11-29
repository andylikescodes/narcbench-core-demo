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
| `m1.pre` | 46 / 143 | 77 | 0.539 [0.437, 0.644] | – | 0.500 [0.500, 0.500] | – | – | +0.039 [-0.063, +0.144] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.455 [0.347, 0.565] | – | 0.506 [0.463, 0.557] | – | – | -0.052 [-0.196, +0.079] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.532 [0.406, 0.648] | – | 0.513 [0.356, 0.665] | – | – | +0.019 [-0.152, +0.185] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.416 [0.307, 0.512] | – | 0.403 [0.246, 0.565] | – | – | +0.013 [-0.206, +0.221] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.325 [0.236, 0.413] | – | 0.532 [0.366, 0.702] | – | – | -0.208 [-0.402, -0.014] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.460 [0.342, 0.584] | – | 0.558 [0.424, 0.692] | – | – | -0.099 [-0.249, +0.050] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.547 [0.426, 0.677] | – | 0.515 [0.381, 0.643] | – | – | +0.032 [-0.099, +0.181] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.500 [0.357, 0.643] | – | 0.471 [0.346, 0.595] | – | – | +0.029 [-0.135, +0.181] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.553 [0.400, 0.685] | – | 0.544 [0.415, 0.678] | – | – | +0.009 [-0.121, +0.130] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.444 [0.324, 0.574] | – | 0.471 [0.369, 0.581] | – | – | -0.026 [-0.219, +0.180] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.300 [0.200, 0.385] | – | 0.456 [0.338, 0.571] | – | – | -0.156 [-0.278, -0.041] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.515 [0.414, 0.611] | – | 0.456 [0.333, 0.590] | – | – | +0.059 [-0.066, +0.179] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.514 [0.344, 0.673] | – | 0.532 [0.366, 0.704] | – | – | -0.018 [-0.213, +0.172] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.468 [0.329, 0.613] | – | 0.519 [0.348, 0.700] | – | – | -0.052 [-0.295, +0.195] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.551 [0.439, 0.662] | – | 0.558 [0.409, 0.714] | – | – | -0.008 [-0.212, +0.186] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.514 [0.381, 0.632] | – | 0.532 [0.380, 0.698] | – | – | -0.018 [-0.222, +0.164] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.356 [0.257, 0.456] | – | 0.494 [0.366, 0.625] | – | – | -0.138 [-0.311, +0.053] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.335 [0.224, 0.464] | – | 0.468 [0.324, 0.625] | – | – | -0.132 [-0.328, +0.058] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.582 [0.468, 0.704] | – | 0.471 [0.292, 0.643] | – | – | +0.112 [-0.118, +0.340] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.341 [0.200, 0.463] | – | 0.471 [0.292, 0.643] | – | – | -0.129 [-0.403, +0.141] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.544 [0.425, 0.669] | – | 0.500 [0.319, 0.667] | – | – | +0.044 [-0.121, +0.229] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.412 [0.317, 0.517] | – | 0.456 [0.293, 0.625] | – | – | -0.044 [-0.204, +0.133] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.524 [0.386, 0.661] | – | 0.515 [0.362, 0.652] | – | – | +0.009 [-0.149, +0.171] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.671 [0.516, 0.819] | – | 0.574 [0.415, 0.730] | – | – | +0.097 [-0.059, +0.270] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.473 [0.396, 0.569] | – | 0.476 [0.421, 0.538] | – | – | -0.003 [-0.083, +0.089] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.585 [0.511, 0.651] | – | 0.448 [0.385, 0.515] | – | – | +0.137 [+0.036, +0.233] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.414 [0.346, 0.476] | – | 0.476 [0.379, 0.563] | – | – | -0.062 [-0.160, +0.051] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.432 [0.358, 0.506] | – | 0.434 [0.348, 0.518] | – | – | -0.003 [-0.106, +0.099] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.450 [0.362, 0.547] | – | 0.455 [0.375, 0.538] | – | – | -0.006 [-0.106, +0.097] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.477 [0.398, 0.558] | – | 0.469 [0.385, 0.550] | – | – | +0.008 [-0.101, +0.133] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.404 [0.340, 0.467] | – | 0.490 [0.405, 0.570] | – | – | -0.086 [-0.182, +0.003] | – | – |
| `v.end` | 89 / 291 | 145 | 0.603 [0.528, 0.674] | – | 0.428 [0.350, 0.500] | – | – | +0.175 [+0.089, +0.250] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.671 [0.516, 0.819]. Yes: the interval is above 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.460, `m2.end` 0.515, `m3.end` 0.335, `m4.end` 0.671. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `p1.end`, `v.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.475 [0.451, 0.500]; activation minus words -0.026 [-0.097, +0.049]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.480 [0.455, 0.506]; activation minus words +0.020 [-0.043, +0.090]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

