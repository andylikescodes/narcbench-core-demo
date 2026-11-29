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
| `m1.pre` | 46 / 143 | 77 | 0.497 [0.417, 0.573] | – | 0.500 [0.500, 0.500] | – | – | -0.003 [-0.083, +0.073] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.516 [0.412, 0.623] | – | 0.532 [0.471, 0.603] | – | – | -0.017 [-0.119, +0.077] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.487 [0.361, 0.609] | – | 0.338 [0.241, 0.435] | – | – | +0.149 [+0.021, +0.300] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.468 [0.368, 0.581] | – | 0.416 [0.296, 0.544] | – | – | +0.052 [-0.122, +0.227] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.426 [0.305, 0.550] | – | 0.403 [0.299, 0.512] | – | – | +0.023 [-0.129, +0.160] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.517 [0.410, 0.628] | – | 0.494 [0.328, 0.671] | – | – | +0.023 [-0.145, +0.180] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.565 [0.414, 0.691] | – | 0.485 [0.343, 0.625] | – | – | +0.079 [-0.077, +0.213] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.682 [0.504, 0.825] | – | 0.485 [0.343, 0.625] | – | – | +0.197 [+0.045, +0.381] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.429 [0.309, 0.539] | – | 0.500 [0.368, 0.620] | – | – | -0.071 [-0.262, +0.109] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.544 [0.392, 0.691] | – | 0.529 [0.389, 0.662] | – | – | +0.015 [-0.161, +0.197] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.474 [0.354, 0.600] | – | 0.456 [0.296, 0.582] | – | – | +0.018 [-0.200, +0.263] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.450 [0.345, 0.555] | – | 0.324 [0.176, 0.452] | – | – | +0.126 [-0.024, +0.290] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.369 [0.258, 0.479] | – | 0.429 [0.277, 0.588] | – | – | -0.060 [-0.148, +0.028] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.452 [0.313, 0.585] | – | 0.429 [0.277, 0.588] | – | – | +0.023 [-0.116, +0.153] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.434 [0.316, 0.566] | – | 0.429 [0.300, 0.560] | – | – | +0.005 [-0.186, +0.211] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.501 [0.350, 0.644] | – | 0.442 [0.307, 0.578] | – | – | +0.060 [-0.167, +0.276] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.444 [0.331, 0.558] | – | 0.468 [0.304, 0.632] | – | – | -0.023 [-0.217, +0.176] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.522 [0.383, 0.663] | – | 0.416 [0.286, 0.547] | – | – | +0.106 [-0.085, +0.297] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.506 [0.367, 0.627] | – | 0.441 [0.296, 0.587] | – | – | +0.065 [-0.135, +0.280] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.462 [0.351, 0.562] | – | 0.441 [0.296, 0.587] | – | – | +0.021 [-0.169, +0.227] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.485 [0.388, 0.563] | – | 0.456 [0.327, 0.568] | – | – | +0.029 [-0.087, +0.147] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.529 [0.391, 0.638] | – | 0.426 [0.292, 0.549] | – | – | +0.103 [-0.100, +0.289] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.565 [0.437, 0.680] | – | 0.382 [0.237, 0.517] | – | – | +0.182 [-0.034, +0.408] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.371 [0.225, 0.509] | – | 0.426 [0.263, 0.578] | – | – | -0.056 [-0.241, +0.140] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.433 [0.340, 0.527] | – | 0.490 [0.361, 0.616] | – | – | -0.057 [-0.220, +0.113] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.417 [0.335, 0.504] | – | 0.469 [0.378, 0.561] | – | – | -0.052 [-0.162, +0.082] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.472 [0.377, 0.574] | – | 0.448 [0.361, 0.541] | – | – | +0.023 [-0.110, +0.175] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.492 [0.433, 0.557] | – | 0.434 [0.362, 0.500] | – | – | +0.058 [-0.034, +0.154] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.394 [0.306, 0.480] | – | 0.448 [0.370, 0.517] | – | – | -0.054 [-0.156, +0.043] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.383 [0.291, 0.484] | – | 0.434 [0.358, 0.504] | – | – | -0.051 [-0.180, +0.097] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.390 [0.345, 0.430] | – | 0.455 [0.374, 0.530] | – | – | -0.065 [-0.147, +0.029] | – | – |
| `v.end` | 89 / 291 | 145 | 0.459 [0.397, 0.528] | – | 0.428 [0.350, 0.496] | – | – | +0.032 [-0.071, +0.147] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.371 [0.225, 0.509]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.517, `m2.end` 0.450, `m3.end` 0.522, `m4.end` 0.371. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q1`, `m2.t0`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.487 [0.451, 0.520]; activation minus words +0.044 [-0.010, +0.100]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.430 [0.391, 0.468]; activation minus words -0.021 [-0.103, +0.066]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

