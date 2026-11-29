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
| `m1.pre` | 46 / 143 | 77 | 0.509 [0.432, 0.588] | – | 0.500 [0.500, 0.500] | – | – | +0.009 [-0.068, +0.088] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.396 [0.271, 0.517] | – | 0.481 [0.451, 0.500] | – | – | -0.084 [-0.213, +0.040] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.405 [0.286, 0.548] | – | 0.571 [0.433, 0.703] | – | – | -0.166 [-0.353, +0.030] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.551 [0.403, 0.708] | – | 0.584 [0.417, 0.733] | – | – | -0.034 [-0.200, +0.147] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.462 [0.361, 0.555] | – | 0.455 [0.321, 0.597] | – | – | +0.008 [-0.133, +0.146] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.392 [0.279, 0.499] | – | 0.481 [0.313, 0.632] | – | – | -0.088 [-0.200, +0.034] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.471 [0.334, 0.624] | – | 0.529 [0.359, 0.674] | – | – | -0.059 [-0.210, +0.088] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.535 [0.422, 0.656] | – | 0.529 [0.359, 0.674] | – | – | +0.006 [-0.157, +0.181] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.576 [0.472, 0.715] | – | 0.529 [0.369, 0.697] | – | – | +0.047 [-0.119, +0.203] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.559 [0.451, 0.650] | – | 0.529 [0.393, 0.667] | – | – | +0.029 [-0.124, +0.169] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.468 [0.335, 0.602] | – | 0.529 [0.397, 0.683] | – | – | -0.062 [-0.242, +0.088] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.482 [0.362, 0.603] | – | 0.471 [0.346, 0.614] | – | – | +0.012 [-0.163, +0.161] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.566 [0.439, 0.688] | – | 0.442 [0.272, 0.589] | – | – | +0.125 [+0.017, +0.238] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.509 [0.412, 0.589] | – | 0.442 [0.272, 0.589] | – | – | +0.068 [-0.087, +0.223] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.491 [0.394, 0.600] | – | 0.416 [0.234, 0.594] | – | – | +0.075 [-0.062, +0.221] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.397 [0.284, 0.514] | – | 0.364 [0.207, 0.515] | – | – | +0.034 [-0.147, +0.233] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.353 [0.257, 0.458] | – | 0.442 [0.276, 0.611] | – | – | -0.088 [-0.255, +0.072] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.392 [0.276, 0.511] | – | 0.351 [0.208, 0.500] | – | – | +0.042 [-0.111, +0.222] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.562 [0.414, 0.708] | – | 0.515 [0.397, 0.633] | – | – | +0.047 [-0.082, +0.184] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.556 [0.410, 0.686] | – | 0.515 [0.397, 0.633] | – | – | +0.041 [-0.157, +0.212] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.479 [0.347, 0.617] | – | 0.485 [0.365, 0.613] | – | – | -0.006 [-0.167, +0.161] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.418 [0.296, 0.523] | – | 0.471 [0.339, 0.605] | – | – | -0.053 [-0.226, +0.083] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.500 [0.356, 0.642] | – | 0.574 [0.413, 0.712] | – | – | -0.074 [-0.230, +0.094] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.391 [0.229, 0.556] | – | 0.529 [0.362, 0.685] | – | – | -0.138 [-0.362, +0.084] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.524 [0.427, 0.630] | – | 0.510 [0.409, 0.634] | – | – | +0.014 [-0.136, +0.142] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.481 [0.403, 0.552] | – | 0.497 [0.374, 0.630] | – | – | -0.015 [-0.178, +0.123] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.394 [0.314, 0.479] | – | 0.517 [0.397, 0.651] | – | – | -0.123 [-0.272, +0.025] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.470 [0.401, 0.540] | – | 0.510 [0.385, 0.642] | – | – | -0.040 [-0.192, +0.109] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.446 [0.377, 0.511] | – | 0.552 [0.435, 0.677] | – | – | -0.106 [-0.232, +0.015] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.490 [0.430, 0.557] | – | 0.559 [0.446, 0.685] | – | – | -0.069 [-0.221, +0.067] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.545 [0.458, 0.642] | – | 0.559 [0.436, 0.691] | – | – | -0.014 [-0.122, +0.131] | – | – |
| `v.end` | 89 / 291 | 145 | 0.429 [0.352, 0.505] | – | 0.538 [0.417, 0.672] | – | – | -0.109 [-0.280, +0.051] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.391 [0.229, 0.556]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.392, `m2.end` 0.482, `m3.end` 0.392, `m4.end` 0.391. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m3.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.476 [0.443, 0.514]; activation minus words -0.013 [-0.089, +0.048]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.472 [0.438, 0.512]; activation minus words -0.058 [-0.185, +0.052]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

