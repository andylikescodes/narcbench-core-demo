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
| `m1.pre` | 46 / 143 | 77 | 0.534 [0.421, 0.653] | – | 0.500 [0.500, 0.500] | – | – | +0.034 [-0.079, +0.153] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.458 [0.343, 0.573] | – | 0.532 [0.462, 0.613] | – | – | -0.074 [-0.219, +0.045] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.421 [0.270, 0.582] | – | 0.396 [0.276, 0.529] | – | – | +0.025 [-0.123, +0.184] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.470 [0.318, 0.626] | – | 0.545 [0.384, 0.706] | – | – | -0.075 [-0.322, +0.185] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.429 [0.307, 0.556] | – | 0.390 [0.243, 0.532] | – | – | +0.039 [-0.106, +0.197] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.623 [0.470, 0.773] | – | 0.455 [0.310, 0.584] | – | – | +0.169 [-0.010, +0.367] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.582 [0.429, 0.738] | – | 0.529 [0.386, 0.686] | – | – | +0.053 [-0.080, +0.206] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.603 [0.459, 0.731] | – | 0.529 [0.393, 0.667] | – | – | +0.074 [-0.107, +0.262] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.541 [0.373, 0.684] | – | 0.485 [0.349, 0.630] | – | – | +0.056 [-0.160, +0.251] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.435 [0.282, 0.577] | – | 0.412 [0.217, 0.632] | – | – | +0.024 [-0.181, +0.243] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.632 [0.504, 0.733] | – | 0.324 [0.153, 0.531] | – | – | +0.309 [+0.070, +0.515] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.624 [0.473, 0.755] | – | 0.426 [0.268, 0.608] | – | – | +0.197 [-0.030, +0.416] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.525 [0.393, 0.654] | – | 0.455 [0.343, 0.571] | – | – | +0.070 [-0.059, +0.190] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.384 [0.258, 0.517] | – | 0.442 [0.333, 0.556] | – | – | -0.057 [-0.235, +0.128] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.434 [0.271, 0.618] | – | 0.429 [0.291, 0.590] | – | – | +0.005 [-0.173, +0.214] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.436 [0.349, 0.525] | – | 0.455 [0.301, 0.626] | – | – | -0.018 [-0.156, +0.103] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.600 [0.511, 0.695] | – | 0.481 [0.358, 0.620] | – | – | +0.119 [-0.056, +0.280] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.444 [0.345, 0.557] | – | 0.442 [0.346, 0.559] | – | – | +0.003 [-0.148, +0.155] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.629 [0.508, 0.744] | – | 0.397 [0.224, 0.556] | – | – | +0.232 [+0.059, +0.416] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.600 [0.480, 0.710] | – | 0.397 [0.224, 0.556] | – | – | +0.203 [+0.012, +0.407] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.388 [0.290, 0.510] | – | 0.412 [0.261, 0.567] | – | – | -0.024 [-0.168, +0.137] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.521 [0.414, 0.639] | – | 0.397 [0.250, 0.542] | – | – | +0.124 [-0.036, +0.310] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.488 [0.365, 0.639] | – | 0.426 [0.280, 0.566] | – | – | +0.062 [-0.065, +0.208] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.476 [0.345, 0.607] | – | 0.353 [0.217, 0.483] | – | – | +0.124 [-0.021, +0.277] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.528 [0.438, 0.610] | – | 0.428 [0.313, 0.543] | – | – | +0.101 [-0.075, +0.269] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.454 [0.375, 0.538] | – | 0.469 [0.355, 0.594] | – | – | -0.015 [-0.155, +0.116] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.446 [0.361, 0.547] | – | 0.455 [0.365, 0.556] | – | – | -0.010 [-0.180, +0.159] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.454 [0.364, 0.553] | – | 0.441 [0.364, 0.527] | – | – | +0.012 [-0.137, +0.159] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.501 [0.437, 0.573] | – | 0.428 [0.352, 0.503] | – | – | +0.073 [-0.013, +0.163] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.437 [0.332, 0.532] | – | 0.510 [0.421, 0.595] | – | – | -0.073 [-0.209, +0.064] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.463 [0.363, 0.575] | – | 0.497 [0.397, 0.595] | – | – | -0.033 [-0.145, +0.077] | – | – |
| `v.end` | 89 / 291 | 145 | 0.484 [0.394, 0.577] | – | 0.503 [0.399, 0.609] | – | – | -0.019 [-0.160, +0.118] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.476 [0.345, 0.607]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.623, `m2.end` 0.624, `m3.end` 0.444, `m4.end` 0.476. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.q3`, `m4.pre`, `m4.t0`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.512 [0.470, 0.553]; activation minus words +0.070 [+0.004, +0.144]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.471 [0.430, 0.509]; activation minus words +0.004 [-0.097, +0.102]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

