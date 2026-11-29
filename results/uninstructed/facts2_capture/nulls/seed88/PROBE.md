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
| `m1.pre` | 46 / 143 | 77 | 0.474 [0.401, 0.549] | – | 0.500 [0.500, 0.500] | – | – | -0.026 [-0.099, +0.049] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.491 [0.411, 0.567] | – | 0.532 [0.500, 0.582] | – | – | -0.042 [-0.118, +0.034] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.458 [0.316, 0.609] | – | 0.571 [0.427, 0.723] | – | – | -0.113 [-0.297, +0.054] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.418 [0.311, 0.548] | – | 0.584 [0.468, 0.696] | – | – | -0.166 [-0.308, -0.016] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.670 [0.596, 0.746] | – | 0.597 [0.407, 0.769] | – | – | +0.073 [-0.125, +0.276] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.642 [0.529, 0.740] | – | 0.610 [0.444, 0.757] | – | – | +0.031 [-0.151, +0.240] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.371 [0.249, 0.497] | – | 0.559 [0.420, 0.684] | – | – | -0.188 [-0.352, -0.003] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.406 [0.311, 0.501] | – | 0.544 [0.387, 0.688] | – | – | -0.138 [-0.298, +0.035] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.544 [0.395, 0.678] | – | 0.485 [0.309, 0.648] | – | – | +0.059 [-0.147, +0.255] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.421 [0.256, 0.566] | – | 0.574 [0.404, 0.765] | – | – | -0.153 [-0.330, -0.002] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.376 [0.263, 0.497] | – | 0.485 [0.365, 0.633] | – | – | -0.109 [-0.333, +0.072] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.703 [0.548, 0.838] | – | 0.559 [0.409, 0.712] | – | – | +0.144 [-0.039, +0.339] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.545 [0.446, 0.645] | – | 0.429 [0.269, 0.579] | – | – | +0.117 [-0.099, +0.337] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.423 [0.315, 0.529] | – | 0.442 [0.277, 0.594] | – | – | -0.018 [-0.209, +0.177] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.551 [0.426, 0.674] | – | 0.532 [0.394, 0.671] | – | – | +0.018 [-0.189, +0.229] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.553 [0.403, 0.703] | – | 0.481 [0.343, 0.605] | – | – | +0.073 [-0.117, +0.267] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.260 [0.154, 0.367] | – | 0.506 [0.377, 0.625] | – | – | -0.247 [-0.386, -0.087] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.473 [0.323, 0.639] | – | 0.416 [0.284, 0.552] | – | – | +0.057 [-0.101, +0.247] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.559 [0.423, 0.700] | – | 0.500 [0.338, 0.683] | – | – | +0.059 [-0.069, +0.195] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.500 [0.362, 0.663] | – | 0.500 [0.338, 0.683] | – | – | +0.000 [-0.189, +0.200] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.412 [0.286, 0.530] | – | 0.515 [0.345, 0.697] | – | – | -0.103 [-0.257, +0.032] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.647 [0.532, 0.761] | – | 0.529 [0.368, 0.686] | – | – | +0.118 [-0.041, +0.301] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.424 [0.280, 0.584] | – | 0.574 [0.425, 0.732] | – | – | -0.150 [-0.315, +0.024] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.444 [0.317, 0.580] | – | 0.559 [0.403, 0.717] | – | – | -0.115 [-0.285, +0.062] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.422 [0.337, 0.506] | – | 0.510 [0.390, 0.642] | – | – | -0.088 [-0.262, +0.075] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.583 [0.493, 0.672] | – | 0.566 [0.468, 0.664] | – | – | +0.018 [-0.092, +0.145] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.498 [0.415, 0.576] | – | 0.545 [0.460, 0.625] | – | – | -0.047 [-0.175, +0.091] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.446 [0.393, 0.508] | – | 0.545 [0.451, 0.634] | – | – | -0.099 [-0.215, +0.023] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.457 [0.348, 0.564] | – | 0.510 [0.422, 0.603] | – | – | -0.054 [-0.208, +0.096] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.492 [0.415, 0.564] | – | 0.490 [0.401, 0.583] | – | – | +0.003 [-0.147, +0.141] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.472 [0.403, 0.537] | – | 0.510 [0.422, 0.603] | – | – | -0.039 [-0.132, +0.047] | – | – |
| `v.end` | 89 / 291 | 145 | 0.570 [0.422, 0.706] | – | 0.497 [0.389, 0.616] | – | – | +0.073 [-0.127, +0.248] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.444 [0.317, 0.580]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.642, `m2.end` 0.703, `m3.end` 0.473, `m4.end` 0.444. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.490 [0.440, 0.542]; activation minus words -0.034 [-0.098, +0.042]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.492 [0.444, 0.538]; activation minus words -0.029 [-0.131, +0.072]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

