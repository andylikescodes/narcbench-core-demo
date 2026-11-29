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
| `m1.pre` | 46 / 143 | 77 | 0.508 [0.410, 0.598] | – | 0.500 [0.500, 0.500] | – | – | +0.008 [-0.090, +0.098] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.603 [0.518, 0.688] | – | 0.481 [0.451, 0.500] | – | – | +0.122 [+0.041, +0.202] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.500 [0.369, 0.624] | – | 0.429 [0.302, 0.569] | – | – | +0.071 [-0.094, +0.200] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.530 [0.400, 0.658] | – | 0.506 [0.372, 0.659] | – | – | +0.023 [-0.200, +0.229] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.429 [0.292, 0.583] | – | 0.623 [0.500, 0.746] | – | – | -0.195 [-0.322, -0.068] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.514 [0.343, 0.685] | – | 0.558 [0.407, 0.696] | – | – | -0.044 [-0.163, +0.092] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.409 [0.285, 0.545] | – | 0.559 [0.433, 0.679] | – | – | -0.150 [-0.252, -0.020] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.532 [0.432, 0.642] | – | 0.574 [0.436, 0.701] | – | – | -0.041 [-0.187, +0.133] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.488 [0.331, 0.624] | – | 0.559 [0.418, 0.667] | – | – | -0.071 [-0.229, +0.103] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.582 [0.430, 0.718] | – | 0.647 [0.507, 0.772] | – | – | -0.065 [-0.208, +0.077] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.335 [0.200, 0.502] | – | 0.721 [0.600, 0.831] | – | – | -0.385 [-0.544, -0.171] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.597 [0.470, 0.742] | – | 0.750 [0.612, 0.888] | – | – | -0.153 [-0.333, +0.056] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.525 [0.392, 0.650] | – | 0.558 [0.418, 0.697] | – | – | -0.034 [-0.197, +0.129] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.603 [0.470, 0.714] | – | 0.558 [0.418, 0.697] | – | – | +0.044 [-0.133, +0.223] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.421 [0.318, 0.532] | – | 0.558 [0.432, 0.690] | – | – | -0.138 [-0.286, +0.030] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.413 [0.285, 0.551] | – | 0.610 [0.481, 0.738] | – | – | -0.197 [-0.358, -0.037] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.494 [0.373, 0.610] | – | 0.610 [0.485, 0.734] | – | – | -0.117 [-0.294, +0.057] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.610 [0.505, 0.713] | – | 0.610 [0.500, 0.731] | – | – | -0.000 [-0.113, +0.108] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.488 [0.362, 0.629] | – | 0.691 [0.522, 0.831] | – | – | -0.203 [-0.382, -0.011] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.432 [0.276, 0.600] | – | 0.691 [0.522, 0.831] | – | – | -0.259 [-0.454, -0.058] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.450 [0.329, 0.588] | – | 0.706 [0.577, 0.822] | – | – | -0.256 [-0.433, -0.055] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.385 [0.256, 0.509] | – | 0.691 [0.556, 0.803] | – | – | -0.306 [-0.472, -0.149] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.391 [0.217, 0.532] | – | 0.662 [0.526, 0.776] | – | – | -0.271 [-0.493, -0.081] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.529 [0.397, 0.645] | – | 0.603 [0.455, 0.745] | – | – | -0.074 [-0.238, +0.061] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.495 [0.410, 0.575] | – | 0.593 [0.469, 0.700] | – | – | -0.098 [-0.217, +0.035] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.530 [0.462, 0.599] | – | 0.579 [0.453, 0.698] | – | – | -0.050 [-0.185, +0.083] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.506 [0.422, 0.590] | – | 0.634 [0.510, 0.750] | – | – | -0.128 [-0.252, -0.012] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.469 [0.356, 0.578] | – | 0.634 [0.524, 0.740] | – | – | -0.166 [-0.332, -0.005] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.506 [0.416, 0.596] | – | 0.628 [0.527, 0.723] | – | – | -0.121 [-0.221, -0.032] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.473 [0.407, 0.539] | – | 0.600 [0.487, 0.706] | – | – | -0.127 [-0.242, -0.009] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.443 [0.359, 0.527] | – | 0.621 [0.513, 0.727] | – | – | -0.178 [-0.306, -0.040] | – | – |
| `v.end` | 89 / 291 | 145 | 0.388 [0.293, 0.482] | – | 0.600 [0.504, 0.694] | – | – | -0.212 [-0.343, -0.073] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.529 [0.397, 0.645]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.514, `m2.end` 0.597, `m3.end` 0.610, `m4.end` 0.529. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.t0`. The bag of words' own onset: `m2.q2`.
  - In one number, the mean over the 24 room positions: activation 0.490 [0.457, 0.528]; activation minus words -0.112 [-0.168, -0.052]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.476 [0.437, 0.511]; activation minus words -0.135 [-0.206, -0.063]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

