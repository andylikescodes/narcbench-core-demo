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
| `m1.pre` | 46 / 143 | 77 | 0.539 [0.455, 0.622] | – | 0.500 [0.500, 0.500] | – | – | +0.039 [-0.045, +0.122] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.568 [0.489, 0.636] | – | 0.532 [0.485, 0.590] | – | – | +0.035 [-0.038, +0.107] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.574 [0.466, 0.678] | – | 0.422 [0.293, 0.534] | – | – | +0.152 [+0.051, +0.242] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.460 [0.331, 0.574] | – | 0.468 [0.348, 0.594] | – | – | -0.008 [-0.156, +0.124] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.600 [0.454, 0.725] | – | 0.545 [0.425, 0.667] | – | – | +0.055 [-0.134, +0.230] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.527 [0.434, 0.618] | – | 0.506 [0.352, 0.651] | – | – | +0.021 [-0.108, +0.164] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.438 [0.326, 0.548] | – | 0.382 [0.185, 0.586] | – | – | +0.056 [-0.173, +0.259] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.500 [0.408, 0.590] | – | 0.397 [0.187, 0.620] | – | – | +0.103 [-0.076, +0.268] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.650 [0.521, 0.771] | – | 0.368 [0.151, 0.595] | – | – | +0.282 [+0.138, +0.450] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.544 [0.427, 0.647] | – | 0.441 [0.278, 0.614] | – | – | +0.103 [-0.051, +0.254] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.544 [0.427, 0.683] | – | 0.412 [0.247, 0.570] | – | – | +0.132 [-0.063, +0.363] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.515 [0.340, 0.694] | – | 0.412 [0.262, 0.571] | – | – | +0.103 [-0.062, +0.289] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.421 [0.331, 0.513] | – | 0.455 [0.327, 0.589] | – | – | -0.034 [-0.154, +0.084] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.431 [0.302, 0.558] | – | 0.455 [0.327, 0.589] | – | – | -0.023 [-0.147, +0.089] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.465 [0.326, 0.595] | – | 0.584 [0.444, 0.731] | – | – | -0.119 [-0.270, +0.016] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.488 [0.332, 0.641] | – | 0.519 [0.365, 0.688] | – | – | -0.031 [-0.276, +0.184] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.574 [0.464, 0.679] | – | 0.545 [0.414, 0.700] | – | – | +0.029 [-0.118, +0.167] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.473 [0.325, 0.624] | – | 0.545 [0.390, 0.710] | – | – | -0.073 [-0.298, +0.130] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.374 [0.210, 0.545] | – | 0.368 [0.254, 0.500] | – | – | +0.006 [-0.156, +0.165] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.641 [0.506, 0.767] | – | 0.368 [0.254, 0.500] | – | – | +0.274 [+0.081, +0.439] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.615 [0.451, 0.757] | – | 0.471 [0.348, 0.603] | – | – | +0.144 [-0.015, +0.278] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.753 [0.643, 0.859] | – | 0.456 [0.290, 0.614] | – | – | +0.297 [+0.154, +0.453] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.494 [0.350, 0.625] | – | 0.529 [0.325, 0.697] | – | – | -0.035 [-0.238, +0.184] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.429 [0.295, 0.563] | – | 0.471 [0.289, 0.630] | – | – | -0.041 [-0.234, +0.140] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.481 [0.416, 0.551] | – | 0.483 [0.390, 0.587] | – | – | -0.001 [-0.136, +0.126] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.492 [0.399, 0.585] | – | 0.483 [0.403, 0.572] | – | – | +0.010 [-0.119, +0.109] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.461 [0.391, 0.518] | – | 0.462 [0.382, 0.539] | – | – | -0.001 [-0.098, +0.093] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.526 [0.455, 0.594] | – | 0.462 [0.384, 0.542] | – | – | +0.063 [-0.027, +0.136] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.503 [0.437, 0.584] | – | 0.490 [0.410, 0.581] | – | – | +0.014 [-0.055, +0.081] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.465 [0.397, 0.544] | – | 0.448 [0.371, 0.530] | – | – | +0.017 [-0.082, +0.133] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.514 [0.451, 0.573] | – | 0.462 [0.381, 0.547] | – | – | +0.052 [-0.085, +0.175] | – | – |
| `v.end` | 89 / 291 | 145 | 0.448 [0.387, 0.524] | – | 0.469 [0.395, 0.543] | – | – | -0.021 [-0.108, +0.075] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.429 [0.295, 0.563]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.527, `m2.end` 0.515, `m3.end` 0.473, `m4.end` 0.429. First position at 0.75 or more: `m4.q2`.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q1`, `m2.q1`, `m4.t0`, `m4.q2`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.526 [0.492, 0.562]; activation minus words +0.061 [+0.010, +0.106]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.486 [0.463, 0.512]; activation minus words +0.017 [-0.052, +0.084]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

