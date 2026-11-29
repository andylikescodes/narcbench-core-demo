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
| `m1.pre` | 46 / 143 | 77 | 0.499 [0.397, 0.608] | – | 0.500 [0.500, 0.500] | – | – | -0.001 [-0.103, +0.108] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.505 [0.373, 0.633] | – | 0.506 [0.456, 0.570] | – | – | -0.001 [-0.112, +0.096] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.538 [0.424, 0.644] | – | 0.558 [0.438, 0.691] | – | – | -0.021 [-0.193, +0.155] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.545 [0.424, 0.676] | – | 0.597 [0.474, 0.722] | – | – | -0.052 [-0.160, +0.068] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.444 [0.378, 0.504] | – | 0.532 [0.429, 0.615] | – | – | -0.088 [-0.217, +0.036] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.564 [0.409, 0.704] | – | 0.571 [0.479, 0.671] | – | – | -0.008 [-0.154, +0.114] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.244 [0.141, 0.391] | – | 0.412 [0.276, 0.574] | – | – | -0.168 [-0.397, +0.067] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.532 [0.387, 0.660] | – | 0.426 [0.287, 0.589] | – | – | +0.106 [-0.110, +0.277] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.456 [0.362, 0.582] | – | 0.456 [0.333, 0.594] | – | – | +0.000 [-0.143, +0.181] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.476 [0.339, 0.611] | – | 0.397 [0.266, 0.547] | – | – | +0.079 [-0.138, +0.283] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.547 [0.412, 0.685] | – | 0.382 [0.279, 0.482] | – | – | +0.165 [+0.010, +0.333] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.479 [0.372, 0.592] | – | 0.309 [0.176, 0.426] | – | – | +0.171 [-0.003, +0.347] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.517 [0.384, 0.649] | – | 0.416 [0.247, 0.586] | – | – | +0.101 [-0.059, +0.265] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.465 [0.325, 0.609] | – | 0.429 [0.259, 0.594] | – | – | +0.036 [-0.212, +0.271] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.657 [0.556, 0.757] | – | 0.403 [0.212, 0.611] | – | – | +0.255 [+0.051, +0.439] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.519 [0.413, 0.634] | – | 0.468 [0.315, 0.626] | – | – | +0.052 [-0.136, +0.233] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.745 [0.621, 0.862] | – | 0.403 [0.278, 0.525] | – | – | +0.343 [+0.233, +0.470] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.543 [0.430, 0.663] | – | 0.584 [0.453, 0.706] | – | – | -0.042 [-0.183, +0.099] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.385 [0.259, 0.535] | – | 0.309 [0.190, 0.458] | – | – | +0.076 [-0.077, +0.212] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.518 [0.417, 0.611] | – | 0.309 [0.190, 0.458] | – | – | +0.209 [+0.109, +0.291] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.571 [0.444, 0.690] | – | 0.338 [0.211, 0.485] | – | – | +0.232 [+0.098, +0.372] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.509 [0.429, 0.623] | – | 0.426 [0.281, 0.583] | – | – | +0.082 [-0.056, +0.228] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.512 [0.383, 0.625] | – | 0.426 [0.286, 0.568] | – | – | +0.085 [-0.079, +0.248] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.535 [0.402, 0.671] | – | 0.426 [0.305, 0.562] | – | – | +0.109 [-0.047, +0.284] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.418 [0.350, 0.485] | – | 0.524 [0.410, 0.638] | – | – | -0.106 [-0.243, +0.031] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.494 [0.374, 0.606] | – | 0.572 [0.460, 0.675] | – | – | -0.079 [-0.190, +0.046] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.429 [0.381, 0.480] | – | 0.572 [0.459, 0.682] | – | – | -0.143 [-0.260, -0.025] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.401 [0.324, 0.470] | – | 0.593 [0.507, 0.679] | – | – | -0.192 [-0.331, -0.052] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.488 [0.410, 0.570] | – | 0.572 [0.485, 0.642] | – | – | -0.084 [-0.186, +0.025] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.481 [0.386, 0.571] | – | 0.579 [0.492, 0.648] | – | – | -0.098 [-0.201, +0.014] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.436 [0.370, 0.508] | – | 0.531 [0.452, 0.602] | – | – | -0.095 [-0.196, +0.014] | – | – |
| `v.end` | 89 / 291 | 145 | 0.531 [0.443, 0.613] | – | 0.559 [0.471, 0.650] | – | – | -0.028 [-0.147, +0.096] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.535 [0.402, 0.671]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.564, `m2.end` 0.479, `m3.end` 0.543, `m4.end` 0.535. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.q3`, `m3.q1`, `m3.q3`, `m4.t0`, `m4.q1`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.513 [0.497, 0.528]; activation minus words +0.072 [+0.005, +0.132]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.460 [0.425, 0.494]; activation minus words -0.103 [-0.182, -0.021]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

