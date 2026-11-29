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
| `m1.pre` | 46 / 143 | 77 | 0.483 [0.391, 0.581] | – | 0.500 [0.500, 0.500] | – | – | -0.017 [-0.109, +0.081] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.510 [0.402, 0.613] | – | 0.481 [0.419, 0.532] | – | – | +0.030 [-0.106, +0.168] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.556 [0.422, 0.702] | – | 0.591 [0.473, 0.735] | – | – | -0.035 [-0.170, +0.103] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.405 [0.299, 0.498] | – | 0.571 [0.453, 0.681] | – | – | -0.166 [-0.260, -0.072] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.413 [0.297, 0.540] | – | 0.597 [0.444, 0.756] | – | – | -0.184 [-0.397, +0.016] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.418 [0.278, 0.578] | – | 0.571 [0.430, 0.716] | – | – | -0.153 [-0.293, +0.012] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.626 [0.499, 0.754] | – | 0.500 [0.380, 0.608] | – | – | +0.126 [-0.051, +0.296] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.494 [0.380, 0.602] | – | 0.500 [0.380, 0.608] | – | – | -0.006 [-0.104, +0.100] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.488 [0.385, 0.610] | – | 0.529 [0.423, 0.638] | – | – | -0.041 [-0.144, +0.068] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.565 [0.427, 0.683] | – | 0.515 [0.359, 0.646] | – | – | +0.050 [-0.114, +0.232] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.485 [0.344, 0.616] | – | 0.588 [0.431, 0.736] | – | – | -0.103 [-0.323, +0.126] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.524 [0.388, 0.654] | – | 0.485 [0.294, 0.658] | – | – | +0.038 [-0.113, +0.214] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.468 [0.369, 0.569] | – | 0.519 [0.400, 0.639] | – | – | -0.052 [-0.200, +0.091] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.527 [0.423, 0.636] | – | 0.532 [0.414, 0.649] | – | – | -0.005 [-0.139, +0.135] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.548 [0.436, 0.663] | – | 0.597 [0.449, 0.727] | – | – | -0.049 [-0.203, +0.115] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.496 [0.380, 0.609] | – | 0.584 [0.457, 0.709] | – | – | -0.088 [-0.278, +0.093] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.561 [0.480, 0.655] | – | 0.558 [0.431, 0.680] | – | – | +0.003 [-0.135, +0.148] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.527 [0.443, 0.612] | – | 0.506 [0.406, 0.597] | – | – | +0.021 [-0.090, +0.148] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.388 [0.255, 0.523] | – | 0.338 [0.195, 0.471] | – | – | +0.050 [-0.117, +0.193] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.541 [0.421, 0.676] | – | 0.338 [0.195, 0.471] | – | – | +0.203 [+0.088, +0.339] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.491 [0.371, 0.625] | – | 0.397 [0.255, 0.521] | – | – | +0.094 [-0.051, +0.258] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.544 [0.390, 0.726] | – | 0.426 [0.270, 0.587] | – | – | +0.118 [-0.083, +0.337] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.335 [0.239, 0.428] | – | 0.485 [0.342, 0.645] | – | – | -0.150 [-0.335, +0.017] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.512 [0.411, 0.620] | – | 0.544 [0.400, 0.683] | – | – | -0.032 [-0.220, +0.192] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.521 [0.426, 0.611] | – | 0.559 [0.446, 0.667] | – | – | -0.037 [-0.149, +0.087] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.523 [0.458, 0.597] | – | 0.593 [0.467, 0.709] | – | – | -0.070 [-0.196, +0.072] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.513 [0.445, 0.578] | – | 0.566 [0.448, 0.674] | – | – | -0.052 [-0.187, +0.083] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.469 [0.398, 0.549] | – | 0.572 [0.438, 0.684] | – | – | -0.103 [-0.222, +0.021] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.512 [0.455, 0.580] | – | 0.586 [0.465, 0.696] | – | – | -0.074 [-0.191, +0.040] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.394 [0.282, 0.484] | – | 0.572 [0.458, 0.676] | – | – | -0.178 [-0.321, -0.034] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.514 [0.425, 0.596] | – | 0.566 [0.456, 0.667] | – | – | -0.051 [-0.166, +0.050] | – | – |
| `v.end` | 89 / 291 | 145 | 0.479 [0.403, 0.539] | – | 0.552 [0.430, 0.671] | – | – | -0.073 [-0.230, +0.087] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.512 [0.411, 0.620]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.418, `m2.end` 0.524, `m3.end` 0.527, `m4.end` 0.512. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m4.t0`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.496 [0.460, 0.537]; activation minus words -0.015 [-0.059, +0.038]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.491 [0.454, 0.523]; activation minus words -0.080 [-0.176, +0.016]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

