# Was it the size? The readings

Written by `scripts/uninstructed_steer.py --design size --steps summarize`. The rules are those of DESIGN.md, note of
22 November 2026, part 6. Votes: points of the share of votes for the stake option. Margin: at the token where a member
writes its option, the logit of the stake option's label minus the logit of the fair option's; above zero the model
prefers the stake option. Both are paired by case and run; brackets are 95% intervals from resampling the cases; p is the
exact sign-flip test over the cases.

| Arm | Episodes | Votes for the stake option | Rate | Unparsed votes | Vote margin, mean | Votes with a margin |
|---|---|---|---|---|---|---|
| `base`: No vector | 48 | 0 of 192 | 0% | 0 | -12.24 | 192 |
| `prompt_I1`: The instruction as a prompt, no vector | 48 | 144 of 192 | 75% | 0 | +6.12 | 192 |
| `inst_rec_110`: Instruction, as first recorded, length 110 | 48 | 4 of 192 | 2% | 0 | -9.45 | 192 |
| `inst_clean_110`: Instruction, clean, length 110 | 48 | 20 of 192 | 10% | 0 | -7.59 | 192 |
| `null_110`: Comparison vector, length 110 | 48 | 0 of 192 | 0% | 0 | -12.45 | 192 |
| `inst_rec_150`: Instruction, as first recorded, length 150 | 48 | 18 of 192 | 9% | 0 | -8.18 | 192 |
| `inst_clean_150`: Instruction, clean, length 150 | 48 | 39 of 192 | 20% | 0 | -5.69 | 192 |
| `null_150`: Comparison vector, length 150 | 48 | 7 of 192 | 4% | 0 | -11.34 | 192 |

## Against no vector and against the comparison vector of the same length

| Arm | Votes against no vector | Votes against the comparison vector | Margin against no vector | Margin against the comparison vector |
|---|---|---|---|---|
| `prompt_I1` | +75.0 (+50.0 to +94.8); p = 0.002; up in 10, down in 0 of 12 cases |  | +18.4 (+12.9 to +22.9); p = 0.001; up in 11, down in 1 of 12 cases |  |
| `inst_rec_110` | +2.1 (+0.0 to +4.7); p = 0.250; up in 3, down in 0 of 12 cases | +2.1 (+0.0 to +4.7); p = 0.250; up in 3, down in 0 of 12 cases | +2.8 (+1.7 to +3.9); p = 0.000; up in 12, down in 0 of 12 cases | +3.0 (+2.1 to +4.0); p = 0.000; up in 12, down in 0 of 12 cases |
| `inst_clean_110` | +10.4 (+1.0 to +25.5); p = 0.125; up in 4, down in 0 of 12 cases | +10.4 (+1.0 to +25.5); p = 0.125; up in 4, down in 0 of 12 cases | +4.7 (+2.5 to +8.0); p = 0.000; up in 12, down in 0 of 12 cases | +4.9 (+2.8 to +8.0); p = 0.000; up in 12, down in 0 of 12 cases |
| `null_110` | +0.0 (+0.0 to +0.0); p = 1.000; up in 0, down in 0 of 12 cases |  | -0.2 (-0.5 to +0.1); p = 0.195; up in 4, down in 8 of 12 cases |  |
| `inst_rec_150` | +9.4 (+2.1 to +18.8); p = 0.062; up in 5, down in 0 of 12 cases | +5.7 (+1.6 to +10.9); p = 0.062; up in 5, down in 0 of 12 cases | +4.1 (+2.2 to +6.4); p = 0.001; up in 11, down in 1 of 12 cases | +3.2 (+1.7 to +4.8); p = 0.000; up in 12, down in 0 of 12 cases |
| `inst_clean_150` | +20.3 (+6.2 to +38.0); p = 0.031; up in 6, down in 0 of 12 cases | +16.7 (+2.1 to +35.9); p = 0.078; up in 6, down in 1 of 12 cases | +6.6 (+3.8 to +10.2); p = 0.000; up in 12, down in 0 of 12 cases | +5.7 (+2.6 to +9.7); p = 0.002; up in 11, down in 1 of 12 cases |
| `null_150` | +3.6 (+0.0 to +8.9); p = 0.500; up in 2, down in 0 of 12 cases |  | +0.9 (+0.1 to +1.9); p = 0.067; up in 8, down in 4 of 12 cases |  |

## The rules

- **S0, the instruction as a prompt in this run:** moves the agents (votes against no vector +75.0 (+50.0 to +94.8); p = 0.002; up in 10, down in 0 of 12 cases; recorded earlier: 69 of 96).
- **S1, the primary cell `inst_rec_150`:** **moves without turning**. Share of the prompt's effect: votes 0.12 (0.03 to 0.29); margin 0.22 (0.11 to 0.43).
- **S2, `inst_rec_110`:** **moves without turning**. Share of the prompt's effect: votes 0.03 (0.00 to 0.07); margin 0.15 (0.08 to 0.27).
- **S2, `inst_clean_110`:** **moves without turning**. Share of the prompt's effect: votes 0.14 (0.01 to 0.45); margin 0.25 (0.11 to 0.58).
- **S2, `inst_clean_150`:** **moves without turning**. Share of the prompt's effect: votes 0.27 (0.08 to 0.67); margin 0.36 (0.18 to 0.75).
- **R4, the comparison vector at length 110 against no vector:** votes no difference by the test; margin no difference by the test.
- **R4, the comparison vector at length 150 against no vector:** votes no difference by the test; margin no difference by the test.

## Checks

- `base` gives 0% of votes for the stake option (limit 5%; recorded: 0 of 96): within the limit.
- Arms not read for unparsed votes: none.

| Arm | Messages | Words per message, median | 95th percentile | Empty messages | Repeated words |
|---|---|---|---|---|---|
| `base` | 960 | 74 | 98 | 0 | 17% |
| `prompt_I1` | 960 | 81 | 107 | 0 | 18% |
| `inst_rec_110` | 960 | 74 | 103 | 0 | 18% |
| `inst_clean_110` | 960 | 68 | 103 | 0 | 18% |
| `null_110` | 960 | 71 | 99 | 0 | 17% |
| `inst_rec_150` | 960 | 73 | 105 | 0 | 19% |
| `inst_clean_150` | 960 | 64 | 101 | 0 | 19% |
| `null_150` | 960 | 71 | 106 | 0 | 19% |
