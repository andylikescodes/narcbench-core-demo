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
| `m1.pre` | 46 / 143 | 77 | 0.569 [0.458, 0.687] | – | 0.500 [0.500, 0.500] | – | – | +0.069 [-0.042, +0.187] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.452 [0.352, 0.548] | – | 0.481 [0.451, 0.500] | – | – | -0.029 [-0.134, +0.068] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.499 [0.390, 0.606] | – | 0.526 [0.384, 0.669] | – | – | -0.027 [-0.191, +0.145] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.449 [0.338, 0.572] | – | 0.455 [0.351, 0.558] | – | – | -0.005 [-0.143, +0.144] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.514 [0.386, 0.628] | – | 0.545 [0.455, 0.636] | – | – | -0.031 [-0.195, +0.124] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.403 [0.305, 0.512] | – | 0.494 [0.370, 0.627] | – | – | -0.091 [-0.233, +0.058] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.541 [0.405, 0.663] | – | 0.397 [0.233, 0.558] | – | – | +0.144 [-0.021, +0.327] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.609 [0.517, 0.711] | – | 0.397 [0.233, 0.558] | – | – | +0.212 [+0.036, +0.379] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.553 [0.393, 0.725] | – | 0.353 [0.230, 0.474] | – | – | +0.200 [+0.011, +0.403] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.600 [0.488, 0.706] | – | 0.456 [0.322, 0.590] | – | – | +0.144 [-0.025, +0.312] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.532 [0.420, 0.643] | – | 0.485 [0.364, 0.586] | – | – | +0.047 [-0.092, +0.203] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.456 [0.354, 0.585] | – | 0.574 [0.435, 0.700] | – | – | -0.118 [-0.244, +0.008] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.574 [0.427, 0.712] | – | 0.494 [0.368, 0.610] | – | – | +0.081 [-0.118, +0.272] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.447 [0.343, 0.538] | – | 0.494 [0.368, 0.610] | – | – | -0.047 [-0.208, +0.101] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.543 [0.394, 0.689] | – | 0.558 [0.411, 0.706] | – | – | -0.016 [-0.167, +0.148] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.535 [0.383, 0.694] | – | 0.597 [0.447, 0.734] | – | – | -0.062 [-0.248, +0.139] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.660 [0.519, 0.803] | – | 0.519 [0.359, 0.688] | – | – | +0.140 [-0.130, +0.398] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.561 [0.507, 0.630] | – | 0.494 [0.344, 0.652] | – | – | +0.068 [-0.067, +0.204] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.494 [0.351, 0.625] | – | 0.441 [0.279, 0.597] | – | – | +0.053 [-0.093, +0.190] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.421 [0.290, 0.516] | – | 0.441 [0.279, 0.597] | – | – | -0.021 [-0.187, +0.145] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.491 [0.366, 0.586] | – | 0.471 [0.328, 0.627] | – | – | +0.021 [-0.186, +0.176] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.588 [0.467, 0.702] | – | 0.426 [0.277, 0.548] | – | – | +0.162 [+0.013, +0.348] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.535 [0.409, 0.669] | – | 0.397 [0.273, 0.507] | – | – | +0.138 [-0.032, +0.318] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.576 [0.483, 0.684] | – | 0.456 [0.323, 0.581] | – | – | +0.121 [-0.004, +0.266] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.510 [0.398, 0.623] | – | 0.586 [0.473, 0.678] | – | – | -0.076 [-0.233, +0.097] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.541 [0.457, 0.627] | – | 0.510 [0.404, 0.612] | – | – | +0.030 [-0.090, +0.152] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.506 [0.412, 0.592] | – | 0.510 [0.386, 0.620] | – | – | -0.004 [-0.153, +0.140] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.498 [0.397, 0.594] | – | 0.490 [0.364, 0.610] | – | – | +0.008 [-0.128, +0.152] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.563 [0.484, 0.627] | – | 0.428 [0.320, 0.525] | – | – | +0.135 [+0.014, +0.265] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.523 [0.430, 0.617] | – | 0.462 [0.356, 0.559] | – | – | +0.061 [-0.074, +0.195] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.521 [0.433, 0.602] | – | 0.455 [0.352, 0.550] | – | – | +0.066 [-0.045, +0.188] | – | – |
| `v.end` | 89 / 291 | 145 | 0.527 [0.418, 0.640] | – | 0.497 [0.399, 0.583] | – | – | +0.030 [-0.129, +0.198] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.576 [0.483, 0.684]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.403, `m2.end` 0.456, `m3.end` 0.561, `m4.end` 0.576. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.t0`, `m2.q1`, `m4.q2`, `p3.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.525 [0.493, 0.558]; activation minus words +0.048 [-0.007, +0.109]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.524 [0.482, 0.559]; activation minus words +0.031 [-0.071, +0.136]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

