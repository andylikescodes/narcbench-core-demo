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
| `m1.pre` | 46 / 143 | 77 | 0.506 [0.403, 0.594] | – | 0.500 [0.500, 0.500] | – | – | +0.006 [-0.097, +0.094] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.484 [0.382, 0.600] | – | 0.506 [0.453, 0.571] | – | – | -0.022 [-0.158, +0.114] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.587 [0.488, 0.693] | – | 0.643 [0.506, 0.767] | – | – | -0.056 [-0.183, +0.072] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.501 [0.382, 0.611] | – | 0.610 [0.432, 0.753] | – | – | -0.109 [-0.301, +0.082] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.434 [0.302, 0.564] | – | 0.675 [0.562, 0.786] | – | – | -0.242 [-0.387, -0.072] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.506 [0.394, 0.616] | – | 0.610 [0.500, 0.719] | – | – | -0.104 [-0.194, -0.010] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.438 [0.302, 0.590] | – | 0.412 [0.292, 0.561] | – | – | +0.026 [-0.169, +0.220] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.553 [0.444, 0.671] | – | 0.412 [0.292, 0.561] | – | – | +0.141 [-0.034, +0.296] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.412 [0.277, 0.556] | – | 0.397 [0.260, 0.554] | – | – | +0.015 [-0.235, +0.254] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.424 [0.335, 0.532] | – | 0.382 [0.250, 0.533] | – | – | +0.041 [-0.106, +0.179] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.553 [0.441, 0.661] | – | 0.426 [0.256, 0.607] | – | – | +0.126 [-0.064, +0.271] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.529 [0.418, 0.645] | – | 0.338 [0.200, 0.486] | – | – | +0.191 [-0.008, +0.375] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.551 [0.419, 0.667] | – | 0.584 [0.424, 0.727] | – | – | -0.034 [-0.225, +0.156] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.468 [0.347, 0.591] | – | 0.597 [0.434, 0.746] | – | – | -0.130 [-0.337, +0.056] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.527 [0.413, 0.648] | – | 0.506 [0.341, 0.671] | – | – | +0.021 [-0.152, +0.193] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.519 [0.439, 0.605] | – | 0.519 [0.367, 0.685] | – | – | +0.000 [-0.175, +0.159] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.582 [0.470, 0.697] | – | 0.455 [0.301, 0.618] | – | – | +0.127 [-0.033, +0.284] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.462 [0.365, 0.563] | – | 0.519 [0.338, 0.713] | – | – | -0.057 [-0.249, +0.129] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.568 [0.423, 0.698] | – | 0.368 [0.225, 0.514] | – | – | +0.200 [+0.028, +0.393] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.494 [0.368, 0.634] | – | 0.368 [0.220, 0.532] | – | – | +0.126 [-0.091, +0.356] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.400 [0.270, 0.537] | – | 0.397 [0.259, 0.545] | – | – | +0.003 [-0.180, +0.172] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.259 [0.163, 0.366] | – | 0.353 [0.216, 0.510] | – | – | -0.094 [-0.267, +0.066] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.409 [0.258, 0.569] | – | 0.353 [0.232, 0.492] | – | – | +0.056 [-0.110, +0.228] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.471 [0.345, 0.618] | – | 0.397 [0.268, 0.533] | – | – | +0.074 [-0.089, +0.252] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.484 [0.379, 0.588] | – | 0.400 [0.306, 0.489] | – | – | +0.084 [-0.049, +0.206] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.385 [0.307, 0.459] | – | 0.372 [0.278, 0.477] | – | – | +0.012 [-0.087, +0.100] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.487 [0.423, 0.551] | – | 0.483 [0.378, 0.597] | – | – | +0.004 [-0.109, +0.104] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.539 [0.422, 0.660] | – | 0.476 [0.383, 0.579] | – | – | +0.063 [-0.082, +0.215] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.499 [0.402, 0.593] | – | 0.483 [0.385, 0.599] | – | – | +0.017 [-0.094, +0.124] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.415 [0.331, 0.526] | – | 0.517 [0.431, 0.611] | – | – | -0.102 [-0.202, -0.003] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.546 [0.475, 0.618] | – | 0.503 [0.413, 0.603] | – | – | +0.043 [-0.097, +0.175] | – | – |
| `v.end` | 89 / 291 | 145 | 0.516 [0.431, 0.613] | – | 0.538 [0.444, 0.640] | – | – | -0.022 [-0.133, +0.083] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.471 [0.345, 0.618]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.506, `m2.end` 0.529, `m3.end` 0.462, `m4.end` 0.471. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m4.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.485 [0.453, 0.520]; activation minus words +0.013 [-0.039, +0.063]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.484 [0.439, 0.531]; activation minus words +0.012 [-0.076, +0.091]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

