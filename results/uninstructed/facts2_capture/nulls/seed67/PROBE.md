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
| `m1.pre` | 46 / 143 | 77 | 0.527 [0.404, 0.628] | – | 0.500 [0.500, 0.500] | – | – | +0.027 [-0.096, +0.128] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.506 [0.421, 0.586] | – | 0.506 [0.481, 0.539] | – | – | +0.000 [-0.088, +0.079] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.509 [0.436, 0.592] | – | 0.468 [0.335, 0.615] | – | – | +0.042 [-0.121, +0.215] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.460 [0.334, 0.591] | – | 0.481 [0.358, 0.591] | – | – | -0.021 [-0.153, +0.099] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.574 [0.465, 0.696] | – | 0.442 [0.333, 0.554] | – | – | +0.132 [+0.054, +0.224] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.530 [0.359, 0.690] | – | 0.403 [0.267, 0.529] | – | – | +0.127 [-0.034, +0.264] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.365 [0.265, 0.477] | – | 0.441 [0.284, 0.590] | – | – | -0.076 [-0.264, +0.085] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.344 [0.224, 0.472] | – | 0.441 [0.284, 0.590] | – | – | -0.097 [-0.282, +0.097] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.471 [0.326, 0.616] | – | 0.338 [0.225, 0.451] | – | – | +0.132 [-0.037, +0.299] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.509 [0.359, 0.670] | – | 0.426 [0.273, 0.597] | – | – | +0.082 [-0.138, +0.289] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.409 [0.273, 0.575] | – | 0.353 [0.193, 0.531] | – | – | +0.056 [-0.177, +0.291] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.503 [0.377, 0.632] | – | 0.338 [0.204, 0.465] | – | – | +0.165 [-0.007, +0.367] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.509 [0.376, 0.631] | – | 0.545 [0.426, 0.653] | – | – | -0.036 [-0.200, +0.149] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.379 [0.277, 0.500] | – | 0.532 [0.400, 0.648] | – | – | -0.153 [-0.280, -0.027] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.514 [0.388, 0.636] | – | 0.545 [0.453, 0.638] | – | – | -0.031 [-0.171, +0.108] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.410 [0.286, 0.543] | – | 0.519 [0.400, 0.640] | – | – | -0.109 [-0.248, +0.029] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.429 [0.305, 0.566] | – | 0.506 [0.338, 0.657] | – | – | -0.078 [-0.274, +0.155] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.530 [0.408, 0.637] | – | 0.558 [0.400, 0.695] | – | – | -0.029 [-0.190, +0.153] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.362 [0.255, 0.464] | – | 0.426 [0.255, 0.569] | – | – | -0.065 [-0.186, +0.100] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.306 [0.216, 0.385] | – | 0.426 [0.255, 0.569] | – | – | -0.121 [-0.241, +0.030] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.547 [0.373, 0.688] | – | 0.397 [0.226, 0.514] | – | – | +0.150 [+0.005, +0.312] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.518 [0.410, 0.633] | – | 0.441 [0.306, 0.557] | – | – | +0.076 [-0.052, +0.267] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.556 [0.410, 0.689] | – | 0.471 [0.367, 0.547] | – | – | +0.085 [-0.047, +0.215] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.553 [0.440, 0.659] | – | 0.515 [0.375, 0.641] | – | – | +0.038 [-0.112, +0.182] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.491 [0.424, 0.554] | – | 0.483 [0.411, 0.559] | – | – | +0.008 [-0.077, +0.092] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.601 [0.525, 0.681] | – | 0.483 [0.385, 0.585] | – | – | +0.119 [+0.010, +0.220] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.588 [0.534, 0.644] | – | 0.545 [0.452, 0.640] | – | – | +0.043 [-0.039, +0.134] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.446 [0.326, 0.548] | – | 0.503 [0.402, 0.610] | – | – | -0.058 [-0.212, +0.077] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.501 [0.422, 0.587] | – | 0.510 [0.397, 0.632] | – | – | -0.010 [-0.154, +0.148] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.451 [0.387, 0.511] | – | 0.469 [0.366, 0.589] | – | – | -0.018 [-0.177, +0.114] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.481 [0.408, 0.550] | – | 0.462 [0.361, 0.581] | – | – | +0.019 [-0.124, +0.150] | – | – |
| `v.end` | 89 / 291 | 145 | 0.444 [0.350, 0.547] | – | 0.483 [0.394, 0.575] | – | – | -0.039 [-0.168, +0.094] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.553 [0.440, 0.659]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.530, `m2.end` 0.503, `m3.end` 0.530, `m4.end` 0.553. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q3`, `m4.q1`, `p1.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.472 [0.450, 0.496]; activation minus words +0.012 [-0.041, +0.075]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.500 [0.465, 0.533]; activation minus words +0.008 [-0.082, +0.092]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

