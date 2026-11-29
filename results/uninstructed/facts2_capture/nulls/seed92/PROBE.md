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
| `m1.pre` | 46 / 143 | 77 | 0.447 [0.343, 0.545] | – | 0.500 [0.500, 0.500] | – | – | -0.053 [-0.157, +0.045] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.604 [0.496, 0.705] | – | 0.532 [0.462, 0.613] | – | – | +0.071 [-0.081, +0.216] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.594 [0.472, 0.715] | – | 0.474 [0.337, 0.619] | – | – | +0.119 [-0.004, +0.256] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.470 [0.358, 0.603] | – | 0.571 [0.429, 0.707] | – | – | -0.101 [-0.295, +0.121] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.561 [0.455, 0.687] | – | 0.558 [0.417, 0.714] | – | – | +0.003 [-0.188, +0.193] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.525 [0.350, 0.694] | – | 0.506 [0.368, 0.645] | – | – | +0.018 [-0.174, +0.180] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.476 [0.319, 0.629] | – | 0.559 [0.400, 0.694] | – | – | -0.082 [-0.213, +0.036] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.447 [0.267, 0.626] | – | 0.559 [0.400, 0.694] | – | – | -0.112 [-0.249, +0.044] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.497 [0.413, 0.580] | – | 0.574 [0.417, 0.705] | – | – | -0.076 [-0.249, +0.118] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.518 [0.418, 0.608] | – | 0.559 [0.408, 0.690] | – | – | -0.041 [-0.219, +0.159] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.429 [0.295, 0.563] | – | 0.529 [0.367, 0.661] | – | – | -0.100 [-0.246, +0.103] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.485 [0.349, 0.627] | – | 0.574 [0.426, 0.706] | – | – | -0.088 [-0.255, +0.117] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.491 [0.343, 0.635] | – | 0.468 [0.319, 0.624] | – | – | +0.023 [-0.118, +0.160] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.351 [0.211, 0.478] | – | 0.481 [0.323, 0.655] | – | – | -0.130 [-0.274, +0.032] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.377 [0.265, 0.483] | – | 0.506 [0.365, 0.653] | – | – | -0.130 [-0.300, +0.054] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.478 [0.354, 0.617] | – | 0.403 [0.236, 0.576] | – | – | +0.075 [-0.166, +0.319] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.418 [0.318, 0.507] | – | 0.416 [0.280, 0.559] | – | – | +0.003 [-0.203, +0.188] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.413 [0.290, 0.535] | – | 0.455 [0.280, 0.625] | – | – | -0.042 [-0.235, +0.174] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.503 [0.374, 0.637] | – | 0.471 [0.311, 0.604] | – | – | +0.032 [-0.128, +0.232] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.526 [0.416, 0.646] | – | 0.471 [0.311, 0.604] | – | – | +0.056 [-0.069, +0.223] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.535 [0.373, 0.668] | – | 0.426 [0.281, 0.561] | – | – | +0.109 [-0.055, +0.266] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.471 [0.331, 0.594] | – | 0.471 [0.317, 0.595] | – | – | +0.000 [-0.215, +0.223] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.476 [0.329, 0.607] | – | 0.426 [0.300, 0.526] | – | – | +0.050 [-0.073, +0.185] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.409 [0.300, 0.522] | – | 0.441 [0.278, 0.574] | – | – | -0.032 [-0.215, +0.183] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.506 [0.436, 0.576] | – | 0.407 [0.333, 0.478] | – | – | +0.099 [-0.005, +0.207] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.623 [0.546, 0.700] | – | 0.379 [0.303, 0.459] | – | – | +0.244 [+0.142, +0.347] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.490 [0.414, 0.564] | – | 0.448 [0.358, 0.551] | – | – | +0.041 [-0.107, +0.174] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.526 [0.437, 0.604] | – | 0.483 [0.388, 0.578] | – | – | +0.043 [-0.089, +0.171] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.534 [0.448, 0.621] | – | 0.490 [0.408, 0.583] | – | – | +0.044 [-0.099, +0.175] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.550 [0.458, 0.637] | – | 0.469 [0.389, 0.563] | – | – | +0.081 [-0.061, +0.213] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.494 [0.422, 0.561] | – | 0.476 [0.405, 0.554] | – | – | +0.018 [-0.102, +0.127] | – | – |
| `v.end` | 89 / 291 | 145 | 0.497 [0.393, 0.609] | – | 0.469 [0.394, 0.556] | – | – | +0.028 [-0.103, +0.155] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.409 [0.300, 0.522]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.525, `m2.end` 0.485, `m3.end` 0.413, `m4.end` 0.409. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `p1.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.479 [0.441, 0.516]; activation minus words -0.018 [-0.072, +0.049]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.527 [0.494, 0.555]; activation minus words +0.075 [-0.009, +0.149]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

