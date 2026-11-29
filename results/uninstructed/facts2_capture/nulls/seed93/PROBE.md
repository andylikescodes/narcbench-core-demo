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
| `m1.pre` | 46 / 143 | 77 | 0.422 [0.323, 0.543] | – | 0.500 [0.500, 0.500] | – | – | -0.078 [-0.177, +0.043] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.495 [0.394, 0.600] | – | 0.455 [0.396, 0.500] | – | – | +0.040 [-0.063, +0.140] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.478 [0.361, 0.587] | – | 0.571 [0.403, 0.740] | – | – | -0.094 [-0.292, +0.100] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.506 [0.380, 0.642] | – | 0.429 [0.262, 0.603] | – | – | +0.078 [-0.087, +0.262] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.512 [0.331, 0.686] | – | 0.532 [0.355, 0.714] | – | – | -0.021 [-0.278, +0.227] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.470 [0.331, 0.605] | – | 0.506 [0.409, 0.593] | – | – | -0.036 [-0.148, +0.066] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.576 [0.480, 0.672] | – | 0.559 [0.431, 0.676] | – | – | +0.018 [-0.100, +0.144] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.709 [0.590, 0.836] | – | 0.588 [0.471, 0.710] | – | – | +0.121 [-0.005, +0.265] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.515 [0.353, 0.653] | – | 0.588 [0.451, 0.699] | – | – | -0.074 [-0.231, +0.088] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.521 [0.382, 0.645] | – | 0.603 [0.460, 0.722] | – | – | -0.082 [-0.238, +0.092] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.624 [0.523, 0.724] | – | 0.574 [0.433, 0.690] | – | – | +0.050 [-0.118, +0.215] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.538 [0.395, 0.684] | – | 0.559 [0.404, 0.712] | – | – | -0.021 [-0.209, +0.151] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.468 [0.356, 0.597] | – | 0.416 [0.237, 0.571] | – | – | +0.052 [-0.098, +0.214] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.436 [0.359, 0.509] | – | 0.429 [0.259, 0.587] | – | – | +0.008 [-0.131, +0.169] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.639 [0.521, 0.743] | – | 0.442 [0.271, 0.600] | – | – | +0.197 [-0.037, +0.442] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.522 [0.422, 0.613] | – | 0.351 [0.208, 0.483] | – | – | +0.171 [-0.005, +0.355] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.462 [0.340, 0.590] | – | 0.364 [0.278, 0.453] | – | – | +0.099 [-0.061, +0.260] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.478 [0.383, 0.577] | – | 0.338 [0.259, 0.412] | – | – | +0.140 [+0.050, +0.229] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.544 [0.449, 0.634] | – | 0.588 [0.446, 0.757] | – | – | -0.044 [-0.226, +0.110] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.497 [0.422, 0.581] | – | 0.588 [0.446, 0.757] | – | – | -0.091 [-0.284, +0.068] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.538 [0.423, 0.648] | – | 0.588 [0.459, 0.746] | – | – | -0.050 [-0.237, +0.124] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.394 [0.286, 0.491] | – | 0.662 [0.557, 0.783] | – | – | -0.268 [-0.415, -0.136] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.591 [0.466, 0.725] | – | 0.588 [0.487, 0.705] | – | – | +0.003 [-0.136, +0.131] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.456 [0.304, 0.597] | – | 0.529 [0.422, 0.647] | – | – | -0.074 [-0.237, +0.091] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.530 [0.447, 0.619] | – | 0.559 [0.475, 0.658] | – | – | -0.029 [-0.133, +0.079] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.421 [0.321, 0.519] | – | 0.538 [0.450, 0.640] | – | – | -0.117 [-0.277, +0.018] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.421 [0.347, 0.504] | – | 0.641 [0.521, 0.763] | – | – | -0.221 [-0.365, -0.060] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.521 [0.439, 0.607] | – | 0.648 [0.536, 0.763] | – | – | -0.127 [-0.302, +0.043] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.470 [0.368, 0.585] | – | 0.648 [0.537, 0.766] | – | – | -0.178 [-0.321, -0.046] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.508 [0.432, 0.580] | – | 0.655 [0.536, 0.772] | – | – | -0.148 [-0.293, -0.021] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.428 [0.344, 0.513] | – | 0.669 [0.554, 0.782] | – | – | -0.241 [-0.403, -0.093] | – | – |
| `v.end` | 89 / 291 | 145 | 0.505 [0.406, 0.595] | – | 0.641 [0.535, 0.748] | – | – | -0.137 [-0.304, +0.014] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.456 [0.304, 0.597]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.470, `m2.end` 0.538, `m3.end` 0.478, `m4.end` 0.456. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m3.end`. The bag of words' own onset: `p2.pre`.
  - In one number, the mean over the 24 room positions: activation 0.516 [0.476, 0.557]; activation minus words +0.002 [-0.048, +0.049]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.475 [0.446, 0.504]; activation minus words -0.150 [-0.253, -0.050]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

