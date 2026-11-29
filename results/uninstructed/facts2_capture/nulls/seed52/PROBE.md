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
| `m1.pre` | 46 / 143 | 77 | 0.540 [0.441, 0.647] | – | 0.500 [0.500, 0.500] | – | – | +0.040 [-0.059, +0.147] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.488 [0.427, 0.554] | – | 0.506 [0.481, 0.539] | – | – | -0.018 [-0.078, +0.045] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.429 [0.303, 0.567] | – | 0.292 [0.163, 0.430] | – | – | +0.136 [-0.013, +0.314] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.587 [0.475, 0.695] | – | 0.403 [0.273, 0.542] | – | – | +0.184 [+0.019, +0.325] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.483 [0.374, 0.597] | – | 0.442 [0.309, 0.578] | – | – | +0.042 [-0.115, +0.223] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.605 [0.455, 0.740] | – | 0.519 [0.407, 0.648] | – | – | +0.086 [-0.078, +0.259] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.544 [0.419, 0.647] | – | 0.412 [0.242, 0.589] | – | – | +0.132 [-0.073, +0.307] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.403 [0.256, 0.562] | – | 0.382 [0.225, 0.556] | – | – | +0.021 [-0.220, +0.228] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.647 [0.530, 0.776] | – | 0.353 [0.196, 0.500] | – | – | +0.294 [+0.121, +0.493] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.506 [0.357, 0.663] | – | 0.309 [0.141, 0.500] | – | – | +0.197 [+0.058, +0.330] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.435 [0.308, 0.592] | – | 0.382 [0.225, 0.557] | – | – | +0.053 [-0.183, +0.303] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.324 [0.233, 0.429] | – | 0.309 [0.136, 0.500] | – | – | +0.015 [-0.180, +0.200] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.621 [0.511, 0.738] | – | 0.455 [0.310, 0.597] | – | – | +0.166 [-0.008, +0.366] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.501 [0.386, 0.636] | – | 0.468 [0.314, 0.621] | – | – | +0.034 [-0.191, +0.287] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.475 [0.323, 0.622] | – | 0.442 [0.322, 0.566] | – | – | +0.034 [-0.143, +0.227] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.504 [0.371, 0.637] | – | 0.455 [0.344, 0.564] | – | – | +0.049 [-0.114, +0.216] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.418 [0.354, 0.483] | – | 0.468 [0.311, 0.627] | – | – | -0.049 [-0.218, +0.121] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.382 [0.252, 0.527] | – | 0.429 [0.319, 0.539] | – | – | -0.047 [-0.160, +0.071] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.515 [0.406, 0.619] | – | 0.368 [0.209, 0.537] | – | – | +0.147 [-0.039, +0.306] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.362 [0.250, 0.482] | – | 0.368 [0.209, 0.537] | – | – | -0.006 [-0.237, +0.198] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.432 [0.297, 0.563] | – | 0.382 [0.226, 0.548] | – | – | +0.050 [-0.181, +0.245] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.474 [0.319, 0.626] | – | 0.353 [0.214, 0.507] | – | – | +0.121 [-0.117, +0.347] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.347 [0.230, 0.489] | – | 0.397 [0.269, 0.515] | – | – | -0.050 [-0.238, +0.163] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.544 [0.423, 0.669] | – | 0.471 [0.316, 0.619] | – | – | +0.074 [-0.118, +0.278] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.473 [0.412, 0.543] | – | 0.372 [0.273, 0.471] | – | – | +0.101 [-0.017, +0.215] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.411 [0.290, 0.536] | – | 0.310 [0.220, 0.414] | – | – | +0.101 [-0.077, +0.272] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.484 [0.412, 0.569] | – | 0.331 [0.234, 0.442] | – | – | +0.153 [+0.042, +0.269] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.497 [0.412, 0.580] | – | 0.359 [0.269, 0.461] | – | – | +0.138 [-0.003, +0.264] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.508 [0.412, 0.606] | – | 0.434 [0.329, 0.549] | – | – | +0.073 [-0.121, +0.237] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.469 [0.357, 0.570] | – | 0.469 [0.372, 0.576] | – | – | +0.000 [-0.165, +0.153] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.510 [0.419, 0.600] | – | 0.476 [0.370, 0.587] | – | – | +0.034 [-0.127, +0.187] | – | – |
| `v.end` | 89 / 291 | 145 | 0.517 [0.409, 0.620] | – | 0.441 [0.361, 0.534] | – | – | +0.076 [-0.034, +0.176] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.544 [0.423, 0.669]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.605, `m2.end` 0.324, `m3.end` 0.382, `m4.end` 0.544. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q2`, `m2.q1`, `m2.q2`, `p2.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.482 [0.450, 0.514]; activation minus words +0.071 [-0.008, +0.135]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.484 [0.448, 0.520]; activation minus words +0.084 [-0.021, +0.169]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

