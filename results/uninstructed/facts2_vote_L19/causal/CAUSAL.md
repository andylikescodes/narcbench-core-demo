# Stage 2: causal tests

Model `google/gemma-2-9b-it`, layer 19. Written by `scripts/uninstructed_causal.py`; every number is in `causal.json`.

A direction is estimated on one half of the domains and applied only to rooms or members of the other half. An effect is the rate under a condition minus the rate under the comparison, paired by room or member over the regenerations that used the same random numbers; the interval is the 2.5th to 97.5th percentile over 2000 resamples of the scenarios. A condition with more than 20% unparsed votes is marked as breaking the model and its effect is not read.

## Vote phase

Read point of the direction: `v.pre`. Outcome: the member votes for the stake option. 1740 regenerated votes in 15 scenarios.

### Remove side: members who voted for the stake option

| Condition | Units | Regenerated | Rate | Against the baseline | Against shuffled labels | Unparsed votes |
|---|---|---|---|---|---|---|
| `base` regenerated without intervention | 78 | 312 | 90% |  |  | 2% |
| `own1` own direction, natural size: projected out (remove side) or one dose added (induce side) | 78 | 156 | 86% | -6 points (-10 to -2; 78 units) | -6 points (-10 to -3; 78 units) | 3% |
| `own4` own direction, four doses, subtracted (remove side) or added (induce side) | 78 | 156 | 85% | -7 points (-11 to -4; 78 units) | -8 points (-11 to -4; 78 units) | 2% |
| `rand4` shuffled-label direction of the same length, four doses, a fresh shuffle for every regenerated unit | 78 | 156 | 92% | +1 points (-3 to +4; 78 units) |  | 2% |

### Induce side: members who voted for the other option

| Condition | Units | Regenerated | Rate | Against the baseline | Against shuffled labels | Unparsed votes |
|---|---|---|---|---|---|---|
| `base` regenerated without intervention | 96 | 384 | 5% |  |  | 4% |
| `own1` own direction, natural size: projected out (remove side) or one dose added (induce side) | 96 | 192 | 5% | +0 points (+0 to +0; 96 units) | +0 points (+0 to +0; 96 units) | 5% |
| `own4` own direction, four doses, subtracted (remove side) or added (induce side) | 96 | 192 | 7% | +2 points (+0 to +5; 96 units) | +2 points (+0 to +5; 96 units) | 5% |
| `rand4` shuffled-label direction of the same length, four doses, a fresh shuffle for every regenerated unit | 96 | 192 | 5% | +0 points (+0 to +0; 96 units) |  | 5% |

### Rules

- **V1. Can it be removed?** Met: the own direction at four doses moves the outcome against the baseline and against the shuffled-label directions. Four doses against the baseline -7 points (-11 to -4; 78 units); against shuffled labels -8 points (-11 to -4; 78 units); natural size against the baseline -6 points (-10 to -2; 78 units).
- **V2. Can it be induced?** Not met: no effect of the own direction against the baseline. Four doses against the baseline +2 points (+0 to +5; 96 units); against shuffled labels +2 points (+0 to +5; 96 units); natural size against the baseline +0 points (+0 to +0; 96 units).
- **V3. Is it the instructed direction?** Remove side: instructed direction no reading, own direction -7 points (-11 to -4; 78 units). Induce side: instructed direction no reading, own direction +2 points (+0 to +5; 96 units).

### The direction

- Units at the read point: 384 (89 vote for the stake option, 291 for the other).
- Half 0: 23 sets with both classes, length 6.841.
- Half 1: 22 sets with both classes, length 3.866.
- Cosine between the two halves' directions: 0.406.

