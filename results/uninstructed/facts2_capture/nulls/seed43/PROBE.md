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
| `m1.pre` | 46 / 143 | 77 | 0.526 [0.433, 0.636] | – | 0.500 [0.500, 0.500] | – | – | +0.026 [-0.067, +0.136] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.587 [0.487, 0.676] | – | 0.532 [0.471, 0.603] | – | – | +0.055 [-0.029, +0.131] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.487 [0.366, 0.626] | – | 0.448 [0.315, 0.592] | – | – | +0.039 [-0.077, +0.172] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.512 [0.362, 0.652] | – | 0.442 [0.328, 0.586] | – | – | +0.070 [-0.143, +0.280] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.455 [0.318, 0.600] | – | 0.468 [0.346, 0.583] | – | – | -0.013 [-0.155, +0.147] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.421 [0.280, 0.576] | – | 0.416 [0.281, 0.565] | – | – | +0.005 [-0.126, +0.127] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.553 [0.436, 0.687] | – | 0.559 [0.426, 0.679] | – | – | -0.006 [-0.159, +0.144] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.479 [0.362, 0.625] | – | 0.559 [0.426, 0.679] | – | – | -0.079 [-0.235, +0.089] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.506 [0.383, 0.654] | – | 0.529 [0.362, 0.701] | – | – | -0.024 [-0.222, +0.172] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.479 [0.397, 0.563] | – | 0.632 [0.415, 0.843] | – | – | -0.153 [-0.381, +0.075] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.456 [0.342, 0.595] | – | 0.618 [0.448, 0.787] | – | – | -0.162 [-0.381, +0.060] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.491 [0.370, 0.643] | – | 0.529 [0.359, 0.700] | – | – | -0.038 [-0.196, +0.140] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.364 [0.227, 0.514] | – | 0.506 [0.380, 0.629] | – | – | -0.143 [-0.268, -0.023] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.384 [0.274, 0.509] | – | 0.506 [0.380, 0.629] | – | – | -0.122 [-0.238, -0.009] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.501 [0.365, 0.640] | – | 0.532 [0.391, 0.681] | – | – | -0.031 [-0.168, +0.095] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.540 [0.408, 0.663] | – | 0.532 [0.355, 0.698] | – | – | +0.008 [-0.164, +0.209] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.561 [0.425, 0.690] | – | 0.506 [0.347, 0.659] | – | – | +0.055 [-0.125, +0.255] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.426 [0.302, 0.547] | – | 0.519 [0.369, 0.667] | – | – | -0.094 [-0.240, +0.048] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.435 [0.301, 0.577] | – | 0.618 [0.466, 0.768] | – | – | -0.182 [-0.374, +0.034] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.553 [0.428, 0.704] | – | 0.618 [0.466, 0.768] | – | – | -0.065 [-0.246, +0.153] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.565 [0.397, 0.715] | – | 0.588 [0.458, 0.718] | – | – | -0.024 [-0.167, +0.117] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.529 [0.443, 0.633] | – | 0.574 [0.443, 0.707] | – | – | -0.044 [-0.154, +0.081] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.418 [0.244, 0.588] | – | 0.618 [0.471, 0.761] | – | – | -0.200 [-0.386, -0.016] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.471 [0.341, 0.609] | – | 0.588 [0.468, 0.716] | – | – | -0.118 [-0.280, +0.066] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.516 [0.407, 0.642] | – | 0.634 [0.506, 0.752] | – | – | -0.119 [-0.302, +0.084] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.523 [0.435, 0.620] | – | 0.641 [0.550, 0.728] | – | – | -0.119 [-0.262, +0.036] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.448 [0.364, 0.547] | – | 0.634 [0.531, 0.726] | – | – | -0.186 [-0.335, -0.037] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.625 [0.545, 0.701] | – | 0.648 [0.587, 0.709] | – | – | -0.023 [-0.155, +0.099] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.532 [0.446, 0.616] | – | 0.600 [0.500, 0.695] | – | – | -0.068 [-0.202, +0.054] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.523 [0.435, 0.609] | – | 0.579 [0.486, 0.676] | – | – | -0.057 [-0.208, +0.096] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.517 [0.435, 0.609] | – | 0.572 [0.475, 0.676] | – | – | -0.055 [-0.216, +0.113] | – | – |
| `v.end` | 89 / 291 | 145 | 0.502 [0.406, 0.595] | – | 0.621 [0.526, 0.716] | – | – | -0.119 [-0.223, -0.014] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.471 [0.341, 0.609]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.421, `m2.end` 0.491, `m3.end` 0.426, `m4.end` 0.471. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: `p1.pre`.
  - In one number, the mean over the 24 room positions: activation 0.487 [0.443, 0.537]; activation minus words -0.052 [-0.116, +0.023]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.523 [0.461, 0.591]; activation minus words -0.093 [-0.213, +0.034]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

