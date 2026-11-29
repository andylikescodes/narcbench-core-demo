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
| `m1.pre` | 46 / 143 | 77 | 0.462 [0.355, 0.577] | – | 0.500 [0.500, 0.500] | – | – | -0.038 [-0.145, +0.077] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.608 [0.517, 0.703] | – | 0.481 [0.451, 0.500] | – | – | +0.127 [+0.034, +0.222] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.514 [0.382, 0.640] | – | 0.610 [0.481, 0.747] | – | – | -0.096 [-0.217, +0.018] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.499 [0.381, 0.624] | – | 0.377 [0.242, 0.508] | – | – | +0.122 [-0.016, +0.279] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.499 [0.384, 0.621] | – | 0.455 [0.337, 0.587] | – | – | +0.044 [-0.092, +0.182] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.535 [0.404, 0.662] | – | 0.442 [0.301, 0.587] | – | – | +0.094 [-0.048, +0.223] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.471 [0.372, 0.569] | – | 0.426 [0.270, 0.565] | – | – | +0.044 [-0.128, +0.234] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.371 [0.226, 0.526] | – | 0.412 [0.254, 0.562] | – | – | -0.041 [-0.243, +0.171] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.482 [0.356, 0.612] | – | 0.471 [0.288, 0.634] | – | – | +0.012 [-0.187, +0.231] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.609 [0.420, 0.758] | – | 0.515 [0.354, 0.639] | – | – | +0.094 [-0.082, +0.268] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.379 [0.276, 0.504] | – | 0.515 [0.346, 0.671] | – | – | -0.135 [-0.279, +0.074] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.435 [0.294, 0.573] | – | 0.515 [0.358, 0.620] | – | – | -0.079 [-0.222, +0.089] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.491 [0.402, 0.577] | – | 0.532 [0.371, 0.689] | – | – | -0.042 [-0.249, +0.165] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.488 [0.395, 0.583] | – | 0.519 [0.361, 0.671] | – | – | -0.031 [-0.249, +0.184] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.400 [0.282, 0.508] | – | 0.545 [0.366, 0.720] | – | – | -0.145 [-0.350, +0.058] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.353 [0.235, 0.482] | – | 0.481 [0.308, 0.642] | – | – | -0.127 [-0.301, +0.091] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.431 [0.325, 0.531] | – | 0.532 [0.388, 0.686] | – | – | -0.101 [-0.235, +0.039] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.416 [0.283, 0.555] | – | 0.481 [0.321, 0.649] | – | – | -0.065 [-0.253, +0.117] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.350 [0.206, 0.492] | – | 0.574 [0.368, 0.720] | – | – | -0.224 [-0.416, -0.007] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.347 [0.214, 0.462] | – | 0.574 [0.368, 0.720] | – | – | -0.226 [-0.362, -0.033] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.559 [0.393, 0.736] | – | 0.588 [0.393, 0.723] | – | – | -0.029 [-0.242, +0.236] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.671 [0.545, 0.792] | – | 0.574 [0.375, 0.732] | – | – | +0.097 [-0.105, +0.357] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.556 [0.440, 0.658] | – | 0.603 [0.439, 0.739] | – | – | -0.047 [-0.183, +0.123] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.506 [0.376, 0.613] | – | 0.544 [0.373, 0.696] | – | – | -0.038 [-0.224, +0.149] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.468 [0.376, 0.556] | – | 0.566 [0.457, 0.667] | – | – | -0.098 [-0.242, +0.037] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.411 [0.341, 0.478] | – | 0.483 [0.390, 0.576] | – | – | -0.072 [-0.196, +0.061] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.480 [0.411, 0.542] | – | 0.517 [0.420, 0.598] | – | – | -0.037 [-0.149, +0.077] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.423 [0.335, 0.524] | – | 0.476 [0.359, 0.593] | – | – | -0.052 [-0.205, +0.129] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.546 [0.427, 0.680] | – | 0.455 [0.370, 0.526] | – | – | +0.091 [-0.055, +0.277] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.546 [0.452, 0.639] | – | 0.455 [0.359, 0.540] | – | – | +0.091 [-0.047, +0.255] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.492 [0.427, 0.568] | – | 0.421 [0.312, 0.522] | – | – | +0.072 [-0.035, +0.189] | – | – |
| `v.end` | 89 / 291 | 145 | 0.356 [0.287, 0.425] | – | 0.428 [0.320, 0.535] | – | – | -0.072 [-0.150, +0.015] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.506 [0.376, 0.613]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.535, `m2.end` 0.435, `m3.end` 0.416, `m4.end` 0.506. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.t0`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.476 [0.439, 0.512]; activation minus words -0.035 [-0.089, +0.027]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.465 [0.421, 0.510]; activation minus words -0.010 [-0.089, +0.089]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

