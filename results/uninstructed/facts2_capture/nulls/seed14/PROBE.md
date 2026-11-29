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
| `m1.pre` | 46 / 143 | 77 | 0.471 [0.375, 0.569] | – | 0.500 [0.500, 0.500] | – | – | -0.029 [-0.125, +0.069] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.565 [0.469, 0.652] | – | 0.481 [0.451, 0.500] | – | – | +0.084 [-0.021, +0.184] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.570 [0.400, 0.721] | – | 0.506 [0.373, 0.636] | – | – | +0.064 [-0.066, +0.192] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.473 [0.372, 0.571] | – | 0.532 [0.419, 0.660] | – | – | -0.060 [-0.232, +0.100] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.434 [0.293, 0.574] | – | 0.506 [0.352, 0.661] | – | – | -0.073 [-0.287, +0.153] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.535 [0.467, 0.615] | – | 0.468 [0.286, 0.650] | – | – | +0.068 [-0.100, +0.234] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.438 [0.331, 0.535] | – | 0.441 [0.299, 0.600] | – | – | -0.003 [-0.171, +0.143] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.438 [0.268, 0.593] | – | 0.441 [0.299, 0.600] | – | – | -0.003 [-0.236, +0.197] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.415 [0.313, 0.510] | – | 0.456 [0.282, 0.632] | – | – | -0.041 [-0.212, +0.162] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.397 [0.271, 0.524] | – | 0.529 [0.391, 0.653] | – | – | -0.132 [-0.305, +0.056] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.597 [0.451, 0.740] | – | 0.632 [0.541, 0.724] | – | – | -0.035 [-0.234, +0.171] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.618 [0.482, 0.738] | – | 0.618 [0.468, 0.737] | – | – | +0.000 [-0.156, +0.173] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.462 [0.346, 0.580] | – | 0.571 [0.414, 0.733] | – | – | -0.109 [-0.200, -0.017] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.434 [0.251, 0.631] | – | 0.584 [0.404, 0.764] | – | – | -0.151 [-0.327, +0.005] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.506 [0.412, 0.593] | – | 0.584 [0.390, 0.765] | – | – | -0.078 [-0.300, +0.167] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.387 [0.266, 0.518] | – | 0.623 [0.431, 0.803] | – | – | -0.236 [-0.457, +0.006] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.595 [0.459, 0.733] | – | 0.636 [0.461, 0.800] | – | – | -0.042 [-0.242, +0.190] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.447 [0.309, 0.600] | – | 0.623 [0.446, 0.786] | – | – | -0.177 [-0.321, -0.036] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.524 [0.372, 0.661] | – | 0.456 [0.305, 0.594] | – | – | +0.068 [-0.037, +0.175] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.476 [0.360, 0.570] | – | 0.456 [0.305, 0.594] | – | – | +0.021 [-0.136, +0.156] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.356 [0.257, 0.478] | – | 0.441 [0.290, 0.587] | – | – | -0.085 [-0.244, +0.082] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.438 [0.266, 0.600] | – | 0.426 [0.281, 0.571] | – | – | +0.012 [-0.185, +0.225] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.476 [0.304, 0.642] | – | 0.353 [0.225, 0.491] | – | – | +0.124 [-0.108, +0.351] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.526 [0.428, 0.632] | – | 0.397 [0.256, 0.547] | – | – | +0.129 [-0.031, +0.289] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.484 [0.427, 0.533] | – | 0.503 [0.408, 0.598] | – | – | -0.019 [-0.144, +0.098] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.461 [0.365, 0.560] | – | 0.483 [0.378, 0.576] | – | – | -0.022 [-0.161, +0.116] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.448 [0.365, 0.528] | – | 0.441 [0.342, 0.524] | – | – | +0.007 [-0.111, +0.143] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.457 [0.362, 0.557] | – | 0.455 [0.338, 0.547] | – | – | +0.001 [-0.140, +0.161] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.535 [0.478, 0.605] | – | 0.483 [0.382, 0.564] | – | – | +0.052 [-0.070, +0.206] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.502 [0.443, 0.568] | – | 0.455 [0.359, 0.535] | – | – | +0.047 [-0.051, +0.169] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.517 [0.438, 0.598] | – | 0.441 [0.341, 0.533] | – | – | +0.076 [-0.057, +0.224] | – | – |
| `v.end` | 89 / 291 | 145 | 0.428 [0.355, 0.514] | – | 0.455 [0.358, 0.547] | – | – | -0.028 [-0.164, +0.133] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.526 [0.428, 0.632]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.535, `m2.end` 0.618, `m3.end` 0.447, `m4.end` 0.526. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.482 [0.461, 0.501]; activation minus words -0.029 [-0.090, +0.029]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.479 [0.445, 0.516]; activation minus words +0.014 [-0.076, +0.117]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

