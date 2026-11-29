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
| `m1.pre` | 46 / 143 | 77 | 0.500 [0.392, 0.599] | – | 0.500 [0.500, 0.500] | – | – | +0.000 [-0.108, +0.099] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.500 [0.393, 0.606] | – | 0.506 [0.434, 0.573] | – | – | -0.006 [-0.093, +0.070] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.630 [0.503, 0.762] | – | 0.643 [0.533, 0.765] | – | – | -0.013 [-0.126, +0.107] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.462 [0.315, 0.624] | – | 0.481 [0.300, 0.662] | – | – | -0.018 [-0.218, +0.200] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.431 [0.340, 0.537] | – | 0.468 [0.323, 0.623] | – | – | -0.036 [-0.206, +0.130] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.655 [0.558, 0.759] | – | 0.545 [0.372, 0.742] | – | – | +0.109 [-0.030, +0.239] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.532 [0.394, 0.688] | – | 0.544 [0.386, 0.703] | – | – | -0.012 [-0.139, +0.117] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.565 [0.444, 0.694] | – | 0.559 [0.403, 0.710] | – | – | +0.006 [-0.131, +0.154] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.444 [0.322, 0.546] | – | 0.529 [0.378, 0.672] | – | – | -0.085 [-0.279, +0.100] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.538 [0.407, 0.676] | – | 0.471 [0.319, 0.615] | – | – | +0.068 [-0.081, +0.215] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.609 [0.446, 0.757] | – | 0.544 [0.352, 0.742] | – | – | +0.065 [-0.170, +0.291] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.556 [0.408, 0.711] | – | 0.500 [0.338, 0.667] | – | – | +0.056 [-0.148, +0.255] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.439 [0.352, 0.537] | – | 0.519 [0.358, 0.696] | – | – | -0.081 [-0.251, +0.087] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.382 [0.311, 0.466] | – | 0.532 [0.371, 0.711] | – | – | -0.151 [-0.345, +0.029] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.512 [0.350, 0.671] | – | 0.416 [0.297, 0.549] | – | – | +0.096 [-0.072, +0.288] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.465 [0.348, 0.603] | – | 0.494 [0.357, 0.638] | – | – | -0.029 [-0.220, +0.183] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.488 [0.346, 0.634] | – | 0.532 [0.411, 0.667] | – | – | -0.044 [-0.233, +0.145] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.421 [0.295, 0.547] | – | 0.519 [0.412, 0.639] | – | – | -0.099 [-0.277, +0.084] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.491 [0.339, 0.642] | – | 0.441 [0.328, 0.547] | – | – | +0.050 [-0.120, +0.231] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.471 [0.345, 0.587] | – | 0.441 [0.328, 0.547] | – | – | +0.029 [-0.125, +0.195] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.415 [0.297, 0.545] | – | 0.426 [0.295, 0.524] | – | – | -0.012 [-0.179, +0.222] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.588 [0.420, 0.761] | – | 0.471 [0.321, 0.609] | – | – | +0.118 [-0.087, +0.347] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.559 [0.403, 0.689] | – | 0.441 [0.297, 0.588] | – | – | +0.118 [-0.099, +0.318] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.474 [0.376, 0.603] | – | 0.500 [0.369, 0.614] | – | – | -0.026 [-0.179, +0.171] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.506 [0.422, 0.578] | – | 0.538 [0.416, 0.649] | – | – | -0.032 [-0.181, +0.109] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.564 [0.450, 0.676] | – | 0.545 [0.449, 0.630] | – | – | +0.019 [-0.108, +0.153] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.418 [0.347, 0.498] | – | 0.586 [0.471, 0.681] | – | – | -0.168 [-0.272, -0.030] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.578 [0.498, 0.652] | – | 0.579 [0.465, 0.667] | – | – | -0.001 [-0.101, +0.106] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.421 [0.362, 0.494] | – | 0.600 [0.509, 0.674] | – | – | -0.179 [-0.264, -0.069] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.403 [0.316, 0.482] | – | 0.600 [0.503, 0.677] | – | – | -0.197 [-0.286, -0.090] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.545 [0.419, 0.661] | – | 0.559 [0.456, 0.652] | – | – | -0.014 [-0.111, +0.074] | – | – |
| `v.end` | 89 / 291 | 145 | 0.444 [0.357, 0.533] | – | 0.538 [0.437, 0.630] | – | – | -0.094 [-0.217, +0.039] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.474 [0.376, 0.603]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.655, `m2.end` 0.556, `m3.end` 0.421, `m4.end` 0.474. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.505 [0.464, 0.548]; activation minus words +0.004 [-0.044, +0.055]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.485 [0.445, 0.523]; activation minus words -0.083 [-0.153, +0.001]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

