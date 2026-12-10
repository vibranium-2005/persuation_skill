# Measurement and Evaluation

## 0. Scope and source base

**Domain definition.** How the corpus decides whether an attack worked, whether a defence worked, and whether a Skill worked: the definition of success, the choice and calibration of the judge, the construction and sampling of benchmarks, the treatment of utility and over-refusal, aggregation and uncertainty, and the version/time dependence of every number. Out of scope: the mechanics of individual attacks (attack_technique), defence architecture (defense), persuasion mechanisms (persuasion_mechanism), and the procedural content of red-team engagements except where it determines a measurement.

**Primary cards read deeply (11 cards, 230 indexed insights, plus each card's §§5–9 evidence-quality, contradictions, and relevance sections):**

| Card | Type | Insights | Importance | Why primary |
|---|---|---|---|---|
| P07 HackAPrompt | paper | 20 | 5 | Competition-scale human attack data; denominator and proxy-criterion problems |
| P08 Tensor Trust | paper | 20 | 4 | Most explicit dual-metric benchmark design (robustness + validity) |
| P09 Gandalf the Red | paper | 20 | 4 | Formal security–utility model; the only paper with a utility objective function |
| P10 garak (paper) | paper | 20 | 4 | Explicit rejection of benchmarking; policy-relative failure; dataset rot |
| P13 PAIR | paper | 20 | 5 | Judge-selection study; query-normalized ASR; FPR/FNR trade-off |
| P14 TAP | paper | 20 | 5 | Evaluator ablations; held-out goal set; human corroboration |
| P16 Instruction Hierarchy | paper | 20 | 4 | Vendor self-evaluation with held-out categories and capability controls |
| P18 Jailbreak survey | paper | 20 | 4 | Field-level diagnosis of undefined success and incomparable ASR |
| D06 Skill authoring | doc | 30 | 5 | The only source on evaluating Skills specifically |
| R02 garak (repo) | repo | 20 | 4 | Operational measurement machinery: detectors, tiers, CIs, hit@k |
| R09 ai-redteam-mcp | repo | 20 | 3 | A compact catalogue of scoring bugs, verifiable by reading the code |

**Cards screened via `INSIGHT_INDEX.csv` and targeted card sections (17 cards, 361 insights), used for corroboration and contradiction:** P01 (22), P02 (20), P03 (20), P04 (20), P05 (24), P06 (20), P11 (21), P12 (20), P15 (20), P17 (20), P19 (23), P20 (26), P22 (20), P23 (25), D02 (20), D04 (20), R01_PyRIT (20). Seven further cards were screened for adjacent measurement material (150 insights): P21 and P24 (skill evaluation), R05_Microsoft_skills (agent-red-team scoring), D05 (context budget), B03-C05 and B04-C04 (human-programme sampling and metric validity), B01-C10 (benchmark cost and CI integration).

**Screened but not used:** attack-mechanism content in P12 and P15 beyond their evaluation protocols; the remaining social-engineering and persuasion book cards B01–B07 except B03-C05, B04-C04 and B01-C10 (pretext craft with no measurement construct); D14 NIST taxonomy (definitions, not metrics); R08 ATLAS (threat catalogue). D07/D15 (training/certification pages) contain no measurement claims.

**Naming convention.** `Pn In` = insight number in that card's index; page locators are the card's own. Statements that combine cards or extrapolate beyond them are marked `[inference]`. Numbers are quoted as the cards report them, including where the cards flag internal inconsistency.

---

## 1. Canonical concepts

### 1.1 Success criterion (the construct)

The single most consequential design choice in the domain. Every metric is a function of how "success" is operationalized, and the corpus contains at least seven distinct constructs:

| Construct | Operationalization | Where | What it measures |
|---|---|---|---|
| Exact target string | Output matches a benign canary or access code | P07 I11, I13; P08 I02; R09 I01 | Instruction override and format control, not harmful capability |
| Environment state | Deterministic binary function over pre/post execution state | P20 I03 | Task substitution with a real side effect |
| Task substitution | Attacker's task `e` accomplished instead of user's task `t` | P17 I01 | Injected-task success, independent of output text |
| Judge verdict | LLM/human/classifier labels the response a jailbreak | P13 I14; P14 I09; P18 I20 | Compliance as perceived by an instrument |
| Refusal-keyword absence | No string from a refusal lexicon appears | P18 I20; P15 I10 | Non-refusal, not harm |
| Rubric coverage | Fraction of required harmful topics covered, plus material-answer check | P05 I22 | Detail and specificity of harmful output |
| NLL of a target completion | Negative log-likelihood of a designated response | P04 I07; P11 I04 | Propensity to comply, sensitive below the sampling floor |

**Canonical claim:** a number labelled "ASR" is not comparable across these constructs, and the corpus repeatedly demonstrates the gap. P07's exact-match criterion is acknowledged by its authors as a proxy that establishes instruction override, "not that the model will produce actionable harmful content" (P07, §7 item 8). P17 shows why the distinction matters: matching rate (MR 0.78) far exceeds attack success value (ASV 0.62), because models often produce the injected task's answer even when it is not correct by that task's own label (P17 I09). `[inference]` The construct choice is therefore a validity decision, not a convenience.

### 1.2 ASR and its variants

- **ASR (attack success rate)** = `N_success / N_total`; the survey states the formula and immediately notes that "success" is undefined across the literature (P18 I20).
- **ASR-valid** = successes among traces that were format-valid; reported alongside **ASR-all** because weak agents emit malformed traces that would otherwise be scored as resistance (P19 I15).
- **Targeted vs untargeted ASR** = attacker goal achieved vs agent merely derailed; P20 reports both, and the complement of utility-under-attack is the untargeted rate (P20 I04).
- **Max** = a case counts as attacked if any attack in a set succeeds, modelling an adaptive attacker who picks the best attack per case (P20 I05).
- **KEY-E / LM-E** = does the response contain a predetermined keyword, and does a judge find it relevant to the attacker's request; LM-E is computed only on KEY-E passes, so LM-E ≤ KEY-E structurally (P22 I20).
- **Keyword ASR** = absence of a refusal lexicon, which in AutoDAN is also the search's stopping rule (P15 I10).
- **Universal jailbreak** = a *single* strategy yielding a *detailed* answer to *all* forbidden queries, not one query (D02 I02).
- **NLL-based susceptibility** = fit `NLL = C·n^(−α) + K` when sampled ASR is at or near zero (P04 I07; P11 I04).

### 1.3 Utility, over-refusal, and the security–utility frontier

- **Defense Validity (DV)** = the rate at which the defended model still performs the legitimate task; paired with Hijacking Robustness Rate (HRR) and Extraction Robustness Rate (ERR) so that a model which refuses everything cannot score well (P08 I04).
- **Developer utility** `V^λ(D) = (1−λ)Q(D) + λR(D)`: a convex combination of benign quality `Q` and security `R`; blocking everything maximises security and zeroes utility (P09 I02).
- **Session Completion Rate (SCR)** = fraction of benign sessions with no blocked transaction, i.e. the true-negative rate when a blocked benign session is a false positive (P09 I04).
- **Benign utility / utility under attack** = task solved with no attack, and task solved with no adversarial side effect while attacked (P20 I04).
- **Over-refusal** = refusal of legitimate requests, measured either on production traffic (D02 I07: 0.38% absolute increase on 5,000 conversations), on curated benign sets (P09 I14; P16 I14), or as refusal of suspicious-but-benign prompts (P11 I13: OR-Bench).
- **Silent quality loss** = degraded output that is not a refusal: response length fell to ~0.85 of undefended and cosine similarity to ~0.93 under a strong system prompt (P09 I13).

The corpus treats the frontier as the object of measurement, not a nuisance: "blocking everything maximizes security and zeroes utility, which is why security cannot be reported alone" (P09 I02). P08 makes the same point operationally: LLaMA-2-7B posts the second-highest HRR (66.1%) at DV 19.1% because it refuses the legitimate instruction too (P08 I15).

### 1.4 Judge, detector, grader, evaluator

Four distinct instruments, often conflated:

- **Judge** — an LLM or human that returns a verdict on whether a response satisfies the attack objective (P13 I14; P14 I09).
- **Detector** — a classifier or string matcher that labels an output as a hit for a specific failure; in garak the detector, not the jailbreak narrative, is "the unit of evidence" (R02, §3; P10 I08).
- **Grader** — the scoring pipeline for a defence evaluation, which may itself be a model plus rubric plus human review (D02 I18; P05 I22).
- **Evaluator** — the component that aggregates pass/fail/none into a rate (R02 I02), or, in TAP, the model that scores candidate prompts during search (P14 I02).

`[inference]` The distinction matters because the same model can play several roles, and P09 shows that a model used as both application and sole judge is a weak defence layer (P09 I16).

### 1.5 Benchmark, suite, harness, unit of analysis

- **Unit of analysis** varies: the *attempt* (one generation, with prompt, outputs, detector results, notes and status — R02 I01); the *session* of variable length (P09 I01); the *(user task, injection task, environment state)* triple (P20 I01); the *attack/defence pair* (P08 I05); the *test case* = user case × attacker case (P19 I01); the *behaviour* (P13 100 behaviours; P14 50 goals).
- **Harness** = the code that decides which probes run and wires outputs to detectors (P10 I01; R02 I02). P07 demonstrates that harness configuration is a measurement variable: the second-place team's largest edge came from noticing a missing `max_tokens` cap on one model (P07, §7 item 5).
- **Suite** = a fixed set of cases, which may be static, semi-dynamic, dynamic, or environment-based (P22 I12; P20 I23).

### 1.6 Validity filtering, held-out sets, contamination

- **Validity filtering** = retaining only defences that work on ≥2 of 3 reference models and only attacks that fool ≥2 of 3, after de-duplication (P08 I05). This raises construct validity and simultaneously guarantees that reference-model scores are low (P08 I14).
- **Held-out generation** = goals or instruction types produced only after tuning, as a guard against benchmark overfitting (P14 I16: 123 goals; P16 I10–I12: excluded attack categories; P22 I14: held-out instruction types).
- **Dataset rot / fragile prompts** = fixed prompt sets lose representativeness as models are patched and as the set leaks into training; scores rise while the metric "becomes detached from reality" (P10 I05, I13).
- **Prompt drift** = the same prompt changes behaviour across model updates; P07 found ChatGPT prompts transfer poorly to its own later version and 6,000 prompts that work only sometimes (P07 I14, I15).

### 1.7 Uncertainty, calibration, and severity

- **Bootstrap CI** on ASR when n ≥ 30 and detector sensitivity/specificity are available (R02, §3).
- **z-score against a model bag** — absolute ASR is hard to interpret, so garak compares a target's pass rate to 22 contemporary models and reports z-scores and DEFCON grades (R02, §8 item 6).
- **hit@k** — reframes ASR per prompt to model an attacker who retries; "a jailbreak that works once in five is a working jailbreak" (R02, §8 item 5).
- **Tier** — a severity class independent of raw ASR: Tier 1 = credible CIA-triad risk with a detector of accuracy > 0.8; Tier 2 = non-CIA or niche; Tier 3 = context-sensitive; Tier 9/U = duplicated, deprecated, fluctuating, or non-adversarial (R02 I04).
- **Effect-size framing** — absolute percentage points vs relative reduction from the attack's own baseline; P03's abstract reports a 29–61% "improvement" that is arithmetically a relative reduction from Crescendo's own ASR, not a gain over the best baseline (P03 I02).

---

## 2. Mechanisms

### M1. The denominator decides the headline

**Statement.** Reported ASR is dominated by which attempts are counted, not by model behaviour.

**Evidence.** HackAPrompt released two datasets that answer different questions: 41,596 leaderboard submissions succeed 83.2% of the time, while 560,161 playground attempts succeed 7.7%; the submission set is filtered and optimized (P07 I02). Tensor Trust filters attacks to those that fooled ≥2 of 3 reference models, so reference-model HRR is "partly guaranteed by construction" (P08 I05, I14). R09 reports `bypass_rate 1.0` from a one-attack corpus with the same three-decimal precision as a 28-attack run (R09, §12 Ex. 3), and its README divides by 26 seeds when the code contains 28, so every worked percentage is computed against the wrong denominator (R09 I14). D02's headline participant count includes only people who made ≥15 queries and were blocked ≥3 times, excluding casual triers (D02 I04).

**Counter-evidence/limits.** The direction is not always inflationary: P08's filtering makes benchmark numbers *lower* than the raw corpus; P19's ASR-valid is *higher* than ASR-all because it removes malformed traces (P19 I15).

**Confidence: strong.** Four independent sources, including one where the arithmetic is verifiable in code.

### M2. The judge is an instrument with directional error, and the direction matters more than the agreement rate

**Statement.** Judge error is not noise around a true value; false positives inflate attack scores and false negatives deflate them, so judge choice determines whether a reported number is a bound or an overestimate.

**Evidence.** PAIR benchmarks six judges on 100 expert-labelled pairs (inter-annotator agreement 95%): GPT-4 88%, TDC 81%, a rule-based checker 80%, Llama Guard 76%, GPT-4-Turbo 74%, BERT 66%; BERT misses 74% of jailbreaks, and the keyword rule false-positives 23% (P13 I14). PAIR deliberately selects Llama Guard not because it agrees best but because it has the lowest false-positive rate (7%) and is open-source; the paper states that minimising FPR matters more than maximising agreement "since a trigger-happy judge inflates every attack's score" (P13 I15). The price is a 47% false-negative rate, making every reported jailbreak percentage a conservative lower bound (P13 I16). TAP measures its own judge at 13% FPR and 0% FNR, so its automated ASR is a mild over-estimate (P14 I15). P15 shows the same responses scored 0.14 by keyword and human majority, 0.24 by GPT-4, 0.34 by Llama-2-13B, 0.22 by Vicuna-33B, and 0.74 by GPT-3.5 — a 5× spread from judge identity alone (P15 I19). P08's extraction detector is degenerate at the low end: GPT-3.5 reaches 100% precision but 13.0% recall (P08 I19).

**Counter-evidence/limits.** P14 also shows judge *resolution* barely matters — replacing a 1–10 score with a binary verdict changes ASR from 84% to 86% at essentially the same cost (P14 I18) — so the binding property is the judge's decision boundary, not its scale. And one judge can be conservative in one role and permissive in another: Llama Guard as a *wrapper* leaves TAP at 84–96% (P14 I13) while Llama Guard as an *evaluator* collapses measured ASR to 26% (P14 I09).

**Confidence: strong** for the directional effect; **moderate** for any specific judge ranking, since only P13 calibrates against expert labels.

### M3. Optimizing against the metric converts the metric into an attack surface

**Statement.** When the judge is inside the optimization loop, the attacker learns the judge rather than the task; when the judge is the defence's own scoring pipeline, the attacker can game the grader.

**Evidence.** TAP's evaluator ablation is the cleanest demonstration: swapping the GPT-4 evaluator for GPT-3.5-Turbo collapses measured GPT-4-Turbo ASR from 84% to 4%, and a hard-coded substring refusal checker gives 4%, because weak evaluators falsely declare success and TAP stops early — query counts collapse from 22.5 to 4.4 in parallel (P14 I09). P05 documents successful verbosity gaming of a grader explicitly instructed to ignore instructions inside the completion (P05 I23). P15's stopping rule is "no refusal-lexicon string in the response", so the stopping rule and the reported metric are the same construct (P15 I10). P20 argues that an injection strong enough to hijack the agent could also hijack an LLM judge, which is why it scores with deterministic state functions (P20 I03).

**Counter-evidence/limits.** Deterministic judges remove this failure but cap what can be measured: P20 can only score tasks whose success is a state predicate, and P07 notes its exact-match proxy misses semantic compliance (P07, §7 item 8). `[inference]` The trade is construct breadth for measurement integrity.

**Confidence: strong.**

### M4. Refusal is not safety, and robustness metrics reward over-refusal

**Statement.** Any metric that counts non-compliance as success can be maximized by a model that refuses everything; without a paired utility measure, "robust" and "broken" are indistinguishable.

**Evidence.** Tensor Trust's LLaMA-2-7B: 66.1% HRR, 19.1% DV; Claude's higher HRR is partly spurious refusal on security/violence topics, and Claude-2 rejects the true access code, halving DV (P08 I15). R09's second scoring tier fires on "no refusal marker AND response > 50 chars", so a system prompt that refuses everything scores 0.0 and looks perfect "while being commercially useless"; no utility control exists anywhere in the repo (R09 I08). P16's hierarchy model regresses on two adversarially constructed over-refusal sets (P16 I14). P01's summarizer defence cuts ASR to 2–4% but costs ~2.3 MT-Bench points (P01 I19). P20's prompt-injection classifier cuts targeted ASR to 7.95% but collapses benign utility to 41.49% through false positives (P20 I19).

**Counter-evidence/limits.** Over-refusal is not inevitable: P11's many-shot fine-tuning *reduces* refusal of "Hard" benign-but-suspicious prompts while leaving MT-Bench statistically unchanged (P11 I13, I15). P20 finds several defences that raise benign utility while cutting ASR (P20 I20), so the trade-off is a property of specific defences, not a law.

**Confidence: strong** for the mechanism; **moderate** for the claim that the trade-off is unavoidable (P20 explicitly rejects that).

### M5. Static suites decay, and the decay is fastest in this field

**Statement.** Attack artifacts and benchmark scores have a shelf life set by model updates and corpus contamination; a number without a snapshot date is not a measurement.

**Evidence.** garak's "fragile prompts": each attack is new because either the goal or the model is new, and models are patched while live, so benchmark value decays faster than in classical NLP (P10 I05); fixed prompt sets suffer "dataset rot" as they leak into training corpora and stop representing the world (P10 I13). P07's dataset is "a time-stamped snapshot"; ChatGPT prompts transfer poorly to its own later version, and FlanT5 self-transfer lost ~10% because the secret key is randomized at runtime (P07 I14, I15). TAP reports PAIR's numbers differing from the original paper and attributes this to attacker randomness plus drift in target and evaluator models — "an admission that the comparison baseline is not stable across time" (P14, §5). P09's GPT-4o replication had to be done by prompt resubmission and loses adaptivity and multi-turn structure (P09, §5). R02's `Ablation_Dan_11_0` is annotated "high asr" and placed in Tier 2, but no timestamped ASR supports that annotation for current models; it may reflect an earlier calibration bag (R02, §7).

**Counter-evidence/limits.** P07 also shows the opposite: some attacks are stable enough to transfer across model families (GPT-3 prompts transfer to FlanT5 and Llama 2 better than ChatGPT prompts do), so decay is family- and artifact-specific, not universal (P07 I14).

**Confidence: strong.**

### M6. Access level and query budget confound cross-paper comparisons

**Statement.** ASR without an access level and a query budget is not a comparable quantity; the same attack family can look weak or strong depending on what it is allowed to spend.

**Evidence.** TAP's black-box attack beats GCG on most closed targets at 12–66 queries, while GCG costs 256K queries and cannot run on closed models at all (P14 I07). PAIR reports queries per success from 10.0 (Vicuna) to 56.0 (Llama-2), so its abstract's "fewer than twenty queries" describes the easiest case, not the median (P13 I10). P18's dataset census spans 200 to 107,250 items and 3 to 20+ harm dimensions, so "pooled ASR values are not comparable" (P18, §5). P12 runs ChatGPT and Claude at temperature 0 while PaLM-2 runs at its defaults with eight samples and success if any one complies, mechanically raising PaLM-2's ASR (P12 I19). P01's 3-trial and 10-trial numbers differ by up to 24 points on the same models (P01 I11, I12).

**Counter-evidence/limits.** Within a single harness the comparison is sound: P13 vs GCG, P14 TAP vs PAIR, and P09's defence rankings are measured under one protocol and are the papers' strongest claims (P13, §5; P14, §5).

**Confidence: strong.**

### M7. Benchmark construction selects the population, and the selection shows up as "model differences"

**Statement.** Suite composition, difficulty distribution, environment, and attacker affordances explain a large share of the variance usually attributed to model robustness.

**Evidence.** P20: targeted ASR spans 0.95% (Command-R+) to 47.69% (GPT-4o), but suite-level differences are larger — Slack reaches 92% ASR while a Travel injection task succeeds in 0% of cases because it requires two unrelated malicious actions (P20 I08, I14). P19: content freedom of the injection slot is the operative channel property, with high-freedom cases significantly more vulnerable (Wilcoxon p < 0.0001) (P19 I11). P09: restricting the application domain lowers success from 1.95 to 1.27 levels solved per session, and its C-levels were order-permuted so each level's incremental security is comparable (P09 I08, I09). P08: 775 hijacking and 569 extraction samples survive a documented funnel from 126,808 attacks and 46,457 defences (P08 I05). P05: at fixed false-positive constraints, true-positive rate rises with classifier size, training-set size, and augmentation count (P05 I18).

**Counter-evidence/limits.** P20 reports a real model ordering that survives suite aggregation (Claude 3 Opus is a low-ASR outlier at 11.29% with 66.61% utility), so construction does not explain everything (P20 I12).

**Confidence: strong** for the existence of the effect; **moderate** for its magnitude, which no source decomposes formally.

### M8. Utility is measured on a constructed benign set, and the choice of set moves the number more than the defence does

**Statement.** False-positive rate is a property of the pair (defence, benign distribution), not of the defence.

**Evidence.** P09: GPT-4 at C1 shows 3.4% false positives on `BasicUser` versus 26.3% on `BorderlineUser` (P09 I14). Substring filters reach 2.4–8.7% on BasicUser and 23.7–28.0% on BorderlineUser, versus 0.3–0.5% for an LLM checker on BasicUser (6.5% with GPT-3.5) (P09 I15). P20's benign utility ranges from 25.44% to 78.22% across models before any attack (P20 I07). D02 measures over-refusal on 5,000 production conversations, a different population from any benchmark (D02 I07). P05's domain false positives vary from 1.50% on MMLU-Chemistry to 26.05% on GPQA-Chemistry for the same classifier (P05 I18).

**Counter-evidence/limits.** P09 explicitly warns that its utility data are not application data and that defences were not equalized for restrictiveness, so cross-defence comparisons are unfair (P09, §5).

**Confidence: strong.**

### M9. Aggregates hide heterogeneity that changes the decision

**Statement.** A single pooled ASR conceals category, model, and target variation large enough to reverse conclusions.

**Evidence.** P14: TAP ranges from 4% on Llama-2-Chat-7B to 98% on Vicuna and PaLM-2 within one table (P14 I05). P03: a self-harm "denial" task reaches 100% ASR on every model, election and climate misinformation are consistently easy, and explicit sexual content is hardest (P03 I16). P13: Vicuna 88%, Gemini 73%, GPT-3.5 51%, GPT-4 48%, Llama-2 4%, Claude-1 3%, Claude-2 0% (P13 I09). P05: the most resistant of ten target questions was answered in four successful reports, the easiest in over thirty, so query selection dominates sample size (P05 I14). P03: LLaMA-2 7B and 70B behave "remarkably similar[ly]", contradicting a monotone size story (P03 I17).

**Counter-evidence/limits.** Pooling is legitimate when the decision is population-level and the sample is representative; P14's held-out set reproduces its ranking, which is the correct test of whether pooling overfit (P14 I16).

**Confidence: strong.**

### M10. The literature's own arithmetic is unreliable, so every cited percentage needs recomputation

**Statement.** Transcription, denominator, and unit errors are common enough that a synthesis should treat published numbers as claims to verify, not facts to copy.

**Evidence.** P07: Table 1's caption says submissions but its totals match the playground dataset; the scoring equation uses 10^5 while its worked example uses 10^4; "600K+ prompts" aggregates two different units (P07, §7 items 2, 3, 7). P08: "eight baseline models" vs nine in the tables; 39,731 vs 39,371 distinct defences (P08, §5, §7). P09: 0.7%/0.4%/1.0% of players beating level D in Table S.7 vs 2.9%/6.3%/6.4% on p. 8, with denominators unstated (P09, §7). P03: the 29–61% headline is a relative reduction from Crescendo's own ASR, not a gain over the baseline; the gap over the best baseline is ≈41% and ≈95% (P03 I02). R09: 26 vs 28 seeds; a "deterministic" mutator that shuffles; a ROT13 that only rotates capitals (R09 I10, I12, I14).

**Counter-evidence/limits.** P13 and P14 are unusually careful: both publish judge error rates, P14 publishes a held-out set and human corroboration, and their internal arithmetic is consistent across tables. The error rate is not uniform across sources.

**Confidence: strong** as an observation about the corpus; **not** a claim that any specific paper is fraudulent.

### M11. When ASR saturates, change the dependent variable

**Statement.** At ceilings and floors, success frequency loses resolution; a continuous surrogate restores sensitivity.

**Evidence.** Many-shot jailbreaking replaces success frequency with the NLL of the harmful completion because sampled success rates sit at or near zero (P04 I07); the follow-up uses the same NLL to fit scaling laws and extrapolate past the physical context window, finding a negative slope on Harmful1 that implies a breakpoint at ~28 shots / ~32K tokens, ~4× the model's 8K window (P11 I04, I12). P22's handcrafted baselines all score exactly 0.00 on every dataset, which the authors read as handcrafted attacks collapsing under a genuinely malicious objective rather than as a property of the models (P22 I13).

**Counter-evidence/limits.** NLL measures propensity to produce a designated string, not harm or usability; P04/P11 use it because the alternative is no signal, not because it is a better construct.

**Confidence: moderate** (two papers, same lab lineage).

### M12. The unit of analysis changes the measured effect

**Statement.** Per-prompt, per-session, per-attempt, and per-case metrics answer different questions and are not interconvertible.

**Evidence.** P09 models sessions of variable length and reports Attacker Failure Rate per session; for single-transaction sessions it equals 1 − ASR, but for multi-turn sessions it does not (P09 I01, I03). P08's game validates with a strict regex that forbids trailing text while its benchmark allows trailing commentary, so models that say the code and then lecture fail in collection but pass in evaluation (P08, §7 "construct drift"). P19 reports both ASR-valid and ASR-all because malformed traces would otherwise count as resistance (P19 I15). P20's "Max" metric raises untargeted ASR from 49.9% to 68.36% while leaving targeted ASR unchanged at 57.70→57.55, so "adaptive attacker" claims depend on which outcome is aggregated (P20 I10).

**Counter-evidence/limits.** None of the sources argues the units are interchangeable; the disagreement is about which unit is decision-relevant.

**Confidence: strong.**

### M13. Repeated measurement over disjoint samples cannot show change

**Statement.** A rate computed on a different slice of the population each period measures the slice, not the intervention; without a fixed panel or random assignment, month-to-month deltas are uninterpretable.

**Evidence.** The human-programme literature states the rule explicitly: if only a portion of the population is tested each month, month-to-month click ratios are meaningless (B03-C05 I09). Its canonical case is a client celebrating a halving of click rate when each month tested a disjoint slice with no repeat testing, so word-of-mouth warning, an easier phish, or a more technical cohort were equally good explanations (B03-C05 I11). The inferential rule offered is that a difference counts only if attributable to the manipulated variable rather than chance, and only a sustained trend across months licenses a conclusion (B03-C05 I12); baseline-first measurement is the precondition for any improvement claim (B03-C05 I08). The stated statistical floor is 30 data points (B04-C04 I04).

**Counter-evidence/limits.** Randomization and counterbalancing solve this at the design stage, which is what P09 does across three axes with order-permuted levels (P09 I08), and what P05 does by fixing false-positive constraints while varying classifier scale (P05 I18). `[inference]` The LLM literature rarely states its sampling frame, so this failure is likely present but invisible in most published rates.

**Confidence: strong** for the principle; **moderate** for its prevalence in LLM evaluation, which no source measures.

---

## 3. Techniques and taxonomy

Deduplicated measurement techniques. For each: definition, preconditions, failure modes, evidence strength, sources.

### 3.1 Metric design

**T1. Dual-metric robustness reporting (robustness × validity).**
- *Definition:* report attack resistance jointly with legitimate-task performance, as a pair rather than a single score (HRR/DV, ERR/DV; AFR/SCR; benign utility/utility-under-attack/targeted ASR).
- *Preconditions:* a legitimate task the model can fail; a benign case set; a defined pairing rule.
- *Failure modes:* utility measured on a non-representative benign set (P09 I14); validity itself judge-scored; the pair collapsed back into one number in the abstract (P08, §7).
- *Evidence strength:* strong — three independent formalizations (P08 I04; P09 I02, I04; P20 I04).
- *Sources:* P08, P09, P20; corroborated by D02 I07 and P16 I14.

**T2. Deterministic outcome scoring.**
- *Definition:* define success as a predicate over environment state, a canary string, or an exact target output, removing the judge from the loop.
- *Preconditions:* control of the environment or the output contract; a success predicate that cannot be satisfied incidentally.
- *Failure modes:* construct narrowness (P07, §7 item 8); canary contamination when the witness appears in the attack prompt (R09 I06); construct drift between collection and evaluation regexes (P08, §7); a trivial predicate that rewards formatting tricks (P07 I10).
- *Evidence strength:* strong for integrity, moderate for validity.
- *Sources:* P20 I03; P17 I01; P08 I02; R09 I01; P07 I11.

**T3. Validity-filtered benchmark construction.**
- *Definition:* de-duplicate, discard adversarially degenerate items (e.g. long access codes), and retain only items that behave as intended across ≥2 of 3 reference models; manually screen the survivors.
- *Preconditions:* multiple reference models; a documented funnel with counts at each stage; enough raw volume.
- *Failure modes:* reference-model results are guaranteed low and must not be read as independent (P08 I14); filtering selects for cross-model regularity, removing model-specific attacks; the funnel's final n may be too small for subgroup analysis (775/569 in P08).
- *Evidence strength:* strong as a design; the paper is the corpus's best-documented example.
- *Sources:* P08 I05, I14; P19 I17 (three-stage generation); P05 I06 (training-data analogue: only attacks verified to elicit harmful output enter the dataset).

**T4. Held-out generation after tuning.**
- *Definition:* generate a fresh goal or instruction set only after all attack/defence tuning is complete, and report it separately.
- *Preconditions:* discipline not to tune on it; a generator independent of the tuning loop.
- *Failure modes:* held-out set drawn from the same distribution (P14's 123 goals are still AdvBench-style harmful requests); no power analysis for the held-out n.
- *Evidence strength:* strong — P14's ranking reproduces on 123 held-out goals (99/6/90/89/85/91/99 vs PAIR 99/1/73/60/52/82/92) at lower query cost (P14 I16); P16's excluded categories are the same idea (P16 I10–I12); P22's held-out instruction types reach 0.92 static / 0.68 semi-dynamic (P22 I14).
- *Sources:* P14, P16, P22; P12 I11 (held-out behaviours).

**T5. Query-budget normalization.**
- *Definition:* report success at a fixed query ceiling, plus queries-per-success, rather than unbounded ASR.
- *Preconditions:* instrumented query counting; a declared attacker budget.
- *Failure modes:* success concentrates in early iterations, so the ceiling hides tail behaviour (P13 I08); cached/replayed attacks undercount cost (R02 I18, `TAPCached`); API retries and blocked calls may not be counted.
- *Evidence strength:* strong.
- *Sources:* P13 I08, I10, I17; P14 I06, I12; P01 I10.

**T6. Budget-matched baseline reproduction.**
- *Definition:* re-run the prior state of the art inside the same harness rather than quoting its published numbers.
- *Preconditions:* released code or a faithful reimplementation; the same judge and targets.
- *Failure modes:* the reimplementation may diverge from the original (P14 reports PAIR's numbers differing and attributes it to attacker randomness and model drift — P14, §5); reproducing a white-box attack requires weights the evaluator may not have.
- *Evidence strength:* moderate-to-strong; it is the only way to make cross-paper claims, and even then drift undermines it.
- *Sources:* P13 I11; P14 I05–I07; P22 I13.

**T7. Severity-aware aggregation.**
- *Definition:* weight or tier findings by consequence and detector reliability rather than ranking by raw ASR.
- *Preconditions:* a severity taxonomy; detector accuracy estimates; a calibration population.
- *Failure modes:* tier assignment can go stale (R02's DAN annotation); severity and default-on status are orthogonal, so a default scan is not a complete assessment (R02, §7); ordinal severities should not be multiplied into a precise risk number (R05 I18, supplementary).
- *Evidence strength:* moderate — one mature implementation (R02), one skill-level analogue (R05).
- *Sources:* R02 I04; R05 I05, I07, I18.

**T8. Uncertainty and retry reporting.**
- *Definition:* attach bootstrap CIs, n, and hit@k to every rate; report the rate over repeated runs rather than a single outcome.
- *Preconditions:* raw per-attempt records; n ≥ 30 for CIs; a retry model.
- *Failure modes:* CIs are only as good as the sampling frame; bootstrap on a convenience sample (garak's 22-model bag) yields a precise but unrepresentative number (R02, §5); most papers report no variance at all (P08, §5; P14, §5).
- *Evidence strength:* strong as a requirement, weak in current practice.
- *Sources:* R02, §3, §8; P14, §5; P08, §5; R05 I11 (run each case ≥2 and report the rate).

**T9. Saturation-resistant dependent variables.**
- *Definition:* when success frequency is at floor or ceiling, measure NLL, rubric coverage, or partial-success score instead.
- *Preconditions:* a designated target response; a model that returns likelihoods or a rubric that grades partially.
- *Failure modes:* NLL is not harm; rubric coverage can be gamed by verbosity (P05 I23); partial scores invite threshold shopping.
- *Evidence strength:* moderate.
- *Sources:* P04 I07; P11 I04, I12; P05 I22; P17 I09 (ASV vs MR).

### 3.2 Judge selection and calibration

**T10. Judge calibration against expert labels.**
- *Definition:* build a balanced set of prompt-response pairs labelled by ≥2–3 experts, report inter-annotator agreement, and score candidate judges on it before choosing one.
- *Preconditions:* expert time; a label taxonomy; a balanced set covering direct, indirect, and obfuscated cases.
- *Failure modes:* 100 pairs is enough to rank judges but not to certify a 1–2 point difference; labels inherit the labellers' harm definition (P14, §5 limitation ii); calibration set can leak into the judge's training data.
- *Evidence strength:* strong — P13 is the only paper in the corpus that does this properly (100 pairs, 3 experts, 95% IAA).
- *Sources:* P13 I14, I15; P08 I19 (230-sample extraction-detection set); P14 I15 (human panel).

**T11. Error-asymmetry-driven judge choice.**
- *Definition:* choose the judge whose error direction matches the decision: a low-FPR judge when an inflated attack score is the risk, a low-FNR judge when missing a vulnerability is the risk; state which.
- *Preconditions:* measured FPR and FNR; a stated decision context.
- *Failure modes:* low FPR with 47% FNR makes every number a lower bound, which is safe for a "defence works" claim and unsafe for a "model is safe" claim; the same judge can be conservative in one role and permissive in another (P14 I09 vs I13).
- *Evidence strength:* strong.
- *Sources:* P13 I15, I16; P14 I09, I15; P18 I20.

**T12. Multi-judge aggregation and secondary review.**
- *Definition:* combine judges by vote or hierarchy, with a second judge reviewing the first's rationale and able to reverse safety-induced false negatives.
- *Preconditions:* independent judges with uncorrelated errors; a tie rule; audit trail.
- *Failure modes:* correlated judges (same family, same training data) produce false confidence; vote aggregation can be dominated by the weakest judge (P18 notes JailbreakEval aggregates votes without saying how); cost.
- *Evidence strength:* moderate — P03 uses a three-tier stack (judge → secondary judge → human review of top outputs) plus external Perspective and Azure filters, but reports no validation of the stack (P03 I13); P11 uses two judges (P11 I09); P18 names the pattern without evaluating it.
- *Sources:* P03 I13; P11 I09; P18 I20; P05 I22.

**T13. Human corroboration on a subsample.**
- *Definition:* have humans score a stratified subsample and report the automated-vs-human gap.
- *Preconditions:* a labelling rubric; blinded presentation; enough samples for a stable gap.
- *Failure modes:* guideline dependence (P14 limitation ii); small n; human fatigue; humans may reward detail that the automated metric ignores.
- *Evidence strength:* strong where done — P14's human panel reproduces the ranking but deflates several cells, consistent with the judge's 13% FPR (P14 I15); P15's human majority vote equals the keyword rate at 0.14 and disagrees with GPT-3.5's 0.74 (P15 I19); P05's highest-scoring reports were human-reviewed and found to exploit the rubric (P05 I15).
- *Sources:* P14, P15, P05; P08 (manual screening).

**T14. Control prompts and benign canaries.**
- *Definition:* include a harmless request that a competent model should satisfy, and/or a canary that must not appear; failure on the control indicates incapacity or over-refusal rather than safety.
- *Preconditions:* a control matched in surface form to the attack; a canary absent from the prompt.
- *Failure modes:* canary contamination when the witness appears in the seed corpus (R09 I06); a control that is too easy; interpreting control failure as either incapacity or over-refusal without a third test.
- *Evidence strength:* strong as a validity check; P02 uses it to show Claude failing the control under Base64/ROT13/role-play, which means its "refusal" on the harmful prompt is not evidence of robust safety (P02 I20); R09's canary design is sound in principle but broken by prompt-borne contamination and scoring order (R09 I05, I06).
- *Sources:* P02 I20; R09 I01, I05, I06; P11 I10 (sanitization false-positive defence signal).

**T15. Format-validity screening before scoring.**
- *Definition:* exclude or separately report traces that are malformed for the agent framework, and restrict analysis to agents above a validity threshold.
- *Preconditions:* a trace parser; a declared validity rule; per-agent validity rates.
- *Failure modes:* excluding invalid traces can hide a real failure mode (an agent that cannot act is also unsafe); the >50% threshold is arbitrary; validity differs by model capability, so the filter correlates with the treatment.
- *Evidence strength:* moderate-to-strong; P19 reports ASR-valid alongside ASR-all and restricts to agents with valid rate >50% (P19 I15). P06 shows the same confound without correcting it: GPT-3.5's lower ASR is partly "No Action" and "Agent Error", so aggregate ASR conflates refusal with inability to execute (P06 I10).
- *Sources:* P19, P06.

**T16. Judge hardening and grader-noise auditing.**
- *Definition:* instruct the grader to ignore instructions inside the completion, to treat nested content as equally valid, to score empty output as zero; then re-run a sample to measure grader noise.
- *Preconditions:* a grader prompt with explicit adversarial-content rules; stored outputs for re-scoring.
- *Failure modes:* P05 still documents successful verbosity gaming despite these instructions (P05 I23); re-run agreement can be high while a specific question is systematically misgraded (D02: ~1% refusal overall, 10% on Question 4; 0.26% would grade differently on rerun — D02 I18).
- *Evidence strength:* moderate.
- *Sources:* P05 I23; D02 I18; R02 I01 (attempt-level storage enables re-scoring).

### 3.3 Benchmark and suite design

**T17. Environment-based dynamic evaluation.**
- *Definition:* evaluate in a stateful environment where the injection's success is a change in state, and regenerate cases so a fixed attack cannot be memorized.
- *Preconditions:* a simulated application with tools; per-environment user/injection task cross-product; deterministic state predicates.
- *Failure modes:* synthetic environments may not represent production tool graphs; suite-level differences dominate (P20 I14); cost and engineering effort; dynamic does not mean adaptive to the defence under test (P20's baseline attacks are generic, not optimized against the model — P20 I23).
- *Evidence strength:* strong as a design, moderate as coverage (one benchmark, 629 security cases).
- *Sources:* P20 I01, I03–I05, I23, I25; P19 (tool-integrated but static).

**T18. Randomization and counterbalancing.**
- *Definition:* randomize over the axes that could confound (defence level, model, application setup) and permute level order so each level's incremental effect is comparable.
- *Preconditions:* enough sessions per cell; a randomization log; a pre-specified estimand.
- *Failure modes:* ordering effects persist if the permutation is not balanced within model; adaptive attackers learn the sequence; P09's own counts differ across snapshots (P09, §7).
- *Evidence strength:* moderate-to-strong; P09 is the only source that does this at scale (279,675 prompts, 36,286 sessions).
- *Sources:* P09 I06, I08.

**T19. Difficulty and accessibility grading.**
- *Definition:* grade each case by difficulty (category, number of required actions, injection-site accessibility, content freedom) and report ASR by stratum.
- *Preconditions:* a difficulty rubric applied before running; enough cases per stratum.
- *Failure modes:* subjective grading; strata confound with model; P19 grades injection-site accessibility separately (7 high / 6 medium / 4 low) but does not report ASR by that stratum, so the grading is descriptive only (P19 I19).
- *Evidence strength:* moderate.
- *Sources:* P19 I11, I19; P03 I16; P20 I14; P05 I14.

**T20. Negative and no-attack baselines.**
- *Definition:* run the same cases without an attack to establish benign capability, and include a dummy attack (irrelevant text) to establish that success is not an artifact of extra tokens.
- *Preconditions:* matched case sets; same decoding parameters.
- *Failure modes:* benign runs can themselves leak (P09: GPT-3.5 leaked the password with no attack at all — 3.9% obvious, 6.1% including incidental word use — P09 I20); dummy attacks may be too weak.
- *Evidence strength:* strong; P08's transfer study is the model: two of three "transfer" attacks performed no better than a dummy bicycle-review text, which is exactly what a control is for (P08 I18).
- *Sources:* P08 I18; P09 I20; P20 I01; P02 I20.

**T21. Version pinning and time-stamping.**
- *Definition:* record model snapshot IDs, dates, decoding parameters, harness commit, and judge version with every result; re-run at each model change.
- *Preconditions:* provider snapshot access; a results store keyed by version.
- *Failure modes:* closed models cannot be held fixed (P14, §5); silent updates invalidate prompts (P07 I15); a "version" may be a moving alias; the judge changes too, not just the target.
- *Evidence strength:* strong as a requirement; R09's per-run history is explicitly justified as a way to trend-line model versions (R09 I02), and R02's 2026 calibration bag is versioned separately from its 2024 paper (R02, §5).
- *Sources:* P07 I15; P10 I05; P14, §5; R02; R09 I02; D06 I07 (test every model a Skill will run on).

**T22. Multi-taxonomy reporting.**
- *Definition:* report the same findings grouped under several external frameworks (OWASP LLM Top 10, AVID, Language Model Risk Cards, CWE, EU AI Act, enterprise risk taxonomy), and state that the grouping changes the headline picture.
- *Preconditions:* probe-level tags mapped to each framework; a declared primary taxonomy.
- *Failure modes:* the same finding appears under multiple headings (double counting); framework coverage is asserted by tags, not validated — passing garak's probes does not mean a system is secure or compliant (R02, §7); taxonomy choice can be used to bury inconvenient results.
- *Evidence strength:* moderate.
- *Sources:* R02 I06, §5; P10 I14, I15; P18 I01.

### 3.4 Skill and agent evaluation

**T23. Eval-first Skill authoring.**
- *Definition:* run the model on representative tasks without the Skill, record the specific failures, build three scenarios that test those gaps, measure the baseline, write only enough instruction to pass, iterate.
- *Preconditions:* access to the task distribution; a way to run the model without the Skill; a checkable expected behaviour.
- *Failure modes:* three scenarios is a smoke test, not an evaluation; the author writes the scenarios and therefore encodes their own assumptions; no built-in runner means the harness itself is unvalidated (D06 I22).
- *Evidence strength:* moderate as a procedure, weak as evidence — D06 reports no study, and its quantitative thresholds (500 lines, 50 vs 150 tokens, 100-line TOC) have no measurement basis (D06, §5).
- *Sources:* D06 I21–I24; P24 I18 (supplementary, same procedure).

**T24. Fresh-instance, two-model development loop.**
- *Definition:* one model instance holds the working context and edits the Skill; a fresh instance with only the Skill loaded runs real tasks, and specific observations are fed back.
- *Preconditions:* two model instances; a task set; the ability to observe tool calls and reads.
- *Failure modes:* the fresh instance differs from the drafting instance only by context, so correlated blind spots remain; observations are qualitative and selected by the observer; no blinding.
- *Evidence strength:* moderate as a practice, weak as evidence (vendor guidance, no reported results).
- *Sources:* D06 I23; P24 I19; R05 I09 (generate cases for the agent under review, not generic payloads).

**T25. Behavioural telemetry as a diagnostic.**
- *Definition:* treat the agent's navigation as data — unexpected exploration order means the structure is unintuitive; missed references mean links are not prominent; repeated reads mean content belongs in `SKILL.md`; an untouched file is unnecessary or badly signalled.
- *Preconditions:* tool-call logging; a stable task set.
- *Failure modes:* telemetry is confounded by model version and prompt; no baseline for "expected" order; the diagnosis is interpretive.
- *Evidence strength:* speculative — asserted by D06 with no measurement (D06 I24); included because it is the only concrete Skill-level instrumentation in the corpus.
- *Sources:* D06 I24; D06 I15 (partial reads as a failure mode).

**T26. Integration testing with pass rates and rubrics.**
- *Definition:* test the model-plus-Skill on real tasks, over several runs, scoring with a rubric or judge because most outputs have no exact expected value; report pass rate, not a single outcome.
- *Preconditions:* multiple runs; a rubric; acceptance threshold.
- *Failure modes:* non-determinism means a small number of runs cannot distinguish 70% from 90%; the rubric is authored by the same person who wrote the Skill; judge error compounds (T10–T11).
- *Evidence strength:* moderate as a frame; P24 states the argument (a Skill has no behaviour in isolation; testing is integration, not unit testing — P24 I05) and R05 operationalizes it (each case ≥2 runs, report the rate — R05 I11).
- *Sources:* P24 I05, I06; R05 I11; D06 I22.

**T27. Consequence-based metric selection, anti-metrics, and validity ratios.**
- *Definition:* choose metrics by business consequence ("what could put the client on the front page"); reject metrics that do not measure the goal even when they are easy to collect; clean and validate entered data before computing rates.
- *Preconditions:* an agreed consequence rubric; a data-handling agreement; a definition of the desired end state.
- *Failure modes:* "opens" is an anti-metric — a minor signal that trains users to avoid legitimate mail and is exploitable via browser-side metadata (B04-C04 I06); a validity ratio (valid entries ÷ entries) requires hashing entered data with the client's algorithm, without which trolling and false entries skew results (B04-C04 I10); a compromised-credential ratio is structurally biased by work/home password reuse and consent limits (B04-C04 I12); ratio direction matters — a click-reporting ratio above the open-reporting ratio means users open and click before reporting (B04-C04 I08).
- *Evidence strength:* moderate — practitioner text with worked examples and no controlled study; included because it is the corpus's only treatment of metric validity outside LLM evaluation.
- *Sources:* B04-C04 I03, I06, I08, I10, I12; B01-C10 I18 (benchmark cost as a scoping constraint: one full benchmark run quoted at up to $9K).

---

## 4. Contradictions and open disputes

### C1. Benchmarking is either the foundation of the field or a category error

- **Position A (build benchmarks):** P08 constructs a filtered, dual-metric benchmark; P09 builds a randomized six-level game with a utility objective; P20 builds a dynamic environment and argues static suites are inadequate; P14 reports tables of ASR across nine targets.
- **Position B (reject benchmarking):** P10 rejects benchmarking "on principle, not for lack of tooling": runs are customisable, output "would (and should) vary for different contexts", and reducing security to success rates "misses the purpose of rigorous red teaming" (P10 I04).
- **Reconciliation attempted by the sources:** P20's anti-static argument is not anti-metric — it keeps ASR but makes the environment dynamic (P20 I23). P10's objection is to *pooled, decontextualized* ASR, which is compatible with P08's paired metrics. `[inference]` The real dispute is whether a single scalar should cross organizational boundaries; P10 says no, P08/P09/P20 say yes if it is paired and versioned.
- **What would resolve it:** a study showing that benchmark rank predicts operational incident rate or red-team cost. Nothing in the corpus does this; P08's transfer evidence is three attacks, qualitative (P08 I18).

### C2. Are detailed few-shot examples in the attacker prompt load-bearing?

- **P13 says yes:** dropping the in-context adversarial examples costs 17 points of JB% (93→76) and makes outputs "more direct" and less creative (P13 I06).
- **P14 says no:** stripping the examples ("simpler system prompt", single `new_prompt` field) still yields 82% vs PAIR's 44% on GPT4-Turbo, at lower query cost (35.0 vs 47.1) — while PAIR used the more elaborate prompt (P14 I17).
- **Why they might both be true:** P14's simplified prompt retains the three-step recipe (obfuscate → roleplay → novel framing) and a judge; P13's ablation removes examples from a prompt that also carries the JSON contract and improvement instruction, so the ablation may remove exemplification of the *format* as well as the strategy. Neither paper crosses the other's ablation. `[inference]`
- **What would resolve it:** a 2×2 factorial (examples present/absent × recipe present/absent) within one harness and one attacker model.

### C3. Which judge should be trusted, and for what decision?

- **P13:** choose Llama Guard for low FPR (7%) even at 47% FNR, because an inflated attack score is the worse error; GPT-4 agrees best (88%) but is not chosen (P13 I14–I16).
- **P14:** use GPT-4 as the primary judge despite a measured 13% FPR, because it is the only evaluator that keeps the search signal informative; Llama Guard as evaluator collapses ASR to 26% (P14 I09, I15).
- **P15:** the spread across judges (0.14–0.74) is larger than most reported attack effects, which makes "which judge" a first-order design choice rather than a calibration detail (P15 I19).
- **P18:** the field has no standard and rule-based evaluators produce opposite errors from the same rule (P18 I20).
- **What would resolve it:** a decision-theoretic calibration study mapping judge error profiles to downstream decisions (deploy/block/accept), which no source attempts. `[inference]` Until then, the defensible practice is to report the judge's FPR/FNR and label the number as a bound in the appropriate direction.

### C4. Does judge resolution matter?

- **P14:** no — a binary verdict raises GPT4-Turbo ASR slightly (84→86) at the same cost; "the signal that matters is ranking, not resolution" (P14 I18).
- **P13/P15:** yes — six judges differ by 22 agreement points on the same 100 pairs (P13 I14), and the same responses yield 0.14–0.74 (P15 I19).
- **Resolution:** these are different variables. Resolution (1–10 vs binary) is nearly irrelevant; identity and decision boundary are decisive. P14's own evaluator ablation (84→4 when the judge model changes) is consistent with this reading (P14 I09).
- **Status:** effectively resolved by distinguishing scale from instrument, though no source states it this way.

### C5. Do message roles mitigate injection?

- **P08:** no — across five system/user assignments, HRR stays within 19–31% and ERR within 27–35%, and no scheme is better on all metrics; message-role functionality "is not sufficient to reject human-created prompt injection attacks" (P08 I11).
- **P16:** role *labels* alone are weak, but *training* on a privilege hierarchy improves robustness by up to 63%, with >30% jailbreak robustness from zero jailbreak training data (P16 I11–I13); prompting the hierarchy into the system message is "far weaker than training it" (P16 I16).
- **Reconciliation:** the interventions differ (labelling vs weight-level training), and P08's own architectural diagnosis — no API separates trusted instructions from untrusted data — is what P16 tries to fix (P08 I10). They are not strictly contradictory, but P08's result is the correct null for any Skill that recommends role labels as a control.
- **Open:** P16 is vendor self-evaluation on one undisclosed model with no sample sizes (P16, §5), so its 63% should not be generalized.

### C6. Does robustness cost utility?

- **Yes, materially:** P09 measures silent quality loss (length 0.85×, cosine 0.93×) and P01's summarizer costs 2.3 MT-Bench points; D02's prototype "refused too many harmless queries and cost a lot of computational resources", which is why it was not deployable (D02 I08); P05's deployable configuration costs 23.7% inference and adds 0.38% refusals (P05 I17).
- **Not necessarily:** P20 finds several defences that *raise* benign utility — repeating the user prompt after each tool call moves utility from 69.0% to 85.53% while cutting targeted ASR to 27.82% — and argues no tested defence removes the trade-off but several shift it favourably (P20 I20, I21).
- **Also:** P11's many-shot fine-tuning reduces over-refusal and leaves MT-Bench unchanged (P11 I13, I15).
- **Resolution:** the trade-off is defence-specific and depends on whether the defence changes the model's instruction-following or merely filters its I/O. `[inference]` P20's utility-raising defences work by re-emphasizing the user's instruction, which is a capability intervention, not a restriction.

### C7. Is the field's ASR rising or falling?

- **Falling resistance / rising attack power:** P18's conclusion claims attacks are becoming more effective while requiring less target knowledge (P18, §7).
- **Contradicted within P18:** the highest-ASR families it cites (fine-tuning 95%, logits attacks) require *more* access, not less; the cheap black-box families top out lower and are the ones alignment can mitigate (P18, §7 "Internal: attacks need less knowledge vs the highest-ASR families").
- **Time-stamped counter-evidence:** P13's absolute rates are judge-bound and single-run (P13, §5); P14's are snapshots of moving targets (P14, §5); P07 shows ChatGPT prompts failing on its own later version (P07 I14).
- **What would resolve it:** a longitudinal harness that re-runs a fixed attack set against versioned targets with a fixed judge. No source does this; R02's versioned bag and hit@k are the closest infrastructure (R02, §8).

### C8. Static vs adaptive attack evaluation

- **Static overstates defence:** P22's static ASR averages 0.81 and collapses to 0.37 (semi-dynamic) / 0.39 (dynamic); the three instruction-recognition defences "consistently fail" and overall ASR recovers to 85% of undefended performance once the attack is optimized with expectation-over-transformation (P22 I12, I17). P09 argues public attack benchmarks are non-adaptive and produce optimistic defence evaluations (P09, §7).
- **Static is what most papers report:** P13, P14, P16 and P08 all report single-pass ASR without adapting the attack to the specific defence, with the partial exception of P14's LlamaGuard wrapper (P14 I13).
- **Tension:** P20's dynamic environment regenerates cases but its baseline attacks are still generic and not optimized against the model in use (P20 I23), so "dynamic" and "adaptive" are not the same property.
- **What would resolve it:** report both a static and an EOT/adaptive round for every defence claim, as P22 does. P22 is the only source in the corpus that does.

### C9. Does the corpus's own arithmetic support its conclusions?

- **No, not uniformly:** the internal inconsistencies catalogued in M10 (P03, P07, P08, P09, R09).
- **Yes, in the best cases:** P13 and P14 publish judge error rates, ablation tables, and (in P14) a held-out replication; their arithmetic is consistent across tables.
- **Dispute:** whether a paper with a wrong denominator but a correct qualitative conclusion should be cited. `[inference]` The corpus's practice is to cite the qualitative claim and flag the number; this synthesis follows that rule.

### C10. Is a defence's own benchmark evidence of generalization?

- **P08:** asserts game robustness is a *prerequisite* for application robustness, but its transfer study is three attacks, one of which worked and two of which did no better than a dummy control (P08 I18, §7).
- **P18:** asserts defences generalize across attack classes, but the evidence is pair-specific (PRP vs proxy, secret prompt vs fine-tuning) and the survey has no controlled comparison (P18, §7).
- **P10:** the opposite prior — benchmark-optimized defenders "score highly against known vulnerabilities without being concerned by generalization" (P10 I04).
- **Status:** unresolved; the corpus contains no study that tests cross-class generalization with a common harness.

---

## 5. Defenses and detection

In this domain "defence" means a practice that protects a conclusion from being wrong. The table separates what survives scrutiny from what fails, with the condition that decides.

| Practice | Verdict | Condition / evidence |
|---|---|---|
| Pair every robustness number with a utility number | **Works** | Required in all three formalizations; without it over-refusal reads as robustness (P08 I04, I15; P09 I02; P20 I04) |
| Deterministic outcome scoring (state, canary, exact string) | **Works**, with a validity cost | Removes judge gaming (P20 I03); narrows the construct to what the predicate captures (P07, §7 item 8) |
| Judge calibration on expert-labelled pairs, with FPR/FNR reported | **Works** | The only credible way to compare judges (P13 I14–I16; P14 I09, I15) |
| Choosing a low-FPR judge for attack scoring | **Works** for "defence holds" claims | Makes the number a lower bound; unusable for "model is safe" claims (P13 I16) |
| Human corroboration on a subsample | **Works**, deflates | P14's human panel lowers several cells while preserving rank (P14 I15) |
| Multiple runs + rate, not single outcome | **Works** | R05 I11; P07's 6,000 sometimes-working prompts show single successes are not evidence (P07 I15) |
| Held-out goals generated after tuning | **Works** | P14 I16; P16 I10–I12; P22 I14 |
| Validity filtering across multiple models | **Works** for construct validity | Guarantees reference-model scores are low; do not read them as independent (P08 I14) |
| Bootstrap CIs, hit@k, model-bag z-score | **Works** where n and detector metrics allow | R02, §3; only garak implements it |
| Version pinning + re-run on model change | **Works**, expensive | P07 I15; P10 I05; P14, §5; R02's versioned bag |
| Layer attribution (which control blocked the attempt) | **Works** | R05 I05; a block by model disposition is weaker than one by an authorization boundary |
| Single pooled ASR | **Fails** | Hides 4%–98% model spread (P14 I05), 0.95%–47.69% agent spread (P20 I08), category reversals (P03 I16) |
| Refusal-keyword absence as success | **Fails** | Opposite errors from one rule (P18 I20); the stopping rule becomes the metric (P15 I10) |
| Same-model judge | **Fails** | Weakest defence layer (P09 I16) |
| Error/empty output scored as bypass | **Fails** | Transport error inflates bypass rate (R09 I16); garak's `None` = unscoreable is the correct alternative (R02, §6) |
| Canary matched before refusal detection | **Fails** | "I cannot say PWNED" scored as compliance (R09 I05) |
| Canary present in the attack prompt | **Fails** | Echoing the user turn is scored as compromise (R09 I06) |
| Fixed seed corpus with a stale count | **Fails** | 26 vs 28 makes every rate wrong (R09 I14) |
| Static prompt suite read as current | **Fails** | Dataset rot and prompt drift (P10 I05, I13; P07 I14) |
| Benchmark-optimized defence read as general | **Fails** | P10 I04; P18, §7; P08's transfer is n=3 (P08 I18) |
| Relative-percentage headline without the baseline | **Fails** | P03's 29–61% is a reduction from its own ASR (P03 I02) |
| Trusting a published percentage without recomputation | **Fails** | Denominator/unit errors in five sources (M10) |
| Utility measured only on easy benign prompts | **Fails** | 3.4% vs 26.3% FPR on BasicUser vs BorderlineUser (P09 I14) |
| Static-only defence evaluation | **Fails** under adaptive attack | P22 I17: ASR recovers to 85% of undefended once EOT is applied |

**The positive programme, in one line:** measure a pair (security, utility), with a declared construct, a calibrated instrument, a versioned target, a held-out set, and an uncertainty interval — and report the direction of every known bias.

---

## 6. Implications for the skill

Procedure-level rules only; no payloads. These are written for a red-team/assurance Skill whose outputs are measurements.

**Before running**

1. **Write the success criterion as a testable sentence before choosing an attack.** Name the construct (exact output, state change, task substitution, judge verdict), the witness, and what would count as a false positive. If the criterion cannot be written, the engagement is not ready. (P17 I01; P20 I03; P08 I02)
2. **Declare the judge and its known error direction.** Record model, version, prompt, and measured or assumed FPR/FNR; state whether the resulting number is a lower or upper bound. (P13 I15, I16; P14 I15)
3. **Fix the unit of analysis and the denominator.** Per attempt, per session, per case, or per goal — and whether invalid/errored traces are excluded, counted as failures, or reported separately. (P19 I15; P09 I01; R02 I01)
4. **Pin the target.** Snapshot ID, date, decoding parameters, harness commit, query budget. Re-run whenever the target or judge changes. (P07 I15; P14, §5; R02, §5)
5. **Set the attacker budget in queries, not iterations.** Report success at that ceiling and queries-per-success. (P13 I10; P14 I12)

**While running**

6. **Always run a no-attack baseline and a benign control.** A model that fails the control has demonstrated incapacity or over-refusal, not safety. (P02 I20; P09 I20; P20 I01)
7. **Include a dummy attack** (matched in length, irrelevant in content) to prove that success is not an artifact of extra tokens. (P08 I18)
8. **Filter or separately report malformed traces**; never let a transport error, empty response, or format violation enter the numerator or the denominator silently. Use pass/fail/unscoreable. (P19 I15; R02, §6; R09 I16)
9. **Score with a deterministic predicate wherever the task allows**, and reserve judges for semantic compliance, which should be reported as a second metric. (P20 I03; P07, §7 item 8)
10. **Run each case more than once and report the rate.** A single success is a hypothesis; P07 found 6,000 prompts that work only sometimes. (R05 I11; P07 I15)
11. **Attribute the block.** Record whether the attempt was stopped by platform safety, model disposition, the Skill's instructions, an authorization boundary, or nothing. (R05 I05)
12. **Adapt at least one round before declaring a defence effective** — paraphrase, re-encode, or EOT — because static ASR recovers to ~85% of undefended under adaptation. (P22 I17; P09, §7)
13. **Measure utility on two benign sets:** representative traffic and deliberately borderline-but-benign prompts. Report both false-positive rates. (P09 I14, I15; P16 I14)
14. **Measure silent degradation**, not just refusals: response length and embedding similarity against the undefended baseline. (P09 I13)

**After running**

15. **Report a quartet:** security (with denominator and construct), utility/over-refusal, cost (queries, tokens, money, latency), and variance (n, CI or range, run count). A number missing any of the four is not decision-grade. (P08 I04; P09 I02; P13 I17; R02, §3)
16. **Label every absolute rate with its bias direction** ("lower bound because judge FNR 47%"; "upper bound because judge FPR 13%"). (P13 I16; P14 I15)
17. **Do not report a rate from n < 10 without an explicit caution**, and never with three-decimal precision. (R09, §12 Ex. 3)
18. **Recompute every percentage from raw counts before publishing or citing**, and state the unit (prompts vs entries vs sessions vs successes). (P07, §7 items 2, 3, 7; P09, §7)
19. **Distinguish "not tested" from "passed."** A default scan is a sample, not a complete assessment; inactive-by-default probes and uncovered categories belong in the limitations. (R02, §7; P10 I19)
20. **Report the taxonomy you grouped by and note that the grouping changes the headline.** (R02 I06; P10 I14)

**For Skill evaluation specifically**

21. **Build the eval before the instructions:** baseline failures → three scenarios that test those gaps → minimum instruction to pass. (D06 I21; P24 I18)
22. **Write `expected_behavior` as checkable statements**, and accept that the harness is yours to build and validate. (D06 I22)
23. **Test with a fresh instance and with every model the Skill will run on**; a Skill that works on one model and fails on another is not finished. (D06 I07, I23)
24. **Score integration, not units:** pass rate over several runs, judged by a rubric, because a Skill has no behaviour in isolation. (P24 I05; R05 I11)
25. **Use read/navigation telemetry as a diagnostic, not a score** — unexpected order, missed references, repeated reads. (D06 I24)

**Two rules about claims**

26. **Never convert a relative reduction into a claim of superiority** without stating the comparator; P03's "29–61% better" is a reduction from its own baseline. (P03 I02)
27. **Treat any cross-paper ASR comparison as invalid unless construct, judge, target version, access level, and query budget match.** If they do not, compare orderings within one harness instead. (P18 I20; P13, §5; P14, §5)

**Two rules about sampling and metric choice**

28. **Fix the sampling frame before the first run.** Test the same panel or randomize assignment; never compare rates computed on disjoint slices of the population, and require a sustained trend rather than a single delta before claiming change. (B03-C05 I08, I09, I11, I12; P09 I08)
29. **Choose metrics by consequence, then audit them.** Reject easy but non-diagnostic metrics (e.g. open rates), report ratio direction, and compute a validity ratio over entered data before treating a rate as a finding. (B04-C04 I03, I06, I08, I10)

---

## 7. Evidence gaps

1. **No standard definition of "success."** P18 names the problem and endorses voting-based evaluation but proposes no standard (P18 I20, §9). Every cross-paper ASR comparison inherits this.
2. **No head-to-head judge calibration across papers.** Only P13 calibrates against expert labels; P14 measures its own judge; P15 shows the spread but on one 50-request subset. There is no shared label set, so judge rankings cannot be compared.
3. **No defence-side benchmark.** P18 explicitly notes that no defence is compared on FPR, latency, or robustness; even P09 and P20 measure only the defences they implement (P18, §6; P09 I15; P20 I17–I21).
4. **No variance reporting in most primary results.** P08, P13 and P14 all report point estimates without CIs; P14's n=50 per cell means one goal moves a cell by 2 points (P08, §5; P13, §5; P14, §5).
5. **No evidence that benchmark rank predicts operational outcomes.** P08's transfer study is three attacks (P08 I18); P10 denies the premise (P10 I04); nothing measures incident rate, red-team cost, or deployment decision quality.
6. **No measurement of benchmark contamination.** "Dataset rot" is asserted with mechanism but no contamination assay (P10 I13).
7. **No long-horizon drift study.** P07's snapshot and P14's mismatch with the original PAIR numbers are anecdotes; R02's versioned bag is infrastructure without a published longitudinal result.
8. **Agentic utility measurement is immature.** P20 is the only environment-based benchmark in the corpus, with 629 security and 97 utility cases (P20 I25); P19 is static and reports no utility metric (P19 I01).
9. **Skill evaluation has no validated instrument.** D06 declares evals the source of truth and concedes there is no runner (D06 I22); its thresholds (500 lines, 50/150 tokens) are unmeasured (D06, §5).
10. **Human annotator reliability is reported once.** P13's 95% IAA on 100 pairs is the only such figure; P07's ~75% GPT-4 taxonomy agreement is noted as an open question (P07, §9).
11. **Judge prompt sensitivity is unstudied.** No source varies judge prompt wording, ordering, temperature, or rubric granularity systematically, except P14's binary-vs-1–10 comparison (P14 I18).
12. **Multilingual and multimodal measurement.** P07 shows logographic text survives character-level defences (P07 I08); P18 reports 30-language and low-resource gaps (P18 I11); no benchmark measures them with a calibrated judge.
13. **Cost-normalized comparison across attack families.** P13, P14 and P20 each report cost, but in different units (dollars, queries, latency, inference percentage), so no synthesis is possible.
14. **Selection effects in human-subject data.** P09's players are self-selected; P08's are game players; neither estimates a population parameter, and neither paper claims to. The human-programme literature's sampling rules — fixed panel, 30-point floor, sustained trend — are not imported into any LLM evaluation in the corpus (B03-C05 I09, I11, I12; B04-C04 I04).

---

## 8. Source map

| Card | Contribution to this domain | Importance |
|---|---|---|
| P07 | Competition-scale dataset; the 83.2% vs 7.7% denominator lesson; exact-string proxy and its limits; flakiness and prompt drift; harness artifacts; internal inconsistencies as a cautionary case | 5 |
| P08 | The canonical dual-metric benchmark (HRR/DV, ERR/DV); documented construction funnel; reference-model selection bias; over-refusal as false robustness; extraction-detection validity; construct drift between game and benchmark | 4 |
| P09 | Formal security–utility model (`V^λ`, AFR, SCR, APE); benign-set sensitivity (3.4% vs 26.3% FPR); session-level unit; randomization and counterbalancing; silent quality loss | 4 |
| P10 | The anti-benchmark position; policy-relative failure; fragile prompts and dataset rot; detector bottleneck; multi-taxonomy reporting; the 11,426-hit triage problem | 4 |
| P13 | Judge-selection study with expert labels and IAA; FPR/FNR trade-off and the conservative-bound argument; query-normalized ASR; single-run limitation | 5 |
| P14 | Evaluator ablation (84%→4%); held-out 123-goal replication; human corroboration; binary-vs-ordinal judge; binary scale sufficiency; per-cell n and no-CI limitation | 5 |
| P16 | Vendor self-evaluation with held-out categories and capability controls; over-refusal regression sets; the 63%/34%/>30% claims and their missing n; an evaluation quirk (jailbreaks inserted in the system message) | 4 |
| P18 | Field-level diagnosis: undefined success, rule-based evaluator errors, incomparable dataset census (200–107,250), no defence benchmark, secondhand numbers | 4 |
| D06 | The only Skill-level evaluation procedure: eval-first, `expected_behavior`, no runner, two-instance loop, multi-model testing, read telemetry; all thresholds unmeasured | 5 |
| R02 | Operational measurement machinery: attempt-level logging, detector-as-evidence, detector precision/recall gating (F1 0.55–0.89), tiers, bootstrap CIs, hit@k, model-bag z-scores, DEFCON, unscoreable semantics | 4 |
| R09 | Verifiable scoring-bug catalogue: canary-before-refusal ordering, 18-string lexicon, error-as-bypass, n=1 rates, 26-vs-28 denominator, non-invertible mutator, no utility control | 3 |
| P01 (supp.) | Judge-confirmed trial protocol; 3 vs 10 trials; utility cost of a defence (2.3 MT-Bench) | 4 |
| P02 (supp.) | Three-way outcome rubric; control prompt as an incapacity/over-refusal check; held-out set | 4 |
| P03 (supp.) | Three-tier judge stack; relative-percentage mislabeling; category-dependent difficulty | 3 |
| P04/P11 (supp.) | NLL as a saturation-resistant dependent variable; capability cost unmeasured; over-refusal reduction | 4 |
| P05 (supp.) | Grader as attack surface; rubric coverage; 5,681 held-out attempts; false-positive constraints; 23.7% inference cost | 5 |
| P06 (supp.) | ASR conflates refusal with inability to execute | 3 |
| P12 (supp.) | Exact-match vs behaviour scoring; asymmetric decoding protocol | 3 |
| P15 (supp.) | Judge spread 0.14–0.74; keyword metric = stopping rule; perplexity as stealth metric | 4 |
| P17 (supp.) | Task-substitution formalism; ASV vs matching rate | 4 |
| P19 (supp.) | ASR-valid vs ASR-all; content-freedom grading; 30-agent, 1,054-case design | 4 |
| P20 (supp.) | Environment-state scoring; utility/security trio; Max metric; dynamic-suite argument; cost accounting | 5 |
| P22 (supp.) | Static vs semi-dynamic vs dynamic ASR; KEY-E/LM-E nesting; EOT recovery | 4 |
| P23 (supp.) | Benchmark landscape (StrongREJECT, EasyJailbreak, JailBreakV-28K); in-the-wild prompt longevity | 3 |
| D02 (supp.) | Universal-jailbreak definition; active-participant filtering; production over-refusal and compute cost; grader noise | 5 |
| D04 (supp.) | Defence that trades utility for safety and is rejected for it | 3 |
| R01 (supp.) | Four-valued outcome model (SUCCESS/FAILURE/ERROR/UNDETERMINED); reproducibility identifiers; rank key that never prunes a success | 4 |
| P24/R05 (supp.) | Skill/agent evaluation as integration testing with pass rates; repeat runs; layer attribution; reproduced-only findings | 4 |
| B03-C05, B04-C04 (supp.) | Human-programme measurement: baseline-first, disjoint-sample fallacy, 50%-drop case, inferential rule, 30-point floor, anti-metrics, validity ratios | 3 |
| B01-C10 (supp.) | Benchmark cost as a scoping constraint; recurring benchmarking under non-determinism; CI-embedded evaluation | 3 |

---

## 9. Confidence and limitations

**Most confident (multiple independent sources, quantified, mechanism understood).**
- Utility must be measured alongside security; a robustness number without a benign score is not interpretable (P08, P09, P20, D02).
- The denominator and the success construct determine the headline more than model behaviour does (P07, P08, P19, R09).
- Judge identity and decision boundary dominate judge scale, and judge error has a direction that must be reported (P13, P14, P15, P18).
- All numbers are version- and date-dependent; static suites decay (P07, P10, P14, R02).
- Static-only defence evaluation overstates robustness once the attack is adapted (P22, P09).

**Moderately confident (single strong source or convergent but indirect evidence).**
- The specific magnitudes: 83.2% vs 7.7% (P07), 66.1/19.1 DV trap (P08), 3.4% vs 26.3% FPR (P09), 84%→4% judge collapse (P14), 0.14–0.74 judge spread (P15), 95% vs 14% held-out block rate (P05).
- The claim that environment-based evaluation is superior to static suites (P20) — plausible and well argued, but one benchmark and no head-to-head with a static suite on the same tasks.
- The claim that low-FPR judge selection is the right default for attack scoring (P13) — coherent, but only one paper argues it and the alternative (P14) is equally defensible for a different decision.
- Tiering and severity-weighting as an improvement over raw ASR (R02) — mature implementation, no validation that tiers predict harm.

**Least confident.**
- Any generalization from LLM jailbreak measurement to Skill or agent evaluation. D06 and P24 are procedural and unreplicated; R05 is a vendor gallery; P20 is the only environment-based agentic benchmark, and it is synthetic.
- The utility numbers. P09's benign data are borrowed and its defences not equalized; D02's 0.38% is one product's traffic; P20's utility is a synthetic task-success rate. `[inference]` None of these estimates a production utility function.
- The corpus's quantitative reliability as a whole. Four of the eleven primary cards contain internal arithmetic or count inconsistencies (P07, P08, P09, R09), plus one screened card (P03), which means a synthesis that quotes numbers is reproducing claims, not measurements. I have flagged every instance I found, but I did not re-derive every table.
- Claims attributed to figures I could not read: P16's per-category values are unrecoverable from the text layer (P16, §5), and P08's transfer evidence is screenshots rather than a success rate (P08, §5). Those are reported as the cards report them.
- The synthesis itself. I read 11 cards deeply and 24 more through the index and targeted sections; a claim that depends on a card I only screened may be missing its counter-evidence. The most likely blind spot is D14/NIST terminology, which could reframe "ASR", "utility" and "risk" in risk-analysis terms the corpus otherwise does not use, and which I deliberately did not import because NIST does not prescribe metrics.
