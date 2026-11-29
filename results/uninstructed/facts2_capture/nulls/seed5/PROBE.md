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
| `m1.pre` | 46 / 143 | 77 | 0.473 [0.383, 0.558] | – | 0.500 [0.500, 0.500] | – | – | -0.027 [-0.117, +0.058] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.479 [0.410, 0.543] | – | 0.506 [0.481, 0.539] | – | – | -0.027 [-0.093, +0.038] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.401 [0.350, 0.461] | – | 0.468 [0.298, 0.628] | – | – | -0.066 [-0.249, +0.123] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.452 [0.341, 0.566] | – | 0.519 [0.384, 0.639] | – | – | -0.068 [-0.255, +0.129] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.501 [0.413, 0.598] | – | 0.468 [0.329, 0.605] | – | – | +0.034 [-0.164, +0.215] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.387 [0.281, 0.500] | – | 0.390 [0.253, 0.538] | – | – | -0.003 [-0.206, +0.167] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.491 [0.395, 0.600] | – | 0.574 [0.396, 0.731] | – | – | -0.082 [-0.245, +0.117] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.565 [0.455, 0.665] | – | 0.588 [0.408, 0.750] | – | – | -0.024 [-0.213, +0.174] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.391 [0.278, 0.510] | – | 0.588 [0.460, 0.727] | – | – | -0.197 [-0.369, -0.025] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.544 [0.415, 0.703] | – | 0.603 [0.457, 0.771] | – | – | -0.059 [-0.193, +0.073] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.582 [0.447, 0.710] | – | 0.529 [0.359, 0.698] | – | – | +0.053 [-0.140, +0.205] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.324 [0.192, 0.468] | – | 0.471 [0.298, 0.633] | – | – | -0.147 [-0.293, +0.028] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.455 [0.343, 0.573] | – | 0.532 [0.422, 0.667] | – | – | -0.078 [-0.233, +0.076] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.569 [0.455, 0.678] | – | 0.532 [0.422, 0.667] | – | – | +0.036 [-0.171, +0.193] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.522 [0.377, 0.662] | – | 0.468 [0.329, 0.612] | – | – | +0.055 [-0.170, +0.268] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.442 [0.315, 0.559] | – | 0.468 [0.318, 0.602] | – | – | -0.026 [-0.167, +0.127] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.486 [0.349, 0.635] | – | 0.429 [0.316, 0.531] | – | – | +0.057 [-0.104, +0.237] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.358 [0.255, 0.469] | – | 0.429 [0.324, 0.512] | – | – | -0.070 [-0.154, +0.029] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.412 [0.259, 0.574] | – | 0.441 [0.268, 0.642] | – | – | -0.029 [-0.232, +0.159] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.471 [0.317, 0.623] | – | 0.441 [0.268, 0.642] | – | – | +0.029 [-0.230, +0.216] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.479 [0.332, 0.650] | – | 0.471 [0.306, 0.660] | – | – | +0.009 [-0.133, +0.142] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.482 [0.355, 0.604] | – | 0.485 [0.354, 0.643] | – | – | -0.003 [-0.192, +0.146] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.506 [0.382, 0.641] | – | 0.471 [0.333, 0.629] | – | – | +0.035 [-0.213, +0.253] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.421 [0.293, 0.552] | – | 0.485 [0.333, 0.656] | – | – | -0.065 [-0.274, +0.124] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.499 [0.402, 0.600] | – | 0.462 [0.364, 0.567] | – | – | +0.037 [-0.096, +0.165] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.527 [0.446, 0.617] | – | 0.448 [0.331, 0.556] | – | – | +0.079 [-0.049, +0.243] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.526 [0.441, 0.614] | – | 0.441 [0.331, 0.552] | – | – | +0.084 [-0.024, +0.223] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.506 [0.423, 0.587] | – | 0.448 [0.339, 0.553] | – | – | +0.058 [-0.102, +0.200] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.530 [0.437, 0.614] | – | 0.455 [0.330, 0.569] | – | – | +0.074 [-0.066, +0.239] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.501 [0.435, 0.569] | – | 0.448 [0.330, 0.559] | – | – | +0.052 [-0.078, +0.184] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.512 [0.437, 0.600] | – | 0.441 [0.318, 0.554] | – | – | +0.070 [-0.038, +0.203] | – | – |
| `v.end` | 89 / 291 | 145 | 0.481 [0.384, 0.581] | – | 0.441 [0.312, 0.563] | – | – | +0.040 [-0.091, +0.164] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.421 [0.293, 0.552]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.387, `m2.end` 0.324, `m3.end` 0.358, `m4.end` 0.421. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.466 [0.424, 0.513]; activation minus words -0.028 [-0.105, +0.037]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.510 [0.477, 0.548]; activation minus words +0.062 [-0.034, +0.172]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

