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
| `m1.pre` | 46 / 143 | 77 | 0.488 [0.358, 0.627] | – | 0.500 [0.500, 0.500] | – | – | -0.012 [-0.142, +0.127] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.638 [0.540, 0.733] | – | 0.481 [0.413, 0.548] | – | – | +0.157 [+0.050, +0.284] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.583 [0.481, 0.691] | – | 0.481 [0.373, 0.599] | – | – | +0.103 [-0.015, +0.215] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.504 [0.362, 0.633] | – | 0.532 [0.375, 0.690] | – | – | -0.029 [-0.221, +0.147] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.395 [0.264, 0.528] | – | 0.519 [0.375, 0.671] | – | – | -0.125 [-0.328, +0.069] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.564 [0.446, 0.675] | – | 0.584 [0.465, 0.702] | – | – | -0.021 [-0.184, +0.139] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.512 [0.455, 0.588] | – | 0.397 [0.279, 0.531] | – | – | +0.115 [-0.010, +0.248] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.468 [0.389, 0.553] | – | 0.382 [0.259, 0.520] | – | – | +0.085 [-0.069, +0.233] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.429 [0.301, 0.568] | – | 0.382 [0.263, 0.530] | – | – | +0.047 [-0.107, +0.190] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.559 [0.397, 0.745] | – | 0.353 [0.227, 0.494] | – | – | +0.206 [+0.058, +0.350] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.406 [0.287, 0.529] | – | 0.324 [0.177, 0.486] | – | – | +0.082 [-0.095, +0.238] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.476 [0.355, 0.592] | – | 0.353 [0.220, 0.470] | – | – | +0.124 [+0.009, +0.255] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.504 [0.405, 0.605] | – | 0.506 [0.380, 0.634] | – | – | -0.003 [-0.117, +0.110] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.556 [0.402, 0.707] | – | 0.506 [0.380, 0.634] | – | – | +0.049 [-0.125, +0.213] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.481 [0.337, 0.633] | – | 0.558 [0.417, 0.699] | – | – | -0.078 [-0.269, +0.098] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.501 [0.368, 0.628] | – | 0.481 [0.333, 0.619] | – | – | +0.021 [-0.151, +0.204] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.361 [0.228, 0.513] | – | 0.532 [0.365, 0.707] | – | – | -0.171 [-0.392, +0.047] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.408 [0.271, 0.551] | – | 0.442 [0.315, 0.560] | – | – | -0.034 [-0.223, +0.139] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.532 [0.394, 0.640] | – | 0.368 [0.231, 0.508] | – | – | +0.165 [+0.004, +0.303] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.465 [0.356, 0.578] | – | 0.368 [0.231, 0.508] | – | – | +0.097 [-0.043, +0.234] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.550 [0.430, 0.662] | – | 0.294 [0.167, 0.435] | – | – | +0.256 [+0.118, +0.377] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.376 [0.284, 0.468] | – | 0.279 [0.149, 0.433] | – | – | +0.097 [-0.077, +0.260] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.391 [0.257, 0.536] | – | 0.412 [0.273, 0.561] | – | – | -0.021 [-0.249, +0.206] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.482 [0.335, 0.610] | – | 0.382 [0.240, 0.532] | – | – | +0.100 [-0.116, +0.292] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.519 [0.431, 0.612] | – | 0.414 [0.313, 0.536] | – | – | +0.105 [-0.040, +0.223] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.479 [0.406, 0.562] | – | 0.400 [0.309, 0.522] | – | – | +0.079 [-0.039, +0.184] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.531 [0.457, 0.593] | – | 0.434 [0.339, 0.531] | – | – | +0.097 [+0.016, +0.182] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.590 [0.505, 0.677] | – | 0.476 [0.371, 0.579] | – | – | +0.114 [-0.054, +0.293] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.498 [0.431, 0.566] | – | 0.462 [0.345, 0.583] | – | – | +0.036 [-0.111, +0.180] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.553 [0.456, 0.645] | – | 0.510 [0.414, 0.607] | – | – | +0.043 [-0.112, +0.185] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.510 [0.452, 0.578] | – | 0.483 [0.387, 0.579] | – | – | +0.028 [-0.072, +0.119] | – | – |
| `v.end` | 89 / 291 | 145 | 0.514 [0.415, 0.609] | – | 0.490 [0.403, 0.574] | – | – | +0.025 [-0.073, +0.111] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.482 [0.335, 0.610]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.564, `m2.end` 0.476, `m3.end` 0.408, `m4.end` 0.482. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.t0`, `m2.q2`, `m2.end`, `m4.pre`, `m4.q1`, `p2.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.485 [0.451, 0.515]; activation minus words +0.050 [-0.023, +0.114]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.524 [0.495, 0.552]; activation minus words +0.066 [-0.026, +0.151]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

