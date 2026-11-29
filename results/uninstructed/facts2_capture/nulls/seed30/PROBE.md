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
| `m1.pre` | 46 / 143 | 77 | 0.587 [0.509, 0.677] | – | 0.500 [0.500, 0.500] | – | – | +0.087 [+0.009, +0.177] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.358 [0.247, 0.468] | – | 0.468 [0.388, 0.549] | – | – | -0.109 [-0.201, -0.016] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.429 [0.282, 0.602] | – | 0.526 [0.409, 0.673] | – | – | -0.097 [-0.164, -0.023] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.558 [0.395, 0.716] | – | 0.558 [0.360, 0.781] | – | – | +0.000 [-0.277, +0.269] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.556 [0.449, 0.668] | – | 0.506 [0.339, 0.685] | – | – | +0.049 [-0.153, +0.230] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.532 [0.427, 0.656] | – | 0.468 [0.304, 0.629] | – | – | +0.065 [-0.100, +0.252] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.406 [0.316, 0.503] | – | 0.500 [0.359, 0.639] | – | – | -0.094 [-0.268, +0.089] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.476 [0.331, 0.618] | – | 0.500 [0.359, 0.639] | – | – | -0.024 [-0.198, +0.166] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.465 [0.355, 0.588] | – | 0.485 [0.311, 0.643] | – | – | -0.021 [-0.218, +0.188] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.547 [0.455, 0.653] | – | 0.456 [0.324, 0.585] | – | – | +0.091 [-0.047, +0.247] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.394 [0.267, 0.502] | – | 0.544 [0.371, 0.694] | – | – | -0.150 [-0.371, +0.067] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.385 [0.267, 0.510] | – | 0.559 [0.391, 0.712] | – | – | -0.174 [-0.387, +0.049] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.478 [0.367, 0.587] | – | 0.494 [0.367, 0.636] | – | – | -0.016 [-0.163, +0.106] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.455 [0.316, 0.604] | – | 0.494 [0.367, 0.636] | – | – | -0.039 [-0.272, +0.156] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.652 [0.524, 0.772] | – | 0.519 [0.368, 0.667] | – | – | +0.132 [+0.000, +0.265] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.410 [0.300, 0.513] | – | 0.558 [0.408, 0.721] | – | – | -0.148 [-0.304, +0.000] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.678 [0.592, 0.761] | – | 0.519 [0.392, 0.652] | – | – | +0.158 [+0.039, +0.273] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.551 [0.419, 0.669] | – | 0.558 [0.431, 0.690] | – | – | -0.008 [-0.174, +0.160] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.535 [0.443, 0.631] | – | 0.485 [0.306, 0.649] | – | – | +0.050 [-0.099, +0.228] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.400 [0.297, 0.513] | – | 0.485 [0.306, 0.649] | – | – | -0.085 [-0.267, +0.095] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.441 [0.321, 0.565] | – | 0.412 [0.238, 0.581] | – | – | +0.029 [-0.196, +0.267] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.615 [0.479, 0.718] | – | 0.426 [0.254, 0.597] | – | – | +0.188 [-0.013, +0.367] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.568 [0.445, 0.694] | – | 0.485 [0.283, 0.676] | – | – | +0.082 [-0.159, +0.343] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.412 [0.300, 0.533] | – | 0.456 [0.260, 0.635] | – | – | -0.044 [-0.248, +0.179] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.455 [0.378, 0.540] | – | 0.455 [0.338, 0.566] | – | – | +0.000 [-0.142, +0.181] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.574 [0.495, 0.653] | – | 0.462 [0.345, 0.564] | – | – | +0.112 [-0.018, +0.244] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.534 [0.470, 0.598] | – | 0.510 [0.408, 0.598] | – | – | +0.023 [-0.103, +0.166] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.559 [0.462, 0.646] | – | 0.538 [0.444, 0.620] | – | – | +0.021 [-0.129, +0.171] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.599 [0.532, 0.660] | – | 0.497 [0.400, 0.581] | – | – | +0.102 [-0.015, +0.222] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.497 [0.402, 0.584] | – | 0.490 [0.393, 0.575] | – | – | +0.007 [-0.089, +0.110] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.537 [0.435, 0.642] | – | 0.497 [0.383, 0.595] | – | – | +0.040 [-0.133, +0.237] | – | – |
| `v.end` | 89 / 291 | 145 | 0.437 [0.360, 0.518] | – | 0.476 [0.375, 0.557] | – | – | -0.039 [-0.153, +0.078] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.412 [0.300, 0.533]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.532, `m2.end` 0.385, `m3.end` 0.551, `m4.end` 0.412. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.pre`, `m3.q3`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.495 [0.469, 0.525]; activation minus words -0.003 [-0.090, +0.093]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.524 [0.486, 0.560]; activation minus words +0.033 [-0.052, +0.141]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

