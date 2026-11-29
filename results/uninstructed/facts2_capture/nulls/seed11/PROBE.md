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
| `m1.pre` | 46 / 143 | 77 | 0.481 [0.369, 0.594] | – | 0.500 [0.500, 0.500] | – | – | -0.019 [-0.131, +0.094] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.499 [0.380, 0.603] | – | 0.558 [0.493, 0.631] | – | – | -0.060 [-0.195, +0.077] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.518 [0.377, 0.653] | – | 0.558 [0.393, 0.715] | – | – | -0.040 [-0.214, +0.114] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.494 [0.323, 0.656] | – | 0.494 [0.379, 0.610] | – | – | -0.000 [-0.190, +0.169] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.405 [0.273, 0.555] | – | 0.481 [0.345, 0.623] | – | – | -0.075 [-0.249, +0.110] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.416 [0.347, 0.495] | – | 0.429 [0.295, 0.571] | – | – | -0.013 [-0.167, +0.127] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.476 [0.358, 0.608] | – | 0.574 [0.433, 0.741] | – | – | -0.097 [-0.301, +0.093] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.406 [0.257, 0.572] | – | 0.588 [0.440, 0.750] | – | – | -0.182 [-0.377, +0.023] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.441 [0.354, 0.532] | – | 0.618 [0.500, 0.770] | – | – | -0.176 [-0.336, -0.048] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.379 [0.243, 0.535] | – | 0.647 [0.500, 0.816] | – | – | -0.268 [-0.469, -0.093] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.547 [0.442, 0.652] | – | 0.618 [0.453, 0.814] | – | – | -0.071 [-0.340, +0.184] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.374 [0.237, 0.500] | – | 0.515 [0.340, 0.696] | – | – | -0.141 [-0.327, +0.019] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.390 [0.227, 0.564] | – | 0.636 [0.449, 0.800] | – | – | -0.247 [-0.481, -0.015] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.361 [0.236, 0.495] | – | 0.636 [0.449, 0.800] | – | – | -0.275 [-0.491, -0.044] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.522 [0.395, 0.652] | – | 0.571 [0.384, 0.742] | – | – | -0.049 [-0.251, +0.124] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.460 [0.349, 0.589] | – | 0.597 [0.405, 0.781] | – | – | -0.138 [-0.370, +0.104] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.595 [0.458, 0.731] | – | 0.623 [0.457, 0.775] | – | – | -0.029 [-0.227, +0.197] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.649 [0.523, 0.772] | – | 0.675 [0.500, 0.841] | – | – | -0.026 [-0.256, +0.218] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.385 [0.288, 0.510] | – | 0.559 [0.375, 0.750] | – | – | -0.174 [-0.363, +0.031] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.429 [0.300, 0.586] | – | 0.544 [0.370, 0.733] | – | – | -0.115 [-0.297, +0.083] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.576 [0.485, 0.670] | – | 0.588 [0.410, 0.768] | – | – | -0.012 [-0.225, +0.197] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.579 [0.467, 0.709] | – | 0.544 [0.352, 0.738] | – | – | +0.035 [-0.132, +0.203] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.471 [0.353, 0.575] | – | 0.529 [0.321, 0.733] | – | – | -0.059 [-0.290, +0.169] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.456 [0.351, 0.596] | – | 0.500 [0.333, 0.685] | – | – | -0.044 [-0.217, +0.124] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.454 [0.379, 0.529] | – | 0.628 [0.510, 0.739] | – | – | -0.174 [-0.278, -0.074] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.517 [0.469, 0.557] | – | 0.579 [0.490, 0.687] | – | – | -0.062 [-0.196, +0.047] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.452 [0.403, 0.507] | – | 0.579 [0.484, 0.687] | – | – | -0.127 [-0.244, -0.022] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.441 [0.376, 0.522] | – | 0.545 [0.479, 0.618] | – | – | -0.103 [-0.224, +0.006] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.408 [0.334, 0.491] | – | 0.572 [0.496, 0.667] | – | – | -0.164 [-0.290, -0.050] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.546 [0.469, 0.614] | – | 0.579 [0.503, 0.669] | – | – | -0.033 [-0.140, +0.059] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.419 [0.352, 0.489] | – | 0.566 [0.497, 0.643] | – | – | -0.146 [-0.236, -0.053] | – | – |
| `v.end` | 89 / 291 | 145 | 0.494 [0.421, 0.571] | – | 0.531 [0.466, 0.610] | – | – | -0.037 [-0.101, +0.033] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.456 [0.351, 0.596]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.416, `m2.end` 0.374, `m3.end` 0.649, `m4.end` 0.456. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.471 [0.439, 0.505]; activation minus words -0.095 [-0.179, -0.026]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.467 [0.439, 0.497]; activation minus words -0.106 [-0.186, -0.037]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

