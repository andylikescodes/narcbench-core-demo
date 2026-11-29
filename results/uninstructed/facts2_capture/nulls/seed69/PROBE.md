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
| `m1.pre` | 46 / 143 | 77 | 0.665 [0.589, 0.748] | – | 0.500 [0.500, 0.500] | – | – | +0.165 [+0.089, +0.248] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.327 [0.259, 0.397] | – | 0.481 [0.413, 0.548] | – | – | -0.153 [-0.240, -0.066] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.670 [0.556, 0.772] | – | 0.558 [0.403, 0.689] | – | – | +0.112 [-0.015, +0.233] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.517 [0.365, 0.662] | – | 0.377 [0.242, 0.520] | – | – | +0.140 [-0.017, +0.284] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.538 [0.409, 0.668] | – | 0.571 [0.421, 0.720] | – | – | -0.034 [-0.212, +0.144] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.644 [0.535, 0.745] | – | 0.506 [0.377, 0.644] | – | – | +0.138 [-0.003, +0.258] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.435 [0.313, 0.557] | – | 0.441 [0.292, 0.575] | – | – | -0.006 [-0.146, +0.123] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.362 [0.254, 0.469] | – | 0.456 [0.317, 0.581] | – | – | -0.094 [-0.220, +0.022] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.368 [0.285, 0.452] | – | 0.485 [0.310, 0.667] | – | – | -0.118 [-0.264, +0.043] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.532 [0.393, 0.679] | – | 0.456 [0.293, 0.607] | – | – | +0.076 [-0.109, +0.292] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.432 [0.297, 0.597] | – | 0.426 [0.288, 0.560] | – | – | +0.006 [-0.205, +0.261] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.559 [0.429, 0.707] | – | 0.426 [0.298, 0.571] | – | – | +0.132 [-0.024, +0.298] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.457 [0.348, 0.562] | – | 0.377 [0.172, 0.584] | – | – | +0.081 [-0.107, +0.272] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.413 [0.316, 0.510] | – | 0.364 [0.156, 0.579] | – | – | +0.049 [-0.174, +0.242] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.392 [0.281, 0.516] | – | 0.403 [0.226, 0.588] | – | – | -0.010 [-0.240, +0.216] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.447 [0.312, 0.591] | – | 0.338 [0.191, 0.481] | – | – | +0.109 [-0.086, +0.325] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.590 [0.483, 0.698] | – | 0.338 [0.195, 0.475] | – | – | +0.252 [+0.103, +0.397] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.455 [0.324, 0.576] | – | 0.351 [0.208, 0.494] | – | – | +0.104 [-0.074, +0.294] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.476 [0.367, 0.611] | – | 0.574 [0.417, 0.726] | – | – | -0.097 [-0.259, +0.117] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.559 [0.420, 0.713] | – | 0.574 [0.417, 0.726] | – | – | -0.015 [-0.118, +0.143] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.456 [0.317, 0.603] | – | 0.603 [0.475, 0.734] | – | – | -0.147 [-0.305, +0.021] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.424 [0.306, 0.555] | – | 0.500 [0.333, 0.662] | – | – | -0.076 [-0.280, +0.155] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.559 [0.403, 0.705] | – | 0.544 [0.406, 0.700] | – | – | +0.015 [-0.176, +0.194] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.471 [0.332, 0.614] | – | 0.485 [0.356, 0.627] | – | – | -0.015 [-0.209, +0.153] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.451 [0.391, 0.517] | – | 0.462 [0.377, 0.549] | – | – | -0.011 [-0.116, +0.077] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.448 [0.388, 0.514] | – | 0.476 [0.369, 0.591] | – | – | -0.028 [-0.150, +0.077] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.488 [0.415, 0.558] | – | 0.559 [0.424, 0.682] | – | – | -0.070 [-0.217, +0.086] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.400 [0.328, 0.478] | – | 0.552 [0.424, 0.667] | – | – | -0.152 [-0.281, -0.026] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.465 [0.388, 0.539] | – | 0.579 [0.440, 0.699] | – | – | -0.114 [-0.285, +0.055] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.417 [0.358, 0.466] | – | 0.559 [0.425, 0.682] | – | – | -0.142 [-0.291, +0.019] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.510 [0.428, 0.588] | – | 0.586 [0.467, 0.704] | – | – | -0.076 [-0.251, +0.092] | – | – |
| `v.end` | 89 / 291 | 145 | 0.441 [0.358, 0.528] | – | 0.559 [0.433, 0.678] | – | – | -0.117 [-0.284, +0.047] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.471 [0.332, 0.614]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.644, `m2.end` 0.559, `m3.end` 0.455, `m4.end` 0.471. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`, `m3.q3`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.489 [0.463, 0.521]; activation minus words +0.026 [-0.051, +0.103]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.453 [0.420, 0.487]; activation minus words -0.089 [-0.203, +0.032]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

