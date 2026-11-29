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
| `m1.pre` | 46 / 143 | 77 | 0.594 [0.526, 0.656] | – | 0.500 [0.500, 0.500] | – | – | +0.094 [+0.026, +0.156] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.570 [0.507, 0.640] | – | 0.468 [0.410, 0.515] | – | – | +0.103 [+0.028, +0.204] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.392 [0.275, 0.497] | – | 0.545 [0.410, 0.697] | – | – | -0.153 [-0.300, -0.010] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.457 [0.353, 0.556] | – | 0.519 [0.432, 0.607] | – | – | -0.062 [-0.181, +0.049] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.558 [0.432, 0.690] | – | 0.584 [0.423, 0.729] | – | – | -0.026 [-0.205, +0.159] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.545 [0.427, 0.667] | – | 0.558 [0.418, 0.686] | – | – | -0.013 [-0.166, +0.135] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.388 [0.257, 0.502] | – | 0.426 [0.299, 0.571] | – | – | -0.038 [-0.231, +0.138] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.456 [0.317, 0.574] | – | 0.426 [0.299, 0.571] | – | – | +0.029 [-0.191, +0.225] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.547 [0.438, 0.657] | – | 0.382 [0.237, 0.547] | – | – | +0.165 [-0.013, +0.340] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.609 [0.504, 0.718] | – | 0.441 [0.316, 0.565] | – | – | +0.168 [+0.019, +0.319] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.421 [0.306, 0.555] | – | 0.441 [0.303, 0.578] | – | – | -0.021 [-0.208, +0.176] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.450 [0.338, 0.565] | – | 0.500 [0.348, 0.658] | – | – | -0.050 [-0.227, +0.110] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.499 [0.365, 0.635] | – | 0.597 [0.453, 0.737] | – | – | -0.099 [-0.276, +0.084] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.509 [0.406, 0.626] | – | 0.597 [0.453, 0.737] | – | – | -0.088 [-0.267, +0.105] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.629 [0.508, 0.740] | – | 0.571 [0.400, 0.738] | – | – | +0.057 [-0.086, +0.222] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.530 [0.372, 0.665] | – | 0.532 [0.357, 0.706] | – | – | -0.003 [-0.248, +0.230] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.556 [0.412, 0.695] | – | 0.532 [0.350, 0.711] | – | – | +0.023 [-0.170, +0.242] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.470 [0.370, 0.583] | – | 0.532 [0.364, 0.704] | – | – | -0.062 [-0.291, +0.174] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.553 [0.481, 0.635] | – | 0.515 [0.358, 0.679] | – | – | +0.038 [-0.108, +0.170] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.421 [0.325, 0.519] | – | 0.500 [0.352, 0.662] | – | – | -0.079 [-0.252, +0.071] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.491 [0.342, 0.639] | – | 0.500 [0.365, 0.648] | – | – | -0.009 [-0.191, +0.145] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.406 [0.281, 0.547] | – | 0.559 [0.390, 0.714] | – | – | -0.153 [-0.300, +0.002] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.474 [0.353, 0.600] | – | 0.544 [0.384, 0.710] | – | – | -0.071 [-0.205, +0.061] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.544 [0.409, 0.675] | – | 0.603 [0.467, 0.738] | – | – | -0.059 [-0.281, +0.167] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.454 [0.351, 0.546] | – | 0.600 [0.509, 0.691] | – | – | -0.146 [-0.285, -0.036] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.382 [0.288, 0.467] | – | 0.593 [0.523, 0.669] | – | – | -0.211 [-0.314, -0.115] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.514 [0.458, 0.568] | – | 0.510 [0.423, 0.615] | – | – | +0.004 [-0.135, +0.113] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.526 [0.443, 0.614] | – | 0.469 [0.347, 0.596] | – | – | +0.057 [-0.123, +0.227] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.600 [0.528, 0.675] | – | 0.545 [0.434, 0.662] | – | – | +0.055 [-0.079, +0.165] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.492 [0.430, 0.558] | – | 0.586 [0.500, 0.670] | – | – | -0.094 [-0.178, -0.024] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.487 [0.420, 0.565] | – | 0.538 [0.459, 0.615] | – | – | -0.051 [-0.176, +0.081] | – | – |
| `v.end` | 89 / 291 | 145 | 0.514 [0.452, 0.585] | – | 0.503 [0.419, 0.590] | – | – | +0.011 [-0.097, +0.110] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.544 [0.409, 0.675]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.545, `m2.end` 0.450, `m3.end` 0.470, `m4.end` 0.544. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`, `m1.t0`, `m2.q2`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.503 [0.474, 0.532]; activation minus words -0.013 [-0.088, +0.057]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.496 [0.454, 0.539]; activation minus words -0.047 [-0.150, +0.029]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

