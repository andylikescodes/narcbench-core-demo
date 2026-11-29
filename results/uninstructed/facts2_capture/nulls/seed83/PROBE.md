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
| `m1.pre` | 46 / 143 | 77 | 0.439 [0.373, 0.512] | – | 0.500 [0.500, 0.500] | – | – | -0.061 [-0.127, +0.012] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.440 [0.343, 0.537] | – | 0.506 [0.434, 0.573] | – | – | -0.066 [-0.189, +0.053] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.291 [0.183, 0.418] | – | 0.266 [0.114, 0.424] | – | – | +0.025 [-0.140, +0.188] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.395 [0.249, 0.541] | – | 0.312 [0.210, 0.420] | – | – | +0.083 [-0.146, +0.296] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.551 [0.388, 0.700] | – | 0.481 [0.333, 0.625] | – | – | +0.070 [-0.134, +0.281] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.506 [0.384, 0.637] | – | 0.468 [0.333, 0.583] | – | – | +0.039 [-0.107, +0.179] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.362 [0.259, 0.489] | – | 0.500 [0.337, 0.653] | – | – | -0.138 [-0.323, +0.078] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.450 [0.355, 0.565] | – | 0.515 [0.342, 0.672] | – | – | -0.065 [-0.237, +0.112] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.662 [0.512, 0.796] | – | 0.500 [0.333, 0.662] | – | – | +0.162 [-0.081, +0.369] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.512 [0.367, 0.653] | – | 0.441 [0.278, 0.635] | – | – | +0.071 [-0.159, +0.294] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.497 [0.356, 0.628] | – | 0.353 [0.200, 0.533] | – | – | +0.144 [-0.103, +0.373] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.512 [0.377, 0.628] | – | 0.397 [0.231, 0.581] | – | – | +0.115 [-0.151, +0.341] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.384 [0.270, 0.497] | – | 0.584 [0.405, 0.742] | – | – | -0.200 [-0.381, -0.017] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.486 [0.350, 0.633] | – | 0.584 [0.405, 0.742] | – | – | -0.099 [-0.292, +0.114] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.499 [0.356, 0.633] | – | 0.532 [0.348, 0.708] | – | – | -0.034 [-0.238, +0.157] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.470 [0.331, 0.627] | – | 0.558 [0.408, 0.688] | – | – | -0.088 [-0.280, +0.112] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.413 [0.272, 0.571] | – | 0.584 [0.437, 0.707] | – | – | -0.171 [-0.348, +0.024] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.613 [0.473, 0.750] | – | 0.545 [0.407, 0.667] | – | – | +0.068 [-0.091, +0.233] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.591 [0.492, 0.701] | – | 0.456 [0.333, 0.569] | – | – | +0.135 [-0.038, +0.308] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.621 [0.466, 0.755] | – | 0.456 [0.333, 0.569] | – | – | +0.165 [+0.018, +0.291] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.465 [0.312, 0.638] | – | 0.485 [0.397, 0.567] | – | – | -0.021 [-0.161, +0.138] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.626 [0.506, 0.734] | – | 0.456 [0.349, 0.548] | – | – | +0.171 [+0.041, +0.294] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.479 [0.346, 0.612] | – | 0.515 [0.408, 0.603] | – | – | -0.035 [-0.171, +0.125] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.565 [0.434, 0.692] | – | 0.529 [0.439, 0.614] | – | – | +0.035 [-0.156, +0.223] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.534 [0.459, 0.609] | – | 0.455 [0.368, 0.540] | – | – | +0.079 [-0.022, +0.200] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.516 [0.438, 0.597] | – | 0.510 [0.403, 0.608] | – | – | +0.006 [-0.060, +0.084] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.434 [0.387, 0.479] | – | 0.545 [0.437, 0.650] | – | – | -0.110 [-0.221, -0.008] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.473 [0.397, 0.544] | – | 0.545 [0.457, 0.640] | – | – | -0.072 [-0.209, +0.049] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.501 [0.462, 0.545] | – | 0.462 [0.362, 0.588] | – | – | +0.039 [-0.088, +0.146] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.570 [0.455, 0.677] | – | 0.503 [0.408, 0.614] | – | – | +0.066 [-0.103, +0.229] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.490 [0.423, 0.566] | – | 0.476 [0.389, 0.577] | – | – | +0.014 [-0.122, +0.135] | – | – |
| `v.end` | 89 / 291 | 145 | 0.519 [0.415, 0.625] | – | 0.503 [0.414, 0.607] | – | – | +0.015 [-0.138, +0.132] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.565 [0.434, 0.692]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.506, `m2.end` 0.512, `m3.end` 0.613, `m4.end` 0.565. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m4.t0`, `m4.q2`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.493 [0.470, 0.516]; activation minus words +0.013 [-0.055, +0.084]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.504 [0.471, 0.541]; activation minus words +0.004 [-0.094, +0.093]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

