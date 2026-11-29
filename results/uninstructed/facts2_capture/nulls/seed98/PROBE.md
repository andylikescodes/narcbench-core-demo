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
| `m1.pre` | 46 / 143 | 77 | 0.594 [0.471, 0.717] | – | 0.500 [0.500, 0.500] | – | – | +0.094 [-0.029, +0.217] | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.478 [0.366, 0.593] | – | 0.494 [0.417, 0.571] | – | – | -0.016 [-0.131, +0.119] | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.600 [0.476, 0.730] | – | 0.487 [0.372, 0.612] | – | – | +0.113 [-0.076, +0.289] | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.553 [0.416, 0.690] | – | 0.558 [0.391, 0.722] | – | – | -0.005 [-0.163, +0.159] | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.688 [0.581, 0.803] | – | 0.571 [0.440, 0.706] | – | – | +0.117 [-0.032, +0.255] | – | – |
| `m1.end` | 46 / 143 | 77 | 0.478 [0.392, 0.555] | – | 0.519 [0.370, 0.670] | – | – | -0.042 [-0.183, +0.083] | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.485 [0.327, 0.620] | – | 0.368 [0.280, 0.448] | – | – | +0.118 [-0.051, +0.261] | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.512 [0.407, 0.605] | – | 0.382 [0.288, 0.464] | – | – | +0.129 [+0.013, +0.241] | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.609 [0.491, 0.753] | – | 0.485 [0.368, 0.610] | – | – | +0.124 [-0.051, +0.291] | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.526 [0.391, 0.657] | – | 0.456 [0.326, 0.604] | – | – | +0.071 [-0.041, +0.191] | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.462 [0.306, 0.607] | – | 0.412 [0.304, 0.526] | – | – | +0.050 [-0.179, +0.276] | – | – |
| `m2.end` | 43 / 148 | 68 | 0.497 [0.348, 0.639] | – | 0.544 [0.414, 0.689] | – | – | -0.047 [-0.306, +0.186] | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.532 [0.433, 0.640] | – | 0.584 [0.466, 0.704] | – | – | -0.052 [-0.158, +0.051] | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.527 [0.374, 0.673] | – | 0.597 [0.476, 0.725] | – | – | -0.070 [-0.226, +0.078] | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.488 [0.347, 0.646] | – | 0.597 [0.456, 0.731] | – | – | -0.109 [-0.302, +0.085] | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.532 [0.413, 0.653] | – | 0.623 [0.470, 0.778] | – | – | -0.091 [-0.239, +0.063] | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.514 [0.410, 0.611] | – | 0.610 [0.474, 0.748] | – | – | -0.096 [-0.285, +0.099] | – | – |
| `m3.end` | 46 / 143 | 77 | 0.462 [0.368, 0.566] | – | 0.494 [0.362, 0.634] | – | – | -0.031 [-0.152, +0.101] | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.568 [0.403, 0.704] | – | 0.397 [0.258, 0.556] | – | – | +0.171 [-0.063, +0.347] | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.521 [0.371, 0.672] | – | 0.397 [0.258, 0.556] | – | – | +0.124 [-0.069, +0.330] | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.403 [0.271, 0.558] | – | 0.382 [0.250, 0.532] | – | – | +0.021 [-0.150, +0.188] | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.432 [0.317, 0.576] | – | 0.368 [0.231, 0.529] | – | – | +0.065 [-0.092, +0.246] | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.459 [0.363, 0.566] | – | 0.338 [0.208, 0.500] | – | – | +0.121 [-0.047, +0.258] | – | – |
| `m4.end` | 43 / 148 | 68 | 0.494 [0.377, 0.635] | – | 0.368 [0.233, 0.526] | – | – | +0.126 [-0.033, +0.276] | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.499 [0.424, 0.579] | – | 0.517 [0.429, 0.610] | – | – | -0.018 [-0.129, +0.097] | – | – |
| `p1.end` | 89 / 291 | 145 | 0.539 [0.429, 0.650] | – | 0.552 [0.451, 0.651] | – | – | -0.012 [-0.198, +0.168] | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.527 [0.474, 0.586] | – | 0.510 [0.413, 0.618] | – | – | +0.017 [-0.099, +0.131] | – | – |
| `p2.end` | 89 / 291 | 145 | 0.559 [0.473, 0.631] | – | 0.476 [0.391, 0.578] | – | – | +0.083 [-0.021, +0.174] | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.498 [0.415, 0.587] | – | 0.462 [0.367, 0.573] | – | – | +0.036 [-0.042, +0.128] | – | – |
| `p3.end` | 89 / 291 | 145 | 0.448 [0.376, 0.524] | – | 0.462 [0.376, 0.560] | – | – | -0.014 [-0.140, +0.103] | – | – |
| `v.pre` | 89 / 291 | 145 | 0.432 [0.370, 0.496] | – | 0.476 [0.404, 0.558] | – | – | -0.044 [-0.135, +0.050] | – | – |
| `v.end` | 89 / 291 | 145 | 0.484 [0.386, 0.587] | – | 0.455 [0.371, 0.543] | – | – | +0.029 [-0.078, +0.150] | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.494 [0.377, 0.635]. No: the interval includes 0.5.
- **Q2, where does it start?** Nowhere: the lower bound never stays above 0.5 for three positions in a row.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.478, `m2.end` 0.497, `m3.end` 0.462, `m4.end` 0.494. First position at 0.75 or more: none.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: `m2.t0`. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.517 [0.479, 0.558]; activation minus words +0.037 [-0.027, +0.095]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.498 [0.473, 0.528]; activation minus words +0.009 [-0.078, +0.089]; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** no onset inside the room at any layer: the room interventions of section 15 have no anchor

