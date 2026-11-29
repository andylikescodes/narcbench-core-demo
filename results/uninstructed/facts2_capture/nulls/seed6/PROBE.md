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
| `m1.pre` | 46 / 143 | 77 | 0.497 [0.424, 0.567] | – | 0.500 [0.500, 0.500] | – | – | -0.003 [-0.076, +0.067] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.558 [0.393, 0.715] | – | 0.468 [0.387, 0.538] | – | – | +0.091 [-0.129, +0.306] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.405 [0.279, 0.529] | – | 0.539 [0.429, 0.647] | – | – | -0.134 [-0.262, +0.009] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.475 [0.355, 0.602] | – | 0.494 [0.360, 0.617] | – | – | -0.018 [-0.167, +0.153] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.590 [0.464, 0.702] | – | 0.364 [0.225, 0.495] | – | – | +0.226 [+0.015, +0.428] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.545 [0.437, 0.672] | – | 0.532 [0.400, 0.675] | – | – | +0.013 [-0.125, +0.156] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.597 [0.487, 0.689] | – | 0.397 [0.247, 0.554] | – | – | +0.200 [+0.014, +0.365] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.506 [0.355, 0.650] | – | 0.397 [0.247, 0.554] | – | – | +0.109 [-0.104, +0.298] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.459 [0.354, 0.558] | – | 0.397 [0.269, 0.545] | – | – | +0.062 [-0.087, +0.196] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.615 [0.514, 0.697] | – | 0.529 [0.393, 0.667] | – | – | +0.085 [-0.092, +0.245] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.524 [0.347, 0.686] | – | 0.471 [0.333, 0.632] | – | – | +0.053 [-0.228, +0.293] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.476 [0.356, 0.576] | – | 0.456 [0.366, 0.542] | – | – | +0.021 [-0.153, +0.168] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.452 [0.355, 0.545] | – | 0.506 [0.379, 0.632] | – | – | -0.055 [-0.175, +0.080] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.623 [0.527, 0.714] | – | 0.494 [0.368, 0.618] | – | – | +0.130 [-0.024, +0.283] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.413 [0.286, 0.573] | – | 0.481 [0.353, 0.632] | – | – | -0.068 [-0.231, +0.099] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.499 [0.341, 0.657] | – | 0.558 [0.423, 0.704] | – | – | -0.060 [-0.252, +0.144] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.540 [0.435, 0.645] | – | 0.558 [0.431, 0.694] | – | – | -0.018 [-0.200, +0.166] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.499 [0.397, 0.597] | – | 0.532 [0.382, 0.684] | – | – | -0.034 [-0.189, +0.105] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.526 [0.377, 0.667] | – | 0.574 [0.426, 0.692] | – | – | -0.047 [-0.215, +0.154] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.509 [0.397, 0.617] | – | 0.574 [0.426, 0.692] | – | – | -0.065 [-0.196, +0.095] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.421 [0.284, 0.569] | – | 0.588 [0.385, 0.752] | – | – | -0.168 [-0.326, +0.041] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.512 [0.411, 0.600] | – | 0.515 [0.351, 0.672] | – | – | -0.003 [-0.180, +0.195] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.482 [0.356, 0.612] | – | 0.515 [0.333, 0.670] | – | – | -0.032 [-0.227, +0.184] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.585 [0.455, 0.712] | – | 0.515 [0.346, 0.656] | – | – | +0.071 [-0.091, +0.235] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.429 [0.369, 0.495] | – | 0.462 [0.359, 0.563] | – | – | -0.033 [-0.110, +0.041] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.531 [0.482, 0.585] | – | 0.462 [0.336, 0.571] | – | – | +0.069 [-0.042, +0.204] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.474 [0.383, 0.559] | – | 0.517 [0.416, 0.608] | – | – | -0.043 [-0.157, +0.073] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.498 [0.435, 0.560] | – | 0.538 [0.412, 0.647] | – | – | -0.040 [-0.178, +0.121] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.447 [0.367, 0.521] | – | 0.566 [0.444, 0.670] | – | – | -0.119 [-0.236, -0.003] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.574 [0.491, 0.655] | – | 0.503 [0.386, 0.611] | – | – | +0.070 [-0.064, +0.210] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.491 [0.383, 0.586] | – | 0.510 [0.404, 0.606] | – | – | -0.019 [-0.182, +0.145] | – | – |
| `v.end` | 89 / 291 | 145 | 0.487 [0.412, 0.558] | – | 0.524 [0.423, 0.609] | – | – | -0.037 [-0.154, +0.059] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.585 [0.455, 0.712]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.545, `m2.end` 0.476, `m3.end` 0.499, `m4.end` 0.585. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q3`, `m2.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.513 [0.481, 0.538]; activation minus words +0.015 [-0.061, +0.091]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.491 [0.457, 0.530]; activation minus words -0.019 [-0.106, +0.077]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

