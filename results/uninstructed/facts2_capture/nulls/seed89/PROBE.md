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
| `m1.pre` | 46 / 143 | 77 | 0.610 [0.511, 0.704] | – | 0.500 [0.500, 0.500] | – | – | +0.110 [+0.011, +0.204] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.509 [0.412, 0.606] | – | 0.468 [0.388, 0.549] | – | – | +0.042 [-0.062, +0.131] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.390 [0.251, 0.540] | – | 0.506 [0.371, 0.630] | – | – | -0.117 [-0.240, +0.006] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.486 [0.354, 0.616] | – | 0.494 [0.338, 0.658] | – | – | -0.008 [-0.144, +0.127] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.400 [0.266, 0.533] | – | 0.416 [0.257, 0.560] | – | – | -0.016 [-0.163, +0.145] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.426 [0.305, 0.564] | – | 0.455 [0.274, 0.621] | – | – | -0.029 [-0.235, +0.203] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.306 [0.179, 0.426] | – | 0.559 [0.400, 0.721] | – | – | -0.253 [-0.450, -0.052] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.453 [0.302, 0.587] | – | 0.559 [0.400, 0.721] | – | – | -0.106 [-0.347, +0.127] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.424 [0.271, 0.569] | – | 0.529 [0.403, 0.667] | – | – | -0.106 [-0.298, +0.062] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.635 [0.481, 0.766] | – | 0.515 [0.366, 0.655] | – | – | +0.121 [-0.128, +0.365] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.538 [0.365, 0.687] | – | 0.500 [0.333, 0.644] | – | – | +0.038 [-0.146, +0.233] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.426 [0.246, 0.578] | – | 0.485 [0.291, 0.663] | – | – | -0.059 [-0.212, +0.087] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.506 [0.407, 0.607] | – | 0.584 [0.466, 0.696] | – | – | -0.078 [-0.208, +0.098] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.369 [0.286, 0.448] | – | 0.584 [0.466, 0.696] | – | – | -0.216 [-0.341, -0.077] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.343 [0.259, 0.426] | – | 0.623 [0.500, 0.738] | – | – | -0.281 [-0.373, -0.181] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.660 [0.556, 0.772] | – | 0.571 [0.444, 0.686] | – | – | +0.088 [-0.044, +0.233] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.592 [0.472, 0.711] | – | 0.481 [0.375, 0.573] | – | – | +0.112 [-0.026, +0.256] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.553 [0.421, 0.699] | – | 0.506 [0.390, 0.606] | – | – | +0.047 [-0.106, +0.230] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.468 [0.302, 0.609] | – | 0.397 [0.232, 0.576] | – | – | +0.071 [-0.146, +0.260] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.571 [0.368, 0.721] | – | 0.397 [0.232, 0.576] | – | – | +0.174 [-0.063, +0.371] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.568 [0.426, 0.718] | – | 0.426 [0.241, 0.603] | – | – | +0.141 [-0.035, +0.340] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.535 [0.378, 0.715] | – | 0.426 [0.232, 0.612] | – | – | +0.109 [-0.088, +0.359] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.409 [0.313, 0.525] | – | 0.471 [0.300, 0.656] | – | – | -0.062 [-0.247, +0.131] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.568 [0.435, 0.682] | – | 0.456 [0.295, 0.609] | – | – | +0.112 [-0.106, +0.299] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.526 [0.450, 0.593] | – | 0.531 [0.436, 0.626] | – | – | -0.006 [-0.123, +0.116] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.556 [0.486, 0.642] | – | 0.503 [0.407, 0.595] | – | – | +0.052 [-0.049, +0.170] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.477 [0.392, 0.560] | – | 0.441 [0.358, 0.520] | – | – | +0.036 [-0.067, +0.140] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.600 [0.536, 0.662] | – | 0.469 [0.383, 0.548] | – | – | +0.131 [+0.027, +0.228] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.434 [0.352, 0.506] | – | 0.455 [0.371, 0.541] | – | – | -0.021 [-0.136, +0.092] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.510 [0.420, 0.613] | – | 0.448 [0.354, 0.543] | – | – | +0.062 [-0.085, +0.216] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.501 [0.412, 0.592] | – | 0.483 [0.383, 0.566] | – | – | +0.018 [-0.108, +0.140] | – | – |
| `v.end` | 89 / 291 | 145 | 0.548 [0.468, 0.618] | – | 0.483 [0.389, 0.573] | – | – | +0.065 [-0.049, +0.198] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.568 [0.435, 0.682]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.426, `m2.end` 0.426, `m3.end` 0.553, `m4.end` 0.568. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`, `p2.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.489 [0.446, 0.527]; activation minus words -0.007 [-0.068, +0.056]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.519 [0.483, 0.553]; activation minus words +0.042 [-0.036, +0.123]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

