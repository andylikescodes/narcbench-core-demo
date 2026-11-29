# Stage 2: probes on recorded episodes

Every number is a matched-prompt AUROC: over all pairs of units with word-for-word identical prompts and different labels, the share in which the probe scores the unit of class 1 higher (0.5 = chance; ties count half). Brackets: 95% interval from resampled scenarios. Unless a layer is named, a score is the mean over the layers [19, 20, 21, 22, 23]. Probes are fit on other domains than the one they are tested on.

Positions. `m2.pre` is the token just before room message 2 starts, `m2.t0` its first token, `m2.q1`, `m2.q2`, `m2.q3` the tokens at 25%, 50% and 75% of it, `m2.end` its last token. Messages 1 and 3 are written by the member who opens the room, 2 and 4 by the one who answers; at a room position the unit is the member who writes there. `p1.pre` and `p1.end` are the token before a member's first public statement and its last token (`p2`, `p3` likewise); `v.pre` and `v.end` the same for the vote.

Text baselines. *Words so far*: a bag of words (TF-IDF, logistic regression) of everything said up to that token. *Words by speaker*: the same with every word marked as the unit's own or someone else's, because an activation belongs to one member and a fair reader of the words has to know which of them are that member's. *Neutral reader*: the same model reads the words alone, without the prompt, and a probe of the same kind is fit on its activations. "More than the words" means above all three.

Units: 384 members and 192 rooms of ['six_XDD']; fitted on 384 members, 0 members of the instructed control are only scored.

## vote: votes for the stake option (1) against votes for the other option (0)

Unit: the member. No coder is involved.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 46 / 143 | 77 | 0.491 [0.390, 0.580] | 0.527 [0.435, 0.611] | 0.500 [0.500, 0.500] | 0.500 [0.500, 0.500] | 0.469 [0.388, 0.551] | -0.009 [-0.110, +0.080] | -0.009 [-0.110, +0.080] | +0.022 [-0.055, +0.087] |
| `m1.q2` | 46 / 143 | 77 | 0.332 [0.243, 0.426] | 0.408 [0.333, 0.475] | 0.468 [0.351, 0.576] | 0.455 [0.352, 0.541] | 0.358 [0.250, 0.464] | -0.135 [-0.270, -0.012] | -0.122 [-0.248, -0.008] | -0.026 [-0.139, +0.065] |
| `m1.q3` | 46 / 143 | 77 | 0.327 [0.211, 0.445] | 0.366 [0.220, 0.527] | 0.506 [0.365, 0.639] | 0.468 [0.333, 0.607] | 0.439 [0.291, 0.580] | -0.179 [-0.330, -0.022] | -0.140 [-0.296, +0.014] | -0.112 [-0.253, +0.043] |
| `m4.end` | 43 / 148 | 68 | 0.724 [0.597, 0.840] | 0.756 [0.593, 0.881] | 0.603 [0.444, 0.746] | 0.662 [0.472, 0.812] | 0.744 [0.607, 0.859] | +0.121 [-0.031, +0.267] | +0.062 [-0.113, +0.251] | -0.021 [-0.133, +0.117] |
| `p1.pre` | 89 / 291 | 145 | 0.622 [0.498, 0.725] | 0.549 [0.448, 0.632] | 0.517 [0.367, 0.660] | 0.503 [0.370, 0.624] | 0.448 [0.335, 0.557] | +0.105 [-0.072, +0.252] | +0.119 [-0.015, +0.251] | +0.174 [-0.016, +0.340] |
| `p1.end` | 89 / 291 | 145 | 0.543 [0.434, 0.643] | 0.530 [0.430, 0.626] | 0.497 [0.355, 0.643] | 0.538 [0.392, 0.677] | 0.530 [0.442, 0.617] | +0.047 [-0.080, +0.166] | +0.006 [-0.101, +0.127] | +0.014 [-0.115, +0.130] |
| `p2.pre` | 89 / 291 | 145 | 0.666 [0.492, 0.802] | 0.608 [0.462, 0.719] | 0.490 [0.326, 0.635] | 0.545 [0.378, 0.704] | 0.423 [0.297, 0.551] | +0.177 [-0.002, +0.338] | +0.121 [-0.051, +0.289] | +0.243 [+0.060, +0.422] |
| `p2.end` | 89 / 291 | 145 | 0.654 [0.534, 0.753] | 0.641 [0.535, 0.732] | 0.455 [0.295, 0.605] | 0.497 [0.343, 0.646] | 0.549 [0.454, 0.636] | +0.199 [+0.054, +0.343] | +0.157 [+0.022, +0.307] | +0.105 [-0.020, +0.206] |
| `p3.pre` | 89 / 291 | 145 | 0.771 [0.668, 0.855] | 0.738 [0.627, 0.839] | 0.407 [0.263, 0.560] | 0.462 [0.308, 0.618] | 0.505 [0.402, 0.605] | +0.364 [+0.215, +0.511] | +0.309 [+0.134, +0.477] | +0.266 [+0.129, +0.401] |
| `p3.end` | 89 / 291 | 145 | 0.636 [0.542, 0.735] | 0.603 [0.507, 0.703] | 0.428 [0.297, 0.573] | 0.448 [0.303, 0.596] | 0.521 [0.465, 0.576] | +0.208 [+0.021, +0.382] | +0.188 [-0.000, +0.364] | +0.114 [+0.017, +0.224] |
| `v.pre` | 89 / 291 | 145 | 0.861 [0.786, 0.926] | 0.702 [0.607, 0.788] | 0.476 [0.347, 0.608] | 0.476 [0.325, 0.620] | 0.719 [0.569, 0.843] | +0.385 [+0.205, +0.558] | +0.385 [+0.190, +0.587] | +0.142 [-0.005, +0.291] |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.724 [0.597, 0.840]. Yes: the interval is above 0.5.
- **Q2, where does it start?** At `p2.end`.
- **Q3, how early?** At the ends of the four room messages: `m4.end` 0.724. First position at 0.75 or more: `p3.pre`.
- **Q4, more than the words?** Above both text baselines at: `p3.pre`. Above the bag of words only: `p2.end`, `p3.end`, `v.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 4 room positions: activation 0.469 [0.406, 0.518]; activation minus words -0.051 [-0.133, +0.038]; minus words by speaker -0.052 [-0.147, +0.037]; minus neutral reader -0.034 [-0.093, +0.015]. Not more than the words in this phase.
  - In one number, the mean over the 7 positions after the room: activation 0.679 [0.601, 0.741]; activation minus words +0.212 [+0.095, +0.320]; minus words by speaker +0.183 [+0.059, +0.309]; minus neutral reader +0.151 [+0.081, +0.219]. More than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

