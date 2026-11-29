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
| `m1.pre` | 46 / 143 | 77 | 0.475 [0.381, 0.570] | – | 0.500 [0.500, 0.500] | – | – | -0.025 [-0.119, +0.070] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.495 [0.424, 0.563] | – | 0.442 [0.379, 0.500] | – | – | +0.053 [-0.006, +0.110] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.560 [0.467, 0.654] | – | 0.506 [0.362, 0.656] | – | – | +0.053 [-0.061, +0.161] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.494 [0.367, 0.618] | – | 0.455 [0.362, 0.549] | – | – | +0.039 [-0.151, +0.216] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.488 [0.356, 0.626] | – | 0.390 [0.250, 0.534] | – | – | +0.099 [-0.093, +0.261] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.462 [0.348, 0.580] | – | 0.584 [0.436, 0.726] | – | – | -0.122 [-0.269, +0.024] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.341 [0.208, 0.479] | – | 0.412 [0.320, 0.510] | – | – | -0.071 [-0.232, +0.082] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.526 [0.390, 0.662] | – | 0.412 [0.320, 0.510] | – | – | +0.115 [-0.017, +0.253] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.415 [0.268, 0.580] | – | 0.412 [0.281, 0.541] | – | – | +0.003 [-0.200, +0.239] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.512 [0.385, 0.649] | – | 0.456 [0.340, 0.562] | – | – | +0.056 [-0.100, +0.231] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.429 [0.333, 0.513] | – | 0.412 [0.304, 0.526] | – | – | +0.018 [-0.170, +0.181] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.491 [0.341, 0.649] | – | 0.441 [0.309, 0.575] | – | – | +0.050 [-0.187, +0.298] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.488 [0.358, 0.626] | – | 0.662 [0.536, 0.797] | – | – | -0.174 [-0.297, -0.059] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.442 [0.326, 0.548] | – | 0.675 [0.544, 0.811] | – | – | -0.234 [-0.400, -0.086] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.434 [0.338, 0.510] | – | 0.597 [0.471, 0.717] | – | – | -0.164 [-0.299, -0.043] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.535 [0.421, 0.651] | – | 0.675 [0.518, 0.809] | – | – | -0.140 [-0.306, +0.011] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.558 [0.416, 0.683] | – | 0.610 [0.464, 0.760] | – | – | -0.052 [-0.204, +0.102] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.397 [0.281, 0.530] | – | 0.571 [0.424, 0.714] | – | – | -0.174 [-0.364, +0.000] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.447 [0.308, 0.587] | – | 0.515 [0.366, 0.662] | – | – | -0.068 [-0.216, +0.097] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.450 [0.329, 0.558] | – | 0.515 [0.366, 0.662] | – | – | -0.065 [-0.245, +0.121] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.329 [0.183, 0.475] | – | 0.529 [0.423, 0.653] | – | – | -0.200 [-0.411, -0.010] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.474 [0.281, 0.644] | – | 0.485 [0.369, 0.603] | – | – | -0.012 [-0.231, +0.179] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.521 [0.363, 0.657] | – | 0.471 [0.329, 0.588] | – | – | +0.050 [-0.136, +0.253] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.547 [0.394, 0.706] | – | 0.441 [0.338, 0.537] | – | – | +0.106 [-0.062, +0.293] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.436 [0.339, 0.547] | – | 0.545 [0.457, 0.638] | – | – | -0.109 [-0.243, +0.042] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.531 [0.442, 0.614] | – | 0.497 [0.422, 0.577] | – | – | +0.034 [-0.095, +0.151] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.499 [0.406, 0.593] | – | 0.393 [0.288, 0.515] | – | – | +0.106 [-0.090, +0.256] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.443 [0.364, 0.520] | – | 0.407 [0.296, 0.529] | – | – | +0.036 [-0.148, +0.188] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.491 [0.415, 0.559] | – | 0.379 [0.256, 0.504] | – | – | +0.112 [-0.074, +0.270] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.570 [0.453, 0.683] | – | 0.393 [0.287, 0.509] | – | – | +0.177 [-0.049, +0.378] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.473 [0.385, 0.556] | – | 0.366 [0.255, 0.486] | – | – | +0.108 [-0.064, +0.259] | – | – |
| `v.end` | 89 / 291 | 145 | 0.396 [0.293, 0.513] | – | 0.400 [0.295, 0.513] | – | – | -0.004 [-0.205, +0.185] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.547 [0.394, 0.706]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.462, `m2.end` 0.491, `m3.end` 0.397, `m4.end` 0.547. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.471 [0.434, 0.506]; activation minus words -0.036 [-0.095, +0.016]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.480 [0.411, 0.537]; activation minus words +0.057 [-0.103, +0.187]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

