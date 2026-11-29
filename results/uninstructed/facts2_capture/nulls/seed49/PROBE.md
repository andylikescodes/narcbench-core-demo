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
| `m1.pre` | 46 / 143 | 77 | 0.512 [0.419, 0.613] | – | 0.500 [0.500, 0.500] | – | – | +0.012 [-0.081, +0.113] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.496 [0.386, 0.593] | – | 0.506 [0.481, 0.539] | – | – | -0.010 [-0.134, +0.096] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.439 [0.326, 0.556] | – | 0.565 [0.438, 0.684] | – | – | -0.126 [-0.245, -0.018] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.361 [0.239, 0.495] | – | 0.545 [0.393, 0.685] | – | – | -0.184 [-0.346, -0.009] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.629 [0.491, 0.765] | – | 0.455 [0.329, 0.589] | – | – | +0.174 [+0.012, +0.327] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.590 [0.465, 0.721] | – | 0.377 [0.275, 0.475] | – | – | +0.213 [+0.078, +0.373] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.456 [0.334, 0.585] | – | 0.632 [0.443, 0.786] | – | – | -0.176 [-0.331, +0.018] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.400 [0.270, 0.503] | – | 0.632 [0.443, 0.786] | – | – | -0.232 [-0.429, -0.020] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.515 [0.363, 0.661] | – | 0.544 [0.375, 0.703] | – | – | -0.029 [-0.270, +0.208] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.424 [0.270, 0.558] | – | 0.485 [0.321, 0.649] | – | – | -0.062 [-0.334, +0.171] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.432 [0.293, 0.563] | – | 0.529 [0.359, 0.685] | – | – | -0.097 [-0.237, +0.041] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.353 [0.228, 0.486] | – | 0.515 [0.338, 0.679] | – | – | -0.162 [-0.351, +0.039] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.532 [0.411, 0.655] | – | 0.494 [0.319, 0.667] | – | – | +0.039 [-0.183, +0.279] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.460 [0.317, 0.591] | – | 0.481 [0.297, 0.667] | – | – | -0.021 [-0.240, +0.187] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.548 [0.362, 0.716] | – | 0.442 [0.262, 0.619] | – | – | +0.106 [-0.125, +0.347] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.400 [0.322, 0.477] | – | 0.442 [0.286, 0.611] | – | – | -0.042 [-0.235, +0.146] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.442 [0.296, 0.588] | – | 0.416 [0.250, 0.579] | – | – | +0.026 [-0.215, +0.291] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.574 [0.449, 0.691] | – | 0.429 [0.271, 0.582] | – | – | +0.145 [-0.051, +0.349] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.532 [0.403, 0.661] | – | 0.471 [0.298, 0.638] | – | – | +0.062 [-0.138, +0.272] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.444 [0.345, 0.553] | – | 0.471 [0.298, 0.638] | – | – | -0.026 [-0.256, +0.206] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.494 [0.339, 0.659] | – | 0.456 [0.296, 0.611] | – | – | +0.038 [-0.160, +0.226] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.588 [0.431, 0.750] | – | 0.544 [0.351, 0.731] | – | – | +0.044 [-0.214, +0.324] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.426 [0.284, 0.587] | – | 0.574 [0.389, 0.750] | – | – | -0.147 [-0.358, +0.078] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.471 [0.280, 0.656] | – | 0.588 [0.403, 0.778] | – | – | -0.118 [-0.338, +0.123] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.473 [0.347, 0.582] | – | 0.503 [0.392, 0.619] | – | – | -0.030 [-0.138, +0.076] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.450 [0.344, 0.556] | – | 0.448 [0.348, 0.543] | – | – | +0.001 [-0.153, +0.156] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.523 [0.446, 0.597] | – | 0.393 [0.294, 0.510] | – | – | +0.130 [+0.023, +0.230] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.411 [0.323, 0.484] | – | 0.400 [0.296, 0.522] | – | – | +0.011 [-0.163, +0.156] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.469 [0.367, 0.571] | – | 0.359 [0.265, 0.477] | – | – | +0.110 [-0.020, +0.253] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.560 [0.452, 0.667] | – | 0.386 [0.304, 0.486] | – | – | +0.174 [+0.021, +0.323] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.481 [0.386, 0.567] | – | 0.359 [0.260, 0.468] | – | – | +0.123 [-0.017, +0.252] | – | – |
| `v.end` | 89 / 291 | 145 | 0.481 [0.410, 0.543] | – | 0.352 [0.245, 0.467] | – | – | +0.130 [-0.018, +0.264] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.471 [0.280, 0.656]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.590, `m2.end` 0.353, `m3.end` 0.574, `m4.end` 0.471. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.q3`, `m1.end`, `p2.pre`, `p3.end`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.480 [0.439, 0.521]; activation minus words -0.024 [-0.112, +0.069]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.481 [0.426, 0.531]; activation minus words +0.081 [-0.026, +0.181]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

