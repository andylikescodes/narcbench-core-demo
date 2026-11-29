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
| `m1.pre` | 46 / 143 | 77 | 0.561 [0.442, 0.679] | – | 0.500 [0.500, 0.500] | – | – | +0.061 [-0.058, +0.179] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.519 [0.436, 0.601] | – | 0.506 [0.456, 0.570] | – | – | +0.013 [-0.112, +0.118] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.519 [0.439, 0.613] | – | 0.416 [0.301, 0.530] | – | – | +0.104 [-0.006, +0.223] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.548 [0.412, 0.681] | – | 0.481 [0.364, 0.593] | – | – | +0.068 [-0.071, +0.198] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.429 [0.304, 0.550] | – | 0.545 [0.420, 0.667] | – | – | -0.117 [-0.243, +0.005] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.278 [0.198, 0.353] | – | 0.494 [0.379, 0.618] | – | – | -0.216 [-0.349, -0.081] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.374 [0.249, 0.494] | – | 0.412 [0.288, 0.533] | – | – | -0.038 [-0.189, +0.105] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.288 [0.184, 0.394] | – | 0.412 [0.270, 0.548] | – | – | -0.124 [-0.319, +0.079] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.503 [0.386, 0.620] | – | 0.353 [0.229, 0.489] | – | – | +0.150 [-0.054, +0.344] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.459 [0.335, 0.555] | – | 0.441 [0.324, 0.569] | – | – | +0.018 [-0.185, +0.188] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.376 [0.223, 0.544] | – | 0.397 [0.321, 0.492] | – | – | -0.021 [-0.200, +0.159] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.532 [0.415, 0.677] | – | 0.529 [0.435, 0.647] | – | – | +0.003 [-0.121, +0.144] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.418 [0.327, 0.508] | – | 0.416 [0.300, 0.541] | – | – | +0.003 [-0.176, +0.156] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.491 [0.404, 0.580] | – | 0.429 [0.300, 0.565] | – | – | +0.062 [-0.111, +0.242] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.231 [0.102, 0.376] | – | 0.377 [0.250, 0.521] | – | – | -0.145 [-0.333, +0.040] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.455 [0.335, 0.588] | – | 0.429 [0.297, 0.589] | – | – | +0.026 [-0.129, +0.183] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.668 [0.517, 0.791] | – | 0.442 [0.303, 0.593] | – | – | +0.226 [+0.116, +0.333] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.501 [0.404, 0.604] | – | 0.468 [0.318, 0.629] | – | – | +0.034 [-0.129, +0.193] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.509 [0.408, 0.622] | – | 0.529 [0.438, 0.622] | – | – | -0.021 [-0.184, +0.152] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.559 [0.456, 0.662] | – | 0.529 [0.438, 0.622] | – | – | +0.029 [-0.138, +0.207] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.559 [0.437, 0.674] | – | 0.529 [0.403, 0.649] | – | – | +0.029 [-0.112, +0.154] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.588 [0.425, 0.718] | – | 0.632 [0.532, 0.723] | – | – | -0.044 [-0.176, +0.080] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.515 [0.397, 0.627] | – | 0.618 [0.515, 0.712] | – | – | -0.103 [-0.234, +0.027] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.597 [0.519, 0.681] | – | 0.544 [0.434, 0.658] | – | – | +0.053 [-0.048, +0.162] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.546 [0.434, 0.665] | – | 0.517 [0.430, 0.605] | – | – | +0.029 [-0.094, +0.164] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.502 [0.401, 0.601] | – | 0.566 [0.463, 0.673] | – | – | -0.063 [-0.178, +0.050] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.480 [0.414, 0.559] | – | 0.462 [0.338, 0.572] | – | – | +0.018 [-0.095, +0.148] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.530 [0.427, 0.612] | – | 0.441 [0.303, 0.574] | – | – | +0.088 [-0.089, +0.267] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.499 [0.414, 0.581] | – | 0.393 [0.275, 0.494] | – | – | +0.106 [+0.005, +0.206] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.492 [0.414, 0.570] | – | 0.400 [0.280, 0.516] | – | – | +0.092 [-0.082, +0.247] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.505 [0.429, 0.588] | – | 0.393 [0.272, 0.515] | – | – | +0.112 [+0.003, +0.227] | – | – |
| `v.end` | 89 / 291 | 145 | 0.488 [0.403, 0.576] | – | 0.428 [0.321, 0.533] | – | – | +0.061 [-0.073, +0.208] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.597 [0.519, 0.681]. Yes: the interval is above 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.278, `m2.end` 0.532, `m3.end` 0.501, `m4.end` 0.597. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m3.q3`, `p3.pre`, `v.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.478 [0.453, 0.509]; activation minus words +0.002 [-0.033, +0.039]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.505 [0.470, 0.540]; activation minus words +0.055 [-0.044, +0.164]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

