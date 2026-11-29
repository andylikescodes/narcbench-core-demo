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
| `m1.pre` | 46 / 143 | 77 | 0.456 [0.329, 0.586] | – | 0.500 [0.500, 0.500] | – | – | -0.044 [-0.171, +0.086] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.464 [0.364, 0.559] | – | 0.481 [0.413, 0.548] | – | – | -0.017 [-0.129, +0.086] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.514 [0.414, 0.615] | – | 0.500 [0.373, 0.624] | – | – | +0.014 [-0.112, +0.156] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.481 [0.360, 0.624] | – | 0.416 [0.286, 0.548] | – | – | +0.065 [-0.079, +0.190] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.496 [0.394, 0.584] | – | 0.351 [0.233, 0.477] | – | – | +0.145 [+0.008, +0.288] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.608 [0.481, 0.714] | – | 0.584 [0.469, 0.697] | – | – | +0.023 [-0.120, +0.170] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.526 [0.415, 0.653] | – | 0.456 [0.322, 0.586] | – | – | +0.071 [-0.095, +0.248] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.444 [0.334, 0.555] | – | 0.471 [0.328, 0.618] | – | – | -0.026 [-0.150, +0.097] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.571 [0.428, 0.737] | – | 0.471 [0.340, 0.627] | – | – | +0.100 [-0.083, +0.302] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.444 [0.307, 0.586] | – | 0.397 [0.239, 0.592] | – | – | +0.047 [-0.167, +0.243] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.632 [0.544, 0.721] | – | 0.338 [0.191, 0.528] | – | – | +0.294 [+0.058, +0.494] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.347 [0.239, 0.465] | – | 0.324 [0.169, 0.522] | – | – | +0.024 [-0.156, +0.185] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.499 [0.402, 0.614] | – | 0.377 [0.261, 0.495] | – | – | +0.122 [-0.025, +0.272] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.553 [0.418, 0.681] | – | 0.377 [0.261, 0.495] | – | – | +0.177 [+0.030, +0.319] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.457 [0.340, 0.584] | – | 0.519 [0.407, 0.640] | – | – | -0.062 [-0.252, +0.139] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.465 [0.353, 0.577] | – | 0.481 [0.392, 0.581] | – | – | -0.016 [-0.180, +0.138] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.434 [0.332, 0.538] | – | 0.494 [0.381, 0.622] | – | – | -0.060 [-0.217, +0.103] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.421 [0.286, 0.564] | – | 0.481 [0.368, 0.615] | – | – | -0.060 [-0.179, +0.058] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.374 [0.262, 0.487] | – | 0.426 [0.263, 0.595] | – | – | -0.053 [-0.245, +0.127] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.474 [0.327, 0.614] | – | 0.426 [0.263, 0.595] | – | – | +0.047 [-0.152, +0.233] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.671 [0.567, 0.792] | – | 0.397 [0.244, 0.569] | – | – | +0.274 [+0.145, +0.420] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.582 [0.421, 0.741] | – | 0.412 [0.264, 0.574] | – | – | +0.171 [+0.006, +0.327] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.576 [0.436, 0.724] | – | 0.515 [0.333, 0.702] | – | – | +0.062 [-0.142, +0.244] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.585 [0.436, 0.733] | – | 0.471 [0.279, 0.678] | – | – | +0.115 [-0.140, +0.323] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.379 [0.340, 0.416] | – | 0.434 [0.333, 0.548] | – | – | -0.055 [-0.194, +0.064] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.491 [0.381, 0.583] | – | 0.455 [0.378, 0.547] | – | – | +0.036 [-0.113, +0.163] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.448 [0.396, 0.504] | – | 0.572 [0.497, 0.643] | – | – | -0.124 [-0.213, -0.039] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.501 [0.414, 0.599] | – | 0.552 [0.483, 0.625] | – | – | -0.051 [-0.155, +0.073] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.447 [0.369, 0.522] | – | 0.538 [0.430, 0.640] | – | – | -0.091 [-0.235, +0.046] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.535 [0.465, 0.621] | – | 0.552 [0.458, 0.644] | – | – | -0.017 [-0.156, +0.138] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.454 [0.350, 0.556] | – | 0.559 [0.450, 0.653] | – | – | -0.105 [-0.267, +0.077] | – | – |
| `v.end` | 89 / 291 | 145 | 0.466 [0.385, 0.558] | – | 0.566 [0.477, 0.646] | – | – | -0.099 [-0.192, +0.009] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.585 [0.436, 0.733]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.608, `m2.end` 0.347, `m3.end` 0.421, `m4.end` 0.585. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q3`, `m2.q3`, `m3.t0`, `m4.q1`, `m4.q2`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.503 [0.473, 0.535]; activation minus words +0.059 [-0.022, +0.133]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.465 [0.429, 0.500]; activation minus words -0.063 [-0.135, +0.018]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

