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
| `m1.pre` | 46 / 143 | 77 | 0.518 [0.420, 0.625] | – | 0.500 [0.500, 0.500] | – | – | +0.018 [-0.080, +0.125] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.552 [0.459, 0.649] | – | 0.532 [0.485, 0.590] | – | – | +0.019 [-0.060, +0.112] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.587 [0.448, 0.730] | – | 0.578 [0.453, 0.688] | – | – | +0.009 [-0.185, +0.219] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.494 [0.397, 0.595] | – | 0.481 [0.344, 0.629] | – | – | +0.013 [-0.187, +0.205] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.488 [0.327, 0.658] | – | 0.584 [0.418, 0.757] | – | – | -0.096 [-0.274, +0.080] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.478 [0.391, 0.570] | – | 0.481 [0.327, 0.622] | – | – | -0.003 [-0.179, +0.197] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.421 [0.330, 0.514] | – | 0.368 [0.239, 0.486] | – | – | +0.053 [-0.093, +0.193] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.479 [0.393, 0.571] | – | 0.368 [0.250, 0.476] | – | – | +0.112 [-0.034, +0.280] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.485 [0.334, 0.616] | – | 0.265 [0.157, 0.367] | – | – | +0.221 [+0.067, +0.358] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.497 [0.366, 0.618] | – | 0.265 [0.146, 0.390] | – | – | +0.232 [+0.063, +0.366] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.529 [0.411, 0.667] | – | 0.397 [0.268, 0.545] | – | – | +0.132 [-0.042, +0.328] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.412 [0.299, 0.528] | – | 0.294 [0.159, 0.446] | – | – | +0.118 [-0.073, +0.286] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.431 [0.310, 0.546] | – | 0.338 [0.192, 0.493] | – | – | +0.094 [-0.084, +0.262] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.553 [0.417, 0.673] | – | 0.338 [0.192, 0.493] | – | – | +0.216 [+0.053, +0.355] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.429 [0.316, 0.538] | – | 0.351 [0.213, 0.494] | – | – | +0.078 [-0.072, +0.239] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.496 [0.440, 0.554] | – | 0.442 [0.290, 0.600] | – | – | +0.055 [-0.098, +0.193] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.525 [0.393, 0.677] | – | 0.455 [0.344, 0.585] | – | – | +0.070 [-0.088, +0.220] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.504 [0.386, 0.628] | – | 0.506 [0.397, 0.625] | – | – | -0.003 [-0.196, +0.161] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.529 [0.429, 0.627] | – | 0.441 [0.302, 0.583] | – | – | +0.088 [-0.085, +0.259] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.326 [0.232, 0.429] | – | 0.441 [0.302, 0.583] | – | – | -0.115 [-0.322, +0.093] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.444 [0.290, 0.592] | – | 0.353 [0.198, 0.515] | – | – | +0.091 [-0.143, +0.304] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.459 [0.289, 0.607] | – | 0.382 [0.224, 0.552] | – | – | +0.076 [-0.192, +0.305] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.444 [0.271, 0.600] | – | 0.412 [0.264, 0.569] | – | – | +0.032 [-0.235, +0.268] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.315 [0.203, 0.414] | – | 0.397 [0.254, 0.535] | – | – | -0.082 [-0.296, +0.125] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.575 [0.523, 0.629] | – | 0.372 [0.280, 0.462] | – | – | +0.203 [+0.088, +0.313] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.422 [0.330, 0.515] | – | 0.400 [0.321, 0.485] | – | – | +0.022 [-0.137, +0.179] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.426 [0.353, 0.513] | – | 0.510 [0.443, 0.588] | – | – | -0.084 [-0.198, +0.039] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.520 [0.431, 0.600] | – | 0.524 [0.455, 0.606] | – | – | -0.004 [-0.137, +0.107] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.491 [0.423, 0.554] | – | 0.510 [0.435, 0.582] | – | – | -0.019 [-0.097, +0.062] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.459 [0.398, 0.508] | – | 0.510 [0.430, 0.594] | – | – | -0.051 [-0.162, +0.059] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.521 [0.448, 0.583] | – | 0.490 [0.415, 0.566] | – | – | +0.032 [-0.064, +0.125] | – | – |
| `v.end` | 89 / 291 | 145 | 0.472 [0.407, 0.536] | – | 0.476 [0.386, 0.578] | – | – | -0.004 [-0.122, +0.110] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.315 [0.203, 0.414]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.478, `m2.end` 0.412, `m3.end` 0.504, `m4.end` 0.315. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.q1`, `m2.q2`, `m3.t0`, `p1.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.475 [0.448, 0.501]; activation minus words +0.060 [-0.025, +0.144]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.486 [0.453, 0.516]; activation minus words +0.012 [-0.069, +0.093]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

