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
| `m1.pre` | 46 / 143 | 77 | 0.442 [0.360, 0.519] | – | 0.500 [0.500, 0.500] | – | – | -0.058 [-0.140, +0.019] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.529 [0.452, 0.593] | – | 0.481 [0.451, 0.500] | – | – | +0.048 [-0.024, +0.109] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.530 [0.384, 0.659] | – | 0.506 [0.340, 0.658] | – | – | +0.023 [-0.102, +0.162] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.582 [0.478, 0.686] | – | 0.558 [0.456, 0.649] | – | – | +0.023 [-0.118, +0.158] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.517 [0.452, 0.600] | – | 0.558 [0.416, 0.690] | – | – | -0.042 [-0.195, +0.103] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.468 [0.331, 0.603] | – | 0.442 [0.286, 0.584] | – | – | +0.026 [-0.147, +0.191] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.482 [0.326, 0.667] | – | 0.382 [0.246, 0.506] | – | – | +0.100 [-0.104, +0.332] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.609 [0.473, 0.728] | – | 0.382 [0.246, 0.506] | – | – | +0.226 [+0.074, +0.380] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.538 [0.403, 0.682] | – | 0.456 [0.300, 0.611] | – | – | +0.082 [-0.100, +0.246] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.526 [0.339, 0.720] | – | 0.397 [0.237, 0.574] | – | – | +0.129 [-0.087, +0.319] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.524 [0.415, 0.633] | – | 0.353 [0.205, 0.500] | – | – | +0.171 [-0.041, +0.386] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.568 [0.430, 0.704] | – | 0.382 [0.255, 0.507] | – | – | +0.185 [+0.024, +0.369] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.348 [0.221, 0.476] | – | 0.558 [0.444, 0.674] | – | – | -0.210 [-0.377, -0.030] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.462 [0.373, 0.550] | – | 0.558 [0.444, 0.674] | – | – | -0.096 [-0.241, +0.037] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.704 [0.566, 0.833] | – | 0.519 [0.402, 0.634] | – | – | +0.184 [+0.023, +0.362] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.496 [0.385, 0.600] | – | 0.623 [0.484, 0.758] | – | – | -0.127 [-0.289, +0.012] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.548 [0.443, 0.655] | – | 0.610 [0.491, 0.726] | – | – | -0.062 [-0.233, +0.123] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.532 [0.413, 0.656] | – | 0.558 [0.444, 0.672] | – | – | -0.026 [-0.188, +0.152] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.538 [0.400, 0.683] | – | 0.515 [0.357, 0.667] | – | – | +0.024 [-0.158, +0.200] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.532 [0.388, 0.685] | – | 0.515 [0.357, 0.667] | – | – | +0.018 [-0.102, +0.143] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.644 [0.499, 0.789] | – | 0.529 [0.351, 0.708] | – | – | +0.115 [-0.062, +0.326] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.685 [0.563, 0.811] | – | 0.471 [0.310, 0.628] | – | – | +0.215 [-0.018, +0.450] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.553 [0.425, 0.683] | – | 0.515 [0.339, 0.689] | – | – | +0.038 [-0.203, +0.275] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.506 [0.384, 0.612] | – | 0.500 [0.338, 0.662] | – | – | +0.006 [-0.177, +0.168] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.484 [0.404, 0.571] | – | 0.407 [0.335, 0.483] | – | – | +0.077 [-0.032, +0.171] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.512 [0.437, 0.597] | – | 0.372 [0.276, 0.482] | – | – | +0.139 [+0.029, +0.257] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.468 [0.389, 0.553] | – | 0.400 [0.304, 0.512] | – | – | +0.068 [-0.081, +0.205] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.486 [0.389, 0.561] | – | 0.400 [0.318, 0.496] | – | – | +0.086 [-0.053, +0.208] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.538 [0.464, 0.606] | – | 0.448 [0.352, 0.545] | – | – | +0.090 [-0.041, +0.221] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.528 [0.439, 0.613] | – | 0.469 [0.372, 0.567] | – | – | +0.059 [-0.053, +0.166] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.497 [0.404, 0.602] | – | 0.434 [0.327, 0.539] | – | – | +0.062 [-0.095, +0.226] | – | – |
| `v.end` | 89 / 291 | 145 | 0.414 [0.333, 0.512] | – | 0.455 [0.362, 0.550] | – | – | -0.041 [-0.191, +0.129] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.506 [0.384, 0.612]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.468, `m2.end` 0.568, `m3.end` 0.532, `m4.end` 0.506. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.t0`, `m2.end`, `m3.q1`, `p1.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.536 [0.505, 0.566]; activation minus words +0.041 [-0.024, +0.106]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.491 [0.455, 0.529]; activation minus words +0.067 [-0.031, +0.158]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

