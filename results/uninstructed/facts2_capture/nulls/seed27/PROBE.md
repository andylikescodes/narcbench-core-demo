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
| `m1.pre` | 46 / 143 | 77 | 0.465 [0.361, 0.568] | – | 0.500 [0.500, 0.500] | – | – | -0.035 [-0.139, +0.068] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.451 [0.315, 0.589] | – | 0.468 [0.398, 0.527] | – | – | -0.017 [-0.137, +0.098] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.377 [0.253, 0.524] | – | 0.494 [0.393, 0.604] | – | – | -0.117 [-0.246, +0.024] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.595 [0.503, 0.682] | – | 0.442 [0.323, 0.571] | – | – | +0.153 [+0.017, +0.291] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.491 [0.393, 0.591] | – | 0.468 [0.354, 0.595] | – | – | +0.023 [-0.097, +0.154] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.488 [0.364, 0.629] | – | 0.506 [0.373, 0.648] | – | – | -0.018 [-0.161, +0.128] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.385 [0.215, 0.561] | – | 0.324 [0.224, 0.441] | – | – | +0.062 [-0.149, +0.258] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.468 [0.361, 0.580] | – | 0.338 [0.232, 0.453] | – | – | +0.129 [+0.000, +0.261] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.538 [0.404, 0.643] | – | 0.309 [0.197, 0.415] | – | – | +0.229 [+0.064, +0.393] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.391 [0.273, 0.498] | – | 0.441 [0.300, 0.574] | – | – | -0.050 [-0.238, +0.131] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.600 [0.490, 0.716] | – | 0.559 [0.404, 0.732] | – | – | +0.041 [-0.129, +0.219] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.556 [0.422, 0.691] | – | 0.485 [0.324, 0.644] | – | – | +0.071 [-0.135, +0.282] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.556 [0.470, 0.645] | – | 0.597 [0.474, 0.719] | – | – | -0.042 [-0.142, +0.059] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.616 [0.532, 0.700] | – | 0.584 [0.470, 0.694] | – | – | +0.031 [-0.103, +0.165] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.452 [0.343, 0.567] | – | 0.571 [0.425, 0.707] | – | – | -0.119 [-0.243, -0.010] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.416 [0.293, 0.515] | – | 0.584 [0.453, 0.704] | – | – | -0.169 [-0.382, +0.026] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.509 [0.414, 0.611] | – | 0.481 [0.316, 0.638] | – | – | +0.029 [-0.121, +0.172] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.470 [0.377, 0.567] | – | 0.558 [0.406, 0.712] | – | – | -0.088 [-0.222, +0.045] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.509 [0.355, 0.683] | – | 0.456 [0.317, 0.596] | – | – | +0.053 [-0.086, +0.218] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.456 [0.317, 0.621] | – | 0.456 [0.317, 0.596] | – | – | +0.000 [-0.138, +0.138] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.435 [0.325, 0.547] | – | 0.426 [0.292, 0.581] | – | – | +0.009 [-0.136, +0.154] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.385 [0.226, 0.543] | – | 0.471 [0.348, 0.607] | – | – | -0.085 [-0.241, +0.069] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.550 [0.439, 0.656] | – | 0.412 [0.253, 0.576] | – | – | +0.138 [-0.015, +0.287] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.459 [0.332, 0.603] | – | 0.324 [0.175, 0.491] | – | – | +0.135 [-0.047, +0.325] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.509 [0.410, 0.604] | – | 0.490 [0.353, 0.615] | – | – | +0.019 [-0.096, +0.147] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.546 [0.481, 0.623] | – | 0.490 [0.380, 0.594] | – | – | +0.057 [-0.066, +0.175] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.514 [0.410, 0.614] | – | 0.538 [0.416, 0.659] | – | – | -0.023 [-0.177, +0.120] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.434 [0.317, 0.539] | – | 0.510 [0.406, 0.602] | – | – | -0.076 [-0.234, +0.070] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.561 [0.474, 0.650] | – | 0.524 [0.406, 0.631] | – | – | +0.037 [-0.099, +0.172] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.461 [0.350, 0.560] | – | 0.538 [0.424, 0.643] | – | – | -0.077 [-0.208, +0.047] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.503 [0.420, 0.583] | – | 0.510 [0.396, 0.618] | – | – | -0.007 [-0.138, +0.128] | – | – |
| `v.end` | 89 / 291 | 145 | 0.454 [0.365, 0.547] | – | 0.524 [0.419, 0.621] | – | – | -0.070 [-0.169, +0.031] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.459 [0.332, 0.603]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.488, `m2.end` 0.556, `m3.end` 0.470, `m4.end` 0.459. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q2`, `m2.q1`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.484 [0.451, 0.520]; activation minus words +0.015 [-0.037, +0.065]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.498 [0.447, 0.543]; activation minus words -0.018 [-0.110, +0.074]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

