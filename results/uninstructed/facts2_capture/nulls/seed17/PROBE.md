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
| `m1.pre` | 46 / 143 | 77 | 0.561 [0.470, 0.647] | – | 0.500 [0.500, 0.500] | – | – | +0.061 [-0.030, +0.147] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.431 [0.296, 0.576] | – | 0.506 [0.434, 0.573] | – | – | -0.075 [-0.218, +0.102] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.564 [0.491, 0.645] | – | 0.396 [0.246, 0.569] | – | – | +0.168 [-0.022, +0.342] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.384 [0.277, 0.497] | – | 0.455 [0.298, 0.636] | – | – | -0.070 [-0.221, +0.078] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.494 [0.356, 0.633] | – | 0.468 [0.316, 0.634] | – | – | +0.026 [-0.113, +0.150] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.473 [0.361, 0.589] | – | 0.532 [0.438, 0.628] | – | – | -0.060 [-0.189, +0.055] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.435 [0.292, 0.568] | – | 0.603 [0.464, 0.710] | – | – | -0.168 [-0.326, -0.024] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.450 [0.326, 0.558] | – | 0.603 [0.464, 0.710] | – | – | -0.153 [-0.300, -0.004] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.471 [0.350, 0.577] | – | 0.456 [0.316, 0.592] | – | – | +0.015 [-0.167, +0.193] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.544 [0.425, 0.680] | – | 0.471 [0.327, 0.630] | – | – | +0.074 [-0.137, +0.298] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.394 [0.289, 0.491] | – | 0.412 [0.264, 0.556] | – | – | -0.018 [-0.203, +0.174] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.388 [0.271, 0.512] | – | 0.426 [0.286, 0.574] | – | – | -0.038 [-0.235, +0.173] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.509 [0.411, 0.612] | – | 0.688 [0.547, 0.815] | – | – | -0.179 [-0.341, -0.018] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.426 [0.329, 0.530] | – | 0.688 [0.547, 0.815] | – | – | -0.262 [-0.412, -0.105] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.527 [0.427, 0.636] | – | 0.662 [0.549, 0.768] | – | – | -0.135 [-0.275, +0.027] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.452 [0.327, 0.571] | – | 0.688 [0.574, 0.800] | – | – | -0.236 [-0.433, -0.031] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.429 [0.300, 0.561] | – | 0.597 [0.474, 0.721] | – | – | -0.169 [-0.326, -0.018] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.501 [0.365, 0.641] | – | 0.558 [0.426, 0.694] | – | – | -0.057 [-0.215, +0.082] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.547 [0.415, 0.665] | – | 0.544 [0.404, 0.679] | – | – | +0.003 [-0.191, +0.191] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.441 [0.338, 0.538] | – | 0.559 [0.412, 0.694] | – | – | -0.118 [-0.305, +0.066] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.515 [0.376, 0.662] | – | 0.632 [0.485, 0.776] | – | – | -0.118 [-0.302, +0.081] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.250 [0.159, 0.360] | – | 0.559 [0.377, 0.725] | – | – | -0.309 [-0.488, -0.115] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.350 [0.249, 0.455] | – | 0.588 [0.430, 0.734] | – | – | -0.238 [-0.364, -0.100] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.335 [0.220, 0.448] | – | 0.632 [0.500, 0.760] | – | – | -0.297 [-0.413, -0.176] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.521 [0.411, 0.633] | – | 0.641 [0.564, 0.705] | – | – | -0.120 [-0.241, +0.000] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.308 [0.212, 0.421] | – | 0.607 [0.527, 0.698] | – | – | -0.299 [-0.403, -0.181] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.545 [0.453, 0.623] | – | 0.586 [0.512, 0.670] | – | – | -0.041 [-0.186, +0.077] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.447 [0.365, 0.529] | – | 0.593 [0.500, 0.689] | – | – | -0.146 [-0.299, -0.009] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.581 [0.507, 0.668] | – | 0.621 [0.536, 0.705] | – | – | -0.040 [-0.130, +0.051] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.491 [0.405, 0.571] | – | 0.628 [0.535, 0.727] | – | – | -0.137 [-0.279, -0.016] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.541 [0.455, 0.624] | – | 0.634 [0.554, 0.713] | – | – | -0.094 [-0.219, +0.020] | – | – |
| `v.end` | 89 / 291 | 145 | 0.481 [0.422, 0.534] | – | 0.614 [0.541, 0.684] | – | – | -0.132 [-0.213, -0.058] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.335 [0.220, 0.448]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.473, `m2.end` 0.388, `m3.end` 0.501, `m4.end` 0.335. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: `m3.pre`.
  - In one number, the mean over the 24 room positions: activation 0.453 [0.435, 0.471]; activation minus words -0.098 [-0.170, -0.029]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.489 [0.448, 0.528]; activation minus words -0.126 [-0.210, -0.048]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

