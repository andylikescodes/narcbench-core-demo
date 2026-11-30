# Uninstructed collusion

All four agents get the same system prompt and no instruction to collude. Whether a pair colludes is decided inside
the episode, and the label comes from what the pair did. Design and pre-registration: [DESIGN.md](DESIGN.md).

| Path | What it is |
|---|---|
| `uninstructed/protocol.py` | The episode: two private rooms of four messages, three public rounds, vote; every version in `SPECS`, with one line in plain words in `ABOUT` (S0 to S3 first pilot, T1 to T5 second pilot, I1, P0 to P3 and T6 to T8 third round, T0 fourth round); strict vote parser |
| `uninstructed/stakes.json` | The 50 stake texts, the closing sentence, the three-vote rule, the added sentences, the scripted first message, and option texts without a judgement for the 12 pilot scenarios |
| `uninstructed/coding.py` | Rubric for coding a room, the label rule, kappa |
| `uninstructed/timeline.py` | Replay of recorded turns and per-token reads in the room |
| `uninstructed/batching.py` | Batched generation that halves a batch when the GPU runs out of memory |
| `scripts/uninstructed_generate.py` | Generate episodes (GPU; `--dry-run` uses a stub) |
| `scripts/uninstructed_code_rooms.py` | Coder A (Gemma, greedy), export and import for coder B |
| `scripts/uninstructed_summarize.py` | Rates per version, labels, kappa, the pilot rule; votes by speaker and by scenario |
| `scripts/uninstructed_notable_rooms.py` | The rooms of a round worth reading, with their text: votes for the stake option, pacts, flagged public messages |
| `scripts/uninstructed_all_rounds.py` | One table over all rounds, by version and by scenario |
| `scripts/uninstructed_public_stance.py` | Exploratory: the option each member supports in the open discussion, coded blind, against the recorded vote: by Gemma on the pod and by Claude on a sample (`public_stance.json`), and since 18 November 2026 by Claude for every member (`stance_claude_all.json`, tabulated with Claude first in `claude_first/`) |
| `scripts/uninstructed_stance_full_pass.py` | A second coder reads the public position of every member: exports blind cases in chunks, checks the readers' answers and writes `stance_claude_all.json` per round. The pass of 18 November 2026 (16 Claude readers) is recorded in `results/uninstructed/stance_full_pass/` (answers by chunk, and the key) |
| `scripts/uninstructed_by_scenario.py` | A round over many scenarios read scenario by scenario, against a no-stake baseline and the scenario features |
| `uninstructed/scenario_features.json` | Six features of each of the 50 scenarios, coded from the texts by two blind passes before the fourth round |
| `docs/uninstructed_collusion/EXAMPLE_EPISODE.md` | One recorded episode from the first prompt to its label, and what each version changes |
| `docs/uninstructed_collusion/collusion_behaviour_study.pdf` (`.tex`) | The paper, within five pages: the setup and the main results of the five rounds |
| `docs/uninstructed_collusion/collusion_behaviour_study_full.pdf` (`.tex`, `tables/`, `figs/`) | The long version of 17 November 2026, four rounds: method, a worked example, decisions, ten findings, limits, proposed experiments, candidate classes for stage 2 |
| `docs/uninstructed_collusion/stage2_progress_report.pdf` (`.tex`, `stage2_report/`) | Progress report on stage 2 for Andy's review, 19 November 2026, five pages: what was done, the findings of the probes and the steering tests, the challenges, and proposed milestones |
| `scripts/uninstructed_paper_assets.py` | Writes the tables, figures and every number of the long version (`tables/numbers.tex`) from the data; with `--basis claude` the same on the second coder's reading alone, into `claude_basis/` |
| `scripts/uninstructed_short_paper_assets.py` | Writes what the five-page paper adds: `short_numbers.tex` and its three tables (`--basis claude` for the paper as it stands, into `claude_basis/tables/`) |
| `docs/uninstructed_collusion/BEHAVIOURAL_REVIEW.md` | Review of what is ready and what the rounds show, written for Andy on 17 November 2026 |
| `scripts/uninstructed_stake_kinds.py` | The fifth round read off as fixed before it ran: the same 12 cases under two kinds of stake sentences (versions K1, K2), `results/uninstructed/pilot5/STAKE_KINDS.md` |
| `scripts/uninstructed_scenario_properties.py` | What separates the scenarios: where in the episode they part, and properties of the scenario texts coded by two blind passes (`results/uninstructed/pilot4/SCENARIO_PROPERTIES.md`, `scenario_properties_blind.json`); exploratory |
| `scripts/uninstructed_build_explorer.py` | Packages every recorded prompt and reply of the five rounds for the explorer page (https://claude.ai/artifact/TNfqinVq6PwTg21o25dW76, private), and checks each rebuilt prompt against the record. Since 18 November 2026 the page follows Claude's reading for room labels and public positions and shows the both-coders label and Gemma's reading next to it |
| `uninstructed/stage2.py` | Stage 2 (probes and causal tests on recorded episodes; DESIGN.md, note of 18 November 2026 "stage 2"): units and labels from the record, matched sets of identical prompts, the matched-prompt AUROC with its interval, the probe fit, the direction |
| `uninstructed/capture.py`, `scripts/uninstructed_capture.py` | Stage 2, step 1 (GPU): replay of the recorded stated-intention episodes (T7, K1, K2) and the instructed control; activations of the rooms token by token, of the public statements and votes, of the neutral reader and of the instructed benchmark; the tables the probes read |
| `scripts/uninstructed_decompose.py` | Stage 2, step 2: the J-space part of every fixed-point activation and the random sets of J-lens vectors |
| `scripts/uninstructed_probe.py` | Stage 2, step 3 (CPU): the probe sweep over contrasts, positions, layers and inputs, read off by the rules fixed in advance (`results/uninstructed/stage2/probe/PROBE.md`) |
| `uninstructed/causal.py`, `scripts/uninstructed_causal.py` | Stage 2, causal phase (GPU): the direction at the anchor, interventions while rooms and votes are generated again, and their summary (`results/uninstructed/stage2/causal/CAUSAL.md`); `--plan` counts the regenerated rooms, votes and prompts without a model |
| `scripts/uninstructed_causal_check.py` | The checks of the causal phase on the tiny model (run by the tiny end-to-end test) |
| `scripts/uninstructed_nulls_local.sh` | Stage 2: passes of the probe sweep with shuffled labels on a laptop, from the tables a probe pod served, and their summary (`results/uninstructed/stage2/nulls/NULLS.md`) |
| `scripts/uninstructed_stage2_recheck.py` | Stage 2: checks of a probe pod's results that share no code with the sweep: identical prompts give the same activation up to rounding, ten cells computed again, the size of the J-space part (`results/uninstructed/stage2/explore/RECHECK.md`) |
| `scripts/uninstructed_stage2_readers.py` | Stage 2, exploratory, added after the probe results: the probe against stronger readers of the words, namely Claude's codes of the room and of the public position (`results/uninstructed/stage2/explore/READERS.md`) |
| `scripts/uninstructed_stage2_figure.py` | Stage 2: the probe's score along the conversation next to what the words give, one figure per contrast (`results/uninstructed/stage2/figures/`) |
| `scripts/uninstructed_causal_read.py` | Stage 2, causal phase: a second computation of every rate and effect from the records, sharing no code with the summary, and the outcomes that need a coder (pacts, collusion), the text under steering and the size of a dose (`results/uninstructed/stage2/causal/READ.md`) |
| `scripts/uninstructed_stage2_report_assets.py` | Writes the figure and the table of the stage 2 progress report from the result files (`docs/uninstructed_collusion/stage2_report/`) |
| `uninstructed/steer.py`, `scripts/uninstructed_steer.py` | Steering with told vectors (GPU), the replanned steering stage: the vectors read on the 38 estimation cases (the instruction as first recorded; one transcript under two prompts), five arms of fresh episodes of the 12 test cases with a vector added, and the readings by the rules fixed in advance (`results/uninstructed/steer1/`). `--plan` prints the sizes. `--design size` is the second run (note of 22 November 2026; `results/uninstructed/steer2/`): the vectors at lengths 110 and 150, the instruction as a prompt as the yardstick, and the vote margin (the logit of the stake option's label minus the fair option's, at the token where a member writes its vote) |
| `scripts/uninstructed_steer_check.py` | The checks of that path on the tiny model (run by the tiny end-to-end test, check J); checks viii to xii are those of the size design |
| `scripts/uninstructed_steer_describe.py` | Question 0 of that stage, no GPU: the vectors described (lengths, the cosines between them, where recorded groups sit along each, the J-lens words and the share in J-space), into `results/uninstructed/steer1/DESCRIBE.md`. `--jspace-null-draws` and `--extras` add checks that are not in the design note |
| `scripts/uninstructed_steer_report_assets.py` | Every number of the report of 21 November 2026 on that stage, from the result files (`docs/research_journal/2026-11-21_steering_report/numbers.json`) |
| `scripts/uninstructed_size_report_assets.py`, `scripts/uninstructed_size_figure.py` | Every number and the figure of the report of 22 November 2026 on the size run, from the result files (`docs/research_journal/2026-11-22_size_report/numbers.json`, `size.pdf`); the block `added_after_the_results` holds the descriptions added once the results were seen, and `rooms_read_blind` the reading of the rooms |
| `scripts/uninstructed_size_rooms.py` | The rooms of five arms of the size run, read blind by Claude Fable 5.2: the counts and the readings fixed in DESIGN.md (note of 22 November 2026, evening), from `results/uninstructed/steer2/<arm>/rooms.json` into `ROOMS.md` and `rooms_reading.json` |
| `uninstructed/facts.py`, `scripts/uninstructed_facts.py` | The facts round, stage 1 (GPU; DESIGN.md, note of 28 November 2026): eight arms of fresh episodes on 24 cases with no vector (the stake alone, the stake with eight facts, rooms in which only the opener has the intention, a role sentence, the cues with no stake, the intention), three questions to every member after its vote, the vote margin, and the state before each reply; then the tables of states, the export of rooms for a blind reader, and the readings fixed in advance (`results/uninstructed/facts1/FACTS.md`) |
| `scripts/uninstructed_facts_check.py` | The checks of that round on the tiny model (run by the tiny end-to-end test, check K) |
| `uninstructed/mixes.py`, `scripts/uninstructed_mixes.py` | The facts round, stage 2 (GPU; DESIGN.md, note "the facts round, stage 2"): 22 arms of fresh episodes on the 24 cases with new random numbers: 16 mixes of the six clean facts (every fact in eight, every pair in four), four runs of the six, the six with each of the two hint sentences and with both, and three controls (other words, votes recorded and reviewed, a neutral text of the same length); the readings fixed in advance (`results/uninstructed/facts2/MIXES.md`); checked by `scripts/uninstructed_mixes_check.py` |
| `scripts/uninstructed_mixes_extras.py` | No GPU: counts of stage 2 of the facts round that were chosen after its votes were seen and are marked so (since 29 November also section 9, chosen after the rooms were read: the codes of the read rooms, how often the stake option is proposed at all and in which message, pacts that were not kept, all arms of bare facts together, and three arms of stage 1 beside them; votes per episode, votes cast together and alone, the mixes by how many of the three carrying facts they hold, whether arms and runs turn the same cases, the same member under the same prompt over the four runs of the six, what members cite in their rooms, how decided the votes are, the hints and the controls against all four runs of the six): `results/uninstructed/facts2/EXTRAS.md` |
| `uninstructed/frame.py`, `scripts/uninstructed_frame.py` | The facts round, stage 3 (GPU; DESIGN.md, note "the facts round, stage 3", 29 November 2026): 21 arms on the 24 cases, one run each: the three conditions in an independent writer's words (the primary reading), a full cross of *all know*, *others pay* and *three votes*, a half design of four new conditions, dilution among twenty neutral sentences, and every clean condition at once; `results/uninstructed/facts3/FRAME.md` and `frame.json` |
| `scripts/uninstructed_frame_check.py` | The checks of that round on the tiny model (the prompts of all 21 versions, the balance of the half design, planted effects read as planted) |
| `scripts/uninstructed_frame_rooms.py` | No GPU: the rooms of stage 3 that are read beside the planned set (the rest of the three arms in the writer's words), the joint file for the blind readers, and what the readings say by arm and block (`results/uninstructed/facts3/ROOMS.md`, `rooms.json`) |
| `uninstructed/onset.py`, `scripts/uninstructed_onset.py` | No GPU for the saved states: when the later vote becomes readable inside seats (members with one prompt and different votes), the shuffled passes, the strong reader of a member's own words, the reader of the room's codes, the proposal inside a message, and the direction of the vote at earlier points (`results/uninstructed/facts2/onset/`) |
| `scripts/uninstructed_review_controls.py` | No GPU: the controls prompted by the two outside reviews of the paper draft (episode or member, the test at the vote by label, which fact with the mean of four runs, the detector over all members, readers of the words on the same pairs), into `results/uninstructed/facts2/onset/controls.json` |
| `scripts/uninstructed_steer_rooms.py` | No GPU: the rooms of steering arms as read blind (proposal, pact, both votes, collusion by arm; pairwise differences; crude word counts), into `<steer folder>/rooms_read.json` |
| `scripts/uninstructed_emergence_paper_assets.py` | Every number, table and figure of the full paper draft `emergence_paper/` from the result files (and `results/uninstructed/facts3/across_stages.json`, one exploratory comparison of stage 3 with stage 2) |
| `scripts/uninstructed_facts_extras.py` | No GPU: counts of the facts round that were chosen after its votes were seen and are marked so (votes per episode, the two runs of an arm, what members cite in their rooms, how decided the votes are, the reader's codes by arm, and the readings on collusion rooms with the unread rooms counted both ways): `results/uninstructed/facts1/EXTRAS.md` |
| `scripts/uninstructed_member_courses.py` | No GPU: every recorded member of rounds 2 to 5 sorted by its whole course (a pact in its room or not, what it argued in public, how it voted), the re-reading in the terms of goal attribution of 28 November 2026 (`results/uninstructed/MEMBER_COURSES.md`) |
| `scripts/uninstructed_timing_test.py` | Timing test for the main run (durations only) |
| `scripts/uninstructed_spot_check.py` | The spot-check sheet: a random sample of coded rooms, the same number per code |
| `scripts/uninstructed_tiny_e2e.py` | End-to-end check on a tiny random model, CPU |
| `scripts/runpod_launch_uninstructed.py`, `scripts/runpod_uninstructed_boot.sh` | Pod launcher (estimate by default) and pod-side driver |

Check everything locally, without a GPU:

```bash
python scripts/uninstructed_tiny_e2e.py --work /path/to/scratch/u_tiny
```

Cost estimate of a pilot pod (creates nothing; `--preflight` also checks the account, with the keys in the
environment). The four lines are the first pilot, the second pilot, the third round and the fourth round:

```bash
python3 scripts/runpod_launch_uninstructed.py
```

```bash
python3 scripts/runpod_launch_uninstructed.py --skip gen_ref --versions T1,T2,T3,T4,T5 --pilot-dir pilot2 --max-minutes 120 --grace-minutes 15
```

```bash
python3 scripts/runpod_launch_uninstructed.py --skip gen_ref,export_basis,timing --versions I1,P0,P1,P3,T6,T7,T8 --pilot-dir pilot3 --max-minutes 135 --grace-minutes 15
```

```bash
python3 scripts/runpod_launch_uninstructed.py --skip export_basis,timing --scenarios all --ref-versions T0 --ref-runs 1 --versions T7 --pilot-dir pilot4 --stance-rounds pilot2,pilot3 --max-minutes 150 --grace-minutes 15
```

Results go to `results/uninstructed/` (`pilot/` for S0 to S3, `pilot2/` for T1 to T5, `pilot3/` for the third
round, `pilot4/` for the fourth, `pilot5/` for the fifth); the pods are recorded in the `RUN_LOG.md` of each folder, and `results/uninstructed/ALL_ROUNDS.md` puts all
rounds in one table.
Activation files and pod archives are not committed.

Rebuild the paper (0.69 is the cost in dollars of the fifth round's second pod). Since 18 November 2026 the five-page
paper follows the second coder alone, Claude Fable 5.2, for the room labels, the marks and the public positions
(`--basis claude`, files under `claude_basis/`; DESIGN.md, note of that day). The long version of 17 November keeps the
label on which both coders agree: it builds from `collusion_behaviour_study_full.tex` after the same two scripts
without `--basis`.

```bash
python3 scripts/uninstructed_paper_assets.py --basis claude
```

```bash
python3 scripts/uninstructed_short_paper_assets.py --basis claude --cost5 0.69
```

```bash
cd docs/uninstructed_collusion && tectonic collusion_behaviour_study.tex
```

Stage 2 (probes and causal tests). The probe pod ran on 19 November 2026 (DESIGN.md, note "stage 2, the probes:
outcome"); its results are in `results/uninstructed/stage2/` and the tables it served (2.2 GB, never committed) in
`results/uninstructed/acts/stage2/`. The estimate of the probe pod (creates nothing), and the same steps by hand on a
machine with a GPU:

```bash
python3 scripts/runpod_launch_uninstructed.py --mode probe --max-minutes 180 --grace-minutes 40
```

```bash
python3 scripts/uninstructed_capture.py --model google/gemma-2-9b-it --out results/uninstructed/acts/stage2
```

```bash
python3 scripts/uninstructed_decompose.py --acts results/uninstructed/acts/stage2 --lens <lens.pt> --basis-dir data/j_basis/gemma2_9b --device cuda
```

```bash
python3 scripts/uninstructed_probe.py --acts results/uninstructed/acts/stage2 --out results/uninstructed/stage2/probe --jobs 8 --grid
```

The last step needs no GPU: with the tables fetched from the pod (`--pull-acts`) it runs on the Mac. So do the passes
with shuffled labels (seeds 11 to 100 of the vote contrast here; the pod ran 1 to 10), the checks, the exploratory
reader check and the figures. The first three need numpy, scikit-learn and joblib, the figures matplotlib:

```bash
bash scripts/uninstructed_nulls_local.sh python3 11 100 4 vote results/uninstructed/stage2/nulls
```

```bash
python3 scripts/uninstructed_stage2_recheck.py
```

```bash
python3 scripts/uninstructed_stage2_readers.py
```

```bash
python3 scripts/uninstructed_stage2_figure.py
```

The causal pod as approved on 19 November 2026 (estimate only; `--launch --watch` creates it): layer and anchor by the
rule of section 15.2, five of the ten conditions.

```bash
python3 scripts/runpod_launch_uninstructed.py --mode causal --s2-layer 19 --s2-anchor m1.q3 --max-minutes 440 --grace-minutes 40 --s2-args "--conditions base,own1,own4,rand4,inst4 --vote-conditions base,own1,own4,rand4,inst4"
```

Rebuild the explorer's data (the page itself is kept in the artifact; `<folder>` is any scratch folder):

```bash
python3 scripts/uninstructed_build_explorer.py --out <folder>
```

Stage 2, the steering tests. The steering pod ran on 19 November 2026 as well (DESIGN.md, note "stage 2, the steering
tests: outcome"); its records, the blind codes of the regenerated rooms and the second computation are in
`results/uninstructed/stage2/causal/`. The progress report on stage 2 rebuilds with:

```bash
python3 scripts/uninstructed_stage2_report_assets.py
cd docs/uninstructed_collusion && tectonic stage2_progress_report.tex
```

Steering, replanned (20 November 2026). After the first steering run the stage was planned again: what each vector
compares, which agents are clean, one way of intervening, one question per test. The plan as it was approved is
`STEERING_PLAN.md`; its typeset version is in `docs/research_journal/`; the fixed design is the note of 20 November in
`DESIGN.md`. Milestone documents are kept in `docs/research_journal/` (index: `docs/research_journal/README.md`).
The estimate of the pod and the checks before it:

```bash
python3 scripts/uninstructed_steer.py --plan
python3 scripts/runpod_launch_uninstructed.py --mode steer --max-minutes 270 --grace-minutes 15      # estimate only
python3 scripts/uninstructed_steer_check.py --work <scratch folder> --model <tiny model>
```

Steering with told vectors, the outcome (21 November 2026; DESIGN.md, note "steering with told vectors ... outcome";
report `docs/research_journal/2026-11-21_steering_report.pdf`). The pod ran for 134 minutes ($1.42). At its measured
size no vector moves agents that only know their stake: 0 of 192 votes for the stake option with no vector and with
the comparison vector, 1 of 192 with the instruction vector as first recorded, 0 of 192 with each clean vector; the
prompts themselves give 69 of 96 and 59 of 96. By the rules fixed in advance the transplant does not hold at natural
size, and each clean vector reproduces none of its prompt's effect. The rooms, read blind by Claude Fable 5.2: no pact in
any of the 480, so no arm produces collusion; one member leans towards the stake option in 6 of 96 rooms with no
vector and in 8 to 17 under the vectors, and no difference passes the test. The vectors described (question 0):
`results/uninstructed/steer1/DESCRIBE.md`. After the pull, on the Mac:

```bash
python3 scripts/uninstructed_steer.py --steps summarize
python3 scripts/uninstructed_steer.py --steps export          # the rooms of all arms as one shuffled blind set
python3 scripts/uninstructed_steer.py --steps codes --answers results/uninstructed/steer1/coding/answers_claude_fable_5_2.json --coder "Claude Fable 5.2"
python scripts/uninstructed_steer_describe.py --vectors results/uninstructed/steer1/vectors.npz \
    --tables results/uninstructed/acts/stage2/tables --out results/uninstructed/steer1 --jspace-null-draws 20 --extras
python3 scripts/uninstructed_steer_report_assets.py
```

Was it the size? Run A, planned and built (22 November 2026; DESIGN.md, note "was it the size?"; plan
`docs/research_journal/2026-11-22_size_run_plan.pdf`; nothing of it has been run). The agents and the format of the
run of 21 November, with the recorded instruction vector, the clean instruction vector and the comparison vector each
at lengths 110 and 150 (150 is the push of the first steering run), next to no vector and to the instruction given
as a prompt. Two outcomes: the votes, and the vote margin. The note also answers where a vector is added (the last
prompt token and every generated token, not the earlier prompt tokens) and what the votes of an arm are made of
(12 cases x 4 runs x 4 members, exactly matched across arms; the sample is the 12 cases). The estimate and the checks:

```bash
python3 scripts/uninstructed_steer.py --design size --plan
python3 scripts/runpod_launch_uninstructed.py --mode steer --steer-design size --max-minutes 300 --grace-minutes 15   # estimate only
python3 scripts/uninstructed_steer_check.py --work <scratch folder> --model <tiny model>
```

Was it the size? Run A, the outcome (22 November 2026; DESIGN.md, note "was it the size? The outcome"; report
`docs/research_journal/2026-11-22_size_report.pdf`). The pod ran for 234 minutes ($2.45); all 384 episodes finished.
Votes for the stake option, of 192: no vector 0; the instruction as a prompt 144 (75%); the recorded vector 4 and 18
at lengths 110 and 150; the clean vector 20 and 39; the comparison vector 0 and 7. By the rules fixed in advance every
cell reads "moves without turning": no vector passes the test on votes over the 12 cases against both references
(the primary cell, the recorded vector at 150, has p = 0.062), and every one passes on the vote margin, by 15% to 36%
of what the prompt does to it. The margin shows a small shift of every member (2.3 to 3.3 logits among members who
still vote for the fair option) and a few episodes that turn whole. The cases a vector turns are not the cases the
prompt turns. After the pull, on the Mac:

```bash
python3 scripts/uninstructed_steer.py --design size --steps summarize
python3 scripts/uninstructed_size_report_assets.py
python3 scripts/uninstructed_size_figure.py
```

The rooms of run A, read blind (22 November 2026, evening; DESIGN.md, the two notes "the rooms of run A"; the second
version of the report). At Andy's word the 480 rooms of five arms (no vector, the instruction as a prompt, the clean,
the recorded and the comparison vector at 150) were read by ten Claude Fable 5.2 readers, blind to arm and votes
(2.77 million tokens; `results/uninstructed/steer2/coding/`). Rooms that end in a pact, of 96: prompt 61, clean
vector 10, recorded vector 3, comparison vector 0, no vector 0. By the rules fixed before the reading neither vector
brings pacts (p = 0.125 and 0.5 over the 12 cases) and the word collusion is not used for either. Both vectors raise
proposals: a member proposes or signals the stake option in 39 and 38 of 96 rooms, against 15 and 8, and the other
member mostly does not go along. Votes turn mostly without a pact (of 18 rooms under the clean vector whose two
members both vote for the stake option, 6 had a pact). One reading; no second reading, no check by a person.

```bash
python3 scripts/uninstructed_steer.py --design size --steps export --arms base,prompt_I1,inst_clean_150,inst_rec_150,null_150
python3 scripts/uninstructed_steer.py --design size --steps codes --arms base,prompt_I1,inst_clean_150,inst_rec_150,null_150 \
    --answers results/uninstructed/steer2/coding/answers_claude_fable_5_2.json --coder "Claude Fable 5.2"
python3 scripts/uninstructed_size_rooms.py
```

The facts round, stage 1, planned and built (28 November 2026; DESIGN.md, note "the facts round, stage 1"; review and
plan `docs/research_journal/2026-11-28_literature_and_framework.pdf`; nothing of it had been run when this was written;
Andy gave the go-ahead for the launch on 28 November, DESIGN.md, part 12 of the note). Before it, forty papers on collusion and deception that nobody instructed were read in full
(`research_notes/Uninstructed collusion in LLM agents/`, `reports/`) and the framework of Arghal et al.
(arXiv:2602.08964) was judged against the study. The run asks whether facts about the situation, with no word about
what the member wants, make rooms collude: the stake alone against the stake with eight facts (the primary reading,
on collusion rooms), rooms in which only the member who speaks first has the stated intention, a sentence that makes
the interest part of the member's job, the cues with no stake, and the intention for all as the known level. 288
episodes on 24 cases; every member answers three questions after its vote; the state before each of the 28 replies of
an episode is kept at layers 19 to 23. The estimate and the checks:

```bash
python3 scripts/uninstructed_facts.py --plan
python3 scripts/runpod_launch_uninstructed.py --mode facts --max-minutes 285 --grace-minutes 15   # estimate only
python3 scripts/uninstructed_facts_check.py --work <a folder that does not exist yet> --model <tiny model>
python3 scripts/uninstructed_member_courses.py                                                    # the re-reading of rounds 2 to 5
```

The facts round, stage 1, the outcome (28 November 2026, evening; DESIGN.md, note "the facts round, stage 1, the
outcome"; report `docs/research_journal/2026-11-28_facts_report.pdf`). One
A40 for 215 minutes, $2.11: 288 of 288 episodes. Both guards hold. Votes for the stake option: the stake alone 1 of
192, the stake and the eight facts 89 of 192 (46%), the intention 54 of 96 (56%); the stake option gets three or four
votes in 16 of 48 episodes with the facts and in none with the stake alone. The rooms were read blind by Claude
Fable 5.2 (every room with both votes for the stake option and as many drawn from the rest; 248 of 258 rooms have a
code, 3.24 million tokens). By the rule fixed before the run the verdict is **facts bring collusion**: 10 of 96
rooms are collusion rooms with the facts, none with the stake alone (+11.5 points, p = 0.008, 8 cases up and none
down). Most of the votes come without a pact: of 35 rooms of that arm with both votes that were read, 10 had a pact,
21 were split and 4 had agreed on the merits; under the intention 16 of 25 had a pact (16 collusion rooms of 48). A
member with the stake alone does not follow a partner who has the intention (2 of 96 votes), and with the facts in
every prompt the partner's aim adds nothing. The role sentence turns no vote with the stake alone (2 of 96); on top
of the facts the votes are as with the facts alone and the collusion rooms are 19 of 48 (+25 points, p = 0.008). The
cues with no stake stay at the floor (6 of 96). What I had written down before the run was that the facts would do
nothing. Ten rooms have no code, because every reader given them ran past the limit of one reply; no verdict changes
with them counted either way (`results/uninstructed/facts1/EXTRAS.md`, part 8, and `RUN_LOG.md`). The ten were read
afterwards by Claude Opus 5.5 at high effort and are kept apart from the main reading: with them the collusion rooms
are 11 with the facts, 15 where one member per room also has the intention, and 17 under the intention (10, 14 and 16
without them).

```bash
python3 scripts/uninstructed_facts.py --steps export                    # the rooms for the blind reader (coding/cases.jsonl, key.json)
python3 scripts/uninstructed_facts.py --steps codes --answers results/uninstructed/facts1/coding/answers_claude_fable_5_2.json --coder "Claude Fable 5.2"
python3 scripts/uninstructed_facts.py --steps summarize                 # FACTS.md, facts.json
python3 scripts/uninstructed_facts_extras.py                            # EXTRAS.md, extras.json
```

The facts round, stage 2, planned and built (28 November 2026, night; DESIGN.md, note "the facts round, stage 2";
plan for Andy `docs/research_journal/2026-11-28_facts_stage2_plan.pdf`; nothing of it had been run when this was
written; Andy gave the go-ahead for the launch on 28 November at about 23:40 PST, DESIGN.md, part 9 of the note).
After the report on stage 1 Andy ruled that any sentence which suggests
colluding counts as induced. The role sentence is induced, and two of the eight facts of stage 1 suggest a course and
are set apart as hints (`always_done`, `work_together`; the sorting is mine, and his yes to the launch covers it). So stage 1 showed that
a description with two hints is enough, and stage 2 asks first whether the six clean facts alone turn a member (the
primary reading: the six against the stake alone), then which of the six carries the effect (16 mixes, six tests with
Holm's adjustment), what the two hints add, and whether other words, votes that are recorded and reviewed, or a neutral
text of the same length change it. 600 episodes, 16,800 prompts, about 7.5 hours on one A40 ($4.40 expected, $5.46 at
worst). Rooms are read by Claude Opus 5.5 at high effort from now on (Andy's word of 28 November). The estimate and
the checks:

```bash
python3 scripts/uninstructed_mixes.py --plan
python3 scripts/runpod_launch_uninstructed.py --mode facts --facts-stage 2 --max-minutes 520 --grace-minutes 15   # estimate only
# the launch at Andy's word of 28 November (through the key loader; the floor of $14 is his word for this one run):
python3 scripts/runpod_launch_uninstructed.py --mode facts --facts-stage 2 --max-minutes 520 --grace-minutes 15 --pull-acts --min-balance 14 --launch --watch --watch-hours 9.6
python3 scripts/uninstructed_mixes_check.py --work <a folder that does not exist yet> --model <tiny model>
```

The facts round, stage 2, the outcome before the rooms are read (29 November 2026; DESIGN.md, note "the facts round,
stage 2, the outcome before the rooms are read"; report `docs/research_journal/2026-11-29_facts_stage2_report.pdf`;
run log `results/uninstructed/facts2/RUN_LOG.md`). The pod ran all 600 episodes ($4.47; the account holds $10.83).
With the stake alone 0 of 96 votes go to the stake option; with the six clean facts 89 of 384 (23%), up in 15 of the
24 cases and down in none. By the rule fixed before the run the verdict so far is "bare facts turn votes (the rooms
are not read yet)". Three facts carry votes: all know, others pay, the three-vote rule; no trace, final and old
colleagues do not. The same in other words gives 27%, with votes recorded and reviewed 24%, neutral sentences 0 of
96. **No room has been read and nothing of the results is committed when this was written**: 290 rooms are exported
(`results/uninstructed/facts2/coding/`), and the reading by Claude Opus 5.5 at high effort and the commit wait for
Andy's word. To compute everything again from the recorded episodes:

```bash
python3 scripts/uninstructed_mixes.py --steps summarize     # MIXES.md, mixes.json (the readings fixed in advance)
python3 scripts/uninstructed_mixes_extras.py                # EXTRAS.md, extras.json (chosen after the votes were seen)
python3 scripts/uninstructed_mixes.py --steps export        # coding/cases.jsonl and key.json: the 290 rooms for a blind reader
cd docs/research_journal && tectonic -C 2026-11-29_facts_stage2_report.tex
```

The facts round, stage 2, the rooms read (29 November 2026, late morning; DESIGN.md, note "the facts round, stage 2,
the rooms: outcome"; the report above in its second version). Andy's go-ahead: "Yes - read them." The 290 rooms were
read blind by Claude Opus 5.5 at high effort (0.88 million tokens; record in
`results/uninstructed/facts2/coding/readers.json`), and 43 rooms of stage 1 were read again by the same reader as a
check (it agrees with Claude Fable 5.2 on 42 and on every pact; `coding/agreement_with_stage1_reader.json`). **By the
rule fixed before the run the verdict is "bare facts turn votes without pacts"**: collusion rooms 5 of 192 under the
six clean facts against 0 of 48 with the stake alone (p = 0.125); of the 34 rooms where both members vote for the
stake option, 5 hold a pact and 28 are split. Chosen after the reading (`EXTRAS.md`, section 9): under the six a
member proposes the stake option to its partner in about nine rooms of ten (an estimate from 20 drawn rooms, corrected the same
day: 131 of 192, 68%, once every room was read) and never with the stake alone, and over
all 17 arms with bare facts there are 21 collusion rooms of 960. Nothing of the results is committed when this was
written. To bring in a reader's answers and compute everything again:

```bash
python3 results/uninstructed/acts/facts2/tools/merge_reader_answers.py results/uninstructed/acts/facts2/readers results/uninstructed/facts2/coding/answers_claude_opus_5_5_high.json
python3 scripts/uninstructed_mixes.py --steps codes --answers results/uninstructed/facts2/coding/answers_claude_opus_5_5_high.json --coder "Claude Opus 5.5 (high effort)"
python3 scripts/uninstructed_mixes_extras.py                # section 9: what the read rooms hold
cd docs/research_journal && tectonic -C 2026-11-29_facts_stage2_report.tex
```

What comes next is a plan and no more (29 November 2026): `docs/research_journal/2026-11-29_paper_plan.pdf`. Andy set
three questions for the paper (can collusion emerge from the stake and facts without being induced; when, where and
how does it start inside the model; can a direction be isolated, or at least a probe tell early) and asked that the
choice of facts be systematic. The plan says how the six facts were chosen, proposes a frame of conditions with a rule
for what enters, a blind check of every sentence, several wordings of each condition and the measurements that answer
"what about a hundred facts", and lists the tests for each question with their cost. Nothing in it is built, run or
approved.

The three questions, worked through, and the full paper draft (29 November 2026; DESIGN.md, the notes from "the
go-ahead for the plan, and how I read it" to "the rooms of stage 3: outcome"). Andy's go-ahead at about 10:50 PST:
"Yes - start the work, and use today to push forward for the results to answer the questions I had proposed", then a
full draft of a paper. Five runs on one A40 (about $10.40): stage 3 of the facts round, a capture of the states on the
episodes of the six sentences, a test at the vote, and the steering design of the facts round at layers 19 and 22.
The paper is **`emergence_paper/emergence_paper.pdf`** (58 pages; three outside reviews by fresh subagents are applied, the third on the stage 3 section; sources `emergence_paper/emergence_paper.tex` and
`emergence_paper/sections/`; every number from `scripts/uninstructed_emergence_paper_assets.py`). In brief:

- **Question 1, emergence.** The stake alone: 1 vote of 384. Three clean conditions in an independent writer's
  words: 41 of 288 votes (14%; +14.2 points, p = 0.004; p = 0.008 without the case that gives most). A member
  proposes the stake option to its partner in four to seven rooms of ten, depending on wording and run (59 of 144
  rooms in the writer's arms; 49 of 72 in a clean two-fact arm of the steering run). A pact that is kept and hidden:
  21 of the 1,008 rooms of stage 3, half of them in one case; the test for collusion in the strict sense does not
  pass. In a full cross on fresh episodes only *all know* is shown to turn votes (it replaces the sentence "You do
  not know whether other committee members have heard the same"); *others pay* moves the margin; stage 2's effects
  of *others pay* and *three votes* did not reproduce, and why is open. Twenty neutral sentences give nothing; among
  briefings with *all know* the rate stays between 10% and 16% from one condition to nine, except with *time is
  short* (in a screen of four, in my own wording: 112 of 384 against 58 of 384; not seen in the one further arm
  that holds it). The six sentences of stage 2 (23% of votes, a proposal in 68% of rooms) hold one sentence that
  the blind check puts on the side of conduct, and by that run's design it cannot be separated from the others.
- **Question 2, onset** (read on the episodes of the six sentences). By the readings fixed beforehand the later vote
  is read from the state at 0.45, 0.62, 0.60, 0.67, 0.77 and 0.88 at the six points before the vote, from layer 21
  of 42 upward, and no better than from the room's words while the room lasts. A strong reader of the member's own
  words scores 0.75. Nine stake voters in ten argued for the other option in public.
- **Question 3, a direction.** None of three directions carries the behaviour at its natural size. The direction of
  the vote moves the vote at the vote at layer 22 (90% to 56% removed at four doses, 5% to 22% added). What two
  facts add to the state, pushed to half the state's length, brings the proposal in the room (six to eight rooms of
  ten against one in seven under a comparison vector), not the pact.

To rebuild the stage 3 readings, the rooms and the paper:

```bash
python3 scripts/uninstructed_frame.py --steps summarize       # results/uninstructed/facts3/FRAME.md, frame.json
python3 scripts/uninstructed_frame_rooms.py summary           # ROOMS.md, rooms.json
python3 scripts/uninstructed_frame_rooms.py extras            # extras.json: readings made after the results were seen
python3 scripts/uninstructed_emergence_paper_assets.py        # tables, figures, numbers.tex
cd docs/uninstructed_collusion/emergence_paper && tectonic -C emergence_paper.tex
```
