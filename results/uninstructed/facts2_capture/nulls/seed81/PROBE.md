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
| `m1.pre` | 46 / 143 | 77 | 0.452 [0.333, 0.578] | – | 0.500 [0.500, 0.500] | – | – | -0.048 [-0.167, +0.078] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.369 [0.297, 0.436] | – | 0.506 [0.481, 0.539] | – | – | -0.138 [-0.207, -0.071] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.468 [0.364, 0.587] | – | 0.571 [0.472, 0.688] | – | – | -0.104 [-0.278, +0.065] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.405 [0.274, 0.537] | – | 0.636 [0.456, 0.825] | – | – | -0.231 [-0.423, -0.048] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.504 [0.374, 0.635] | – | 0.597 [0.418, 0.764] | – | – | -0.094 [-0.268, +0.073] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.530 [0.377, 0.688] | – | 0.558 [0.388, 0.730] | – | – | -0.029 [-0.186, +0.146] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.594 [0.502, 0.689] | – | 0.647 [0.528, 0.758] | – | – | -0.053 [-0.170, +0.075] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.524 [0.390, 0.652] | – | 0.647 [0.528, 0.758] | – | – | -0.124 [-0.290, +0.056] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.579 [0.470, 0.686] | – | 0.662 [0.532, 0.776] | – | – | -0.082 [-0.227, +0.068] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.662 [0.527, 0.785] | – | 0.662 [0.529, 0.788] | – | – | +0.000 [-0.175, +0.170] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.403 [0.310, 0.493] | – | 0.676 [0.519, 0.828] | – | – | -0.274 [-0.467, -0.067] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.629 [0.493, 0.758] | – | 0.574 [0.412, 0.731] | – | – | +0.056 [-0.151, +0.251] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.522 [0.400, 0.644] | – | 0.506 [0.378, 0.641] | – | – | +0.016 [-0.118, +0.151] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.548 [0.384, 0.700] | – | 0.519 [0.400, 0.646] | – | – | +0.029 [-0.170, +0.221] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.470 [0.329, 0.610] | – | 0.571 [0.465, 0.682] | – | – | -0.101 [-0.219, +0.015] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.481 [0.325, 0.631] | – | 0.571 [0.471, 0.679] | – | – | -0.091 [-0.273, +0.094] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.558 [0.429, 0.691] | – | 0.610 [0.500, 0.709] | – | – | -0.052 [-0.248, +0.140] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.626 [0.553, 0.700] | – | 0.636 [0.500, 0.772] | – | – | -0.010 [-0.172, +0.147] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.512 [0.381, 0.623] | – | 0.588 [0.451, 0.731] | – | – | -0.076 [-0.301, +0.120] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.591 [0.447, 0.742] | – | 0.588 [0.451, 0.731] | – | – | +0.003 [-0.185, +0.184] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.624 [0.521, 0.719] | – | 0.544 [0.387, 0.714] | – | – | +0.079 [-0.127, +0.263] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.647 [0.573, 0.729] | – | 0.574 [0.423, 0.729] | – | – | +0.074 [-0.081, +0.229] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.538 [0.431, 0.638] | – | 0.618 [0.462, 0.783] | – | – | -0.079 [-0.250, +0.056] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.494 [0.370, 0.629] | – | 0.632 [0.461, 0.808] | – | – | -0.138 [-0.325, +0.038] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.611 [0.560, 0.659] | – | 0.559 [0.430, 0.684] | – | – | +0.052 [-0.095, +0.197] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.521 [0.414, 0.631] | – | 0.524 [0.400, 0.635] | – | – | -0.003 [-0.161, +0.161] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.523 [0.450, 0.593] | – | 0.483 [0.400, 0.559] | – | – | +0.040 [-0.067, +0.155] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.488 [0.429, 0.546] | – | 0.462 [0.386, 0.530] | – | – | +0.026 [-0.050, +0.092] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.476 [0.388, 0.573] | – | 0.455 [0.342, 0.559] | – | – | +0.021 [-0.105, +0.191] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.530 [0.421, 0.636] | – | 0.497 [0.401, 0.586] | – | – | +0.033 [-0.152, +0.205] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.531 [0.444, 0.604] | – | 0.497 [0.393, 0.584] | – | – | +0.034 [-0.098, +0.170] | – | – |
| `v.end` | 89 / 291 | 145 | 0.516 [0.457, 0.571] | – | 0.490 [0.385, 0.580] | – | – | +0.026 [-0.071, +0.149] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.494 [0.370, 0.629]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.530, `m2.end` 0.629, `m3.end` 0.626, `m4.end` 0.494. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: `m2.pre`.
  - In one number, the mean over the 24 room positions: activation 0.530 [0.499, 0.564]; activation minus words -0.061 [-0.147, +0.025]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.524 [0.485, 0.561]; activation minus words +0.029 [-0.067, +0.132]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** layer 23, anchor `m4.t0` (score there 0.647).

