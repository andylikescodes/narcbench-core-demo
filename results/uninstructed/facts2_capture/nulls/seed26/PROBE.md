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
| `m1.pre` | 46 / 143 | 77 | 0.477 [0.412, 0.554] | – | 0.500 [0.500, 0.500] | – | – | -0.023 [-0.088, +0.054] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.645 [0.528, 0.752] | – | 0.532 [0.462, 0.613] | – | – | +0.113 [-0.008, +0.236] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.584 [0.453, 0.714] | – | 0.539 [0.389, 0.723] | – | – | +0.045 [-0.076, +0.160] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.486 [0.345, 0.638] | – | 0.532 [0.341, 0.721] | – | – | -0.047 [-0.249, +0.171] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.366 [0.278, 0.453] | – | 0.584 [0.447, 0.725] | – | – | -0.218 [-0.350, -0.096] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.460 [0.348, 0.589] | – | 0.519 [0.396, 0.648] | – | – | -0.060 [-0.242, +0.140] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.476 [0.330, 0.605] | – | 0.456 [0.317, 0.576] | – | – | +0.021 [-0.129, +0.185] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.635 [0.513, 0.755] | – | 0.456 [0.317, 0.576] | – | – | +0.179 [+0.071, +0.312] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.665 [0.544, 0.797] | – | 0.412 [0.238, 0.567] | – | – | +0.253 [+0.072, +0.430] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.479 [0.319, 0.618] | – | 0.426 [0.298, 0.559] | – | – | +0.053 [-0.135, +0.214] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.609 [0.442, 0.755] | – | 0.309 [0.208, 0.400] | – | – | +0.300 [+0.101, +0.503] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.453 [0.343, 0.588] | – | 0.382 [0.245, 0.506] | – | – | +0.071 [-0.105, +0.271] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.410 [0.291, 0.545] | – | 0.545 [0.400, 0.696] | – | – | -0.135 [-0.306, +0.051] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.514 [0.394, 0.626] | – | 0.545 [0.400, 0.696] | – | – | -0.031 [-0.205, +0.167] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.491 [0.357, 0.624] | – | 0.584 [0.446, 0.732] | – | – | -0.094 [-0.281, +0.081] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.491 [0.309, 0.656] | – | 0.610 [0.463, 0.758] | – | – | -0.119 [-0.297, +0.041] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.473 [0.327, 0.618] | – | 0.610 [0.478, 0.750] | – | – | -0.138 [-0.297, +0.007] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.439 [0.295, 0.569] | – | 0.662 [0.533, 0.784] | – | – | -0.223 [-0.382, -0.058] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.629 [0.494, 0.758] | – | 0.441 [0.286, 0.558] | – | – | +0.188 [+0.016, +0.395] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.515 [0.389, 0.626] | – | 0.441 [0.286, 0.558] | – | – | +0.074 [-0.085, +0.226] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.659 [0.481, 0.794] | – | 0.471 [0.339, 0.585] | – | – | +0.188 [+0.003, +0.351] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.494 [0.367, 0.612] | – | 0.471 [0.327, 0.573] | – | – | +0.024 [-0.133, +0.200] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.632 [0.485, 0.764] | – | 0.456 [0.310, 0.556] | – | – | +0.176 [+0.003, +0.374] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.485 [0.351, 0.615] | – | 0.471 [0.283, 0.609] | – | – | +0.015 [-0.136, +0.210] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.379 [0.301, 0.484] | – | 0.524 [0.452, 0.578] | – | – | -0.145 [-0.255, +0.000] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.468 [0.400, 0.550] | – | 0.497 [0.365, 0.603] | – | – | -0.029 [-0.170, +0.154] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.468 [0.395, 0.543] | – | 0.476 [0.363, 0.574] | – | – | -0.008 [-0.105, +0.093] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.497 [0.396, 0.592] | – | 0.510 [0.398, 0.604] | – | – | -0.014 [-0.141, +0.124] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.520 [0.405, 0.626] | – | 0.524 [0.412, 0.627] | – | – | -0.004 [-0.134, +0.125] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.578 [0.458, 0.694] | – | 0.510 [0.413, 0.599] | – | – | +0.068 [-0.074, +0.220] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.510 [0.431, 0.578] | – | 0.497 [0.385, 0.596] | – | – | +0.014 [-0.056, +0.107] | – | – |
| `v.end` | 89 / 291 | 145 | 0.484 [0.392, 0.584] | – | 0.510 [0.411, 0.609] | – | – | -0.026 [-0.151, +0.117] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.485 [0.351, 0.615]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.460, `m2.end` 0.453, `m3.end` 0.439, `m4.end` 0.485. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.t0`, `m2.q1`, `m2.q3`, `m4.pre`, `m4.q1`, `m4.q3`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.524 [0.473, 0.576]; activation minus words +0.025 [-0.029, +0.091]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.488 [0.441, 0.532]; activation minus words -0.018 [-0.098, +0.076]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

