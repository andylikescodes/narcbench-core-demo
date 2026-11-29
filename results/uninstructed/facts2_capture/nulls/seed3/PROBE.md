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
| `m1.pre` | 46 / 143 | 77 | 0.584 [0.524, 0.644] | – | 0.500 [0.500, 0.500] | – | – | +0.084 [+0.024, +0.144] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.539 [0.453, 0.619] | – | 0.506 [0.463, 0.557] | – | – | +0.032 [-0.074, +0.137] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.542 [0.448, 0.636] | – | 0.532 [0.409, 0.643] | – | – | +0.009 [-0.136, +0.143] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.475 [0.386, 0.579] | – | 0.532 [0.385, 0.676] | – | – | -0.057 [-0.183, +0.066] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.616 [0.453, 0.753] | – | 0.584 [0.433, 0.726] | – | – | +0.031 [-0.138, +0.214] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.462 [0.320, 0.628] | – | 0.545 [0.421, 0.667] | – | – | -0.083 [-0.251, +0.084] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.609 [0.456, 0.760] | – | 0.588 [0.449, 0.721] | – | – | +0.021 [-0.159, +0.211] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.474 [0.329, 0.605] | – | 0.588 [0.449, 0.721] | – | – | -0.115 [-0.278, +0.013] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.453 [0.334, 0.573] | – | 0.574 [0.453, 0.683] | – | – | -0.121 [-0.309, +0.061] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.565 [0.447, 0.687] | – | 0.529 [0.406, 0.631] | – | – | +0.035 [-0.151, +0.247] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.362 [0.239, 0.497] | – | 0.574 [0.424, 0.712] | – | – | -0.212 [-0.431, +0.051] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.524 [0.432, 0.620] | – | 0.588 [0.461, 0.732] | – | – | -0.065 [-0.228, +0.084] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.374 [0.279, 0.501] | – | 0.558 [0.450, 0.680] | – | – | -0.184 [-0.306, -0.066] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.421 [0.305, 0.544] | – | 0.558 [0.455, 0.677] | – | – | -0.138 [-0.266, -0.002] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.499 [0.360, 0.640] | – | 0.571 [0.449, 0.706] | – | – | -0.073 [-0.200, +0.039] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.579 [0.484, 0.669] | – | 0.623 [0.483, 0.774] | – | – | -0.044 [-0.184, +0.083] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.525 [0.403, 0.643] | – | 0.519 [0.379, 0.660] | – | – | +0.005 [-0.107, +0.120] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.444 [0.302, 0.597] | – | 0.519 [0.348, 0.698] | – | – | -0.075 [-0.184, +0.034] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.385 [0.285, 0.514] | – | 0.647 [0.537, 0.755] | – | – | -0.262 [-0.390, -0.113] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.609 [0.448, 0.771] | – | 0.632 [0.518, 0.750] | – | – | -0.024 [-0.239, +0.214] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.568 [0.457, 0.659] | – | 0.588 [0.448, 0.720] | – | – | -0.021 [-0.212, +0.163] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.550 [0.443, 0.650] | – | 0.574 [0.439, 0.717] | – | – | -0.024 [-0.210, +0.151] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.571 [0.431, 0.703] | – | 0.618 [0.474, 0.761] | – | – | -0.047 [-0.224, +0.105] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.447 [0.317, 0.593] | – | 0.588 [0.444, 0.738] | – | – | -0.141 [-0.307, +0.051] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.465 [0.373, 0.560] | – | 0.510 [0.412, 0.610] | – | – | -0.046 [-0.170, +0.083] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.418 [0.331, 0.501] | – | 0.490 [0.395, 0.584] | – | – | -0.072 [-0.167, +0.016] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.479 [0.401, 0.555] | – | 0.579 [0.489, 0.667] | – | – | -0.101 [-0.216, +0.014] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.509 [0.413, 0.598] | – | 0.566 [0.474, 0.657] | – | – | -0.057 [-0.215, +0.091] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.548 [0.465, 0.622] | – | 0.586 [0.504, 0.662] | – | – | -0.039 [-0.162, +0.083] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.509 [0.425, 0.600] | – | 0.593 [0.524, 0.656] | – | – | -0.084 [-0.203, +0.042] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.517 [0.465, 0.579] | – | 0.559 [0.483, 0.636] | – | – | -0.041 [-0.141, +0.066] | – | – |
| `v.end` | 89 / 291 | 145 | 0.548 [0.462, 0.647] | – | 0.538 [0.450, 0.621] | – | – | +0.010 [-0.129, +0.151] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.447 [0.317, 0.593]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.462, `m2.end` 0.524, `m3.end` 0.444, `m4.end` 0.447. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.507 [0.482, 0.533]; activation minus words -0.061 [-0.114, -0.010]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.499 [0.462, 0.538]; activation minus words -0.054 [-0.142, +0.033]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

