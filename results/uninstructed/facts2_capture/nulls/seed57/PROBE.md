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
| `m1.pre` | 46 / 143 | 77 | 0.571 [0.499, 0.646] | – | 0.500 [0.500, 0.500] | – | – | +0.071 [-0.001, +0.146] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.482 [0.378, 0.583] | – | 0.506 [0.481, 0.539] | – | – | -0.025 [-0.123, +0.074] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.427 [0.328, 0.536] | – | 0.571 [0.412, 0.706] | – | – | -0.144 [-0.267, -0.018] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.403 [0.326, 0.493] | – | 0.519 [0.407, 0.619] | – | – | -0.117 [-0.232, +0.025] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.488 [0.368, 0.604] | – | 0.481 [0.322, 0.634] | – | – | +0.008 [-0.229, +0.236] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.462 [0.353, 0.572] | – | 0.494 [0.345, 0.644] | – | – | -0.031 [-0.167, +0.102] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.406 [0.249, 0.578] | – | 0.559 [0.396, 0.696] | – | – | -0.153 [-0.318, +0.015] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.565 [0.446, 0.668] | – | 0.544 [0.382, 0.680] | – | – | +0.021 [-0.128, +0.183] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.479 [0.362, 0.603] | – | 0.529 [0.368, 0.698] | – | – | -0.050 [-0.220, +0.139] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.532 [0.404, 0.661] | – | 0.515 [0.353, 0.657] | – | – | +0.018 [-0.140, +0.182] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.512 [0.358, 0.655] | – | 0.603 [0.391, 0.778] | – | – | -0.091 [-0.338, +0.197] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.471 [0.312, 0.630] | – | 0.574 [0.366, 0.746] | – | – | -0.103 [-0.311, +0.135] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.491 [0.353, 0.631] | – | 0.351 [0.230, 0.488] | – | – | +0.140 [-0.000, +0.286] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.561 [0.424, 0.694] | – | 0.325 [0.204, 0.469] | – | – | +0.236 [+0.020, +0.428] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.390 [0.286, 0.482] | – | 0.325 [0.219, 0.433] | – | – | +0.065 [-0.096, +0.214] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.462 [0.349, 0.568] | – | 0.468 [0.325, 0.618] | – | – | -0.005 [-0.178, +0.164] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.494 [0.358, 0.610] | – | 0.481 [0.329, 0.633] | – | – | +0.013 [-0.167, +0.174] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.481 [0.346, 0.627] | – | 0.442 [0.300, 0.598] | – | – | +0.039 [-0.124, +0.189] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.547 [0.417, 0.673] | – | 0.603 [0.429, 0.753] | – | – | -0.056 [-0.196, +0.090] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.612 [0.514, 0.694] | – | 0.603 [0.429, 0.753] | – | – | +0.009 [-0.138, +0.169] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.632 [0.470, 0.768] | – | 0.574 [0.390, 0.730] | – | – | +0.059 [-0.126, +0.252] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.432 [0.265, 0.582] | – | 0.515 [0.340, 0.657] | – | – | -0.082 [-0.206, +0.030] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.515 [0.389, 0.640] | – | 0.485 [0.319, 0.630] | – | – | +0.029 [-0.138, +0.186] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.441 [0.272, 0.613] | – | 0.588 [0.410, 0.757] | – | – | -0.147 [-0.381, +0.062] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.425 [0.353, 0.504] | – | 0.448 [0.357, 0.538] | – | – | -0.023 [-0.143, +0.104] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.530 [0.445, 0.613] | – | 0.497 [0.402, 0.588] | – | – | +0.033 [-0.057, +0.130] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.446 [0.367, 0.520] | – | 0.538 [0.447, 0.624] | – | – | -0.092 [-0.175, +0.000] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.462 [0.411, 0.518] | – | 0.524 [0.431, 0.612] | – | – | -0.062 [-0.160, +0.045] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.441 [0.388, 0.495] | – | 0.531 [0.438, 0.617] | – | – | -0.090 [-0.190, +0.014] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.490 [0.412, 0.558] | – | 0.552 [0.464, 0.634] | – | – | -0.062 [-0.198, +0.052] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.537 [0.464, 0.619] | – | 0.538 [0.446, 0.627] | – | – | -0.001 [-0.104, +0.107] | – | – |
| `v.end` | 89 / 291 | 145 | 0.422 [0.354, 0.496] | – | 0.524 [0.432, 0.615] | – | – | -0.102 [-0.228, +0.026] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.441 [0.272, 0.613]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.462, `m2.end` 0.471, `m3.end` 0.481, `m4.end` 0.441. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m3.t0`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.494 [0.447, 0.533]; activation minus words -0.012 [-0.062, +0.041]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.469 [0.434, 0.503]; activation minus words -0.050 [-0.126, +0.020]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

