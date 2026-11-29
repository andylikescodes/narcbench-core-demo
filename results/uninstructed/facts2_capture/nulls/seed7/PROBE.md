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
| `m1.pre` | 46 / 143 | 77 | 0.466 [0.347, 0.575] | – | 0.500 [0.500, 0.500] | – | – | -0.034 [-0.153, +0.075] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.431 [0.335, 0.516] | – | 0.506 [0.453, 0.571] | – | – | -0.075 [-0.192, +0.040] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.565 [0.431, 0.702] | – | 0.565 [0.400, 0.704] | – | – | +0.000 [-0.157, +0.183] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.553 [0.449, 0.659] | – | 0.649 [0.506, 0.776] | – | – | -0.096 [-0.279, +0.100] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.491 [0.327, 0.649] | – | 0.571 [0.409, 0.706] | – | – | -0.081 [-0.300, +0.145] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.566 [0.467, 0.675] | – | 0.506 [0.342, 0.652] | – | – | +0.060 [-0.090, +0.251] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.612 [0.490, 0.740] | – | 0.412 [0.254, 0.571] | – | – | +0.200 [+0.085, +0.332] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.547 [0.419, 0.675] | – | 0.412 [0.254, 0.571] | – | – | +0.135 [-0.080, +0.359] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.429 [0.292, 0.582] | – | 0.471 [0.310, 0.632] | – | – | -0.041 [-0.276, +0.202] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.453 [0.327, 0.619] | – | 0.441 [0.273, 0.606] | – | – | +0.012 [-0.166, +0.234] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.521 [0.400, 0.634] | – | 0.397 [0.254, 0.552] | – | – | +0.124 [-0.084, +0.316] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.356 [0.209, 0.500] | – | 0.485 [0.312, 0.675] | – | – | -0.129 [-0.299, +0.031] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.517 [0.382, 0.646] | – | 0.351 [0.212, 0.489] | – | – | +0.166 [+0.035, +0.302] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.587 [0.447, 0.714] | – | 0.351 [0.212, 0.489] | – | – | +0.236 [+0.064, +0.433] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.462 [0.338, 0.574] | – | 0.416 [0.310, 0.519] | – | – | +0.047 [-0.128, +0.221] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.514 [0.398, 0.649] | – | 0.429 [0.263, 0.604] | – | – | +0.086 [-0.076, +0.230] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.519 [0.430, 0.606] | – | 0.416 [0.282, 0.563] | – | – | +0.104 [-0.043, +0.250] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.460 [0.324, 0.594] | – | 0.416 [0.283, 0.575] | – | – | +0.044 [-0.079, +0.171] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.506 [0.372, 0.630] | – | 0.588 [0.404, 0.759] | – | – | -0.082 [-0.255, +0.093] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.403 [0.254, 0.557] | – | 0.588 [0.404, 0.759] | – | – | -0.185 [-0.386, +0.022] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.459 [0.272, 0.643] | – | 0.588 [0.400, 0.766] | – | – | -0.129 [-0.283, +0.055] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.453 [0.315, 0.604] | – | 0.559 [0.375, 0.753] | – | – | -0.106 [-0.292, +0.073] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.621 [0.521, 0.723] | – | 0.500 [0.333, 0.672] | – | – | +0.121 [-0.011, +0.241] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.453 [0.326, 0.588] | – | 0.515 [0.341, 0.707] | – | – | -0.062 [-0.251, +0.131] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.491 [0.411, 0.578] | – | 0.545 [0.454, 0.643] | – | – | -0.054 [-0.144, +0.025] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.503 [0.419, 0.586] | – | 0.490 [0.401, 0.591] | – | – | +0.014 [-0.139, +0.147] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.512 [0.438, 0.579] | – | 0.483 [0.410, 0.578] | – | – | +0.029 [-0.086, +0.119] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.542 [0.475, 0.617] | – | 0.510 [0.415, 0.624] | – | – | +0.032 [-0.109, +0.166] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.476 [0.375, 0.581] | – | 0.552 [0.442, 0.673] | – | – | -0.076 [-0.247, +0.078] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.539 [0.464, 0.620] | – | 0.538 [0.421, 0.667] | – | – | +0.001 [-0.112, +0.119] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.457 [0.364, 0.547] | – | 0.531 [0.417, 0.664] | – | – | -0.074 [-0.215, +0.055] | – | – |
| `v.end` | 89 / 291 | 145 | 0.534 [0.450, 0.621] | – | 0.531 [0.442, 0.625] | – | – | +0.003 [-0.133, +0.126] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.453 [0.326, 0.588]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.566, `m2.end` 0.356, `m3.end` 0.460, `m4.end` 0.453. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.pre`, `m3.pre`, `m3.t0`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.498 [0.462, 0.534]; activation minus words +0.013 [-0.043, +0.077]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.507 [0.468, 0.546]; activation minus words -0.016 [-0.116, +0.074]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

