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
| `m1.pre` | 46 / 143 | 77 | 0.545 [0.410, 0.676] | – | 0.500 [0.500, 0.500] | – | – | +0.045 [-0.090, +0.176] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.483 [0.359, 0.590] | – | 0.494 [0.429, 0.547] | – | – | -0.010 [-0.161, +0.141] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.452 [0.337, 0.566] | – | 0.468 [0.343, 0.603] | – | – | -0.016 [-0.155, +0.140] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.481 [0.363, 0.598] | – | 0.597 [0.484, 0.708] | – | – | -0.117 [-0.296, +0.036] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.504 [0.356, 0.654] | – | 0.390 [0.259, 0.524] | – | – | +0.114 [-0.064, +0.276] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.413 [0.269, 0.586] | – | 0.364 [0.222, 0.507] | – | – | +0.049 [-0.105, +0.217] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.374 [0.265, 0.473] | – | 0.574 [0.457, 0.677] | – | – | -0.200 [-0.320, -0.076] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.474 [0.294, 0.629] | – | 0.588 [0.488, 0.685] | – | – | -0.115 [-0.325, +0.059] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.438 [0.323, 0.553] | – | 0.588 [0.471, 0.695] | – | – | -0.150 [-0.248, -0.019] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.350 [0.229, 0.478] | – | 0.456 [0.333, 0.574] | – | – | -0.106 [-0.306, +0.130] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.597 [0.486, 0.695] | – | 0.456 [0.317, 0.590] | – | – | +0.141 [-0.034, +0.315] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.488 [0.351, 0.627] | – | 0.441 [0.286, 0.589] | – | – | +0.047 [-0.160, +0.256] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.442 [0.331, 0.534] | – | 0.429 [0.264, 0.583] | – | – | +0.013 [-0.164, +0.172] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.465 [0.346, 0.573] | – | 0.429 [0.264, 0.583] | – | – | +0.036 [-0.122, +0.200] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.465 [0.335, 0.589] | – | 0.494 [0.367, 0.620] | – | – | -0.029 [-0.214, +0.144] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.509 [0.383, 0.633] | – | 0.481 [0.355, 0.607] | – | – | +0.029 [-0.129, +0.175] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.447 [0.313, 0.577] | – | 0.455 [0.333, 0.571] | – | – | -0.008 [-0.180, +0.150] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.501 [0.375, 0.632] | – | 0.429 [0.328, 0.519] | – | – | +0.073 [-0.069, +0.219] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.444 [0.333, 0.539] | – | 0.441 [0.316, 0.564] | – | – | +0.003 [-0.156, +0.154] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.374 [0.282, 0.465] | – | 0.441 [0.316, 0.564] | – | – | -0.068 [-0.194, +0.070] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.529 [0.366, 0.686] | – | 0.382 [0.224, 0.511] | – | – | +0.147 [-0.040, +0.372] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.526 [0.392, 0.662] | – | 0.471 [0.327, 0.606] | – | – | +0.056 [-0.102, +0.222] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.529 [0.405, 0.635] | – | 0.471 [0.350, 0.590] | – | – | +0.059 [-0.105, +0.211] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.556 [0.409, 0.694] | – | 0.515 [0.383, 0.639] | – | – | +0.041 [-0.110, +0.204] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.396 [0.328, 0.463] | – | 0.586 [0.497, 0.667] | – | – | -0.190 [-0.283, -0.090] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.474 [0.402, 0.552] | – | 0.566 [0.457, 0.680] | – | – | -0.091 [-0.252, +0.059] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.537 [0.462, 0.619] | – | 0.662 [0.554, 0.766] | – | – | -0.126 [-0.201, -0.033] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.524 [0.432, 0.634] | – | 0.648 [0.547, 0.748] | – | – | -0.124 [-0.230, +0.003] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.588 [0.499, 0.663] | – | 0.607 [0.514, 0.711] | – | – | -0.019 [-0.150, +0.095] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.465 [0.350, 0.578] | – | 0.593 [0.489, 0.703] | – | – | -0.128 [-0.331, +0.067] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.488 [0.410, 0.568] | – | 0.566 [0.474, 0.669] | – | – | -0.077 [-0.220, +0.059] | – | – |
| `v.end` | 89 / 291 | 145 | 0.561 [0.486, 0.640] | – | 0.566 [0.473, 0.670] | – | – | -0.004 [-0.139, +0.127] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.556 [0.409, 0.694]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.413, `m2.end` 0.488, `m3.end` 0.501, `m4.end` 0.556. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: `p2.pre`.
  - In one number, the mean over the 24 room positions: activation 0.474 [0.452, 0.495]; activation minus words +0.002 [-0.062, +0.072]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.504 [0.466, 0.540]; activation minus words -0.095 [-0.188, -0.003]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

