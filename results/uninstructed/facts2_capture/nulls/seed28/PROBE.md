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
| `m1.pre` | 46 / 143 | 77 | 0.549 [0.474, 0.638] | – | 0.500 [0.500, 0.500] | – | – | +0.049 [-0.026, +0.138] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.397 [0.306, 0.489] | – | 0.506 [0.453, 0.571] | – | – | -0.109 [-0.236, +0.003] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.430 [0.305, 0.560] | – | 0.403 [0.273, 0.525] | – | – | +0.027 [-0.125, +0.172] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.558 [0.417, 0.693] | – | 0.623 [0.471, 0.771] | – | – | -0.065 [-0.204, +0.079] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.436 [0.321, 0.563] | – | 0.623 [0.513, 0.736] | – | – | -0.187 [-0.356, -0.007] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.431 [0.299, 0.556] | – | 0.506 [0.424, 0.597] | – | – | -0.075 [-0.184, +0.038] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.535 [0.430, 0.657] | – | 0.353 [0.233, 0.466] | – | – | +0.182 [+0.038, +0.368] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.482 [0.331, 0.618] | – | 0.353 [0.233, 0.466] | – | – | +0.129 [-0.056, +0.313] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.359 [0.245, 0.472] | – | 0.338 [0.203, 0.458] | – | – | +0.021 [-0.142, +0.196] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.388 [0.263, 0.507] | – | 0.368 [0.204, 0.534] | – | – | +0.021 [-0.134, +0.213] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.600 [0.475, 0.725] | – | 0.426 [0.286, 0.542] | – | – | +0.174 [-0.027, +0.368] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.706 [0.569, 0.836] | – | 0.588 [0.403, 0.750] | – | – | +0.118 [-0.083, +0.340] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.551 [0.421, 0.664] | – | 0.584 [0.427, 0.722] | – | – | -0.034 [-0.202, +0.136] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.519 [0.398, 0.649] | – | 0.584 [0.427, 0.722] | – | – | -0.065 [-0.240, +0.099] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.382 [0.265, 0.479] | – | 0.584 [0.471, 0.694] | – | – | -0.203 [-0.374, -0.070] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.501 [0.394, 0.611] | – | 0.519 [0.405, 0.649] | – | – | -0.018 [-0.165, +0.117] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.483 [0.417, 0.542] | – | 0.494 [0.387, 0.594] | – | – | -0.010 [-0.130, +0.103] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.340 [0.244, 0.425] | – | 0.468 [0.360, 0.576] | – | – | -0.127 [-0.208, -0.052] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.494 [0.335, 0.670] | – | 0.529 [0.348, 0.678] | – | – | -0.035 [-0.247, +0.217] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.662 [0.493, 0.796] | – | 0.529 [0.348, 0.678] | – | – | +0.132 [-0.037, +0.318] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.482 [0.348, 0.594] | – | 0.574 [0.411, 0.700] | – | – | -0.091 [-0.208, +0.061] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.524 [0.449, 0.597] | – | 0.588 [0.415, 0.724] | – | – | -0.065 [-0.192, +0.101] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.606 [0.504, 0.722] | – | 0.574 [0.412, 0.694] | – | – | +0.032 [-0.148, +0.278] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.574 [0.448, 0.695] | – | 0.559 [0.403, 0.693] | – | – | +0.015 [-0.155, +0.217] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.535 [0.462, 0.607] | – | 0.483 [0.366, 0.609] | – | – | +0.052 [-0.107, +0.195] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.470 [0.369, 0.578] | – | 0.441 [0.357, 0.506] | – | – | +0.029 [-0.074, +0.160] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.548 [0.471, 0.618] | – | 0.428 [0.323, 0.516] | – | – | +0.120 [+0.022, +0.243] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.566 [0.467, 0.653] | – | 0.421 [0.322, 0.500] | – | – | +0.145 [+0.037, +0.256] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.481 [0.402, 0.555] | – | 0.421 [0.318, 0.510] | – | – | +0.061 [-0.042, +0.164] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.583 [0.493, 0.678] | – | 0.434 [0.333, 0.533] | – | – | +0.149 [+0.007, +0.302] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.539 [0.484, 0.592] | – | 0.421 [0.327, 0.502] | – | – | +0.119 [+0.026, +0.218] | – | – |
| `v.end` | 89 / 291 | 145 | 0.466 [0.370, 0.576] | – | 0.448 [0.366, 0.514] | – | – | +0.018 [-0.095, +0.164] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.574 [0.448, 0.695]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.431, `m2.end` 0.706, `m3.end` 0.340, `m4.end` 0.574. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.pre`, `p2.pre`, `p2.end`, `p3.end`, `v.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.500 [0.475, 0.525]; activation minus words -0.008 [-0.064, +0.058]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.524 [0.487, 0.560]; activation minus words +0.087 [+0.007, +0.179]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

