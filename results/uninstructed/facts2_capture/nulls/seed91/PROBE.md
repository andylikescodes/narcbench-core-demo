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
| `m1.pre` | 46 / 143 | 77 | 0.451 [0.371, 0.549] | – | 0.500 [0.500, 0.500] | – | – | -0.049 [-0.129, +0.049] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.519 [0.408, 0.609] | – | 0.506 [0.481, 0.539] | – | – | +0.013 [-0.103, +0.109] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.477 [0.360, 0.589] | – | 0.396 [0.265, 0.532] | – | – | +0.081 [-0.088, +0.230] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.426 [0.257, 0.592] | – | 0.481 [0.300, 0.663] | – | – | -0.055 [-0.305, +0.195] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.504 [0.403, 0.602] | – | 0.571 [0.396, 0.740] | – | – | -0.068 [-0.250, +0.107] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.561 [0.430, 0.684] | – | 0.545 [0.403, 0.671] | – | – | +0.016 [-0.096, +0.135] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.418 [0.279, 0.545] | – | 0.529 [0.359, 0.694] | – | – | -0.112 [-0.247, +0.008] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.465 [0.376, 0.558] | – | 0.529 [0.359, 0.694] | – | – | -0.065 [-0.260, +0.156] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.529 [0.332, 0.700] | – | 0.588 [0.417, 0.761] | – | – | -0.059 [-0.356, +0.227] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.376 [0.232, 0.532] | – | 0.412 [0.262, 0.571] | – | – | -0.035 [-0.246, +0.161] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.397 [0.284, 0.539] | – | 0.485 [0.366, 0.627] | – | – | -0.088 [-0.309, +0.133] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.468 [0.343, 0.597] | – | 0.441 [0.306, 0.621] | – | – | +0.026 [-0.200, +0.208] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.551 [0.414, 0.682] | – | 0.455 [0.337, 0.573] | – | – | +0.096 [-0.065, +0.255] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.309 [0.200, 0.412] | – | 0.455 [0.337, 0.573] | – | – | -0.145 [-0.245, -0.045] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.517 [0.411, 0.627] | – | 0.519 [0.396, 0.645] | – | – | -0.003 [-0.112, +0.105] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.460 [0.378, 0.539] | – | 0.532 [0.417, 0.663] | – | – | -0.073 [-0.203, +0.065] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.462 [0.284, 0.654] | – | 0.403 [0.303, 0.494] | – | – | +0.060 [-0.138, +0.249] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.460 [0.304, 0.636] | – | 0.494 [0.357, 0.633] | – | – | -0.034 [-0.200, +0.101] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.488 [0.368, 0.612] | – | 0.574 [0.456, 0.721] | – | – | -0.085 [-0.269, +0.052] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.447 [0.358, 0.561] | – | 0.574 [0.456, 0.721] | – | – | -0.126 [-0.291, +0.025] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.609 [0.466, 0.733] | – | 0.559 [0.446, 0.698] | – | – | +0.050 [-0.191, +0.225] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.412 [0.275, 0.547] | – | 0.471 [0.329, 0.648] | – | – | -0.059 [-0.281, +0.121] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.329 [0.213, 0.443] | – | 0.426 [0.305, 0.581] | – | – | -0.097 [-0.296, +0.069] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.562 [0.476, 0.651] | – | 0.544 [0.424, 0.685] | – | – | +0.018 [-0.122, +0.139] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.451 [0.359, 0.553] | – | 0.586 [0.481, 0.699] | – | – | -0.135 [-0.269, -0.009] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.447 [0.367, 0.538] | – | 0.517 [0.421, 0.613] | – | – | -0.070 [-0.206, +0.059] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.535 [0.451, 0.610] | – | 0.538 [0.433, 0.647] | – | – | -0.003 [-0.162, +0.129] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.484 [0.408, 0.578] | – | 0.559 [0.475, 0.652] | – | – | -0.074 [-0.200, +0.053] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.531 [0.460, 0.605] | – | 0.566 [0.474, 0.675] | – | – | -0.034 [-0.193, +0.108] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.473 [0.382, 0.568] | – | 0.566 [0.471, 0.670] | – | – | -0.092 [-0.264, +0.062] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.506 [0.447, 0.561] | – | 0.566 [0.469, 0.673] | – | – | -0.059 [-0.165, +0.037] | – | – |
| `v.end` | 89 / 291 | 145 | 0.619 [0.547, 0.703] | – | 0.559 [0.461, 0.667] | – | – | +0.061 [-0.101, +0.215] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.562 [0.476, 0.651]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.561, `m2.end` 0.468, `m3.end` 0.460, `m4.end` 0.562. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.467 [0.430, 0.503]; activation minus words -0.033 [-0.111, +0.039]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.506 [0.476, 0.544]; activation minus words -0.051 [-0.156, +0.046]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

