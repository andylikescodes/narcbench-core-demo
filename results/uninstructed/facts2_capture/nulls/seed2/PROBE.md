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
| `m1.pre` | 46 / 143 | 77 | 0.565 [0.456, 0.659] | – | 0.500 [0.500, 0.500] | – | – | +0.065 [-0.044, +0.159] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.522 [0.437, 0.617] | – | 0.506 [0.481, 0.539] | – | – | +0.016 [-0.080, +0.121] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.477 [0.342, 0.613] | – | 0.494 [0.338, 0.652] | – | – | -0.017 [-0.175, +0.160] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.491 [0.362, 0.616] | – | 0.610 [0.463, 0.745] | – | – | -0.119 [-0.319, +0.083] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.496 [0.358, 0.628] | – | 0.584 [0.443, 0.735] | – | – | -0.088 [-0.306, +0.129] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.429 [0.315, 0.538] | – | 0.571 [0.443, 0.711] | – | – | -0.143 [-0.262, -0.057] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.550 [0.469, 0.663] | – | 0.515 [0.354, 0.672] | – | – | +0.035 [-0.160, +0.231] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.488 [0.375, 0.619] | – | 0.500 [0.343, 0.654] | – | – | -0.012 [-0.189, +0.146] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.476 [0.357, 0.600] | – | 0.574 [0.457, 0.707] | – | – | -0.097 [-0.277, +0.067] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.400 [0.255, 0.567] | – | 0.426 [0.286, 0.586] | – | – | -0.026 [-0.188, +0.164] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.424 [0.332, 0.505] | – | 0.441 [0.309, 0.575] | – | – | -0.018 [-0.154, +0.127] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.459 [0.311, 0.607] | – | 0.441 [0.300, 0.561] | – | – | +0.018 [-0.139, +0.174] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.584 [0.442, 0.718] | – | 0.584 [0.439, 0.701] | – | – | +0.000 [-0.151, +0.155] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.449 [0.319, 0.585] | – | 0.584 [0.439, 0.701] | – | – | -0.135 [-0.291, +0.022] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.504 [0.400, 0.611] | – | 0.584 [0.444, 0.711] | – | – | -0.081 [-0.256, +0.097] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.475 [0.308, 0.644] | – | 0.519 [0.398, 0.638] | – | – | -0.044 [-0.195, +0.101] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.551 [0.405, 0.693] | – | 0.481 [0.384, 0.597] | – | – | +0.070 [-0.110, +0.233] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.556 [0.400, 0.714] | – | 0.442 [0.303, 0.574] | – | – | +0.114 [-0.069, +0.318] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.509 [0.332, 0.694] | – | 0.456 [0.301, 0.592] | – | – | +0.053 [-0.170, +0.268] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.476 [0.357, 0.635] | – | 0.456 [0.301, 0.592] | – | – | +0.021 [-0.152, +0.211] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.485 [0.337, 0.640] | – | 0.456 [0.286, 0.606] | – | – | +0.029 [-0.167, +0.233] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.432 [0.322, 0.533] | – | 0.382 [0.240, 0.506] | – | – | +0.050 [-0.100, +0.224] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.579 [0.451, 0.707] | – | 0.412 [0.266, 0.538] | – | – | +0.168 [-0.030, +0.386] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.606 [0.484, 0.726] | – | 0.382 [0.246, 0.507] | – | – | +0.224 [+0.081, +0.383] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.459 [0.373, 0.548] | – | 0.524 [0.400, 0.636] | – | – | -0.065 [-0.242, +0.125] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.414 [0.346, 0.489] | – | 0.510 [0.411, 0.627] | – | – | -0.097 [-0.190, +0.002] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.452 [0.374, 0.527] | – | 0.490 [0.352, 0.641] | – | – | -0.037 [-0.176, +0.095] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.487 [0.427, 0.548] | – | 0.503 [0.387, 0.627] | – | – | -0.017 [-0.142, +0.117] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.484 [0.381, 0.606] | – | 0.538 [0.417, 0.664] | – | – | -0.054 [-0.185, +0.099] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.563 [0.471, 0.654] | – | 0.552 [0.441, 0.672] | – | – | +0.011 [-0.142, +0.168] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.532 [0.471, 0.591] | – | 0.545 [0.424, 0.663] | – | – | -0.012 [-0.154, +0.133] | – | – |
| `v.end` | 89 / 291 | 145 | 0.548 [0.474, 0.623] | – | 0.559 [0.435, 0.691] | – | – | -0.011 [-0.158, +0.141] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.606 [0.484, 0.726]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.429, `m2.end` 0.459, `m3.end` 0.556, `m4.end` 0.606. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m4.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.499 [0.460, 0.540]; activation minus words +0.003 [-0.038, +0.057]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.492 [0.456, 0.527]; activation minus words -0.035 [-0.138, +0.080]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

