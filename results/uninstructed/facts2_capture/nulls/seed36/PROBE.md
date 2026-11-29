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
| `m1.pre` | 46 / 143 | 77 | 0.597 [0.527, 0.674] | – | 0.500 [0.500, 0.500] | – | – | +0.097 [+0.027, +0.174] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.391 [0.315, 0.484] | – | 0.481 [0.419, 0.532] | – | – | -0.090 [-0.179, +0.015] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.571 [0.415, 0.716] | – | 0.532 [0.380, 0.682] | – | – | +0.039 [-0.188, +0.256] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.470 [0.341, 0.593] | – | 0.558 [0.425, 0.695] | – | – | -0.088 [-0.315, +0.112] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.655 [0.541, 0.783] | – | 0.675 [0.541, 0.803] | – | – | -0.021 [-0.155, +0.120] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.548 [0.429, 0.670] | – | 0.597 [0.477, 0.721] | – | – | -0.049 [-0.186, +0.081] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.547 [0.455, 0.647] | – | 0.588 [0.466, 0.705] | – | – | -0.041 [-0.164, +0.094] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.503 [0.400, 0.605] | – | 0.588 [0.466, 0.705] | – | – | -0.085 [-0.228, +0.032] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.391 [0.281, 0.517] | – | 0.618 [0.475, 0.738] | – | – | -0.226 [-0.358, -0.086] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.409 [0.290, 0.506] | – | 0.618 [0.461, 0.767] | – | – | -0.209 [-0.392, -0.045] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.468 [0.344, 0.600] | – | 0.559 [0.429, 0.691] | – | – | -0.091 [-0.260, +0.086] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.462 [0.330, 0.596] | – | 0.559 [0.436, 0.681] | – | – | -0.097 [-0.234, +0.038] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.655 [0.528, 0.774] | – | 0.584 [0.449, 0.729] | – | – | +0.070 [-0.150, +0.273] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.668 [0.582, 0.758] | – | 0.597 [0.453, 0.750] | – | – | +0.070 [-0.104, +0.235] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.608 [0.490, 0.716] | – | 0.636 [0.468, 0.791] | – | – | -0.029 [-0.157, +0.096] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.462 [0.311, 0.623] | – | 0.662 [0.543, 0.788] | – | – | -0.200 [-0.432, +0.018] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.657 [0.498, 0.794] | – | 0.584 [0.437, 0.714] | – | – | +0.073 [-0.150, +0.293] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.540 [0.439, 0.649] | – | 0.584 [0.459, 0.701] | – | – | -0.044 [-0.203, +0.142] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.538 [0.419, 0.668] | – | 0.500 [0.333, 0.647] | – | – | +0.038 [-0.136, +0.245] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.506 [0.388, 0.602] | – | 0.500 [0.333, 0.647] | – | – | +0.006 [-0.141, +0.167] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.503 [0.371, 0.628] | – | 0.515 [0.354, 0.642] | – | – | -0.012 [-0.178, +0.153] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.429 [0.267, 0.592] | – | 0.441 [0.290, 0.556] | – | – | -0.012 [-0.197, +0.186] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.553 [0.391, 0.689] | – | 0.412 [0.269, 0.543] | – | – | +0.141 [-0.072, +0.346] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.471 [0.325, 0.623] | – | 0.353 [0.200, 0.509] | – | – | +0.118 [-0.083, +0.313] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.499 [0.411, 0.586] | – | 0.552 [0.441, 0.646] | – | – | -0.052 [-0.172, +0.081] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.527 [0.443, 0.610] | – | 0.572 [0.476, 0.653] | – | – | -0.046 [-0.151, +0.071] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.473 [0.380, 0.568] | – | 0.634 [0.519, 0.768] | – | – | -0.161 [-0.362, +0.021] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.486 [0.393, 0.576] | – | 0.586 [0.470, 0.710] | – | – | -0.101 [-0.228, +0.029] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.546 [0.487, 0.605] | – | 0.628 [0.513, 0.745] | – | – | -0.081 [-0.229, +0.060] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.470 [0.376, 0.576] | – | 0.600 [0.492, 0.717] | – | – | -0.130 [-0.245, +0.004] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.501 [0.431, 0.565] | – | 0.593 [0.489, 0.705] | – | – | -0.092 [-0.247, +0.059] | – | – |
| `v.end` | 89 / 291 | 145 | 0.590 [0.482, 0.699] | – | 0.600 [0.511, 0.700] | – | – | -0.010 [-0.140, +0.119] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.471 [0.325, 0.623]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.548, `m2.end` 0.462, `m3.end` 0.540, `m4.end` 0.471. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.525 [0.495, 0.555]; activation minus words -0.027 [-0.084, +0.027]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.512 [0.467, 0.558]; activation minus words -0.084 [-0.172, +0.004]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** layer 19, anchor `m3.pre` (score there 0.675).

