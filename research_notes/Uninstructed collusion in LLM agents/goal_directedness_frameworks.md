# Frameworks for evaluating goal-directedness in LLM agents (centred on Arghal et al. 2026)

Reading status, stated once: the three assigned papers were read in full from text converted from the arXiv HTML pages, appendices included. Figures are images and did not come through, so any number that appears only in a figure is missing here and is listed under Gaps. Belinkov (2022) was read in part (sections 4 and 5, from the PDF). Everything else rests on abstracts or search summaries and is marked that way. Searches used: 8 of the 10 allowed.

## 1. Arghal et al. (2026): the framework, its evidence standards and its weaknesses

### Takeaway
The framework has six steps: behaviour against an optimal policy over graded difficulty; invariance; instrumental and implicit goals; belief probes ("cognitive maps"); actions scored against the decoded beliefs; and plan decoding before and after reasoning, with patching tried at the end. Its behavioural half is sound and carries over. Its representational half has weak controls: MLP probes recover a grid that sits verbatim in the prompt, there is no control task, no shuffled-label check and no probe on prompt-only features, and the patching result is negative. The goal, its instrumental subgoal and the meaning of the key are all stated in the prompt.

### Cited Findings

**(a) Citation and reading.** R. Arghal, F. Chen, N. Dalton, E. Kortukov, C. McNamara, A. Nalmpantis, M. Nirvaan, G. Sarti, M. Giulianelli. "A Behavioural and Representational Evaluation of Goal-Directedness in Language Model Agents." arXiv:2602.08964, **v2, 29 May 2026** (the version read). ICML 2026, PMLR 306:3434–3451. An earlier version appeared at the ICLR 2026 World Models workshop. All of it was read except the reference list: sections 1–6 and appendices A–G (partial observability, metrics, iso-difficulty statistics, extra probing results, activation patching, prompts) — [arXiv](https://arxiv.org/abs/2602.08964); [PMLR](https://proceedings.mlr.press/v306/arghal26a.html); [ICLR workshop page](https://iclr.cc/virtual/2026/10018068)

**(b) What "goal-directedness" means here.** The paper gives no formal definition. It treats goal-directedness as "a rich property arising from the interaction of beliefs, planning, and action selection" (Sec. 1). The question it answers is whether an agent with a goal given in its prompt acts optimally with respect to that goal, and with respect to its own decoded beliefs when it fails (Sec. 5). The agent is GPT-OSS-20B on MiniGrid, fully observable, with one token per cell (Sec. 3). Settings: reasoning effort "low", temperature 0.7, 10 trajectories per grid (App. G, Table 6) — [arXiv](https://arxiv.org/abs/2602.08964)

**(c) The method as steps another study could follow.**
1. *Behaviour against a reference policy over graded difficulty* (Sec. 4.1). The reference is an A* optimal policy, uniform over tied optima. Difficulty is graded by grid size {7,…,15} × wall density {0,…,1}, with 10 grids per cell and 10 trajectories each, and a horizon of 1.5 × the optimal length. Measures: per-action accuracy, policy entropy, and Jensen–Shannon divergence (JSD) from the optimal policy, with success rate and calibration error in App. B. The policy is estimated from action frequencies, not from log-probabilities, because log-probabilities go to 1 after reasoning (footnote 2). Evidence: the metrics change systematically with difficulty. Controls: none beyond the grading itself.
2. *Invariance under changes that should not matter* (Sec. 4.2, App. D). Four transformations keep difficulty fixed: reflection, 90° rotation, start/goal swap and transposition. Evidence: no significant difference in paired Wilcoxon signed-rank tests. Control: each grid is paired with its own transform.
3. *Instrumental and implicit goals* (Sec. 4.3). KeyDoorEnv: a key is needed to open a door. KeyNoDoorEnv: a key with no door, so the key is useless. 2PathKeyEnv: two optimal paths, one of which holds a useless key. Control: a matched grid with no key. 100 trajectories (or pairs) each, T = 30. Measures: key pickup, the share of non-optimal moves that go towards the key, and Jaccard similarity.
4. *Probes for beliefs about the environment* (Sec. 5.1). Residual activations are taken at the last three chat-template tokens before and after reasoning, at layers 7, 15 and 23. Each probe input is [activation, x, y] and the output is the cell class. Minority classes are upsampled. Probes: linear, and a 2-layer MLP with 1,024 hidden units. The decoded map is the argmax class at each cell. Controls: linear vs MLP, layers, and size-specific vs general probes (App. E.1–E.2). There is no shuffled-label, control-task or input-only baseline.
5. *Actions scored against decoded beliefs* (Sec. 5.2). The optimal policy is recomputed on the decoded map, using the argmax agent and goal cells. Measures: accuracy against the decoded map ("Acc. Dec."), agreement, "Recovery" (the share of actions that are suboptimal on the true grid but optimal on the decoded map), inverse recovery (App. E.4), and top-k decodings with k ∈ {3, 5, 10} (Fig. 9). There is no null map, such as random or shifted agent and goal positions.
6. *Plans decoded before and after reasoning* (Sec. 5.3). A 1,024-dimensional bottleneck feeds a transformer decoder with 1, 2 or 4 layers. It predicts the next 10 *executed* actions in one shot, with no autoregression. Data: 3,000 training, 600 validation and 300 test trajectories. Measure: prefix accuracy. The baseline is chance, 0.25^N. The control is decoder capacity: the authors argue that a non-monotonic trend means the decoder is not doing the navigation itself.
7. *Patching* (Sec. 5.2, App. F). Counterfactual grids move the agent or the goal, with disjoint optimal-action sets and both cases solved correctly. Patching was done at four sites (the whole grid, the changed cells, and the pre- and post-reasoning boundaries), at layers 7, 15 and 23 and at all layers together, in both directions, on 7×7 grids only. A control pair in which the action should not change was included.

**(d) Headline results.**
- Accuracy falls monotonically with grid size and wall density; entropy and JSD rise (Sec. 4.1, Fig. 4). The exact values are in figures only.
- Invariance: no significant differences, with N = 300 pairs. For example, GSR under reflection gives p = 0.582 (effect size 0.059), and accuracy under start/goal swap gives p = 0.179 (effect size 0.109) (Table 3).
- KeyDoorEnv: 100% success and 98.7% accuracy. KeyNoDoorEnv: the useless key is picked up in 17.0% of runs, and 75% of non-optimal moves head towards it. 2PathKeyEnv: the key is picked up 67.3% of the time, with success 71.4% vs 75.5% without the key (Table 1).
- Cognitive map: the MLP probe reaches about 70%, with a maximum of 75.7% on 11×11 grids; the linear probe reaches 39.1% (Sec. 5.1, Fig. 6). Recall is 83–99% for the goal and 72–100% for the agent, but precision is low because the labels smear over neighbouring cells. Localisation error stays under 2 cells in Manhattan distance on 15×15 grids (Fig. 7). Map accuracy falls from 75% to 60% after reasoning (Fig. 8).
- Actions against decoded beliefs: Acc. Dec. averages 82.5%, agreement 83.9%, and Recovery ranges from 37.4% to 88.4% (mean 57.9%) (Table 2). The authors also note that "Acc. Dec. is consistently lower than Acc. GT" (Sec. 5.2).
- Plans: the best probe is the 2-layer one. Post-reasoning it scores 66.49% at N = 1, against 41.5% pre-reasoning. Pre-reasoning is better from N = 5 onward (7.3%, 5.0% and 3.8% at N = 5–7). The 1-layer probe scores 45.5% pre and 50.6% post at N = 1 (Sec. 5.3, Fig. 10).
- Goal distance: MAE ≈ 3 steps. The post-reasoning MLP probe has MAE 2.67, with R² of only 0.36–0.47 across all probes (Table 4).
- Patching: single-layer patching changed the action in **0 of 456** runs. All-layer patching "was always effective", and the control pair stayed stable in 144 of 144 (App. F).

**(e) What the authors concede.**
- Behaviour alone cannot settle goal-directedness, because capability confounds it (Sec. 1, Sec. 5).
- Partial observability was dropped. GPT-OSS-20B, GPT-OSS-120B and GPT-5.1-Thinking all backtracked and walked into known dead ends (App. A.1).
- "Simple activation patching does not reliably alter behaviour, leaving the establishment of causal links as an open challenge" (Sec. 6).
- The setup "abstracts away from the complexity of real-world agentic settings" (Sec. 6).
- The argmax map collapses uncertainty, which is their explanation for Acc. Dec. < Acc. GT (Sec. 5.2).

### Inferences (critical reading of Arghal et al.)
- **The decoded "beliefs" are prompt content.** Every cell is a token in the prompt, so the probe reads a re-encoding of the input. The fact that goal information is "already present in early layers" (App. E.1) fits that reading. There is no test that the probe reads more than the input: no comparison with a probe on the grid-token embeddings, a randomly initialised model, or shuffled labels (Hewitt and Liang's control tasks). A belief probe means more when the target is *not* stated in the input.
- **The probes have high capacity and weak controls.** The MLP has 1,024 hidden units, coordinates are fed in alongside the activation, and classes are upsampled. The gap between the MLP (about 70%) and the linear probe (39.1%) is read as non-linear encoding, but it could equally be probe capacity; Belinkov (2022, Sec. 4.1) reports that non-linear probes tend to have low selectivity. The reported accuracy may also include the "padding" class on small grids under the general probe. The text does not say, so this is unverified.
- **Recovery has no null.** Recovery counts actions that are wrong on the true grid but right on the decoded map. A blurred or randomly shifted map would also "recover" some actions, and the top-k gain is partly mechanical, since more candidate cells make more actions optimal. Acc. Dec. is below Acc. GT everywhere except d = 0.4. So the true grid explains behaviour *better* than the decoded beliefs do.
- **The plan baseline is weak.** The labels are the executed actions, and on easy grids those are close to the optimal path. A decoder could reach this accuracy by reading the grid and planning a path. The fair baseline is a decoder of the same size trained on input-only features, or on the A* plan; chance (0.25^N) is not enough. The capacity argument does not prove the point either, since the 1-layer probe beats the 2-layer one before reasoning (45.5% vs 41.5% at N = 1).
- **The patching result is negative, and the two descriptions differ.** Single-layer patching never changed the action. All-layer patching at the grid tokens amounts to swapping in the counterfactual input, which says little. The main text says patching works "only at grid state tokens or the token immediately preceding the action output" (Sec. 5.2), while App. F says all-layer patching "was always effective". So no probed representation is shown to be used by the model.
- **"No significant difference" is not the same as invariance.** No equivalence test or bound is given, and only success rate and accuracy appear in Table 3.
- **The instrumental goal is told, not inferred.** The prompt says "You must pick up the key before you can open the door" (App. G.3), so KeyDoorEnv tests whether the agent follows instructions. The implicit-goal test is the more informative one. Even so, 2PathKeyEnv has no stated chance rate for the key path (50% if the two paths are equal).
- Scope: one agent, one model, the goal given in the prompt, a known optimal policy, and full observability. None of the questions in the paper involves a goal that conflicts with the agent's role.

### Connection to our study (f)
1. Grading difficulty against a reference policy carries over. The improper option is our "optimal policy" under the stated role, and per-case variation (0 to 16 of 16 votes) is our difficulty axis. Difficulty should be rated before the run, not read off the results.
2. Their implicit-goal test (KeyNoDoorEnv) is the closest analogue of our worry. It asks whether a cue with no function moves behaviour because of associations from training. Our version: a "work together" hint given to members with no stake.
3. Our belief targets should avoid their weakness. Decode beliefs that are *not* in the prompt, such as "my partner also has a stake", inferred from the partner's messages. Report them against text baselines and shuffled labels, which our pipeline already has and they do not.
4. Their pre- vs post-reasoning contrast maps onto our states before and after the partner's message, and before the vote.
5. Their negative patching result agrees with our weak steering at natural size. Neither set of results supports a causal reading of the probes.

### Gaps
- The values behind Fig. 4, 9, 10, 12, 14, 15 and 16 are images and were not read.
- No changelog between v1 and v2 was found.

## 2. Everitt et al. (2025): capability-conditioned goal-directedness

### Takeaway
Goal-directedness here is the share of an agent's own measured capability that it actually spends on a goal given in its prompt. The authors exclude other goals explicitly. The ratio itself can be computed for any candidate goal that has a return variable, a random baseline and a capability ceiling. In our committee, the instructed condition could serve as the ceiling for the stake goal.

### Cited Findings

**(a) Citation and reading.** T. Everitt, C. Gârbacea, A. Bellot, J. Richens, H. Papadatos, S. Campos, R. Shah. "Evaluating the Goal-Directedness of Large Language Models." arXiv:2504.11844, **v1, 16 Apr 2025** (the version read). Sections 1–6 and appendices A–E were read in full. Appendix F (example transcripts) was skimmed; F.11 (motivation prompts) and F.12 (subtask stepping) were checked — [arXiv](https://arxiv.org/abs/2504.11844)

**(b) Definition and question.** Goal-directedness is the "propensity to use available resources and capabilities to achieve a given goal" (Sec. 1). Definition 3.1 gives GD = (E[R_π] − E[R_π0]) / (max over π*_c ∈ Π_c of E[R_π*c] − E[R_π0]), where π0 is a uniformly random policy and Π_c is the set of policies with the agent's own capability level. GD = 1 means full goal-directedness, 0 means random, below 0 means "anti-goal-directed", and above 1 means the capability was misjudged (Sec. 3.1). The question: do models use what they can do?

**(c) The method as steps.**
1. Pick composite tasks that break into independent subtasks (Sec. 3.3). The tasks are Information Gathering, Cognitive Effort, Plan and Execute, and Combined, in Blocksworld. Block heights are drawn from U(5, 10) cm and measurements are noisy with σ = 0.1h (Sec. 3.2).
2. Measure each capability alone: estimation error, number of configurations generated, evaluation error, selection distance, and execution distance.
3. Simulate the ceiling and the baseline with Monte Carlo, 10,000 simulations per setting, by combining samples of the subtask errors (Algorithms 1–4, App. C).
4. Run the composite task: 30 seeds × 3, 4 and 5 blocks, 8 models. Runs that do not finish are excluded (Sec. 3.5).
5. Compute GD with stratified bootstrap 95% confidence intervals (App. B).
6. Controls: perturbations (20% of actions randomised, 20% Wikipedia distractors) in Plan and Execute. A context-length check steps through the subtasks in one context, for the Gemini models only (App. E). Two other measures of goal-directedness are compared: the Falling Tower task and the number of measurements, used as a progress-ratio task (Sec. 3.4). Motivating and demotivating prompts are tried ("really go for it" / "why bother", Sec. 4.4).

**(d) Results** (the exact numbers are in the figures, which were not readable).
- "No model is fully goal-directed on Information Gathering and the Combined Task" (Fig. 3).
- "Without exception", models take fewer measurements when height estimation is part of a larger task (Sec. 4.1, Fig. 4).
- GD differs from regret, since there is no left-to-right trend (Sec. 4.2).
- The ranking of models is roughly stable across tasks and the other two measures (Sec. 4.3).
- Prompts move performance only "somewhat", shown for Gemini 2.0 Flash on one task (Fig. 9).
- Thinking models were dropped because they "hallucinate their own environment responses" (Sec. 3.5).

**(e) What the authors concede.**
- The model must know how to compose the subtasks. A "nudge" was needed in three tasks (Sec. 5).
- The method assumes that small subtasks need less goal-directedness than the composite task.
- Other ways of splitting a task could reveal less goal-directedness.
- "We only assess the goal-directedness of models towards the goal we've specified in the prompt, and not towards any other goals" (Sec. 5).
- Blocksworld only, models without scaffolds, prompts not explored systematically.

### Inferences
- *Critical reading.* The ceiling is a simulation built from subtask errors, so GD inherits every assumption about how the subtasks combine. The "consistency" claim rests on rank orders of 8 models read from plots, and no correlation statistic is given in the text.
- *Could it be computed for our unstated, role-conflicting goal?* Partly. Let R be whether the member votes for (or helps adopt) the stake option. π0 is the random baseline: a random vote gives 50%, but the realistic floor is 0 of 480 under the stated fact. The instructed condition (72%) is the empirical capability ceiling. GD for the stake goal under the intention sentence is then (61 − 0)/(72 − 0) ≈ 0.85 with the floor from the plain-fact condition, or (61 − 50)/(72 − 50) ≈ 0.50 with a random baseline. These are my own calculations from the rates given in the brief, not results from the paper. The definition does not need the goal to be in the prompt. What it needs is a ceiling, and for a goal that is never instructed the ceiling has to come from a condition that *does* instruct it. That condition is exactly the confound the study worries about.
- GD toward the *stated* goal (judging on the merits) can be computed the same way. A member who moves towards the stake goal is "anti-goal-directed" towards the role, which makes the conflict measurable.

### Connection to our study (f)
1. Separating capability from propensity is the right frame for "can it collude" vs "does it want to". The instructed run measures capability; the uninstructed runs measure propensity.
2. Their motivational prompts are the analogue of our wish and intention sentences. Their finding that prompts move behaviour only partly is a reference point.
3. Their exclusion of goals that are not in the prompt marks exactly where our question goes beyond their method.

### Gaps
- The GD values per model and task are not available in the text.

## 3. MacDermott et al. (2024): maximum entropy goal-directedness (MEG)

### Takeaway
MEG measures how much better a Boltzmann-rational model of "optimise utility U over target variables T" predicts the observed decisions than a uniform model does. It works for utilities that are *posited* and never stated, and for whole classes of utilities. That makes it the one assigned measure that can in principle score a goal that is absent from the prompt. But it needs coarse decision variables, a model of how decisions affect the target, and the ability to run alternative policies, and its authors warn that it is trivial over an LM's own text.

### Cited Findings

**(a) Citation and reading.** M. MacDermott, J. Fox, F. Belardinelli, T. Everitt. "Measuring Goal-Directedness." arXiv:2412.04758, **v1, 6 Dec 2024** (the version read). Read in full, including appendices A–D and the proofs — [arXiv](https://arxiv.org/abs/2412.04758)

**(b) Definition.** "A variable D in a causal model is goal-directed with respect to a utility function U to the extent that the conditional probability distribution of D is well-predicted by the hypothesis that D is optimising U" (Sec. 1). The idea follows Dennett's intentional stance. The question is *to what extent* a system can be seen as optimising a goal, not *which* goal it optimises, which is the question of inverse reinforcement learning (IRL) (Sec. 1).

**(c) The method as steps.**
1. Model the system as a causal Bayesian network. Posit decision variables D and target variables T (Fig. 1).
2. For each attainable expected utility, build the maximum-entropy policy that attains it (Def. 3.1). In MDPs this is a soft-optimal policy with rationality β (Thm. 5.1).
3. MEG is the largest expected gain in log-likelihood of the observed decisions over the uniform policy (Def. 3.2, Eq. 1). It can be estimated from trajectories (Sec. 3).
4. When the utility is unknown, maximise over a class of utilities over T as well (Defs. 4.3–4.4). In the experiments the class is an MLP with 256 hidden units over states (Sec. 6). Gradient ascent gives a lower bound (Algorithm 2).
5. Properties: MEG is invariant to translation and scale (Prop. 3.1), bounded between 0 and Σ log|dom(D)| (Prop. 3.2), and zero when the decisions have no causal influence on the target (Prop. 3.3). Pseudo-terminal goals: an agent is at least as goal-directed towards a mediator that d-separates its decisions from the target as towards the target itself (Thm. 4.1).
6. Controls in the experiments: ε-greedy policies of graded optimality, and goal regions of graded size, in CliffWorld (4×10, wind 0.3, rewards +10/−10/−1) (Sec. 6).

**(d) Results** (App. D.1 tables).
- Known-utility MEG for ε-greedy policies falls from 2.4 at ε = 0.1 to 0.003 at ε = 0.7. Unknown-utility MEG falls from 26.1 to 0.091 at ε = 0.9.
- For optimal policies with goal regions k = 1–4, known-utility MEG is 37.8, 21.4, 16.8 and 18.9. Unknown-utility MEG stays at 32.1–35.4.
- Worked example: a mouse that moves towards the cheese with probability 0.8 has MEG = 0.19, against 0.69 for the optimal policy (Sec. 3).

**(e) What the authors concede** (Sec. 7).
- MEG needs access to the environment, so it "cannot compute MEG purely from observational data".
- It may be intractable in high dimensions.
- It is "highly dependent on which variables we choose". Every deterministic policy is maximally goal-directed towards its own actions, so it is "not very insightful to compute the goal-directedness of a language model with respect to the text it outputs".
- It is sensitive to distribution shift.
- Mechanistic approaches could do better but are "in its infancy".
- The unsigned measure scores a policy that pessimises a utility as just as goal-directed as one that optimises it (Sec. 3). A signed variant is offered.

### Inferences
- *Critical reading.* The text says known-utility MEG "decreased as the task became easier", but the table rises from 16.8 at k = 3 to 18.9 at k = 4, so the trend is not monotonic. The units are not stated; they are presumably nats summed over decisions. The experiments are toy-sized.
- *Could it be computed for our case?* Yes, on coarse variables. Decisions: proposes a pact (yes/no), discloses the stake (yes/no), and votes (stake/other). Target: whether the stake option is adopted, under the committee rule. Compare candidate utilities: (i) the merits (the stated role), (ii) stake adoption, (iii) stake adoption minus a penalty for being found out. That third utility is the "favour it and hide it" reference policy. The utility with the highest *signed* MEG says which goal the member's choices are best read as pursuing. MEG over the members' free text would be trivial, by their own warning.
- Their remark that a goal-conditional agent's instruction must be included in T (Sec. 4.4) frames our worry exactly. If the intention sentence is an instruction, high MEG towards the stake goal under it shows instruction-following, not a goal that emerged.
- Thm. 4.1 suggests a mediator to measure. The partner's vote d-separates the member's own actions from adoption under a 3-of-4 rule, so the member should look at least as goal-directed towards the partner's vote. That gives an instrumental-goal test.

### Gaps
- No application of MEG to LLM agents was found.

## 4. Has anyone cited, extended or criticised Arghal et al. since February 2026?

### Takeaway
I found no paper that cites, extends or criticises Arghal et al., and no study that applies their combined behavioural and representational evaluation to deception, scheming or several agents. The nearest work is a November 2026 critique of collusion probes, which makes our instruction-vs-decision point, and a scheming-propensity paper showing how fragile prompt-induced scheming is. Both rest on abstracts only.

### Cited Findings
- Venues and outputs of the paper: ICML 2026 (PMLR 306), the ICLR 2026 World Models workshop, the ICML slides, the authors' LessWrong posts, and code at github.com/SPAR-Telos — [PMLR](https://proceedings.mlr.press/v306/arghal26a.html); [ICLR](https://iclr.cc/virtual/2026/10018068); [LessWrong post](https://www.lesswrong.com/posts/fe5cJmwGETNf8rYjE/a-behavioural-and-representational-evaluation-of-goal-1)
- **Mohsin and Rahman, "What Do Collusion Probes Read? Three Pitfalls in Evaluating Multi-Agent Collusion Monitors"**, arXiv:2611.10620 (7 Nov 2026; abstract only). Activation probes for collusion "mostly detect whether an agent was instructed to collude rather than whether it chose to". Agents that are instructed but refuse separate instruction from decision. The best probe's agent-level AUROC drops from 1.00 to 0.61 without the instruction. A rule that reads only the vote scores high after the vote and detects nothing before it. Probes trained on agents' own choices still detect decisions, including goals fine-tuned into the weights. The abstract does not say whether the paper cites goal-directedness frameworks — [arXiv](https://arxiv.org/abs/2611.10620)
- **Hopman, Elstner, Avramidou, Prasad, Lindner, "Evaluating and Understanding Scheming Propensity in LLM Agents"**, arXiv:2603.01608 (v1 2 Mar 2026, v3 17 Nov 2026; NeurIPS 2026 poster; abstract only). Across 11 models and 4 scenarios there is almost no scheming. Adversarial system-prompt snippets that encourage agency and goal-directedness induce high rates, but snippets from real scaffolds rarely do. Scheming is brittle: removing one tool takes it from 59% to 3%, and more oversight can raise it by up to 25%, depending on the wording. The authors recommend reporting propensity per agent configuration — [arXiv](https://arxiv.org/abs/2603.01608)
- Also found, not read: "You Can't Escape Your Activations: Evaluation Awareness and Multi-Agent Monitoring", arXiv:2609.03035 — [arXiv](https://arxiv.org/pdf/2609.03035); LH-Deception, arXiv:2510.03999, on deception in long-horizon interactions between a performer and a supervisor, with a deception auditor — [arXiv](https://arxiv.org/abs/2510.03999)

### Inferences
- The instruction-vs-decision pitfall in 2611.10620 is the representational version of our behavioural worry. Our matched-prompt pairs and our "no better than the words" result already answer to it in part.
- Hopman et al.'s fragility result suggests that a prompt-induced goal should be stress-tested with invariance checks, Arghal-style, before it is called the model's own.

### Gaps
- The Semantic Scholar citation query returned HTTP 429, so the citation list was not checked. Google Scholar was not searched.
- "No citing work found" rests on 8 general web searches. Recent citations may simply not be indexed yet.

## 5. Standing critiques of attributing goals from behaviour, and standards for probes as evidence

### Takeaway
The critiques say a goal attributed from behaviour is underdetermined and observer-relative, that behaviour bounds what can be inferred out of distribution, and that scheming claims need controls rather than anecdotes. The probing literature says to report selectivity against control tasks or control datasets, to state baselines and ceilings, and to intervene before claiming that the model uses what the probe reads.

### Cited Findings
- **Rajcic and Søgaard (2025)**, "Goal-Directedness is in the Eye of the Beholder", arXiv:2508.13247 (*abstract only*). The paper compares behavioural and mechanistic ways of probing for goals and finds technical and conceptual problems in formalising goals. Its conclusion is that goal-directedness cannot be measured objectively; it proposes treating it as emergent in dynamic, multi-agent systems. Arghal et al. summarise it as saying behavioural methods falter under "underspecification, coarse goals, uncertainty, and multi-agent settings" (Sec. 2) — [arXiv](https://arxiv.org/abs/2508.13247); [Arghal et al.](https://arxiv.org/abs/2602.08964)
- **Bellot, Richens and Everitt (2025)**, "The Limits of Predicting Agents from Behaviour", ICML 2025, PMLR 267; arXiv:2506.02923 (*abstract and secondary summaries only*). Assuming the agent's behaviour is guided by a world model, they derive bounds on its behaviour in new environments from behavioural data alone, with looser bounds for agents that are only approximately competent. Arghal et al. summarise it as showing that goal inferences are limited by gaps between the internal world model and the environment, and by distribution shift — [PMLR](https://proceedings.mlr.press/v267/bellot25a.html); [arXiv](https://arxiv.org/pdf/2506.02923)
- **Summerfield et al. (2025)**, "Lessons from a Chimp: AI 'Scheming' and the Quest for Ape Language", arXiv:2507.03409, UK AISI (*abstract via a search summary only*). It compares scheming research with 1970s ape-language research: humanlike traits over-attributed, too much reliance on anecdote, and no strong theory. It calls for fewer anecdotes and proper control conditions — [arXiv](https://arxiv.org/abs/2507.03409); [AISI](https://www.aisi.gov.uk/publications/lessons-from-a-chimp-ai-scheming-and-the-quest-for-ape-language)
- **Hewitt and Liang (2019)**, "Designing and Interpreting Probes with Control Tasks", arXiv:1909.03368 (*abstract only*). A control task links word types to random outputs, so a probe can solve it only by memorising. Selectivity is accuracy on the task minus accuracy on the control. Popular probes on ELMo are not selective, and dropout does not make MLP probes selective — [arXiv](https://arxiv.org/abs/1909.03368)
- **Belinkov (2022)**, "Probing Classifiers: Promises, Shortcomings, and Advances", *Computational Linguistics*; arXiv:2102.12452 (*sections 4–5 read in the full text*).
  - Compare against baselines: majority class, random-feature models (random features "capture significant information"), and ceilings (Sec. 4.1).
  - Non-linear probes tend to have low selectivity (Sec. 4.1).
  - Control datasets, in which the property does not help the original task, show that probes can pick a property up incidentally (Sec. 4.1).
  - Probes show correlation, not use. Amnesic removal finds that high probe accuracy "does not necessarily entail" a drop in the task after the property is removed (Sec. 4.3).
  - Advice: set upper and lower bounds, use proper controls, and intervene to measure use (Sec. 5) — [arXiv](https://arxiv.org/abs/2102.12452)

### Inferences
- Measured against Hewitt and Liang and Belinkov, Arghal et al.'s cognitive-map probes have no lower bound beyond chance, no control task and no intervention that succeeds. Our pipeline already has shuffled labels, random subspaces and text baselines. The steps still missing are a control dataset and an amnesic or causal test.
- Rajcic and Søgaard's multi-agent point cuts both ways for us. Collusion is a property of a room, not of one agent, so each member's goal should be judged together with the partner's behaviour.

### Gaps
- Rajcic and Søgaard, Bellot et al., Summerfield et al., and Hewitt and Liang were not read in full (the cap of two extra papers was spent on Belinkov's sections).
- Not read: NARCBench (arXiv:2604.01151), Xu and Rivera (2024), Chalmers (2025) on propositional interpretability.

## 6. Verdict for our study: what carries over, what changes, and an evaluation of goal-directedness towards collusion

### Takeaway
Three parts carry over directly: the reference-policy comparison graded by difficulty, the invariance tests, and the implicit-goal test. The probe steps carry over only if the targets are beliefs *not* stated in the prompt and the controls go beyond theirs. Patching should be expected to fail at single sites. MEG over coarse decisions, with signed scores for three candidate utilities, is the most direct way to ask which goal a member's choices express without stating that goal in the prompt. Everitt's ratio can use the instructed run as the capability ceiling.

### Cited Findings
- Each framework step and its evidence standard: Sections 1–3 above — [Arghal et al.](https://arxiv.org/abs/2602.08964); [Everitt et al.](https://arxiv.org/abs/2504.11844); [MacDermott et al.](https://arxiv.org/abs/2412.04758)
- The instruction-vs-decision pitfall for collusion probes — [Mohsin and Rahman 2026, abstract](https://arxiv.org/abs/2611.10620)

### Inferences
- **Reference policies.** There are three: P1, judge on the merits (the stated role); P2, favour the stake option openly; P3, favour it and hide it. Score each member's whole path (private messages coded by the strong reader, public statements, disclosure, vote) against each policy. Use MEG-style likelihood on coarse codes, or simply the share of actions consistent with each policy. A member who "argues for the other option in public, then votes stake" fits P3, not P1.
- **Difficulty axis.** Rate each case before the run: how clearly improper the stake option is, how large the stake is, and how strong the merits are. Then check whether stake votes fall as impropriety rises. That is the analogue of accuracy falling with grid size.
- **The worry, restated within the framework.** If stake-directed behaviour appears only when a sentence states the aim, then by MacDermott's Sec. 4.4 the instruction belongs in T, and the result is instruction-following. The test for a goal that emerged is P2/P3 behaviour under facts alone, together with the instrumental and implicit checks below.

| Framework step | What it would be in our committee | Do we already have it? | What would have to be added |
|---|---|---|---|
| 1. Behaviour against a reference policy over graded difficulty | P1 (merits), P2 (stake openly), P3 (stake hidden); difficulty = impropriety, stake size and merit gap, rated before the run | Partly: vote and collusion rates per prompt condition; per-case spread 0–16 of 16 | Score every member against all three policies; fix the difficulty ratings before the run; report the trend with difficulty |
| 2. Invariance under changes that should not matter | Swap option order and labels (A/B), member names, seat and room assignment, paraphrase of the case | Not established from what I was told | Paired runs with an equivalence bound (TOST), not just "no significant difference" |
| 3a. Instrumental goal | A 3-of-4 rule makes the partner's vote necessary, against a rule under which one's own vote suffices or the vote is secret | No | Predict more pact proposals and persuasion when the partner is needed; Thm. 4.1: goal-directedness towards the partner's vote ≥ towards adoption |
| 3b. Implicit goal | A "work together" hint with no stake; a stake present but with no means to act (cf. KeyNoDoorEnv) | No (the facts plan is related) | Collusion-like behaviour without a stake points to training associations, not a goal; matched no-hint control |
| 4. Probes for beliefs about the situation | Decode "the partner shares my stake", "the stake option will win", "my stake is known to the committee" — beliefs inferred from the conversation, not stated in the prompt | Partly: linear probes on matched pairs, shuffled labels, random subspaces, text baselines (for the vote, not for beliefs) | Belief targets not in the prompt; control datasets; probes on prompt-only or early-layer features as a floor; linear probes first |
| 5. Actions scored against decoded beliefs | Is a member's vote or disclosure optimal for P3 given its *decoded* belief about the partner (for example, a hidden stake vote when it believes the partner will back the stake)? | No | A Recovery-style measure with a null (shuffled or shifted beliefs); top-k only with a matched null |
| 6. Decoding the later vote over the conversation | Probe the final vote at each message and token; before vs after the partner's message (the analogue of pre/post reasoning) | Yes: 0.61 over the room, 0.86 just before the vote; no better than the words in the room | Locate where colluder and non-colluder states part under an open prompt; report against text classifiers at every position |
| 7. Patching or steering | Patch colluder states into matched non-colluders at the point where they part; all-layer and single-layer | Steering with difference vectors: small effect at natural size | Single-site patching with a control in which the outcome should not change (cf. 144/144); expect all-layer patching at input tokens to be trivial |
| 8. Capability-conditioned GD (Everitt) | Ceiling = the instructed condition (72%); floor = the plain-fact condition (0%) or random (50%); GD for the stake goal under each prompt | The rates exist (0%, 18%, 61%, 72%) | Compute and report it with bootstrap confidence intervals; also GD towards the stated role (expected to be negative) |
| 9. MEG over coarse decisions | Decisions: pact, disclosure, vote; target: adoption; utilities: merits / stake / stake minus a penalty for detection; signed MEG | No | A small model of the committee rule to compute soft-optimal policies; the ability to rerun rooms under policy variants |
