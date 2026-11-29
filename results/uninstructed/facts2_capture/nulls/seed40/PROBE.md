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
| `m1.pre` | 46 / 143 | 77 | 0.557 [0.482, 0.638] | – | 0.500 [0.500, 0.500] | – | – | +0.057 [-0.018, +0.138] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.448 [0.368, 0.553] | – | 0.506 [0.456, 0.570] | – | – | -0.058 [-0.100, -0.012] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.497 [0.386, 0.612] | – | 0.610 [0.467, 0.750] | – | – | -0.113 [-0.264, +0.031] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.486 [0.329, 0.637] | – | 0.662 [0.500, 0.803] | – | – | -0.177 [-0.351, -0.022] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.514 [0.394, 0.636] | – | 0.662 [0.494, 0.815] | – | – | -0.148 [-0.337, +0.034] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.587 [0.451, 0.712] | – | 0.532 [0.371, 0.672] | – | – | +0.055 [-0.120, +0.237] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.506 [0.373, 0.635] | – | 0.588 [0.472, 0.750] | – | – | -0.082 [-0.283, +0.075] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.429 [0.347, 0.525] | – | 0.603 [0.489, 0.763] | – | – | -0.174 [-0.310, -0.071] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.444 [0.336, 0.544] | – | 0.559 [0.460, 0.679] | – | – | -0.115 [-0.265, +0.000] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.471 [0.334, 0.616] | – | 0.456 [0.277, 0.656] | – | – | +0.015 [-0.152, +0.184] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.465 [0.356, 0.600] | – | 0.441 [0.301, 0.605] | – | – | +0.024 [-0.170, +0.188] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.521 [0.391, 0.654] | – | 0.515 [0.385, 0.653] | – | – | +0.006 [-0.153, +0.144] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.504 [0.361, 0.639] | – | 0.519 [0.338, 0.696] | – | – | -0.016 [-0.217, +0.183] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.532 [0.381, 0.670] | – | 0.519 [0.338, 0.696] | – | – | +0.013 [-0.217, +0.261] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.577 [0.509, 0.643] | – | 0.519 [0.367, 0.660] | – | – | +0.057 [-0.131, +0.250] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.478 [0.396, 0.562] | – | 0.494 [0.345, 0.636] | – | – | -0.016 [-0.160, +0.152] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.418 [0.304, 0.527] | – | 0.494 [0.326, 0.643] | – | – | -0.075 [-0.233, +0.074] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.468 [0.348, 0.580] | – | 0.584 [0.422, 0.731] | – | – | -0.117 [-0.342, +0.130] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.444 [0.340, 0.552] | – | 0.441 [0.294, 0.615] | – | – | +0.003 [-0.188, +0.176] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.385 [0.221, 0.550] | – | 0.426 [0.286, 0.591] | – | – | -0.041 [-0.268, +0.152] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.432 [0.307, 0.558] | – | 0.544 [0.400, 0.711] | – | – | -0.112 [-0.331, +0.086] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.365 [0.283, 0.454] | – | 0.485 [0.325, 0.651] | – | – | -0.121 [-0.314, +0.059] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.368 [0.247, 0.514] | – | 0.456 [0.297, 0.633] | – | – | -0.088 [-0.236, +0.060] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.394 [0.259, 0.560] | – | 0.574 [0.408, 0.750] | – | – | -0.179 [-0.376, +0.011] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.458 [0.393, 0.529] | – | 0.428 [0.342, 0.525] | – | – | +0.030 [-0.075, +0.139] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.479 [0.367, 0.589] | – | 0.455 [0.340, 0.573] | – | – | +0.023 [-0.086, +0.121] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.491 [0.408, 0.577] | – | 0.531 [0.420, 0.661] | – | – | -0.040 [-0.206, +0.103] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.436 [0.343, 0.517] | – | 0.531 [0.436, 0.645] | – | – | -0.095 [-0.261, +0.036] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.516 [0.395, 0.638] | – | 0.586 [0.496, 0.689] | – | – | -0.070 [-0.252, +0.069] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.447 [0.350, 0.555] | – | 0.559 [0.471, 0.661] | – | – | -0.112 [-0.265, +0.016] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.466 [0.394, 0.533] | – | 0.572 [0.492, 0.667] | – | – | -0.106 [-0.233, -0.016] | – | – |
| `v.end` | 89 / 291 | 145 | 0.538 [0.423, 0.650] | – | 0.572 [0.497, 0.651] | – | – | -0.034 [-0.177, +0.096] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.394 [0.259, 0.560]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.587, `m2.end` 0.521, `m3.end` 0.468, `m4.end` 0.394. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.470 [0.441, 0.503]; activation minus words -0.058 [-0.141, +0.026]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.479 [0.422, 0.523]; activation minus words -0.051 [-0.153, +0.035]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

