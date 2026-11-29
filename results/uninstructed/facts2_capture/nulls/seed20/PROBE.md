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
| `m1.pre` | 46 / 143 | 77 | 0.453 [0.364, 0.538] | – | 0.500 [0.500, 0.500] | – | – | -0.047 [-0.136, +0.038] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.395 [0.314, 0.480] | – | 0.494 [0.417, 0.571] | – | – | -0.099 [-0.206, +0.012] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.488 [0.332, 0.652] | – | 0.506 [0.370, 0.621] | – | – | -0.018 [-0.191, +0.165] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.605 [0.471, 0.756] | – | 0.519 [0.400, 0.632] | – | – | +0.086 [-0.061, +0.261] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.442 [0.338, 0.554] | – | 0.455 [0.311, 0.575] | – | – | -0.013 [-0.165, +0.144] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.506 [0.376, 0.626] | – | 0.377 [0.277, 0.474] | – | – | +0.130 [-0.010, +0.268] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.524 [0.404, 0.633] | – | 0.588 [0.400, 0.724] | – | – | -0.065 [-0.209, +0.108] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.594 [0.462, 0.727] | – | 0.559 [0.385, 0.690] | – | – | +0.035 [-0.144, +0.268] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.400 [0.260, 0.522] | – | 0.559 [0.392, 0.688] | – | – | -0.159 [-0.302, -0.026] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.459 [0.330, 0.610] | – | 0.471 [0.323, 0.600] | – | – | -0.012 [-0.200, +0.207] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.556 [0.425, 0.670] | – | 0.544 [0.388, 0.705] | – | – | +0.012 [-0.177, +0.208] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.547 [0.403, 0.684] | – | 0.515 [0.355, 0.667] | – | – | +0.032 [-0.141, +0.236] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.423 [0.300, 0.550] | – | 0.481 [0.370, 0.597] | – | – | -0.057 [-0.159, +0.066] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.447 [0.332, 0.554] | – | 0.481 [0.370, 0.597] | – | – | -0.034 [-0.205, +0.133] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.566 [0.438, 0.688] | – | 0.416 [0.278, 0.551] | – | – | +0.151 [+0.021, +0.294] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.545 [0.431, 0.658] | – | 0.455 [0.295, 0.617] | – | – | +0.091 [-0.045, +0.225] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.416 [0.288, 0.547] | – | 0.390 [0.219, 0.556] | – | – | +0.026 [-0.141, +0.184] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.582 [0.487, 0.665] | – | 0.481 [0.313, 0.632] | – | – | +0.101 [-0.094, +0.284] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.541 [0.392, 0.672] | – | 0.515 [0.364, 0.653] | – | – | +0.026 [-0.178, +0.238] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.418 [0.262, 0.603] | – | 0.515 [0.364, 0.653] | – | – | -0.097 [-0.248, +0.103] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.629 [0.541, 0.718] | – | 0.500 [0.362, 0.638] | – | – | +0.129 [-0.027, +0.290] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.565 [0.400, 0.703] | – | 0.441 [0.306, 0.574] | – | – | +0.124 [-0.040, +0.272] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.515 [0.369, 0.657] | – | 0.471 [0.304, 0.631] | – | – | +0.044 [-0.165, +0.278] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.462 [0.371, 0.541] | – | 0.397 [0.263, 0.521] | – | – | +0.065 [-0.090, +0.210] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.494 [0.427, 0.560] | – | 0.379 [0.289, 0.466] | – | – | +0.114 [+0.050, +0.196] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.440 [0.350, 0.526] | – | 0.421 [0.339, 0.511] | – | – | +0.019 [-0.106, +0.135] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.508 [0.418, 0.584] | – | 0.469 [0.369, 0.577] | – | – | +0.039 [-0.064, +0.142] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.440 [0.351, 0.532] | – | 0.462 [0.347, 0.591] | – | – | -0.022 [-0.150, +0.101] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.491 [0.398, 0.598] | – | 0.434 [0.312, 0.563] | – | – | +0.057 [-0.053, +0.178] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.548 [0.474, 0.615] | – | 0.462 [0.344, 0.588] | – | – | +0.086 [-0.074, +0.239] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.483 [0.394, 0.589] | – | 0.462 [0.341, 0.591] | – | – | +0.021 [-0.147, +0.203] | – | – |
| `v.end` | 89 / 291 | 145 | 0.394 [0.303, 0.496] | – | 0.455 [0.326, 0.584] | – | – | -0.061 [-0.187, +0.053] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.462 [0.371, 0.541]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.506, `m2.end` 0.547, `m3.end` 0.582, `m4.end` 0.462. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m3.q1`, `p1.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.503 [0.471, 0.536]; activation minus words +0.019 [-0.028, +0.083]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.475 [0.435, 0.516]; activation minus words +0.032 [-0.051, +0.108]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

