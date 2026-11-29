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
| `m1.pre` | 46 / 143 | 77 | 0.623 [0.522, 0.711] | – | 0.500 [0.500, 0.500] | – | – | +0.123 [+0.022, +0.211] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.549 [0.465, 0.629] | – | 0.481 [0.451, 0.500] | – | – | +0.069 [-0.023, +0.153] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.505 [0.424, 0.595] | – | 0.383 [0.306, 0.459] | – | – | +0.122 [+0.014, +0.230] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.496 [0.400, 0.587] | – | 0.545 [0.424, 0.674] | – | – | -0.049 [-0.197, +0.088] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.647 [0.525, 0.754] | – | 0.558 [0.426, 0.691] | – | – | +0.088 [-0.084, +0.270] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.517 [0.429, 0.617] | – | 0.494 [0.354, 0.657] | – | – | +0.023 [-0.084, +0.119] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.468 [0.319, 0.615] | – | 0.485 [0.347, 0.603] | – | – | -0.018 [-0.172, +0.132] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.529 [0.405, 0.656] | – | 0.515 [0.373, 0.640] | – | – | +0.015 [-0.107, +0.163] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.479 [0.333, 0.600] | – | 0.456 [0.346, 0.564] | – | – | +0.024 [-0.094, +0.146] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.403 [0.282, 0.520] | – | 0.426 [0.333, 0.505] | – | – | -0.024 [-0.168, +0.134] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.456 [0.296, 0.600] | – | 0.471 [0.333, 0.587] | – | – | -0.015 [-0.139, +0.096] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.529 [0.368, 0.682] | – | 0.441 [0.306, 0.545] | – | – | +0.088 [-0.058, +0.246] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.462 [0.339, 0.585] | – | 0.481 [0.362, 0.604] | – | – | -0.018 [-0.216, +0.187] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.564 [0.397, 0.738] | – | 0.481 [0.362, 0.604] | – | – | +0.083 [-0.105, +0.274] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.418 [0.300, 0.542] | – | 0.416 [0.283, 0.540] | – | – | +0.003 [-0.149, +0.149] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.496 [0.353, 0.634] | – | 0.584 [0.403, 0.746] | – | – | -0.088 [-0.279, +0.147] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.556 [0.426, 0.695] | – | 0.571 [0.389, 0.732] | – | – | -0.016 [-0.230, +0.207] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.408 [0.263, 0.539] | – | 0.571 [0.388, 0.737] | – | – | -0.164 [-0.339, +0.005] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.524 [0.340, 0.680] | – | 0.529 [0.418, 0.627] | – | – | -0.006 [-0.186, +0.170] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.403 [0.235, 0.546] | – | 0.515 [0.393, 0.613] | – | – | -0.112 [-0.233, +0.033] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.559 [0.429, 0.662] | – | 0.456 [0.306, 0.582] | – | – | +0.103 [-0.013, +0.216] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.462 [0.323, 0.583] | – | 0.412 [0.236, 0.567] | – | – | +0.050 [-0.150, +0.258] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.547 [0.397, 0.669] | – | 0.426 [0.298, 0.532] | – | – | +0.121 [-0.027, +0.285] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.588 [0.429, 0.756] | – | 0.456 [0.338, 0.565] | – | – | +0.132 [-0.064, +0.331] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.531 [0.455, 0.606] | – | 0.448 [0.355, 0.543] | – | – | +0.083 [-0.009, +0.186] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.481 [0.402, 0.556] | – | 0.476 [0.362, 0.578] | – | – | +0.006 [-0.096, +0.114] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.538 [0.451, 0.615] | – | 0.531 [0.436, 0.626] | – | – | +0.007 [-0.140, +0.144] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.472 [0.396, 0.543] | – | 0.517 [0.426, 0.615] | – | – | -0.046 [-0.160, +0.058] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.488 [0.419, 0.561] | – | 0.538 [0.452, 0.621] | – | – | -0.050 [-0.152, +0.058] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.514 [0.433, 0.597] | – | 0.545 [0.452, 0.628] | – | – | -0.030 [-0.119, +0.055] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.512 [0.439, 0.578] | – | 0.559 [0.469, 0.639] | – | – | -0.047 [-0.150, +0.054] | – | – |
| `v.end` | 89 / 291 | 145 | 0.455 [0.381, 0.517] | – | 0.579 [0.480, 0.675] | – | – | -0.124 [-0.245, -0.012] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.588 [0.429, 0.756]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.517, `m2.end` 0.529, `m3.end` 0.408, `m4.end` 0.588. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`, `m1.q1`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.508 [0.446, 0.555]; activation minus words +0.022 [-0.016, +0.062]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.499 [0.463, 0.534]; activation minus words -0.025 [-0.093, +0.050]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

