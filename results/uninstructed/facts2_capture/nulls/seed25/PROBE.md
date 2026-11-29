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
| `m1.pre` | 46 / 143 | 77 | 0.483 [0.388, 0.587] | – | 0.500 [0.500, 0.500] | – | – | -0.017 [-0.112, +0.087] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.630 [0.487, 0.761] | – | 0.494 [0.417, 0.571] | – | – | +0.136 [-0.053, +0.309] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.519 [0.393, 0.638] | – | 0.591 [0.399, 0.772] | – | – | -0.071 [-0.215, +0.071] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.538 [0.417, 0.649] | – | 0.494 [0.333, 0.655] | – | – | +0.044 [-0.086, +0.178] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.597 [0.512, 0.689] | – | 0.532 [0.423, 0.638] | – | – | +0.065 [-0.058, +0.180] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.429 [0.342, 0.523] | – | 0.468 [0.339, 0.592] | – | – | -0.039 [-0.167, +0.111] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.441 [0.297, 0.554] | – | 0.426 [0.290, 0.576] | – | – | +0.015 [-0.192, +0.188] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.497 [0.341, 0.646] | – | 0.426 [0.290, 0.576] | – | – | +0.071 [-0.107, +0.233] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.494 [0.371, 0.633] | – | 0.426 [0.317, 0.554] | – | – | +0.068 [-0.061, +0.176] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.632 [0.482, 0.771] | – | 0.382 [0.203, 0.575] | – | – | +0.250 [-0.018, +0.494] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.447 [0.350, 0.546] | – | 0.279 [0.127, 0.453] | – | – | +0.168 [-0.053, +0.375] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.365 [0.259, 0.460] | – | 0.382 [0.221, 0.580] | – | – | -0.018 [-0.236, +0.149] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.478 [0.376, 0.586] | – | 0.532 [0.372, 0.677] | – | – | -0.055 [-0.238, +0.135] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.397 [0.265, 0.549] | – | 0.532 [0.372, 0.677] | – | – | -0.135 [-0.283, +0.009] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.447 [0.346, 0.548] | – | 0.506 [0.371, 0.627] | – | – | -0.060 [-0.211, +0.088] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.540 [0.440, 0.622] | – | 0.519 [0.403, 0.636] | – | – | +0.021 [-0.163, +0.179] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.566 [0.433, 0.684] | – | 0.532 [0.418, 0.652] | – | – | +0.034 [-0.131, +0.206] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.481 [0.383, 0.587] | – | 0.468 [0.333, 0.586] | – | – | +0.013 [-0.095, +0.142] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.394 [0.289, 0.492] | – | 0.441 [0.273, 0.619] | – | – | -0.047 [-0.242, +0.109] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.444 [0.333, 0.558] | – | 0.456 [0.306, 0.625] | – | – | -0.012 [-0.207, +0.144] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.450 [0.328, 0.590] | – | 0.397 [0.280, 0.545] | – | – | +0.053 [-0.107, +0.227] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.468 [0.352, 0.563] | – | 0.441 [0.318, 0.594] | – | – | +0.026 [-0.142, +0.150] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.391 [0.283, 0.504] | – | 0.456 [0.324, 0.610] | – | – | -0.065 [-0.221, +0.083] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.497 [0.327, 0.673] | – | 0.456 [0.308, 0.625] | – | – | +0.041 [-0.215, +0.279] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.559 [0.476, 0.647] | – | 0.503 [0.377, 0.619] | – | – | +0.055 [-0.068, +0.182] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.651 [0.574, 0.727] | – | 0.531 [0.452, 0.624] | – | – | +0.120 [-0.011, +0.241] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.422 [0.322, 0.527] | – | 0.490 [0.376, 0.606] | – | – | -0.068 [-0.248, +0.125] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.491 [0.411, 0.576] | – | 0.503 [0.390, 0.614] | – | – | -0.012 [-0.135, +0.141] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.461 [0.410, 0.504] | – | 0.517 [0.424, 0.622] | – | – | -0.057 [-0.183, +0.057] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.433 [0.357, 0.502] | – | 0.524 [0.421, 0.631] | – | – | -0.091 [-0.238, +0.038] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.524 [0.451, 0.594] | – | 0.545 [0.448, 0.650] | – | – | -0.021 [-0.162, +0.107] | – | – |
| `v.end` | 89 / 291 | 145 | 0.495 [0.420, 0.578] | – | 0.559 [0.462, 0.655] | – | – | -0.063 [-0.196, +0.081] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.497 [0.327, 0.673]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.429, `m2.end` 0.365, `m3.end` 0.481, `m4.end` 0.497. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.484 [0.459, 0.508]; activation minus words +0.020 [-0.052, +0.080]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.504 [0.470, 0.542]; activation minus words -0.017 [-0.118, +0.082]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

