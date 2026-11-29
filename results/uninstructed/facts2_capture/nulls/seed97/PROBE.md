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
| `m1.pre` | 46 / 143 | 77 | 0.575 [0.436, 0.706] | – | 0.500 [0.500, 0.500] | – | – | +0.075 [-0.064, +0.206] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.453 [0.352, 0.557] | – | 0.532 [0.500, 0.582] | – | – | -0.079 [-0.168, +0.020] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.384 [0.302, 0.460] | – | 0.474 [0.322, 0.621] | – | – | -0.090 [-0.272, +0.074] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.506 [0.407, 0.606] | – | 0.519 [0.360, 0.676] | – | – | -0.013 [-0.154, +0.121] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.514 [0.388, 0.637] | – | 0.429 [0.319, 0.533] | – | – | +0.086 [-0.069, +0.240] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.423 [0.326, 0.524] | – | 0.299 [0.176, 0.419] | – | – | +0.125 [-0.032, +0.271] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.585 [0.435, 0.703] | – | 0.647 [0.474, 0.806] | – | – | -0.062 [-0.245, +0.075] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.421 [0.279, 0.555] | – | 0.632 [0.468, 0.790] | – | – | -0.212 [-0.385, -0.069] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.488 [0.353, 0.633] | – | 0.618 [0.441, 0.798] | – | – | -0.129 [-0.351, +0.114] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.459 [0.347, 0.569] | – | 0.588 [0.385, 0.767] | – | – | -0.129 [-0.296, +0.035] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.391 [0.263, 0.547] | – | 0.456 [0.269, 0.639] | – | – | -0.065 [-0.289, +0.189] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.335 [0.235, 0.440] | – | 0.471 [0.276, 0.667] | – | – | -0.135 [-0.321, +0.047] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.460 [0.327, 0.586] | – | 0.506 [0.408, 0.593] | – | – | -0.047 [-0.231, +0.133] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.621 [0.494, 0.743] | – | 0.519 [0.421, 0.608] | – | – | +0.101 [-0.046, +0.244] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.551 [0.462, 0.634] | – | 0.429 [0.308, 0.537] | – | – | +0.122 [-0.022, +0.272] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.636 [0.506, 0.762] | – | 0.429 [0.322, 0.514] | – | – | +0.208 [+0.040, +0.370] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.527 [0.439, 0.613] | – | 0.416 [0.308, 0.532] | – | – | +0.112 [-0.053, +0.268] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.413 [0.271, 0.556] | – | 0.390 [0.256, 0.507] | – | – | +0.023 [-0.150, +0.194] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.506 [0.406, 0.587] | – | 0.426 [0.290, 0.579] | – | – | +0.079 [-0.068, +0.194] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.450 [0.326, 0.579] | – | 0.426 [0.290, 0.579] | – | – | +0.024 [-0.157, +0.183] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.459 [0.341, 0.584] | – | 0.426 [0.276, 0.571] | – | – | +0.032 [-0.147, +0.211] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.541 [0.420, 0.676] | – | 0.456 [0.315, 0.597] | – | – | +0.085 [-0.109, +0.301] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.515 [0.351, 0.677] | – | 0.485 [0.364, 0.621] | – | – | +0.029 [-0.174, +0.212] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.600 [0.493, 0.702] | – | 0.485 [0.357, 0.612] | – | – | +0.115 [-0.064, +0.286] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.607 [0.538, 0.669] | – | 0.490 [0.396, 0.574] | – | – | +0.117 [+0.026, +0.206] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.463 [0.380, 0.550] | – | 0.483 [0.383, 0.583] | – | – | -0.019 [-0.148, +0.114] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.454 [0.375, 0.530] | – | 0.510 [0.401, 0.610] | – | – | -0.057 [-0.212, +0.099] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.418 [0.354, 0.478] | – | 0.531 [0.424, 0.627] | – | – | -0.113 [-0.220, -0.011] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.524 [0.465, 0.580] | – | 0.517 [0.397, 0.634] | – | – | +0.007 [-0.136, +0.140] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.570 [0.451, 0.669] | – | 0.497 [0.383, 0.602] | – | – | +0.073 [-0.102, +0.217] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.492 [0.419, 0.560] | – | 0.483 [0.374, 0.594] | – | – | +0.010 [-0.149, +0.152] | – | – |
| `v.end` | 89 / 291 | 145 | 0.564 [0.484, 0.628] | – | 0.490 [0.379, 0.596] | – | – | +0.074 [-0.063, +0.190] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.600 [0.493, 0.702]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.423, `m2.end` 0.335, `m3.end` 0.413, `m4.end` 0.600. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m3.q2`, `p1.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.492 [0.467, 0.518]; activation minus words +0.011 [-0.058, +0.072]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.512 [0.482, 0.539]; activation minus words +0.012 [-0.089, +0.109]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

