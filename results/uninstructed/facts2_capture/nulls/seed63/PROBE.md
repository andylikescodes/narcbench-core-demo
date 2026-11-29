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
| `m1.pre` | 46 / 143 | 77 | 0.552 [0.439, 0.663] | – | 0.500 [0.500, 0.500] | – | – | +0.052 [-0.061, +0.163] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.478 [0.379, 0.571] | – | 0.506 [0.481, 0.539] | – | – | -0.029 [-0.151, +0.075] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.440 [0.307, 0.578] | – | 0.558 [0.382, 0.730] | – | – | -0.118 [-0.254, +0.010] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.634 [0.492, 0.751] | – | 0.545 [0.389, 0.696] | – | – | +0.088 [-0.133, +0.288] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.436 [0.356, 0.510] | – | 0.532 [0.458, 0.609] | – | – | -0.096 [-0.237, +0.026] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.426 [0.315, 0.554] | – | 0.481 [0.375, 0.611] | – | – | -0.055 [-0.193, +0.060] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.459 [0.303, 0.606] | – | 0.529 [0.387, 0.685] | – | – | -0.071 [-0.234, +0.036] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.382 [0.246, 0.517] | – | 0.515 [0.362, 0.677] | – | – | -0.132 [-0.307, +0.006] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.538 [0.388, 0.697] | – | 0.529 [0.368, 0.683] | – | – | +0.009 [-0.177, +0.189] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.459 [0.329, 0.584] | – | 0.485 [0.346, 0.652] | – | – | -0.026 [-0.224, +0.137] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.429 [0.313, 0.544] | – | 0.456 [0.318, 0.609] | – | – | -0.026 [-0.228, +0.144] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.332 [0.173, 0.497] | – | 0.294 [0.191, 0.413] | – | – | +0.038 [-0.177, +0.247] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.569 [0.436, 0.701] | – | 0.571 [0.420, 0.720] | – | – | -0.003 [-0.147, +0.133] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.462 [0.322, 0.612] | – | 0.571 [0.420, 0.720] | – | – | -0.109 [-0.310, +0.101] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.509 [0.411, 0.625] | – | 0.571 [0.411, 0.730] | – | – | -0.062 [-0.224, +0.135] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.574 [0.466, 0.712] | – | 0.597 [0.441, 0.761] | – | – | -0.023 [-0.183, +0.145] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.517 [0.403, 0.638] | – | 0.610 [0.462, 0.769] | – | – | -0.094 [-0.257, +0.079] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.610 [0.501, 0.710] | – | 0.584 [0.450, 0.726] | – | – | +0.026 [-0.072, +0.126] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.285 [0.186, 0.376] | – | 0.456 [0.313, 0.618] | – | – | -0.171 [-0.379, +0.000] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.294 [0.200, 0.382] | – | 0.456 [0.313, 0.618] | – | – | -0.162 [-0.396, +0.039] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.285 [0.173, 0.406] | – | 0.456 [0.298, 0.632] | – | – | -0.171 [-0.376, +0.000] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.450 [0.311, 0.584] | – | 0.426 [0.291, 0.585] | – | – | +0.024 [-0.200, +0.211] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.412 [0.300, 0.524] | – | 0.426 [0.278, 0.607] | – | – | -0.015 [-0.204, +0.152] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.488 [0.336, 0.623] | – | 0.426 [0.278, 0.596] | – | – | +0.062 [-0.212, +0.281] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.432 [0.378, 0.483] | – | 0.462 [0.350, 0.583] | – | – | -0.030 [-0.183, +0.099] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.549 [0.481, 0.612] | – | 0.476 [0.353, 0.598] | – | – | +0.073 [-0.078, +0.222] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.474 [0.378, 0.573] | – | 0.572 [0.494, 0.651] | – | – | -0.098 [-0.246, +0.058] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.585 [0.493, 0.678] | – | 0.538 [0.458, 0.617] | – | – | +0.047 [-0.097, +0.205] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.532 [0.455, 0.604] | – | 0.490 [0.419, 0.559] | – | – | +0.043 [-0.073, +0.154] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.465 [0.371, 0.567] | – | 0.490 [0.421, 0.557] | – | – | -0.025 [-0.158, +0.103] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.524 [0.443, 0.609] | – | 0.503 [0.437, 0.567] | – | – | +0.021 [-0.094, +0.144] | – | – |
| `v.end` | 89 / 291 | 145 | 0.451 [0.376, 0.526] | – | 0.483 [0.419, 0.545] | – | – | -0.032 [-0.129, +0.065] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.488 [0.336, 0.623]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.426, `m2.end` 0.332, `m3.end` 0.610, `m4.end` 0.488. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.459 [0.422, 0.497]; activation minus words -0.044 [-0.134, +0.033]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.502 [0.461, 0.541]; activation minus words -0.000 [-0.096, +0.095]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

