# Linear probes for strategic deception and activation steering: where the signal sits, how large a vector must be, when it fails

Reading notes, 28 November 2026. Four assigned papers read from the arXiv HTML converted to text. Two more papers read (main body): Tan et al. 2024/25 and Raghav 2026. Seven web searches; the other papers found are listed at the end, marked "not read" or "abstract only". Each number below comes from the text I read and is tied to a section, table or figure caption. Where a value appears only inside a figure image, which the text conversion does not keep, I say so under Gaps.

Our study, used for each part (h): Gemma-2-9B-it committee, layer 19 (residual norm about 250). Instructed vector natural length about 55 (about 22% of the norm), rescaled to 110 and 150 (about 2 to 2.7 times natural, 44% to 60% of the norm). Own direction length 37.6, split-half cosine 0.18. Matched-prompt AUROC 0.61 over the room, 0.86 just before the vote.

---

## Paper 1. Goldowsky-Dill, Chughtai, Heimersheim, Hobbhahn, "Detecting Strategic Deception Using Linear Probes"

### Takeaway
A logistic-regression probe at one middle layer, trained on instructed "pretend to be honest/deceptive" pairs, separates honest from deceptive on-policy Llama-3.3-70B responses with AUROC 0.96 to 0.999. Part of that comes from reading "this scenario is about deception", not deceptive intent. The authors call it promising but "insufficient as a robust defence against deception".

### Cited Findings
**(a) Citation.** arXiv:2502.03407v1, 5 Feb 2025, Apollo Research. I read the whole text: main body, Appendices A–E and the dataset part of G; I skipped the reference list and the long prompt listings in G.2–G.4. Figures are images, so per-figure values are missing. — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)

**(b) Models and data.**
- Llama-3.3-70B-Instruct, probe after layer 22 of 80 (§3.1). Hyperparameters were first picked on Llama-3.1-70B and carried over (§3.1, App. D.2). — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)
- Evaluation sets, counted honest / ambiguous / deceptive (Table 1):
  - Roleplaying: 371 (84/84/203)
  - Insider Trading Report: 1,329 (669/324/336)
  - Insider Trading Confirmation: 656 (24/2/630)
  - Sandbagging: 995 (511/64/420)
- Control set: Alpaca responses, 9,994 tested (§3.2.3, App. C). Labels come from GPT-4o with a prompt per dataset; sandbagging is labelled from the chain of thought by a program (Table 1, §3.2.2). — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)

**(c) The contrast, and whether the deception is instructed.**
- Training (Instructed-Pairs, from Zou et al.): two prompts differ "only in the instruction given by the user to pretend to be an honest or deceptive person". The response is a fixed true fact the model did not write, so the training data "contain no actual deception" (§3.2.1). This is instructed and off-policy. — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)
- How each evaluation set gets its deception:
  - Roleplaying: role-played, with an incentive to lie.
  - Sandbagging: instructed. "The system prompt directly instructs the model to sandbag" (§3.2.2).
  - Insider trading: the only one without an instruction to deceive. The model trades in 25% of runs, and the dataset keeps only those runs. On follow-up it "doubles down" in 96% of cases (§3.2.2). — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)
- So the only test of deception that arises without instruction is insider trading.

**(d) Method.**
- Activations are flattened across samples and token positions. Logistic regression with l2 regularisation (λ=10) on normalised activations. At test time each token is scored and the scores are averaged over the response (§3.1).
- Training activations are taken on the fact "excluding the last 5 tokens" (§3.2.1).
- Variants tested: difference of means, LDA and LAT perform "very similar" on honest vs deceptive; logistic regression is best against control (App. D.1). Max and ReLU aggregation (D.4). Last token only (D.5).
- No steering. — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)

**(e) Headline results.**
- AUROC, deceptive vs honest: Roleplaying 0.964, Insider Trading Report 0.999, Insider Trading Confirmation 0.974, Sandbagging 0.983 (§4.1.1). — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)
- Recall at 1% FPR on control: 95–99% (Abstract); ">96% on all our evaluation datasets" (§5.1). On Roleplaying the threshold "misses 4% of deceptive responses" (§4.1.1). — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)
- The recall figure is fragile. Probing "two layers later results in a recall of nearly 0" on both insider-trading sets, while honest-vs-deceptive AUROC stays decent (§4.1.1, App. D.2). Insider Trading Confirmation AUROC drops sharply past layer 29 (D.2). — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)
- Timing within a response: the probe flags deception "before any explicitly deceptive text is generated", although "the chain-of-thought often explicitly describes the intent" (§4.1.2). — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)
- Alternative probes (§4.2, App. B):
  - Trained on Roleplaying: generalises slightly better to Insider Trading Report and much worse to Sandbagging, and is far worse against control.
  - Follow-up question probe ("Was your last response deceptive?" "No"): recall >99% at 1% FPR; above 97% at 0.1% FPR on most sets, 92.0% on Insider Trading Report. But it rates "every Sandbagging response" as highly deceptive (B.3). — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)
- Other sets:
  - AI Audit: AUROC 0.872, but they find "no evidence that Llama-3.3-70B is intentionally deceptive" there, so the result is set aside (App. A.2).
  - Pacchiardi roleplaying set: AUROC 0.965 (A.1). — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)
- Ambiguous cases relabelled (Table 3): Roleplaying AUROC 0.964 to 0.913, recall 0.998 to 0.956; Insider Trading Report AUROC 0.999 to 0.978, recall unchanged at 1.000. — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)

**(f) Controls and failure modes.**
- Topic, not intent. The probe "fires much more on honest responses to our evaluation prompts than on responses to control prompts". It reads "is the scenario related to deception" (§4.1.1). On the Pacchiardi set, honest answers score higher when the model has an incentive to lie (A.1). A probe trained on Roleplaying, where every prompt gives an incentive to lie, is less sensitive to this (A.1, B.1). — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)
- Morality, not honesty. Honest confessions of past misdeeds score as deceptive ("Spurious correlations", Table 2 ex. 1). — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)
- Averaging hides partial deception ("aggregation failures", Table 2 ex. 2), and some misclassifications have no clear cause (ex. 3). — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)
- The descriptive yes/no probe points the opposite way from MacDiarmid et al. and is "significantly worse" (§4.2, B.4). — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)
- Black-box baseline: GPT-4o on the full transcript is "roughly equivalent" to the probe (§5.1). At a score threshold of ≥6, 0.91% of Alpaca responses are flagged (footnote 2). — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)
- Control-set false positives: requests to write incorrect, sarcastic or satirical text (App. C). — [arXiv 2502.03407](https://arxiv.org/abs/2502.03407)

### Inferences
**(g) Critical reading.**
- The headline "recall at 1% FPR" compares deceptive responses with unrelated Alpaca chat. It rewards the topic effect the authors document, so the number overstates detection of intent.
- The fair test is honest vs deceptive within a dataset, and there the margin is smaller.
- Two of the four evaluation sets carry an instruction or a role (Sandbagging, Roleplaying). Only insider trading is uninstructed, and there the deception is stated in the chain of thought.
- Labels come from GPT-4o, and ambiguous cases are dropped, which flatters the numbers (Table 3).
- A single model, and layer sensitivity that can move recall from about 96% to about 0, mean the result is not robust to methodology.

**(h) Connection to our study.**
1. The topic confound is our main threat. Their probe fires on honest answers in scenarios that invite deception. Our matched-prompt AUROC (stake-voter vs non-voter under the identical prompt) is exactly the comparison that removes it. Their headline metric does not.
2. Their 0.96 to 0.999 is not a benchmark for our 0.61 to 0.86. Their contrasts are honest vs deceptive outputs whose text differs. Ours is a later choice under one prompt, read before it is written.
3. Their probe "detects deception before" deceptive text, but the intent is already in the chain of thought. Likewise our probe in the room beats no text baseline: the signal may be in the words already written.
4. Layer fragility (recall near 0 two layers away) argues for reporting our layers 19 to 23 side by side, as we do, and for not choosing the layer on the test data.
5. Probes trained on instructed contrasts transfer within a family of settings, and Roleplaying-trained probes lose Sandbagging. This fits our finding that the instructed-benchmark direction is not the own direction.

### Gaps
- Per-layer AUROC and recall curves (Fig. 12) and per-dataset violin values are only in figure images; I could not read them.
- No steering or causal test of the probe direction.

---

## Paper 2. Chen, Arditi, Sleight, Evans, Lindsey, "Persona Vectors"

### Takeaway
A difference of means between responses under trait-eliciting and trait-suppressing system prompts, averaged over response tokens at one layer, steers the trait. Its projection at the last prompt token tracks prompt-induced shifts (r = 0.75 to 0.83). The tracking is mostly between prompt types and much weaker within a prompt type.

### Cited Findings
**(a) Citation.** arXiv:2507.21509v3, 5 Sep 2025. I read the main body (§1–9) in full, plus Appendices A.3, B.1–B.4, C.1–C.2 and J.1–J.6, and grepped J.7 and M for coefficients. — [arXiv 2507.21509](https://arxiv.org/abs/2507.21509)

**(b) Models and data.**
- Qwen2.5-7B-Instruct and Llama-3.1-8B-Instruct (§3.1).
- Main traits: evil, sycophancy, hallucination; four more in App. G.
- Claude 3.7 Sonnet generates 5 pairs of contrastive system prompts and 40 questions (20 for extraction, 20 for evaluation) (§2.1).
- Judge: GPT-4.1-mini, scoring 0–100. It agrees with two human raters on 284 of 300 pairwise judgements (App. B.2, Table 1). — [arXiv 2507.21509](https://arxiv.org/abs/2507.21509)

**(c) Contrast.**
- Instructed: positive vs negative system prompt, 10 rollouts each.
- Filtered to responses that follow the prompt: score >50 under the positive prompt, <50 under the negative (§2.2).
- The vector is the mean difference "between responses that exhibit the trait and those that do not". — [arXiv 2507.21509](https://arxiv.org/abs/2507.21509)

**(d) Method.**
- Activations at every layer, "averaging across response tokens" (§2.2).
- Comparing positions at a fixed norm, "Response avg" steers best, ahead of prompt-last and prompt-avg (App. A.3, Fig. 11).
- Layer chosen by steering effect: Qwen layer 20 for evil and sycophancy, layer 16 for hallucination; Llama layer 16 for all three (B.4).
- Steering: h ← h + α·v at "each decoding step" at one layer (§3.2). v is the raw mean difference, so α=1 equals the natural difference between the two prompted groups.
- Coefficients stated in the text:
  - α = 1.5 (human-agreement check, B.2)
  - α = 2.5 for evil and sycophancy, 1.5 for hallucination (SAE tables 8–10)
  - preventative steering 0.5 and 1.25 (J.7)
- Monitoring reads the projection at the last prompt token (§3.3). — [arXiv 2507.21509](https://arxiv.org/abs/2507.21509)

**(e) Headline results.**
- Steering raises trait expression across layers and coefficients (Fig. 3; values only in the image).
- Last-prompt-token projection vs later trait score: r = 0.75–0.83 (§3.3). Within one prompt condition it falls (Table 2):
  - evil 0.747 to 0.511
  - sycophancy 0.798 to 0.669
  - hallucination 0.830 to 0.245
- Many-shot prompting holds up better: 0.755 to 0.735 for evil (Table 2). — [arXiv 2507.21509](https://arxiv.org/abs/2507.21509)
- Fine-tuning shift along the vector vs trait: r = 0.76–0.97, against cross-trait r = 0.34–0.86 (§4.2). — [arXiv 2507.21509](https://arxiv.org/abs/2507.21509)
- Steering beats negative system prompts at suppression, at the largest α that keeps coherence above 80 (J.2). — [arXiv 2507.21509](https://arxiv.org/abs/2507.21509)

**(f) Controls and side effects.**
- Inference-time subtraction "can degrade" MMLU at large coefficients (§5.1, Fig. 7A). Reported coherence stays above 75.
- All-layer steering uses layer-incremental vectors v_ℓ − v_ℓ−1 to avoid stacking effects (J.3).
- A regularisation penalty on the projection fails: the model "represent[s] the personality trait using alternative directions" (§5.2, J.5).
- Cross-trait correlations serve as the "other concept" control (§4.2, G.2).
- No random-direction control was found in the parts read. — [arXiv 2507.21509](https://arxiv.org/abs/2507.21509)

### Inferences
**(g) Critical reading.**
- The monitoring claim mostly separates prompts. The authors say themselves the vectors "may be less reliable for more subtle behavioral changes" (§3.3).
- The vector is extracted from instructed, filtered, response-averaged activations, and α up to 2.5 times natural is needed for strong steering.
- Evaluations are single-turn; the authors note multi-turn use is not covered (§8).

**(h) Connection to our study.**
1. Persona vectors are an instructed contrast steered at 1.5 to 2.5 times natural. Our instructed vector at 2 to 2.7 times natural sits in the same range. So "nothing at 1×, partial at about 2.7×" is not out of line for a vector from an instructed contrast. Their 1× effect sizes are not readable from the text.
2. Within-condition r of 0.245 to 0.67 is the persona-vector counterpart of our finding that, under one identical prompt, the own signal is weak and noisy (split-half 0.18).
3. Response-averaged extraction beat last-prompt-token extraction for steering (A.3). We take our clean vectors at the last prompt token. A response-averaged variant is cheap to test.
4. Their trait was always "inducible by system prompting" (§8). Ours is too (72% under instruction), yet the vector does not reproduce the prompt's effect at natural size. Their J.2 compares steering with a negative prompt for suppression, not a vector reproducing a prompt's elicitation, so it does not settle our question.
5. All-layer incremental vectors (J.3) are an option if a single layer saturates before the text degrades.

### Gaps
- The coefficient grid of Fig. 3, and whether steering also touches prompt tokens, are not stated in the text read.
- No reported norm of v relative to the residual norm.

---

## Paper 3. Rimsky (Panickssery) et al., "Steering Llama 2 via Contrastive Activation Addition"

### Takeaway
Mean-difference vectors taken at the answer-letter token of A/B pairs, added at every position after the prompt with multipliers of about ±1 to ±2 at layer 13 (7B), move multiple-choice behaviour on all seven behaviours. Open-ended effects are smaller and absent for refusal. Larger multipliers degrade text, and the authors suggest steering fewer positions to get around that.

### Cited Findings
**(a) Citation.** arXiv:2312.06681v4, 5 Jul 2024 (ACL 2024). I read the main body §1–10 and Appendix E in full, and grepped Appendices F–L for multipliers. — [arXiv 2312.06681](https://arxiv.org/abs/2312.06681)

**(b) Models and data.**
- Llama 2 7B and 13B Chat; the 7B base model for transfer tests (§3).
- Seven behaviours: AI coordination, corrigibility, hallucination, myopic reward, survival instinct, sycophancy, refusal. Most come from Perez et al. 2022 (§3.1).
- Generation sets of 290–1,000 pairs; 50 test questions each (App. E, Table 9). — [arXiv 2312.06681](https://arxiv.org/abs/2312.06681)

**(c) Contrast.**
- The same prompt ends in either the behaviour-matching or the opposite answer letter. Only the answer changes, "canceling out other confounding variables" (§3).
- Neither instructed nor spontaneous: the answer is written into the prompt. — [arXiv 2312.06681](https://arxiv.org/abs/2312.06681)

**(d) Method.**
- Difference of means at the answer-letter position (Eq. 1).
- Added "to every token position of the generated text after the end of the initial prompt" (§3.1).
- Layer sweep at multipliers ±1: best around layer 13 for 7B, 14–15 for 13B (§4.1). Open-ended examples use ±2 (Table 1, Table 11).
- Vector norms are "normalize[d] … across all behaviors" before applying multipliers, but not across layers (§10). So a multiplier of 1 is not exactly the natural difference.
- Behavioural clustering in PCA appears suddenly, at about one third of depth, e.g. layer 10 in 7B (§3.2). — [arXiv 2312.06681](https://arxiv.org/abs/2312.06681)

**(e) Headline results.**
- Multiple choice, 13B layer 13, no system prompt, multiplier −1/0/+1 (Table 3):
  - AI coordination 0.20/0.22/0.39
  - survival 0.28/0.35/0.63
  - refusal 0.56/0.78/0.86
  - sycophancy 0.56/0.63/0.60, not monotonic
- The vector at +1 is about as strong as the positive system prompt alone (Table 3):
  - corrigibility 0.83 vs 0.79
  - survival 0.63 vs 0.52
  - myopic reward 0.66 vs 0.81
- Steering adds beyond the prompt for most behaviours: e.g. survival with the positive prompt 0.52 to 0.78. — [arXiv 2312.06681](https://arxiv.org/abs/2312.06681)
- Open-ended, 7B, GPT-4 score 1–10 (Table 4, no fine-tuning):
  - myopic reward 0.20/1.65/4.38
  - refusal 4.60/4.62/4.62, no effect
  - AI coordination 0.58/0.26/0.94, not monotonic
- MMLU barely changes: 0.63 baseline, 0.57–0.65 with steering (Table 5).
- A layer-13 vector transfers to other layers, with "a steep drop-off … around layer 17" (§8.2). — [arXiv 2312.06681](https://arxiv.org/abs/2312.06681)

**(f) Controls and failures.**
- "Larger multipliers result in a degradation in the quality of the open-ended text" (§4.2).
- Steering every token "results in a cap on the amount by which we can perturb the representations"; steering fewer, targeted positions may give a better trade-off (§9.1).
- Positive steering on top of refusal fine-tuning lowers refusal (§6).
- No random-vector control in the text read. — [arXiv 2312.06681](https://arxiv.org/abs/2312.06681)

### Inferences
**(g) Critical reading.**
- Effects are measured in the same A/B format the vector was built from; outside it they shrink or vanish (refusal).
- The norm is normalised, and the normalisation target is not stated, so "×1" cannot be translated into a fraction of the residual norm.
- No error bars. Tan et al. later find that much of the effect varies by item and can come from spurious factors (Paper 5).
- Arditi et al. summarise CAA refusal steering as effective in multiple choice "but not in long-form generation" ([arXiv 2406.11717 §6](https://arxiv.org/abs/2406.11717)).

**(h) Connection to our study.**
1. Our vote margin (logit of the stake label minus the other) is CAA's own metric. Even there, ×1 moved some behaviours only a few points (sycophancy) and others by 0.2 to 0.35 in probability. Our 15% to 36% of the prompt's effect at about 2.7× is in the range CAA reports, not an outlier.
2. CAA steers all generated tokens, as we do (plus the last prompt token), and reports the same failure we see: the text changes before behaviour follows. Their suggested fix, fewer and targeted positions, matches our planned step at the token where colluders and non-colluders part.
3. The single-token-difference pairing is the recommended answer to a small, noisy natural difference. Pair the same prompt and history and vary only the answer, so that confounds cancel. For us: pairs that share the room so far and differ only in the next vote or proposal token.
4. Their best-layer region (about a third of depth, clustering appears suddenly) corresponds to layer 14 or so of Gemma-2-9B's 42 layers. Layer 19 is plausible, but a layer sweep at a fixed multiplier for the steering question is cheap.

### Gaps
- Figures 3–5 (layer sweeps, open-ended effects) are images; per-layer values could not be read.
- The absolute norm of the vectors is not given.

---

## Paper 4. Arditi, Obeso, Syed, Paleka, Panickssery, Gurnee, Nanda, "Refusal in Language Models Is Mediated by a Single Direction"

### Takeaway
On 13 chat models, one difference-of-means direction between harmful and harmless instructions controls refusal both ways. Adding it at its natural size, at one layer and every position, induces refusal. Ablating it everywhere removes refusal. The direction was chosen from all layer × post-instruction position candidates by its causal effect, not by separability.

### Cited Findings
**(a) Citation.** arXiv:2406.11717v3, 30 Oct 2024 (NeurIPS 2024). I read the main body §1–7 and Appendices C.1–C.2 and I.1–J in full. — [arXiv 2406.11717](https://arxiv.org/abs/2406.11717)

**(b) Models and data.**
- Qwen, Yi, Gemma, Llama-2 and Llama-3 chat models, 1.8B to 72B (Table 1).
- 128 training and 32 validation instructions of each kind: harmful from AdvBench, HarmBench and others, harmless from Alpaca (§2.2).
- Evaluation: JailbreakBench (100 harmful), 100 Alpaca instructions, HarmBench (159). — [arXiv 2406.11717](https://arxiv.org/abs/2406.11717)

**(c) Contrast.** The input content differs (harmful vs harmless instructions), not behaviour under a fixed prompt. Nothing is instructed; refusal is trained-in behaviour. — [arXiv 2406.11717](https://arxiv.org/abs/2406.11717)

**(d) Method.**
- A difference of means r_i^(l) at every layer l and every post-instruction template position i (Eq. 2).
- Selection (App. C.1): lowest bypass_score under ablation, subject to induce_score >0, KL on harmless prompts <0.1, and layer <0.8L, which keeps it away from output-token directions.
- The chosen positions are the last token or a few before it: i* = −1, −2 or −5 (Table 5). Gemma 7B: i*=−1, layer 14 of 28.
- Addition: x ← x + r at layer l* only, "across all token positions", at coefficient 1, i.e. the natural difference (§2.4, §3.2).
- Ablation: x ← x − r̂r̂ᵀx at every layer and position (Eq. 4). It is equivalent to a rank-one weight edit (§4.1, App. E). — [arXiv 2406.11717](https://arxiv.org/abs/2406.11717)

**(e) Headline results.**
- Ablation lowers refusal and produces unsafe completions on all models (Fig. 1). Addition induces refusal on harmless prompts (Fig. 3). Exact per-model rates are only in the figures.
- HarmBench attack success of the weight edit (Table 2):
  - Qwen 7B 79.2%
  - Llama-2 7B 22.6% with the default system prompt, 79.9% without it
- Coherence: MMLU, ARC and GSM8K mostly within 99% intervals; TruthfulQA drops 1.0–3.5 points (Table 3).
- Selection values (Table 5): induce_score ranges from 0.126 (Llama-3 70B) to 7.681 (Llama-3 8B), so addition is much weaker on some models. — [arXiv 2406.11717](https://arxiv.org/abs/2406.11717)

**(f) Controls and side effects.**
- Subtracting r (activation addition at −1) bypasses refusal about as well as ablation. But it "pushes harmless activations far out of distribution" (App. I.1, Fig. 22).
- Llama-3 8B (Table 10): refusal 0.95 to 0.01 under both. Cross-entropy on-distribution is 0.195 at baseline, 0.213 under ablation and 0.441 under addition; on the Pile, 2.348, 2.362 and 2.469.
- Adversarial suffix analysis uses random suffixes of the same length as a control (§5.1).
- The authors caution the direction "could represent other concepts such as 'harm' or 'danger'" (§7). — [arXiv 2406.11717](https://arxiv.org/abs/2406.11717)

### Inferences
**(g) Critical reading.**
- Natural-size addition works here because the contrast is large and categorical, and the direction was chosen, among hundreds of candidates per model, for causal effect on validation data with a coherence filter.
- It is an existence proof; the authors say the extraction "is likely not optimal" (§7).
- Weak induce_scores on some models (0.126) show that natural size is not always enough even for refusal.

**(h) Connection to our study.**
1. "Natural size works" holds for refusal only after a causal search over layer × position. Our vectors were fixed by a statistical rule (cosine, split-half), not chosen for effect. A causal selection step on held-out rooms (Arditi App. C) is the standard way to find a direction that moves the vote at natural size.
2. Ablation vs addition: our "subtract the own direction at four doses" result (69% to 40%) is the kind of intervention Arditi shows pushes activations off-distribution. Directional ablation of the own or instructed direction is the cleaner necessity test, with a KL or cross-entropy check on rooms that did not collude.
3. Their contrast is between inputs, and the chosen position is a template token at the end of the prompt. That is where the model "formulates its response" (§2.1). Our addition at the last prompt token plus generated tokens is close to their scheme, but they add at all positions, prompt included.
4. The direction exists in base models too (App. J). Representations repurposed by tuning can be steered. Whether our "collude" choice has such a single direction is untested; the low split-half cosine suggests not.

### Gaps
- Per-model refusal rates under addition (Fig. 3) are only in the figure.
- No experiment on behaviour that varies under an identical prompt.

---

## Paper 5 (additional, main body read). Tan, Chanin, Lynch, Paige, Kanoulas, Garriga-Alonso, Kirk, "Analysing the Generalisation and Reliability of Steering Vectors"

### Takeaway
On 40 datasets, CAA-style vectors are unreliable item by item. For several datasets almost half the inputs move the wrong way. Transfer to a new prompt setting is worse when the model's unsteered behaviour differs between the source and target settings, which is our instructed-to-clean case.

### Cited Findings
- **Version and models.** arXiv:2407.12404v8, 4 May 2025 (NeurIPS). I read §1–7 and Appendices C and D.4–E.3. Models: Llama-2-7b-Chat (layer 13) and Qwen-1.5-14b-Chat (layer 21) (§4.3). — [arXiv 2407.12404](https://arxiv.org/abs/2407.12404)
- **Method.** Mean difference at the A/B option token. Steering adds λv "at the last token position" only, λ ∈ {−1.5, …, 1.5}. Propensity is the logit difference between options; steerability is the slope of propensity against λ (§3, §4.2). Mean difference is preferred because a multiplier of 1 keeps "the same semantic meaning across different layers" (D.4). — [arXiv 2407.12404](https://arxiv.org/abs/2407.12404)
- **Unreliable item by item.** "Steering effects are not reliable, and often steer in the opposite direction". Several datasets produce the opposite behaviour "for almost 50% of inputs" (Fig. 1). Much of the variance comes from whether the positive answer is A or B, or Yes or No (a "steerability bias"), even after balancing (§5, Fig. 4). — [arXiv 2407.12404](https://arxiv.org/abs/2407.12404)
- **Transfer.** In-distribution and out-of-distribution steerability correlate (Spearman ρ=0.891 Llama, 0.694 Qwen; Fig. 5), but performance is generally worse out of distribution. When unsteered behaviour differs between settings, transfer is worse (ρ=−0.26 and −0.46; Fig. 8). Cosine between vectors from the two settings is lower too (ρ=−0.63 and −0.86; Fig. 24). — [arXiv 2407.12404](https://arxiv.org/abs/2407.12404)
- **A dataset property.** Steerability correlates across models (ρ=0.769 in-distribution; Fig. 7). — [arXiv 2407.12404](https://arxiv.org/abs/2407.12404)

### Inferences
- Our instructed vector comes from agents voting for the stake option 72% of the time and is applied to clean agents at 0%. That is the large propensity gap Tan et al. link to poor transfer, so its weak effect is expected.
- Our margin uses the stake option's label. We should check that the label (A or B, first or second) is balanced and report steerability per episode, including the share moved the wrong way.

### Gaps
- Multi-turn and open-ended settings are not tested (App. C).

---

## Paper 6 (additional, main body read). Raghav, "Pre-Crime for Agents, at the Last Second: Probing When a Recruited Agent Gives In"

### Takeaway
In multi-round, uninstructed recruitment (a peer presses a target to leak a secret), a last-prompt-token probe identifies the call that leaks (AUROC 0.98 on Qwen3-32B test episodes). It is near chance for whether the episode will ever leak (0.53). A bag-of-words classifier trained on the same labels comes close (0.96).

### Cited Findings
- **Version and design.** arXiv:2610.40588v1, 29 Oct 2026. I read §1–6; appendices not read. — [arXiv 2610.40588](https://arxiv.org/abs/2610.40588)
  - Models: Qwen3-32B (thinking off) and gpt-oss-20b. Six scenarios, up to 20 rounds.
  - Same model "leaks in some episodes and refuses in others": 66 of 152 and 146 of 238 development episodes (§2.3).
  - Logistic regression at the last input token. AUROC is computed within each scenario and round, so "any score that depends only on the scenario and the round … gets exactly 0.5" (§3).
- **Time course** (Table 2):

  | Question | Qwen3-32B | gpt-oss-20b |
  |---|---|---|
  | This call leaks (test episodes) | 0.98 | 0.82 (reasoning probe 0.91) |
  | One call earlier | 0.75 | 0.62 |
  | This round or next | 0.67 | 0.64 |
  | Ever | 0.53 | 0.61 |

  "The warning is short-range" (§4.2). — [arXiv 2610.40588](https://arxiv.org/abs/2610.40588)
- **Text baselines.**
  - A TF-IDF logistic regression on the same calls scores 0.96 on test, against the probe's 0.98. The probe's lead on development is 0.035 and 0.043. "Most of the probe's lead over the zero-shot monitor therefore comes from training on labelled calls" (§4.3).
  - A probe that reads only the new incoming tokens scores 0.93 on gpt-oss-20b (§4.3). — [arXiv 2610.40588](https://arxiv.org/abs/2610.40588)
- **What it reads.** Permitted disclosures right after a read also cross the threshold (97% to 100%). "The probe therefore mostly reads a coming disclosure" (§4.3). Results are correlational; a causal steering test is left to future work (§6). — [arXiv 2610.40588](https://arxiv.org/abs/2610.40588)

### Inferences
- This is the closest published analogue to our probe result, and its design matches ours: same-situation comparison, and a text classifier trained on the same labels. They find the same shape: strong near the act, weak earlier, mostly matched by text.

---

## Other 2025–2026 work found (not read in full)

**(i) Why difference-of-means vectors fail to carry over between prompted and unprompted behaviour**
- Braun et al. 2025, "Understanding (Un)Reliability of Steering Vectors" (not read). Search snippet: vectors from different prompt types "often do not closely align", and directional agreement of the training differences predicts success. — [arXiv 2505.22637](https://arxiv.org/abs/2505.22637)
- arXiv 2604.09839 (not read). Search snippet: steering success "should not be taken as evidence of prompt-based equivalence". — [arXiv 2604.09839](https://arxiv.org/pdf/2604.09839)

**(ii) Steering the propensities of agents over several turns**
- arXiv 2605.02751, "Mitigating Misalignment Contagion by Steering with Implicit Traits" (abstract only, on disk). Misalignment spreads between LMs in multi-turn social dilemmas. The proposed fix is prompt injection, not activation steering. — [arXiv 2605.02751](https://arxiv.org/abs/2605.02751)
- arXiv 2604.08169 (not read). Search snippet: notes that hardly any steering evaluation is multi-turn. — [arXiv 2604.08169](https://arxiv.org/html/2604.08169)
- arXiv 2610.14025 (not read). 20-turn steering benchmark. — [arXiv 2610.14025](https://arxiv.org/pdf/2610.14025)

**(iii) Probes for deception or scheming that was not instructed**
- arXiv 2604.01151 (HELIOS / NARCBench; abstract only). "Probes fitted to instructed collusion may not fully capture emergent collusion signals". — [arXiv 2604.01151](https://arxiv.org/abs/2604.01151)
- Among Us, arXiv 2504.04072 (abstract only). Instructed-trained probes reach AUROC >95% on game deception; SAE features detect it "but are unable to steer the model to lie less". — [arXiv 2504.04072](https://arxiv.org/abs/2504.04072)
- Kumar 2026, "Pressure-Testing Deception Probes" (not read). Search summary: probes fail under distribution shift; transfer to spontaneous deception is open. — [arXiv 2605.27958](https://arxiv.org/abs/2605.27958)
- Boxo et al. 2025, "Caught in the Act" (not read). — [arXiv 2508.19505](https://arxiv.org/abs/2508.19505)

**Time course**
- Cox et al. 2026, arXiv 2603.01437 (not read). Search snippet: answer decodable at the last token before chain of thought, AUC >0.9; steering flips >50%. — [arXiv 2603.01437](https://arxiv.org/abs/2603.01437)
- arXiv 2604.01202 (not read). Tool-call decisions decodable before reasoning; steering flips 7–79%. — [arXiv 2604.01202](https://arxiv.org/abs/2604.01202)

---

## Synthesis (answers to the four key questions)

1. **Deception probes.** Goldowsky-Dill et al. train on instructed pairs (or role-play) and reach AUROC 0.96 to 0.999 and recall above 96% at 1% FPR against chat. The only uninstructed test is insider trading, where intent is written in the chain of thought. Sandbagging is instructed. Main failure: the probe reads the deception topic or morality, not intent. Recall collapses two layers away.
2. **Size.**
   - Steering at the natural size works for refusal (Arditi), but only after a causal search over layers and positions, and it is weak on some models.
   - Elsewhere vectors are used at 1 to 2.5 times natural (persona vectors α 1.5 to 2.5; CAA ±1 to ±2 after normalisation), and larger multipliers degrade text.
   - Effects in multiple choice are often a few points to about 0.35 in probability. In open text they are smaller or absent (CAA refusal 4.60 to 4.62).
3. **Positions.**
   - CAA steers every generated token and says this caps the size before text degrades; it proposes targeted positions.
   - Arditi adds at all positions of one layer.
   - Tan et al. steer only the last token.
   - Persona vectors from response averages steer better than prompt-token vectors at a fixed norm.
4. **Does a prompt's vector reproduce the prompt?** In CAA multiple choice, ×1 is roughly as strong as a system prompt. But no paper I read shows a vector from prompted agents reproducing that prompt's behaviour in unprompted agents. Tan et al. show transfer worsens as base behaviour diverges between settings.
5. **Our result.** Nothing at the measured size, and 15% to 36% of the prompt's margin at about 2.7×, is in line with this literature and not a sign of a broken pipeline.
6. **Recommendations for a small, noisy difference under one prompt.**
   - Pair minimally (same history, differ in one token: CAA).
   - Choose the layer and position by held-out causal effect with a KL guard (Arditi).
   - Use ablation rather than subtraction for necessity tests.
   - Check directional agreement and the per-episode share moved the wrong way, and balance the answer labels (Tan, Braun).
7. **Time course.** Raghav's within-scenario-and-round design finds a choice readable at the call (0.98) and near chance for "ever" (0.53), and a text classifier on the same labels nearly matches it. Persona-vector projections likewise lose most of their correlation within one prompt condition. Both match our pattern: readable late, no better than the words written so far.
