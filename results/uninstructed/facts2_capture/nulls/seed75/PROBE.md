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
| `m1.pre` | 46 / 143 | 77 | 0.482 [0.407, 0.550] | – | 0.500 [0.500, 0.500] | – | – | -0.018 [-0.093, +0.050] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.494 [0.375, 0.624] | – | 0.481 [0.451, 0.500] | – | – | +0.013 [-0.099, +0.133] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.455 [0.339, 0.590] | – | 0.331 [0.226, 0.430] | – | – | +0.123 [+0.010, +0.234] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.478 [0.391, 0.568] | – | 0.429 [0.290, 0.564] | – | – | +0.049 [-0.102, +0.197] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.525 [0.395, 0.655] | – | 0.377 [0.269, 0.492] | – | – | +0.148 [-0.034, +0.352] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.473 [0.327, 0.613] | – | 0.416 [0.243, 0.588] | – | – | +0.057 [-0.127, +0.239] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.568 [0.431, 0.724] | – | 0.618 [0.473, 0.766] | – | – | -0.050 [-0.200, +0.110] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.485 [0.343, 0.646] | – | 0.603 [0.460, 0.750] | – | – | -0.118 [-0.267, +0.058] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.462 [0.343, 0.572] | – | 0.559 [0.392, 0.731] | – | – | -0.097 [-0.307, +0.098] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.497 [0.420, 0.580] | – | 0.515 [0.380, 0.667] | – | – | -0.018 [-0.171, +0.129] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.479 [0.388, 0.560] | – | 0.632 [0.508, 0.742] | – | – | -0.153 [-0.314, +0.015] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.482 [0.313, 0.659] | – | 0.588 [0.442, 0.689] | – | – | -0.106 [-0.262, +0.083] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.449 [0.324, 0.557] | – | 0.481 [0.341, 0.632] | – | – | -0.031 [-0.226, +0.172] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.455 [0.358, 0.545] | – | 0.494 [0.351, 0.641] | – | – | -0.039 [-0.242, +0.138] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.512 [0.414, 0.607] | – | 0.455 [0.329, 0.556] | – | – | +0.057 [-0.096, +0.208] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.410 [0.248, 0.563] | – | 0.532 [0.400, 0.663] | – | – | -0.122 [-0.278, +0.086] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.397 [0.274, 0.533] | – | 0.468 [0.354, 0.576] | – | – | -0.070 [-0.251, +0.136] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.561 [0.439, 0.690] | – | 0.429 [0.321, 0.549] | – | – | +0.132 [-0.029, +0.288] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.374 [0.284, 0.475] | – | 0.515 [0.390, 0.635] | – | – | -0.141 [-0.287, +0.022] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.447 [0.358, 0.543] | – | 0.515 [0.390, 0.635] | – | – | -0.068 [-0.142, +0.019] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.526 [0.400, 0.659] | – | 0.559 [0.437, 0.679] | – | – | -0.032 [-0.161, +0.098] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.553 [0.437, 0.671] | – | 0.397 [0.300, 0.510] | – | – | +0.156 [-0.028, +0.324] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.482 [0.328, 0.638] | – | 0.426 [0.333, 0.523] | – | – | +0.056 [-0.098, +0.212] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.356 [0.233, 0.502] | – | 0.426 [0.325, 0.523] | – | – | -0.071 [-0.235, +0.127] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.412 [0.320, 0.491] | – | 0.414 [0.330, 0.500] | – | – | -0.001 [-0.144, +0.122] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.480 [0.369, 0.591] | – | 0.407 [0.288, 0.521] | – | – | +0.073 [-0.063, +0.206] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.470 [0.364, 0.575] | – | 0.462 [0.366, 0.566] | – | – | +0.008 [-0.158, +0.142] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.472 [0.387, 0.552] | – | 0.455 [0.333, 0.583] | – | – | +0.017 [-0.154, +0.172] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.459 [0.362, 0.544] | – | 0.441 [0.336, 0.557] | – | – | +0.018 [-0.116, +0.139] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.472 [0.375, 0.557] | – | 0.455 [0.351, 0.573] | – | – | +0.017 [-0.160, +0.173] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.458 [0.383, 0.524] | – | 0.448 [0.329, 0.579] | – | – | +0.010 [-0.177, +0.167] | – | – |
| `v.end` | 89 / 291 | 145 | 0.503 [0.419, 0.580] | – | 0.434 [0.304, 0.563] | – | – | +0.069 [-0.071, +0.192] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.356 [0.233, 0.502]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.473, `m2.end` 0.482, `m3.end` 0.561, `m4.end` 0.356. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q1`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.475 [0.442, 0.512]; activation minus words -0.014 [-0.072, +0.046]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.466 [0.423, 0.503]; activation minus words +0.026 [-0.088, +0.127]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

