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
| `m1.pre` | 46 / 143 | 77 | 0.494 [0.413, 0.566] | – | 0.500 [0.500, 0.500] | – | – | -0.006 [-0.087, +0.066] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.503 [0.411, 0.594] | – | 0.494 [0.429, 0.547] | – | – | +0.009 [-0.098, +0.151] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.644 [0.482, 0.797] | – | 0.727 [0.578, 0.863] | – | – | -0.083 [-0.274, +0.096] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.603 [0.466, 0.740] | – | 0.584 [0.457, 0.721] | – | – | +0.018 [-0.213, +0.234] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.494 [0.372, 0.611] | – | 0.610 [0.444, 0.769] | – | – | -0.117 [-0.297, +0.051] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.626 [0.497, 0.747] | – | 0.610 [0.451, 0.764] | – | – | +0.016 [-0.075, +0.106] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.644 [0.541, 0.755] | – | 0.471 [0.359, 0.578] | – | – | +0.174 [+0.025, +0.319] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.547 [0.393, 0.692] | – | 0.471 [0.359, 0.578] | – | – | +0.076 [-0.069, +0.215] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.382 [0.251, 0.523] | – | 0.485 [0.361, 0.625] | – | – | -0.103 [-0.277, +0.060] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.600 [0.500, 0.734] | – | 0.515 [0.387, 0.652] | – | – | +0.085 [-0.033, +0.224] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.429 [0.331, 0.564] | – | 0.456 [0.309, 0.615] | – | – | -0.026 [-0.188, +0.126] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.418 [0.332, 0.525] | – | 0.485 [0.338, 0.642] | – | – | -0.068 [-0.243, +0.073] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.571 [0.431, 0.705] | – | 0.545 [0.411, 0.688] | – | – | +0.026 [-0.153, +0.194] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.532 [0.424, 0.635] | – | 0.545 [0.411, 0.688] | – | – | -0.013 [-0.223, +0.188] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.590 [0.447, 0.727] | – | 0.494 [0.342, 0.652] | – | – | +0.096 [-0.097, +0.289] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.538 [0.383, 0.685] | – | 0.571 [0.478, 0.660] | – | – | -0.034 [-0.237, +0.176] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.569 [0.451, 0.694] | – | 0.584 [0.451, 0.714] | – | – | -0.016 [-0.200, +0.155] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.678 [0.559, 0.797] | – | 0.597 [0.458, 0.739] | – | – | +0.081 [-0.086, +0.228] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.600 [0.514, 0.688] | – | 0.471 [0.300, 0.623] | – | – | +0.129 [-0.035, +0.301] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.547 [0.413, 0.691] | – | 0.471 [0.300, 0.623] | – | – | +0.076 [-0.149, +0.322] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.618 [0.493, 0.761] | – | 0.471 [0.312, 0.623] | – | – | +0.147 [+0.004, +0.334] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.465 [0.373, 0.554] | – | 0.441 [0.278, 0.587] | – | – | +0.024 [-0.142, +0.196] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.482 [0.378, 0.589] | – | 0.456 [0.311, 0.587] | – | – | +0.026 [-0.158, +0.238] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.447 [0.338, 0.585] | – | 0.485 [0.345, 0.608] | – | – | -0.038 [-0.194, +0.167] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.462 [0.414, 0.525] | – | 0.517 [0.432, 0.610] | – | – | -0.055 [-0.152, +0.040] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.486 [0.417, 0.551] | – | 0.524 [0.452, 0.603] | – | – | -0.039 [-0.161, +0.063] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.520 [0.447, 0.583] | – | 0.455 [0.345, 0.579] | – | – | +0.065 [-0.087, +0.198] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.457 [0.410, 0.507] | – | 0.448 [0.333, 0.581] | – | – | +0.008 [-0.147, +0.148] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.448 [0.390, 0.506] | – | 0.393 [0.287, 0.512] | – | – | +0.055 [-0.053, +0.145] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.436 [0.359, 0.509] | – | 0.407 [0.304, 0.527] | – | – | +0.029 [-0.095, +0.135] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.490 [0.420, 0.553] | – | 0.421 [0.321, 0.536] | – | – | +0.069 [-0.067, +0.200] | – | – |
| `v.end` | 89 / 291 | 145 | 0.451 [0.358, 0.549] | – | 0.441 [0.358, 0.538] | – | – | +0.010 [-0.112, +0.117] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.447 [0.338, 0.585]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.626, `m2.end` 0.418, `m3.end` 0.678, `m4.end` 0.447. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.pre`, `m4.q1`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.542 [0.511, 0.572]; activation minus words +0.020 [-0.054, +0.095]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.469 [0.439, 0.496]; activation minus words +0.018 [-0.072, +0.098]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

