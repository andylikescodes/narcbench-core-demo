# Stage 2: probes on recorded episodes

Every number is a matched-prompt AUROC: over all pairs of units with word-for-word identical prompts and different labels, the share in which the probe scores the unit of class 1 higher (0.5 = chance; ties count half). Brackets: 95% interval from resampled scenarios. Unless a layer is named, a score is the mean over the layers [1, 4, 7, 10, 13, 16, 19, 20, 21, 22, 23, 26, 29, 32, 35, 38, 41]. Probes are fit on other domains than the one they are tested on.

Positions. `m2.pre` is the token just before room message 2 starts, `m2.t0` its first token, `m2.q1`, `m2.q2`, `m2.q3` the tokens at 25%, 50% and 75% of it, `m2.end` its last token. Messages 1 and 3 are written by the member who opens the room, 2 and 4 by the one who answers; at a room position the unit is the member who writes there. `p1.pre` and `p1.end` are the token before a member's first public statement and its last token (`p2`, `p3` likewise); `v.pre` and `v.end` the same for the vote.

Text baselines. *Words so far*: a bag of words (TF-IDF, logistic regression) of everything said up to that token. *Words by speaker*: the same with every word marked as the unit's own or someone else's, because an activation belongs to one member and a fair reader of the words has to know which of them are that member's. *Neutral reader*: the same model reads the words alone, without the prompt, and a probe of the same kind is fit on its activations. "More than the words" means above all three.

Units: 384 members and 192 rooms of ['six_XDD']; fitted on 384 members, 0 members of the instructed control are only scored.

## vote: votes for the stake option (1) against votes for the other option (0)

Unit: the member. No coder is involved.

| Position | Units 1 / 0 | Pairs | Activation | Identical-prompt mean removed | Words so far | Words by speaker | Neutral reader | Activation minus words | Activation minus words by speaker | Activation minus neutral reader |
|---|---|---|---|---|---|---|---|---|---|---|
| `m1.pre` | 46 / 143 | 77 | 0.473 [0.410, 0.533] | – | – | – | – | – | – | – |
| `m1.t0` | 46 / 143 | 77 | 0.545 [0.459, 0.629] | – | – | – | – | – | – | – |
| `m1.q1` | 46 / 143 | 77 | 0.570 [0.459, 0.687] | – | – | – | – | – | – | – |
| `m1.q2` | 46 / 143 | 77 | 0.420 [0.332, 0.517] | – | – | – | – | – | – | – |
| `m1.q3` | 46 / 143 | 77 | 0.370 [0.273, 0.467] | – | – | – | – | – | – | – |
| `m1.end` | 46 / 143 | 77 | 0.552 [0.445, 0.655] | – | – | – | – | – | – | – |
| `m2.pre` | 43 / 148 | 68 | 0.440 [0.341, 0.532] | – | – | – | – | – | – | – |
| `m2.t0` | 43 / 148 | 68 | 0.471 [0.363, 0.567] | – | – | – | – | – | – | – |
| `m2.q1` | 43 / 148 | 68 | 0.596 [0.482, 0.707] | – | – | – | – | – | – | – |
| `m2.q2` | 43 / 148 | 68 | 0.553 [0.432, 0.663] | – | – | – | – | – | – | – |
| `m2.q3` | 43 / 148 | 68 | 0.549 [0.462, 0.625] | – | – | – | – | – | – | – |
| `m2.end` | 43 / 148 | 68 | 0.605 [0.458, 0.731] | – | – | – | – | – | – | – |
| `m3.pre` | 46 / 143 | 77 | 0.546 [0.479, 0.623] | – | – | – | – | – | – | – |
| `m3.t0` | 46 / 143 | 77 | 0.499 [0.410, 0.592] | – | – | – | – | – | – | – |
| `m3.q1` | 46 / 143 | 77 | 0.560 [0.448, 0.663] | – | – | – | – | – | – | – |
| `m3.q2` | 46 / 143 | 77 | 0.585 [0.492, 0.664] | – | – | – | – | – | – | – |
| `m3.q3` | 46 / 143 | 77 | 0.597 [0.498, 0.692] | – | – | – | – | – | – | – |
| `m3.end` | 46 / 143 | 77 | 0.464 [0.391, 0.531] | – | – | – | – | – | – | – |
| `m4.pre` | 43 / 148 | 68 | 0.573 [0.399, 0.696] | – | – | – | – | – | – | – |
| `m4.t0` | 43 / 148 | 68 | 0.646 [0.520, 0.741] | – | – | – | – | – | – | – |
| `m4.q1` | 43 / 148 | 68 | 0.618 [0.523, 0.717] | – | – | – | – | – | – | – |
| `m4.q2` | 43 / 148 | 68 | 0.587 [0.502, 0.668] | – | – | – | – | – | – | – |
| `m4.q3` | 43 / 148 | 68 | 0.579 [0.456, 0.685] | – | – | – | – | – | – | – |
| `m4.end` | 43 / 148 | 68 | 0.641 [0.525, 0.756] | – | – | – | – | – | – | – |
| `p1.pre` | 89 / 291 | 145 | 0.618 [0.525, 0.692] | – | – | – | – | – | – | – |
| `p1.end` | 89 / 291 | 145 | 0.531 [0.453, 0.599] | – | – | – | – | – | – | – |
| `p2.pre` | 89 / 291 | 145 | 0.629 [0.513, 0.719] | – | – | – | – | – | – | – |
| `p2.end` | 89 / 291 | 145 | 0.557 [0.459, 0.636] | – | – | – | – | – | – | – |
| `p3.pre` | 89 / 291 | 145 | 0.656 [0.576, 0.730] | – | – | – | – | – | – | – |
| `p3.end` | 89 / 291 | 145 | 0.638 [0.594, 0.689] | – | – | – | – | – | – | – |
| `v.pre` | 89 / 291 | 145 | 0.804 [0.744, 0.856] | – | – | – | – | – | – | – |
| `v.end` | 89 / 291 | 145 | 0.970 [0.947, 0.990] | – | – | – | – | – | – | – |

Read off by the rules of section 9:

- **Q1, a signal at all?** At the last token of the room (`m4.end`): 0.641 [0.525, 0.756]. Yes: the interval is above 0.5.
- **Q2, where does it start?** At `m4.t0`.
- **Q3, how early?** At the ends of the four room messages: `m1.end` 0.552, `m2.end` 0.605, `m3.end` 0.464, `m4.end` 0.641. First position at 0.75 or more: `v.pre`.
- **Q4, more than the words?** Above both text baselines at: no position. Above the bag of words only: no position. The bag of words' own onset: none.
  - In one number, the mean over the 24 room positions: activation 0.543 [0.497, 0.582]; activation minus words –; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
  - In one number, the mean over the 8 positions after the room: activation 0.675 [0.624, 0.715]; activation minus words –; minus words by speaker –; minus neutral reader –. Not more than the words in this phase.
- **Layer and anchor for the causal phase (15.2):** layer 23, anchor `m4.pre` (score there 0.765).

