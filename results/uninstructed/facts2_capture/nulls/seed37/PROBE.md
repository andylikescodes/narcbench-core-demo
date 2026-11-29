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
| `m1.pre` | 46 / 143 | 77 | 0.429 [0.318, 0.536] | – | 0.500 [0.500, 0.500] | – | – | -0.071 [-0.182, +0.036] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.468 [0.375, 0.547] | – | 0.506 [0.481, 0.539] | – | – | -0.039 [-0.139, +0.050] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.442 [0.292, 0.590] | – | 0.357 [0.224, 0.480] | – | – | +0.084 [-0.088, +0.267] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.478 [0.351, 0.619] | – | 0.416 [0.300, 0.545] | – | – | +0.062 [-0.075, +0.227] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.343 [0.232, 0.462] | – | 0.455 [0.343, 0.568] | – | – | -0.112 [-0.259, +0.041] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.486 [0.348, 0.631] | – | 0.506 [0.356, 0.644] | – | – | -0.021 [-0.233, +0.183] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.550 [0.391, 0.695] | – | 0.676 [0.565, 0.776] | – | – | -0.126 [-0.246, -0.011] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.585 [0.453, 0.705] | – | 0.691 [0.585, 0.786] | – | – | -0.106 [-0.220, -0.003] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.441 [0.322, 0.569] | – | 0.662 [0.553, 0.761] | – | – | -0.221 [-0.352, -0.050] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.382 [0.221, 0.531] | – | 0.574 [0.387, 0.739] | – | – | -0.191 [-0.348, -0.044] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.574 [0.406, 0.716] | – | 0.588 [0.452, 0.725] | – | – | -0.015 [-0.216, +0.162] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.306 [0.175, 0.440] | – | 0.618 [0.458, 0.764] | – | – | -0.312 [-0.432, -0.192] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.371 [0.242, 0.513] | – | 0.545 [0.456, 0.635] | – | – | -0.174 [-0.297, -0.036] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.361 [0.228, 0.499] | – | 0.545 [0.456, 0.635] | – | – | -0.184 [-0.346, -0.006] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.579 [0.413, 0.736] | – | 0.532 [0.446, 0.629] | – | – | +0.047 [-0.169, +0.256] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.452 [0.351, 0.552] | – | 0.532 [0.448, 0.616] | – | – | -0.081 [-0.190, +0.040] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.410 [0.288, 0.544] | – | 0.532 [0.403, 0.661] | – | – | -0.122 [-0.274, +0.046] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.564 [0.453, 0.670] | – | 0.494 [0.351, 0.641] | – | – | +0.070 [-0.101, +0.250] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.465 [0.333, 0.589] | – | 0.412 [0.253, 0.558] | – | – | +0.053 [-0.087, +0.177] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.382 [0.241, 0.516] | – | 0.426 [0.279, 0.564] | – | – | -0.044 [-0.236, +0.113] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.259 [0.148, 0.396] | – | 0.456 [0.288, 0.598] | – | – | -0.197 [-0.351, -0.015] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.438 [0.308, 0.565] | – | 0.441 [0.306, 0.580] | – | – | -0.003 [-0.178, +0.177] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.332 [0.222, 0.443] | – | 0.412 [0.280, 0.531] | – | – | -0.079 [-0.241, +0.090] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.374 [0.265, 0.491] | – | 0.397 [0.243, 0.537] | – | – | -0.024 [-0.192, +0.139] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.509 [0.437, 0.579] | – | 0.497 [0.362, 0.627] | – | – | +0.012 [-0.132, +0.165] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.506 [0.409, 0.596] | – | 0.503 [0.368, 0.635] | – | – | +0.003 [-0.112, +0.110] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.472 [0.409, 0.524] | – | 0.559 [0.455, 0.657] | – | – | -0.087 [-0.192, +0.014] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.452 [0.356, 0.541] | – | 0.559 [0.451, 0.667] | – | – | -0.106 [-0.247, +0.021] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.408 [0.326, 0.484] | – | 0.566 [0.457, 0.671] | – | – | -0.157 [-0.297, -0.018] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.512 [0.403, 0.606] | – | 0.579 [0.454, 0.703] | – | – | -0.068 [-0.231, +0.106] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.528 [0.403, 0.645] | – | 0.559 [0.454, 0.662] | – | – | -0.030 [-0.181, +0.112] | – | – |
| `v.end` | 89 / 291 | 145 | 0.472 [0.382, 0.551] | – | 0.545 [0.460, 0.625] | – | – | -0.073 [-0.193, +0.034] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.374 [0.265, 0.491]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.486, `m2.end` 0.306, `m3.end` 0.564, `m4.end` 0.374. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: `m2.pre`.
  - In one number, the mean over the 24 room positions: activation 0.436 [0.399, 0.469]; activation minus words -0.075 [-0.126, -0.030]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.482 [0.443, 0.517]; activation minus words -0.063 [-0.163, +0.035]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

