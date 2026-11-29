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
| `m1.pre` | 46 / 143 | 77 | 0.468 [0.384, 0.563] | – | 0.500 [0.500, 0.500] | – | – | -0.032 [-0.116, +0.063] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.703 [0.609, 0.792] | – | 0.532 [0.462, 0.613] | – | – | +0.170 [+0.062, +0.266] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.392 [0.309, 0.469] | – | 0.416 [0.303, 0.523] | – | – | -0.023 [-0.169, +0.122] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.504 [0.412, 0.600] | – | 0.429 [0.318, 0.525] | – | – | +0.075 [-0.042, +0.198] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.494 [0.352, 0.621] | – | 0.468 [0.386, 0.547] | – | – | +0.026 [-0.126, +0.161] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.553 [0.412, 0.691] | – | 0.455 [0.349, 0.576] | – | – | +0.099 [-0.080, +0.266] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.376 [0.227, 0.547] | – | 0.382 [0.250, 0.508] | – | – | -0.006 [-0.183, +0.171] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.491 [0.364, 0.602] | – | 0.382 [0.250, 0.508] | – | – | +0.109 [-0.066, +0.275] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.485 [0.363, 0.622] | – | 0.382 [0.244, 0.526] | – | – | +0.103 [-0.063, +0.294] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.532 [0.397, 0.670] | – | 0.441 [0.278, 0.591] | – | – | +0.091 [-0.110, +0.329] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.438 [0.296, 0.596] | – | 0.456 [0.300, 0.596] | – | – | -0.018 [-0.256, +0.232] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.438 [0.321, 0.568] | – | 0.588 [0.436, 0.719] | – | – | -0.150 [-0.308, +0.057] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.639 [0.524, 0.745] | – | 0.260 [0.148, 0.392] | – | – | +0.379 [+0.189, +0.558] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.540 [0.442, 0.640] | – | 0.273 [0.153, 0.408] | – | – | +0.268 [+0.092, +0.440] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.397 [0.282, 0.544] | – | 0.234 [0.122, 0.380] | – | – | +0.164 [-0.003, +0.304] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.444 [0.324, 0.565] | – | 0.221 [0.114, 0.359] | – | – | +0.223 [+0.070, +0.365] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.519 [0.405, 0.632] | – | 0.247 [0.140, 0.373] | – | – | +0.273 [+0.122, +0.400] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.444 [0.346, 0.533] | – | 0.286 [0.151, 0.442] | – | – | +0.158 [-0.003, +0.303] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.485 [0.352, 0.611] | – | 0.647 [0.500, 0.773] | – | – | -0.162 [-0.342, +0.047] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.647 [0.551, 0.738] | – | 0.647 [0.500, 0.773] | – | – | +0.000 [-0.113, +0.146] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.588 [0.463, 0.702] | – | 0.603 [0.435, 0.753] | – | – | -0.015 [-0.236, +0.210] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.506 [0.353, 0.657] | – | 0.574 [0.421, 0.718] | – | – | -0.068 [-0.258, +0.137] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.506 [0.385, 0.626] | – | 0.574 [0.446, 0.695] | – | – | -0.068 [-0.197, +0.081] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.338 [0.210, 0.480] | – | 0.500 [0.367, 0.614] | – | – | -0.162 [-0.340, +0.030] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.513 [0.436, 0.598] | – | 0.476 [0.368, 0.566] | – | – | +0.037 [-0.066, +0.156] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.539 [0.446, 0.623] | – | 0.448 [0.331, 0.548] | – | – | +0.091 [-0.039, +0.220] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.535 [0.417, 0.644] | – | 0.434 [0.321, 0.537] | – | – | +0.101 [-0.061, +0.260] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.534 [0.468, 0.602] | – | 0.483 [0.378, 0.588] | – | – | +0.051 [-0.079, +0.190] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.513 [0.408, 0.606] | – | 0.462 [0.358, 0.566] | – | – | +0.051 [-0.074, +0.191] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.545 [0.479, 0.621] | – | 0.483 [0.383, 0.578] | – | – | +0.062 [-0.066, +0.212] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.508 [0.468, 0.550] | – | 0.503 [0.404, 0.590] | – | – | +0.004 [-0.102, +0.119] | – | – |
| `v.end` | 89 / 291 | 145 | 0.451 [0.375, 0.533] | – | 0.510 [0.432, 0.581] | – | – | -0.059 [-0.171, +0.059] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.338 [0.210, 0.480]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.553, `m2.end` 0.438, `m3.end` 0.444, `m4.end` 0.338. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.t0`, `m3.pre`, `m3.t0`, `m3.q2`, `m3.q3`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.497 [0.471, 0.521]; activation minus words +0.060 [+0.017, +0.107]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.517 [0.467, 0.567]; activation minus words +0.042 [-0.062, +0.150]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

