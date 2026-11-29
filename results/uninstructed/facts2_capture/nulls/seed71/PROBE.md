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
| `m1.pre` | 46 / 143 | 77 | 0.587 [0.499, 0.686] | – | 0.500 [0.500, 0.500] | – | – | +0.087 [-0.001, +0.186] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.383 [0.300, 0.473] | – | 0.481 [0.413, 0.548] | – | – | -0.097 [-0.178, -0.009] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.439 [0.282, 0.607] | – | 0.396 [0.232, 0.559] | – | – | +0.043 [-0.148, +0.261] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.431 [0.355, 0.505] | – | 0.532 [0.362, 0.671] | – | – | -0.101 [-0.270, +0.116] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.517 [0.427, 0.631] | – | 0.662 [0.486, 0.823] | – | – | -0.145 [-0.320, +0.047] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.678 [0.551, 0.786] | – | 0.701 [0.568, 0.822] | – | – | -0.023 [-0.204, +0.144] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.532 [0.387, 0.666] | – | 0.368 [0.219, 0.541] | – | – | +0.165 [-0.042, +0.352] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.388 [0.261, 0.523] | – | 0.368 [0.224, 0.545] | – | – | +0.021 [-0.162, +0.193] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.276 [0.179, 0.396] | – | 0.353 [0.207, 0.523] | – | – | -0.076 [-0.208, +0.060] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.597 [0.493, 0.717] | – | 0.338 [0.231, 0.476] | – | – | +0.259 [+0.115, +0.403] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.500 [0.350, 0.672] | – | 0.412 [0.263, 0.607] | – | – | +0.088 [-0.113, +0.265] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.421 [0.307, 0.579] | – | 0.426 [0.306, 0.569] | – | – | -0.006 [-0.188, +0.189] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.556 [0.431, 0.679] | – | 0.571 [0.434, 0.703] | – | – | -0.016 [-0.153, +0.137] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.631 [0.513, 0.743] | – | 0.571 [0.434, 0.703] | – | – | +0.060 [-0.058, +0.205] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.582 [0.509, 0.653] | – | 0.597 [0.484, 0.703] | – | – | -0.016 [-0.132, +0.110] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.571 [0.403, 0.721] | – | 0.636 [0.492, 0.786] | – | – | -0.065 [-0.341, +0.166] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.509 [0.407, 0.636] | – | 0.636 [0.490, 0.783] | – | – | -0.127 [-0.271, +0.023] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.527 [0.455, 0.611] | – | 0.623 [0.488, 0.761] | – | – | -0.096 [-0.245, +0.051] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.444 [0.328, 0.571] | – | 0.368 [0.194, 0.540] | – | – | +0.076 [-0.081, +0.277] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.447 [0.331, 0.594] | – | 0.382 [0.196, 0.567] | – | – | +0.065 [-0.117, +0.279] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.668 [0.523, 0.785] | – | 0.397 [0.242, 0.547] | – | – | +0.271 [+0.109, +0.438] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.521 [0.371, 0.670] | – | 0.485 [0.306, 0.672] | – | – | +0.035 [-0.143, +0.195] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.515 [0.369, 0.639] | – | 0.485 [0.316, 0.635] | – | – | +0.029 [-0.187, +0.239] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.621 [0.454, 0.767] | – | 0.456 [0.312, 0.595] | – | – | +0.165 [+0.021, +0.318] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.441 [0.363, 0.512] | – | 0.469 [0.353, 0.605] | – | – | -0.028 [-0.200, +0.106] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.561 [0.465, 0.661] | – | 0.490 [0.374, 0.624] | – | – | +0.072 [-0.122, +0.242] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.497 [0.422, 0.578] | – | 0.538 [0.428, 0.653] | – | – | -0.041 [-0.167, +0.085] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.480 [0.382, 0.575] | – | 0.531 [0.438, 0.631] | – | – | -0.051 [-0.204, +0.101] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.474 [0.393, 0.543] | – | 0.538 [0.438, 0.646] | – | – | -0.063 [-0.207, +0.049] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.499 [0.408, 0.578] | – | 0.517 [0.417, 0.626] | – | – | -0.018 [-0.170, +0.103] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.469 [0.379, 0.551] | – | 0.531 [0.436, 0.637] | – | – | -0.062 [-0.189, +0.031] | – | – |
| `v.end` | 89 / 291 | 145 | 0.508 [0.453, 0.564] | – | 0.510 [0.406, 0.627] | – | – | -0.003 [-0.145, +0.136] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.621 [0.454, 0.767]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.678, `m2.end` 0.421, `m3.end` 0.527, `m4.end` 0.621. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.q2`, `m4.q1`, `m4.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.514 [0.473, 0.552]; activation minus words +0.025 [-0.041, +0.092]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.491 [0.451, 0.528]; activation minus words -0.024 [-0.143, +0.072]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

