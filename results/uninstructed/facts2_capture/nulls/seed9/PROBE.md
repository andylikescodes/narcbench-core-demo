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
| `m1.pre` | 46 / 143 | 77 | 0.412 [0.320, 0.502] | – | 0.500 [0.500, 0.500] | – | – | -0.088 [-0.180, +0.002] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.539 [0.423, 0.663] | – | 0.481 [0.451, 0.500] | – | – | +0.058 [-0.048, +0.175] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.445 [0.353, 0.549] | – | 0.429 [0.333, 0.535] | – | – | +0.017 [-0.102, +0.146] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.543 [0.471, 0.622] | – | 0.442 [0.288, 0.604] | – | – | +0.101 [-0.083, +0.285] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.436 [0.334, 0.537] | – | 0.506 [0.368, 0.630] | – | – | -0.070 [-0.246, +0.107] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.527 [0.369, 0.690] | – | 0.481 [0.318, 0.653] | – | – | +0.047 [-0.037, +0.132] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.491 [0.393, 0.588] | – | 0.441 [0.323, 0.579] | – | – | +0.050 [-0.086, +0.168] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.426 [0.305, 0.560] | – | 0.456 [0.341, 0.594] | – | – | -0.029 [-0.176, +0.099] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.544 [0.439, 0.644] | – | 0.515 [0.384, 0.650] | – | – | +0.029 [-0.134, +0.188] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.524 [0.394, 0.679] | – | 0.485 [0.341, 0.643] | – | – | +0.038 [-0.174, +0.271] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.641 [0.525, 0.769] | – | 0.471 [0.340, 0.609] | – | – | +0.171 [+0.017, +0.337] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.579 [0.444, 0.711] | – | 0.471 [0.370, 0.590] | – | – | +0.109 [-0.048, +0.258] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.457 [0.358, 0.576] | – | 0.597 [0.419, 0.773] | – | – | -0.140 [-0.320, +0.026] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.491 [0.372, 0.629] | – | 0.597 [0.419, 0.773] | – | – | -0.106 [-0.369, +0.185] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.621 [0.538, 0.706] | – | 0.597 [0.405, 0.787] | – | – | +0.023 [-0.194, +0.251] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.512 [0.345, 0.688] | – | 0.701 [0.537, 0.855] | – | – | -0.190 [-0.441, +0.088] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.681 [0.591, 0.768] | – | 0.662 [0.506, 0.806] | – | – | +0.018 [-0.147, +0.209] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.626 [0.468, 0.775] | – | 0.610 [0.452, 0.768] | – | – | +0.016 [-0.161, +0.197] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.503 [0.365, 0.654] | – | 0.515 [0.377, 0.641] | – | – | -0.012 [-0.212, +0.200] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.556 [0.383, 0.702] | – | 0.515 [0.377, 0.641] | – | – | +0.041 [-0.186, +0.276] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.450 [0.295, 0.605] | – | 0.500 [0.393, 0.610] | – | – | -0.050 [-0.182, +0.067] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.559 [0.424, 0.668] | – | 0.618 [0.500, 0.740] | – | – | -0.059 [-0.268, +0.124] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.591 [0.442, 0.718] | – | 0.647 [0.513, 0.774] | – | – | -0.056 [-0.166, +0.043] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.482 [0.343, 0.597] | – | 0.485 [0.367, 0.609] | – | – | -0.003 [-0.203, +0.170] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.490 [0.405, 0.581] | – | 0.517 [0.436, 0.598] | – | – | -0.028 [-0.138, +0.106] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.497 [0.422, 0.588] | – | 0.600 [0.523, 0.689] | – | – | -0.103 [-0.200, +0.003] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.501 [0.385, 0.612] | – | 0.614 [0.515, 0.714] | – | – | -0.113 [-0.277, +0.028] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.506 [0.421, 0.593] | – | 0.593 [0.500, 0.692] | – | – | -0.087 [-0.236, +0.047] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.440 [0.352, 0.533] | – | 0.593 [0.520, 0.662] | – | – | -0.153 [-0.277, -0.043] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.549 [0.467, 0.635] | – | 0.579 [0.495, 0.671] | – | – | -0.030 [-0.111, +0.048] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.454 [0.380, 0.539] | – | 0.586 [0.503, 0.679] | – | – | -0.132 [-0.217, -0.044] | – | – |
| `v.end` | 89 / 291 | 145 | 0.470 [0.400, 0.545] | – | 0.552 [0.483, 0.621] | – | – | -0.081 [-0.188, +0.020] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.482 [0.343, 0.597]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.527, `m2.end` 0.579, `m3.end` 0.626, `m4.end` 0.482. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.q3`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.527 [0.499, 0.552]; activation minus words -0.004 [-0.064, +0.053]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.488 [0.442, 0.534]; activation minus words -0.091 [-0.178, -0.016]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

