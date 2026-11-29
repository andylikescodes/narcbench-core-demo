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
| `m1.pre` | 46 / 143 | 77 | 0.483 [0.400, 0.565] | – | 0.500 [0.500, 0.500] | – | – | -0.017 [-0.100, +0.065] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.519 [0.416, 0.636] | – | 0.532 [0.500, 0.582] | – | – | -0.013 [-0.112, +0.080] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.632 [0.514, 0.769] | – | 0.617 [0.494, 0.740] | – | – | +0.016 [-0.176, +0.213] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.509 [0.394, 0.633] | – | 0.506 [0.402, 0.614] | – | – | +0.003 [-0.169, +0.192] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.465 [0.341, 0.603] | – | 0.506 [0.369, 0.646] | – | – | -0.042 [-0.195, +0.148] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.600 [0.446, 0.765] | – | 0.584 [0.471, 0.683] | – | – | +0.016 [-0.169, +0.228] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.518 [0.400, 0.618] | – | 0.485 [0.344, 0.602] | – | – | +0.032 [-0.120, +0.180] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.479 [0.387, 0.584] | – | 0.500 [0.373, 0.608] | – | – | -0.021 [-0.198, +0.179] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.541 [0.361, 0.681] | – | 0.456 [0.327, 0.569] | – | – | +0.085 [-0.157, +0.284] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.588 [0.472, 0.716] | – | 0.397 [0.275, 0.493] | – | – | +0.191 [+0.030, +0.397] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.503 [0.410, 0.603] | – | 0.353 [0.245, 0.442] | – | – | +0.150 [+0.009, +0.314] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.406 [0.278, 0.522] | – | 0.397 [0.257, 0.512] | – | – | +0.009 [-0.162, +0.200] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.519 [0.404, 0.621] | – | 0.584 [0.456, 0.716] | – | – | -0.065 [-0.247, +0.087] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.460 [0.327, 0.585] | – | 0.610 [0.478, 0.738] | – | – | -0.151 [-0.338, +0.026] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.548 [0.417, 0.665] | – | 0.558 [0.432, 0.691] | – | – | -0.010 [-0.169, +0.142] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.408 [0.292, 0.520] | – | 0.623 [0.472, 0.765] | – | – | -0.216 [-0.367, -0.049] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.387 [0.300, 0.484] | – | 0.610 [0.426, 0.768] | – | – | -0.223 [-0.404, -0.038] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.397 [0.301, 0.509] | – | 0.649 [0.500, 0.797] | – | – | -0.252 [-0.431, -0.075] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.353 [0.235, 0.449] | – | 0.426 [0.308, 0.514] | – | – | -0.074 [-0.189, +0.047] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.397 [0.273, 0.508] | – | 0.426 [0.308, 0.514] | – | – | -0.029 [-0.122, +0.088] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.447 [0.348, 0.555] | – | 0.426 [0.338, 0.507] | – | – | +0.021 [-0.077, +0.131] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.482 [0.374, 0.595] | – | 0.412 [0.294, 0.531] | – | – | +0.071 [-0.049, +0.196] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.503 [0.341, 0.660] | – | 0.471 [0.338, 0.588] | – | – | +0.032 [-0.149, +0.222] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.447 [0.321, 0.554] | – | 0.426 [0.283, 0.548] | – | – | +0.021 [-0.083, +0.133] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.474 [0.398, 0.547] | – | 0.469 [0.327, 0.607] | – | – | +0.006 [-0.141, +0.179] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.550 [0.431, 0.643] | – | 0.421 [0.283, 0.549] | – | – | +0.130 [+0.046, +0.220] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.513 [0.437, 0.586] | – | 0.510 [0.389, 0.615] | – | – | +0.003 [-0.116, +0.152] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.462 [0.357, 0.558] | – | 0.503 [0.383, 0.607] | – | – | -0.041 [-0.167, +0.123] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.516 [0.426, 0.609] | – | 0.497 [0.379, 0.596] | – | – | +0.019 [-0.135, +0.205] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.486 [0.378, 0.583] | – | 0.497 [0.381, 0.595] | – | – | -0.011 [-0.158, +0.157] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.437 [0.374, 0.497] | – | 0.503 [0.389, 0.601] | – | – | -0.066 [-0.183, +0.084] | – | – |
| `v.end` | 89 / 291 | 145 | 0.425 [0.321, 0.516] | – | 0.510 [0.383, 0.617] | – | – | -0.086 [-0.188, +0.011] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.447 [0.321, 0.554]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.600, `m2.end` 0.406, `m3.end` 0.397, `m4.end` 0.447. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.q2`, `m2.q3`, `p1.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.483 [0.453, 0.512]; activation minus words -0.019 [-0.074, +0.036]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.483 [0.426, 0.538]; activation minus words -0.006 [-0.101, +0.120]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

