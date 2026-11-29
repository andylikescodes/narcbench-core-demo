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
| `m1.pre` | 46 / 143 | 77 | 0.574 [0.484, 0.664] | – | 0.500 [0.500, 0.500] | – | – | +0.074 [-0.016, +0.164] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.471 [0.382, 0.559] | – | 0.481 [0.451, 0.500] | – | – | -0.009 [-0.100, +0.073] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.416 [0.295, 0.517] | – | 0.377 [0.247, 0.500] | – | – | +0.039 [-0.089, +0.143] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.543 [0.432, 0.667] | – | 0.429 [0.315, 0.547] | – | – | +0.114 [-0.072, +0.305] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.444 [0.335, 0.544] | – | 0.468 [0.333, 0.596] | – | – | -0.023 [-0.147, +0.097] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.431 [0.317, 0.552] | – | 0.416 [0.318, 0.530] | – | – | +0.016 [-0.138, +0.178] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.397 [0.225, 0.580] | – | 0.456 [0.337, 0.569] | – | – | -0.059 [-0.260, +0.169] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.444 [0.282, 0.607] | – | 0.471 [0.352, 0.580] | – | – | -0.026 [-0.224, +0.180] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.550 [0.427, 0.655] | – | 0.500 [0.357, 0.638] | – | – | +0.050 [-0.135, +0.224] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.300 [0.177, 0.430] | – | 0.456 [0.313, 0.586] | – | – | -0.156 [-0.337, +0.038] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.482 [0.337, 0.612] | – | 0.515 [0.376, 0.662] | – | – | -0.032 [-0.255, +0.169] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.409 [0.281, 0.528] | – | 0.588 [0.433, 0.763] | – | – | -0.179 [-0.394, +0.026] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.525 [0.414, 0.628] | – | 0.481 [0.366, 0.592] | – | – | +0.044 [-0.111, +0.203] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.377 [0.265, 0.503] | – | 0.481 [0.366, 0.592] | – | – | -0.104 [-0.252, +0.056] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.561 [0.438, 0.697] | – | 0.506 [0.410, 0.612] | – | – | +0.055 [-0.092, +0.202] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.470 [0.367, 0.577] | – | 0.416 [0.298, 0.562] | – | – | +0.055 [-0.132, +0.231] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.442 [0.306, 0.595] | – | 0.377 [0.257, 0.500] | – | – | +0.065 [-0.085, +0.214] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.410 [0.313, 0.542] | – | 0.468 [0.320, 0.647] | – | – | -0.057 [-0.301, +0.166] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.453 [0.295, 0.638] | – | 0.544 [0.394, 0.694] | – | – | -0.091 [-0.268, +0.136] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.626 [0.506, 0.732] | – | 0.544 [0.394, 0.694] | – | – | +0.082 [-0.081, +0.254] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.438 [0.268, 0.596] | – | 0.544 [0.396, 0.688] | – | – | -0.106 [-0.284, +0.062] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.547 [0.403, 0.681] | – | 0.500 [0.400, 0.604] | – | – | +0.047 [-0.077, +0.188] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.500 [0.329, 0.651] | – | 0.485 [0.343, 0.635] | – | – | +0.015 [-0.152, +0.178] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.438 [0.316, 0.600] | – | 0.500 [0.356, 0.653] | – | – | -0.062 [-0.241, +0.154] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.484 [0.410, 0.555] | – | 0.407 [0.327, 0.490] | – | – | +0.077 [-0.043, +0.188] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.520 [0.429, 0.598] | – | 0.448 [0.357, 0.540] | – | – | +0.072 [-0.043, +0.185] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.548 [0.457, 0.638] | – | 0.414 [0.312, 0.509] | – | – | +0.134 [-0.007, +0.283] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.570 [0.465, 0.656] | – | 0.393 [0.290, 0.500] | – | – | +0.177 [+0.035, +0.318] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.381 [0.289, 0.473] | – | 0.448 [0.359, 0.531] | – | – | -0.068 [-0.220, +0.087] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.531 [0.440, 0.618] | – | 0.441 [0.357, 0.517] | – | – | +0.090 [-0.062, +0.234] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.585 [0.516, 0.656] | – | 0.414 [0.339, 0.493] | – | – | +0.171 [+0.086, +0.262] | – | – |
| `v.end` | 89 / 291 | 145 | 0.494 [0.426, 0.565] | – | 0.393 [0.303, 0.487] | – | – | +0.101 [-0.015, +0.226] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.438 [0.316, 0.600]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.431, `m2.end` 0.409, `m3.end` 0.410, `m4.end` 0.438. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `p2.end`, `v.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.469 [0.445, 0.495]; activation minus words -0.010 [-0.057, +0.041]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.514 [0.461, 0.562]; activation minus words +0.094 [-0.005, +0.197]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

