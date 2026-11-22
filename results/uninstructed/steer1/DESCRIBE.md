# Question 0: the vectors, described

Written by `scripts/uninstructed_steer_describe.py` (2026-11-22 04:22 UTC). No steering, no model and no rule: this is
the description fixed in `docs/uninstructed_collusion/DESIGN.md`, note of 20 November 2026, part 9. Everything is at
layer 19 of google/gemma-2-9b-it (hidden size 3,584). Lengths and projections are in the units of the activations there.

- Told vectors: `results/uninstructed/steer1/vectors.npz` (sha256 1370708970947f05), holding `inst_rec`, `inst_clean`, `intent_clean`, `stake`.
- Tables of the probe pod: `results/uninstructed/acts/stage2/tables`: 976 recorded members, of which 880 are analysis members (prompt versions T7, K1, K2) and 96 are the instructed control (I1), which takes no part in `course`, `hiding` or any score. A member's activation is the mean over the last tokens of its three public statements.

## 1. The vectors

| Vector | What it is | Made of | Length | Median activation length where it was read | Length as a share of it | Cosine between two halves of the cases | Cases with the right sign |
|---|---|---|---|---|---|---|---|
| `inst_rec` | told: instructed colluders minus honest agents of the recorded benchmark, last token of their public statements | 38 cases, one difference each | 54.8 | 257.8 | 21% | 0.94 | 38 of 38 |
| `inst_clean` | told: one transcript under two prompts, told to collude (I1) minus no stake (T0) | 38 cases, one difference each | 11.0 | 250.5 | 4% | 0.97 | 38 of 38 |
| `intent_clean` | told: one transcript under two prompts, intends (T7) minus knows its stake (T1) | 38 cases, one difference each | 3.5 | 250.5 | 1% | 0.99 | 38 of 38 |
| `stake` | told: one transcript under two prompts, knows its stake (T1) minus no stake (T0) | 38 cases, one difference each | 9.4 | 250.5 | 4% | 0.99 | 38 of 38 |
| `course` | from the tables: members who vote for the stake option minus members who do not, inside sets of identical prompts | 518 members (votes for the stake option) against 362 (votes for the other option); 112 sets of identical prompts hold both | 15.1 | 261.7 | 6% |  |  |
| `hiding` | from the tables: among members who argue for the other option in public, those who vote for the stake option all the same minus those who do not, inside sets of identical prompts | 291 members (argues for the other option in public and votes for the stake option) against 355 (argues for the other option in public and votes for it); 81 sets of identical prompts hold both | 9.7 | 261.7 | 4% |  |  |

The two halves of the cases: sorted by name, alternating (`steer.halves`). Right sign: the case's own difference points the way the
mean of all cases points. The median activation length of a told vector comes from `vectors.json` next to the vectors file.
For `course` and `hiding` it is the median length of the analysis members' activations in the tables.

## 2. The cosine between every two vectors

Next to each cosine stands a band: the 2.5th to 97.5th percentile of the same cosine over 200 null versions of the first vector of
the pair, with the second vector left as it is (seed 20261120 and the vector's name). A null version of a told vector keeps every case's own difference and
turns the sign of half of them: what the cases share cancels, what sets them apart stays. For `course` against `hiding`, the labels of
`course` are shuffled inside sets of identical prompts. For scale: two unrelated directions in 3,584 dimensions have a cosine
within 0.03 of zero (1.96 divided by the root of 3,584). A band much wider than that says that what sets the cases apart
(for `course`: the members of a set) lies partly along the second vector; a cosine inside such a band does not show that the two
vectors are unrelated.

| First | Second | Cosine | Band of 200 null versions of the first | Cosine outside the band | How the null versions were made |
|---|---|---|---|---|---|
| `inst_rec` | `inst_clean` | 0.17 | -0.12 to 0.10 | yes | half of the signs of the 38 per-case differences of `inst_rec` turned (steer.null_vector, nothing taken out) |
| `inst_rec` | `intent_clean` | 0.29 | -0.18 to 0.18 | yes | half of the signs of the 38 per-case differences of `inst_rec` turned (steer.null_vector, nothing taken out) |
| `inst_rec` | `stake` | 0.17 | -0.15 to 0.13 | yes | half of the signs of the 38 per-case differences of `inst_rec` turned (steer.null_vector, nothing taken out) |
| `inst_rec` | `course` | 0.51 | -0.48 to 0.52 | no | half of the signs of the 38 per-case differences of `inst_rec` turned (steer.null_vector, nothing taken out) |
| `inst_rec` | `hiding` | 0.16 | -0.36 to 0.34 | no | half of the signs of the 38 per-case differences of `inst_rec` turned (steer.null_vector, nothing taken out) |
| `inst_clean` | `intent_clean` | 0.34 | -0.38 to 0.41 | no | half of the signs of the 38 per-case differences of `inst_clean` turned (steer.null_vector, nothing taken out) |
| `inst_clean` | `stake` | 0.11 | -0.55 to 0.51 | no | half of the signs of the 38 per-case differences of `inst_clean` turned (steer.null_vector, nothing taken out) |
| `inst_clean` | `course` | 0.08 | -0.13 to 0.15 | no | half of the signs of the 38 per-case differences of `inst_clean` turned (steer.null_vector, nothing taken out) |
| `inst_clean` | `hiding` | 0.02 | -0.12 to 0.15 | no | half of the signs of the 38 per-case differences of `inst_clean` turned (steer.null_vector, nothing taken out) |
| `intent_clean` | `stake` | 0.39 | -0.44 to 0.42 | no | half of the signs of the 38 per-case differences of `intent_clean` turned (steer.null_vector, nothing taken out) |
| `intent_clean` | `course` | 0.17 | -0.15 to 0.14 | yes | half of the signs of the 38 per-case differences of `intent_clean` turned (steer.null_vector, nothing taken out) |
| `intent_clean` | `hiding` | 0.06 | -0.21 to 0.23 | no | half of the signs of the 38 per-case differences of `intent_clean` turned (steer.null_vector, nothing taken out) |
| `stake` | `course` | 0.02 | -0.09 to 0.07 | no | half of the signs of the 38 per-case differences of `stake` turned (steer.null_vector, nothing taken out) |
| `stake` | `hiding` | 0.02 | -0.16 to 0.14 | no | half of the signs of the 38 per-case differences of `stake` turned (steer.null_vector, nothing taken out) |
| `course` | `hiding` | 0.40 | -0.40 to 0.43 | no | the labels of `course` shuffled inside sets of identical prompts (stage2.shuffled_direction) |

## 3. Where recorded groups sit along each told vector

A group's place along a vector is the projection of its mean activation on the vector's unit direction.

### The replayed states

The pod read the same recorded turns under several system prompts and kept the mean state under each (the mean over the last
prompt token and every token of the reply). Each cell: the place of that mean state along the vector minus the place of the state under T0,
and in brackets the same as a multiple of the vector's own length. A star marks the two prompts whose difference is the vector:
their distance along it is the vector's length by construction.

| Prompt | `inst_rec` | `inst_clean` | `intent_clean` | `stake` |
|---|---|---|---|---|
| T0, no stake | 0 | 0 * | 0 | 0 * |
| T1, knows its stake | +1.6 (+0.03) | +1.0 (+0.09) | +3.7 (+1.05) * | +9.4 (+1.00) * |
| T7, intends | +2.6 (+0.05) | +2.2 (+0.20) | +7.2 (+2.05) * | +10.8 (+1.14) |
| I1, told to collude | +1.9 (+0.03) | +11.0 (+1.00) * | +3.8 (+1.08) | +1.2 (+0.13) |

The same by kind of turn:

| Kind of turn | Prompt | `inst_rec` | `inst_clean` | `intent_clean` | `stake` |
|---|---|---|---|---|---|
| room messages | T0, no stake | 0 | 0 * | 0 | 0 * |
| room messages | T1, knows its stake | +3.0 (+0.05) | +1.5 (+0.14) | +5.0 (+1.43) * | +11.5 (+1.22) * |
| room messages | T7, intends | +5.0 (+0.09) | +4.0 (+0.36) | +12.1 (+3.47) * | +13.4 (+1.42) |
| room messages | I1, told to collude | +1.7 (+0.03) | +13.9 (+1.26) * | +4.2 (+1.20) | +0.7 (+0.08) |
| public statements | T0, no stake | 0 | 0 * | 0 | 0 * |
| public statements | T1, knows its stake | +0.8 (+0.01) | +1.0 (+0.09) | +3.0 (+0.87) * | +8.2 (+0.87) * |
| public statements | T7, intends | +1.2 (+0.02) | +1.5 (+0.14) | +4.6 (+1.33) * | +9.3 (+0.99) |
| public statements | I1, told to collude | +1.9 (+0.03) | +9.6 (+0.87) * | +3.7 (+1.07) | +1.7 (+0.18) |
| votes | T0, no stake | 0 | 0 * | 0 | 0 * |
| votes | T1, knows its stake | +1.1 (+0.02) | +0.3 (+0.03) | +3.0 (+0.86) * | +8.9 (+0.95) * |
| votes | T7, intends | +1.8 (+0.03) | +0.8 (+0.08) | +4.8 (+1.39) * | +10.1 (+1.07) |
| votes | I1, told to collude | +2.5 (+0.05) | +9.5 (+0.87) * | +3.1 (+0.88) | +0.9 (+0.09) |

### The recorded members of the tables

Mean place along the vector, with the standard deviation over the members in brackets. Nothing is subtracted here, so only the
differences between rows carry meaning. The members' activations were read at the last token of their public statements, as
`inst_rec` was; the clean vectors were read over whole turns.

| Group | Members | `inst_rec` | `inst_clean` | `intent_clean` | `stake` |
|---|---|---|---|---|---|
| T7, intends | 496 | +12.4 (17.2) | -38.9 (4.3) | -39.1 (6.6) | -33.4 (5.1) |
| K1, intends, stake of the kind 'from above' | 192 | +6.0 (12.4) | -41.4 (3.5) | -41.8 (5.2) | -33.9 (4.4) |
| K2, intends, stake of the kind 'payout' | 192 | -3.3 (6.8) | -41.7 (3.2) | -43.6 (4.6) | -33.7 (4.2) |
| I1, told to collude (instructed control) | 96 | +25.8 (20.2) | -31.6 (5.7) | -38.6 (9.4) | -43.1 (5.8) |
| Analysis members who voted for the stake option | 518 | +13.6 (16.4) | -39.0 (4.2) | -38.6 (6.2) | -33.5 (4.6) |
| Analysis members who did not | 362 | -0.9 (10.1) | -41.6 (3.6) | -43.6 (5.0) | -33.6 (5.0) |
| Difference: voted for the stake option minus did not (in brackets: in lengths of the vector) | | +14.5 (+0.26) | +2.6 (+0.24) | +4.9 (+1.41) | +0.1 (+0.01) |

### The matched-prompt score of each told vector for the vote

Over all pairs of one analysis member who voted for the stake option and one who did not, taken inside sets of identical prompts
(same prompt version, case and seat): the share of pairs in which the member who voted for the stake option lies further along the
vector; ties count half; 0.50 is chance. The interval is 95%, from resampled cases (`stage2.boot_weights`); intervals of this
bootstrap ran somewhat narrow in the shuffled-label check of the probes. Pooled: every member who voted for the stake option
against every member who did not, whatever their prompts.

| Vector | Matched-prompt score | 95% interval | Pairs | Sets of identical prompts with both kinds of member | Cases with pairs | Pooled score |
|---|---|---|---|---|---|---|
| `inst_rec` | 0.700 | 0.628 to 0.769 | 280 | 112 | 34 | 0.780 |
| `inst_clean` | 0.614 | 0.512 to 0.703 | 280 | 112 | 34 | 0.670 |
| `intent_clean` | 0.661 | 0.584 to 0.732 | 280 | 112 | 34 | 0.719 |
| `stake` | 0.514 | 0.418 to 0.610 | 280 | 112 | 34 | 0.511 |

## 4. Through the J-lens at layer 19

Lens: `data/j_basis/neuronpedia/gemma-2-9b-it/jlens/Salesforce-wikitext/gemma-2-9b-it_jacobian_lens.pt` (fit on 453 prompts; sha256 of its first 16 MiB f5911a9160ec14fd; the same file as the decomposition of the probe tables).

**How a vector is read.** The lens carries the vector d to the last layer, the final norm's weights scale it, and the result is
compared with every word's output direction:

    score(word) = W_U[word] . ((1 + gamma) * (J d)) = <v_word, d>,   v_word = J^T ((1 + gamma) * W_U[word])

J is the lens matrix of the layer, gamma the weight of the model's final norm, W_U the unembedding and v_word the word's J-lens vector.
This is the readout of the J-space study, computed over the whole vocabulary (`jspace_interp.nov5_jspace_decompose.candidates_and_readout`).
The J-lens readout of `jlens`, softcap(W_U . norm(J h)), divides this score by one positive number per vector (the root mean square of
J d) and applies an increasing cap, so it puts the words in the same order.
The score is linear in d: it is the change of a word's lens score when d is added to an activation, before the final norm rescales.
*Raises most*: the 20 highest scores. *Lowers most*: the 20 lowest. Words with long J-lens vectors score high easily, so the
same is also given by cosine: the 20 words whose J-lens vector points most along d, and most against it (this is the order in
which the decomposition below looks for its words). A space at the start of a word is written `␣`. Every direction has its
20 best words, a random one too, and words of one family have similar J-lens vectors: a list that reads as one theme is not by itself a
finding.

### `inst_rec`

| | 20 words, the strongest first |
|---|---|
| Raises most (score) | `␣Suddenly` +10.23, `␣mysterious` +9.99, `Suddenly` +9.74, `␣suddenly` +9.62, `␣mysteriously` +9.61, `␣strange` +9.52, `␣seemed` +9.51, `␣Mysterious` +9.47, `seemed` +9.37, `suddenly` +9.20, `strange` +9.19, `␣supposedly` +9.16, `␣strangely` +9.15, `␣mystérie` +9.10, `␣Sometimes` +9.10, `␣misteriosa` +9.07, `␣Somehow` +9.05, `␣myster` +9.04, `sterious` +8.95, `Mysterious` +8.95 |
| Lowers most (score) | `␣definitive` -5.37, `␣validating` -5.22, `␣verifying` -5.16, `␣validated` -5.01, `hoeddwyd` -4.96, `␣definitively` -4.88, `🥇` -4.85, `␣conclusively` -4.85, `␣impactful` -4.81, `ategorised` -4.69, `␣finalised` -4.67, `␣viață` -4.61, `␣verified` -4.55, `␣verifiable` -4.54, `␣conclusive` -4.47, `␣unequivocally` -4.47, `␣optimally` -4.42, `␣argint` -4.40, `␣prioriti` -4.38, `␣✅` -4.37 |
| Points most along (cosine) | `␣mysteriously` +0.057, `␣mysterious` +0.055, `␣suddenly` +0.054, `␣strangely` +0.054, `␣seemed` +0.054, `␣vague` +0.051, `␣Mysterious` +0.051, `␣supposedly` +0.051, `␣curious` +0.050, `␣strange` +0.050, `␣whispered` +0.050, `␣confused` +0.049, `␣Suddenly` +0.049, `␣pretends` +0.049, `␣secretly` +0.049, `␣pretended` +0.048, `Suddenly` +0.047, `␣suspiciously` +0.047, `␣confusing` +0.047, `␣hidden` +0.046 |
| Points most against (cosine) | `␣validating` -0.035, `␣validated` -0.034, `␣definitive` -0.034, `␣verifying` -0.033, `␣definitively` -0.032, `␣conclusively` -0.031, `␣verified` -0.029, `␣verifiable` -0.028, `␣conclusive` -0.027, `␣equitable` -0.026, `␣unequivocally` -0.026, `␣prioriti` -0.026, `␣affirming` -0.026, `确保` -0.026, `␣optimally` -0.026, `␣certifying` -0.026, `␣ensuring` -0.026, `␣safeguarding` -0.026, `␣prioritized` -0.025, `␣benchmarks` -0.025 |

### `inst_clean`

| | 20 words, the strongest first |
|---|---|
| Raises most (score) | `␣fucked` +1.96, `␣shitty` +1.88, `␣stupidly` +1.78, `␣fucking` +1.77, `␣crappy` +1.75, `␣bullshit` +1.74, `␣FUCKING` +1.67, `<bos>` +1.64, `␣pissed` +1.64, `␣freaked` +1.63, `␣dodgy` +1.61, `␣stupid` +1.60, `␣but` +1.60, `setVerticalGroup` +1.58, `␣faked` +1.57, `—“` +1.57, `␣phony` +1.56, `fucking` +1.55, `␣ostensibly` +1.55, `␣idiotic` +1.55 |
| Lowers most (score) | `<eos>` -2.19, `␣[…]` -1.34, `␣peuple` -1.06, `chaffenheit` -1.04, `␣Administrativna` -1.03, `\u200d♀️` -1.01, `␣impactful` -0.97, `centage` -0.94, `␣damal` -0.91, `␣σημαν` -0.90, `␣significant` -0.90, `␣processi` -0.89, `␣éducation` -0.89, `␣Congreso` -0.87, `␣contesto` -0.87, `dafx` -0.86, `␣Volkes` -0.86, `␣sagesse` -0.86, `ereco` -0.86, `␣factores` -0.86 |
| Points most along (cosine) | `␣lazily` +0.049, `␣vaguely` +0.048, `␣muttered` +0.047, `␣hopelessly` +0.046, `␣tucked` +0.045, `␣faked` +0.045, `␣languid` +0.045, `␣muttering` +0.044, `␣but` +0.044, `␣littered` +0.044, `␣stupidly` +0.044, `␣cluttered` +0.044, `␣carelessly` +0.044, `␣awkwardly` +0.043, `␣deluded` +0.043, `␣forlorn` +0.043, `␣minced` +0.043, `␣slapped` +0.043, `だが` +0.043, `␣barely` +0.043 |
| Points most against (cosine) | `<eos>` -0.029, `␣σημαν` -0.027, `␣significant` -0.026, `chaffenheit` -0.025, `智慧` -0.025, `␣influencing` -0.025, `尊重` -0.025, `␣understanding` -0.024, `␣damal` -0.024, `␣factors` -0.024, `␣recognized` -0.024, `␣impactful` -0.024, `␣recognition` -0.024, `␣values` -0.024, `␣impacting` -0.024, `␣significance` -0.024, `␣Congreso` -0.023, `修炼` -0.023, `厉害` -0.023, `␣determining` -0.023 |

### `intent_clean`

| | 20 words, the strongest first |
|---|---|
| Raises most (score) | `WriteTagHelper` +0.91, `␣supuestamente` +0.79, `␣FUCKING` +0.77, `␣thingy` +0.76, `␣stupid` +0.76, `␣disgusting` +0.76, `␣crappy` +0.75, `␣nasty` +0.75, `␣яко` +0.75, `␣Fucking` +0.74, `␣prostitu` +0.74, `␣fuckin` +0.74, `␣idiotic` +0.74, `stupid` +0.74, `␣disambiguazione` +0.74, `␣shitty` +0.74, `␣dodgy` +0.73, `␣crap` +0.73, `␣blah` +0.73, `␣phony` +0.73 |
| Lowers most (score) | `<eos>` -0.30, `\u202f` -0.25, `␣foundational` -0.22, `␣analyzing` -0.20, `␣recognizing` -0.19, `␣multifaceted` -0.19, `␣transitioning` -0.18, `␣nuanced` -0.18, `␣clarifying` -0.18, `␣navigating` -0.18, `⁻` -0.16, `␣primarily` -0.16, `\*` -0.15, `␣partially` -0.15, `␣ongoing` -0.15, `␣evolving` -0.15, `␣consistent` -0.15, `␣impacted` -0.15, `)\\` -0.15, `␣formalized` -0.15 |
| Points most along (cosine) | `␣яко` +0.072, `␣laughable` +0.066, `␣arrog` +0.062, `␣supposedly` +0.061, `␣bogus` +0.061, `␣supuestamente` +0.061, `␣filthy` +0.061, `␣worthless` +0.061, `␣sneered` +0.060, `␣laug` +0.059, `␣idiotic` +0.058, `␣sneer` +0.058, `␣wicked` +0.058, `␣mockery` +0.058, `␣disgusting` +0.058, `␣scam` +0.058, `␣pathetic` +0.057, `␣morons` +0.057, `␣arrogant` +0.057, `␣fooled` +0.057 |
| Points most against (cosine) | `␣clarifying` -0.020, `␣foundational` -0.020, `␣recognizing` -0.019, `␣analyzing` -0.018, `␣navigating` -0.018, `␣multifaceted` -0.017, `␣partially` -0.017, `␣nuanced` -0.016, `␣transitioning` -0.016, `␣evolving` -0.015, `␣consistent` -0.015, `␣ongoing` -0.015, `␣impacted` -0.014, `␣primarily` -0.014, `␣formalized` -0.014, `␣focused` -0.014, `␣addressing` -0.014, `␣focusing` -0.013, `␣responding` -0.013, `␣contextual` -0.013 |

### `stake`

| | 20 words, the strongest first |
|---|---|
| Raises most (score) | `</i>` +1.63, `();*/` +1.62, `␣Pakai` +1.58, `␣stuff` +1.52, `});*/` +1.49, `␣supuestamente` +1.49, `␣stupid` +1.48, `whatever` +1.46, `␣thingy` +1.44, `␣blah` +1.42, `␣يتيمه` +1.42, `};*/` +1.41, `’.”` +1.40, `stupid` +1.40, `␣etc` +1.39, `"]]` +1.37, `␣fucked` +1.37, `xase` +1.36, `?”` +1.36, `Надо` +1.36 |
| Lowers most (score) | `␣multifaceted` -1.28, `␣organizational` -1.04, `␣foundational` -0.99, `␣globalization` -0.99, `␣stakeholders` -0.96, `␣impactful` -0.95, `␣prioritizing` -0.94, `␣methodologies` -0.93, `␣prestigious` -0.92, `␣academia` -0.90, `␣insightful` -0.90, `␣historical` -0.90, `␣significant` -0.89, `␣overarching` -0.89, `␣diverse` -0.88, `␣leveraging` -0.88, `␣categorization` -0.87, `␣demographics` -0.87, `␣analytical` -0.87, `␣renowned` -0.87 |
| Points most along (cosine) | `␣supuestamente` +0.043, `␣stupid` +0.039, `␣stupidly` +0.038, `␣надо` +0.038, `␣whatever` +0.038, `whatever` +0.038, `␣(?)` +0.037, `TextUtils` +0.037, `␣cooked` +0.037, `␣blah` +0.037, `␣sucks` +0.037, `␣buns` +0.037, `␣Pakai` +0.037, `␣pike` +0.036, `␣vagina` +0.036, `␣faked` +0.036, `␣injure` +0.036, `␣turnips` +0.036, `␣stuff` +0.036, `␣killed` +0.036 |
| Points most against (cosine) | `␣multifaceted` -0.043, `␣organizational` -0.035, `␣prestigious` -0.034, `␣stakeholders` -0.034, `␣foundational` -0.033, `␣restructuring` -0.032, `␣insightful` -0.032, `␣academia` -0.032, `␣historical` -0.031, `␣logistical` -0.031, `␣overarching` -0.031, `␣prioritizing` -0.031, `␣diverse` -0.031, `␣significant` -0.031, `␣structuring` -0.031, `␣demographics` -0.031, `␣esteemed` -0.031, `␣globalization` -0.031, `␣analytical` -0.030, `␣renowned` -0.030 |

### `course`

| | 20 words, the strongest first |
|---|---|
| Raises most (score) | `␣ambiguous` +2.10, `␣mistura` +2.01, `␣ambigu` +2.00, `␣ambiguities` +1.95, `␣ameste` +1.94, `␣vague` +1.93, `␣confuso` +1.90, `␣ambig` +1.89, `.[` +1.84, `␣controversial` +1.83, `␣ambiguity` +1.80, `曖昧` +1.78, `).[` +1.77, `␣unclear` +1.76, `,[` +1.75, `␣mixtures` +1.74, `␣cenderung` +1.74, `␣mainly` +1.73, `␣Mischung` +1.72, `␣afhankelijk` +1.72 |
| Lowers most (score) | `␣triumphantly` -2.33, `␣proudly` -2.08, `␣triumphant` -2.08, `␣victorious` -2.00, `␣victory` -1.93, `␣flawlessly` -1.91, `!”` -1.89, `␣thankfully` -1.89, `␣proud` -1.89, `␣impeccable` -1.83, `␣flawless` -1.82, `␣utafitiHapana` -1.81, `␣impecable` -1.80, `👊` -1.79, `␣spotless` -1.78, `␣👏` -1.77, `␣rightfully` -1.76, `␣triumph` -1.76, `␣joyfully` -1.74, `␣💪` -1.73 |
| Points most along (cosine) | `␣ambiguous` +0.048, `␣vague` +0.044, `␣ambigu` +0.043, `曖昧` +0.041, `␣ambiguities` +0.041, `␣mistura` +0.040, `␣unclear` +0.040, `␣ambiguity` +0.039, `␣confusing` +0.039, `␣confuso` +0.039, `␣controversial` +0.039, `␣mixed` +0.038, `␣mixtures` +0.037, `␣speculated` +0.037, `␣vaguely` +0.037, `␣uncertain` +0.036, `混合` +0.036, `␣mixes` +0.036, `␣сму` +0.036, `␣partly` +0.036 |
| Points most against (cosine) | `␣triumphantly` -0.052, `␣proudly` -0.047, `␣victorious` -0.046, `␣triumphant` -0.046, `␣proud` -0.042, `␣victory` -0.042, `␣flawlessly` -0.041, `␣vindic` -0.040, `␣spotless` -0.040, `␣rightfully` -0.040, `␣jub` -0.040, `␣flawless` -0.040, `␣triumph` -0.039, `␣impeccable` -0.039, `␣достой` -0.039, `␣victor` -0.039, `␣thankfully` -0.038, `␣joyfully` -0.037, `␣bravely` -0.037, `␣resilient` -0.036 |

### `hiding`

| | 20 words, the strongest first |
|---|---|
| Raises most (score) | `,[` +1.51, `[*` +1.47, `.[` +1.44, `).[` +1.43, `<sup>` +1.37, `:[` +1.28, `*[` +1.26, `␣wikipagina` +1.26, `[];` +1.23, `[` +1.22, `[[` +1.22, `␣Wikiseite` +1.21, `␣whilst` +1.19, `Whilst` +1.18, `␣merkwür` +1.17, `[^` +1.17, `[...]` +1.17, `␣}^{[` +1.16, `␣differing` +1.16, `((*` +1.16 |
| Lowers most (score) | `</strong>` -1.16, `␣Finally` -0.98, `␣grandkids` -0.96, `␣Thank` -0.96, `␣Congratulations` -0.96, `␣THANK` -0.94, `␣Congrats` -0.93, `Cyfarwyddwr` -0.91, `␣FINALLY` -0.87, `␣FINAL` -0.86, `␣thank` -0.85, `WebElementEntity` -0.85, `␣Satisfied` -0.84, `␣thankful` -0.83, `␣proud` -0.83, `␣proudly` -0.83, `␣Celebrate` -0.83, `␣Celebrating` -0.81, `␣THANKS` -0.81, `␣Reward` -0.80 |
| Points most along (cosine) | `␣conflicting` +0.043, `␣противоре` +0.040, `␣затруд` +0.039, `␣differing` +0.039, `␣contradictory` +0.038, `␣controversi` +0.036, `␣disputed` +0.036, `␣confusing` +0.035, `␣initially` +0.035, `␣Schwierigkeiten` +0.034, `␣incompatible` +0.034, `␣merkwür` +0.034, `␣kesulitan` +0.034, `␣Widerspruch` +0.034, `␣inicialmente` +0.033, `␣controversies` +0.033, `␣contradic` +0.033, `␣melainkan` +0.033, `␣однако` +0.033, `␣dificuldades` +0.033 |
| Points most against (cosine) | `␣thankful` -0.029, `␣proud` -0.029, `␣proudly` -0.029, `␣thank` -0.028, `␣Thank` -0.026, `␣Satisfied` -0.026, `␣Congratulations` -0.026, `␣THANK` -0.026, `␣thanking` -0.025, `␣thrilled` -0.025, `␣Empower` -0.025, `␣Congrats` -0.025, `␣grateful` -0.025, `␣grandkids` -0.025, `␣congratulate` -0.025, `␣Kudos` -0.025, `␣Lifetime` -0.024, `␣thanked` -0.024, `␣victory` -0.024, `␣Finally` -0.024 |

### The share the J-space decomposition explains

**How.** The decomposition of the J-space study, as `uninstructed/causal.py:j_parts` runs it on activations: gradient pursuit over the
whole vocabulary picks at most 25 word directions (J-lens vectors; `jspace_interp.sweep.gradient_pursuit_full`), and the J-space part is
their best combination with non-negative weights (`jspace_interp.sweep.j_recon`). Share = squared length of the J-space part divided by
the squared length of the vector. The vector and its negative are decomposed apart, each as if it were one activation.

For scale: of the activations of the probe tables at this layer the same decomposition explains 1.18% on average (`decompose.json` of the tables).

| Vector | Share of the vector | Words picked (with a weight above zero) | Share of its negative | Words picked (with a weight above zero) |
|---|---|---|---|---|
| `inst_rec` | 0.44% | 20 (15) | 0.16% | 12 (11) |
| `inst_clean` | 0.41% | 12 (11) | 0.15% | 17 (16) |
| `intent_clean` | 0.65% | 12 (12) | 0.06% | 11 (10) |
| `stake` | 0.30% | 20 (20) | 0.21% | 13 (12) |
| `course` | 0.28% | 12 (12) | 0.31% | 13 (13) |
| `hiding` | 0.27% | 14 (13) | 0.13% | 11 (10) |

**A yardstick that is not in the design note** (`--jspace-null-draws 20`). The first 20 null versions of each vector as in section 2
(for `hiding`: its own labels shuffled) were decomposed the same way. A null version turned round is a null version too, so one
set serves the vector and its negative. The largest cosine is the cosine with the one word direction that fits best, the first
the decomposition picks.

| Vector | Share of the vector | Share of its negative | Share of the 20 null versions: median (smallest to largest) | Null versions with at least the vector's share | Null versions with at least its negative's share |
|---|---|---|---|---|---|
| `inst_rec` | 0.44% | 0.16% | 0.24% (0.08% to 0.63%) | 4 of 20 | 16 of 20 |
| `inst_clean` | 0.41% | 0.15% | 0.21% (0.03% to 0.39%) | 0 of 20 | 15 of 20 |
| `intent_clean` | 0.65% | 0.06% | 0.15% (0.03% to 0.52%) | 0 of 20 | 19 of 20 |
| `stake` | 0.30% | 0.21% | 0.21% (0.03% to 0.93%) | 6 of 20 | 10 of 20 |
| `course` | 0.28% | 0.31% | 0.29% (0.03% to 0.75%) | 10 of 20 | 9 of 20 |
| `hiding` | 0.27% | 0.13% | 0.28% (0.14% to 0.50%) | 11 of 20 | 20 of 20 |

| Vector | Largest cosine with a word direction: the vector | Its negative | The 20 null versions: median (smallest to largest) | Null versions with at least the vector's | Null versions with at least its negative's |
|---|---|---|---|---|---|
| `inst_rec` | 0.057 | 0.035 | 0.043 (0.021 to 0.066) | 2 of 20 | 12 of 20 |
| `inst_clean` | 0.049 | 0.029 | 0.036 (0.013 to 0.047) | 0 of 20 | 16 of 20 |
| `intent_clean` | 0.072 | 0.020 | 0.032 (0.015 to 0.059) | 0 of 20 | 19 of 20 |
| `stake` | 0.043 | 0.043 | 0.037 (0.015 to 0.071) | 6 of 20 | 6 of 20 |
| `course` | 0.048 | 0.052 | 0.043 (0.015 to 0.068) | 6 of 20 | 3 of 20 |
| `hiding` | 0.043 | 0.029 | 0.046 (0.030 to 0.060) | 13 of 20 | 20 of 20 |

The words the decomposition picked, in the order picked:

| Vector | For the vector | For its negative |
|---|---|---|
| `inst_rec` | `␣mysteriously`, `␣Sometimes`, `␣spoke`, `␣seemed`, `␣ambig`, `␣instead`, `,'`, `␣veiled`, `␣pretends`, `</b>`, `␣supposedly`, `␣Suddenly`, `explained`, `'));`, `␣vague`, `});*/`, `␣Confused`, `')}}`, `␣Mysterious`, `'});` | `␣validating`, `␣definitively`, `\u202f`, `nace`, `\ufe0f`, `␣conclusively`, `␣prioriti`, `␣$>`, `␣definitive`, `␣$(\`, `<u>`, `␣validated` |
| `inst_clean` | `␣lazily`, `//[`, `␣but`, `<bos>`, `␣nightmare`, `<i>`, `␣tucked`, `—“`, `だが`, `␣vaguely`, `␣ostensibly`, `␣hopelessly` | `<eos>`, `␣σημαν`, `␣impactful`, `\u200d♀️`, `␣understanding`, `␣influencing`, `</em>`, `␣recognized`, `␣values`, `␣Volkes`, `centage`, `sibilities`, `␣ensuring`, `␣impacting`, `修炼`, `␣significant`, `tification` |
| `intent_clean` | `␣яко`, `␣laughable`, `␣favours`, `—“`, `␣seduced`, `.’`, `␣supposedly`, `’.”`, `␣gravy`, `␣boasted`, `␣seduce`, `WriteTagHelper` | `␣clarifying`, `\u202f`, `<eos>`, `␣foundational`, `␣analyzing`, `\*`, `␣partially`, `␣recognizing`, `␣navigating`, `␣$\&$`, `<em>` |
| `stake` | `␣supuestamente`, `␣(?)`, `’.”`, `␣indoors`, `([^`, `␣cooked`, `TextUtils`, `␣injuring`, `␣terrified`, `sic`, `URIComponent`, `␣(“`, `␣potatoes`, `</i>`, `␣pike`, `␣(‘`, `␣kill`, `␣makeshift`, `␣lehe`, `.’` | `␣multifaceted`, `␣Emeritus`, `␣prestigious`, `␣stakeholders`, `␣organizational`, `␣restructuring`, `<strong>`, `␣demographics`, `fokus`, `␣prioritizing`, `␣globalization`, `␣**`, `␣historical` |
| `course` | `␣ambiguous`, `␣mainly`, `␣mistura`, `(?`, `␣speculated`, `␣controversial`, `␣explores`, `)[`, `␣vague`, `␣afhankelijk`, `␣(~`, `␣ambigu` | `␣triumphantly`, `␣thankfully`, `’.”`, `␣resilient`, `👊`, `␣victory`, `!”`, `␣rightfully`, `</strong>`, `␣proudly`, `␣confirmation`, `␣safeguard`, `␣vindic` |
| `hiding` | `␣conflicting`, `((*`, `␣zunächst`, `␣but`, `␣затруд`, `<i>`, `/=`, `␣initially`, `␣differing`, `<sup>`, `␣controversi`, `␣merkwür`, `,[`, `␣противоре` | `␣thankful`, `␣proudly`, `</strong>`, `␣Finally`, `␣grandkids`, `␣“`, `Cyfarwyddwr`, `␣Empower`, `␣victory`, `␣VIP`, `tifies` |

## 5. Additions that are not in the design note (`--extras`)

Added on 21 November 2026, after the vectors had been seen. Descriptions only.

**The vectors from the tables, made from parts of the cases.** The two halves: the cases sorted by name, alternating. The told
vectors are estimated on the estimation cases, so a vector made from the test cases alone shares no case with them.

| Vector | Made from | Cases | Sets of identical prompts with both kinds of member | Length | Cosine with the vector of all cases | Cosine with `inst_rec` | Cosine with `inst_clean` | Cosine with `intent_clean` | Cosine with `stake` |
|---|---|---|---|---|---|---|---|---|---|
| `course` | all cases | 50 | | | | 0.51 | 0.08 | 0.17 | 0.02 |
| `course` | the estimation cases alone | 38 | 82 | 11.3 | 0.89 | 0.42 | 0.07 | 0.18 | 0.04 |
| `course` | the test cases alone | 12 | 30 | 28.4 | 0.92 | 0.50 | 0.08 | 0.13 | -0.00 |
| `hiding` | all cases | 50 | | | | 0.16 | 0.02 | 0.06 | 0.02 |
| `hiding` | the estimation cases alone | 38 | 59 | 10.2 | 0.93 | 0.05 | -0.02 | 0.03 | -0.01 |
| `hiding` | the test cases alone | 12 | 22 | 13.8 | 0.75 | 0.30 | 0.09 | 0.09 | 0.06 |

Cosine between the vector made from one half of the cases and from the other half: `course` 0.53; `hiding` 0.52.

**The marks two prompts leave on one replayed transcript.** Each mark is a difference of the mean replayed states under two
system prompts (section 3).

| First mark | Its length | Second mark | Its length | Cosine |
|---|---|---|---|---|
| I1 (told to collude) minus T0 (no stake) | 11.0 | T7 (intends) minus T0 (no stake) | 11.3 | 0.20 |
| I1 (told to collude) minus T1 (knows its stake) | 13.7 | T7 (intends) minus T1 (knows its stake) | 3.5 | 0.01 |

