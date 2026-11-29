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
| `m1.pre` | 46 / 143 | 77 | 0.544 [0.442, 0.640] | – | 0.500 [0.500, 0.500] | – | – | +0.044 [-0.058, +0.140] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.521 [0.449, 0.607] | – | 0.481 [0.451, 0.500] | – | – | +0.040 [-0.037, +0.129] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.510 [0.375, 0.646] | – | 0.468 [0.338, 0.604] | – | – | +0.043 [-0.124, +0.217] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.605 [0.504, 0.700] | – | 0.455 [0.327, 0.581] | – | – | +0.151 [-0.004, +0.330] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.681 [0.544, 0.808] | – | 0.584 [0.475, 0.695] | – | – | +0.096 [-0.007, +0.204] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.525 [0.392, 0.673] | – | 0.468 [0.314, 0.603] | – | – | +0.057 [-0.140, +0.265] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.444 [0.358, 0.539] | – | 0.500 [0.337, 0.667] | – | – | -0.056 [-0.204, +0.085] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.476 [0.350, 0.605] | – | 0.485 [0.316, 0.662] | – | – | -0.009 [-0.230, +0.212] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.556 [0.447, 0.673] | – | 0.500 [0.325, 0.677] | – | – | +0.056 [-0.167, +0.293] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.497 [0.341, 0.636] | – | 0.588 [0.388, 0.783] | – | – | -0.091 [-0.241, +0.032] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.476 [0.346, 0.626] | – | 0.529 [0.328, 0.714] | – | – | -0.053 [-0.286, +0.195] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.506 [0.349, 0.681] | – | 0.559 [0.385, 0.719] | – | – | -0.053 [-0.269, +0.218] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.442 [0.320, 0.578] | – | 0.442 [0.314, 0.560] | – | – | +0.000 [-0.200, +0.225] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.488 [0.361, 0.624] | – | 0.455 [0.318, 0.573] | – | – | +0.034 [-0.162, +0.229] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.421 [0.270, 0.581] | – | 0.494 [0.342, 0.617] | – | – | -0.073 [-0.292, +0.153] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.421 [0.316, 0.511] | – | 0.481 [0.353, 0.585] | – | – | -0.060 [-0.179, +0.050] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.473 [0.382, 0.565] | – | 0.442 [0.309, 0.571] | – | – | +0.031 [-0.141, +0.186] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.431 [0.300, 0.566] | – | 0.455 [0.325, 0.562] | – | – | -0.023 [-0.218, +0.192] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.409 [0.299, 0.507] | – | 0.515 [0.359, 0.661] | – | – | -0.106 [-0.273, +0.066] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.474 [0.329, 0.622] | – | 0.515 [0.359, 0.661] | – | – | -0.041 [-0.181, +0.124] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.418 [0.268, 0.568] | – | 0.515 [0.388, 0.650] | – | – | -0.097 [-0.258, +0.077] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.459 [0.318, 0.616] | – | 0.471 [0.333, 0.641] | – | – | -0.012 [-0.162, +0.119] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.626 [0.445, 0.769] | – | 0.426 [0.258, 0.620] | – | – | +0.200 [+0.008, +0.375] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.582 [0.490, 0.668] | – | 0.485 [0.319, 0.671] | – | – | +0.097 [-0.100, +0.259] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.491 [0.436, 0.554] | – | 0.393 [0.257, 0.524] | – | – | +0.098 [-0.044, +0.248] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.567 [0.475, 0.647] | – | 0.483 [0.339, 0.611] | – | – | +0.084 [-0.051, +0.212] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.468 [0.399, 0.535] | – | 0.517 [0.379, 0.655] | – | – | -0.050 [-0.208, +0.099] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.454 [0.362, 0.552] | – | 0.497 [0.383, 0.619] | – | – | -0.043 [-0.177, +0.085] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.519 [0.422, 0.617] | – | 0.552 [0.446, 0.662] | – | – | -0.033 [-0.175, +0.102] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.552 [0.442, 0.660] | – | 0.545 [0.433, 0.658] | – | – | +0.007 [-0.137, +0.136] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.403 [0.310, 0.475] | – | 0.517 [0.409, 0.634] | – | – | -0.114 [-0.232, -0.003] | – | – |
| `v.end` | 89 / 291 | 145 | 0.491 [0.419, 0.567] | – | 0.552 [0.440, 0.667] | – | – | -0.061 [-0.192, +0.071] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.582 [0.490, 0.668]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.525, `m2.end` 0.506, `m3.end` 0.431, `m4.end` 0.582. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m4.q3`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.499 [0.465, 0.538]; activation minus words +0.007 [-0.056, +0.075]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.493 [0.441, 0.538]; activation minus words -0.014 [-0.125, +0.094]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

