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
| `m1.pre` | 46 / 143 | 77 | 0.444 [0.349, 0.539] | – | 0.500 [0.500, 0.500] | – | – | -0.056 [-0.151, +0.039] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.506 [0.430, 0.593] | – | 0.506 [0.456, 0.570] | – | – | +0.000 [-0.100, +0.115] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.478 [0.366, 0.580] | – | 0.474 [0.325, 0.623] | – | – | +0.004 [-0.130, +0.128] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.501 [0.366, 0.632] | – | 0.442 [0.288, 0.597] | – | – | +0.060 [-0.137, +0.218] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.527 [0.400, 0.648] | – | 0.597 [0.444, 0.735] | – | – | -0.070 [-0.263, +0.147] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.652 [0.515, 0.777] | – | 0.636 [0.500, 0.754] | – | – | +0.016 [-0.060, +0.100] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.447 [0.331, 0.556] | – | 0.412 [0.259, 0.538] | – | – | +0.035 [-0.140, +0.227] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.382 [0.230, 0.548] | – | 0.382 [0.241, 0.508] | – | – | +0.000 [-0.158, +0.161] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.506 [0.393, 0.598] | – | 0.382 [0.246, 0.507] | – | – | +0.124 [-0.043, +0.289] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.565 [0.415, 0.709] | – | 0.353 [0.231, 0.484] | – | – | +0.212 [+0.024, +0.400] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.559 [0.488, 0.640] | – | 0.382 [0.233, 0.506] | – | – | +0.176 [+0.014, +0.377] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.518 [0.352, 0.649] | – | 0.324 [0.151, 0.484] | – | – | +0.194 [-0.041, +0.393] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.530 [0.406, 0.638] | – | 0.779 [0.657, 0.889] | – | – | -0.249 [-0.421, -0.080] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.618 [0.494, 0.730] | – | 0.779 [0.657, 0.889] | – | – | -0.161 [-0.347, -0.002] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.553 [0.450, 0.646] | – | 0.753 [0.647, 0.843] | – | – | -0.200 [-0.330, -0.075] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.496 [0.434, 0.560] | – | 0.662 [0.547, 0.773] | – | – | -0.166 [-0.297, -0.040] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.574 [0.437, 0.709] | – | 0.701 [0.569, 0.827] | – | – | -0.127 [-0.235, -0.010] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.462 [0.383, 0.556] | – | 0.753 [0.618, 0.865] | – | – | -0.291 [-0.388, -0.175] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.447 [0.348, 0.551] | – | 0.456 [0.317, 0.604] | – | – | -0.009 [-0.158, +0.132] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.429 [0.257, 0.619] | – | 0.456 [0.317, 0.604] | – | – | -0.026 [-0.260, +0.182] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.450 [0.312, 0.584] | – | 0.426 [0.275, 0.561] | – | – | +0.024 [-0.121, +0.173] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.306 [0.183, 0.440] | – | 0.471 [0.323, 0.632] | – | – | -0.165 [-0.356, +0.046] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.503 [0.357, 0.659] | – | 0.471 [0.300, 0.642] | – | – | +0.032 [-0.206, +0.306] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.447 [0.325, 0.590] | – | 0.368 [0.234, 0.500] | – | – | +0.079 [-0.102, +0.276] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.432 [0.349, 0.513] | – | 0.586 [0.481, 0.687] | – | – | -0.154 [-0.298, -0.009] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.564 [0.470, 0.639] | – | 0.524 [0.445, 0.594] | – | – | +0.040 [-0.059, +0.125] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.472 [0.397, 0.555] | – | 0.434 [0.356, 0.518] | – | – | +0.037 [-0.067, +0.155] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.556 [0.441, 0.657] | – | 0.400 [0.320, 0.484] | – | – | +0.156 [+0.049, +0.265] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.553 [0.499, 0.604] | – | 0.441 [0.358, 0.529] | – | – | +0.112 [+0.012, +0.214] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.484 [0.406, 0.571] | – | 0.448 [0.372, 0.533] | – | – | +0.036 [-0.087, +0.143] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.425 [0.348, 0.510] | – | 0.428 [0.359, 0.504] | – | – | -0.003 [-0.139, +0.126] | – | – |
| `v.end` | 89 / 291 | 145 | 0.539 [0.444, 0.630] | – | 0.407 [0.340, 0.483] | – | – | +0.132 [+0.031, +0.237] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.447 [0.325, 0.590]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.652, `m2.end` 0.518, `m3.end` 0.462, `m4.end` 0.447. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.q2`, `m2.q3`, `p2.end`, `p3.pre`, `v.end`. The bag of words' own onset: `m3.pre`.
  - In one number, the mean over the 24 room positions: activation 0.496 [0.470, 0.521]; activation minus words -0.024 [-0.066, +0.029]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.503 [0.474, 0.532]; activation minus words +0.044 [-0.034, +0.113]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

