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
| `m1.pre` | 46 / 143 | 77 | 0.451 [0.341, 0.571] | – | 0.500 [0.500, 0.500] | – | – | -0.049 [-0.159, +0.071] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.517 [0.402, 0.616] | – | 0.481 [0.451, 0.500] | – | – | +0.036 [-0.063, +0.128] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.610 [0.490, 0.725] | – | 0.610 [0.486, 0.722] | – | – | -0.000 [-0.162, +0.173] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.647 [0.500, 0.787] | – | 0.584 [0.457, 0.712] | – | – | +0.062 [-0.100, +0.237] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.416 [0.329, 0.501] | – | 0.584 [0.455, 0.712] | – | – | -0.169 [-0.309, -0.030] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.462 [0.342, 0.560] | – | 0.532 [0.367, 0.714] | – | – | -0.070 [-0.251, +0.074] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.538 [0.400, 0.670] | – | 0.559 [0.441, 0.672] | – | – | -0.021 [-0.133, +0.093] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.497 [0.342, 0.659] | – | 0.544 [0.426, 0.660] | – | – | -0.047 [-0.208, +0.123] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.635 [0.545, 0.756] | – | 0.588 [0.438, 0.734] | – | – | +0.047 [-0.119, +0.257] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.603 [0.506, 0.711] | – | 0.588 [0.422, 0.750] | – | – | +0.015 [-0.158, +0.209] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.618 [0.513, 0.706] | – | 0.500 [0.327, 0.679] | – | – | +0.118 [-0.053, +0.264] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.429 [0.298, 0.568] | – | 0.544 [0.405, 0.694] | – | – | -0.115 [-0.262, +0.038] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.462 [0.342, 0.574] | – | 0.429 [0.319, 0.551] | – | – | +0.034 [-0.124, +0.185] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.436 [0.342, 0.552] | – | 0.416 [0.313, 0.520] | – | – | +0.021 [-0.122, +0.166] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.460 [0.356, 0.562] | – | 0.442 [0.319, 0.575] | – | – | +0.018 [-0.118, +0.136] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.460 [0.323, 0.590] | – | 0.494 [0.374, 0.612] | – | – | -0.034 [-0.203, +0.112] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.457 [0.377, 0.552] | – | 0.506 [0.367, 0.648] | – | – | -0.049 [-0.220, +0.127] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.423 [0.311, 0.541] | – | 0.519 [0.377, 0.674] | – | – | -0.096 [-0.287, +0.084] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.429 [0.306, 0.550] | – | 0.485 [0.318, 0.667] | – | – | -0.056 [-0.264, +0.155] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.300 [0.162, 0.439] | – | 0.485 [0.318, 0.667] | – | – | -0.185 [-0.374, -0.010] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.544 [0.400, 0.687] | – | 0.412 [0.256, 0.585] | – | – | +0.132 [-0.037, +0.284] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.609 [0.497, 0.735] | – | 0.515 [0.420, 0.638] | – | – | +0.094 [-0.054, +0.235] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.438 [0.314, 0.555] | – | 0.456 [0.328, 0.611] | – | – | -0.018 [-0.234, +0.167] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.435 [0.300, 0.564] | – | 0.471 [0.348, 0.610] | – | – | -0.035 [-0.249, +0.153] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.510 [0.408, 0.625] | – | 0.593 [0.505, 0.690] | – | – | -0.083 [-0.186, +0.018] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.479 [0.412, 0.566] | – | 0.566 [0.509, 0.631] | – | – | -0.087 [-0.171, -0.001] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.455 [0.405, 0.508] | – | 0.531 [0.450, 0.614] | – | – | -0.076 [-0.158, +0.003] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.441 [0.351, 0.531] | – | 0.524 [0.440, 0.615] | – | – | -0.083 [-0.164, +0.010] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.396 [0.348, 0.440] | – | 0.552 [0.448, 0.648] | – | – | -0.156 [-0.273, -0.036] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.463 [0.399, 0.525] | – | 0.566 [0.473, 0.658] | – | – | -0.102 [-0.221, +0.011] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.521 [0.443, 0.606] | – | 0.510 [0.424, 0.602] | – | – | +0.011 [-0.131, +0.148] | – | – |
| `v.end` | 89 / 291 | 145 | 0.421 [0.336, 0.515] | – | 0.483 [0.383, 0.585] | – | – | -0.062 [-0.219, +0.100] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.435 [0.300, 0.564]. No: the interval includes 0.5.
- **Q2, where does it start?** At `m2.q1`.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.462, `m2.end` 0.429, `m3.end` 0.423, `m4.end` 0.435. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.495 [0.466, 0.528]; activation minus words -0.015 [-0.080, +0.050]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.461 [0.430, 0.494]; activation minus words -0.080 [-0.158, +0.001]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

