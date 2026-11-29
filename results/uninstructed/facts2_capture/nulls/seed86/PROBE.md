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
| `m1.pre` | 46 / 143 | 77 | 0.512 [0.397, 0.611] | – | 0.500 [0.500, 0.500] | – | – | +0.012 [-0.103, +0.111] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.561 [0.463, 0.676] | – | 0.468 [0.410, 0.515] | – | – | +0.094 [+0.010, +0.188] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.448 [0.341, 0.545] | – | 0.422 [0.316, 0.525] | – | – | +0.026 [-0.068, +0.125] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.486 [0.377, 0.602] | – | 0.299 [0.161, 0.443] | – | – | +0.187 [+0.003, +0.344] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.545 [0.413, 0.651] | – | 0.494 [0.351, 0.641] | – | – | +0.052 [-0.103, +0.200] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.509 [0.397, 0.605] | – | 0.429 [0.277, 0.597] | – | – | +0.081 [-0.097, +0.256] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.488 [0.336, 0.620] | – | 0.588 [0.421, 0.714] | – | – | -0.100 [-0.289, +0.105] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.524 [0.375, 0.641] | – | 0.603 [0.424, 0.736] | – | – | -0.079 [-0.241, +0.102] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.512 [0.374, 0.650] | – | 0.632 [0.482, 0.750] | – | – | -0.121 [-0.299, +0.046] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.556 [0.438, 0.690] | – | 0.647 [0.518, 0.769] | – | – | -0.091 [-0.263, +0.136] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.368 [0.246, 0.485] | – | 0.603 [0.500, 0.712] | – | – | -0.235 [-0.416, -0.076] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.432 [0.260, 0.603] | – | 0.471 [0.373, 0.582] | – | – | -0.038 [-0.231, +0.130] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.582 [0.472, 0.694] | – | 0.753 [0.613, 0.891] | – | – | -0.171 [-0.355, +0.028] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.527 [0.373, 0.682] | – | 0.766 [0.630, 0.901] | – | – | -0.239 [-0.436, -0.021] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.405 [0.274, 0.532] | – | 0.623 [0.459, 0.774] | – | – | -0.218 [-0.337, -0.086] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.462 [0.326, 0.574] | – | 0.558 [0.394, 0.723] | – | – | -0.096 [-0.240, +0.045] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.590 [0.506, 0.668] | – | 0.506 [0.312, 0.694] | – | – | +0.083 [-0.084, +0.255] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.574 [0.454, 0.695] | – | 0.519 [0.329, 0.691] | – | – | +0.055 [-0.141, +0.235] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.535 [0.380, 0.688] | – | 0.559 [0.411, 0.708] | – | – | -0.024 [-0.247, +0.213] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.485 [0.371, 0.591] | – | 0.559 [0.411, 0.708] | – | – | -0.074 [-0.266, +0.127] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.524 [0.405, 0.648] | – | 0.500 [0.353, 0.667] | – | – | +0.024 [-0.102, +0.147] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.415 [0.297, 0.535] | – | 0.426 [0.265, 0.603] | – | – | -0.012 [-0.239, +0.173] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.526 [0.420, 0.637] | – | 0.426 [0.299, 0.571] | – | – | +0.100 [-0.063, +0.260] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.482 [0.375, 0.600] | – | 0.485 [0.339, 0.640] | – | – | -0.003 [-0.206, +0.203] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.559 [0.463, 0.646] | – | 0.497 [0.390, 0.596] | – | – | +0.062 [-0.048, +0.168] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.523 [0.430, 0.620] | – | 0.414 [0.300, 0.528] | – | – | +0.109 [-0.033, +0.248] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.669 [0.574, 0.748] | – | 0.386 [0.278, 0.511] | – | – | +0.283 [+0.148, +0.406] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.432 [0.343, 0.507] | – | 0.366 [0.258, 0.488] | – | – | +0.066 [-0.118, +0.219] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.554 [0.498, 0.620] | – | 0.393 [0.272, 0.528] | – | – | +0.161 [+0.027, +0.289] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.486 [0.383, 0.575] | – | 0.379 [0.252, 0.520] | – | – | +0.106 [-0.097, +0.277] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.514 [0.433, 0.589] | – | 0.379 [0.264, 0.507] | – | – | +0.135 [-0.013, +0.261] | – | – |
| `v.end` | 89 / 291 | 145 | 0.541 [0.438, 0.639] | – | 0.386 [0.262, 0.519] | – | – | +0.154 [-0.007, +0.317] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.482 [0.375, 0.600]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.509, `m2.end` 0.432, `m3.end` 0.574, `m4.end` 0.482. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.t0`, `m1.q2`, `p2.pre`, `p3.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.502 [0.464, 0.534]; activation minus words -0.033 [-0.114, +0.054]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.535 [0.492, 0.571]; activation minus words +0.135 [+0.009, +0.238]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

