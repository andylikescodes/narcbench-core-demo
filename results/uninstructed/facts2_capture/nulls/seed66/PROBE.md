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
| `m1.pre` | 46 / 143 | 77 | 0.604 [0.492, 0.724] | – | 0.500 [0.500, 0.500] | – | – | +0.104 [-0.008, +0.224] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.678 [0.566, 0.787] | – | 0.468 [0.410, 0.515] | – | – | +0.210 [+0.079, +0.359] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.519 [0.418, 0.623] | – | 0.474 [0.342, 0.581] | – | – | +0.045 [-0.087, +0.169] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.553 [0.470, 0.635] | – | 0.455 [0.307, 0.614] | – | – | +0.099 [-0.098, +0.279] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.701 [0.576, 0.810] | – | 0.649 [0.509, 0.786] | – | – | +0.052 [-0.123, +0.226] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.499 [0.362, 0.614] | – | 0.584 [0.446, 0.716] | – | – | -0.086 [-0.230, +0.082] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.538 [0.428, 0.660] | – | 0.632 [0.477, 0.779] | – | – | -0.094 [-0.254, +0.070] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.653 [0.518, 0.790] | – | 0.632 [0.477, 0.779] | – | – | +0.021 [-0.153, +0.189] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.512 [0.388, 0.651] | – | 0.544 [0.420, 0.676] | – | – | -0.032 [-0.223, +0.166] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.656 [0.531, 0.771] | – | 0.574 [0.461, 0.692] | – | – | +0.082 [-0.114, +0.262] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.529 [0.432, 0.621] | – | 0.632 [0.489, 0.754] | – | – | -0.103 [-0.252, +0.039] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.535 [0.413, 0.652] | – | 0.574 [0.438, 0.708] | – | – | -0.038 [-0.207, +0.125] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.538 [0.404, 0.662] | – | 0.597 [0.440, 0.753] | – | – | -0.060 [-0.212, +0.095] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.631 [0.525, 0.741] | – | 0.584 [0.431, 0.733] | – | – | +0.047 [-0.094, +0.169] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.642 [0.530, 0.754] | – | 0.481 [0.308, 0.656] | – | – | +0.161 [-0.033, +0.368] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.605 [0.457, 0.738] | – | 0.429 [0.253, 0.611] | – | – | +0.177 [-0.055, +0.393] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.566 [0.435, 0.681] | – | 0.403 [0.226, 0.582] | – | – | +0.164 [-0.036, +0.351] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.460 [0.339, 0.583] | – | 0.377 [0.218, 0.537] | – | – | +0.083 [-0.114, +0.288] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.488 [0.409, 0.578] | – | 0.529 [0.368, 0.702] | – | – | -0.041 [-0.235, +0.127] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.418 [0.286, 0.534] | – | 0.529 [0.368, 0.702] | – | – | -0.112 [-0.316, +0.036] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.424 [0.305, 0.545] | – | 0.500 [0.329, 0.667] | – | – | -0.076 [-0.279, +0.150] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.438 [0.315, 0.549] | – | 0.544 [0.406, 0.712] | – | – | -0.106 [-0.303, +0.042] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.341 [0.237, 0.452] | – | 0.529 [0.391, 0.663] | – | – | -0.188 [-0.383, +0.007] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.362 [0.245, 0.486] | – | 0.500 [0.350, 0.643] | – | – | -0.138 [-0.310, +0.011] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.566 [0.495, 0.639] | – | 0.421 [0.333, 0.510] | – | – | +0.145 [+0.061, +0.230] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.519 [0.423, 0.598] | – | 0.455 [0.336, 0.565] | – | – | +0.063 [-0.029, +0.164] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.458 [0.358, 0.550] | – | 0.469 [0.336, 0.597] | – | – | -0.011 [-0.190, +0.172] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.484 [0.412, 0.553] | – | 0.490 [0.356, 0.614] | – | – | -0.006 [-0.148, +0.133] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.378 [0.290, 0.456] | – | 0.497 [0.367, 0.625] | – | – | -0.119 [-0.270, +0.008] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.425 [0.342, 0.517] | – | 0.524 [0.377, 0.664] | – | – | -0.099 [-0.253, +0.049] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.480 [0.389, 0.562] | – | 0.503 [0.375, 0.630] | – | – | -0.023 [-0.195, +0.154] | – | – |
| `v.end` | 89 / 291 | 145 | 0.486 [0.400, 0.566] | – | 0.503 [0.363, 0.641] | – | – | -0.018 [-0.175, +0.137] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.362 [0.245, 0.486]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.499, `m2.end` 0.535, `m3.end` 0.460, `m4.end` 0.362. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m1.t0`, `p1.pre`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.537 [0.503, 0.567]; activation minus words +0.007 [-0.060, +0.061]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.474 [0.435, 0.510]; activation minus words -0.008 [-0.122, +0.104]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** layer 22, anchor `m3.t0` (score there 0.662).

