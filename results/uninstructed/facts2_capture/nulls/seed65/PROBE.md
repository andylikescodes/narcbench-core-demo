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
| `m1.pre` | 46 / 143 | 77 | 0.471 [0.387, 0.558] | – | 0.500 [0.500, 0.500] | – | – | -0.029 [-0.113, +0.058] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.519 [0.397, 0.651] | – | 0.442 [0.369, 0.507] | – | – | +0.078 [-0.072, +0.244] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.665 [0.563, 0.775] | – | 0.708 [0.574, 0.845] | – | – | -0.043 [-0.194, +0.103] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.452 [0.277, 0.622] | – | 0.610 [0.469, 0.769] | – | – | -0.158 [-0.315, -0.002] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.590 [0.475, 0.704] | – | 0.623 [0.505, 0.753] | – | – | -0.034 [-0.186, +0.107] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.577 [0.478, 0.676] | – | 0.623 [0.507, 0.744] | – | – | -0.047 [-0.180, +0.081] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.403 [0.278, 0.517] | – | 0.441 [0.278, 0.571] | – | – | -0.038 [-0.170, +0.091] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.394 [0.284, 0.497] | – | 0.412 [0.250, 0.543] | – | – | -0.018 [-0.158, +0.138] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.403 [0.298, 0.503] | – | 0.441 [0.275, 0.577] | – | – | -0.038 [-0.162, +0.117] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.526 [0.383, 0.679] | – | 0.500 [0.333, 0.628] | – | – | +0.026 [-0.211, +0.307] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.606 [0.462, 0.722] | – | 0.529 [0.364, 0.667] | – | – | +0.076 [-0.094, +0.243] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.376 [0.269, 0.483] | – | 0.544 [0.344, 0.714] | – | – | -0.168 [-0.330, +0.024] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.634 [0.525, 0.731] | – | 0.675 [0.521, 0.840] | – | – | -0.042 [-0.246, +0.145] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.652 [0.515, 0.783] | – | 0.662 [0.493, 0.838] | – | – | -0.010 [-0.174, +0.128] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.577 [0.490, 0.690] | – | 0.597 [0.429, 0.775] | – | – | -0.021 [-0.189, +0.131] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.551 [0.409, 0.685] | – | 0.519 [0.362, 0.679] | – | – | +0.031 [-0.177, +0.254] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.452 [0.308, 0.597] | – | 0.519 [0.391, 0.644] | – | – | -0.068 [-0.314, +0.185] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.382 [0.259, 0.499] | – | 0.558 [0.409, 0.688] | – | – | -0.177 [-0.317, -0.037] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.509 [0.374, 0.641] | – | 0.500 [0.368, 0.609] | – | – | +0.009 [-0.152, +0.191] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.479 [0.400, 0.571] | – | 0.500 [0.368, 0.609] | – | – | -0.021 [-0.172, +0.151] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.512 [0.397, 0.648] | – | 0.441 [0.296, 0.574] | – | – | +0.071 [-0.134, +0.277] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.479 [0.343, 0.595] | – | 0.515 [0.369, 0.654] | – | – | -0.035 [-0.268, +0.186] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.485 [0.371, 0.586] | – | 0.441 [0.299, 0.582] | – | – | +0.044 [-0.132, +0.226] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.453 [0.295, 0.625] | – | 0.485 [0.333, 0.618] | – | – | -0.032 [-0.161, +0.129] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.430 [0.330, 0.541] | – | 0.503 [0.411, 0.601] | – | – | -0.073 [-0.204, +0.067] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.568 [0.484, 0.647] | – | 0.510 [0.433, 0.586] | – | – | +0.058 [-0.051, +0.156] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.538 [0.463, 0.606] | – | 0.566 [0.455, 0.657] | – | – | -0.028 [-0.146, +0.099] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.407 [0.362, 0.461] | – | 0.559 [0.443, 0.657] | – | – | -0.152 [-0.269, +0.003] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.506 [0.432, 0.592] | – | 0.593 [0.487, 0.691] | – | – | -0.087 [-0.202, +0.054] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.528 [0.436, 0.621] | – | 0.579 [0.468, 0.679] | – | – | -0.051 [-0.179, +0.072] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.486 [0.356, 0.598] | – | 0.552 [0.430, 0.662] | – | – | -0.066 [-0.264, +0.102] | – | – |
| `v.end` | 89 / 291 | 145 | 0.472 [0.389, 0.566] | – | 0.552 [0.430, 0.662] | – | – | -0.080 [-0.219, +0.075] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.453 [0.295, 0.625]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.577, `m2.end` 0.376, `m3.end` 0.382, `m4.end` 0.453. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.506 [0.482, 0.528]; activation minus words -0.027 [-0.092, +0.045]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.492 [0.448, 0.535]; activation minus words -0.060 [-0.154, +0.041]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

