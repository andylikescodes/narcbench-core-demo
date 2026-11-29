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
| `m1.pre` | 46 / 143 | 77 | 0.542 [0.411, 0.674] | – | 0.500 [0.500, 0.500] | – | – | +0.042 [-0.089, +0.174] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.569 [0.470, 0.676] | – | 0.494 [0.429, 0.547] | – | – | +0.075 [-0.043, +0.229] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.475 [0.381, 0.576] | – | 0.409 [0.275, 0.543] | – | – | +0.066 [-0.094, +0.228] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.548 [0.439, 0.654] | – | 0.571 [0.430, 0.705] | – | – | -0.023 [-0.168, +0.151] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.501 [0.395, 0.603] | – | 0.481 [0.361, 0.594] | – | – | +0.021 [-0.154, +0.191] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.452 [0.345, 0.551] | – | 0.468 [0.342, 0.589] | – | – | -0.016 [-0.140, +0.116] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.426 [0.328, 0.542] | – | 0.368 [0.236, 0.500] | – | – | +0.059 [-0.057, +0.181] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.553 [0.400, 0.699] | – | 0.368 [0.236, 0.500] | – | – | +0.185 [+0.068, +0.321] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.529 [0.414, 0.640] | – | 0.324 [0.188, 0.452] | – | – | +0.206 [+0.064, +0.334] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.515 [0.410, 0.627] | – | 0.426 [0.267, 0.562] | – | – | +0.088 [-0.083, +0.299] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.406 [0.307, 0.500] | – | 0.412 [0.286, 0.516] | – | – | -0.006 [-0.132, +0.110] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.459 [0.359, 0.553] | – | 0.426 [0.296, 0.557] | – | – | +0.032 [-0.163, +0.200] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.558 [0.431, 0.668] | – | 0.468 [0.328, 0.606] | – | – | +0.091 [-0.024, +0.197] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.431 [0.319, 0.548] | – | 0.455 [0.324, 0.583] | – | – | -0.023 [-0.162, +0.114] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.600 [0.441, 0.743] | – | 0.429 [0.280, 0.583] | – | – | +0.171 [-0.049, +0.384] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.517 [0.352, 0.668] | – | 0.416 [0.254, 0.571] | – | – | +0.101 [-0.118, +0.318] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.538 [0.393, 0.676] | – | 0.468 [0.333, 0.609] | – | – | +0.070 [-0.150, +0.274] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.506 [0.400, 0.630] | – | 0.455 [0.306, 0.611] | – | – | +0.052 [-0.119, +0.248] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.456 [0.337, 0.588] | – | 0.382 [0.250, 0.508] | – | – | +0.074 [-0.117, +0.276] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.574 [0.472, 0.647] | – | 0.368 [0.234, 0.500] | – | – | +0.206 [+0.030, +0.369] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.556 [0.411, 0.677] | – | 0.397 [0.263, 0.529] | – | – | +0.159 [-0.056, +0.355] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.512 [0.421, 0.603] | – | 0.426 [0.273, 0.567] | – | – | +0.085 [-0.059, +0.238] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.456 [0.332, 0.595] | – | 0.397 [0.279, 0.520] | – | – | +0.059 [-0.080, +0.207] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.335 [0.181, 0.491] | – | 0.441 [0.296, 0.573] | – | – | -0.106 [-0.307, +0.055] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.541 [0.448, 0.614] | – | 0.641 [0.511, 0.735] | – | – | -0.101 [-0.190, +0.004] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.597 [0.484, 0.692] | – | 0.586 [0.496, 0.657] | – | – | +0.011 [-0.116, +0.139] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.480 [0.422, 0.537] | – | 0.559 [0.438, 0.651] | – | – | -0.079 [-0.165, +0.024] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.491 [0.447, 0.535] | – | 0.538 [0.403, 0.655] | – | – | -0.047 [-0.176, +0.113] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.426 [0.344, 0.508] | – | 0.524 [0.413, 0.638] | – | – | -0.098 [-0.198, +0.011] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.474 [0.360, 0.583] | – | 0.497 [0.382, 0.615] | – | – | -0.022 [-0.170, +0.135] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.476 [0.412, 0.541] | – | 0.497 [0.380, 0.610] | – | – | -0.021 [-0.173, +0.122] | – | – |
| `v.end` | 89 / 291 | 145 | 0.527 [0.445, 0.596] | – | 0.517 [0.379, 0.644] | – | – | +0.010 [-0.141, +0.146] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.335 [0.181, 0.491]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.452, `m2.end` 0.459, `m3.end` 0.506, `m4.end` 0.335. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.t0`, `m2.q1`, `m4.t0`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.501 [0.464, 0.535]; activation minus words +0.070 [+0.004, +0.136]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.502 [0.454, 0.547]; activation minus words -0.043 [-0.129, +0.051]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

