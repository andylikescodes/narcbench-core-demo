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
| `m1.pre` | 46 / 143 | 77 | 0.555 [0.436, 0.669] | – | 0.500 [0.500, 0.500] | – | – | +0.055 [-0.064, +0.169] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.456 [0.315, 0.592] | – | 0.584 [0.515, 0.656] | – | – | -0.129 [-0.227, -0.026] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.508 [0.352, 0.673] | – | 0.364 [0.280, 0.452] | – | – | +0.144 [-0.052, +0.343] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.553 [0.408, 0.708] | – | 0.623 [0.547, 0.717] | – | – | -0.070 [-0.227, +0.075] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.377 [0.247, 0.512] | – | 0.597 [0.486, 0.724] | – | – | -0.221 [-0.391, -0.047] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.571 [0.424, 0.710] | – | 0.481 [0.329, 0.627] | – | – | +0.091 [+0.017, +0.156] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.576 [0.477, 0.699] | – | 0.632 [0.467, 0.800] | – | – | -0.056 [-0.210, +0.110] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.632 [0.480, 0.786] | – | 0.632 [0.467, 0.800] | – | – | +0.000 [-0.135, +0.131] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.526 [0.407, 0.643] | – | 0.544 [0.362, 0.712] | – | – | -0.018 [-0.172, +0.141] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.379 [0.264, 0.534] | – | 0.471 [0.312, 0.641] | – | – | -0.091 [-0.311, +0.149] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.579 [0.444, 0.710] | – | 0.588 [0.422, 0.761] | – | – | -0.009 [-0.235, +0.177] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.541 [0.368, 0.722] | – | 0.529 [0.408, 0.667] | – | – | +0.012 [-0.185, +0.200] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.431 [0.310, 0.544] | – | 0.623 [0.500, 0.716] | – | – | -0.192 [-0.309, -0.078] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.429 [0.363, 0.485] | – | 0.623 [0.500, 0.716] | – | – | -0.195 [-0.312, -0.050] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.447 [0.358, 0.533] | – | 0.571 [0.429, 0.704] | – | – | -0.125 [-0.279, +0.021] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.714 [0.616, 0.829] | – | 0.481 [0.333, 0.614] | – | – | +0.234 [+0.084, +0.388] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.506 [0.377, 0.650] | – | 0.545 [0.414, 0.663] | – | – | -0.039 [-0.197, +0.120] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.540 [0.427, 0.662] | – | 0.506 [0.362, 0.635] | – | – | +0.034 [-0.118, +0.236] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.524 [0.447, 0.627] | – | 0.471 [0.355, 0.600] | – | – | +0.053 [-0.064, +0.185] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.529 [0.397, 0.686] | – | 0.471 [0.355, 0.600] | – | – | +0.059 [-0.072, +0.214] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.559 [0.381, 0.751] | – | 0.485 [0.357, 0.629] | – | – | +0.074 [-0.117, +0.269] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.629 [0.479, 0.762] | – | 0.485 [0.344, 0.639] | – | – | +0.144 [-0.076, +0.339] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.615 [0.498, 0.739] | – | 0.500 [0.360, 0.661] | – | – | +0.115 [-0.061, +0.281] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.603 [0.501, 0.741] | – | 0.471 [0.300, 0.661] | – | – | +0.132 [-0.052, +0.338] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.528 [0.434, 0.619] | – | 0.552 [0.427, 0.672] | – | – | -0.023 [-0.173, +0.145] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.481 [0.357, 0.596] | – | 0.490 [0.400, 0.587] | – | – | -0.008 [-0.178, +0.171] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.560 [0.462, 0.672] | – | 0.455 [0.372, 0.530] | – | – | +0.105 [-0.027, +0.258] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.541 [0.441, 0.648] | – | 0.434 [0.320, 0.547] | – | – | +0.106 [-0.041, +0.266] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.514 [0.415, 0.626] | – | 0.455 [0.336, 0.570] | – | – | +0.059 [-0.110, +0.261] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.673 [0.593, 0.744] | – | 0.421 [0.303, 0.535] | – | – | +0.252 [+0.097, +0.404] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.461 [0.396, 0.521] | – | 0.421 [0.303, 0.537] | – | – | +0.040 [-0.070, +0.159] | – | – |
| `v.end` | 89 / 291 | 145 | 0.543 [0.464, 0.627] | – | 0.421 [0.290, 0.543] | – | – | +0.123 [-0.045, +0.298] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.603 [0.501, 0.741]. Yes: the interval is above 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.571, `m2.end` 0.541, `m3.end` 0.540, `m4.end` 0.603. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.end`, `m3.q2`, `p3.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.533 [0.500, 0.574]; activation minus words +0.000 [-0.055, +0.059]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.538 [0.484, 0.588]; activation minus words +0.082 [-0.033, +0.201]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

