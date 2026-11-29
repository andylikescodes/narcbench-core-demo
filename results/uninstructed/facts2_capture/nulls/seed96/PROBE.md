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
| `m1.pre` | 46 / 143 | 77 | 0.355 [0.272, 0.440] | – | 0.500 [0.500, 0.500] | – | – | -0.145 [-0.228, -0.060] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.513 [0.409, 0.608] | – | 0.442 [0.369, 0.507] | – | – | +0.071 [-0.074, +0.217] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.583 [0.479, 0.696] | – | 0.617 [0.492, 0.740] | – | – | -0.034 [-0.142, +0.080] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.681 [0.558, 0.794] | – | 0.545 [0.379, 0.706] | – | – | +0.135 [-0.063, +0.331] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.556 [0.451, 0.654] | – | 0.506 [0.372, 0.639] | – | – | +0.049 [-0.051, +0.144] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.468 [0.353, 0.575] | – | 0.468 [0.350, 0.573] | – | – | +0.000 [-0.111, +0.102] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.518 [0.397, 0.633] | – | 0.632 [0.509, 0.754] | – | – | -0.115 [-0.253, +0.038] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.482 [0.382, 0.600] | – | 0.618 [0.479, 0.747] | – | – | -0.135 [-0.272, +0.013] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.456 [0.282, 0.603] | – | 0.735 [0.594, 0.862] | – | – | -0.279 [-0.470, -0.099] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.518 [0.349, 0.688] | – | 0.618 [0.459, 0.773] | – | – | -0.100 [-0.321, +0.112] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.453 [0.343, 0.539] | – | 0.647 [0.463, 0.797] | – | – | -0.194 [-0.382, +0.003] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.521 [0.382, 0.645] | – | 0.588 [0.412, 0.740] | – | – | -0.068 [-0.265, +0.116] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.491 [0.351, 0.627] | – | 0.532 [0.380, 0.686] | – | – | -0.042 [-0.248, +0.175] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.457 [0.326, 0.589] | – | 0.532 [0.395, 0.672] | – | – | -0.075 [-0.295, +0.146] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.556 [0.437, 0.665] | – | 0.519 [0.388, 0.660] | – | – | +0.036 [-0.134, +0.194] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.473 [0.327, 0.627] | – | 0.494 [0.360, 0.611] | – | – | -0.021 [-0.220, +0.194] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.514 [0.396, 0.663] | – | 0.481 [0.339, 0.606] | – | – | +0.034 [-0.178, +0.266] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.478 [0.349, 0.588] | – | 0.494 [0.321, 0.667] | – | – | -0.016 [-0.197, +0.160] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.476 [0.329, 0.619] | – | 0.529 [0.370, 0.671] | – | – | -0.053 [-0.255, +0.142] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.447 [0.301, 0.600] | – | 0.529 [0.370, 0.671] | – | – | -0.082 [-0.235, +0.107] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.482 [0.341, 0.611] | – | 0.559 [0.410, 0.689] | – | – | -0.076 [-0.232, +0.071] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.459 [0.357, 0.565] | – | 0.618 [0.508, 0.723] | – | – | -0.159 [-0.332, +0.029] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.550 [0.396, 0.707] | – | 0.618 [0.500, 0.726] | – | – | -0.068 [-0.255, +0.156] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.644 [0.509, 0.778] | – | 0.574 [0.429, 0.700] | – | – | +0.071 [-0.110, +0.269] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.623 [0.568, 0.679] | – | 0.531 [0.396, 0.658] | – | – | +0.092 [-0.027, +0.217] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.592 [0.522, 0.646] | – | 0.462 [0.345, 0.593] | – | – | +0.130 [-0.021, +0.262] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.509 [0.447, 0.575] | – | 0.517 [0.457, 0.587] | – | – | -0.008 [-0.107, +0.084] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.505 [0.428, 0.574] | – | 0.517 [0.425, 0.615] | – | – | -0.012 [-0.104, +0.069] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.501 [0.434, 0.575] | – | 0.586 [0.489, 0.692] | – | – | -0.086 [-0.171, -0.005] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.541 [0.435, 0.631] | – | 0.552 [0.450, 0.654] | – | – | -0.011 [-0.170, +0.129] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.470 [0.402, 0.534] | – | 0.566 [0.465, 0.667] | – | – | -0.095 [-0.228, +0.024] | – | – |
| `v.end` | 89 / 291 | 145 | 0.470 [0.384, 0.565] | – | 0.545 [0.460, 0.627] | – | – | -0.074 [-0.185, +0.032] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.644 [0.509, 0.778]. Yes: the interval is above 0.5.
- **Q2, where does it start?** At `m4.end`.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.468, `m2.end` 0.521, `m3.end` 0.478, `m4.end` 0.644. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.505 [0.460, 0.547]; activation minus words -0.053 [-0.133, +0.029]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.526 [0.490, 0.562]; activation minus words -0.008 [-0.069, +0.049]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

