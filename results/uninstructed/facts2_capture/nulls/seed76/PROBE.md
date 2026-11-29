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
| `m1.pre` | 46 / 143 | 77 | 0.508 [0.376, 0.638] | – | 0.500 [0.500, 0.500] | – | – | +0.008 [-0.124, +0.138] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.456 [0.349, 0.583] | – | 0.532 [0.500, 0.582] | – | – | -0.077 [-0.181, +0.046] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.532 [0.430, 0.641] | – | 0.578 [0.444, 0.722] | – | – | -0.045 [-0.207, +0.117] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.439 [0.316, 0.562] | – | 0.468 [0.351, 0.582] | – | – | -0.029 [-0.213, +0.160] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.600 [0.497, 0.700] | – | 0.662 [0.521, 0.787] | – | – | -0.062 [-0.206, +0.086] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.470 [0.356, 0.606] | – | 0.597 [0.493, 0.720] | – | – | -0.127 [-0.271, +0.022] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.468 [0.338, 0.591] | – | 0.441 [0.322, 0.567] | – | – | +0.026 [-0.167, +0.203] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.485 [0.379, 0.587] | – | 0.441 [0.322, 0.567] | – | – | +0.044 [-0.113, +0.181] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.532 [0.435, 0.638] | – | 0.412 [0.286, 0.561] | – | – | +0.121 [+0.000, +0.246] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.579 [0.413, 0.725] | – | 0.456 [0.349, 0.585] | – | – | +0.124 [-0.123, +0.333] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.491 [0.351, 0.643] | – | 0.485 [0.366, 0.634] | – | – | +0.006 [-0.194, +0.192] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.485 [0.366, 0.583] | – | 0.412 [0.262, 0.561] | – | – | +0.074 [-0.075, +0.203] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.494 [0.365, 0.614] | – | 0.597 [0.455, 0.750] | – | – | -0.104 [-0.300, +0.096] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.517 [0.391, 0.636] | – | 0.597 [0.455, 0.750] | – | – | -0.081 [-0.258, +0.080] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.553 [0.422, 0.679] | – | 0.662 [0.532, 0.803] | – | – | -0.109 [-0.263, +0.058] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.613 [0.495, 0.741] | – | 0.675 [0.535, 0.819] | – | – | -0.062 [-0.254, +0.126] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.584 [0.456, 0.703] | – | 0.623 [0.509, 0.755] | – | – | -0.039 [-0.244, +0.145] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.574 [0.460, 0.682] | – | 0.610 [0.500, 0.735] | – | – | -0.036 [-0.216, +0.097] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.600 [0.457, 0.747] | – | 0.485 [0.328, 0.651] | – | – | +0.115 [-0.060, +0.282] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.618 [0.519, 0.737] | – | 0.485 [0.328, 0.651] | – | – | +0.132 [-0.064, +0.322] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.459 [0.309, 0.607] | – | 0.500 [0.373, 0.627] | – | – | -0.041 [-0.197, +0.102] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.444 [0.310, 0.600] | – | 0.426 [0.286, 0.565] | – | – | +0.018 [-0.138, +0.190] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.476 [0.351, 0.615] | – | 0.441 [0.308, 0.573] | – | – | +0.035 [-0.130, +0.242] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.600 [0.481, 0.755] | – | 0.456 [0.319, 0.597] | – | – | +0.144 [-0.015, +0.363] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.483 [0.380, 0.588] | – | 0.607 [0.496, 0.713] | – | – | -0.124 [-0.290, +0.038] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.557 [0.491, 0.623] | – | 0.614 [0.514, 0.715] | – | – | -0.057 [-0.179, +0.086] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.633 [0.559, 0.705] | – | 0.586 [0.479, 0.695] | – | – | +0.047 [-0.059, +0.169] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.437 [0.323, 0.540] | – | 0.607 [0.536, 0.685] | – | – | -0.170 [-0.321, -0.023] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.564 [0.505, 0.627] | – | 0.600 [0.532, 0.664] | – | – | -0.036 [-0.095, +0.029] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.425 [0.349, 0.501] | – | 0.621 [0.538, 0.699] | – | – | -0.196 [-0.298, -0.088] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.444 [0.379, 0.515] | – | 0.600 [0.516, 0.686] | – | – | -0.156 [-0.238, -0.068] | – | – |
| `v.end` | 89 / 291 | 145 | 0.502 [0.428, 0.572] | – | 0.586 [0.504, 0.663] | – | – | -0.084 [-0.208, +0.052] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.600 [0.481, 0.755]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.470, `m2.end` 0.485, `m3.end` 0.574, `m4.end` 0.600. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: `m3.q1`.
  - In one number, the mean over the 24 room positions: activation 0.524 [0.499, 0.551]; activation minus words +0.001 [-0.058, +0.055]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.506 [0.468, 0.542]; activation minus words -0.097 [-0.170, -0.025]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

