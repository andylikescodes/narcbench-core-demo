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
| `m1.pre` | 46 / 143 | 77 | 0.529 [0.442, 0.619] | – | 0.500 [0.500, 0.500] | – | – | +0.029 [-0.058, +0.119] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.525 [0.385, 0.667] | – | 0.506 [0.463, 0.557] | – | – | +0.018 [-0.133, +0.171] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.457 [0.342, 0.576] | – | 0.571 [0.437, 0.710] | – | – | -0.114 [-0.283, +0.050] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.636 [0.516, 0.754] | – | 0.506 [0.386, 0.619] | – | – | +0.130 [-0.033, +0.281] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.616 [0.540, 0.694] | – | 0.532 [0.435, 0.627] | – | – | +0.083 [-0.033, +0.210] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.483 [0.373, 0.605] | – | 0.610 [0.491, 0.718] | – | – | -0.127 [-0.244, +0.004] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.529 [0.387, 0.667] | – | 0.456 [0.269, 0.623] | – | – | +0.074 [-0.137, +0.290] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.606 [0.481, 0.748] | – | 0.456 [0.269, 0.623] | – | – | +0.150 [-0.055, +0.377] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.453 [0.341, 0.589] | – | 0.544 [0.339, 0.725] | – | – | -0.091 [-0.288, +0.137] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.521 [0.372, 0.689] | – | 0.471 [0.314, 0.644] | – | – | +0.050 [-0.109, +0.241] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.529 [0.412, 0.653] | – | 0.515 [0.373, 0.644] | – | – | +0.015 [-0.165, +0.203] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.482 [0.344, 0.643] | – | 0.485 [0.359, 0.644] | – | – | -0.003 [-0.133, +0.135] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.421 [0.330, 0.520] | – | 0.597 [0.468, 0.721] | – | – | -0.177 [-0.311, -0.049] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.439 [0.354, 0.532] | – | 0.623 [0.489, 0.753] | – | – | -0.184 [-0.323, -0.048] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.444 [0.337, 0.545] | – | 0.545 [0.404, 0.672] | – | – | -0.101 [-0.263, +0.049] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.481 [0.371, 0.600] | – | 0.584 [0.462, 0.701] | – | – | -0.104 [-0.281, +0.075] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.366 [0.239, 0.488] | – | 0.571 [0.453, 0.694] | – | – | -0.205 [-0.398, -0.030] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.361 [0.214, 0.498] | – | 0.571 [0.500, 0.633] | – | – | -0.210 [-0.390, -0.036] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.426 [0.262, 0.595] | – | 0.397 [0.204, 0.595] | – | – | +0.029 [-0.234, +0.292] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.574 [0.396, 0.722] | – | 0.397 [0.204, 0.595] | – | – | +0.176 [-0.004, +0.354] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.429 [0.318, 0.543] | – | 0.382 [0.203, 0.557] | – | – | +0.047 [-0.116, +0.227] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.476 [0.296, 0.618] | – | 0.412 [0.225, 0.603] | – | – | +0.065 [-0.200, +0.288] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.429 [0.306, 0.550] | – | 0.441 [0.255, 0.635] | – | – | -0.012 [-0.195, +0.190] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.306 [0.219, 0.381] | – | 0.397 [0.247, 0.556] | – | – | -0.091 [-0.252, +0.063] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.524 [0.406, 0.632] | – | 0.524 [0.417, 0.635] | – | – | -0.000 [-0.123, +0.127] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.465 [0.375, 0.536] | – | 0.510 [0.384, 0.624] | – | – | -0.046 [-0.136, +0.045] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.530 [0.447, 0.635] | – | 0.497 [0.387, 0.612] | – | – | +0.033 [-0.121, +0.213] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.683 [0.609, 0.764] | – | 0.483 [0.384, 0.593] | – | – | +0.200 [+0.057, +0.344] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.566 [0.475, 0.644] | – | 0.483 [0.390, 0.589] | – | – | +0.083 [-0.045, +0.198] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.537 [0.462, 0.618] | – | 0.483 [0.397, 0.585] | – | – | +0.054 [-0.098, +0.202] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.557 [0.492, 0.624] | – | 0.462 [0.367, 0.576] | – | – | +0.095 [-0.068, +0.234] | – | – |
| `v.end` | 89 / 291 | 145 | 0.537 [0.452, 0.610] | – | 0.476 [0.383, 0.583] | – | – | +0.061 [-0.055, +0.174] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.306 [0.219, 0.381]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.483, `m2.end` 0.482, `m3.end` 0.361, `m4.end` 0.306. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `p2.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.480 [0.442, 0.522]; activation minus words -0.023 [-0.103, +0.072]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.550 [0.500, 0.595]; activation minus words +0.060 [-0.052, +0.148]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

