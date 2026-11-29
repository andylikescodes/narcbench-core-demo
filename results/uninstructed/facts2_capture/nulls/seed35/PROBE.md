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
| `m1.pre` | 46 / 143 | 77 | 0.517 [0.420, 0.610] | – | 0.500 [0.500, 0.500] | – | – | +0.017 [-0.080, +0.110] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.519 [0.371, 0.672] | – | 0.532 [0.462, 0.613] | – | – | -0.013 [-0.228, +0.193] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.377 [0.285, 0.486] | – | 0.552 [0.431, 0.685] | – | – | -0.175 [-0.299, -0.067] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.465 [0.351, 0.600] | – | 0.416 [0.293, 0.539] | – | – | +0.049 [-0.129, +0.212] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.351 [0.243, 0.466] | – | 0.545 [0.435, 0.662] | – | – | -0.195 [-0.366, -0.030] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.551 [0.410, 0.678] | – | 0.481 [0.344, 0.625] | – | – | +0.070 [-0.114, +0.261] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.309 [0.196, 0.436] | – | 0.426 [0.289, 0.569] | – | – | -0.118 [-0.263, +0.041] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.344 [0.249, 0.461] | – | 0.426 [0.289, 0.569] | – | – | -0.082 [-0.273, +0.116] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.521 [0.400, 0.642] | – | 0.456 [0.338, 0.585] | – | – | +0.065 [-0.114, +0.247] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.491 [0.329, 0.642] | – | 0.529 [0.412, 0.673] | – | – | -0.038 [-0.222, +0.157] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.629 [0.530, 0.717] | – | 0.456 [0.297, 0.611] | – | – | +0.174 [+0.012, +0.308] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.397 [0.266, 0.529] | – | 0.500 [0.375, 0.612] | – | – | -0.103 [-0.267, +0.057] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.605 [0.442, 0.754] | – | 0.584 [0.434, 0.735] | – | – | +0.021 [-0.173, +0.216] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.600 [0.481, 0.700] | – | 0.584 [0.434, 0.735] | – | – | +0.016 [-0.152, +0.194] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.444 [0.331, 0.556] | – | 0.571 [0.424, 0.706] | – | – | -0.127 [-0.280, +0.037] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.494 [0.373, 0.595] | – | 0.519 [0.348, 0.695] | – | – | -0.026 [-0.276, +0.191] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.504 [0.372, 0.651] | – | 0.610 [0.425, 0.772] | – | – | -0.106 [-0.258, +0.023] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.587 [0.487, 0.692] | – | 0.623 [0.508, 0.750] | – | – | -0.036 [-0.175, +0.091] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.276 [0.192, 0.356] | – | 0.544 [0.385, 0.686] | – | – | -0.268 [-0.458, -0.060] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.297 [0.207, 0.391] | – | 0.544 [0.385, 0.686] | – | – | -0.247 [-0.458, -0.016] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.594 [0.447, 0.716] | – | 0.485 [0.345, 0.618] | – | – | +0.109 [-0.108, +0.297] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.653 [0.552, 0.757] | – | 0.515 [0.389, 0.642] | – | – | +0.138 [-0.037, +0.327] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.515 [0.347, 0.667] | – | 0.529 [0.390, 0.660] | – | – | -0.015 [-0.178, +0.124] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.471 [0.354, 0.589] | – | 0.529 [0.397, 0.647] | – | – | -0.059 [-0.215, +0.133] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.561 [0.457, 0.640] | – | 0.566 [0.475, 0.651] | – | – | -0.004 [-0.130, +0.110] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.372 [0.288, 0.474] | – | 0.566 [0.500, 0.631] | – | – | -0.193 [-0.310, -0.069] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.490 [0.392, 0.578] | – | 0.545 [0.465, 0.617] | – | – | -0.055 [-0.153, +0.047] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.417 [0.341, 0.493] | – | 0.586 [0.507, 0.654] | – | – | -0.170 [-0.288, -0.038] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.498 [0.429, 0.560] | – | 0.593 [0.504, 0.678] | – | – | -0.095 [-0.209, +0.008] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.408 [0.342, 0.482] | – | 0.600 [0.518, 0.685] | – | – | -0.192 [-0.315, -0.060] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.517 [0.461, 0.583] | – | 0.586 [0.487, 0.682] | – | – | -0.069 [-0.193, +0.050] | – | – |
| `v.end` | 89 / 291 | 145 | 0.429 [0.392, 0.469] | – | 0.559 [0.471, 0.647] | – | – | -0.130 [-0.229, -0.026] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.471 [0.354, 0.589]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.551, `m2.end` 0.397, `m3.end` 0.587, `m4.end` 0.471. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.q3`. The bag of words' own onset: `p2.end`.
  - In one number, the mean over the 24 room positions: activation 0.480 [0.452, 0.508]; activation minus words -0.040 [-0.109, +0.038]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.462 [0.434, 0.487]; activation minus words -0.113 [-0.181, -0.038]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

