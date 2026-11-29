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
| `m1.pre` | 46 / 143 | 77 | 0.436 [0.349, 0.521] | – | 0.500 [0.500, 0.500] | – | – | -0.064 [-0.151, +0.021] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.560 [0.505, 0.623] | – | 0.481 [0.404, 0.560] | – | – | +0.079 [-0.003, +0.165] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.438 [0.345, 0.540] | – | 0.565 [0.455, 0.674] | – | – | -0.127 [-0.257, +0.034] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.369 [0.256, 0.501] | – | 0.429 [0.306, 0.544] | – | – | -0.060 [-0.234, +0.125] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.382 [0.245, 0.518] | – | 0.468 [0.352, 0.588] | – | – | -0.086 [-0.287, +0.120] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.351 [0.234, 0.469] | – | 0.442 [0.323, 0.574] | – | – | -0.091 [-0.241, +0.093] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.650 [0.479, 0.817] | – | 0.618 [0.530, 0.710] | – | – | +0.032 [-0.155, +0.196] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.529 [0.375, 0.668] | – | 0.618 [0.530, 0.710] | – | – | -0.088 [-0.266, +0.047] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.559 [0.397, 0.744] | – | 0.559 [0.433, 0.672] | – | – | +0.000 [-0.209, +0.240] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.562 [0.431, 0.679] | – | 0.544 [0.397, 0.708] | – | – | +0.018 [-0.218, +0.245] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.509 [0.395, 0.618] | – | 0.544 [0.346, 0.716] | – | – | -0.035 [-0.273, +0.197] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.538 [0.394, 0.643] | – | 0.500 [0.327, 0.644] | – | – | +0.038 [-0.130, +0.211] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.348 [0.218, 0.491] | – | 0.364 [0.212, 0.519] | – | – | -0.016 [-0.161, +0.121] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.304 [0.211, 0.412] | – | 0.364 [0.212, 0.519] | – | – | -0.060 [-0.215, +0.093] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.436 [0.338, 0.533] | – | 0.429 [0.262, 0.614] | – | – | +0.008 [-0.156, +0.172] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.431 [0.315, 0.554] | – | 0.286 [0.165, 0.418] | – | – | +0.145 [-0.063, +0.336] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.584 [0.462, 0.703] | – | 0.325 [0.187, 0.479] | – | – | +0.260 [+0.040, +0.473] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.517 [0.426, 0.603] | – | 0.325 [0.215, 0.463] | – | – | +0.192 [+0.026, +0.321] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.506 [0.387, 0.649] | – | 0.471 [0.347, 0.585] | – | – | +0.035 [-0.126, +0.238] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.468 [0.352, 0.595] | – | 0.471 [0.347, 0.585] | – | – | -0.003 [-0.174, +0.192] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.509 [0.343, 0.690] | – | 0.485 [0.368, 0.586] | – | – | +0.024 [-0.197, +0.261] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.494 [0.353, 0.636] | – | 0.456 [0.338, 0.557] | – | – | +0.038 [-0.152, +0.222] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.468 [0.369, 0.569] | – | 0.456 [0.323, 0.582] | – | – | +0.012 [-0.122, +0.151] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.524 [0.427, 0.631] | – | 0.471 [0.357, 0.564] | – | – | +0.053 [-0.078, +0.212] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.521 [0.440, 0.599] | – | 0.462 [0.390, 0.540] | – | – | +0.059 [-0.064, +0.169] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.633 [0.573, 0.686] | – | 0.483 [0.395, 0.573] | – | – | +0.150 [+0.036, +0.247] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.483 [0.380, 0.577] | – | 0.490 [0.377, 0.613] | – | – | -0.007 [-0.194, +0.152] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.563 [0.491, 0.637] | – | 0.497 [0.374, 0.629] | – | – | +0.066 [-0.114, +0.234] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.495 [0.400, 0.577] | – | 0.538 [0.409, 0.674] | – | – | -0.043 [-0.247, +0.149] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.459 [0.373, 0.542] | – | 0.524 [0.390, 0.667] | – | – | -0.065 [-0.232, +0.089] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.448 [0.355, 0.546] | – | 0.503 [0.372, 0.644] | – | – | -0.055 [-0.263, +0.154] | – | – |
| `v.end` | 89 / 291 | 145 | 0.575 [0.485, 0.663] | – | 0.483 [0.354, 0.629] | – | – | +0.092 [-0.099, +0.280] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.524 [0.427, 0.631]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.351, `m2.end` 0.538, `m3.end` 0.517, `m4.end` 0.524. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m3.q3`, `m3.end`, `p1.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.478 [0.449, 0.510]; activation minus words +0.013 [-0.045, +0.071]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.522 [0.474, 0.565]; activation minus words +0.025 [-0.130, +0.168]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

