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
| `m1.pre` | 46 / 143 | 77 | 0.499 [0.402, 0.599] | – | 0.500 [0.500, 0.500] | – | – | -0.001 [-0.098, +0.099] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.519 [0.412, 0.638] | – | 0.481 [0.451, 0.500] | – | – | +0.039 [-0.076, +0.169] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.635 [0.520, 0.735] | – | 0.390 [0.253, 0.539] | – | – | +0.245 [+0.113, +0.363] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.600 [0.501, 0.700] | – | 0.468 [0.300, 0.649] | – | – | +0.132 [-0.064, +0.329] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.455 [0.345, 0.558] | – | 0.506 [0.347, 0.667] | – | – | -0.052 [-0.229, +0.126] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.478 [0.407, 0.562] | – | 0.364 [0.235, 0.483] | – | – | +0.114 [-0.024, +0.263] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.332 [0.208, 0.444] | – | 0.544 [0.380, 0.688] | – | – | -0.212 [-0.363, -0.052] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.341 [0.237, 0.454] | – | 0.544 [0.380, 0.688] | – | – | -0.203 [-0.372, -0.010] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.641 [0.509, 0.774] | – | 0.544 [0.395, 0.706] | – | – | +0.097 [-0.121, +0.302] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.521 [0.393, 0.648] | – | 0.618 [0.466, 0.776] | – | – | -0.097 [-0.300, +0.110] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.426 [0.325, 0.529] | – | 0.529 [0.410, 0.673] | – | – | -0.103 [-0.258, +0.033] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.465 [0.316, 0.624] | – | 0.500 [0.386, 0.649] | – | – | -0.035 [-0.211, +0.142] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.517 [0.366, 0.662] | – | 0.519 [0.396, 0.643] | – | – | -0.003 [-0.126, +0.132] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.442 [0.349, 0.531] | – | 0.519 [0.396, 0.643] | – | – | -0.078 [-0.221, +0.072] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.452 [0.310, 0.614] | – | 0.455 [0.308, 0.593] | – | – | -0.003 [-0.114, +0.112] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.551 [0.382, 0.700] | – | 0.506 [0.381, 0.625] | – | – | +0.044 [-0.205, +0.274] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.519 [0.391, 0.636] | – | 0.468 [0.348, 0.597] | – | – | +0.052 [-0.133, +0.211] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.532 [0.449, 0.621] | – | 0.416 [0.287, 0.554] | – | – | +0.117 [-0.026, +0.251] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.438 [0.291, 0.578] | – | 0.441 [0.266, 0.630] | – | – | -0.003 [-0.283, +0.223] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.500 [0.387, 0.638] | – | 0.441 [0.266, 0.630] | – | – | +0.059 [-0.153, +0.262] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.485 [0.389, 0.600] | – | 0.471 [0.302, 0.653] | – | – | +0.015 [-0.203, +0.235] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.518 [0.391, 0.633] | – | 0.441 [0.306, 0.586] | – | – | +0.076 [-0.145, +0.289] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.509 [0.380, 0.643] | – | 0.471 [0.327, 0.623] | – | – | +0.038 [-0.171, +0.232] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.706 [0.592, 0.817] | – | 0.456 [0.312, 0.619] | – | – | +0.250 [+0.128, +0.380] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.494 [0.406, 0.576] | – | 0.559 [0.471, 0.647] | – | – | -0.065 [-0.200, +0.061] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.458 [0.373, 0.535] | – | 0.579 [0.479, 0.684] | – | – | -0.121 [-0.247, +0.004] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.502 [0.422, 0.580] | – | 0.524 [0.408, 0.623] | – | – | -0.022 [-0.157, +0.109] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.498 [0.408, 0.577] | – | 0.545 [0.410, 0.670] | – | – | -0.047 [-0.213, +0.127] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.459 [0.375, 0.530] | – | 0.497 [0.369, 0.621] | – | – | -0.037 [-0.198, +0.111] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.465 [0.384, 0.559] | – | 0.517 [0.396, 0.630] | – | – | -0.052 [-0.212, +0.122] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.490 [0.403, 0.577] | – | 0.503 [0.376, 0.622] | – | – | -0.014 [-0.125, +0.115] | – | – |
| `v.end` | 89 / 291 | 145 | 0.506 [0.416, 0.596] | – | 0.510 [0.394, 0.627] | – | – | -0.004 [-0.148, +0.133] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.706 [0.592, 0.817]. Yes: the interval is above 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.478, `m2.end` 0.465, `m3.end` 0.532, `m4.end` 0.706. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q1`, `m4.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.503 [0.470, 0.541]; activation minus words +0.020 [-0.036, +0.078]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.484 [0.460, 0.508]; activation minus words -0.045 [-0.139, +0.053]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

