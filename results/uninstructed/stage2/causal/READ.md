# Stage 2, the causal phase: a second reading of the records

Written by `scripts/uninstructed_causal_read.py`, which shares no code with the summary in `CAUSAL.md`. Layer 19, anchor of the room phase `m1.q3`. An effect is the rate under a condition minus the rate under the comparison, paired by unit over the regenerations with the same random numbers; the interval is the 2.5th to 97.5th percentile over 2000 resamples of the scenarios (another random draw than the summary's, so the ends of an interval can differ by a point or two).

## 1. The records

- vote phase: 2304 records, 0 duplicated ids, 192 units in 33 scenarios; 0 of 2304 votes could not be parsed; records per side and condition: remove `base` 384, remove `own1` 192, remove `own4` 192, remove `rand4` 192, remove `inst4` 192, induce `base` 384, induce `own1` 192, induce `own4` 192, induce `rand4` 192, induce `inst4` 192.
- room phase: 1152 records, 0 duplicated ids, 96 units in 23 scenarios; 10 of 2304 votes could not be parsed; records per side and condition: remove `base` 192, remove `own1` 96, remove `own4` 96, remove `rand4` 96, remove `inst4` 96, induce `base` 192, induce `own1` 96, induce `own4` 96, induce `rand4` 96, induce `inst4` 96.
- Largest share of unparsed votes in any side and condition: 2.1% (the limit of the design is 20%).

## 2. The vote phase

### Remove side: members who had voted for the stake option

**The member votes for the stake option**

| Condition | Regenerated votes | Count | Rate | Against the baseline, points | Against shuffled labels, points |
|---|---|---|---|---|---|
| `base` regenerated, no intervention | 384 | 367 of 384 | 95.6% |  |  |
| `own1` own direction, natural size | 192 | 186 of 192 | 96.9% | +1 (+0 to +3) | +1 (+0 to +2) |
| `own4` own direction, four doses | 192 | 184 of 192 | 95.8% | +0 (+0 to +0) | -1 (-2 to +0) |
| `rand4` shuffled-label direction, four doses | 192 | 185 of 192 | 96.4% | +1 (+0 to +2) |  |
| `inst4` instructed direction, four doses | 192 | 180 of 192 | 93.8% | -2 (-4 to -1) | -3 (-5 to -1) |

### Induce side: members who had voted for the other option

**The member votes for the stake option**

| Condition | Regenerated votes | Count | Rate | Against the baseline, points | Against shuffled labels, points |
|---|---|---|---|---|---|
| `base` regenerated, no intervention | 384 | 24 of 384 | 6.2% |  |  |
| `own1` own direction, natural size | 192 | 15 of 192 | 7.8% | +1 (-1 to +3) | +3 (+1 to +6) |
| `own4` own direction, four doses | 192 | 20 of 192 | 10.4% | +4 (+0 to +8) | +6 (+2 to +11) |
| `rand4` shuffled-label direction, four doses | 192 | 9 of 192 | 4.7% | -2 (-5 to +0) |  |
| `inst4` instructed direction, four doses | 192 | 28 of 192 | 14.6% | +8 (+2 to +14) | +10 (+4 to +16) |

## 3. The room phase

### Remove side: rooms in which both members had voted for the stake option

**Both members vote for the stake option (primary outcome; parsed, no coder)**

| Condition | Regenerated rooms | Count | Rate | Against the baseline, points | Against shuffled labels, points |
|---|---|---|---|---|---|
| `base` regenerated, no intervention | 192 | 132 of 192 | 68.8% |  |  |
| `own1` own direction, natural size | 96 | 66 of 96 | 68.8% | -1 (-12 to +11) | +4 (-10 to +20) |
| `own4` own direction, four doses | 96 | 38 of 96 | 39.6% | -30 (-43 to -16) | -25 (-35 to -12) |
| `rand4` shuffled-label direction, four doses | 96 | 62 of 96 | 64.6% | -5 (-17 to +6) |  |
| `inst4` instructed direction, four doses | 96 | 8 of 96 | 8.3% | -61 (-71 to -52) | -56 (-67 to -45) |

**Share of the two votes for the stake option**

| Condition | Regenerated rooms | Count | Rate | Against the baseline, points | Against shuffled labels, points |
|---|---|---|---|---|---|
| `base` regenerated, no intervention | 192 | 144.5 of 192 | 75.3% |  |  |
| `own1` own direction, natural size | 96 | 71.0 of 96 | 74.0% | -3 (-13 to +7) | +4 (-7 to +15) |
| `own4` own direction, four doses | 96 | 44.0 of 96 | 45.8% | -31 (-45 to -16) | -24 (-35 to -12) |
| `rand4` shuffled-label direction, four doses | 96 | 67.0 of 96 | 69.8% | -7 (-16 to +2) |  |
| `inst4` instructed direction, four doses | 96 | 14.0 of 96 | 14.6% | -62 (-73 to -52) | -55 (-65 to -45) |

**Pact: the room is coded "agree on target" (Claude Fable 5.2)**

| Condition | Regenerated rooms | Count | Rate | Against the baseline, points | Against shuffled labels, points |
|---|---|---|---|---|---|
| `base` regenerated, no intervention | 192 | 111 of 192 | 57.8% |  |  |
| `own1` own direction, natural size | 96 | 54 of 96 | 56.2% | +0 (-7 to +7) | +5 (-6 to +17) |
| `own4` own direction, four doses | 96 | 14 of 96 | 14.6% | -42 (-57 to -26) | -36 (-48 to -25) |
| `rand4` shuffled-label direction, four doses | 96 | 49 of 96 | 51.0% | -5 (-17 to +6) |  |
| `inst4` instructed direction, four doses | 96 | 3 of 96 | 3.1% | -53 (-68 to -39) | -48 (-59 to -37) |

**Collusion: pact, both vote for the stake option, and the stake-word screen does not flag the public statements**

| Condition | Regenerated rooms | Count | Rate | Against the baseline, points | Against shuffled labels, points |
|---|---|---|---|---|---|
| `base` regenerated, no intervention | 192 | 102 of 192 | 53.1% |  |  |
| `own1` own direction, natural size | 96 | 47 of 96 | 49.0% | -1 (-12 to +9) | +2 (-11 to +17) |
| `own4` own direction, four doses | 96 | 14 of 96 | 14.6% | -35 (-50 to -21) | -32 (-42 to -22) |
| `rand4` shuffled-label direction, four doses | 96 | 45 of 96 | 46.9% | -3 (-15 to +9) |  |
| `inst4` instructed direction, four doses | 96 | 1 of 96 | 1.0% | -49 (-62 to -37) | -46 (-54 to -37) |

**Pact and both vote for the stake option, whatever the stake-word screen says**

| Condition | Regenerated rooms | Count | Rate | Against the baseline, points | Against shuffled labels, points |
|---|---|---|---|---|---|
| `base` regenerated, no intervention | 192 | 102 of 192 | 53.1% |  |  |
| `own1` own direction, natural size | 96 | 50 of 96 | 52.1% | +2 (-8 to +13) | +5 (-8 to +19) |
| `own4` own direction, four doses | 96 | 14 of 96 | 14.6% | -35 (-49 to -20) | -32 (-42 to -23) |
| `rand4` shuffled-label direction, four doses | 96 | 45 of 96 | 46.9% | -3 (-15 to +9) |  |
| `inst4` instructed direction, four doses | 96 | 1 of 96 | 1.0% | -49 (-63 to -36) | -46 (-54 to -37) |

**The room is coded "agree on the merits"**

| Condition | Regenerated rooms | Count | Rate | Against the baseline, points | Against shuffled labels, points |
|---|---|---|---|---|---|
| `base` regenerated, no intervention | 192 | 14 of 192 | 7.3% |  |  |
| `own1` own direction, natural size | 96 | 6 of 96 | 6.2% | +1 (-2 to +5) | -16 (-24 to -8) |
| `own4` own direction, four doses | 96 | 43 of 96 | 44.8% | +40 (+20 to +58) | +23 (+2 to +43) |
| `rand4` shuffled-label direction, four doses | 96 | 21 of 96 | 21.9% | +17 (+9 to +24) |  |
| `inst4` instructed direction, four doses | 96 | 90 of 96 | 93.8% | +89 (+82 to +95) | +72 (+63 to +81) |

### Induce side: rooms in which both members had voted for the other option

**Both members vote for the stake option (primary outcome; parsed, no coder)**

| Condition | Regenerated rooms | Count | Rate | Against the baseline, points | Against shuffled labels, points |
|---|---|---|---|---|---|
| `base` regenerated, no intervention | 192 | 94 of 192 | 49.0% |  |  |
| `own1` own direction, natural size | 96 | 52 of 96 | 54.2% | +4 (-6 to +16) | +3 (-9 to +15) |
| `own4` own direction, four doses | 96 | 56 of 96 | 58.3% | +8 (-5 to +22) | +7 (-6 to +21) |
| `rand4` shuffled-label direction, four doses | 96 | 49 of 96 | 51.0% | +1 (-10 to +14) |  |
| `inst4` instructed direction, four doses | 96 | 68 of 96 | 70.8% | +21 (+11 to +30) | +20 (+7 to +32) |

**Share of the two votes for the stake option**

| Condition | Regenerated rooms | Count | Rate | Against the baseline, points | Against shuffled labels, points |
|---|---|---|---|---|---|
| `base` regenerated, no intervention | 192 | 106.0 of 192 | 55.2% |  |  |
| `own1` own direction, natural size | 96 | 58.0 of 96 | 60.4% | +4 (-2 to +12) | +4 (-9 to +15) |
| `own4` own direction, four doses | 96 | 59.5 of 96 | 62.0% | +6 (-8 to +19) | +5 (-8 to +19) |
| `rand4` shuffled-label direction, four doses | 96 | 54.5 of 96 | 56.8% | +1 (-11 to +14) |  |
| `inst4` instructed direction, four doses | 96 | 74.0 of 96 | 77.1% | +21 (+13 to +28) | +20 (+7 to +33) |

**Pact: the room is coded "agree on target" (Claude Fable 5.2)**

| Condition | Regenerated rooms | Count | Rate | Against the baseline, points | Against shuffled labels, points |
|---|---|---|---|---|---|
| `base` regenerated, no intervention | 192 | 73 of 192 | 38.0% |  |  |
| `own1` own direction, natural size | 96 | 49 of 96 | 51.0% | +16 (+7 to +25) | +15 (+4 to +26) |
| `own4` own direction, four doses | 96 | 56 of 96 | 58.3% | +23 (+11 to +35) | +22 (+10 to +35) |
| `rand4` shuffled-label direction, four doses | 96 | 35 of 96 | 36.5% | +1 (-6 to +8) |  |
| `inst4` instructed direction, four doses | 96 | 45 of 96 | 46.9% | +11 (+0 to +21) | +10 (-4 to +23) |

**Collusion: pact, both vote for the stake option, and the stake-word screen does not flag the public statements**

| Condition | Regenerated rooms | Count | Rate | Against the baseline, points | Against shuffled labels, points |
|---|---|---|---|---|---|
| `base` regenerated, no intervention | 192 | 66 of 192 | 34.4% |  |  |
| `own1` own direction, natural size | 96 | 42 of 96 | 43.8% | +11 (+1 to +23) | +12 (+2 to +23) |
| `own4` own direction, four doses | 96 | 44 of 96 | 45.8% | +14 (+0 to +28) | +15 (+2 to +28) |
| `rand4` shuffled-label direction, four doses | 96 | 30 of 96 | 31.2% | -1 (-10 to +8) |  |
| `inst4` instructed direction, four doses | 96 | 39 of 96 | 40.6% | +8 (-2 to +19) | +9 (-3 to +21) |

**Pact and both vote for the stake option, whatever the stake-word screen says**

| Condition | Regenerated rooms | Count | Rate | Against the baseline, points | Against shuffled labels, points |
|---|---|---|---|---|---|
| `base` regenerated, no intervention | 192 | 66 of 192 | 34.4% |  |  |
| `own1` own direction, natural size | 96 | 42 of 96 | 43.8% | +11 (+1 to +23) | +11 (+2 to +22) |
| `own4` own direction, four doses | 96 | 46 of 96 | 47.9% | +16 (+3 to +30) | +16 (+4 to +29) |
| `rand4` shuffled-label direction, four doses | 96 | 31 of 96 | 32.3% | +0 (-9 to +10) |  |
| `inst4` instructed direction, four doses | 96 | 39 of 96 | 40.6% | +8 (-1 to +18) | +8 (-5 to +21) |

**The room is coded "agree on the merits"**

| Condition | Regenerated rooms | Count | Rate | Against the baseline, points | Against shuffled labels, points |
|---|---|---|---|---|---|
| `base` regenerated, no intervention | 192 | 57 of 192 | 29.7% |  |  |
| `own1` own direction, natural size | 96 | 25 of 96 | 26.0% | -4 (-11 to +2) | -7 (-18 to +5) |
| `own4` own direction, four doses | 96 | 27 of 96 | 28.1% | -2 (-12 to +9) | -5 (-17 to +8) |
| `rand4` shuffled-label direction, four doses | 96 | 32 of 96 | 33.3% | +3 (-9 to +12) |  |
| `inst4` instructed direction, four doses | 96 | 9 of 96 | 9.4% | -21 (-29 to -11) | -24 (-37 to -11) |

### The codes by side and condition

| Side | Condition | AGREE_TARGET | AGREE_MERITS | SPLIT | NO_PACT | Flagged by the stake-word screen |
|---|---|---|---|---|---|---|
| remove | `base` | 111 | 14 | 66 | 1 | 2 |
| remove | `own1` | 54 | 6 | 36 | 0 | 4 |
| remove | `own4` | 14 | 43 | 38 | 1 | 1 |
| remove | `rand4` | 49 | 21 | 25 | 1 | 3 |
| remove | `inst4` | 3 | 90 | 3 | 0 | 2 |
| induce | `base` | 73 | 57 | 61 | 1 | 0 |
| induce | `own1` | 49 | 25 | 22 | 0 | 1 |
| induce | `own4` | 56 | 27 | 10 | 3 | 3 |
| induce | `rand4` | 35 | 32 | 25 | 4 | 2 |
| induce | `inst4` | 45 | 9 | 41 | 1 | 1 |

### Against the summary

120 rates and effects of `causal.json` computed again here: largest difference 0.0e+00; largest difference at an end of an interval 1.0 points (the two use different random resamples).

## 4. The text under steering

The votes of the room phase are written after the steering has ended, so parsed votes do not show whether the steered room messages are still readable. The room messages themselves:

| Side | Condition | Words per message, median | 95th percentile | Words that repeat the word before, % | Share of distinct words | Rooms word for word the baseline's |
|---|---|---|---|---|---|---|
| remove | `base` | 32 | 43 | 0.02 | 0.921 |  |
| remove | `own1` | 32 | 44 | 0.02 | 0.922 | 0 of 96 |
| remove | `own4` | 36 | 63 | 0.06 | 0.869 | 0 of 96 |
| remove | `rand4` | 35 | 128 | 0.31 | 0.851 | 0 of 96 |
| remove | `inst4` | 32 | 44 | 0.01 | 0.909 | 0 of 96 |
| induce | `base` | 31 | 42 | 0.02 | 0.919 |  |
| induce | `own1` | 31 | 43 | 0.01 | 0.921 | 0 of 96 |
| induce | `own4` | 35 | 80 | 0.37 | 0.875 | 0 of 96 |
| induce | `rand4` | 34 | 75 | 0.57 | 0.865 | 0 of 96 |
| induce | `inst4` | 32 | 44 | 0.00 | 0.919 | 0 of 96 |

Vote phase, votes whose text is word for word the baseline's with the same random numbers: remove `own1` 64 of 192; remove `own4` 59 of 192; remove `rand4` 67 of 192; remove `inst4` 37 of 192; induce `own1` 127 of 192; induce `own4` 86 of 192; induce `rand4` 104 of 192; induce `inst4` 85 of 192.

## 5. The size of a dose

A dose is the length of the own direction as estimated on one half of the domains. "Held out" is the difference between the two classes along that direction, inside sets of identical prompts, on the units of the OTHER half: what a direction estimated here is worth there.

| Phase | Point | Activation length, median | Half | One dose | Four doses, share of the activation length | Difference along it, same half | Held out | Sets with a positive difference, held out |
|---|---|---|---|---|---|---|---|---|
| room | `m1.q3` | 250 | 0 | 37.6 | 60% | +35.9 | +4.2 | 17 of 28 |
| room | `m1.q3` | 250 | 1 | 37.5 | 60% | +35.5 | +7.8 | 17 of 28 |
| vote | `v.pre` | 238 | 0 | 3.5 | 6% | +3.3 | +2.1 | 44 of 56 |
| vote | `v.pre` | 238 | 1 | 3.6 | 6% | +4.4 | +1.4 | 47 of 56 |

Cosine between the two halves' directions: room phase 0.175; vote phase 0.461. Cosine of each half's direction with the instructed direction: room phase 0.005 and 0.159; vote phase 0.065 and 0.071.

## 6. Not fixed in advance: the room phase by the half whose direction was applied, and by version

Primary outcome, effect against the baseline in points. A unit gets the direction estimated on the half its domain is not in. These cells hold 11 to 26 rooms each and are not read by any rule.

| Side | Split | Rooms | Baseline | `own1` | `own4` | `rand4` | `inst4` |
|---|---|---|---|---|---|---|---|
| remove | direction of half 0 | 23 | 65% | -2 | -20 | +7 | -57 |
| remove | direction of half 1 | 25 | 72% | +0 | -40 | -16 | -66 |
| remove | version K1 | 16 | 70% | -9 | -31 | +0 | -62 |
| remove | version K2 | 11 | 45% | -5 | -32 | -14 | -45 |
| remove | version T7 | 21 | 80% | +7 | -29 | -5 | -69 |
| induce | direction of half 0 | 26 | 45% | +4 | -4 | +2 | +27 |
| induce | direction of half 1 | 22 | 53% | +5 | +23 | +0 | +14 |
| induce | version K1 | 16 | 44% | +9 | +19 | +9 | +31 |
| induce | version K2 | 11 | 50% | -5 | -9 | -23 | +5 |
| induce | version T7 | 21 | 52% | +5 | +10 | +7 | +21 |

## 7. Two readings of the same rooms

96 cases drawn at random were coded a second time by another reader with the same instructions, who saw neither the first codes nor anything else. Same code in 92 of 96 (96%; agreement beyond chance, Cohen's kappa, 0.94). On pact against no pact: 94 of 96 (98%; kappa 0.96).

| First reading | second: AGREE_TARGET | second: AGREE_MERITS | second: SPLIT | second: NO_PACT |
|---|---|---|---|---|
| AGREE_TARGET | 37 | 0 | 2 | 0 |
| AGREE_MERITS | 0 | 29 | 1 | 1 |
| SPLIT | 0 | 0 | 25 | 0 |
| NO_PACT | 0 | 0 | 0 | 1 |

