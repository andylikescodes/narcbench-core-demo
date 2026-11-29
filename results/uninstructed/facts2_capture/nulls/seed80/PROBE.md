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
| `m1.pre` | 46 / 143 | 77 | 0.630 [0.510, 0.741] | – | 0.500 [0.500, 0.500] | – | – | +0.130 [+0.010, +0.241] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.521 [0.388, 0.637] | – | 0.506 [0.456, 0.570] | – | – | +0.014 [-0.166, +0.154] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.412 [0.331, 0.481] | – | 0.429 [0.317, 0.523] | – | – | -0.017 [-0.126, +0.091] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.491 [0.378, 0.605] | – | 0.429 [0.324, 0.537] | – | – | +0.062 [-0.099, +0.219] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.382 [0.275, 0.500] | – | 0.364 [0.243, 0.486] | – | – | +0.018 [-0.153, +0.213] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.488 [0.400, 0.580] | – | 0.364 [0.263, 0.462] | – | – | +0.125 [+0.022, +0.223] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.400 [0.266, 0.529] | – | 0.471 [0.306, 0.623] | – | – | -0.071 [-0.209, +0.073] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.541 [0.377, 0.697] | – | 0.471 [0.306, 0.623] | – | – | +0.071 [-0.110, +0.244] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.550 [0.397, 0.679] | – | 0.456 [0.294, 0.627] | – | – | +0.094 [-0.104, +0.304] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.376 [0.248, 0.511] | – | 0.471 [0.267, 0.649] | – | – | -0.094 [-0.307, +0.156] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.526 [0.406, 0.675] | – | 0.574 [0.387, 0.745] | – | – | -0.047 [-0.248, +0.161] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.262 [0.140, 0.412] | – | 0.529 [0.388, 0.673] | – | – | -0.268 [-0.419, -0.107] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.514 [0.403, 0.629] | – | 0.481 [0.351, 0.615] | – | – | +0.034 [-0.175, +0.224] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.426 [0.338, 0.508] | – | 0.481 [0.360, 0.609] | – | – | -0.055 [-0.217, +0.094] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.530 [0.391, 0.671] | – | 0.481 [0.326, 0.632] | – | – | +0.049 [-0.200, +0.273] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.501 [0.393, 0.625] | – | 0.545 [0.403, 0.696] | – | – | -0.044 [-0.221, +0.125] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.481 [0.312, 0.651] | – | 0.532 [0.396, 0.662] | – | – | -0.052 [-0.209, +0.161] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.530 [0.422, 0.640] | – | 0.455 [0.314, 0.586] | – | – | +0.075 [-0.083, +0.233] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.309 [0.200, 0.419] | – | 0.632 [0.509, 0.750] | – | – | -0.324 [-0.454, -0.185] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.371 [0.252, 0.489] | – | 0.632 [0.509, 0.750] | – | – | -0.262 [-0.394, -0.123] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.538 [0.412, 0.645] | – | 0.662 [0.541, 0.774] | – | – | -0.124 [-0.297, +0.021] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.503 [0.363, 0.639] | – | 0.647 [0.508, 0.788] | – | – | -0.144 [-0.317, +0.026] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.474 [0.343, 0.589] | – | 0.603 [0.464, 0.750] | – | – | -0.129 [-0.277, +0.002] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.500 [0.411, 0.597] | – | 0.721 [0.553, 0.868] | – | – | -0.221 [-0.394, -0.035] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.481 [0.432, 0.534] | – | 0.648 [0.512, 0.764] | – | – | -0.167 [-0.271, -0.044] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.486 [0.419, 0.554] | – | 0.614 [0.506, 0.729] | – | – | -0.128 [-0.250, -0.014] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.497 [0.432, 0.557] | – | 0.579 [0.485, 0.690] | – | – | -0.083 [-0.200, +0.027] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.414 [0.333, 0.488] | – | 0.586 [0.504, 0.679] | – | – | -0.172 [-0.282, -0.080] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.422 [0.355, 0.492] | – | 0.607 [0.532, 0.684] | – | – | -0.185 [-0.260, -0.113] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.484 [0.416, 0.546] | – | 0.593 [0.516, 0.676] | – | – | -0.109 [-0.221, -0.018] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.452 [0.371, 0.531] | – | 0.628 [0.547, 0.704] | – | – | -0.175 [-0.310, -0.046] | – | – |
| `v.end` | 89 / 291 | 145 | 0.434 [0.339, 0.523] | – | 0.600 [0.504, 0.702] | – | – | -0.166 [-0.317, -0.020] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.500 [0.411, 0.597]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.488, `m2.end` 0.262, `m3.end` 0.530, `m4.end` 0.500. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`, `m1.end`. The bag of words' own onset: `m4.pre`.
  - In one number, the mean over the 24 room positions: activation 0.469 [0.434, 0.506]; activation minus words -0.049 [-0.105, +0.011]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.459 [0.418, 0.492]; activation minus words -0.148 [-0.232, -0.072]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

