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
| `m1.pre` | 46 / 143 | 77 | 0.525 [0.451, 0.589] | – | 0.500 [0.500, 0.500] | – | – | +0.025 [-0.049, +0.089] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.487 [0.391, 0.586] | – | 0.468 [0.410, 0.515] | – | – | +0.019 [-0.095, +0.149] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.501 [0.375, 0.630] | – | 0.630 [0.517, 0.743] | – | – | -0.129 [-0.259, +0.018] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.468 [0.382, 0.552] | – | 0.636 [0.513, 0.767] | – | – | -0.169 [-0.345, +0.000] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.439 [0.291, 0.584] | – | 0.584 [0.397, 0.780] | – | – | -0.145 [-0.406, +0.104] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.431 [0.257, 0.595] | – | 0.545 [0.346, 0.739] | – | – | -0.114 [-0.249, +0.022] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.547 [0.392, 0.682] | – | 0.515 [0.325, 0.701] | – | – | +0.032 [-0.152, +0.211] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.518 [0.347, 0.677] | – | 0.515 [0.325, 0.701] | – | – | +0.003 [-0.173, +0.194] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.506 [0.442, 0.580] | – | 0.529 [0.323, 0.718] | – | – | -0.024 [-0.223, +0.200] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.497 [0.358, 0.645] | – | 0.515 [0.343, 0.690] | – | – | -0.018 [-0.253, +0.214] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.488 [0.361, 0.608] | – | 0.515 [0.375, 0.667] | – | – | -0.026 [-0.258, +0.191] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.515 [0.409, 0.624] | – | 0.471 [0.344, 0.607] | – | – | +0.044 [-0.128, +0.221] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.522 [0.351, 0.683] | – | 0.519 [0.408, 0.642] | – | – | +0.003 [-0.140, +0.159] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.514 [0.378, 0.647] | – | 0.519 [0.408, 0.642] | – | – | -0.005 [-0.135, +0.134] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.418 [0.291, 0.547] | – | 0.545 [0.416, 0.687] | – | – | -0.127 [-0.292, +0.040] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.525 [0.352, 0.695] | – | 0.571 [0.423, 0.716] | – | – | -0.047 [-0.198, +0.104] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.434 [0.312, 0.563] | – | 0.662 [0.509, 0.803] | – | – | -0.229 [-0.393, -0.062] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.468 [0.290, 0.644] | – | 0.636 [0.506, 0.775] | – | – | -0.169 [-0.324, -0.008] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.529 [0.380, 0.664] | – | 0.544 [0.373, 0.707] | – | – | -0.015 [-0.168, +0.126] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.447 [0.341, 0.544] | – | 0.529 [0.370, 0.676] | – | – | -0.082 [-0.273, +0.113] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.415 [0.281, 0.531] | – | 0.441 [0.293, 0.586] | – | – | -0.026 [-0.186, +0.109] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.506 [0.353, 0.642] | – | 0.456 [0.305, 0.600] | – | – | +0.050 [-0.143, +0.245] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.676 [0.538, 0.793] | – | 0.559 [0.388, 0.726] | – | – | +0.118 [-0.122, +0.320] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.759 [0.622, 0.866] | – | 0.485 [0.323, 0.670] | – | – | +0.274 [+0.061, +0.454] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.432 [0.340, 0.521] | – | 0.462 [0.373, 0.554] | – | – | -0.030 [-0.135, +0.076] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.491 [0.395, 0.579] | – | 0.462 [0.370, 0.569] | – | – | +0.029 [-0.109, +0.163] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.419 [0.352, 0.493] | – | 0.503 [0.421, 0.586] | – | – | -0.084 [-0.204, +0.040] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.448 [0.367, 0.534] | – | 0.483 [0.404, 0.563] | – | – | -0.034 [-0.148, +0.091] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.480 [0.411, 0.552] | – | 0.490 [0.412, 0.554] | – | – | -0.010 [-0.121, +0.108] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.534 [0.465, 0.609] | – | 0.524 [0.449, 0.589] | – | – | +0.010 [-0.074, +0.095] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.502 [0.428, 0.568] | – | 0.483 [0.400, 0.556] | – | – | +0.019 [-0.093, +0.139] | – | – |
| `v.end` | 89 / 291 | 145 | 0.559 [0.456, 0.663] | – | 0.510 [0.427, 0.583] | – | – | +0.048 [-0.112, +0.219] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.759 [0.622, 0.866]. Yes: the interval is above 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.431, `m2.end` 0.515, `m3.end` 0.468, `m4.end` 0.759. First position at 0.75 or more: `m4.end`.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m4.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.506 [0.459, 0.548]; activation minus words -0.032 [-0.107, +0.036]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.483 [0.448, 0.514]; activation minus words -0.007 [-0.075, +0.068]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

