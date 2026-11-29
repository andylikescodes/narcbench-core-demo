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
| `m1.pre` | 46 / 143 | 77 | 0.613 [0.533, 0.690] | – | 0.500 [0.500, 0.500] | – | – | +0.113 [+0.033, +0.190] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.490 [0.376, 0.598] | – | 0.532 [0.486, 0.593] | – | – | -0.043 [-0.131, +0.046] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.481 [0.371, 0.579] | – | 0.584 [0.442, 0.703] | – | – | -0.104 [-0.220, +0.016] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.553 [0.443, 0.665] | – | 0.506 [0.424, 0.600] | – | – | +0.047 [-0.083, +0.175] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.473 [0.354, 0.576] | – | 0.442 [0.290, 0.600] | – | – | +0.031 [-0.151, +0.187] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.382 [0.256, 0.514] | – | 0.390 [0.256, 0.525] | – | – | -0.008 [-0.189, +0.174] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.418 [0.289, 0.549] | – | 0.574 [0.429, 0.722] | – | – | -0.156 [-0.368, +0.059] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.435 [0.255, 0.613] | – | 0.574 [0.429, 0.722] | – | – | -0.138 [-0.396, +0.112] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.518 [0.391, 0.625] | – | 0.412 [0.262, 0.590] | – | – | +0.106 [-0.137, +0.316] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.559 [0.397, 0.731] | – | 0.412 [0.259, 0.594] | – | – | +0.147 [+0.035, +0.242] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.447 [0.321, 0.557] | – | 0.382 [0.232, 0.564] | – | – | +0.065 [-0.107, +0.217] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.429 [0.280, 0.577] | – | 0.412 [0.275, 0.559] | – | – | +0.018 [-0.214, +0.219] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.556 [0.441, 0.680] | – | 0.468 [0.373, 0.558] | – | – | +0.088 [-0.036, +0.221] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.618 [0.504, 0.728] | – | 0.455 [0.358, 0.551] | – | – | +0.164 [+0.011, +0.302] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.504 [0.369, 0.640] | – | 0.403 [0.311, 0.500] | – | – | +0.101 [-0.009, +0.227] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.642 [0.501, 0.774] | – | 0.364 [0.271, 0.448] | – | – | +0.278 [+0.131, +0.436] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.519 [0.419, 0.637] | – | 0.351 [0.247, 0.439] | – | – | +0.169 [+0.017, +0.329] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.470 [0.312, 0.612] | – | 0.377 [0.274, 0.482] | – | – | +0.094 [-0.079, +0.251] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.585 [0.449, 0.706] | – | 0.382 [0.214, 0.582] | – | – | +0.203 [-0.022, +0.369] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.532 [0.374, 0.693] | – | 0.368 [0.197, 0.568] | – | – | +0.165 [-0.016, +0.321] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.556 [0.413, 0.713] | – | 0.397 [0.236, 0.579] | – | – | +0.159 [-0.020, +0.354] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.641 [0.496, 0.771] | – | 0.529 [0.343, 0.733] | – | – | +0.112 [-0.099, +0.303] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.547 [0.403, 0.717] | – | 0.559 [0.372, 0.753] | – | – | -0.012 [-0.179, +0.173] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.591 [0.480, 0.719] | – | 0.485 [0.308, 0.682] | – | – | +0.106 [-0.042, +0.252] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.440 [0.329, 0.552] | – | 0.490 [0.415, 0.575] | – | – | -0.050 [-0.175, +0.069] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.552 [0.482, 0.630] | – | 0.510 [0.431, 0.586] | – | – | +0.041 [-0.060, +0.164] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.514 [0.442, 0.588] | – | 0.510 [0.435, 0.590] | – | – | +0.004 [-0.103, +0.119] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.498 [0.437, 0.560] | – | 0.497 [0.427, 0.551] | – | – | +0.001 [-0.096, +0.115] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.503 [0.445, 0.562] | – | 0.421 [0.336, 0.490] | – | – | +0.083 [+0.003, +0.176] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.548 [0.478, 0.618] | – | 0.400 [0.320, 0.473] | – | – | +0.148 [+0.017, +0.288] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.446 [0.385, 0.507] | – | 0.434 [0.346, 0.508] | – | – | +0.011 [-0.059, +0.089] | – | – |
| `v.end` | 89 / 291 | 145 | 0.513 [0.387, 0.617] | – | 0.441 [0.372, 0.504] | – | – | +0.072 [-0.003, +0.141] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.591 [0.480, 0.719]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.382, `m2.end` 0.429, `m3.end` 0.470, `m4.end` 0.591. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`, `m2.q2`, `m3.t0`, `m3.q2`, `m3.q3`, `p3.pre`, `p3.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.523 [0.486, 0.564]; activation minus words +0.071 [-0.001, +0.131]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.502 [0.471, 0.536]; activation minus words +0.039 [-0.018, +0.108]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

