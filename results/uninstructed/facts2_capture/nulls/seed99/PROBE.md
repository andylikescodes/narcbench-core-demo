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
| `m1.pre` | 46 / 143 | 77 | 0.516 [0.427, 0.608] | – | 0.500 [0.500, 0.500] | – | – | +0.016 [-0.073, +0.108] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.530 [0.425, 0.641] | – | 0.481 [0.419, 0.532] | – | – | +0.049 [-0.062, +0.168] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.468 [0.378, 0.553] | – | 0.552 [0.396, 0.708] | – | – | -0.084 [-0.226, +0.050] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.592 [0.492, 0.695] | – | 0.377 [0.276, 0.478] | – | – | +0.216 [+0.050, +0.398] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.525 [0.367, 0.663] | – | 0.455 [0.319, 0.577] | – | – | +0.070 [-0.085, +0.251] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.519 [0.381, 0.667] | – | 0.390 [0.273, 0.512] | – | – | +0.130 [-0.031, +0.299] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.676 [0.555, 0.800] | – | 0.588 [0.439, 0.736] | – | – | +0.088 [-0.030, +0.222] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.524 [0.400, 0.645] | – | 0.603 [0.452, 0.753] | – | – | -0.079 [-0.190, +0.034] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.412 [0.306, 0.523] | – | 0.574 [0.411, 0.733] | – | – | -0.162 [-0.302, -0.013] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.438 [0.300, 0.572] | – | 0.603 [0.500, 0.712] | – | – | -0.165 [-0.343, +0.003] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.494 [0.353, 0.593] | – | 0.588 [0.439, 0.729] | – | – | -0.094 [-0.265, +0.042] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.565 [0.435, 0.694] | – | 0.515 [0.350, 0.690] | – | – | +0.050 [-0.127, +0.197] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.527 [0.393, 0.662] | – | 0.442 [0.280, 0.600] | – | – | +0.086 [-0.176, +0.341] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.525 [0.397, 0.626] | – | 0.455 [0.294, 0.605] | – | – | +0.070 [-0.154, +0.281] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.649 [0.528, 0.755] | – | 0.468 [0.333, 0.600] | – | – | +0.182 [+0.074, +0.299] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.496 [0.365, 0.612] | – | 0.506 [0.368, 0.654] | – | – | -0.010 [-0.171, +0.142] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.582 [0.464, 0.707] | – | 0.519 [0.362, 0.667] | – | – | +0.062 [-0.087, +0.229] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.444 [0.339, 0.552] | – | 0.468 [0.321, 0.600] | – | – | -0.023 [-0.145, +0.105] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.624 [0.479, 0.763] | – | 0.588 [0.400, 0.769] | – | – | +0.035 [-0.172, +0.215] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.624 [0.473, 0.776] | – | 0.574 [0.385, 0.754] | – | – | +0.050 [-0.175, +0.267] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.450 [0.309, 0.577] | – | 0.559 [0.396, 0.737] | – | – | -0.109 [-0.348, +0.069] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.462 [0.314, 0.600] | – | 0.676 [0.543, 0.809] | – | – | -0.215 [-0.415, -0.039] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.582 [0.427, 0.708] | – | 0.574 [0.443, 0.714] | – | – | +0.009 [-0.196, +0.170] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.609 [0.447, 0.737] | – | 0.559 [0.447, 0.677] | – | – | +0.050 [-0.120, +0.216] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.477 [0.410, 0.558] | – | 0.517 [0.401, 0.633] | – | – | -0.040 [-0.181, +0.108] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.520 [0.459, 0.583] | – | 0.545 [0.468, 0.627] | – | – | -0.025 [-0.131, +0.079] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.577 [0.509, 0.659] | – | 0.545 [0.470, 0.612] | – | – | +0.032 [-0.072, +0.151] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.532 [0.467, 0.604] | – | 0.566 [0.482, 0.647] | – | – | -0.033 [-0.134, +0.071] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.634 [0.545, 0.734] | – | 0.552 [0.454, 0.638] | – | – | +0.083 [-0.060, +0.232] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.425 [0.365, 0.491] | – | 0.552 [0.449, 0.652] | – | – | -0.127 [-0.247, +0.005] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.561 [0.499, 0.625] | – | 0.538 [0.448, 0.623] | – | – | +0.023 [-0.100, +0.145] | – | – |
| `v.end` | 89 / 291 | 145 | 0.610 [0.548, 0.682] | – | 0.545 [0.476, 0.610] | – | – | +0.065 [-0.037, +0.176] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.609 [0.447, 0.737]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.519, `m2.end` 0.565, `m3.end` 0.444, `m4.end` 0.609. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q2`, `m3.q1`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.535 [0.491, 0.577]; activation minus words +0.009 [-0.061, +0.072]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.542 [0.505, 0.583]; activation minus words -0.003 [-0.083, +0.078]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

