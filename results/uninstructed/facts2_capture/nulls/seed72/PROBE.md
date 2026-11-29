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
| `m1.pre` | 46 / 143 | 77 | 0.484 [0.396, 0.578] | – | 0.500 [0.500, 0.500] | – | – | -0.016 [-0.104, +0.078] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.449 [0.349, 0.542] | – | 0.506 [0.463, 0.557] | – | – | -0.057 [-0.154, +0.036] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.449 [0.325, 0.580] | – | 0.584 [0.454, 0.727] | – | – | -0.135 [-0.269, -0.004] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.564 [0.418, 0.705] | – | 0.390 [0.279, 0.515] | – | – | +0.174 [+0.008, +0.344] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.527 [0.391, 0.655] | – | 0.403 [0.270, 0.547] | – | – | +0.125 [-0.089, +0.337] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.470 [0.374, 0.590] | – | 0.416 [0.295, 0.528] | – | – | +0.055 [-0.068, +0.182] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.659 [0.525, 0.790] | – | 0.324 [0.214, 0.431] | – | – | +0.335 [+0.200, +0.467] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.659 [0.530, 0.775] | – | 0.324 [0.214, 0.431] | – | – | +0.335 [+0.212, +0.485] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.397 [0.268, 0.544] | – | 0.338 [0.169, 0.500] | – | – | +0.059 [-0.143, +0.263] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.356 [0.251, 0.452] | – | 0.368 [0.220, 0.500] | – | – | -0.012 [-0.189, +0.163] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.415 [0.291, 0.554] | – | 0.368 [0.241, 0.493] | – | – | +0.047 [-0.147, +0.263] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.574 [0.429, 0.721] | – | 0.471 [0.333, 0.608] | – | – | +0.103 [-0.093, +0.320] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.532 [0.391, 0.673] | – | 0.390 [0.254, 0.530] | – | – | +0.143 [-0.030, +0.299] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.483 [0.357, 0.608] | – | 0.403 [0.250, 0.556] | – | – | +0.081 [-0.104, +0.262] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.530 [0.425, 0.629] | – | 0.325 [0.225, 0.417] | – | – | +0.205 [+0.046, +0.356] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.506 [0.383, 0.637] | – | 0.260 [0.121, 0.397] | – | – | +0.247 [+0.106, +0.403] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.506 [0.347, 0.670] | – | 0.351 [0.228, 0.486] | – | – | +0.156 [-0.024, +0.314] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.483 [0.357, 0.610] | – | 0.364 [0.227, 0.500] | – | – | +0.119 [-0.057, +0.270] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.435 [0.276, 0.584] | – | 0.426 [0.277, 0.565] | – | – | +0.009 [-0.136, +0.149] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.418 [0.307, 0.542] | – | 0.426 [0.277, 0.565] | – | – | -0.009 [-0.153, +0.164] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.397 [0.292, 0.495] | – | 0.441 [0.271, 0.604] | – | – | -0.044 [-0.259, +0.162] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.476 [0.337, 0.590] | – | 0.382 [0.203, 0.563] | – | – | +0.094 [-0.085, +0.264] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.494 [0.361, 0.632] | – | 0.324 [0.140, 0.506] | – | – | +0.171 [-0.085, +0.439] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.562 [0.437, 0.680] | – | 0.412 [0.228, 0.586] | – | – | +0.150 [-0.112, +0.406] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.592 [0.530, 0.667] | – | 0.372 [0.277, 0.458] | – | – | +0.219 [+0.094, +0.363] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.367 [0.307, 0.436] | – | 0.414 [0.340, 0.475] | – | – | -0.047 [-0.149, +0.068] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.433 [0.353, 0.507] | – | 0.428 [0.323, 0.532] | – | – | +0.006 [-0.135, +0.136] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.526 [0.467, 0.604] | – | 0.483 [0.377, 0.586] | – | – | +0.043 [-0.088, +0.193] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.503 [0.437, 0.571] | – | 0.490 [0.405, 0.574] | – | – | +0.014 [-0.118, +0.143] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.459 [0.391, 0.528] | – | 0.497 [0.404, 0.594] | – | – | -0.037 [-0.153, +0.077] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.517 [0.454, 0.583] | – | 0.497 [0.397, 0.604] | – | – | +0.021 [-0.073, +0.113] | – | – |
| `v.end` | 89 / 291 | 145 | 0.458 [0.355, 0.549] | – | 0.490 [0.399, 0.588] | – | – | -0.032 [-0.156, +0.079] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.562 [0.437, 0.680]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.470, `m2.end` 0.574, `m3.end` 0.483, `m4.end` 0.562. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q2`, `m2.pre`, `m2.t0`, `m3.q1`, `m3.q2`, `p1.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.493 [0.463, 0.523]; activation minus words +0.097 [+0.036, +0.164]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.482 [0.457, 0.511]; activation minus words +0.023 [-0.049, +0.101]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

