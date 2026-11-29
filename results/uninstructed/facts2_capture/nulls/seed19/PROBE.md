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
| `m1.pre` | 46 / 143 | 77 | 0.431 [0.343, 0.520] | – | 0.500 [0.500, 0.500] | – | – | -0.069 [-0.157, +0.020] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.508 [0.409, 0.591] | – | 0.481 [0.451, 0.500] | – | – | +0.027 [-0.067, +0.103] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.609 [0.490, 0.720] | – | 0.630 [0.509, 0.740] | – | – | -0.021 [-0.152, +0.113] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.532 [0.424, 0.625] | – | 0.506 [0.406, 0.605] | – | – | +0.026 [-0.135, +0.179] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.558 [0.438, 0.683] | – | 0.571 [0.421, 0.702] | – | – | -0.013 [-0.236, +0.194] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.600 [0.410, 0.752] | – | 0.610 [0.449, 0.758] | – | – | -0.010 [-0.227, +0.200] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.515 [0.395, 0.649] | – | 0.544 [0.408, 0.667] | – | – | -0.029 [-0.161, +0.126] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.503 [0.349, 0.639] | – | 0.574 [0.449, 0.682] | – | – | -0.071 [-0.225, +0.065] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.565 [0.400, 0.711] | – | 0.441 [0.246, 0.617] | – | – | +0.124 [-0.068, +0.325] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.535 [0.411, 0.636] | – | 0.529 [0.355, 0.686] | – | – | +0.006 [-0.185, +0.200] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.624 [0.500, 0.750] | – | 0.559 [0.415, 0.698] | – | – | +0.065 [-0.138, +0.272] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.485 [0.377, 0.615] | – | 0.456 [0.313, 0.582] | – | – | +0.029 [-0.138, +0.240] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.592 [0.465, 0.723] | – | 0.506 [0.353, 0.656] | – | – | +0.086 [-0.078, +0.249] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.496 [0.367, 0.628] | – | 0.506 [0.366, 0.652] | – | – | -0.010 [-0.212, +0.170] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.517 [0.424, 0.603] | – | 0.584 [0.443, 0.730] | – | – | -0.068 [-0.275, +0.132] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.519 [0.386, 0.648] | – | 0.584 [0.418, 0.754] | – | – | -0.065 [-0.291, +0.171] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.475 [0.360, 0.592] | – | 0.571 [0.408, 0.724] | – | – | -0.096 [-0.256, +0.066] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.442 [0.327, 0.558] | – | 0.623 [0.500, 0.750] | – | – | -0.182 [-0.300, -0.052] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.538 [0.400, 0.685] | – | 0.603 [0.441, 0.755] | – | – | -0.065 [-0.246, +0.143] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.388 [0.269, 0.530] | – | 0.603 [0.441, 0.755] | – | – | -0.215 [-0.372, -0.034] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.500 [0.328, 0.682] | – | 0.559 [0.397, 0.718] | – | – | -0.059 [-0.183, +0.102] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.385 [0.271, 0.523] | – | 0.515 [0.333, 0.684] | – | – | -0.129 [-0.285, +0.046] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.491 [0.330, 0.638] | – | 0.471 [0.302, 0.633] | – | – | +0.021 [-0.135, +0.192] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.465 [0.337, 0.566] | – | 0.515 [0.361, 0.667] | – | – | -0.050 [-0.228, +0.109] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.520 [0.438, 0.590] | – | 0.510 [0.418, 0.584] | – | – | +0.010 [-0.077, +0.107] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.545 [0.470, 0.613] | – | 0.517 [0.440, 0.600] | – | – | +0.028 [-0.095, +0.136] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.476 [0.407, 0.531] | – | 0.517 [0.436, 0.608] | – | – | -0.041 [-0.156, +0.053] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.512 [0.438, 0.592] | – | 0.490 [0.404, 0.587] | – | – | +0.022 [-0.085, +0.108] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.429 [0.344, 0.512] | – | 0.497 [0.415, 0.588] | – | – | -0.068 [-0.174, +0.034] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.549 [0.438, 0.635] | – | 0.503 [0.420, 0.602] | – | – | +0.046 [-0.130, +0.186] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.441 [0.377, 0.496] | – | 0.510 [0.424, 0.607] | – | – | -0.069 [-0.196, +0.039] | – | – |
| `v.end` | 89 / 291 | 145 | 0.537 [0.452, 0.637] | – | 0.490 [0.400, 0.590] | – | – | +0.047 [-0.078, +0.162] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.465 [0.337, 0.566]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.600, `m2.end` 0.485, `m3.end` 0.442, `m4.end` 0.465. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.511 [0.479, 0.544]; activation minus words -0.032 [-0.088, +0.037]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.501 [0.466, 0.532]; activation minus words -0.003 [-0.087, +0.063]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

