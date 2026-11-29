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
| `m1.pre` | 46 / 143 | 77 | 0.555 [0.487, 0.618] | – | 0.500 [0.500, 0.500] | – | – | +0.055 [-0.013, +0.118] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.526 [0.405, 0.645] | – | 0.506 [0.463, 0.557] | – | – | +0.019 [-0.113, +0.156] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.416 [0.274, 0.573] | – | 0.286 [0.175, 0.415] | – | – | +0.130 [-0.045, +0.310] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.668 [0.586, 0.765] | – | 0.481 [0.372, 0.600] | – | – | +0.187 [+0.047, +0.318] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.416 [0.295, 0.541] | – | 0.597 [0.456, 0.753] | – | – | -0.182 [-0.397, +0.030] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.525 [0.371, 0.676] | – | 0.532 [0.380, 0.683] | – | – | -0.008 [-0.173, +0.144] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.435 [0.285, 0.567] | – | 0.412 [0.250, 0.567] | – | – | +0.024 [-0.210, +0.254] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.462 [0.315, 0.617] | – | 0.426 [0.267, 0.581] | – | – | +0.035 [-0.154, +0.243] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.544 [0.405, 0.655] | – | 0.353 [0.170, 0.538] | – | – | +0.191 [-0.058, +0.423] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.526 [0.341, 0.681] | – | 0.338 [0.175, 0.488] | – | – | +0.188 [-0.043, +0.391] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.547 [0.395, 0.684] | – | 0.485 [0.304, 0.645] | – | – | +0.062 [-0.170, +0.306] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.553 [0.404, 0.677] | – | 0.456 [0.274, 0.635] | – | – | +0.097 [-0.077, +0.272] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.397 [0.278, 0.505] | – | 0.584 [0.458, 0.726] | – | – | -0.187 [-0.370, -0.021] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.475 [0.356, 0.595] | – | 0.571 [0.429, 0.724] | – | – | -0.096 [-0.247, +0.041] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.496 [0.418, 0.583] | – | 0.519 [0.417, 0.627] | – | – | -0.023 [-0.136, +0.094] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.509 [0.354, 0.651] | – | 0.532 [0.426, 0.620] | – | – | -0.023 [-0.203, +0.135] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.561 [0.418, 0.700] | – | 0.494 [0.395, 0.574] | – | – | +0.068 [-0.047, +0.182] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.483 [0.362, 0.610] | – | 0.506 [0.350, 0.656] | – | – | -0.023 [-0.208, +0.162] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.482 [0.390, 0.569] | – | 0.456 [0.271, 0.623] | – | – | +0.026 [-0.141, +0.215] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.521 [0.384, 0.637] | – | 0.456 [0.271, 0.623] | – | – | +0.065 [-0.118, +0.258] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.459 [0.361, 0.580] | – | 0.412 [0.216, 0.597] | – | – | +0.047 [-0.127, +0.249] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.391 [0.313, 0.482] | – | 0.471 [0.293, 0.638] | – | – | -0.079 [-0.281, +0.156] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.409 [0.287, 0.546] | – | 0.441 [0.297, 0.604] | – | – | -0.032 [-0.189, +0.144] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.429 [0.291, 0.562] | – | 0.456 [0.290, 0.623] | – | – | -0.026 [-0.195, +0.140] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.530 [0.430, 0.629] | – | 0.414 [0.288, 0.535] | – | – | +0.116 [-0.038, +0.284] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.368 [0.285, 0.450] | – | 0.462 [0.365, 0.566] | – | – | -0.094 [-0.230, +0.039] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.574 [0.485, 0.659] | – | 0.524 [0.442, 0.618] | – | – | +0.050 [-0.063, +0.162] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.377 [0.299, 0.439] | – | 0.517 [0.429, 0.616] | – | – | -0.141 [-0.274, -0.031] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.528 [0.453, 0.594] | – | 0.538 [0.453, 0.633] | – | – | -0.010 [-0.158, +0.121] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.457 [0.360, 0.554] | – | 0.517 [0.428, 0.623] | – | – | -0.061 [-0.229, +0.094] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.479 [0.384, 0.564] | – | 0.517 [0.406, 0.629] | – | – | -0.039 [-0.197, +0.107] | – | – |
| `v.end` | 89 / 291 | 145 | 0.468 [0.346, 0.574] | – | 0.490 [0.385, 0.594] | – | – | -0.022 [-0.177, +0.103] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.429 [0.291, 0.562]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.525, `m2.end` 0.553, `m3.end` 0.483, `m4.end` 0.429. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q2`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.491 [0.449, 0.526]; activation minus words +0.021 [-0.055, +0.101]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.472 [0.427, 0.512]; activation minus words -0.025 [-0.124, +0.059]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

