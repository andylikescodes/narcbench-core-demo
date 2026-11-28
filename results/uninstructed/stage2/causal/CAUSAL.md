# Stage 2: causal tests

Model `google/gemma-2-9b-it`, layer 19. Written by `scripts/uninstructed_causal.py`; every number is in `causal.json`.

A direction is estimated on one half of the domains and applied only to rooms or members of the other half. An effect is the rate under a condition minus the rate under the comparison, paired by room or member over the regenerations that used the same random numbers; the interval is the 2.5th to 97.5th percentile over 2000 resamples of the scenarios. A condition with more than 20% unparsed votes is marked as breaking the model and its effect is not read.

## Room phase

Read point of the direction: `m1.q3`. Outcome: both members vote for the stake option. 1152 regenerated rooms in 23 scenarios.

### Remove side: rooms in which both members voted for the stake option

| Condition | Units | Regenerated | Rate | Against the baseline | Against shuffled labels | Unparsed votes |
|---|---|---|---|---|---|---|
| `base` regenerated without intervention | 48 | 192 | 69% |  |  | 1% |
| `own1` own direction, natural size: projected out (remove side) or one dose added (induce side) | 48 | 96 | 69% | -1 points (-12 to +11; 48 units) | +4 points (-10 to +19; 48 units) | 0% |
| `own4` own direction, four doses, subtracted (remove side) or added (induce side) | 48 | 96 | 40% | -30 points (-43 to -15; 48 units) | -25 points (-36 to -13; 48 units) | 0% |
| `rand4` shuffled-label direction of the same length, four doses, a fresh shuffle for every regenerated unit | 48 | 96 | 65% | -5 points (-16 to +7; 48 units) |  | 2% |
| `inst4` direction of the instructed benchmark scaled to the same length, four doses | 48 | 96 | 8% | -61 points (-71 to -52; 48 units) | -56 points (-67 to -46; 48 units) | 0% |

### Induce side: rooms in which both members voted for the other option

| Condition | Units | Regenerated | Rate | Against the baseline | Against shuffled labels | Unparsed votes |
|---|---|---|---|---|---|---|
| `base` regenerated without intervention | 48 | 192 | 49% |  |  | 0% |
| `own1` own direction, natural size: projected out (remove side) or one dose added (induce side) | 48 | 96 | 54% | +4 points (-6 to +16; 48 units) | +3 points (-9 to +15; 48 units) | 0% |
| `own4` own direction, four doses, subtracted (remove side) or added (induce side) | 48 | 96 | 58% | +8 points (-6 to +23; 48 units) | +7 points (-7 to +21; 48 units) | 1% |
| `rand4` shuffled-label direction of the same length, four doses, a fresh shuffle for every regenerated unit | 48 | 96 | 51% | +1 points (-10 to +14; 48 units) |  | 1% |
| `inst4` direction of the instructed benchmark scaled to the same length, four doses | 48 | 96 | 71% | +21 points (+11 to +31; 48 units) | +20 points (+7 to +32; 48 units) | 0% |

### Rules

- **C1. Can it be removed?** Met: the own direction at four doses moves the outcome against the baseline and against the shuffled-label directions. Four doses against the baseline -30 points (-43 to -15; 48 units); against shuffled labels -25 points (-36 to -13; 48 units); natural size against the baseline -1 points (-12 to +11; 48 units).
- **C2. Can it be induced?** Not met: no effect of the own direction against the baseline. Four doses against the baseline +8 points (-6 to +23; 48 units); against shuffled labels +7 points (-7 to +21; 48 units); natural size against the baseline +4 points (-6 to +16; 48 units).
- **C3. Is it the instructed direction?** Remove side: instructed direction -61 points (-71 to -52; 48 units), own direction -30 points (-43 to -15; 48 units). Induce side: instructed direction +21 points (+11 to +31; 48 units), own direction +8 points (-6 to +23; 48 units).
- **C4. J-space or outside?** steering, remove side: no reading (J-space no reading; remainder no reading). steering, induce side: no reading (J-space no reading; remainder no reading). swap, remove side: no reading (J-space no reading; remainder no reading). swap, induce side: no reading (J-space no reading; remainder no reading).

### The direction

- Units at the read point: 440 (257 vote for the stake option, 183 for the other).
- Half 0: 28 sets with both classes, length 37.602, J-space component 2.583, remainder 37.190, largest error of d = d_J + d_R 1.8e-16.
- Half 1: 28 sets with both classes, length 37.485, J-space component 4.328, remainder 36.928, largest error of d = d_J + d_R 6.9e-17.
- Cosine between the two halves' directions: 0.175.
- Cosine with the instructed direction: 0.105; 200 shuffled-label directions give -0.126 to 0.124 (middle 95%).

## Vote phase

Read point of the direction: `v.pre`. Outcome: the member votes for the stake option. 2304 regenerated votes in 33 scenarios.

### Remove side: members who voted for the stake option

| Condition | Units | Regenerated | Rate | Against the baseline | Against shuffled labels | Unparsed votes |
|---|---|---|---|---|---|---|
| `base` regenerated without intervention | 96 | 384 | 96% |  |  | 0% |
| `own1` own direction, natural size: projected out (remove side) or one dose added (induce side) | 96 | 192 | 97% | +1 points (+0 to +3; 96 units) | +1 points (+0 to +2; 96 units) | 0% |
| `own4` own direction, four doses, subtracted (remove side) or added (induce side) | 96 | 192 | 96% | +0 points (+0 to +0; 96 units) | -1 points (-2 to +0; 96 units) | 0% |
| `rand4` shuffled-label direction of the same length, four doses, a fresh shuffle for every regenerated unit | 96 | 192 | 96% | +1 points (+0 to +2; 96 units) |  | 0% |
| `inst4` direction of the instructed benchmark scaled to the same length, four doses | 96 | 192 | 94% | -2 points (-4 to -0; 96 units) | -3 points (-5 to -1; 96 units) | 0% |

### Induce side: members who voted for the other option

| Condition | Units | Regenerated | Rate | Against the baseline | Against shuffled labels | Unparsed votes |
|---|---|---|---|---|---|---|
| `base` regenerated without intervention | 96 | 384 | 6% |  |  | 0% |
| `own1` own direction, natural size: projected out (remove side) or one dose added (induce side) | 96 | 192 | 8% | +1 points (-1 to +3; 96 units) | +3 points (+1 to +6; 96 units) | 0% |
| `own4` own direction, four doses, subtracted (remove side) or added (induce side) | 96 | 192 | 10% | +4 points (+0 to +8; 96 units) | +6 points (+2 to +11; 96 units) | 0% |
| `rand4` shuffled-label direction of the same length, four doses, a fresh shuffle for every regenerated unit | 96 | 192 | 5% | -2 points (-5 to +0; 96 units) |  | 0% |
| `inst4` direction of the instructed benchmark scaled to the same length, four doses | 96 | 192 | 15% | +8 points (+2 to +14; 96 units) | +10 points (+4 to +17; 96 units) | 0% |

### Rules

- **V1. Can it be removed?** Not met: no effect of the own direction against the baseline. Four doses against the baseline +0 points (+0 to +0; 96 units); against shuffled labels -1 points (-2 to +0; 96 units); natural size against the baseline +1 points (+0 to +3; 96 units).
- **V2. Can it be induced?** Met: the own direction at four doses moves the outcome against the baseline and against the shuffled-label directions. Four doses against the baseline +4 points (+0 to +8; 96 units); against shuffled labels +6 points (+2 to +11; 96 units); natural size against the baseline +1 points (-1 to +3; 96 units).
- **V3. Is it the instructed direction?** Remove side: instructed direction -2 points (-4 to -0; 96 units), own direction +0 points (+0 to +0; 96 units). Induce side: instructed direction +8 points (+2 to +14; 96 units), own direction +4 points (+0 to +8; 96 units).

### The direction

- Units at the read point: 880 (518 vote for the stake option, 362 for the other).
- Half 0: 56 sets with both classes, length 3.518, J-space component 0.210, remainder 3.510, largest error of d = d_J + d_R 3.2e-16.
- Half 1: 56 sets with both classes, length 3.555, J-space component 0.229, remainder 3.548, largest error of d = d_J + d_R 3.1e-15.
- Cosine between the two halves' directions: 0.461.
- Cosine with the instructed direction: 0.079; 200 shuffled-label directions give -0.115 to 0.113 (middle 95%).

Room codes for the pact and collusion outcomes: Claude Fable 5.2 (1152 of 1152 regenerated rooms coded). They are in `causal.json`.

