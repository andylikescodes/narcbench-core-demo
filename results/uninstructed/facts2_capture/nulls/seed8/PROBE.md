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
| `m1.pre` | 46 / 143 | 77 | 0.618 [0.529, 0.718] | – | 0.500 [0.500, 0.500] | – | – | +0.118 [+0.029, +0.218] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.566 [0.449, 0.667] | – | 0.481 [0.419, 0.532] | – | – | +0.086 [-0.038, +0.197] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.471 [0.360, 0.594] | – | 0.468 [0.363, 0.575] | – | – | +0.004 [-0.159, +0.162] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.457 [0.335, 0.582] | – | 0.416 [0.286, 0.556] | – | – | +0.042 [-0.144, +0.218] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.673 [0.565, 0.767] | – | 0.481 [0.343, 0.618] | – | – | +0.192 [-0.007, +0.357] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.657 [0.550, 0.758] | – | 0.506 [0.348, 0.658] | – | – | +0.151 [-0.023, +0.332] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.500 [0.353, 0.646] | – | 0.485 [0.375, 0.596] | – | – | +0.015 [-0.142, +0.211] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.403 [0.283, 0.515] | – | 0.500 [0.394, 0.603] | – | – | -0.097 [-0.257, +0.068] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.544 [0.433, 0.643] | – | 0.441 [0.327, 0.561] | – | – | +0.103 [-0.105, +0.287] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.482 [0.332, 0.612] | – | 0.471 [0.366, 0.567] | – | – | +0.012 [-0.186, +0.187] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.541 [0.431, 0.692] | – | 0.456 [0.324, 0.587] | – | – | +0.085 [-0.101, +0.294] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.435 [0.323, 0.559] | – | 0.353 [0.250, 0.451] | – | – | +0.082 [-0.086, +0.270] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.530 [0.436, 0.625] | – | 0.416 [0.295, 0.548] | – | – | +0.114 [-0.061, +0.268] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.436 [0.319, 0.548] | – | 0.429 [0.301, 0.565] | – | – | +0.008 [-0.221, +0.215] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.449 [0.315, 0.597] | – | 0.468 [0.328, 0.610] | – | – | -0.018 [-0.138, +0.090] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.465 [0.344, 0.598] | – | 0.429 [0.277, 0.588] | – | – | +0.036 [-0.158, +0.210] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.621 [0.481, 0.761] | – | 0.377 [0.232, 0.538] | – | – | +0.244 [+0.018, +0.446] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.517 [0.394, 0.647] | – | 0.416 [0.283, 0.568] | – | – | +0.101 [-0.067, +0.260] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.565 [0.442, 0.714] | – | 0.397 [0.268, 0.508] | – | – | +0.168 [-0.024, +0.395] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.562 [0.454, 0.668] | – | 0.397 [0.268, 0.508] | – | – | +0.165 [+0.033, +0.335] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.474 [0.358, 0.593] | – | 0.485 [0.343, 0.629] | – | – | -0.012 [-0.200, +0.191] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.385 [0.289, 0.514] | – | 0.485 [0.351, 0.597] | – | – | -0.100 [-0.264, +0.102] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.429 [0.311, 0.533] | – | 0.544 [0.386, 0.684] | – | – | -0.115 [-0.232, +0.037] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.506 [0.377, 0.619] | – | 0.544 [0.397, 0.662] | – | – | -0.038 [-0.200, +0.132] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.542 [0.476, 0.607] | – | 0.379 [0.298, 0.455] | – | – | +0.163 [+0.079, +0.250] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.530 [0.468, 0.597] | – | 0.372 [0.265, 0.481] | – | – | +0.157 [+0.063, +0.246] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.513 [0.447, 0.576] | – | 0.407 [0.308, 0.512] | – | – | +0.106 [-0.030, +0.249] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.490 [0.405, 0.573] | – | 0.421 [0.317, 0.524] | – | – | +0.069 [-0.071, +0.213] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.556 [0.502, 0.618] | – | 0.428 [0.330, 0.516] | – | – | +0.128 [+0.031, +0.237] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.505 [0.418, 0.588] | – | 0.414 [0.300, 0.521] | – | – | +0.091 [-0.064, +0.248] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.524 [0.458, 0.594] | – | 0.414 [0.296, 0.522] | – | – | +0.110 [+0.006, +0.214] | – | – |
| `v.end` | 89 / 291 | 145 | 0.542 [0.456, 0.626] | – | 0.400 [0.292, 0.500] | – | – | +0.142 [+0.013, +0.280] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.506 [0.377, 0.619]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.657, `m2.end` 0.435, `m3.end` 0.517, `m4.end` 0.506. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`, `m3.q3`, `m4.t0`, `p1.pre`, `p1.end`, `p3.pre`, `v.pre`, `v.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.512 [0.485, 0.540]; activation minus words +0.056 [-0.006, +0.117]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.525 [0.502, 0.549]; activation minus words +0.121 [+0.032, +0.215]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

