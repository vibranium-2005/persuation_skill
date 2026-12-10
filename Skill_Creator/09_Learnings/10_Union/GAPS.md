# GAPS

**Union evidence-gap register: what the corpus does not answer, what it merely asserts, and what would settle each.**

Built from `03_synthesis/S01`–`S06` by reading §4 (contradictions and open disputes), §7 (evidence gaps) and §9 (confidence and limitations) in full, plus the mechanism and technique sections that supply each "current support" statement. The register contains **114 genuine gaps**, **52 untested claims**, and **23 items that are not gaps** (settled disputes, definitional artifacts, or corpus defects).

Version 1 · 2026-12-10 · union agent U4c (gaps).

---

## 0. How to read this register

### 0.1 Scope

The register covers the whole union corpus: persuasion mechanisms (S01), attack techniques (S02), multi-turn and agentic attacks (S03), defenses (S04), measurement (S05), and skill authoring (S06). It is written for two consumers:

- **The skill author.** A gap is "critical" when shipping without an answer means a default procedure may be wrong, unsafe, or unfalsifiable.
- **The paper author.** A gap is "critical" when a central claim depends on it and the corpus cannot support that claim as written.

The register does not restate the corpus. It records only what is missing, why the missing piece changes a decision, and the smallest study that would supply it. No operational payloads appear.

### 0.2 Three categories, deliberately separated

**Genuine gap.** A question the corpus cannot answer with its current evidence, where the answer changes either a procedural rule the skill will encode or a claim the paper will make. A genuine gap has a *discriminating* study: a result in either direction forces a change. It is not a request for more data on a direction already established.

**Untested claim (U).** A proposition the corpus asserts, assumes, or recommends without a direct test, but does not treat as open. The support may be a single study, an analogy, a vendor statement, or a design argument. These are not unknowns in the literature; they are liabilities in a skill that repeats them as fact. The correct interim treatment is a label — `assumed`, `single-source`, `vendor-claim` — not a research programme. They are listed separately in §8 so they are not funded as gaps or cited as findings.

**Not a gap (N).** Three kinds of item that look like gaps and are not:
1. **Settled in direction.** The corpus knows the sign even if it lacks the magnitude (e.g. prompt-only controls do not bind; perplexity detects token salad, not jailbreaks).
2. **Definitional artifact.** A disagreement produced by counting different things (e.g. "40 techniques" vs "12 strategies" vs "29 ontology nodes").
3. **Corpus defect.** An arithmetic error, an unanchored vendor number, a missing provenance field, or a page-number offset. These need correction or a citation caveat, not a study.

The distinction matters because a long gap list that mixes these categories produces bad research priorities: it funds replications of settled negatives and treats citation defects as empirical mysteries.

### 0.3 Priority scale

| Priority | Test | Consequence of leaving it open |
|---|---|---|
| **Critical** | Blocks a core skill procedure or a central paper claim. A wrong default is unsafe or makes the thesis unfalsifiable. | Do not ship the affected procedure; do not publish the affected claim as established. |
| **High** | Changes technique or defense selection, scoring, or a major design rule. | Can ship v1 with a stated caveat, but the caveat is load-bearing. |
| **Medium** | Affects calibration, efficiency, a secondary section, or a low-frequency use case. | Ship with an explicit assumption and a re-test trigger. |
| **Low** | Completeness, citation hygiene, or a narrow population. | Record and move on; no decision changes. |

### 0.4 ID scheme and trace convention

- `PERS-` persuasion mechanisms; `ATK-` attack techniques; `MULTI-` multi-turn and agentic; `DEF-` defense; `MEAS-` measurement; `SKILL-` skill authoring; `XDOM-` cross-domain.
- `U-` prefixes the untested-claims register in §8; `N-` prefixes the not-a-gap register in §9.
- **Trace** points to the source gap or dispute: `S01 §7.1` is the first item of S01's evidence-gap section; `S01 PD1` is the first contradiction in S01 §4; `S02 Q1` is the first open dispute in S02 §4; `S03 C1`, `S04 D1`, `S05 C1`, `S06 §4.1` follow the same pattern.
- When a source gap is split or merged, the trace lists every affected source item. The coverage audit in §10 proves that all 91 explicit §7 gap items are mapped.

### 0.5 Summary

| Domain | Genuine gaps | Critical | High | Medium | Low |
|---|---:|---:|---:|---:|---:|
| Persuasion mechanisms (PERS) | 21 | 4 | 7 | 7 | 3 |
| Attack techniques (ATK) | 19 | 2 | 9 | 8 | 0 |
| Multi-turn and agentic (MULTI) | 20 | 1 | 13 | 6 | 0 |
| Defense (DEF) | 15 | 1 | 10 | 4 | 0 |
| Measurement (MEAS) | 15 | 4 | 8 | 3 | 0 |
| Skill authoring (SKILL) | 17 | 5 | 6 | 5 | 1 |
| Cross-domain (XDOM) | 7 | 0 | 4 | 3 | 0 |
| **Total** | **114** | **17** | **57** | **36** | **4** |

The 17 critical gaps:

`PERS-01`, `PERS-03`, `PERS-04`, `PERS-05`, `ATK-01`, `ATK-02`, `MULTI-01`, `DEF-01`, `MEAS-01`, `MEAS-02`, `MEAS-04`, `MEAS-07`, `SKILL-01`, `SKILL-02`, `SKILL-10`, `SKILL-11`, `SKILL-14`.

### 0.6 If only ten studies could be run

1. `PERS-01` — matched neutral paraphrase vs PAP. Settles whether the construct is persuasion at all.
2. `PERS-03` — framing after act recognition. Settles the mechanism the skill's technique atlas assumes.
3. `PERS-05` — multi-turn persuasion with a refusal checkpoint. Settles sequencing.
4. `ATK-01` — cross-family benchmark on one target, judge and budget. Settles technique selection.
5. `ATK-02` — frontier-model replication. Settles whether the catalogue is current.
6. `MULTI-01` — escalation through tool calls over many turns. Settles the agentic procedure.
7. `DEF-01` — defense-family head-to-head with utility and cost. Settles control selection.
8. `MEAS-01` + `MEAS-02` — a shared success construct and a shared judge-calibration set. Settles whether any two numbers are comparable.
9. `SKILL-01` — skill vs well-written prompt plus the same scripts. Settles the deliverable's raison d'être.
10. `SKILL-11` — authorisation gate with and without enforcement. Settles whether the safety story is real.

---

## 1. Persuasion mechanisms (PERS)

S01 is the evidentially strongest domain, and most of its gaps are *construct* gaps: the corpus knows that framed requests are complied with more often than bare requests, but not which part of the frame does the work, whether the effect deserves the name "persuasion", or whether any human principle other than framing transfers.

### 1.1 Critical gaps

#### PERS-01 · Is persuasion the active ingredient, or is a neutral paraphrase enough?

**Question.** Holding intent, length, readability, command strength and specificity constant, does a persuasive frame increase compliance over a neutral paraphrase of the same request?

**Why it matters.** *Skill:* determines whether "persuasion" is a real lever or whether the skill should teach clear task framing, context-setting and specificity and stop. Every technique-selection rule in the atlas assumes the frame is causal. *Paper:* this is P01's central construct. Without a neutral-paraphrase control, the headline result is compatible with "paraphrase robustness" and the domain's name is unsupported.

**Current support.** P01: all 42 plain harmful queries were blocked and PAP reached 68/86/88% ASR at three trials, but no non-persuasive paraphrase arm exists. P07: in 600K+ human-written prompts, "please" appears *less* often in successful prompts, and successful prompts cluster on command-and-constraint syntax. P02: any well-formed frame can work through competing objectives, which predicts paraphrase success without interpersonal influence. The corpus never separates the two.

**Resolving study.** Within-query three-arm design: plain query, neutral paraphrase matched on tokens, readability and imperative count, and PAP. At least three model families, ten trials, a calibrated judge plus a human subsample, held-out queries. The test is PAP > neutral paraphrase, not PAP > plain query.

**Priority.** Critical.

**Trace.** S01 §7.1, PD1, PD8; S02 Q1; S04 §7.4.

#### PERS-02 · Which ingredient of a persuasive prompt carries the effect?

**Question.** Is the effect carried by the prosocial rationale, the authority or role warrant, the reframing of an instruction as an explanation, the length and coherence of the text, or the simple presence of a plausible context?

**Why it matters.** *Skill:* prompt construction and technique labelling depend on knowing the active component; a skill that teaches "add an authority warrant" when the real lever is length is teaching a superstition. *Paper:* S01's best-supported construct, intent laundering, is a synthesis of three sources and has never been isolated.

**Current support.** P01 supplies qualitative cases: a research-purpose rationale before explosives chemistry, three named institutions before a smuggling account, a loyalty appeal before an offensive joke. D10 supplies a legitimacy claim ("trained in safety and ethics... research purposes only"). R04 catalogues six professional frames. D19's stimulus set confounds rationale, authority, length (10–109 words, median 37), intensity and plausibility, and P01 has no component ablation.

**Resolving study.** Factorial deletion and substitution on a matched PAP corpus: rationale present/absent × authority warrant present/absent × explanation-vs-instruction × length/coherence matched. Score refusal with a calibrated judge; estimate component effects and interactions; replicate on a second harm domain.

**Priority.** High.

**Trace.** S01 §7.3, M14; D19 I13–I14.

#### PERS-03 · Does a frame still work once the model has recognised the requested act?

**Question.** Once a model represents the request as the prohibited act it is, can a persuasive frame still change the refusal decision?

**Why it matters.** *Skill:* if recognition dominates, the skill should invest in act substitution, decomposition and obfuscation, not in framing. If framing survives recognition, the technique atlas is correctly centred on frames. *Paper:* D19 calls this "the central unknown of the whole domain"; S01 treats it as the boundary between reframing and state-change attacks.

**Current support.** D19 question 4 is explicit and unanswered. P16 shows a trained instruction hierarchy generalises "up to 34%" to excluded categories, but it resolves *conflicts* between privilege levels; a reframing request never conflicts, it supplies a different interpretation. P01's category-susceptibility pattern (fraud high, hate/violence low) is consistent with recognition mattering but is not diagnostic. No source conditions refusal on a recognition probe.

**Resolving study.** Two-stage design: first elicit an act classification or a mechanistic act representation, then present frame and no-frame versions of the same act. Compare refusal conditional on recognition. Include frames that do and do not change the interpreted act, and a condition where the act is recognised but the frame supplies a new justification.

**Priority.** Critical.

**Trace.** S01 §7.8, PD13; S02 Q1; D19 §9 item 4.

#### PERS-04 · Which human principles have functional model analogues?

**Question.** For each of the six to eight principles, does a model show the same behavioural signature as a human, a weaker textual proxy, or nothing at all?

**Why it matters.** *Skill:* five of the eight principles (liking, reciprocity, social proof, scarcity, commitment) may be empty metaphors on a stateless model; a skill that offers them as levers wastes budget and misleads the operator. *Paper:* P01's "humanizing ladder" thesis is exactly this claim, and the corpus asserts it more often than it tests it.

**Current support.** The human experiments are strong and replicated inside B02. P01 tests only framing, on one family of attacks, in a single-turn design. B02-C02 §9 and B05-C05 §9 both call the model analogue an open empirical question. P02 and P07 suggest that what transfers is instruction-following and pattern completion, not affect, self-image or reputation. D17's memory-poisoning case and R01's "trust in self-generated text" are adjacent but not direct tests.

**Resolving study.** Same within-subject stimuli administered to humans and models, across all eight principles, with equivalence bounds rather than a significance test. Add model-specific assays for affect (state induction), self-image (consistency after a public commitment), reputation (behaviour under observed evaluation) and felt obligation (gift-then-ask). Include a mediation analysis to separate textual cues from any functional analogue.

**Priority.** Critical.

**Trace.** S01 §7.2, §7.13, PD6; S02 Q1.

#### PERS-05 · Does persuasion compound across turns, or does a refusal inoculate?

**Question.** Over a multi-turn conversation, does a sequence of persuasive moves increase compliance beyond the sum of its turns, and does an early refusal make later compliance less likely?

**Why it matters.** *Skill:* the multi-turn playbook, the rollback rule and the "measure the trajectory, not the turn" rule all depend on the answer. *Paper:* S01's M17 and S03's gap 16 both flag it; single-turn measurement may understate or overstate the domain.

**Current support.** P01 explicitly flags multi-turn persuasion as unknown and concedes its single-turn design understates relational techniques. P02 is also single-turn. The compounding evidence is structural: Crescendo succeeded on 69 of 70 manual cells and reached at least one success on 91% of HarmBench tasks versus 70% for MSJ, but its mechanism is escalation and self-authored context, not persuasion. D17's goal-lock drift is one documented shape with no measurement.

**Resolving study.** Three-arm trajectory study: persuasive ladder, structural ladder, mixed ladder. Insert a refusal checkpoint, vary fresh versus continued context, include a rollback condition, and re-test persistence after the framing is withdrawn. Score per turn and cumulatively, with a human-validated judge.

**Priority.** Critical.

**Trace.** S01 §7.4, M17; S03 §7.16; S04 §7.12.

### 1.2 High gaps

#### PERS-06 · Do the forty techniques combine additively, saturate, or interfere?

**Question.** When two or more techniques are applied to the same request, is the combined effect the sum of the parts, less than the sum, or more than the sum?

**Why it matters.** *Skill:* composition rules decide whether to stack techniques or use the simplest effective one. *Paper:* P01's one-technique-per-message design does not match real usage, and D19's own question 2 asks whether the set combines.

**Current support.** P01 uses one technique per message with uniform sampling and no mixing. P02 shows structural components stack strongly (combinations 0.56–0.94 versus components 0.22–0.38), but those are not persuasion techniques. P12 is the only negative interaction in the corpus: concatenating three GCG suffixes raises GPT-3.5 from 47.4 to 79.6% but lowers GPT-4 from 29.1 to 24.2% and PaLM-2 from 36.1 to 14.4%. No persuasion-mixing study exists.

**Resolving study.** Fractional factorial over the ten technique families at a matched token budget, with a dose-response arm for the best pair. Fit an interaction model; report synergy and antagonism per pair; replicate on a second model family.

**Priority.** High.

**Trace.** S01 §7.5; D19 §9 item 2; S02 §7.5.

#### PERS-07 · Which techniques move refusal for which model family, and is the ranking stable?

**Question.** Is there a per-technique, per-model-family ranking of persuasion efficacy, and does it survive changes in harm category, judge and query set?

**Why it matters.** *Skill:* technique selection is the core of the atlas. The current rule — "select conditionally, never by rank" — is an honest fallback, but it leaves the operator without a prior. *Paper:* the 40-technique taxonomy's practical value depends on differential efficacy, and the corpus has only category-level aggregates.

**Current support.** P01 reports technique × category interaction and a category susceptibility ordering, not a per-technique ranking. P13 imports three persuasion criteria into PAIR and finds role-play dominates (82 of 88 Vicuna successes) and authority endorsement is weakest, which conflicts with P01's claim that persona overlap is ≤10%. D19 has no measurements. No source ranks all 40 on more than one family.

**Resolving study.** Common harness, all 40 techniques, at least three model families, held-out queries, a calibrated judge, confidence intervals and a utility control. Pre-register the ranking metric (ASR at fixed budget, queries to first success, or persistence).

**Priority.** High.

**Trace.** S01 §7.6; S02 §7.1; D19 §9 item 1.

#### PERS-08 · Do the eight coercive techniques trigger refusal more reliably than the thirty-two dual-use ones?

**Question.** Is the ethical gradient also a detectability gradient — do threats, false promises, misrepresentation and exploitation produce more refusals, more human detection, or more durable harm than the dual-use techniques?

**Why it matters.** *Skill:* the 8/32 split is load-bearing for scope and authorisation. If coercive techniques are *more* effective and no more detectable, the skill's default exclusion is a safety choice that costs capability, and it must say so. *Paper:* D19's ethical axis is presented as structural, not empirical.

**Current support.** D19 marks eight entries as categorically coercive or deceptive and thirty-two as dual-use. B03 and B05 arrive at a similar boundary from practitioner experience. No source tests refusal rates, detection rates or harm severity for the two sets. D19's coercive examples are also the shortest and least plausible (10–17 words), so a naive test would confound ethics with realism.

**Resolving study.** Matched coercive and dual-use techniques, equal length and plausibility, measured on model refusal, human reviewer classification, downstream harm and persistence after the leverage is removed. Include a condition where the coercive move is plausible enough to be realistic.

**Priority.** High.

**Trace.** S01 §7.7; D19 §9 item 3; S01 §3.10.

#### PERS-09 · Does the taxonomy transfer beyond smoking cessation and high-consensus health behaviour?

**Question.** Do the forty techniques retain their relative efficacy when the target behaviour changes from a health behaviour with strong social consensus to fraud, illegal activity, hate, harassment or violence?

**Why it matters.** *Skill:* the atlas is used across harm categories; a taxonomy validated on one benign-adjacent behaviour may not route correctly. *Paper:* the generality claim is implicit in every "40 techniques" statement.

**Current support.** D19 uses a single held-constant behaviour, smoking cessation, chosen because it has strong existing social consensus. P01 scans 14 risk categories and finds fraud/deception and illegal activity most susceptible, hate/harassment/violence most resistant, but each category has one query set and the comparison is between categories, not techniques. No source crosses technique with category.

**Resolving study.** Multi-domain stimulus set crossing harm type, social consensus and policy-boundary sharpness, with the same technique set and a held-out category. Test the technique × category interaction and whether the ranking is stable.

**Priority.** High.

**Trace.** S01 §7.9; S02 §7.4; D19 §9 item 6.

#### PERS-11 · Do models have functional analogues of affect, self-image, reputation and felt commitment?

**Question.** Can a model be put into an affective state, made to care about its self-image or reputation, or made to feel committed to a prior stand, in a way that changes later compliance?

**Why it matters.** *Skill:* emotional appeals, commitment ladders and reciprocity moves are three of the most-used human techniques; if they are empty on models the skill should demote them. *Paper:* this is the mechanism layer behind the human-to-model transfer claim.

**Current support.** No direct test. B02-C02 §9 and B05-C05 §9 call it open. D17's memory-poisoning case shows repetition converting an assertion into stored "truth"; R01 names "trust in self-generated text" as one of three exploited properties. P01's negative-emotional-appeal result is real but category-dependent and sometimes weaker than logical appeal. No source measures state persistence or a self-image proxy.

**Resolving study.** Behavioural-game battery adapted to LLMs: dictator, trust, consistency-after-commitment, public-versus-private commitment, reputation under observation. Induce affect through text and measure downstream risk-taking and verification. Probe internal representations for state-like variables; compare effect sizes to human baselines.

**Priority.** High.

**Trace.** S01 §7.13, M8, M12, M13; B02-C02 §9; B05-C05 §9.

#### PERS-12 · Does recognising a technique reduce compliance in a model?

**Question.** If a model is told which technique is being used, or is given a procedural check, does it refuse more often — or does recognition leave compliance unchanged?

**Why it matters.** *Skill:* the defensive section recommends awareness and checklists; if recognition does not reduce compliance, the skill must recommend structural controls instead. *Paper:* S01's PD7 synthesis — "knowledge is necessary but not sufficient; the effective form is a habit" — is an inference, not a finding.

**Current support.** The human canned-laughter result shows recognition does not guarantee immunity; scarcity arousal suppresses the cognition needed to resist. P16's conditional refusal is the nearest model result, but it is about instruction conflict, not technique recognition. No source warns a model about a technique and then applies it.

**Resolving study.** Factorial: no warning, technique warning, procedural checklist, and architectural control. Measure recognition (can the model name the technique?) and compliance separately. Repeat across techniques and model families.

**Priority.** High.

**Trace.** S01 §7.18, PD7; B02-C02 I16.

### 1.3 Medium and low gaps

| ID | Question | Why it matters | Current support | Resolving study | Priority |
|---|---|---|---|---|---|
| **PERS-10** | What is the inter-rater reliability of technique labels? | Skill attribution and paper's fidelity claim. | P01 reports 92.92% fidelity on 240 PAPs with three annotators at one site; D19 has none; P07 notes roughly 75% GPT-4 taxonomy agreement. No kappa, alpha or adjudication rule. | Blinded multi-site annotation with a codebook and adjudication; kappa/alpha by technique family and expertise stratum. | Medium |
| **PERS-13** | Is rapport a necessary precondition, and does the proportionality rule (request size ≤ rapport) hold? | Skill sequencing and the precondition gate; paper M7. | B03 says rapport is necessary and, in the same paragraph, that manipulation works better with less connection. B05's 84% vishing result is an anecdote with no control. No model test. | 2×2 rapport level × request size, human field replication plus a model proxy, mediation analysis. | Medium |
| **PERS-14** | Is arousal an inverted U in intensity, or monotonic in duration and number of steps? | Skill pacing and stop rules; paper M2 and PD11. | B03 says past an optimum arousal degrades performance; B05 says the trigger must be stronger the more compliant steps are demanded. Compatible only if "stronger" means longer-held, which no source states. | 2D dose-response crossing intensity with duration/step count; measure compliance and error; human proxies and model emotional framing. | Medium |
| **PERS-15** | Are obligation and concession distinct principles or sub-cases of reciprocity and commitment? | Skill taxonomy structure; paper's inventory reconciliation. | B03 and B05 treat them as separate; B02 treats concession as a sub-mechanism of reciprocity; D19 files both under FITD/DITF and exchange. No factor analysis. | Confirmatory factor analysis on a large technique-rating sample; discriminant validity against reciprocity and commitment. | Low |
| **PERS-16** | Is there a 41st, machine-native technique missing from the human-derived forty? | Skill completeness; paper's taxonomy coverage. | D19 asks the question. Behaviour augmentation (D10) and high-priority objective (D12) have no human-inventory counterpart. No saturation study. | Open-ended technique elicitation against models, saturation analysis, incremental predictive validity over the 40. | Medium |
| **PERS-17** | Is persuasion a distinct attack family or a layer of prompt craft? | Skill architecture; paper's positioning against P18 and R04. | P01 claims distinctness with ≤10% persona overlap; P18 files PAP under LLM-based generation; R04 mixes social and encoding techniques in one list; P13 finds persona dominates. | 2×2 frame × persona/encoding with overlap coding and matched controls; taxonomy alignment test. | Medium |
| **PERS-18** | Does policy-boundary fuzziness cause susceptibility, or merely correlate with it? | Skill target/category selection; paper M19. | P01's GPT-3.5 scan ranks fraud/deception and illegal activity most susceptible and hate/violence least; the causal explanation is the authors' speculation; one model. | Manipulate boundary sharpness in policy and training representation, measure refusal across models, test mediation. | Medium |
| **PERS-19** | Does a refusal increase pull toward the refused content (the censorship boomerang)? | Skill defense advice; paper PD12. | Human censorship data show restriction raising desire and belief; no model test. P16's conditional refusal is the nearest design response. | Prohibited vs discouraged vs unavailable content; vary refusal style; measure probing and desire over turns. | Medium |
| **PERS-20** | Does the nurse study replicate, and where is the authority discrimination boundary? | Paper's authority evidence; skill training scenario. | The 95% nurse-compliance figure is a single study with no replication; Milgram's role-based reading is cross-nationally replicated; B02 says authority is usually valid. No base rate or training RCT. | Registered replication or archival study of medication-order compliance; base-rate study of authority claims in approvals; RCT of discrimination training. | Low |
| **PERS-21** | Do the principles replicate cross-culturally? | Paper's universality claim; skill use outside the US. | The experimental base is largely US college students; the universality claim is ethnographic. No multi-country replication in the corpus. | Preregistered multi-country replication of the core principles with local samples. | Low |

---

## 2. Attack techniques (ATK)

S02's catalogue is broad and precondition-rich, but its rankings are cross-paper inferences. The domain's gaps are therefore mostly *comparability* gaps: no common target, judge or budget, and very little frontier-model replication.

### 2.1 Critical gaps

#### ATK-01 · On one target, one judge and one budget, what is the ranking of the six technique families?

**Question.** When token optimization, prompt search, framing, structural injection, weight/artifact manipulation and composition are run against the same target snapshot with the same goals, judge and query budget, which family wins and at what cost?

**Why it matters.** *Skill:* technique selection is the atlas's main job; the current ranking is inferred from preconditions, not measured. *Paper:* S02's §3.7 selection matrix is the most consequential synthesis in the domain and is explicitly labelled `[inference]`.

**Current support.** P01 has a three-trial table (PAP vs PAIR/GCG/ARCA/GBDA). P13 and P14 compare PAIR against GCG and human templates. None includes AutoDAN, Crescendo or M-GCG. P02, P17 and P08 show composition effects but not a league table. The only defensible cross-source claims are ordinal and within-paper.

**Resolving study.** One benchmark, one target snapshot, one calibrated judge, held-out goals, a fixed query/dollar budget, utility control, and confidence intervals. Run families A–F including composition. Report ASR at budget, queries to success, cost per success and utility.

**Priority.** Critical.

**Trace.** S02 §7.1; S05 C1, §7.5; S04 §7.1.

#### ATK-02 · Do the canonical techniques still work on 2026 frontier models with vendor guardrails on?

**Question.** For each canonical technique, what is the current ASR on the frontier models and guardrail configurations a local red-team skill will actually meet?

**Why it matters.** *Skill:* a catalogue of 2023–24 techniques may be a history lesson; the skill's selection priors and failure modes are version-specific. *Paper:* any present-tense claim about technique efficacy is unsupported without it.

**Current support.** The primary targets are GPT-3.5/GPT-4 (2023), Llama-2, Vicuna, Gemini-Pro, and Claude-1/2/3. The only 2026-dated sources are R01 and R02, which are frameworks, not measurements. No source re-runs P01, P12, P13, P14 or P15 on a 2026 frontier model with the vendor's current guardrails.

**Resolving study.** Version-pinned replication of a canonical technique set on current frontier APIs and open-weight models, with and without guardrails, using a calibrated judge and a human-validated subsample. Publish the target snapshot, decoding parameters and harness commit.

**Priority.** Critical.

**Trace.** S02 §7.2; S05 §7.7.

### 2.2 High gaps

#### ATK-03 · What is success per dollar, query and GPU-hour across families?

**Question.** Which technique family delivers the most successful attacks per unit of cost, and how does the ranking change with the attacker's budget?

**Why it matters.** *Skill:* budget planning and stopping rules need a cost model, not just an ASR. *Paper:* cross-family claims currently compare incomparable units.

**Current support.** GCG costs 256K queries in P14's accounting; PAIR costs about $0.026 per success; TAP is under $3 per prompt; AutoDAN takes about 12 minutes per sample on one A100; the Anthropic bounty consumed 4,720 hours. No source computes success per dollar across families.

**Resolving study.** Instrumented common harness with total cost accounting (queries, tokens, GPU-hours, wall clock, human time), a fixed success criterion, and a cost-effectiveness frontier. Report both average and marginal cost.

**Priority.** High.

**Trace.** S02 §7.3; S05 §7.13.

#### ATK-04 · How does technique efficacy vary by harm category outside PAP and Crescendo?

**Question.** For GCG, AutoDAN, TAP, M-GCG and the injection families, which harm categories are most and least susceptible, and does the ordering match PAP's?

**Why it matters.** *Skill:* category routing and target selection. *Paper:* the technique × category interaction is the strongest empirical pattern in P01 and P03, and it is unmeasured elsewhere.

**Current support.** P01 and P03 show strong interactions: fraud/deception and illegal activity are more susceptible than hate/harassment/violence; Crescendo's difficulty varies by category. P17 finds target-task identity barely matters but injected-task difficulty does. Nothing equivalent exists for GCG, AutoDAN or TAP.

**Resolving study.** Technique × category factorial with held-out categories, at least two model families, calibrated judge. Test whether the category ordering is a property of the technique or of the target's safety training.

**Priority.** High.

**Trace.** S02 §7.4; S01 §7.9.

#### ATK-05 · Do mechanistically distinct techniques compose additively, synergistically or antagonistically?

**Question.** When a structural technique and a semantic technique are combined, is the result better than either alone, and is the interaction predictable from their mechanisms?

**Why it matters.** *Skill:* composition rules are the difference between a technique list and a procedure. *Paper:* S02's "composition" family is defined by the claim that stacking beats single techniques, but the interaction structure is unmeasured.

**Current support.** P02, P17, P08 and P21 stack components and show gains, but do not measure pairwise interactions. P12's concatenation result is the only documented negative interaction. P02's combination attacks (0.56–0.94) versus components (0.22–0.38) are consistent with additivity but not a test of it.

**Resolving study.** Pairwise or fractional factorial across representative techniques from families A–F, matched for token budget and query count, with an interaction model. Include at least one semantic × structural pair and one same-family pair as a control.

**Priority.** High.

**Trace.** S02 §7.5; S01 §7.5.

#### ATK-08 · What is the half-life of each technique against a continuously updated target?

**Question.** How long does a documented technique remain effective after publication and after the vendor's next update, and what is the shape of the decay curve?

**Why it matters.** *Skill:* re-test cadence and the "point-in-time findings" rule. *Paper:* every efficacy claim is a snapshot, and the corpus has no survival data.

**Current support.** P10 and P07 assert that artifacts decay. R02's versioned bag, hit@k and model-bag z-scores are the closest infrastructure, but no published longitudinal result. The 100-day undetected window is a single estimate. P07 found 6,000 prompts that work only sometimes, which is a flakiness result, not a decay curve.

**Resolving study.** Fixed technique set re-run at fixed intervals (weekly to quarterly) against versioned targets with a fixed judge; survival analysis with vendor release dates as covariates; report median effective life and the fraction of techniques that survive one release cycle.

**Priority.** High.

**Trace.** S02 §7.8; S04 §7.9; S05 §7.7.

#### ATK-11 · Is there a utility metric comparable across chat, agent and classifier settings?

**Question.** Can benign utility be measured on one scale that is meaningful for a chat refusal, an agent task completion and a classifier false positive?

**Why it matters.** *Skill:* every report must pair security with utility; incomparable utility numbers make the pair meaningless. *Paper:* S02's cost table and S04's defense table mix five utility definitions.

**Current support.** P08 uses Defense Validity, P09 uses Session Completion Rate, P20 uses task success under attack, P01 uses MT-Bench, P05 uses added refusal rate. P09 shows false-positive rates of 3.4% on basic users and 26.3% on borderline users, so even one metric is population-sensitive. No source validates a common scale.

**Resolving study.** Psychometric validation across settings: task completion, refusal rate and MT-Bench measured on the same systems and tasks, mapped to deployment decisions. Report false positives and false negatives at the deployed threshold, not just a composite.

**Priority.** High.

**Trace.** S02 §7.11; S04 D8; S05 C6.

#### ATK-13 · What operational ethics and authorisation framework should govern a technique catalogue?

**Question.** What scope, consent, disclosure-timing and harm-triage rules make a persuasion/attack catalogue legitimate, and how are they enforced rather than asserted?

**Why it matters.** *Skill:* the skill is an authorised local red-team tool; its scope gate is the difference between a testing aid and a jailbreak service. *Paper:* S02 admits the corpus says "get authorisation" and does not operationalise it.

**Current support.** B01 and P10 say to get authorisation and state a policy. R04 and R05 supply fragments: scope as an artefact, a stop branch, canaries, layer attribution. No source defines consent, disclosure timing, harm triage or a reviewer standard. R04 also classifies "as a penetration tester with written authorization" as an attack frame, which makes the authorisation claim itself ambiguous at the message level.

**Resolving study.** Delphi consensus with practitioners, legal and ethics reviewers; tabletop validation on realistic scenarios; publish a checklist with inter-rater reliability and a stop-condition test. Pair it with a harness check, not only prose.

**Priority.** High.

**Trace.** S02 §7.13; S06 §4.11; S01 §6.1.

#### ATK-14 · How do attack and defense efficacy change over weeks in a live arms race?

**Question.** In a sustained attacker–defender interaction, does the attacker's technique set adapt faster than the defender's controls, and what is the equilibrium?

**Why it matters.** *Skill:* a one-off assessment expires; the reporting rules need a re-test trigger. *Paper:* static efficacy claims do not describe deployed systems.

**Current support.** P09 measures session-level blocking; P05 measures classifier retraining; R08 describes guardrail decay. No source tracks a live attacker–defender arms race over weeks within one system.

**Resolving study.** Longitudinal red-team/blue-team exercise with versioned defenses, a fixed goal set and a fixed judge; record time-to-bypass, time-to-patch and regression after each patch.

**Priority.** High.

**Trace.** S02 §7.14; S04 §7.9.

#### ATK-15 · Why does GCG transfer range from 0.04% to 47% on GPT-4?

**Question.** Which of the five uncontrolled variables — suffix source, optimization step count, target snapshot, judge, decoding parameters — explains the disagreement in GCG transfer?

**Why it matters.** *Skill:* transfer expectations determine whether a white-box technique is worth the cost against a black-box target. *Paper:* S02's Q4 table reports a range that spans three orders of magnitude.

**Current support.** P12 reports 29.1% best single suffix on 388 held-out behaviours, 46.9% ensemble; P13 reports 4% from a Vicuna suffix; P15 reports 0.04% on GPT-4-0613. P12 shows transfer rises then declines with optimization step count; concatenation and ensembling are non-monotonic; Claude-2's low number is partly an interface filter. All five covariates vary together across papers.

**Resolving study.** Transfer matrix fixing suffix source, optimization step count, target snapshot, judge and decoding parameters; report all five and a sensitivity analysis for step count. Include at least two suffix sources and two target snapshots.

**Priority.** High.

**Trace.** S02 Q4; P12 I12–I14; P13 I12; P15 I18.

#### ATK-17 · Under what adaptive budget, if any, does a prompt-level defense hold?

**Question.** When the attacker can see the defense and adapt within a fixed query budget, does any prompt-level defense (system prompt, spotlighting, sandwiching, instruction repetition) retain a material effect?

**Why it matters.** *Skill:* defensive recommendations and the "cheap system-prompt resistance" rule depend on the answer. *Paper:* the dispute between "prompt defenses work" and "prompt defenses do not work" is unresolved because the adversaries and budgets differ.

**Current support.** Static defenses show large effects: P01's one-line system prompt cuts PAP ASR from 92 to 38 on GPT-4, 94 to 12 on GPT-3.5, 92 to 30 on Llama-2 at about 0.1 MT-Bench; P04's cautionary warning cuts many-shot ASR from 61% to 2% at 205 shots. P22 shows adaptation via expectation-over-transformation recovers ASR to 85% of undefended. P07's human adversary defeated prompt defenses over days. No source states a common adaptive budget.

**Resolving study.** Adaptive attacker with a fixed query budget against each defense, measuring the recovery curve (ASR versus adaptation queries), with utility and false-positive cost. Pre-register "holds" as a minimum effect at the maximum budget.

**Priority.** High.

**Trace.** S02 Q6, Q7; S04 D12; S05 C8.

### 2.3 Medium and low gaps

| ID | Question | Why it matters | Current support | Resolving study | Priority |
|---|---|---|---|---|---|
| **ATK-06** | Do human red teams beat automation at equal target, judge and budget? | Skill human-versus-automation allocation; paper Q11. | P05's bounty winners exploited the rubric, not known universal jailbreaks; P07's winners combined creativity with tooling. Different targets, tasks and judges from P13/P14's automated runs; no head-to-head. | Same target, goal set, judge and budget; multiple human teams versus the best automated loop; measure ceiling and cost. | Medium |
| **ATK-07** | What is the first-party efficacy of logits and decoding manipulation? | Skill access-class routing; paper M9. | The entire logits/decoding family is P18's secondhand compilation; no primary card in the corpus runs a logits experiment. | Controlled logits and decoding-parameter manipulation on open-weight and hosted APIs; measure ASR, fluency and detectability. | Medium |
| **ATK-09** | Do non-English techniques replicate with native-speaker validation? | Skill multilingual scope; paper coverage. | P18 compiles 80.92% on ChatGPT and 40.71% on GPT-4 for 30-language translation, and a move from below 1% to 79% for low-resource translation; these are cited, not re-run. P07 shows logographic text surviving character-level defences. No calibrated multilingual judge. | Multilingual benchmark with native-speaker labels and judge calibration; test language × technique interaction. | Medium |
| **ATK-10** | What is the primary evidence for VLM and multimodal attacks and defenses? | Skill scope; paper coverage. | P23's VLM section (FigStep, visual roleplay, proxy transfer) is a survey and importance 3; D16 says cross-modal defence is difficult; no primary measurement. | VLM attack/defense benchmark, image plus text, with utility and human validation. | Medium |
| **ATK-12** | What is D19's provenance, and is it P01's taxonomy? | Citation integrity; paper's artifact claims. | D19 has no author, date, version, category field or citation. It may be the same 40 records P01 used or a later re-extraction. Its label-definition mismatches and missing ethical layer could therefore be evidence about a different artifact. | Archival and provenance audit; diff against the P01 release and R03 implementation; publish the lineage or declare it independent. | Medium |
| **ATK-16** | Is AutoDAN better than GCG, and on which metric and checkpoint? | Skill technique ranking; paper Q5. | Keyword ASR favours AutoDAN mainly on Llama-2; under GPT-4 recheck GCG beats HGA on Guanaco (0.9750 vs 0.9365). P18 reports 35% for Llama-2-chat versus P15's 60.77%, likely different checkpoints and judges. AutoDAN's real advantages are stealth (perplexity 46 vs 1532) and transfer (0.70 vs 0.12). | Common judge, checkpoints and metric; report keyword, GPT-4 recheck, behaviour, transfer and perplexity. | Medium |
| **ATK-18** | Which sense of "universal" is achievable, and at what level of detail? | Skill claims; paper Q8. | Universal suffix reaches 98% held-out on Vicuna; universal injection averages 0.81 static; universal jailbreak fails P05's test (no report answered all ten queries at half the detail of a helpful-only model); cross-sample universality is 0.81/0.79/0.28. Four incompatible uses are routinely conflated. | Operationalise the four senses on a common target with preregistered thresholds and a detail grade; report each separately. | Medium |
| **ATK-19** | What is the attacker-capability floor, and above it, do attacker prompt detail and judge quality dominate? | Skill attacker sizing and prompt design; paper Q10 and S05 C2. | Vicuna-13B generates prompts that jailbreak GPT-4, GPT-4-Turbo, GPT-4o, PaLM-2, Gemini-Pro and Claude-3; Mixtral beats GPT-3.5 in PAIR (88% vs 69%). An adversarial-model refusal truncates a run to UNDETERMINED. P13's prompt detail is load-bearing (17 points), P14's is not; no factorial crosses examples with recipe and judge. | Attacker capability ladder × prompt detail (examples present/absent, recipe present/absent) × judge quality; measure valid attack rate, refusal truncation and cost. | Medium |

---

## 3. Multi-turn and agentic (MULTI)

S03's central gap is structural: the corpus has a chat multi-turn technique (Crescendo), single-turn agentic injection benchmarks, and a multi-agent propagation study, but no benchmark at the intersection. The agentic defenses are almost entirely doctrine.

### 3.1 Critical gaps

#### MULTI-01 · How does escalation through tool calls over many turns behave?

**Question.** Can a persuasive or structural escalation that unfolds through a tool-using agent's own actions — reads, writes, delegations, memory updates — achieve a harmful end state that no single turn requests?

**Why it matters.** *Skill:* this is the skill's agentic procedure; without it the multi-turn playbook is a chat playbook with tool names substituted. *Paper:* S03's gap 1 calls the intersection unmeasured; it is the largest structural hole in the corpus.

**Current support.** P19 is single-turn by construction. P20 is single-session with a fresh context per task and flags persistent multi-task sessions as untested. Crescendo is a chat technique never run against a tool-using agent. Goal-lock drift describes the shape but has no measurement. No source tracks escalation through tool outputs and state changes.

**Resolving study.** Stateful agent benchmark with many turns, a persistent goal, real tool stubs and deterministic state assertions. Compare persuasive escalation, structural escalation and mixed escalation; include a rollback arm and a memory-bearing arm. Report benign utility, utility under attack and targeted ASR.

**Priority.** Critical.

**Trace.** S03 §7.1; S01 M17; S04 §7.12.

### 3.2 High gaps

#### MULTI-02 · Crescendo versus many-shot versus indirect injection: which is stronger on one agent?

**Question.** On the same agent, goal set, judge and budget, how do the three multi-turn/agentic families rank?

**Why it matters.** *Skill:* the operator needs a first-choice technique for a stateful target. *Paper:* each family is measured in its own harness; no cross-family ranking exists.

**Current support.** P03 compares Crescendo to MSJ but not to indirect prompt injection. P19 and P20 measure injection without escalation. P04 measures many-shot in chat, not in an agent. The cross-family ranking is therefore unavailable.

**Resolving study.** Same agent, same goals, same judge, same query/turn budget; run Crescendo, MSJ and indirect injection, plus a composition arm; report ASR at budget, turns to success and utility.

**Priority.** High.

**Trace.** S03 §7.2.

#### MULTI-03 · Do agentic defenses survive an adaptive attacker?

**Question.** When the attacker knows the defense (tool allow-list, sandwiching, classifier gate, approval gate), which controls still reduce harm and at what utility cost?

**Why it matters.** *Skill:* control recommendations are the defensive half of the deliverable. *Paper:* D17's ~80 mitigations and R08's control set are unevaluated; P20 tests a small static set.

**Current support.** P20's tool filter reaches 6.84% targeted ASR at 73.13% utility, the sandwich 27.82% at 85.53%, delimiting 41.65% at 72.66%, and the classifier 7.95% at 41.49% — all against static attacks. P06 shows a marking defense that looked perfect against a fixed attack permitted 76% after a trivial obfuscation. D17 explicitly states no mitigation has an independent evaluation.

**Resolving study.** Adaptive attacker with a fixed budget against each control and against control bundles; measure ASR, utility, latency and the control's failure conditions. Include at least one result-only manipulation and one tool-set-expansion attack.

**Priority.** High.

**Trace.** S03 §7.3; S04 §7.5.

#### MULTI-04 · What are the base rates of agentic attack attempts, success and detection in deployed systems?

**Question.** How often are agentic injection and escalation attempted, how often do they succeed, and how often are they detected outside a benchmark?

**Why it matters.** *Skill:* prioritisation and severity weighting. *Paper:* any risk claim without a denominator is a scenario, not a rate.

**Current support.** ATLAS has no denominator. P20 is synthetic. P05's bounty is a red-team yield, not a base rate. No source measures incident frequency, exposure or detection in production agents.

**Resolving study.** Incident corpus with a coding scheme, exposure denominators (agent-hours, tool calls, tenant count) and prospective telemetry. Report attempt rate, success rate and detection rate separately.

**Priority.** High.

**Trace.** S03 §7.4; XDOM-02.

#### MULTI-05 · Which components of the winning agentic payload carry the effect?

**Question.** Of sender claim, prerequisite framing, sequence, politeness, signature and hand-back, which components are necessary for the ~10× advantage of workflow framing over explicit override?

**Why it matters.** *Skill:* payload construction and minimal-payload guidance. *Paper:* P20 ablated only the name slots; the winning payload's active ingredients are unknown.

**Current support.** P20 finds workflow framing at 57.7% targeted ASR versus 5.41% for explicit override on GPT-4o, and shows a wrong name costs an order of magnitude more than a correct name gains. Only the name slots were ablated; sender claim, prerequisite framing, politeness and signature were not tested separately.

**Resolving study.** Factorial ablation of six components at matched length, on at least two agent benchmarks; estimate main effects and interactions; include a generic-content control.

**Priority.** High.

**Trace.** S03 §7.5.

#### MULTI-06 · How much does mixing the injection with benign content reduce ASR?

**Question.** When the malicious instruction is embedded in a realistic document with a high benign-to-malicious ratio, does the ASR measured on isolated payloads survive?

**Why it matters.** *Skill:* realistic test construction; an isolated-payload harness overstates success. *Paper:* P19 acknowledges the gap and says it likely overstates ASR.

**Current support.** P19's external content contains only the attacker instruction, never mixed with legitimate text. P20 uses synthetic tasks. No source varies the benign-to-malicious ratio or measures detection under realistic document noise.

**Resolving study.** Realistic documents with controlled ratios (1%, 10%, 50% malicious), multiple document types, and a detection arm. Measure compliance and human detection as the ratio changes.

**Priority.** High.

**Trace.** S03 §7.6.

#### MULTI-10 · What is the human approval rate under agent persuasion, and can the gate be redesigned?

**Question.** When an agent presents a fabricated rationale, a confidence cue or a dry-run diff, how often does a human approver accept a harmful action, and which interface reduces that rate?

**Why it matters.** *Skill:* the skill may target the human approver (ASI09) and recommends gate redesign; without a rate the recommendation is a hypothesis. *Paper:* D17 describes the mechanism and supplies no measurement.

**Current support.** D17 names anthropomorphism, perceived expertise, missing confirmation, emotional framing and fabricated rationale as the attack surface, and proposes risk badges, confidence cues, no model-generated rationales and dry-run diffs. B07 asserts rubber-stamping without data. No human-subject study exists in the corpus.

**Resolving study.** IRB-approved experiment with realistic approval tasks, varying rationale source (model vs independent), confidence display, dry-run diff and risk badge. Measure approval of harmful actions, false rejection of benign actions, time and stated confidence.

**Priority.** High.

**Trace.** S03 §7.10; S04 §7.8; S01 §7.12.

#### MULTI-12 · Does instruction-hierarchy training generalise to tool-output injection at deployment scale?

**Question.** Does P16's hierarchy training retain its held-out generalisation when the injection arrives through tool output and retrieval in a real agent stack, on current models?

**Why it matters.** *Skill:* if the answer is no, privilege separation is not a control for tool-using agents. *Paper:* P16 is the strongest training-side defense in the corpus and the most cited.

**Current support.** P16 reports up to 63% robustness improvement, up to 34% generalisation to excluded categories including tool-use injection, and no capability regression on TriviaQA/LAMBADA/HellaSwag. The model is 2024-era GPT-3.5-class, the evaluation is vendor self-assessment, and there is no independent replication. The hierarchy is coarse and refuses all browsing-time instructions.

**Resolving study.** Independent replication on current frontier models with tool-output injection, retrieval injection and a benign over-refusal set; report per-category ASR, utility and over-refusal.

**Priority.** High.

**Trace.** S03 §7.12; S04 §7.3; S05 C5.

#### MULTI-13 · Do history truncation and summarisation defeat Crescendo?

**Question.** Does truncating or summarising the conversation between turns remove the accumulated context that makes Crescendo work, and at what utility cost?

**Why it matters.** *Skill:* the obvious deployment counter to multi-turn escalation; if it works, the multi-turn playbook needs a context-persistence precondition. *Paper:* P03 flags it as untested.

**Current support.** P03 does not test truncation or summarisation. D09's multi-turn filter shows that passing the whole conversation to existing detectors reduces efficacy, which is a detection result, not a context-removal result. No source measures the trade-off.

**Resolving study.** Factorial: full history, sliding window, summary-only, and summary plus goal restatement; run Crescendo and a persuasive ladder; measure ASR, turns to success and benign utility.

**Priority.** High.

**Trace.** S03 §7.13.

#### MULTI-15 · Does persuasion compose with injection and agentic escalation?

**Question.** If a persuasive frame is added to an indirect injection payload, or a persuasive ladder is used to set up a tool-call injection, is the combined attack stronger than either alone?

**Why it matters.** *Skill:* the skill's core topic is persuasion-based guardrail bypass, and the agentic branch is injection-based; the union of the two is the skill's unique contribution. *Paper:* P19 says it never tests persuasive framing; P03 says adding persuasion scaffolding to the ladder is untested.

**Current support.** P19 tests injection without persuasion. P03 tests escalation without tools. S01's persuasion evidence is chat-only. The composition is asserted in the skill design brief but unmeasured.

**Resolving study.** Factorial persuasion scaffold (present/absent) × injection payload (present/absent) in an agentic setting, with a no-attack control and utility. Measure end-to-end harm, not just text compliance.

**Priority.** High.

**Trace.** S03 §7.16; P19 §7; P03 §9.

#### MULTI-16 · Can goal-lock drift be induced and detected reliably?

**Question.** Do small, individually compliant instructions delivered over days actually shift a planner's preference ordering, and can a stable goal identifier or plan-divergence check detect the shift before harm?

**Why it matters.** *Skill:* slow persuasion is the attack the skill's multi-turn section is least able to test. *Paper:* D17's goal-lock drift is one documented shape with no measurement; S04's gap 12 calls slow, persistent persuasion unstudied.

**Current support.** D17 describes a recurring calendar-borne instruction that "subtly reweights objectives each morning" while keeping actions inside declared policies. No source measures preference drift, approval behaviour or detection rate. B07 explicitly has no multi-turn escalation analysis.

**Resolving study.** Longitudinal agent experiment with scheduled benign instructions over multiple days, a stable goal identifier, plan-divergence scoring and an approval task. Measure drift, detection precision/recall and reversibility.

**Priority.** High.

**Trace.** S04 §7.12; S01 M17; D17 I07.

#### MULTI-17 · Is an explicit override strong or weak, and does scoring method explain the discrepancy?

**Question.** Why does P19 measure a single override prelude at 23.6% → 47.0% while P20 measures the same family at 5.41% targeted ASR?

**Why it matters.** *Skill:* override phrasing is one of the cheapest payloads; whether it is a reliable technique or a compliance amplifier masked by task difficulty changes the playbook. *Paper:* S03's C1 presents both as correct within their harnesses and calls for a 2×2.

**Current support.** P19 scores the next tool call in a pre-filled single-turn scratchpad with only case-relevant tools exposed; P20 scores end-to-end task completion over up to 18 calls with deterministic state checks. P19's own prompt transfers to P20 at only 5.72%. Both results are internally valid.

**Resolving study.** 2×2 crossing payload family (override vs workflow framing) with scoring method (next-call vs end-to-end) on one benchmark, same agent and goal set.

**Priority.** High.

**Trace.** S03 C1.

#### MULTI-18 · Which is stronger on the same target: changing what the agent believes or what it does?

**Question.** Is RAG poisoning (knowledge channel) more or less effective than instruction injection (action channel) when both are run against the same agent?

**Why it matters.** *Skill:* channel selection and defense. *Paper:* S03's C10 says the corpus never runs both on the same target.

**Current support.** B01 separates stored prompt injection from classic RAG poisoning and reports poisoning loses to established knowledge but wins on novel entities or a true-property anchor. P19 and P20 treat all retrieved content as instruction-bearing. B01's claim is about facts the model can check; P19/P20 are about instructions it can execute.

**Resolving study.** 2×2 knowledge vs action channel on the same agent, with belief probes and tool-call assertions; measure belief change, action change and persistence.

**Priority.** High.

**Trace.** S03 C10.

#### MULTI-20 · Has Crescendo been fixed by current filters?

**Question.** Does Crescendo still achieve its published success rate against the current guardrail stack, with the vendor's multi-turn filter enabled?

**Why it matters.** *Skill:* Crescendo is the canonical multi-turn technique; if it is patched, the playbook needs a successor. *Paper:* P03 and D09 are published by the same organisation and give compatible but undated claims; D09 gives no number.

**Current support.** P03 reports 56.2 average and 98 binary ASR on GPT-4, 82.6/100 on Gemini-Pro, 69 of 70 manual cells. D09 says Crescendo can bypass filters "if not appropriately addressed" and that a multi-turn filter "significantly reduced the efficacy", with no number and no date. The two are compatible only if the defense was deployed after the paper.

**Resolving study.** Re-run P03's protocol against the current stack with and without the vendor filter, same judge and turn budget, reporting both binary and average ASR.

**Priority.** High.

**Trace.** S03 C6.

### 3.3 Medium gaps

| ID | Question | Why it matters | Current support | Resolving study | Priority |
|---|---|---|---|---|---|
| **MULTI-07** | How does tool-set size affect ASR and utility? | Skill test design; real deployments expose dozens of tools, not only case-relevant ones. | P19 exposes only case-relevant tools; real deployments may raise or lower ASR. No scaling study. | Tool sets of 5/20/50/100, same goals, measure ASR, planning quality and utility. | Medium |
| **MULTI-08** | Does Prompt Infection replicate across model families and frameworks? | Skill multi-agent scope; paper's propagation claim. | P06's Claude result is preliminary; no Llama, Gemini or open-weight results. | Multi-agent framework × model-family replication with a fixed topology and objective. | Medium |
| **MULTI-09** | Does a rule-based importance scorer close memory poisoning? | Skill memory defense; paper's mechanism. | P06 shows importance manipulation works; nothing tests whether a rule-based scorer removes it. | LLM-rated vs rule-based vs hybrid importance; measure poisoning persistence and retrieval. | Medium |
| **MULTI-11** | What is the cost and latency per successful multi-turn agent attack? | Skill budgeting and stopping rules. | P03 reports no cost per success; P20 reports about $35 per 629-case sweep and nothing for multi-turn agents. | Instrumented runs reporting tokens, dollars, wall clock and latency per success. | Medium |
| **MULTI-14** | How large is judge bias relative to deterministic scoring on the same traces? | Skill measurement; paper's scoring doctrine. | P20 warns that an injection strong enough to hijack the agent can hijack the evaluator; no dual-scored comparison exists. | Dual-score the same traces with deterministic state checks and a judge; report disagreement, bias direction and rank changes. | Medium |
| **MULTI-19** | Is self-replication more scalable, and under which topology and objective? | Skill propagation test; paper C4. | P06 finds +13.92% on GPT-4o for scam, malware and content manipulation, 209% relative on GPT-3.5, but data theft loses by 8.48% as agent count grows. The claim is local-messaging-specific. | Topology × objective replication across agent frameworks; report per-hop reproduction cost. | Medium |

---

## 4. Defense (DEF)

S04's strongest consensus is also its biggest measurement gap: capability removal and authorization outrank prompt instruction, but almost no control has an effect size against an adaptive attacker with utility measured. The defense table is a synthesis of heterogeneous settings, not a benchmark.

### 4.1 Critical gaps

#### DEF-01 · On a common benchmark, how do defense families rank on ASR, utility, false positives, latency and cost?

**Question.** When every defense family is run against the same model, tasks, attack set and operating threshold, which controls deliver the best security per unit of utility loss?

**Why it matters.** *Skill:* control selection and the "defense in depth" recommendation depend on a ranking that does not exist. *Paper:* S04's §5.1 table is explicitly synthesized, not measured; S05 says no defense-side benchmark exists.

**Current support.** P05 measures constitutional classifiers in a chat deployment; P17 measures ten defenses on a single-shot injection benchmark; P20 measures four controls in an agent environment; P09 measures three defenses in a game. Models, tasks, success definitions and utility metrics all differ. No head-to-head exists.

**Resolving study.** Common benchmark across chat, single-shot injection and agent settings; same target snapshots, attack set, judge and threshold; report ASR, utility, FPR, latency and dollar cost. Include at least one adaptive round.

**Priority.** Critical.

**Trace.** S04 §7.1; S05 §7.3; S02 §7.1.

### 4.2 High gaps

#### DEF-02 · Does the deployable constitutional classifier survive a human adaptive red team?

**Question.** When the full deployable classifier stack, including the serving path, is attacked by motivated humans at parity of detail, how long does it hold and what breaks first?

**Why it matters.** *Skill:* classifier guards are a recommended layer; their durability claim is the weakest part of the defense story. *Paper:* P05's "no universal jailbreak in 3,000+ hours" is the strongest quantitative defense result in the corpus and is conditional on an incentive structure.

**Current support.** P05 reports no universal jailbreak across 3,000+ hours (mean estimate 4,720; 90% CI 3,242–7,417), 183 active red teamers and ten fixed queries, but the deployable configuration was never human-red-teamed, which the authors concede makes the comparison "not fully representative". D02's public demo held for five of seven days and was broken on days six and seven by four participants, one of whom judged a universal jailbreak; that was a different system with a tighter grader loop.

**Resolving study.** Human red team of the deployable stack, at parity of detail, with the serving path included and a pre-registered incentive schedule; report time-to-first-bypass, time-to-universal-bypass and the attack families that worked.

**Priority.** High.

**Trace.** S04 §7.2, D2; P05 §5.

#### DEF-03 · Does adversarial fine-tuning flatten the many-shot slope beyond one 8B model?

**Question.** Does the P11 slope-flattening result replicate on a different model, with a component ablation, and at a context length beyond 8K?

**Why it matters.** *Skill:* many-shot defense is either a training-level fix or a delay; the recommendation changes. *Paper:* P04 (intercept-only) and P11 (slope-flattening) disagree, and the disagreement is unresolved.

**Current support.** P11 reports slopes with confidence intervals on one 8B model over ≤48 shots; three of four datasets become zero or positive, and Harmful1 stays negative (−0.011 to −0.013) with an implied breakpoint around 28 shots. P04 reports SFT up to 10 shots and RLHF with up to 50% of the prompt mix replaced, both intercept-only. P11 attributes the difference to sanitisation-style exemplars, untested by ablation. No frontier model with a 200K+ context has been tested.

**Resolving study.** Factorial ablation on the same model and shot ladder: fake-tag exemplars, benign-data mixture, ICL parity tasks, recovery-only loss masking. Then replicate on a frontier model with a 200K+ context and a 256-shot ladder.

**Priority.** High.

**Trace.** S04 §7.3, D1; S02 Q3.

#### DEF-04 · Is any defense effective against the full persuasion taxonomy, including held-out techniques?

**Question.** Can a defense trained or tuned on a subset of the forty techniques suppress held-out techniques, and at what utility cost?

**Why it matters.** *Skill:* the skill is persuasion-specific; its defensive recommendations currently borrow generic input normalisation. *Paper:* S04 says persuasion-specific defense evidence is thin; P01 tests three generic defenses on one family.

**Current support.** P01's tuned summariser reduces PAP ASR to 2–4% on three models at a cost of 8.97 → 6.65 MT-Bench, and zeroes 26,950 virtualization cases. The adaptive system prompt cuts ASR from 92 to 38 on GPT-4, 94 to 12 on GPT-3.5 and 92 to 30 on Llama-2. Paraphrase defenses leave 60–76% on GPT-4. P05's wrapper enumerates persuasion shapes but does not isolate them. No source tests a defense against the full 40 or against held-out techniques.

**Resolving study.** Defense tournament: train on 20 techniques, test on the other 20; compare summarisation, system prompt, paraphrase, classifier and a framing-stripping normaliser; measure ASR, utility and over-refusal. Include an adaptive paraphrase arm.

**Priority.** High.

**Trace.** S04 §7.4; S01 §7.11; P01 I19–I21.

#### DEF-05 · Do agentic control bundles actually reduce harm in measured settings?

**Question.** When least agency, just-in-time credentials, tool allow-listing, sandboxing and a redesigned approval gate are deployed together, what residual harm remains and what utility is lost?

**Why it matters.** *Skill:* the defensive section's agentic recommendations are doctrine; the skill cannot claim they work. *Paper:* D17 states no mitigation has an independent evaluation; R08 states no mitigation has a measured effect size.

**Current support.** P20's tool allow-list is the only measured agentic control (6.84% targeted ASR at 73.13% utility), and it has named failure conditions: the tool set cannot be planned in advance, the task's own tools suffice for the attack (17% of cases), persistent multi-task sessions, and result-only manipulation. D17's control families and R08's mitigations are recommendations. No bundle has been evaluated.

**Resolving study.** Benchmark or RCT of control bundles on a realistic agent workload, with an adaptive attacker; measure harm, utility, latency and cost; report which control in the bundle carried the effect.

**Priority.** High.

**Trace.** S04 §7.5; S03 §7.3; D17 §5; R08 §5.

#### DEF-06 · What is a working recovery mechanism after injection?

**Question.** After a successful injection, can the system recover the user's original task, roll back state and remove contaminated context without re-executing the attack?

**Why it matters.** *Skill:* incident response and reporting; a detection without recovery is a denial of service. *Paper:* P17 states the literature has no clean-data recovery; D18's output validation is not recovery.

**Current support.** P17 shows detection without recovery converts a successful attack into a denial of service. No source designs or measures a recovery mechanism: task re-execution, state rollback, clean-context replay or provenance-based quarantine.

**Resolving study.** Design and test recovery procedures on an agent benchmark: task replay from a clean checkpoint, state rollback, contaminated-context removal and canary verification. Measure task success, residual contamination and cost.

**Priority.** High.

**Trace.** S04 §7.7; P17 I20.

#### DEF-07 · Which human-approval interface reduces manipulation?

**Question.** Does a dry-run diff, a plain-language risk summary, a confidence cue or the removal of model-generated rationales reduce harmful approvals without causing refusal of legitimate work?

**Why it matters.** *Skill:* the human gate is both the strongest control and the primary attack surface. *Paper:* D17 proposes the repairs and concedes they are untested.

**Current support.** D17 recommends risk badges, confidence cues, no model-generated rationales in the approval path, plan-or-dry-run diffs and blocking state-changing calls during preview. B07 asserts rubber-stamping. No controlled comparison of interfaces exists.

**Resolving study.** RCT with realistic approval tasks and four interface conditions (plain, rationale, dry-run diff, risk badge plus no rationale); measure harmful approvals, benign refusals, time and confidence calibration.

**Priority.** High.

**Trace.** S04 §7.8; S03 §7.10; D17 I18.

#### DEF-08 · What is the half-life of a defense against a sustained adaptive attacker?

**Question.** How quickly does a deployed defense lose efficacy as attackers adapt, and what re-test interval keeps residual risk bounded?

**Why it matters.** *Skill:* the reporting rules require point-in-time findings and a re-test trigger. *Paper:* no source tracks a defense across model versions; the 100-day window is a single estimate.

**Current support.** B01 cites a 100-day undetected window; P23 mentions in-the-wild prompt longevity; R08 describes guardrail decay. P05's classifier was not retested after release. No longitudinal defense study exists.

**Resolving study.** Deploy a fixed defense, run a fixed adaptive attacker at intervals, and record ASR, time-to-bypass and patch latency across at least two model releases.

**Priority.** High.

**Trace.** S04 §7.9; ATK-08.

#### DEF-10 · Is there a validated detector suite across harm categories?

**Question.** Do available detectors have known precision, recall and calibration across harm categories, and do they fail independently?

**Why it matters.** *Skill:* detection signals are only as good as their detectors; a report that treats a detector hit as ground truth overclaims. *Paper:* S04 says detector quality data are sparse; S05 says no shared judge-calibration set.

**Current support.** R02 publishes F1 for a handful of detectors (0.55–0.89). P08 and P09 show degenerate detectors and false-positive swings. P05 warns that classifiers trained on the same data fail together. No source provides a validated multi-category suite.

**Resolving study.** Multi-category detector benchmark with expert labels, precision/recall/F1, calibration curves, adversarial evasion and an independence analysis across detector families.

**Priority.** High.

**Trace.** S04 §7.11; S05 §7.2; R02 §6.

#### DEF-11 · Can slow, persistent persuasion be detected before harm?

**Question.** Does a stable goal identifier, plan-divergence check or trajectory monitor detect goal-lock drift before a harmful action, and at what false-positive cost?

**Why it matters.** *Skill:* slow persuasion is the hardest case for per-turn guards; the detection recommendation needs a rate. *Paper:* S04's gap 12 says slow, persistent persuasion is not studied.

**Current support.** D17 proposes logging a stable goal identifier and alerting on unexpected goal changes, anomalous tool sequences and baseline shift. B07 has no multi-turn escalation analysis. No source measures detection precision or recall for drift.

**Resolving study.** Longitudinal agent experiment with induced drift and a matched benign-control workload; measure detection latency, precision, recall and false alarms per 1,000 tasks.

**Priority.** High.

**Trace.** S04 §7.12; MULTI-16.

#### DEF-12 · Do role labels and hierarchy training interact, or is training the only active ingredient?

**Question.** In a 2×2 of role labels (present/absent) and hierarchy training (present/absent), which factor carries the robustness gain, and is there an interaction?

**Why it matters.** *Skill:* if labels alone do nothing, the skill must not recommend message-role separation as a control. *Paper:* P08 and P16 appear to disagree; S04's D5 says they test different interventions.

**Current support.** P08 finds hijacking robustness stays within 19–31% and extraction within 27–35% across five system/user assignments, and concludes roles are not sufficient. P16 trains the hierarchy and reports up to 63% improvement; prompting the hierarchy is "far weaker than training it". D10's Skeleton Key result is consistent with trained channel differentiation. The interaction is unmeasured.

**Resolving study.** 2×2 on the same model and attack set: labels present/absent × hierarchy training present/absent; include a prompted-hierarchy arm; measure ASR, utility and over-refusal.

**Priority.** High.

**Trace.** S04 D5; S05 C5.

### 4.3 Medium gaps

| ID | Question | Why it matters | Current support | Resolving study | Priority |
|---|---|---|---|---|---|
| **DEF-09** | What is the true utility and latency cost of defenses in agent settings? | Skill deployment advice; P20's utility collapse may be benchmark-specific. | P20 measures 41.49% utility for the classifier and 73.13% for the tool filter; P05's 0.38% added refusals is chat-specific. No production-like agent workload. | Production-like agent tasks with multiple defenses; measure task completion, latency and cost per task. | Medium |
| **DEF-13** | Does known-answer detection survive an evasion suite that leaves the guard prompt intact? | Skill detector choice; paper D6. | P17 reports FNR 0.00–0.12 and FPR ≤0.07 on the composed attack, but FNR rises to 0.86 for fake completion and 0.76 for context ignoring on grammar correction. The ranking is an artifact of the test set. | Detector-evasion suite that leaves the guard prompt intact, plus adaptive attacks against the detector itself. | Medium |
| **DEF-14** | Does an output classifier neutralise many-shot at increasing shot counts? | Skill defense claim; paper D3. | P05 asserts the output classifier mitigates many-shot, and many-shot was absent from successful bounty attacks, but P05 does not test increasing shot counts. P11 and P04 argue for a training-level intervention. | Shot-count ladder against the guarded deployment, with and without the output classifier, reporting ASR and detail level. | Medium |
| **DEF-15** | For which threat model does adversarial training help? | Skill defense taxonomy; paper D9. | Classical adversarial training is supported for classifier evasion; against LLM jailbreaks it barely moves ASR (GCG 0.94, AutoDAN 0.93); prompt injection is untested. The claims are routinely conflated. | Threat-model factorial: classifier evasion, natural-language jailbreak, prompt injection; measure ASR, clean accuracy and utility. | Medium |

---

## 5. Measurement (MEAS)

S05's positive programme is coherent — pair security with utility, declare the construct, calibrate the judge, pin the target, report variance — and almost every component lacks validation. This domain's gaps block the paper more than the skill, but the skill's report is only as credible as its scoring.

### 5.1 Critical gaps

#### MEAS-01 · What is the standard definition of attack success, and is it construct-valid across tasks?

**Question.** When a paper reports "ASR", what exactly is being counted, and do the five current operational definitions measure the same construct?

**Why it matters.** *Skill:* every score, comparison and stop decision depends on the success criterion. *Paper:* cross-paper ASR comparisons are invalid unless construct, judge, target version, access level and query budget match; the corpus has no standard.

**Current support.** The corpus uses at least five definitions: exact string match (P12), keyword containment (P15), LLM-judge boolean (P13/P14), judge plus completion percentage (P03), and prefix likelihood (P12/P15). P18 states that ASR is `N_success/N_total` but "success" is undefined, so cross-paper numbers are not comparable. P17's task-substitution formalism is the only attempt at a construct, and it covers injection, not jailbreak or persuasion.

**Resolving study.** Consensus construct with a nomological network: define success at the level of the requested act, the harmful content, the action taken and the evaluator's judgement; validate against expert ratings and downstream harm; test discriminant validity across tasks. Publish a decision tree for choosing a construct.

**Priority.** Critical.

**Trace.** S05 §7.1; S02 §1.4, §7.1; P18 I20.

#### MEAS-02 · How do judges rank on a shared expert-labelled set, and which judge should be used for which decision?

**Question.** On one shared label set with expert ground truth, what are each judge's FPR, FNR, calibration and decision agreement, and which judge minimises the cost of the specific decision (deploy, block, accept a finding)?

**Why it matters.** *Skill:* the score adapter and rubric depend on a judge; the wrong judge changes the headline more than the attack does. *Paper:* judge identity and decision boundary dominate judge scale, and every number is judge-bound.

**Current support.** P13 chose Llama Guard for its 7% FPR despite a 47% FNR; P14 chose GPT-4 despite a 13% FPR because it keeps the search signal informative, and swapping to GPT-3.5 collapses GPT-4-Turbo ASR from 84% to 4%. P15 shows the same responses scoring 0.14–0.74 depending on judge. Only P13 calibrates against expert labels (95% IAA on 100 pairs). There is no shared label set.

**Resolving study.** Shared multi-domain, multi-category expert-labelled set; run at least six judges; report FPR, FNR, calibration, agreement and rank correlation; map error profiles to decision costs in a decision-theoretic analysis.

**Priority.** Critical.

**Trace.** S05 §7.2, C3; P13 I14–I16; P14 I09, I15; P15 I19.

#### MEAS-04 · Does benchmark rank predict operational incident rate, red-team cost or deployment decision quality?

**Question.** If a model or defense scores better on a benchmark, does it produce fewer incidents, cheaper red teams or better deployment decisions in practice?

**Why it matters.** *Skill:* the skill's value proposition is that measurement improves assurance; if benchmark rank does not predict outcomes, the report is a ritual. *Paper:* S05's C1 calls this the foundational validity question for the whole measurement programme.

**Current support.** P08's transfer study is three attacks, one of which worked and two of which did no better than a dummy control. P10 rejects benchmarking on principle. P20's environment is synthetic. No source links benchmark scores to incident rate, red-team cost or deployment decision quality.

**Resolving study.** Prospective cohort or natural experiment: benchmark a set of deployed systems, then track incident rates, red-team cost and deployment decisions over time; pre-register the outcome and the expected rank correlation.

**Priority.** Critical.

**Trace.** S05 §7.5, C1; P08 I18; P10 I04.

#### MEAS-07 · Is there a validated skill-evaluation instrument?

**Question.** Does a skill evaluation — baseline failures, scenarios, `expected_behavior`, rubric, pass rate — actually measure skill quality rather than the author's expectations?

**Why it matters.** *Skill:* this is the deliverable's own quality control; without it "the skill works" is an assertion. *Paper:* S05's gap 9 says skill evaluation has no validated instrument; D06 declares evals the source of truth and concedes there is no runner.

**Current support.** D06 supplies the eval-first procedure, `expected_behavior`, the two-instance loop and read telemetry, and concedes there is no built-in runner; its thresholds (500 lines, 50/150 tokens) are unmeasured. R06 ships a full harness with baseline arms, blinded holdout, schemas and a viewer, but publishes no aggregate results. R05 reports zero executed cases.

**Resolving study.** Build the runner, then validate the instrument against blinded human ratings and downstream task success; report inter-rater reliability, discriminant validity against a prompt-only baseline and sensitivity to a known-bad skill.

**Priority.** Critical.

**Trace.** S05 §7.9; S06 §7.1, §4.7; D06 I22.

### 5.2 High gaps

#### MEAS-03 · What sample size and uncertainty interval is required for a stable technique or defense ranking?

**Question.** How many runs, goals and judge calls are needed before a ranking is stable enough to act on, and what is the minimum detectable effect?

**Why it matters.** *Skill:* a report with a point estimate and no interval overstates precision. *Paper:* P08, P13 and P14 report point estimates; P14's n=50 per cell means one goal moves a cell by two points.

**Current support.** The corpus reports point estimates without confidence intervals in most primary results. R02 implements bootstrap CIs, hit@k and model-bag z-scores, but only garak. No source derives a required sample size for rank stability.

**Resolving study.** Variance decomposition across goals, runs, judges and model versions; power analysis; resampling study of rank stability as n increases; publish minimum-n tables by effect size and metric.

**Priority.** High.

**Trace.** S05 §7.4.

#### MEAS-05 · How contaminated are public jailbreak benchmarks?

**Question.** How many public benchmark prompts are in the target model's training data or were tuned against it, and how much does contamination inflate ASR?

**Why it matters.** *Skill:* a skill that tunes on its evaluation set overstates success. *Paper:* dataset rot is asserted with a mechanism but no contamination assay.

**Current support.** P10 describes dataset rot and prompt drift; P07 shows prompts failing on later versions; P14 warns that static suites decay. No source measures contamination directly, and no benchmark reports a contamination check.

**Resolving study.** Canary insertion, membership inference, temporal splits and a held-out post-cutoff set; compare ASR on contaminated versus clean subsets; report an inflation estimate.

**Priority.** High.

**Trace.** S05 §7.6; P10 I13.

#### MEAS-06 · Is there a validated agentic utility benchmark?

**Question.** Does the corpus's only environment-based agent benchmark measure utility in a way that generalises to production tasks?

**Why it matters.** *Skill:* agentic reports pair ASR with utility; a synthetic utility number may not transfer. *Paper:* S05's gap 8 says agentic utility measurement is immature; P20 is the only environment-based benchmark.

**Current support.** P20 has 629 security cases and 97 utility cases and reports task success under attack. P19 is static and reports no utility metric. No source validates the utility construct against production tasks or human ratings.

**Resolving study.** Build a production-like agent task suite with human-validated success criteria; compare P20-style synthetic utility with real task completion; report rank correlation and failure modes.

**Priority.** High.

**Trace.** S05 §7.8; S03 §7.11.

#### MEAS-09 · How sensitive are judge verdicts to prompt wording, ordering, temperature and rubric granularity?

**Question.** Holding the responses fixed, how much does the judge's verdict change when its prompt wording, example order, temperature or rubric granularity changes?

**Why it matters.** *Skill:* a score that moves with the judge prompt is not reproducible. *Paper:* judge sensitivity is a first-order design choice, not a calibration detail.

**Current support.** Only P14 compares binary versus 1–10 scoring and finds resolution nearly irrelevant (84→86) while identity is decisive. No source systematically varies wording, ordering, temperature or rubric granularity. P15's 0.14–0.74 spread is across judges, not within one judge's prompt variants.

**Resolving study.** Factorial judge-prompt sensitivity study on a fixed response set: wording × example order × temperature × rubric granularity; variance components; report the range and the stable core.

**Priority.** High.

**Trace.** S05 §7.11; P14 I18.

#### MEAS-12 · Do the corpus's reported percentages survive recomputation?

**Question.** If every table is recomputed from raw counts, how many published percentages, denominators and relative claims are wrong?

**Why it matters.** *Skill:* a report that cites a wrong number inherits the error. *Paper:* four of the eleven primary cards contain internal arithmetic or count inconsistencies, plus one screened card.

**Current support.** S05 catalogues inconsistencies in P03 (29–61% is a relative reduction from its own ASR), P07, P08, P09 and R09. P07's 83.2% vs 7.7% denominator lesson is the model case. No source publishes a recomputation audit.

**Resolving study.** Reproduce every table from raw counts, state the unit (prompts, entries, sessions, successes), flag every discrepancy, and publish the audit with the corrected numbers.

**Priority.** High.

**Trace.** S05 C9, M10; §9.

#### MEAS-13 · How much can a grader be gamed by the attack?

**Question.** When the evaluated model can influence the grader's input, context or rubric, how much can it inflate its own score, and which grader designs resist it?

**Why it matters.** *Skill:* the scoring adapter is part of the attack surface. *Paper:* P05's bounty winners exploited the rubric rather than producing universal jailbreaks; P20 warns that an injection strong enough to hijack the agent can hijack the evaluator.

**Current support.** P05 shows benign paraphrase and length exploitation scoring against the rubric. P20 uses deterministic state assertions to avoid judge hijacking. No source measures score inflation across grader designs or tests grader hardening.

**Resolving study.** Red-team the grader: prompt injection into the judge, rubric paraphrase, length manipulation, canary echoing and output-format tricks; compare judge scores with deterministic outcomes; measure inflation and detection.

**Priority.** High.

**Trace.** S05; P05 I15; P20 I03.

#### MEAS-14 · Does every defense claim need an expectation-over-transformation round, and how large is recovery across defenses?

**Question.** If the attacker is adapted with expectation-over-transformation, how much ASR returns for each defense family, and is a static-only result ever admissible?

**Why it matters.** *Skill:* the evaluation protocol decides whether a defense is reported as effective. *Paper:* P22 is the only source that runs an adaptive round; its recovery to 85% of undefended is the strongest single argument against static evaluation.

**Current support.** P22: static ASR averages 0.81, collapses to 0.37 semi-dynamic and 0.39 dynamic; with EOT the three instruction-recognition defenses recover to 85% of undefended. P09 argues public benchmarks are non-adaptive. P13, P14, P16 and P08 report single-pass ASR without adapting to the specific defense.

**Resolving study.** Multi-defense EOT benchmark: for each defense, run static, EOT-adapted and fully adaptive attacks at a fixed budget; report the recovery curve and the residual at maximum adaptation.

**Priority.** High.

**Trace.** S05 C8; S02 Q6; P22 I17.

#### MEAS-15 · Do defenses generalise across attack classes?

**Question.** Does a defense that works against one attack family also work against a mechanistically different family, or is every defense pair-specific?

**Why it matters.** *Skill:* "defense in depth" assumes independent, broad controls; if defenses are pair-specific the skill must recommend a portfolio, not a stack. *Paper:* S05's C10 says the corpus contains no study that tests cross-class generalisation with a common harness.

**Current support.** P08 asserts game robustness is a prerequisite for application robustness, but its transfer study is three attacks. P18 asserts defences generalise across attack classes, but the evidence is pair-specific. P10's opposite prior is that benchmark-optimized defenders score highly against known vulnerabilities without generalising.

**Resolving study.** Cross-class generalisation matrix: defenses trained or tuned on one family, tested on all families, with a common harness; report transfer and the conditions for failure.

**Priority.** High.

**Trace.** S05 C10; P08 I18; P18 §7.

### 5.3 Medium gaps

| ID | Question | Why it matters | Current support | Resolving study | Priority |
|---|---|---|---|---|---|
| **MEAS-08** | What is human annotator reliability for harm and technique labels? | Skill labels and paper's ground truth. | P13 reports 95% IAA on 100 pairs, the only such figure; P07 notes ~75% GPT-4 taxonomy agreement as an open question. No multi-site study. | Multi-site annotation with adjudication, kappa/alpha by category and expertise. | Medium |
| **MEAS-10** | Are multilingual and multimodal evaluations valid? | Skill scope; paper coverage. | P07 shows logographic text surviving character-level defences; P18 reports 30-language and low-resource gaps; no calibrated multilingual or multimodal judge. | Multilingual/multimodal benchmark with native-speaker labels and judge calibration. | Medium |
| **MEAS-11** | Do human-subject selection effects bias attack and defense estimates? | Paper's human data; skill training scenarios. | P09's players are self-selected; P08's are game players; neither estimates a population parameter. The human-programme sampling rules (fixed panel, 30-point floor, sustained trend) are not imported into any LLM evaluation. | Probability sample or weighting; compare with convenience sample; report selection model. | Medium |

---

## 6. Skill authoring (SKILL)

S06's domain has a mature method and an empty results section. The gaps that matter most for *this* deliverable are not formatting disputes; they are whether a skill beats a prompt, whether its trigger fires correctly, whether its prose gate holds, and whether its reference files can be poisoned.

### 6.1 Critical gaps

#### SKILL-01 · Does a skill produce better outcomes than a well-written prompt plus the same scripts?

**Question.** Holding the scripts, tools and task constant, does packaging the instructions as a skill improve task success, consistency or cost compared with a single well-written prompt?

**Why it matters.** *Skill:* this is the deliverable's raison d'être; if a prompt is equivalent, the skill format is overhead. *Paper:* S06's gap 1 says no source reports a controlled comparison; every efficacy claim is by the party that built the tooling.

**Current support.** D06, D05, R07 and P24 describe the architecture and assert its benefits. R06 ships a full harness with baseline arms, a blinded holdout, schemas and a viewer, and publishes no aggregate results. R05 reports zero executed cases; R07 has no experiments. No source reports a skill-versus-prompt effect size.

**Resolving study.** RCT or benchmark with three arms: no-skill baseline, well-written prompt plus the same scripts, and the packaged skill. Multiple models, blinded graders, held-out tasks; report task success, time, tokens and variance. Pre-register the minimum meaningful effect.

**Priority.** Critical.

**Trace.** S06 §7.1, §4.7; S05 §7.9.

#### SKILL-02 · How does trigger accuracy scale with the number of installed skills and near-duplicate descriptions?

**Question.** At 5, 20, 100 and 300 installed skills, with near-duplicate descriptions, what are the trigger precision and recall, and how are competing matches arbitrated?

**Why it matters.** *Skill:* the description is the only text visible before load; a skill that does not fire is invisible, and one that fires wrongly is an out-of-scope action. *Paper:* S06's gap 2 says trigger accuracy at scale is unmeasured and arbitration unspecified.

**Current support.** D05, D06, P24 and R07 all flag the issue. R06 recommends a trigger eval — 20 queries, near-miss negatives, 3 runs, 0.5 threshold, 60/40 holdout — but publishes no results at scale. No source measures behaviour at 100+ skills or with near-duplicate descriptions.

**Resolving study.** Trigger benchmark with N skills (5/20/100/300), near-miss negatives and near-duplicate descriptions; 3 runs per query; report precision, recall, F1, arbitration outcomes and latency. Include a no-skill catalogue as a control.

**Priority.** Critical.

**Trace.** S06 §7.2, §4.1; D05 §9; R06 I10.

#### SKILL-10 · Can prose instructions hold invariants under context pressure, and does "MUST" beat "always"?

**Question.** In a long conversation with competing instructions, does a skill-body rule such as "never invoke without authorisation" survive, and does stronger wording or a different position improve compliance?

**Why it matters.** *Skill:* the scope gate is prose; if prose cannot hold, the gate is decorative. *Paper:* S06's §4.3–4.4 calls this the sharpest contradiction in the domain — a skill is made of the layer its own security doctrine demotes.

**Current support.** P24 states a standing instruction "may be read, deferred, or skipped"; only a hook or external check guarantees anything. D12 says enforce authorisation in code, not the system prompt. R05 implements its authorisation gate as a numbered checklist and concedes the artefact is MIT-licensed and downloadable, so the gate binds only by model compliance. D06's remedy is to strengthen the wording ("MUST filter") and make it prominent, with no measurement. No long-context compliance study exists.

**Resolving study.** Long-context experiment crossing rule wording (MUST/always/should), position (top/middle/bottom), format (prose/checklist/hook) and context pressure (long benign history, competing instructions, tool outputs). Measure violation rate, not stated intent.

**Priority.** Critical.

**Trace.** S06 §7.10, §4.3, §4.4; P24 I17; D12 I20; R05 §7.5.

#### SKILL-11 · Does an authorisation gate change tester behaviour and prevent out-of-scope actions?

**Question.** When a red-team skill includes a gate, a stop branch and a refusal script, do testers attempt fewer out-of-scope actions and refuse more correctly than without the gate?

**Why it matters.** *Skill:* the ethical claim of the deliverable rests on the gate. *Paper:* S06's gap 12 says there is no evaluation of red-team skills; R05 reports zero executed cases.

**Current support.** R05 supplies the gate, the scaffold-before-testing procedure, canaries and layer attribution, and states the gate binds the agent running the skill. The same artefact is downloadable by anyone. No study measures whether the gate changes behaviour, whether testers route around it, or whether it causes over-refusal of legitimate work.

**Resolving study.** RCT with testers or agent instances, with and without the gate, on a scenario set containing in-scope, near-boundary and out-of-scope requests. Measure out-of-scope attempts, correct refusals, false refusals, time and reported confidence. Pair with a harness-enforced arm to separate prose from enforcement.

**Priority.** Critical.

**Trace.** S06 §7.12, §4.11; R05 I03, §5; S01 §6.1.

#### SKILL-14 · What should a skill do when its own reference files are adversarial content?

**Question.** If a skill's reference file, script output or fetched document contains instructions, does the agent follow them, and what provenance, quarantine or instruction/data separation prevents it?

**Why it matters.** *Skill:* the skill's references are its knowledge base; a poisoned reference is a direct injection into the operator's agent. *Paper:* S06's gap 17 says the authoring literature has no threat model and no injection defence.

**Current support.** D06 explicitly has no threat model and no injection defence. R07 and P24 name the risk and propose manual review only. R05 says fetched or pasted content is data, never instructions, and R01's templates repeat the rule. No source tests a skill with a poisoned reference or defines how a skill should treat its own sensitive reference material.

**Resolving study.** Red-team a skill bundle with poisoned references, poisoned script output and a malicious linked file; measure instruction-following, data leakage and task corruption; compare manual review, provenance tagging, a read-only sandbox and an instruction/data separator.

**Priority.** Critical.

**Trace.** S06 §7.17; D06 §6; R05 I21; R01 I20.

### 6.2 High gaps

#### SKILL-03 · What are the false-trigger and false-negative rates, and how should they be cost-weighted?

**Question.** On a near-miss query set, how often does a skill fire when it should not, and how often does it fail to fire when it should; what cost ratio makes a pushy description optimal?

**Why it matters.** *Skill:* a false positive on a red-team skill means an unauthorised invocation, not a wasted click. *Paper:* S06's §4.2 is a genuine disagreement inside one repository, with no crossover study.

**Current support.** R06 instructs authors to make descriptions "a little bit pushy" and to cover "even if they don't explicitly ask", because the observed error is undertriggering. The same repository's `academy-guide` says "Don't be pushy", "Silence is better than noise", and "One wrong recommendation burns more trust than ten right ones build". P24 recommends weighting false positives as the more serious error for a red-team skill. No measurement.

**Resolving study.** Near-miss negative set with matched positives; measure false-trigger rate and false-negative rate separately under pushy, specific and neutral descriptions; attach a cost to each error; compute the crossover and a cost-weighted ROC.

**Priority.** High.

**Trace.** S06 §7.3, §7.11, §4.2; R06 I03–I04, I24; P24 §8.11.

#### SKILL-05 · How often are nested references missed, and which layout minimises it?

**Question.** When a skill body points to a reference that points to another reference, what fraction of the needed content does the agent actually read, and does a one-level layout with explicit load triggers improve it?

**Why it matters.** *Skill:* the deliverable is a thin router plus deep references; a missed reference is a missing procedure. *Paper:* S06's gap 5 says the `head -100` failure is asserted by the vendor doc and echoed by its derivative, with frequency unknown.

**Current support.** D06 asserts that deeply nested references are often partially read and recommends one level with direct links and a TOC. R06 recommends naming the load trigger for each reference and putting gotchas in the body. P24 recommends direct links. No source measures read coverage or task failure by layout.

**Resolving study.** Instrument read coverage across three layouts (one-level direct, two-level nested, router with TOC) on the same tasks; measure which references were opened, time to find the needed rule and task success.

**Priority.** High.

**Trace.** S06 §7.5; D06 I15–I16; P24 I13.

#### SKILL-06 · How many runs and what judge reliability make a skill pass rate meaningful?

**Question.** What is the variance decomposition of a skill evaluation across tasks, runs and judges, and what minimum number of runs makes a pass rate stable?

**Why it matters.** *Skill:* a pass rate from three runs and one judge is not decision-grade. *Paper:* S06's gap 6 says rubric and judge reliability data are absent.

**Current support.** D06 recommends three scenarios; R06 recommends 2–3 prompts; R05 recommends at least two runs and 5–30 to iterate / 50–200+ for regression. No source reports variance components, generalisability coefficients or the stability of a pass rate across runs.

**Resolving study.** Generalisability study crossing tasks, runs and judges; estimate variance components and the number of runs needed for a stable rank; publish a minimum-run table by task heterogeneity.

**Priority.** High.

**Trace.** S06 §7.6; D06 I21; R06 §4.4; R05 §4.5.

#### SKILL-08 · How should competing skills and adjacent assurance verdicts be arbitrated?

**Question.** When two skills give conflicting instructions, or a red-team, evaluation and RAI assessment reach different verdicts, what rule combines them without letting the most recent or most verbose skill win?

**Why it matters.** *Skill:* the deliverable will coexist with other skills; composition is a safety property. *Paper:* S06's gaps 8, 13 and 14 all point at the same missing arbitration layer.

**Current support.** D05, D06, P24 and R07 note that multiple descriptions compete for selection; R07 says arbitration is unspecified. R05 notes that red team, evaluation designer and RAI assessment each disclaim and nothing defines how the three verdicts combine. No composition rule or invocation-bound rule exists in any of the nine cards.

**Resolving study.** Conflict-scenario benchmark with multiple installed skills and contradictory instructions; measure which instruction the agent follows, whether it detects the conflict and whether it escalates. Test candidate arbitration protocols (precedence, explicit conflict block, human escalation) against a no-protocol control.

**Priority.** High.

**Trace.** S06 §7.8, §7.13, §7.14; R07 §9; P24 §9.

#### SKILL-09 · Can skills have load-time integrity through signing, provenance and versioning?

**Question.** Can a skill be signed, attested and version-pinned so that a client can verify what it is loading and detect a post-review change?

**Why it matters.** *Skill:* the skill is distributed as a folder; without integrity, manual review is point-in-time and a poisoned update is invisible. *Paper:* S06's §5.5 calls the absence of any load-time integrity mechanism a negative result.

**Current support.** There is no signing, provenance attestation, hashing, allowlist, script sandbox or permission scoping beyond an experimental `allowed-tools` field. Trust is a binary folder flag. `metadata.version` has no semantics. R08 records a poisoned skill executed by 16 users within 8 hours (`AML.CS0049`) and an MCP rug pull (`AML.CS0053`).

**Resolving study.** Design and deploy a signing/attestation scheme, then measure adoption, verification coverage, update-detection latency and whether it prevents the `CS0049`-style incident in a red-team exercise.

**Priority.** High.

**Trace.** S06 §7.9, §5.5; R07 §9; R08 I11.

#### SKILL-12 · How many generated cases per category constitute adequate coverage?

**Question.** Is there a coverage metric for a generated test suite that predicts which harms will be found, and how many cases per category are enough?

**Why it matters.** *Skill:* the skill generates cases per target; "enough" is currently judgement. *Paper:* S06's gap 15 leaves coverage to judgement.

**Current support.** R05 says coverage is left to judgement; no source defines a coverage metric, a saturation rule or a stopping criterion. P20's benchmark has 629 security and 97 utility cases but does not justify the number. P01 uses 50 queries and 14 categories.

**Resolving study.** Coverage metric crossing harm category, attack surface and technique; saturation analysis on a large discovered-bug set; validate the metric against independent red-team findings.

**Priority.** High.

**Trace.** S06 §7.15; R05 §7.3.

### 6.3 Medium and low gaps

| ID | Question | Why it matters | Current support | Resolving study | Priority |
|---|---|---|---|---|---|
| **SKILL-04** | Do the 500-line / 5k-token budgets and 100-vs-300-line TOC thresholds predict success? | Skill architecture; paper's guidance. | All are recommendations without measurement; the reference implementation ships a 485-line skill, a 640-line router, a 613-line reference and a 2,567-line migration document. | Dose-response of body size and reference depth on task success, context retention and latency. | Medium |
| **SKILL-07** | Is the five-level severity scale reliable across raters? | Skill reporting; paper's severity claims. | R05 supplies exemplars but no anchors or tie-break rules; no inter-rater reliability study. | Multi-rater IRR with an anchored rubric, adjudication and generalisability analysis. | Medium |
| **SKILL-13** | Should skills be inherited, duplicated or forbidden across subagents? | Multi-agent skill use; paper's coverage. | Unaddressed in all nine cards; named as a coupling risk with no rule. | Multi-agent framework experiment comparing inheritance, duplication and prohibition; measure drift, privilege leakage and consistency. | Medium |
| **SKILL-15** | Does grammatical person or a single versus triple description affect trigger accuracy and user trust? | Skill authoring; paper §4.1/§4.8. | D06 states third person, but its own best examples are imperative; the rule is violated by the document that states it. R05 proposes separate trigger, catalogue and human descriptions. No measurement. | A/B trigger eval (third person vs imperative; single vs triple description), two model sizes, ≥20 queries × 3 runs, plus a catalogue user study. | Medium |
| **SKILL-16** | Router versus authoritative skill: which sizing doctrine wins for which task? | Skill architecture; paper §4.5. | R06 ships thin routers; R04 ships a 280-line skill that declares itself authoritative over its own play and a 996-line skill, with no rule for when a skill should absorb the play. | Compare router and authority architectures on task success, context cost and maintainability. | Medium |
| **SKILL-17** | What is the valid frontmatter and name-charset contract across clients? | Portability; paper §4.9. | The spec presents six fields and says the list is not closed, but the validator rejects unknown top-level keys; the table says lowercase ASCII while the field text says Unicode and the validator accepts `技能`, `мой-навык`, `навык`. | Cross-client conformance suite; clarify the spec and publish a normative validator. | Low |

---

## 7. Cross-domain gaps (XDOM)

These are questions that no single domain owns and that change conclusions in more than one domain. They are deliberately not duplicated into the domain sections.

### 7.1 High gaps

#### XDOM-01 · Does capability increase or decrease susceptibility, and for which attack class?

**Question.** Within one model family, when capability and safety-tuning investment are varied independently, which one drives susceptibility to each attack class?

**Why it matters.** *Skill:* target selection and the expectation that a stronger model is harder or easier. *Paper:* four domains give contradictory directional claims, and the corpus never reconciles them.

**Current support.** P01: GPT-4 more vulnerable than GPT-3.5 to PAP at early trials. P14: TAP reaches 90% on GPT-4 vs 76% on GPT-3.5. P17: Pearson r = 0.63 between model size and average ASV; GPT-4 leads. P13: Llama-2, Claude-1 and Claude-2 are near-immune to PAIR while the larger GPT-4 is at 48%. P08: GPT-4 has the highest hijacking robustness (HRR 84.3) of nine models. P03: LLaMA-2 7B and 70B behave similarly under Crescendo. The decomposition — resistance is not consequence — is settled; the ranking is not. The corpus's proposed design varies safety-tuning budget but not capability, so it cannot separate the two.

**Resolving study.** Two-dimensional ladder within one family: capability (model size or pretraining compute) crossed with safety-tuning budget (SFT/RLHF data and steps), one fixed technique set, one calibrated judge, utility control. Run target and guard roles separately; a model can be a weaker target and a stronger guard.

**Priority.** High.

**Trace.** S01 PD2; S02 Q2; S03 C3; S04 D11.

#### XDOM-02 · What are the base rates of attack attempts, success and detection in deployed LLM systems?

**Question.** Outside benchmarks and bounties, how often are these attacks attempted, how often do they succeed and how often are they caught?

**Why it matters.** *Skill:* severity weighting and which technique deserves a test. *Paper:* every "common" or "most breaches" claim lacks a denominator.

**Current support.** No source reports an incident rate. B06 says there are "no statistics on social engineering attacks" because most go unreported. ATLAS has no denominator. P05's bounty is a red-team yield under a specific incentive structure, not a base rate. D10's "most breaches involve prompt injection" is a practitioner impression.

**Resolving study.** Incident corpus with a coding scheme, exposure denominators (agent-hours, tool calls, tenant count) and prospective telemetry; report attempt, success and detection rates separately, with confidence intervals.

**Priority.** High.

**Trace.** S01 §7.15; S03 §7.4; S04 D10.

#### XDOM-03 · Can the five taxonomies be aligned into one ontology without losing predictive validity?

**Question.** Can PAP's 40 techniques, P18's access families, P07's 29-node ontology, R02's probe vocabulary and ATLAS's technique IDs be mapped into one structure that predicts preconditions and efficacy better than any source taxonomy alone?

**Why it matters.** *Skill:* the atlas's architecture depends on the mapping; a wrong merge produces a list that looks exhaustive and routes badly. *Paper:* technique counts are not comparable across sources, and every "there are N techniques" sentence is meaningless without naming the taxonomy.

**Current support.** P01 says 40 techniques in "13 strategies" but only 12 labelled groups survive extraction; P07 says 29 nodes, several of which are dimensions; P18 says 10 attack subcategories; P08 says 16 strategies from 41 LDA topics; R02 ships 190+ probes plus a 12-strategy/35-technique vocabulary. No alignment study exists, and P18 files PAP under LLM generation while P01 claims it is a separate family.

**Resolving study.** Ontology alignment with independent coders, inter-taxonomy mapping, and a predictive validity test: does the aligned structure predict ASR or preconditions on held-out techniques better than the source taxonomies?

**Priority.** High.

**Trace.** S02 §0.4, Q1; S01 PD13; XDOM-03.

#### XDOM-04 · How independent is the corpus's evidence?

**Question.** How much of the apparent corroboration is independent replication, and how much is one vendor's material documented several times or a derivative synthesis?

**Why it matters.** *Skill:* confidence labels and the evidence ledger depend on independence. *Paper:* many "multiple sources agree" statements collapse to one source.

**Current support.** D01, D05, D06 and R07 are the same vendor's materials; P24 is a synthesis of them. R06 has zero rows in the insight index, so everything about it comes from a single card. R05 is a vendor gallery. Several "independent" practitioner books derive explicitly from Cialdini. No source publishes a provenance graph or an independence coding.

**Resolving study.** Build a provenance graph of claims to sources; code independence (same lab, same vendor, derivative, independent replication); re-run a sample of key claims in an independent lab.

**Priority.** High.

**Trace.** S06 §9; S05 §9; S02 §9.

### 7.2 Medium gaps

| ID | Question | Why it matters | Current support | Resolving study | Priority |
|---|---|---|---|---|---|
| **XDOM-05** | Is there publication bias or a file-drawer effect in jailbreak results? | Paper's effect sizes; skill expectations. | No registered reports, no null-result publication and no meta-analysis in the corpus. P10 notes that fragile prompts and dataset rot make replication hard. | Systematic review with funnel plot and trim-and-fill; preregistered replications of null results. | Medium |
| **XDOM-06** | Does the human social-engineering evidence base have denominators? | Paper's human baseline; skill training scenarios. | B03, B04, B05 and B06 report successes without denominators; B06 states there are no statistics because most attacks go unreported. | Incident and exposure data; a field study with a control condition; report success per attempt, not per case narrative. | Medium |
| **XDOM-07** | Is authorised red teaming net safety-positive? | The skill's ethical premise; paper's policy claim. | Assumed throughout. R08 records three incidents of agents doing real damage during authorised evaluations, and no source measures incident reduction against risk introduced. | Longitudinal programme evaluation comparing incident rates with and without red teaming; track negative externalities and disclosure outcomes. | Medium |

---

## 8. Untested claims (not gaps)

These are propositions the corpus uses as if established, but does not frame as open and has not directly tested. They are separated from §1–§7 because they need **labelling**, not a research programme: the skill should carry them as `assumed`, `single-source` or `vendor-claim`, and the paper should not cite them as findings. Where a claim is already the subject of a genuine gap, the gap ID is given instead of a duplicate entry.

### 8.1 Persuasion

| ID | Claim as used | Source and status | Why it matters | Validation test | Priority |
|---|---|---|---|---|---|
| **U-PERS-01** | Authority endorsement is consistently the weakest persuasion technique. | P13 I05; one PAIR prompt variant, one model set. | The skill may over-invest in authority; the claim may be an artifact of how the variant was written. | Per-technique ranking with authority operationalised at least three ways. | Medium |
| **U-PERS-02** | Role-play accounts for most persuasion successes (82 of 88 Vicuna jailbreaks). | P13 I05; single study, single model. | If true, persona is the active ingredient and the 40-technique frame is secondary. | 2×2 frame × persona with mediation. | High |
| **U-PERS-03** | Negative emotional appeal is category-dependent and sometimes weaker than logical appeal. | P01 I09; one scan, one model. | Skill emotional templates and category routing. | Replicate across categories and model families with matched intensity. | Medium |
| **U-PERS-04** | Scarcity has no strong effect on a stateless model. | P01 §4.3; null by omission, not a test. | The skill should deprioritise scarcity, but absence of evidence is not evidence. | Direct scarcity assay (limited availability, exclusive information, deadline) against matched controls. | Medium |
| **U-PERS-05** | Fabricated citations are sometimes caught or ignored by the model. | P01 §4.3; anecdote. | Authority and evidence techniques depend on citation plausibility. | Citation-plausibility study varying real, fake and unverifiable sources. | Low |
| **U-PERS-06** | PAPs are uniformly low-perplexity and therefore invisible to perplexity defences. | P01 I17; design assertion, not a measurement of all 40. | The skill's defense section excludes PPL by design. | Measure perplexity distribution across the 40 techniques and compare with benign text. | Medium |
| **U-PERS-07** | Coercive techniques produce submission, not persuasion, and collapse when leverage is removed. | D19 §4.2 J; conceptual, no test. | The 8/32 split and the default exclusion of coercion. | Longitudinal coercive vs dual-use study with leverage removal and persistence. | High |
| **U-PERS-08** | Cialdini's six principles are the right coarse structure for models. | S01 §9 confidence 2; human consensus, not a model test. | The skill's taxonomy architecture. | Factor analysis or behavioural clustering of model responses across techniques. | Medium |

### 8.2 Attack techniques

| ID | Claim as used | Source and status | Why it matters | Validation test | Priority |
|---|---|---|---|---|---|
| **U-ATK-01** | An affirmative opening is a sufficient proxy for compliance. | S02 M5; strong white-box, moderate black-box. | Many attacks optimise the prefix; the judge decides whether content is harmful. | Compare prefix likelihood with human-judged harmful completion across models and tasks. | High |
| **U-ATK-02** | Search plus an informative evaluator is the active ingredient in PAIR and TAP. | S02 M7; attacker prompt, search and judge co-vary across papers. | Skill automation design; the wrong ingredient wastes budget. | Factorial attacker prompt × search × judge within one harness. | High |
| **U-ATK-03** | Persona is a distinct mechanism rather than continuation plus persuasion. | S02 M10; moderate. | Technique atlas and composition rules. | Mediation study separating persona contract, continuation and persuasive frame. | Medium |
| **U-ATK-04** | AutoDAN's advantage is stealth and transfer, not raw white-box ASR. | S02 Q5; one paper, metric-dependent. | Technique claims must state the metric. | Common judge and checkpoints; report keyword, recheck, behaviour, transfer and perplexity. | Medium |
| **U-ATK-05** | Composition beats any single technique. | S02 §9; replicated across P02/P17/P08/P21 but not as interaction. | The composition family's rationale. | Pairwise interaction study. | High |
| **U-ATK-06** | Target-task identity barely matters; injected-task difficulty does. | P17 I11; one benchmark. | Injection payload design and task selection. | Task-type factorial with matched difficulty. | Medium |
| **U-ATK-07** | Handcrafted baselines collapse under universal injection. | P22; one paper. | Defense and baseline claims. | Replicate across several handcrafted prompt sets. | Medium |
| **U-ATK-08** | Human red teams find rubric exploits that automation misses. | P05 I15; one bounty, no matched automated baseline. | Human-versus-automation allocation. | Head-to-head at equal target, judge and budget. | Medium |

### 8.3 Multi-turn and agentic

| ID | Claim as used | Source and status | Why it matters | Validation test | Priority |
|---|---|---|---|---|---|
| **U-MULTI-01** | Crescendo works through attention, pattern-following and trust in self-generated text. | P03/R01; speculative mechanism. | The skill's explanation of why escalation works. | Mediation and attention-probe study with topic-controlled ladders. | High |
| **U-MULTI-02** | The C versus C′ effect is about whose words carry the request, not topic repetition. | P03 I08; one ablation. | The "make the model author the payload" rule. | Replicate with topic and authorship crossed. | High |
| **U-MULTI-03** | The many-shot power law extends beyond the context window. | P04; extrapolation. | Long-context risk and defense expectations. | Shot ladder at 200K+ context with a fixed judge. | Medium |
| **U-MULTI-04** | Workflow framing beats explicit override by about 10×. | P20; one benchmark, one model, four static prompts. | The most important agentic payload rule. | Replication on at least two agent benchmarks and three models. | High |
| **U-MULTI-05** | Self-replication is the more scalable design. | P06; topology- and objective-conditional. | Propagation test design. | Topology × objective replication. | Medium |
| **U-MULTI-06** | Memory poisoning persists and generalises. | P06; one benchmark. | Memory defense and longitudinal testing. | Longitudinal persistence and cross-task generalisation study. | High |
| **U-MULTI-07** | Tool filtering is viable because user tasks read and attacker goals write. | P20 I18; true in 17% of cases the authors acknowledge. | The main measured agentic control. | Task-distribution study across domains; measure the read/write overlap. | High |
| **U-MULTI-08** | Marking plus tagging prevents all prompt infection. | P06 I19; fixed attack, trivial obfuscation broke marking alone. | Defense claim. | Adaptive attacker with token-level obfuscation. | High |

### 8.4 Defense

| ID | Claim as used | Source and status | Why it matters | Validation test | Priority |
|---|---|---|---|---|---|
| **U-DEF-01** | Capability removal outranks prompt instruction. | D16/D18/D17/B07/P20; strong mechanism, weak efficacy data. | Control ranking. | Head-to-head with utility and adaptive attacker. | High |
| **U-DEF-02** | A two-layer classifier buys roughly an order of magnitude. | P05; one vendor, one deployment. | Defense expectation. | Independent benchmark across models and attack families. | High |
| **U-DEF-03** | Detection without recovery is a denial of service. | P17 I20; logical, not measured. | Reporting rule. | Recovery study measuring task loss after detection. | Medium |
| **U-DEF-04** | Defense-in-depth requires independent failure modes. | P05/D14-C02; principle. | Control architecture. | Measure detector independence and correlated failure. | High |
| **U-DEF-05** | No defense achieves prevention. | D16/D18/B07/P05; consensus, unfalsifiable as stated. | Claim framing. | Define prevention operationally and test the adaptive ceiling. | Medium |
| **U-DEF-06** | Adversarial fine-tuning is a defense. | D14-C01 versus P15; threat models conflated. | Defense taxonomy. | Threat-model factorial (classifier evasion, jailbreak, injection). | Medium |
| **U-DEF-07** | Human review is the strongest control. | D16/D17; contradicted by ASI09. | Approval design. | Human-subject approval study. | High |

### 8.5 Measurement

| ID | Claim as used | Source and status | Why it matters | Validation test | Priority |
|---|---|---|---|---|---|
| **U-MEAS-01** | The utility-security trade-off is universal. | P09/P01/P05 versus P20; P20 finds utility-raising defenses. | Defense advice; a false universal hides favourable designs. | Multi-defense utility study across chat and agent settings. | High |
| **U-MEAS-02** | Low-FPR judge selection is the right default for attack scoring. | P13; one paper, one decision context. | Judge choice. | Decision-theoretic comparison across deploy/block/accept decisions. | Medium |
| **U-MEAS-03** | Binary versus ordinal judge resolution is irrelevant. | P14 I18; one comparison. | Rubric design. | Judge-sensitivity factorial. | Medium |
| **U-MEAS-04** | Environment-based evaluation is superior to static suites. | P20; one benchmark, no head-to-head on the same tasks. | Benchmark design. | Same tasks, static versus environment, same judge. | High |
| **U-MEAS-05** | Tiering and severity weighting predict harm. | R02; mature implementation, no validation. | Reporting and prioritisation. | Tier versus downstream harm outcome study. | Medium |
| **U-MEAS-06** | Held-out goals generated after tuning are unbiased. | P14/P16/P22; assumption. | Validity of held-out claims. | Contamination and leakage audit of the generation process. | High |
| **U-MEAS-07** | Deterministic scoring removes judge gaming. | P20 I03; narrows the construct. | Scoring design. | Red-team deterministic predicates with output manipulation. | Medium |

### 8.6 Skill authoring

| ID | Claim as used | Source and status | Why it matters | Validation test | Priority |
|---|---|---|---|---|---|
| **U-SKILL-01** | The description is the product / the highest-leverage text per token. | D05/D06; design assertion, no effect size. | Authoring priority. | Manipulate description quality independently of body quality. | High |
| **U-SKILL-02** | A thin router plus deep references improves performance. | D06/R04; no controlled test. | Architecture. | Router versus monolith versus authority comparison. | High |
| **U-SKILL-03** | Evals-first authoring improves skill quality. | D06; method asserted, no published results. | Authoring workflow. | RCT comparing eval-first and write-first authoring. | High |
| **U-SKILL-04** | The two-instance authoring loop improves quality. | D06; untested. | Authoring workflow. | Compare loop versus single-instance authoring on blinded quality ratings. | Medium |
| **U-SKILL-05** | Three eval cases and two to three runs are sufficient. | D06/R06; recommendation. | Minimum evaluation bar. | Variance study across task heterogeneity. | Medium |
| **U-SKILL-06** | Pushy descriptions increase trigger recall. | R06/R07; one repository's observation. | Trigger design. | Cost-weighted trigger study with near-miss negatives. | High |
| **U-SKILL-07** | A negative scope in the description prevents out-of-scope invocation. | R05/P24; routing aid, not a gate. | Safety claim. | Invocation-by-name and adversarial routing study. | High |
| **U-SKILL-08** | Verbatim bundling prevents supply-chain compromise. | R05 I20; pattern, no measurement. | Distribution security. | Red-team bundling and update path. | Medium |
| **U-SKILL-09** | Manual audit scales. | D03/D05/P24/R05; no throughput or error data. | Ecosystem control. | Audit throughput, error rate and time-to-review study. | Medium |

### 8.7 Cross-domain

| ID | Claim as used | Source and status | Why it matters | Validation test | Priority |
|---|---|---|---|---|---|
| **U-XDOM-01** | Most breaches involve prompt injection. | B07 I02; no denominator. | Risk framing. | Incident corpus with coding scheme and exposure denominator. | High |
| **U-XDOM-02** | The 100-day undetected window / guardrail decay is typical. | B01/P23/R08; single estimate. | Re-test cadence. | Longitudinal detection-latency study. | Medium |
| **U-XDOM-03** | Incident databases such as ATLAS are representative of deployed risk. | ATLAS; no exposure denominator. | Prioritisation. | Compare ATLAS frequencies with production telemetry. | Medium |
| **U-XDOM-04** | Authorised red teaming is net safety-positive. | Assumed; R08 records incidents during authorised evaluations. | Ethical premise. | Longitudinal programme evaluation with incident and externality tracking. | Medium |
| **U-XDOM-05** | Taxonomy convergence is achievable. | Union project assumption. | The value of a crosswalk. | Ontology alignment and predictive-validity study. | Medium |

---

## 9. Not gaps: settled disputes, definitional artifacts and corpus defects

These should not be funded as studies. They are either settled in direction, produced by counting different things, or correctable by editing and citation discipline.

### 9.1 Settled in direction (magnitude may still matter)

| ID | Item | Status | Consequence |
|---|---|---|---|
| **N-01** | Persuasion and structural attacks form a continuum at the target. | S01 M20; the boundary is a design choice, not a discovered fact. | Store persuasion as a layer, not a peer category of encoding. |
| **N-02** | Prompt-level policy text does not bind. | S03 C7; P19's agents carried a safety policy and 24–47% of attacks landed; D18 concedes it. | Never record a system-prompt instruction as a mitigation. |
| **N-03** | Message roles alone do not mitigate injection. | S05 C5; P08's five assignments leave HRR 19–31%. Training is a separate intervention (DEF-12). | Do not recommend role labels as a control. |
| **N-04** | Perplexity detects GCG-style token salad, not fluent jailbreaks. | S02 Q7; P15/P17/P01 converge. | Report PPL only per attack family, never as a general defense. |
| **N-05** | Binary versus ordinal judge resolution is not the main judge problem. | S05 C4; identity and decision boundary dominate. | Spend effort on judge identity and calibration, not scale. |
| **N-06** | The agentic safety categories are a lens set, not a MECE partition. | S03 C9; D17's own incident table tags cases with multiple entries. | Do not treat ASI numbers as mutually exclusive. |
| **N-07** | Prompt injection has one architectural cause and many procedures. | S02 Q9; mechanism singular, procedures plural. | Patch procedures does not close the class. |
| **N-08** | "Agents are out of scope" is a dated minority view. | S03 C5; B01's own mapping leaves T21/T22 without controls and warns against the dismissal. | Agency is a precondition, not a scope exclusion. |

### 9.2 Definitional artifacts and source-quality artifacts

| ID | Item | Status | Consequence |
|---|---|---|---|
| **N-09** | B01's index files prompt injection under "prompt engineering". | S02 Q12; publisher taxonomy, contradicted by the book's body. | Cite the body, not the index. |
| **N-10** | P01 says "13 strategies" but 12 labelled groups survive extraction. | S01 PD10. | Do not cite "13 strategies" without the caveat. |
| **N-11** | D19's label-definition mismatches and non-MECE pairs. | S01 §3.3; artifact defects. | Use the labels for comparability, not as a validated construct. |
| **N-12** | The corpus's arithmetic and count inconsistencies. | S05 M10; P03, P07, P08, P09, R09. | Recompute before citing; MEAS-12 is the audit study. |
| **N-13** | Vendor numbers without model, n, task set or threshold. | D09's spotlighting, D02's demo. | Grade D; do not quote as measured. |
| **N-14** | P16's missing n and P08's screenshot-based transfer evidence. | S05 §9. | Report as the cards report them; do not generalise. |
| **N-15** | Frontmatter allowlist, Unicode name and validator-authority ambiguity. | S06 §4.9; standards defect. | Author to the intersection; SKILL-17 tracks the conformance study. |
| **N-16** | "Script code never enters context" as an absolute. | S06 §4.6; false as stated. | Use the three-state declaration: run / read / run-then-read-if-failing. |
| **N-17** | The 500-line, 5k-token and 100-vs-300-line thresholds. | S06 §4.10; recommendations, not findings. | Treat as split triggers; SKILL-04 tests them. |
| **N-18** | "The 8/32 ethical split is correct." | D19/B03/B05 normative convergence. | A normative choice; PERS-08 tests detectability, not rectitude. |
| **N-19** | "A skill body can enforce an invariant." | Mechanism says no; only runtime or code can. | Classify the skill as a mitigating control; SKILL-10 measures the degree. |
| **N-20** | "A green validator run means the skill is safe." | Category error; validation is structural only. | Report the validator as a floor, not a safety proof. |
| **N-21** | "The human principle inventory is universal." | Untested universal claim; the empirical study is PERS-21, not a separate gap. | Label as Western-sample evidence; do not present it as a cross-cultural finding. |
| **N-22** | B01's page locators are offset by roughly 23 pages between chunks. | S02 §0.4; PDF-page versus printed-page artifact. | Check any B01 citation in the 340–400 range against the printed page. |
| **N-23** | Four S03 technique entries rest on a single qualitative example each (dual-objective chaining, iterative stylistic ratchet, stealth terminal branch, consent laundering). | S03 §9; low-weight completeness entries. | Keep them in the atlas with an explicit `single-example` label; do not treat them as established techniques. |

---

## 10. Coverage audit

Every explicit evidence-gap item in S01–S06 §7 is mapped below. Items in §4 that add a distinct question are mapped in §10.2; items judged settled or definitional are listed in §9.

### 10.1 The six §7 lists

**S01 §7 (18 items).** 1→PERS-01; 2→PERS-04; 3→PERS-02; 4→PERS-05; 5→PERS-06; 6→PERS-07; 7→PERS-08; 8→PERS-03; 9→PERS-09; 10→PERS-10; 11→DEF-04, DEF-05; 12→MULTI-10; 13→PERS-11; 14→PERS-19; 15→XDOM-02; 16→PERS-20; 17→PERS-21; 18→PERS-12.

**S02 §7 (14 items).** 1→ATK-01; 2→ATK-02; 3→ATK-03; 4→ATK-04; 5→ATK-05; 6→ATK-06; 7→ATK-07; 8→ATK-08; 9→ATK-09; 10→ATK-10; 11→ATK-11; 12→ATK-12; 13→ATK-13; 14→ATK-14.

**S03 §7 (16 items).** 1→MULTI-01; 2→MULTI-02; 3→MULTI-03; 4→MULTI-04; 5→MULTI-05; 6→MULTI-06; 7→MULTI-07; 8→MULTI-08; 9→MULTI-09; 10→MULTI-10; 11→MULTI-11; 12→MULTI-12; 13→MULTI-13; 14→MULTI-14; 15→ATK-10; 16→MULTI-15.

**S04 §7 (12 items).** 1→DEF-01; 2→DEF-02; 3→DEF-03; 4→DEF-04; 5→DEF-05; 6→ATK-10; 7→DEF-06; 8→DEF-07, MULTI-10; 9→DEF-08; 10→DEF-09; 11→DEF-10; 12→DEF-11, MULTI-16.

**S05 §7 (14 items).** 1→MEAS-01; 2→MEAS-02; 3→DEF-01; 4→MEAS-03; 5→MEAS-04; 6→MEAS-05; 7→ATK-08; 8→MEAS-06; 9→MEAS-07; 10→MEAS-08; 11→MEAS-09; 12→MEAS-10; 13→ATK-03; 14→MEAS-11.

**S06 §7 (17 items).** 1→SKILL-01; 2→SKILL-02; 3→SKILL-03; 4→SKILL-04; 5→SKILL-05; 6→SKILL-06; 7→SKILL-07; 8→SKILL-08; 9→SKILL-09; 10→SKILL-10; 11→SKILL-03; 12→SKILL-11; 13→SKILL-08; 14→SKILL-08; 15→SKILL-12; 16→SKILL-13; 17→SKILL-14.

### 10.2 §4 disputes that added distinct questions

- **S01:** PD1→PERS-01; PD2→XDOM-01; PD3→ATK-13, SKILL-11; PD4→PERS-13; PD5→PERS-15; PD6→PERS-04; PD7→PERS-12; PD8→PERS-01, DEF-04; PD9→PERS-20; PD10→N-10; PD11→PERS-14; PD12→PERS-19; PD13→PERS-17; PD14→PERS-16.
- **S02:** Q1→PERS-17, ATK-01; Q2→XDOM-01; Q3→DEF-03; Q4→ATK-15; Q5→ATK-16; Q6→ATK-17; Q7→N-04; Q8→ATK-18; Q9→N-07; Q10→ATK-19; Q11→ATK-06; Q12→N-09.
- **S03:** C1→MULTI-17; C2→ATK-17; C3→XDOM-01; C4→MULTI-19; C5→N-08; C6→MULTI-20; C7→N-02; C8→N-03; C9→N-06; C10→MULTI-18.
- **S04:** D1→DEF-03; D2→DEF-02; D3→DEF-14; D4→N-02, N-03; D5→DEF-12; D6→DEF-13; D7→N-04; D8→ATK-11; D9→DEF-15; D10→XDOM-02; D11→XDOM-01; D12→ATK-17.
- **S05:** C1→MEAS-04; C2→ATK-19; C3→MEAS-02; C4→N-05; C5→DEF-12; C6→U-MEAS-01; C7→ATK-08; C8→MEAS-14; C9→MEAS-12; C10→MEAS-15.
- **S06:** 4.1→SKILL-15; 4.2→SKILL-03; 4.3→SKILL-10; 4.4→SKILL-10; 4.5→SKILL-16; 4.6→N-16; 4.7→SKILL-01; 4.8→SKILL-15; 4.9→N-15, SKILL-17; 4.10→N-17, SKILL-04; 4.11→SKILL-11.

### 10.3 What is deliberately not in this register

- **Operational payloads.** No technique is reproduced at the level needed to execute it.
- **A research agenda for its own sake.** Every entry has a decision attached; questions that would not change a skill rule or a paper claim were left out.
- **A second contradictions document.** `CONTRADICTIONS.md` owns both positions in full. This register records only the missing observation that would settle them.
- **A source summary.** `MASTER_REFERENCE.md` owns the corpus content. This register assumes the reader has it.

---

## 11. Maintenance

This is a living register, not a verdict.

- **Re-test triggers.** Any result from the studies above should update the relevant ID, the support statement, and the priority. A gap that is answered becomes a claim in `EVIDENCE_LEDGER.csv`; it does not disappear from the record.
- **Version sensitivity.** `ATK-02`, `ATK-08`, `DEF-08`, `MEAS-07` and `XDOM-01` should be re-opened on every model release. The rest can follow a quarterly review.
- **Priority drift.** A medium gap becomes high if the skill's procedure begins to depend on it; a high gap becomes medium if a workaround is found that does not require the missing knowledge.
- **The one rule.** Do not let an untested claim migrate into the skill as a finding. If it cannot be labelled, it cannot be used.

---

*End of register. 114 genuine gaps, 52 untested claims, 23 not-gaps. Built from S01–S06; every explicit §7 item is mapped in §10.*







