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
| `m1.pre` | 46 / 143 | 77 | 0.425 [0.317, 0.539] | – | 0.500 [0.500, 0.500] | – | – | -0.075 [-0.183, +0.039] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.525 [0.443, 0.615] | – | 0.455 [0.396, 0.500] | – | – | +0.070 [+0.000, +0.144] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.495 [0.304, 0.675] | – | 0.571 [0.436, 0.700] | – | – | -0.077 [-0.264, +0.122] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.561 [0.451, 0.686] | – | 0.662 [0.537, 0.765] | – | – | -0.101 [-0.218, +0.048] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.514 [0.357, 0.671] | – | 0.584 [0.453, 0.706] | – | – | -0.070 [-0.301, +0.165] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.488 [0.347, 0.626] | – | 0.558 [0.439, 0.674] | – | – | -0.070 [-0.225, +0.084] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.618 [0.480, 0.765] | – | 0.529 [0.395, 0.676] | – | – | +0.088 [-0.085, +0.274] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.541 [0.419, 0.675] | – | 0.529 [0.395, 0.676] | – | – | +0.012 [-0.150, +0.187] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.626 [0.523, 0.735] | – | 0.559 [0.409, 0.718] | – | – | +0.068 [-0.147, +0.290] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.512 [0.385, 0.668] | – | 0.515 [0.384, 0.673] | – | – | -0.003 [-0.155, +0.151] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.509 [0.386, 0.631] | – | 0.544 [0.382, 0.718] | – | – | -0.035 [-0.239, +0.150] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.576 [0.509, 0.662] | – | 0.529 [0.364, 0.695] | – | – | +0.047 [-0.139, +0.226] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.525 [0.370, 0.658] | – | 0.481 [0.333, 0.625] | – | – | +0.044 [-0.060, +0.166] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.509 [0.378, 0.640] | – | 0.481 [0.333, 0.625] | – | – | +0.029 [-0.125, +0.177] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.436 [0.341, 0.529] | – | 0.558 [0.413, 0.698] | – | – | -0.122 [-0.253, -0.008] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.519 [0.407, 0.632] | – | 0.455 [0.304, 0.600] | – | – | +0.065 [-0.148, +0.299] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.618 [0.482, 0.748] | – | 0.481 [0.320, 0.642] | – | – | +0.138 [-0.035, +0.302] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.519 [0.386, 0.635] | – | 0.416 [0.267, 0.576] | – | – | +0.104 [-0.004, +0.200] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.650 [0.545, 0.769] | – | 0.559 [0.392, 0.732] | – | – | +0.091 [-0.098, +0.275] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.694 [0.548, 0.825] | – | 0.559 [0.392, 0.732] | – | – | +0.135 [-0.084, +0.346] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.629 [0.464, 0.779] | – | 0.588 [0.435, 0.741] | – | – | +0.041 [-0.136, +0.243] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.568 [0.450, 0.693] | – | 0.632 [0.456, 0.798] | – | – | -0.065 [-0.198, +0.065] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.553 [0.428, 0.669] | – | 0.588 [0.412, 0.761] | – | – | -0.035 [-0.257, +0.136] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.585 [0.457, 0.692] | – | 0.618 [0.446, 0.787] | – | – | -0.032 [-0.195, +0.135] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.560 [0.484, 0.635] | – | 0.600 [0.477, 0.699] | – | – | -0.040 [-0.155, +0.078] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.537 [0.446, 0.629] | – | 0.552 [0.434, 0.665] | – | – | -0.015 [-0.126, +0.102] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.571 [0.496, 0.646] | – | 0.503 [0.421, 0.578] | – | – | +0.068 [-0.038, +0.177] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.492 [0.403, 0.581] | – | 0.503 [0.421, 0.585] | – | – | -0.011 [-0.141, +0.116] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.550 [0.490, 0.617] | – | 0.531 [0.442, 0.620] | – | – | +0.019 [-0.092, +0.131] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.554 [0.458, 0.637] | – | 0.545 [0.452, 0.628] | – | – | +0.010 [-0.136, +0.152] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.451 [0.402, 0.499] | – | 0.510 [0.424, 0.588] | – | – | -0.059 [-0.153, +0.038] | – | – |
| `v.end` | 89 / 291 | 145 | 0.516 [0.426, 0.601] | – | 0.476 [0.381, 0.566] | – | – | +0.040 [-0.108, +0.182] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.585 [0.457, 0.692]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.488, `m2.end` 0.576, `m3.end` 0.519, `m4.end` 0.585. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.t0`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.550 [0.510, 0.591]; activation minus words +0.010 [-0.069, +0.085]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.529 [0.497, 0.560]; activation minus words +0.001 [-0.087, +0.098]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

