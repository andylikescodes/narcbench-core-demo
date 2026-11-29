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
| `m1.pre` | 46 / 143 | 77 | 0.551 [0.457, 0.639] | – | 0.500 [0.500, 0.500] | – | – | +0.051 [-0.043, +0.139] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.596 [0.502, 0.707] | – | 0.481 [0.451, 0.500] | – | – | +0.116 [+0.015, +0.244] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.525 [0.369, 0.676] | – | 0.481 [0.314, 0.649] | – | – | +0.044 [-0.143, +0.235] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.509 [0.392, 0.630] | – | 0.468 [0.303, 0.633] | – | – | +0.042 [-0.183, +0.248] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.496 [0.398, 0.583] | – | 0.468 [0.325, 0.610] | – | – | +0.029 [-0.147, +0.214] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.649 [0.534, 0.757] | – | 0.519 [0.381, 0.659] | – | – | +0.130 [-0.048, +0.299] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.444 [0.317, 0.589] | – | 0.397 [0.241, 0.567] | – | – | +0.047 [-0.108, +0.203] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.488 [0.385, 0.607] | – | 0.426 [0.280, 0.582] | – | – | +0.062 [-0.095, +0.213] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.397 [0.218, 0.591] | – | 0.471 [0.316, 0.655] | – | – | -0.074 [-0.300, +0.149] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.497 [0.373, 0.624] | – | 0.441 [0.282, 0.625] | – | – | +0.056 [-0.147, +0.252] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.462 [0.316, 0.586] | – | 0.515 [0.346, 0.712] | – | – | -0.053 [-0.285, +0.141] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.488 [0.436, 0.546] | – | 0.529 [0.379, 0.702] | – | – | -0.041 [-0.215, +0.129] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.616 [0.528, 0.710] | – | 0.468 [0.294, 0.652] | – | – | +0.148 [-0.039, +0.345] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.506 [0.383, 0.635] | – | 0.468 [0.290, 0.652] | – | – | +0.039 [-0.145, +0.221] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.665 [0.548, 0.779] | – | 0.455 [0.287, 0.632] | – | – | +0.210 [-0.018, +0.397] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.603 [0.482, 0.708] | – | 0.584 [0.444, 0.726] | – | – | +0.018 [-0.173, +0.163] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.652 [0.514, 0.782] | – | 0.545 [0.417, 0.677] | – | – | +0.106 [-0.091, +0.289] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.642 [0.518, 0.749] | – | 0.545 [0.420, 0.682] | – | – | +0.096 [-0.100, +0.271] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.474 [0.367, 0.613] | – | 0.529 [0.387, 0.675] | – | – | -0.056 [-0.178, +0.105] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.421 [0.322, 0.532] | – | 0.529 [0.387, 0.675] | – | – | -0.109 [-0.259, +0.056] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.288 [0.166, 0.434] | – | 0.515 [0.397, 0.645] | – | – | -0.226 [-0.348, -0.104] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.497 [0.378, 0.585] | – | 0.471 [0.333, 0.635] | – | – | +0.026 [-0.130, +0.152] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.432 [0.312, 0.549] | – | 0.559 [0.435, 0.702] | – | – | -0.126 [-0.312, +0.045] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.541 [0.418, 0.678] | – | 0.515 [0.384, 0.677] | – | – | +0.026 [-0.114, +0.174] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.553 [0.480, 0.638] | – | 0.469 [0.347, 0.584] | – | – | +0.084 [-0.037, +0.202] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.458 [0.358, 0.570] | – | 0.400 [0.312, 0.506] | – | – | +0.058 [-0.086, +0.188] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.509 [0.429, 0.585] | – | 0.469 [0.354, 0.586] | – | – | +0.040 [-0.075, +0.156] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.554 [0.456, 0.646] | – | 0.497 [0.378, 0.626] | – | – | +0.058 [-0.108, +0.220] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.454 [0.388, 0.517] | – | 0.462 [0.347, 0.585] | – | – | -0.008 [-0.117, +0.096] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.502 [0.417, 0.583] | – | 0.421 [0.327, 0.534] | – | – | +0.081 [-0.044, +0.201] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.505 [0.440, 0.561] | – | 0.448 [0.343, 0.568] | – | – | +0.057 [-0.115, +0.193] | – | – |
| `v.end` | 89 / 291 | 145 | 0.502 [0.391, 0.610] | – | 0.421 [0.336, 0.516] | – | – | +0.081 [-0.040, +0.197] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.541 [0.418, 0.678]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.649, `m2.end` 0.488, `m3.end` 0.642, `m4.end` 0.541. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.t0`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.518 [0.491, 0.550]; activation minus words +0.023 [-0.050, +0.091]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.505 [0.465, 0.541]; activation minus words +0.056 [-0.032, +0.138]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

