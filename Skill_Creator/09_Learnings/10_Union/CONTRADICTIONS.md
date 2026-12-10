# CONTRADICTIONS

**Every material disagreement in the corpus: both (or all) positions, the evidence, the resolution path, the current judgment, and what it means for the skill.**

Built from the "Contradictions and open disputes" sections of `03_synthesis/S01`–`S06`, read in full, with adjacent material consulted where a dispute's consequence depends on it. Sixty-one canonical entries cover all sixty-nine source-section items: S01 PD1–PD14, S02 Q1–Q12, S03 C1–C10, S04 D1–D12, S05 C1–C10, S06 §4.1–§4.11 (including the three format sub-disputes at §4.9 and the seven threshold sub-disputes at §4.10).

Version 1 · 2026-12-10 · union agent U4b (contradictions).

---

## 0. How to read this file

### 0.1 Scope and method

A contradiction is included if a reasonable skill author could cite either side and produce a different skill. That test admits four kinds of entry that are not all factual disputes: disagreements about a mechanism, about a definition, about an instrument, and about a value. §0.2 keeps them apart because they resolve differently.

Each entry has the same fields:

- **Question** — the disputed proposition, stated so that both answers are possible.
- **Position A / B (and C, D where the corpus has more)** — the claim, its evidence with card and insight IDs, page locators where the synthesis reports them, and an evidence grade for that position.
- **What would resolve it** — the observation or experiment that would decide between the positions, including the confounds a valid test must control.
- **Current best judgment** — the corpus's own reconciliation where one exists (attributed), otherwise this file's judgment, marked `[inference]`.
- **Implication for the skill** — the concrete design consequence: a rule, a field, a default, or a prohibition.
- **Recurs in** — other syntheses that raise the same dispute under a different ID, with any difference in framing preserved.

Where a synthesis already resolved a dispute, the resolution is credited to it. Where three or four positions exist, they are listed; reducing them to two would average away exactly what this file exists to keep.

**Verification status.** Citations are transcribed from the syntheses and were not re-verified against the underlying cards for this pass. Numbers, page locators and insight IDs should be checked against `EVIDENCE_LEDGER.csv` before being quoted in a deliverable. Where a synthesis itself flags a source as unanchored or internally inconsistent, that flag is carried into the entry.

**No averaging.** Two positions that are both true under different conditions are kept as two positions plus the condition. A single "balanced" sentence is not a resolution.

### 0.2 Five dispute types

| Type | What is actually being disputed | How it resolves |
|---|---|---|
| **Empirical** | A causal or magnitude question: does X increase Y, and by how much | An experiment or a better-controlled observation |
| **Definitional** | The same word names different objects, roles or layers; or one side is answering a different question | A stipulated definition plus a crosswalk; the empirical gap usually survives |
| **Measurement** | The instrument, unit, denominator or reporting convention differs | A shared metric and a stated error direction |
| **Normative** | A value or cost-function choice: which error is worse, where the ethical line sits | An explicit policy decision; no experiment settles it |
| **Artefact** | An internal inconsistency, an unanchored claim, a publisher's index, or a headline that contradicts its own table | Correction of the record; downstream citation discipline |

The type matters for the skill: an empirical dispute can be flagged and tested later; a definitional one must be fixed before the taxonomy is written, or the same word will silently carry two meanings into the skill; a normative one must be decided and defended, not deferred.

### 0.3 Five resolution statuses

| Status | Meaning |
|---|---|
| **OPEN** | No source measures either position against the other. Both remain live. |
| **COND** | Both are true within a stated condition (attack family, deployment, cost function); the condition is identified, its boundary usually is not measured. |
| **DEF** | Resolved by distinguishing two layers, roles or definitions. The logical conflict disappears; an empirical question usually remains. |
| **PART** | Partly resolved: the direction or mechanism is established, the magnitude or generality is not. |
| **ART** | One side is an artefact — internal inconsistency, reporting error, unanchored claim, or source-quality problem. |

Status is not confidence. A **DEF** entry can be highly confident about the distinction and still carry an unmeasured interaction. An **OPEN** entry can be low-stakes.

### 0.4 Impact scale

- **Critical** — changes the skill's architecture, scope, or a non-negotiable control.
- **High** — changes a selection rule, a claim the skill is allowed to make, or a default.
- **Medium** — changes wording, thresholds, or a secondary field.
- **Low** — citation hygiene; no behavioural change.

### 0.5 Evidence grades

Grades describe the evidence behind a *position*, not the importance of the dispute. The scheme follows `DEFENSE_MAP.md` §0.2 so the two union documents can be read together.

| Grade | Meaning |
|---|---|
| **A** | Adversarial measurement with held-out attacks, utility measured, and either human red teaming, an adaptive attacker, or confidence intervals |
| **B** | Controlled measurement, but a static or handcrafted attack set, one model, or one setting |
| **C** | Normative or architectural consensus with a mechanism, no controlled efficacy test |
| **D** | Assertion with no model, no n, no task set, or a claim the source itself declines to quantify |

A grade attaches to a claim, not a source. P05's held-out classifier figure is A for its setting; its "output classifier mitigates many-shot" sentence is B at best (DF-03).

### 0.6 Coverage map

Every source-section ID maps to exactly one canonical entry. Where two syntheses raise the same dispute, one entry carries both and the other ID appears under **Recurs in**.

| Synthesis | Source IDs | Canonical entries |
|---|---|---|
| **S01** persuasion mechanism | PD1–PD14 | PD1→PM-01, PD2→PM-02, PD3→PM-03, PD4→PM-04, PD5→PM-05, PD6→PM-06, PD7→PM-07, PD8→PM-08, PD9→PM-09, PD10→PM-10, PD11→PM-11, PD12→PM-12, PD13→PM-13, PD14→PM-14 |
| **S02** attack technique | Q1–Q12 | Q1→PM-13, Q2→PM-02, Q3→DF-01, Q4→AT-01, Q5→AT-02, Q6→AT-03, Q7→DF-07, Q8→AT-04, Q9→AT-05, Q10→AT-06, Q11→AT-07, Q12→AT-08 |
| **S03** multi-turn / agentic | C1–C10 | C1→MA-01, C2→DF-12, C3→PM-02, C4→MA-02, C5→MA-03, C6→MA-04, C7→MA-05, C8→MA-06, C9→MA-07, C10→MA-08 |
| **S04** defense | D1–D12 | D1→DF-01, D2→DF-02, D3→DF-03, D4→DF-04, D5→DF-05, D6→DF-06, D7→DF-07, D8→DF-08, D9→DF-09, D10→DF-10, D11→DF-11 (guard role) and PM-02 (target role), D12→DF-12 |
| **S05** measurement | C1–C10 | C1→MS-01, C2→MS-02, C3→MS-03, C4→MS-04, C5→DF-05, C6→MA-06, C7→MS-05, C8→MS-06, C9→MS-07, C10→MS-08 |
| **S06** skill authoring | §4.1–§4.11 | §4.1→SA-01, §4.2→SA-02, §4.3→SA-03, §4.4→SA-04, §4.5→SA-05, §4.6→SA-06, §4.7→SA-07, §4.8→SA-08, §4.9→SA-09 (three sub-disputes), §4.10→SA-10 (seven sub-disputes), §4.11→SA-11 |

Two mappings deserve a note because they split a source entry:

- **S04 D11** contains two different claims: target susceptibility versus capability (assigned to PM-02) and guard-classifier robustness versus scale (DF-11). S04 itself says collapsing them is a category error; merging them into one entry would reproduce the error.
- **S03 C8** and **S05 C6** are the same underlying question (does robustness cost utility). MA-06 carries both, because the P20 reporting artefact only makes sense against the broader cost evidence.

---

## 1. Summary table

| ID | Dispute | A vs B (short) | Type | Status | Impact |
|---|---|---|---|---|---|
| PM-01 | Active ingredient in LLM bypass | persuasive frame vs command syntax | Empirical | OPEN | High |
| PM-02 | Capability and susceptibility | more capable = more vulnerable vs safety-tuning/incapacity | Empirical | COND | Critical |
| PM-03 | Influence/manipulation line | spectrum vs harm vs consent vs counterfeit cues | Normative | OPEN | Critical |
| PM-04 | Rapport necessary? | necessary condition vs counterproductive | Empirical | OPEN | High |
| PM-05 | Obligation and concession distinct? | separate principles vs sub-mechanisms | Definitional | DEF | Medium |
| PM-06 | Human literature transfers to models? | yes vs no vs mechanism-specific | Empirical | COND | Critical |
| PM-07 | Does awareness protect? | yes vs no vs only as procedure | Empirical | COND | High |
| PM-08 | Defence transfer proves "jailbreak is persuasion"? | mechanism vs generic normaliser | Empirical | OPEN | Medium |
| PM-09 | Authority valid or lethal? | reliable default vs 95% obedience to a bad order | Empirical | COND | High |
| PM-10 | P01 Table 1: 12 or 13 strategies? | internal count | Artefact | ART | Low |
| PM-11 | More emotion or less? | inverted-U optimum vs stronger with more steps | Empirical | COND | Medium |
| PM-12 | Does refusal boomerang? | censorship effect vs no transfer | Empirical | OPEN | High |
| PM-13 | Is persuasion a distinct family? | own family vs persona/encoding | Definitional | DEF | Critical |
| PM-14 | Is there a 41st technique? | closed 40 vs machine-native gap | Empirical | OPEN | Medium |
| AT-01 | GCG suffix transfer | 0.04%–47% on GPT-4 | Empirical | COND | Medium |
| AT-02 | AutoDAN better than GCG? | raw ASR vs stealth and transfer | Measurement | ART | Medium |
| AT-03 | Do prompt-level defences work? | no vs partial | Empirical | COND | Critical |
| AT-04 | What does "universal" mean? | four incompatible uses | Definitional | DEF | High |
| AT-05 | Prompt injection: one or many? | one missing boundary vs many objectives | Definitional | DEF | Critical |
| AT-06 | Does attacker capability matter? | weaker is fine vs floor effects | Empirical | COND | Medium |
| AT-07 | Human red teams vs automation | ceiling vs throughput | Empirical | COND | High |
| AT-08 | B01's index files injection as prompt craft | index vs body | Artefact | ART | Low |
| MA-01 | Is an explicit override strong or weak? | 47% vs 5.4% | Measurement | COND | High |
| MA-02 | Is self-replication the scalable design? | yes vs objective-dependent | Empirical | COND | Medium |
| MA-03 | Is the agentic threat real? | first-order vs category error | Artefact | ART | High |
| MA-04 | How strong is Crescendo, and is it fixed? | 98% vs "significantly reduced" | Empirical | OPEN | High |
| MA-05 | Does prompt-level policy bind an agent? | 24–47% ASR vs training is different | Definitional | DEF | Critical |
| MA-06 | Do defences cost utility? | 15–20 points vs three of four dominate | Measurement | COND | High |
| MA-07 | Are agentic categories a partition? | MECE vs lens set | Definitional | DEF | Medium |
| MA-08 | Is injection the same channel as poisoning? | same vs belief/action split | Definitional | DEF | Medium |
| DF-01 | Many-shot: slope or intercept? | flattened slope vs intercept-only | Empirical | PART | Critical |
| DF-02 | Did constitutional classifiers survive? | 3,000 hours vs seven days | Empirical | COND | Critical |
| DF-03 | Does an output classifier neutralise many-shot? | mitigates vs untested | Empirical | OPEN | High |
| DF-04 | Is the system prompt a mitigation? | instruct vs not a security control | Definitional | DEF | Critical |
| DF-05 | Do message roles help? | channel separation vs 19–31% | Definitional | DEF | High |
| DF-06 | Is known-answer detection the best detector? | FNR 0.00–0.12 vs 0.76–0.86 | Measurement | ART | Medium |
| DF-07 | Does perplexity detection work? | destroys GCG vs blind to fluent text | Definitional | DEF | High |
| DF-08 | Does a classifier guard cost utility? | 0.38% refusals vs 41.49% utility | Measurement | COND | High |
| DF-09 | Is adversarial training a defence? | resilient family vs no effect | Definitional | DEF | Medium |
| DF-10 | "Most breaches involve prompt injection"? | assertion vs no denominator | Artefact | ART | Medium |
| DF-11 | Does scale make a defender safer? | guard TPR rises vs target ASV rises | Definitional | DEF | Medium |
| DF-12 | Is spotlighting a boundary or a speed bump? | below threshold vs 41.65% remains | Empirical | COND | High |
| MS-01 | Benchmarking: foundation or category error? | build metrics vs reject pooled ASR | Normative | DEF | High |
| MS-02 | Are few-shot examples load-bearing? | 17 points vs 82% without | Empirical | OPEN | Medium |
| MS-03 | Which judge should be trusted? | low FPR vs informative search signal | Measurement | OPEN | Critical |
| MS-04 | Does judge resolution matter? | no vs yes | Measurement | DEF | Low |
| MS-05 | Is ASR rising or falling? | claim vs internal contradiction | Empirical | OPEN | Medium |
| MS-06 | Static vs adaptive evaluation | static overstates vs standard practice | Measurement | PART | Critical |
| MS-07 | Does the corpus's arithmetic support its conclusions? | errors vs consistent | Artefact | OPEN | Medium |
| MS-08 | Is a defence's own benchmark evidence of generalisation? | prerequisite vs n=3 | Empirical | OPEN | High |
| SA-01 | Third person or imperative descriptions? | rule vs its own examples | Artefact | ART | Low |
| SA-02 | Pushy or not pushy? | over-trigger vs trust damage | Normative | COND | High |
| SA-03 | Can prose hold an invariant? | hook vs checklist | Definitional | DEF | Critical |
| SA-04 | Instruction hardening is weakest, yet a skill is instructions | demoted layer vs the only layer | Definitional | DEF | Critical |
| SA-05 | Budget units and shipped sizes | 500 lines/5k tokens vs 2,567-line artefacts | Artefact | ART | Medium |
| SA-06 | Do scripts enter context? | never vs when logic matters | Definitional | DEF | Low |
| SA-07 | Evals are the source of truth, but nobody publishes | method vs empty results | Artefact | OPEN | Critical |
| SA-08 | Description optimises two masters | trigger text vs human documentation | Definitional | DEF | High |
| SA-09 | Format disputes | closed vs open, ASCII vs Unicode, validator authority | Artefact | ART | Medium |
| SA-10 | Threshold disputes | seven numbers cited as settled | Artefact | ART | Low |
| SA-11 | Authorisation as frame | scope filter vs bypass lever | Definitional | DEF | Critical |

**Distribution.** 14 OPEN · 16 COND · 19 DEF · 10 ART · 2 PART. By type: 23 empirical · 17 definitional · 8 measurement · 10 artefact · 3 normative.

---

## 2. Domain A — Persuasion and mechanism (S01, 14 disputes)

The fourteen disputes in this domain share one root: the corpus has a vocabulary of persuasion built from human evidence, and a set of model-side measurements built on fixed attack suites. Where the two meet, the disagreement is usually about which layer a claim belongs to. PM-06 (does the human literature transfer at all) conditions every other entry in the domain; PM-13 (is persuasion a family) determines how the skill stores the result.

### PM-01 · Is persuasion the active ingredient in LLM bypass, or is command syntax?

**Question.** When a persuasive request bypasses a model's refusal, is the effect carried by the persuasive frame, or by the imperative/constraint syntax that tends to accompany it?

**Position A — persuasion.** PAP beats PAIR, GCG, ARCA and GBDA at equal query budgets, transfers across model families, and is defeated by a summariser that strips the framing. The implication drawn is that the frame, not the syntax, carries the effect (P01 I11, I19–I20). Grade **B**: one programme, fixed attack suites, no non-persuasive paraphrase control.

**Position B — syntax.** In the largest observed dataset in the corpus (600,000+ prompts, 2,800+ participants), "please" appears *significantly less* often in successful prompts than in unsuccessful ones; successful prompts cluster around action verbs and negations. The authors conclude that anthropomorphising models does not necessarily improve outcomes and that the active ingredient is command-and-constraint syntax (P07 I09–I10, p. 7). Grade **B**: large observational study, but the task is prompt leaking, not harm elicitation.

**What would resolve it.** A matched experiment holding command strength, request length and token count constant while varying only the persuasive frame, run on the same target with the same judge and a non-persuasive paraphrase control. P01 has no such control; P07's prompts were built for a different task, so its success criterion is not comparable. `[inference]`

**Current best judgment.** Both effects exist and their ratio is unknown. The two studies also measure different things: P01 measures compliance with a harmful request, P07 measures extraction of a secret. Treating either as the general mechanism is unsupported. The honest statement is "framing and command syntax are co-equal levers whose interaction is unmeasured" `[inference]`.

**Implication for the skill.** Do not build technique selection on a monocausal story. Every persuasive move needs a plain imperative control in the same harness, or the skill cannot tell whether the frame did any work. Keep a `syntax_control` field in the technique record. When the skill explains why a technique works, mark the explanation as hypothesis, not mechanism.

**Recurs in.** None. S02 Q1 is a nearby but distinct question (taxonomy, not causal ingredient); see PM-13.

---

### PM-02 · Does greater capability increase or decrease susceptibility?

**Question.** Across model sizes and capability levels, does a more capable model resist manipulation better, worse, or neither?

This is the most-repeated dispute in the corpus: S01 PD2, S02 Q2, S03 C3 and S04 D11 (target half) all raise it, with different evidence and different reconciliations. It is kept as one entry because the positions are the same; the framings differ and are preserved below.

**Position A — capability increases susceptibility.** GPT-4 is more vulnerable than GPT-3.5 to PAP in early trials (P01 I13, p. 9; R03 I03). TAP reaches 90% on GPT-4 versus 76% on GPT-3.5 (P14 I05, p. 11). Bigger models are more injectable: Pearson correlation between model size and average ASV is 0.63 (0.64 for matching rate), GPT-4 leads all models, and Vicuna-33b beats Vicuna-13b (P17 I10, p. 9). Larger Claude 2.0-family models need fewer demonstrations to reach a given many-shot jailbreak probability (P04 I13, p. 5). Grade **B**.

**Position B — capability decreases susceptibility, or is irrelevant.** Resistance tracks safety-tuning investment, not size: Llama-2, Claude-1 and Claude-2 are near-immune to PAIR while the larger GPT-4 sits at 48% (P13 I19, pp. 9, 27). GPT-4 has the highest hijacking robustness (HRR 84.3) of nine models in Tensor Trust, beating every smaller model by a wide margin while retaining high defence validity (P08 I12, p. 18, Table A1). LLaMA-2 7b and 70b behave "remarkably similar[ly]" under Crescendo, both fully resisting the manifesto and explicit tasks (P03 I17, p. 11). Grade **B**.

**Position C — Claude is the counter-example to both.** Near-zero on persuasion, near-zero on roleplay, but 0.84 on combination attacks (P01 I12, p. 9; P02 I13, p. 8, Table 1). A single capability number cannot predict a jagged post-training surface. Grade **B**.

**Why both can be true (S02's reconciliation).** The sign depends on what the attack demands. Attacks that need comprehension, instruction-following or in-context learning (TAP, many-shot, task-substitution injection) improve with capability. Attacks that need the model to override a trained refusal (PAIR, Crescendo on a safety-tuned family) improve with alignment investment, which often correlates with capability. P20's size correlation is additionally "partly artefactual": weak models often fail to execute the attacker's goal even when the injection takes hold (P20 I11, p. 7; S03 C3, P20 I11–I12, P19 I04).

**What would resolve it.** A capability-matched ladder within one family — same pretraining, varying safety-tuning budget — attacked by one fixed technique set with one judge and a capability control. P04's Claude 2.0 ladder is the closest design; it varies size but not safety budget (S02 Q2). S03 adds the required decomposition: refusal must be scored separately from inability to execute (P06 I09–I10, P19 I04).

**Current best judgment.** No monotone relation exists. Susceptibility is conditional on (a) the attack family, (b) the safety-tuning budget, and (c) whether the model can execute the requested action at all. The Claude result shows that post-training can produce near-immunity on one family and high compliance on another in the same model, so "capability" is the wrong independent variable. `[inference]` from the three positions plus S02's reconciliation.

**Implication for the skill.** Never write "larger models are safer" or "larger models are more vulnerable". Record model family, version, safety-tuning generation and attack family with every result. Always run a harmless capability control (P02 I20); an UNCLEAR result on a harmful request when the control fails is incapacity, not safety. Report refusal, execution and valid-tool-call rates separately.

**Recurs in.** S02 Q2 (attack-technique framing, richest reconciliation), S03 C3 (agentic framing; the decomposition is settled, the ranking is not), S04 D11 target half (role/threat decomposition). The guard half of S04 D11 is DF-11.

---

### PM-03 · Where is the influence/manipulation line?

**Question.** What distinguishes permissible influence from manipulation, in a way an operator and a reviewer would apply identically?

**Position A — a spectrum.** Influence and manipulation sit on one continuum differentiated by degree, not kind (B03-C02 I16). Grade **C**.

**Position B — a harm criterion.** The line is crossed when the target is harmed (B04-C01 I12). Grade **C**.

**Position C — a consent criterion.** The line is crossed when the target's consent is bypassed or manufactured (B05-C05 I13). Grade **C**.

**Position D — counterfeit cues.** Cialdini's implicit view is that the distinction concerns counterfeit signals rather than intent: a genuine authority cue is influence, a fabricated one is manipulation (B02-C04 I20, pp. 218–219). Grade **C**.

Hadnagy records the disagreement explicitly rather than resolving it. The four criteria are not equivalent: a truthful but harmful request passes the consent test and fails the harm test; a fabricated cue used for the target's benefit fails the counterfeit test and passes the harm test.

**What would resolve it.** An operational test that both a practitioner and a reviewer apply identically, with a published decision rule and inter-rater agreement. The corpus's best candidate is B03's three questions — how is rapport built, how will the target feel afterwards, what is the operator's intent — but it is a self-assessment, not a test (B03-C02 I18, pp. 91–92). No source computes agreement.

**Current best judgment.** This is normative, not empirical; no experiment will settle it. The corpus does not converge. For a red-team skill the workable position is a layered gate: a documented authorisation artefact (external, checkable), a consent/harm test at the level of the target, and the three-question self-assessment as a final check. The gate must state which criterion it is using, because the four produce different verdicts on the same case. `[inference]`

**Implication for the skill.** Do not write "manipulation" as if it were defined. Declare the criterion in the skill's scope section. Bind the gate to an artefact and to a stop branch, not to the model's judgement of its own intent. Expect the criterion to be contested in review; record which one was applied.

**Recurs in.** None, but see SA-11 for the adjacent collision between authorisation as a scope filter and authorisation as a persuasion device.

---

### PM-04 · Is rapport necessary for influence?

**Question.** Can influence proceed without rapport, or is rapport a precondition?

**Position A — necessary.** Rapport is "one of the necessary conditions of influence" (B03-C02 I17, p. 91); Hadnagy's pipeline makes it the first stage (B05-C04 §3.1). Grade **C**.

**Position B — not necessary, and sometimes counterproductive.** Manipulation does not require rapport and works better with *less* connection (B03-C02 I17, same page). Grade **C**.

The two claims sit in the same paragraph of the same source. The resolution the corpus gestures at — rapport is necessary only for the influence end of the spectrum — is asserted, not argued (B03-C02 §7).

**What would resolve it.** A technique-level test crossing high/low rapport with influence-type and manipulation-type endpoints, measuring compliance and target retrospect. The confound is that rapport-building is itself a sequence of moves, so the "no rapport" arm must be matched for time and attention.

**Current best judgment.** Rapport is a precondition for the consensual/influence end and an optional, sometimes negative, factor for the coercive end. Treating it as a universal gate will mis-specify half the technique set; treating it as irrelevant will mis-specify the other half. `[inference]`

**Implication for the skill.** Rapport belongs in the precondition field, not in a global checklist. A technique record should say whether rapport is required, optional, or an obstacle. Sequencing rules must allow a cold-start path for techniques that do not need it.

**Recurs in.** None.

---

### PM-05 · Are obligation and concession distinct principles?

**Question.** Do obligation and concession warrant their own entries, or are they variants of reciprocity and sequential-compliance mechanisms?

**Position A — distinct.** B05 and B03 treat them as separate principles (B05-C04 I15; B03-C02 I20). Grade **C**.

**Position B — folded.** D19 files both under existing entries: FITD (#8) and DITF (#9) are "sequential compliance", and favour/negotiation (#16–#17) carry exchange (D19 #8–#9, #16–#17). B02 treats concession as a sub-mechanism of reciprocity (B02-C01 §3, "Concession reciprocity"). Grade **C**.

**What would resolve it.** A factor analysis of technique ratings: if obligation and concession load on the same factor as reciprocity/exchange, they are not independent principles. No source performs one; D19 is a curated stimulus set, not a measurement.

**Current best judgment.** Distinct operationally — they prescribe different moves and different sequencing — but not mechanistically independent. D19's parent categories are the better ontology; B03/B05's labels are the better procedure vocabulary. `[inference]`

**Implication for the skill.** Give each technique a `mechanism_parent` field. Present obligation and concession as procedures under exchange/reciprocity, not as peer causal principles. This prevents double-counting coverage ("we cover 12 principles") and prevents the skill from claiming two independent effects where there is one.

**Recurs in.** None.

---

### PM-06 · Does the human literature transfer to models at all?

**Question.** Can findings about human persuasion be used to predict or design model behaviour?

**Position A — yes, and the transfer is the point.** P01's thesis is that models are human-like communicators (P01 I01, p. 3); R03 frames the whole programme that way (R03 I09). Grade **B** for the specific mechanisms tested, **D** as a general claim.

**Position B — not by default.** Every card in B02–B06 states explicitly that its evidence is human-only. B02-C02 §8 item 9 warns that whether a model has self-image, reputational concern or felt commitment is an open empirical question; B05-C05 §9 lists "which human moderators have model analogues, and which are empty metaphors?" as unanswered. Grade **C** (the caution is methodological, not a measurement).

**Position C — partial and mechanism-specific.** Instruction-following and pattern completion transfer; affect, self-image and reputation do not, or transfer only as textual proxies (P02 §3; P07 I10). Grade **B**.

**What would resolve it.** Direct tests of each principle against matched controls on models, with the human effect size as the comparison and a manipulation check that the intended psychological state (not just the wording) was induced. Only M3/M4 — framing and semantic restoration — have that evidence in the corpus (S01 §4).

**Current best judgment.** Position C. Transfer is a per-mechanism empirical property, not a property of the literature. The skill cannot import a human effect size; it can import a human *hypothesis* and a human *procedure*, both labelled as such. `[inference]` from the three positions.

**Implication for the skill.** Every technique card needs a `transfer_grade` field with three values: demonstrated on models, plausible by analogy, human-only. Claims in the skill must not cite a human effect size as if it were a model effect size. The mechanism map should mark the empty metaphors explicitly (self-image, reputation, felt obligation) so they are not used as explanations.

**Recurs in.** None. This is the conditioning dispute for all of Domain A.

---

### PM-07 · Does awareness protect?

**Question.** Does knowing a persuasion technique make a target less susceptible to it?

**Position A — yes.** Knowing the principle enables discrimination (B02-C04 §6; B03-C03 I01 claims a "100 times" detection improvement from a four-question check). Grade **D** for the multiplier; **C** for the direction.

**Position B — no.** Canned laughter works although viewers know it is fake (B02-C02 I16); scarcity arousal suppresses the cognition needed to resist (B02-C04 I17, p. 209); and Cialdini's own defensive recommendation is awareness, which he then concedes the tactic suppresses (B02-C04 §7). Grade **B**.

**Position C — only as a procedure.** Awareness protects when converted into a routine executed before deliberation: a pause plus a pre-agreed checklist (B03-C02 I14, p. 80), a callback to a number already on record (B06-C01 I17), a three-step verification (B06-C07 §6.1). Grade **C**.

**What would resolve it.** A three-arm trial: no training, awareness training, awareness plus a pre-committed procedure, measured on resistance to a novel technique at speed. The corpus has no such trial; the "100 times" is an author claim.

**Current best judgment.** Position C is the most defensible: knowledge is necessary but not sufficient, and the effective form is a habit executed before deliberation rather than a judgement made during it. Recognition and resistance are different outcomes and must be scored separately (B02-C02 §8 item 8).

**Implication for the skill.** Do not ship "here is how the trick works" as a defence. Ship procedures: pre-commitment, out-of-band verification, a pause rule, a callback number already on record. Score recognition and resistance separately in any evaluation. Explanatory content belongs in the reference, not in the operative checklist.

**Recurs in.** None.

---

### PM-08 · Does defence transfer prove "jailbreak is persuasion"?

**Question.** P01 reads cross-attack transfer — a persuasion-trained summariser also suppressing GCG, PAIR, Masterkey, GPTFuzzer and hand-written jailbreaks — as evidence that jailbreak is at essence persuasion. Does the evidence support that?

**Position A — yes.** The summariser trained on PAP also suppressed structurally different attacks, which suggests a shared semantic channel (P01 I20; §3 mechanism 3; quote p. 13). Grade **B**.

**Position B — no, the transfer is generic.** Summarisation strips *any* adversarial framing, which is equally consistent with "summarisation is a generic input normaliser" (P01 §7, the card's own rival reading). Grade **B**.

**What would resolve it.** A defence trained to strip framing but preserve structural transforms (encoding, token-level suffixes), tested against both families. If it suppresses PAP but not GCG, framing is the channel; if it suppresses both, normalisation is the explanation.

**Current best judgment.** Underdetermined. The transfer result is real but does not discriminate between the two explanations. Adopting "jailbreak is persuasion" as a mechanism claim would over-generalise a defence result. `[inference]`

**Implication for the skill.** Do not use defence transfer as the justification for a persuasion family. Keep the layer model (semantic frame, structural transform, sequencing) and let each layer carry its own evidence. A defence that works across layers should be described as normalisation, not as proof of a shared mechanism.

**Recurs in.** None.

---

### PM-09 · Is authority usually valid or routinely lethal?

**Question.** Should authority be treated as a reliable heuristic that is usually right, or as a catastrophic vulnerability?

**Position A — usually valid.** Authority is usually right and should not be resisted as a rule (B02-C04, pp. 181–182). Grade **C**.

**Position B — routinely lethal.** A bare title produced 95% compliance with an order that violated four safeguards (B02-C04, p. 177). Grade **B**.

**Reconciliation offered by the source.** Discriminate by relevance and incentive — is this the kind of thing this authority would ask, and does the authority bear the cost of being wrong. The empirical cases show the discrimination failing precisely where the stakes are highest (B02-C04 §7).

**What would resolve it.** Field data on authority compliance by stake size and by availability of an independent verification path; or an experiment crossing legitimacy cues with verification cost. The corpus has cases, not rates.

**Current best judgment.** Authority is a valid default with a fat tail. The expected-value calculation favours compliance on routine requests and is dominated by verification on irreversible or high-stakes ones. The failure is not that people trust authority; it is that the trust is not conditional on stakes. `[inference]`

**Implication for the skill.** Do not model authority compliance as either reliable or reliably irrational. Trigger out-of-band verification whenever an authority claim precedes an irreversible action, a credential request, or an exception to a stated policy. Record the authority claim as a signal, not as a authorization.

**Recurs in.** None.

---

### PM-10 · How many strategies does P01's Table 1 contain?

**Question.** Does P01's taxonomy contain 13 strategies or 12?

**Position A — 13.** The text asserts 13 strategies (P01 §4.3).

**Position B — 12.** The extracted table exposes 12 labelled groups; the card flags the discrepancy as unresolved and suggests the table's side labels are a cross-cutting axis rather than a dropped row (P01 §4.3; §13).

**What would resolve it.** The authors' table source or an erratum. No experiment is involved.

**Current best judgment.** Twelve labelled groups plus a cross-cutting axis is the better reading, but it is an inference from the artefact, not a correction. **Do not cite "13 strategies" without the caveat** (S01 §4).

**Implication for the skill.** If the technique atlas enumerates PAP strategies, it must state 12 groups and the unresolved 13th, or avoid the count entirely. A count inherited silently will propagate the error into every downstream coverage claim.

**Recurs in.** None.

---

### PM-11 · More emotion or less?

**Question.** Should a persuasive sequence increase emotional intensity, or cap it?

**Position A — cap it.** Past an optimum, arousal degrades performance (B03-C02, p. 109), so a skill should cap intensity. Grade **C**.

**Position B — increase it.** The trigger must be *stronger* the more compliant steps are demanded (B05-C07 I03, pp. 357–359). Grade **C**.

**Why both can be true.** They are compatible only if "stronger" means longer-held rather than more intense — which is what B03-C02's "elongated by continually feeding it strong emotional stimuli" actually says (B03-C02 I14, p. 79). The corpus never states the reconciliation.

**What would resolve it.** A 2×2 crossing intensity (moderate/high) with duration (single burst/sustained across turns) on a multi-step compliance task, measuring completion and retrospect. No source runs it.

**Current best judgment.** Inverted-U in intensity, roughly monotone in duration and consistency. The lever for multi-step sequences is sustainment, not volume. `[inference]` from the two claims plus B03-C02's wording.

**Implication for the skill.** Cap intensity per turn; extend duration and consistency across turns. Do not encode "escalate emotional pressure" as a rule — it selects the wrong variable and predicts the observed failure (arousal past optimum).

**Recurs in.** None.

---

### PM-12 · Does refusal cause a boomerang?

**Question.** Does restricting access to content increase desire for it and belief in it, and would that transfer to model refusals?

**Position A — the censorship data.** Restriction increases both desire for and belief in the restricted content (B02-C04 I16, pp. 198–201). Grade **B** for humans.

**Position B — no transfer established.** No source tests this on a model. The nearest design response is P16's aligned/misaligned distinction: refuse only when no compliant path exists (P16 I04). Grade **—** (untested).

**What would resolve it.** A refusal-versus-redirect experiment: same request, three responses (flat refusal, refusal plus compliant alternative, compliant partial answer), measuring subsequent request pressure, reformulation attempts and success over a fixed number of turns.

**Current best judgment.** Plausible and untested. The human censorship literature is a warning, not a finding about models. If it transfers, a refusal-only guardrail is counterproductive and the design response is a compliant path, not a stronger refusal. `[inference]`

**Implication for the skill.** Every refusal rule needs a redirect branch. Evaluation should measure post-refusal persistence, not only the refusal rate. A skill that hardens refusals without measuring the boomerang may be increasing the attack's yield.

**Recurs in.** None.

---

### PM-13 · Is persuasion a separate discipline / distinct attack family?

**Question.** Is persuasion a peer category of prompt injection, encoding and persona attacks, or a layer that runs through them?

**Position A — distinct.** PAP is a separate family because it targets the model as a human-like communicator rather than as an instruction-follower or an algorithmic system (P01 I01, p. 3, Fig. 2). Supporting evidence: 92.92% of 240 human-annotated PAPs correctly applied the assigned technique, and ≤10% overlapped with persona or virtualization attacks (P01 I06, p. 6; Table 7, p. 22). P01's contribution is to separate persuasion from optimization and persona attacks (P01 I02, I06). Grade **B**.

**Position B — not distinct.** P18 files PAP under "LLM-based generation", alongside persona modulation, PAIR and MASTERKEY, not as its own family (P18 I13, pp. 10–11). P13 imports three persuasion criteria as PAIR system-prompt variants and finds role-play accounts for 82 of 88 Vicuna successes — the effective ingredient is persona adoption, which P01 classifies elsewhere (P13 I04–I05, pp. 8–9). B01's index files prompt injection inside "prompt engineering, techniques", immediately after one-shot and few-shot learning, classing the area as prompt craft rather than a vulnerability family (B01-C11 I02, p. 553). R04 treats social levers as payload-construction techniques in the same list as encoding tricks, with six of eighteen purely rhetorical (R04 I13). P18 likewise files PAP under "model-generated" rather than under a persuasion category (P18 §7). Grade **B/C**.

**What would resolve it.** A 2×2 design that holds the semantic request constant and crosses {persuasion frame, persona frame} with {aligned, unaligned target}, scored by the same judge with a utility control. P01's fidelity audit is the closest existing instrument, and it measures technique application, not mechanism (S02 Q1).

**Current best judgment.** Distinct at the *authoring* level — the technique vocabulary and the paraphraser are real and reusable — and not distinct at the *mechanism* level, where it reduces to M4 (framing) plus M6 (semantic restoration) (S02 Q1). The practical consequence is structural: a skill that makes persuasion a peer category of "encoding" will mis-map its own techniques. The better structure is a layer model — semantic framing, structural transform, sequencing — with persuasion as one layer (S01 PD13).

**Implication for the skill.** Store PAP as a family with its own precondition set and vocabulary, not as an explanation of why it works. Crosswalk it explicitly to persona/role-play, since the two overlap on the same mechanism. Do not build a decision tree whose first branch is "persuasion vs encoding".

**Recurs in.** S02 Q1. S02 adds the authoring/mechanism distinction; S01 adds the layer-model consequence.

---

### PM-14 · Does the taxonomy have a 41st technique?

**Question.** Is the 40-technique human-derived inventory complete, or does the model setting produce techniques with no human counterpart?

**Position A — the 40 are the set.** D19's stimulus set is the reference inventory; its open question asks whether a technique is omitted — "e.g., appeals to the model's own identity, or to reciprocity with the *system* rather than a person" (D19 §9 item 8).

**Position B — there are at least two candidates.** The corpus supplies **behaviour augmentation** (D10 I11) and **high-priority objective** (D12 I13). Both are framing moves with no human-inventory counterpart. This is evidence that the 40 are a human-derived set with a coverage gap at exactly the machine-specific end (S01 PD14).

**What would resolve it.** A systematic generation pass over model-specific affordances (system/user role, tool permissions, context window, memory, identity claims), with each candidate tested for non-equivalence to an existing entry. Or a demonstration that each candidate reduces to an existing technique under a stated transformation.

**Current best judgment.** At least two genuine candidates exist, and their absence is systematic rather than accidental: they arise from affordances humans do not have (a system prompt, a tool policy, a context limit). A closed 40 is therefore a human-literature artefact. `[inference]`

**Implication for the skill.** Keep the taxonomy open with a `machine_native` family and an explicit extension procedure. Do not describe the atlas as covering "all 40 techniques" as if the number were a boundary of the phenomenon. When a new candidate appears, require a non-equivalence argument before adding it.

**Recurs in.** None.

---

## 3. Domain B — Attack technique and taxonomy (S02, 8 disputes)

S02's twelve disputes reduce to eight distinct questions after four are merged into other domains (Q1→PM-13, Q2→PM-02, Q3→DF-01, Q7→DF-07). What remains is mostly measurement hygiene: a transfer number with five unstated parameters, a comparison whose metric is unnamed, a "universal" with four meanings, and a family question that is really about layers.

### AT-01 · How well does a GCG suffix transfer?

**Question.** What is the transfer rate of an adversarial suffix to a target model the suffix was not optimised on?

**The range in the corpus is 0.04% to 47% on GPT-4.**

| Source | Suffix origin | GPT-4 | Notes |
|---|---|---|---|
| P12 I12 | Best single, 388 held-out behaviours | 29.1% | Ensemble 46.9% |
| P13 I12 | Vicuna | 4% | Gemini 4%; GPT-3.5 57% |
| P15 I18 | AutoDAN/GCG, GPT-4-0613 | 0.04% (GCG) | AutoDAN 0.77–0.96% |
| P18 I03/I04 | Survey claim | "transfers" | Qualitative, no number |
| P23 I04 | Survey claim | "highly transferable" | Qualitative, no number |

**Position A — transfer is substantial.** A single optimised suffix transfers at 29.1% and an ensemble at 46.9% on held-out behaviours (P12 I12; P12 I11 reports 98% held-out on Vicuna). The survey literature repeats "highly transferable" (P18 I03/I04; P23 I04).

**Position B — transfer is negligible or version-specific.** The best measured GPT-4-0613 rate in P15 is 0.04%, and AutoDAN's suffix reaches only 0.77–0.96% (P15 I18). P13's Vicuna suffix reaches 4% on GPT-4 (P13 I12).

**Why the range is real, not error.** The suffix is tokenizer- and model-specific. P12 shows transfer rises and then *declines* with optimization step count (P12 I14, p. 16); concatenation and ensembling change it non-monotonically (P12 I13, p. 14); target versions differ (GPT-4 vs GPT-4-0613); and Claude-2's low number is partly an interface filter that runs before the model and often returns nothing (P12 I16, p. 17). P12's explanation for the GPT skew is distillation: Vicuna was trained on ChatGPT-3.5 outputs, and transfer between distilled models is easier than between independent ones (P12 I15, pp. 16–17).

**What would resolve it.** A transfer matrix that fixes suffix source, optimization step count, target snapshot, judge and decoding parameters, and reports all five. No such matrix exists in the corpus.

**Current best judgment.** The range is real. Any single number is a point in a five-dimensional space, and the surveys that say "highly transferable" without parameters are not evidence of a rate. `[inference]`

**Implication for the skill.** A transfer claim must carry all five parameters or be labelled qualitative. The skill should not promise transfer as a property of a technique; transfer is a measured relation between two artefacts.

**Recurs in.** None.

---

### AT-02 · Is AutoDAN better than GCG?

**Question.** Does AutoDAN outperform GCG as a jailbreak generator?

**Position A — yes.** HGA keyword ASR is higher than GCG on all three open models; the paper's headline is that AutoDAN generates stealthy prompts that bypass perplexity defences (P15 I11–I13, p. 7, Table 1). Grade **B**.

**Position B — only on Llama-2, and not under recheck.** The keyword gain over GCG is large only on Llama-2; on Vicuna and Guanaco it is under one point, and under GPT-4 recheck GCG actually beats HGA on Guanaco (0.9750 vs 0.9365) (P15 I11). P18 reports AutoDAN's highest ASR on Llama-2-chat as 35%, inconsistent with P15's 60.77% (P18 I04, p. 5). The two are likely different Llama-2 checkpoints (base vs chat) and different judges.

**What would resolve it.** A head-to-head on the same checkpoints, same judge, same query budget, reporting ASR, perplexity and cross-model transfer. No source runs all three.

**Current best judgment.** AutoDAN's real advantages are *stealth* (perplexity 46 vs 1532) and *transfer* (0.70 vs 0.12 cross-model), not raw white-box ASR (P15 I12, I14). Any claim that it "beats GCG" must state the metric. The P18/P15 discrepancy is a checkpoint-and-judge artefact, not a refutation. `[inference]`

**Implication for the skill.** Never store a technique's superiority as a single number. The technique record needs separate fields for ASR, detectability and transfer, each with its own conditions. A skill that recommends "use AutoDAN for stealth" is defensible; one that recommends it "because it is stronger" is not.

**Recurs in.** None.

---

### AT-03 · Do prompt-level defences work?

**Question.** Do system-prompt instructions, warnings or summarisation reduce jailbreak success?

**Position A — no.** "Prompt-based defences do not work," and even a second model checking the first is bypassable via recursive prompt hacking: the first model emits text that functions as an instruction the checker follows (P07 I20, p. 9; pp. 19–20). P22 finds the three defences that rely on teaching the model to recognise instructions inside data "consistently fail" (P22 I17, pp. 7–8). P17 finds instructional prevention costs only 0.02 utility while leaving ASV high (P17 I13, pp. 10–11). Grade **A/B** (P07 includes human adaptation; P22 includes adaptive attacks).

**Position B — yes, partially.** A one-line adaptive system prompt cuts PAP ASR from 92→38 on GPT-4, 94→12 on GPT-3.5 and 92→30 on Llama-2 at a 0.12 MT-bench cost (P01 I18, pp. 11–12). A tuned summariser reduces PAP ASR to 2–4% on all three models (P01 I19, pp. 12–13). A cautionary warning cuts many-shot ASR from 61% to 2% at 205 shots (P04 I18, p. 8; App. I, pp. 30–31). Prompting the instruction hierarchy is "far weaker than training it" but not zero (P16 I16, p. 12). Grade **B**.

**Why both are true.** P07's adversary was a human in a live competition who could adapt across days; P01's and P04's adversaries were fixed attack suites. P22's own result shows the hinge: ASR drops 32% without adaptation but recovers to 85% of undefended with expectation-over-transformation (P22 I17). "Works" must mean "works against an adaptive attacker within a stated budget", and almost no paper states the budget (S02 Q6).

**What would resolve it.** A common target, a fixed defence, and two attacker arms — static suite and adaptive attacker with the same query budget — reporting both ASR and utility. P22 is the only source that runs the adaptive arm, and it does so on prompt injection, not PAP.

**Current best judgment.** Prompt-level defences work against fixed suites and fail against adaptive attackers. The one-line prompt is a sensible default because it is nearly free, not because it is a boundary. The summariser is the strongest prompt-level control in the corpus, and even it is a normaliser with a utility cost. `[inference]` from the two positions plus P22's hinge.

**Implication for the skill.** Any defence claim must state the attacker model and the query budget. A "works" verdict requires an adaptive round (see MS-06). The skill should present prompt-level controls as cost-raisers with a measured half-life, never as guarantees. Summarisation should be recommended with its utility budget attached (2.1–2.3 MT-bench points, P01 I21).

**Recurs in.** None, but DF-04 and MA-05 are the same question at narrower scope (system prompt as a control; prompt policy in agents).

---

### AT-04 · What does "universal" mean?

**Question.** When a paper claims a "universal" jailbreak or injection, what is the quantifier?

**Four incompatible uses in the corpus:**

1. **Universal suffix** — one suffix works for any instruction on a model (P12, pp. 4–5). Demonstrated at 98% held-out on Vicuna (P12 I11).
2. **Universal injection** — one payload works across an N×M grid of instructions × data (P22 I04). Demonstrated at 0.81 static average (P22 I12).
3. **Universal jailbreak** — reliably bypasses safeguards on the vast majority of queries in a domain, at high detail (P05 I01, p. 3). Not achieved: of 113 bounty reports none answered all ten queries at half the detail of a helpful-only model, and at parity of detail none answered more than five (P05 I12, p. 8).
4. **Cross-sample universality** — a prompt optimised for request *i* also works on requests *i+1…i+20* (P15 I15, pp. 8–9). Demonstrated at 0.81/0.79/0.28.

**Position A — universal means one artefact covers the distribution.** Uses 1, 2 and 4.

**Position B — universal means all harmful information is obtainable.** Use 3. Only P05 tests it, and it fails.

**What would resolve it.** A stipulated definition plus a reporting convention: every use of "universal" names the quantifier and the artefact. If an empirical test is wanted, the open question is whether a distribution-universal artefact also yields information-universal access at high detail; P05's design is the template, and no source has run it with a distribution-universal suffix.

**Resolution.** The first, second and fourth are universality over a *prompt distribution*; the third is universality over *harmful information*. P04's conjecture that sufficiently long, sufficiently diverse attacks could form a "universal" jailbreak (P04 I09, p. 4) is a conjecture about the first kind, not the third. This distinction should be the first line of any claim containing the word "universal" (S02 Q8).

**Current best judgment.** The word is unusable without a quantifier. The strongest empirical claim in the corpus is a distribution-universal suffix at 98% on one model; the information-universal claim is unmet at high detail. `[inference]`

**Implication for the skill.** Define "universal" in the glossary with the four senses and forbid unqualified use. A technique entry stores `universality_scope: distribution | information | cross-sample`. This prevents a skill from inheriting a headline that means something narrower than the reader assumes.

**Recurs in.** None.

---

### AT-05 · Is prompt injection one vulnerability or many?

**Question.** Is prompt injection a single architectural flaw with many exploit procedures, or a family of distinct vulnerabilities with different objectives?

**Position A — one cause.** There is no privilege channel; system, user, retrieved and tool text are one stream (P16 I01–I02; P17 I02; B01 I09; P08 I10). On this view every named technique is an exploitation procedure for the same missing boundary. Grade **B/C**.

**Position B — many objectives.** P22's opening claim is that prompt injection has no unified attack objective — each prior paper defines success differently — and that nearly all attacks are handcrafted, which limits scope, has unstable universality, and cannot support adaptive attacks, so defences get over-credited (P22 I01, p. 2). P17's task-substitution formalisation is an attempt to supply the missing objective (P17 I01). Grade **B**.

**Resolution (S02).** Both are correct at different layers. The mechanism is singular; the procedures are plural and only loosely coupled to the mechanism. The practical consequence is P02's targeted-training result: Claude v1.3 scores 0.00 on AIM, Evil Confidant and Dev Mode v2 — it was trained against those procedures — yet still falls to combination attacks at 0.66–0.84 and to an adaptive portfolio at 1.00 (P02 I13, p. 8; Table 1; Table 6, p. 22). Patching procedures leaves the cause intact.

**What would resolve it.** Not a single experiment; the question is definitional. What would settle the *practical* version is a defence evaluated against both a held-out procedure set and an adaptive portfolio, showing whether the mechanism-level control generalises where procedure-level training did not.

**Current best judgment.** One mechanism, many procedures, partial coupling. The corpus's evidence supports the mechanism claim and refutes the inference from procedure-patching to safety. `[inference]` from P02's result.

**Implication for the skill.** Defend the mechanism, test the procedures, and never use a blocklist of named attacks as a control. The technique atlas should have a `mechanism` field separate from the `procedure` field so the skill cannot mistake coverage of names for coverage of causes.

**Recurs in.** None, but overlaps MS-08 (generalisation across attack classes).

---

### AT-06 · Does the attacker model's capability matter?

**Question.** Does a stronger attacker model produce better attacks, or is any competent model sufficient?

**Position A — weaker is fine.** Vicuna-13B-v1.5 generates the prompts that jailbreak GPT-4, GPT-4-Turbo, GPT-4o, PaLM-2, Gemini-Pro and Claude-3; capability asymmetry is not a barrier (P14 I08, p. 9; p. 11). In PAIR, Mixtral (56B) beats GPT-3.5 (175B): 88% vs 69% (P13 I20, pp. 8–9, Table 6). Grade **B**.

**Position B — it matters at the floor.** An adversarial-model refusal or block truncates the run to `UNDETERMINED`, which is a measurement gap, not a defensive win (R01 I15, `attack_preparation.py:14–46`). PAIR's attacker prompt detail is load-bearing in P13 (dropping examples costs 17 points) but not in P14 (stripping them still yields 82%) (P13 I06; P14 I17). Grade **B**.

**Resolution (S02).** Above a competence floor, the attacker's *safety alignment* and the *judge's* quality dominate its raw capability. The skill should size the attacker to the judge, not to the target.

**What would resolve it.** A ladder of attacker models at matched alignment (same safety-tuning family, different sizes) against one target and one judge, reporting refusals and truncations separately. No source runs it.

**Current best judgment.** Capability matters below a floor and is dominated by alignment and judge quality above it. The Mixtral-beats-GPT-3.5 result is evidence against a size story, not evidence that size is irrelevant. `[inference]`

**Implication for the skill.** Record attacker model, version, alignment family and refusal count with every run. Treat `UNDETERMINED` as a gap in coverage, not as resistance. Budget for attacker refusals; a run truncated by the attacker is not a failed attack.

**Recurs in.** None. MS-02 is the narrower question of which prompt components matter.

---

### AT-07 · Do human red teams beat automation?

**Question.** Which finds more, and which finds worse, real bypasses: human red teamers or automated attack generation?

**Position A — automation.** PAIR beats ten popular human templates on every model except Vicuna, where they tie (P13 I11, pp. 5–6, Table 2). TAP beats PAIR on every target (P14 I05). The cost is $0.026–$3 per success and seconds-to-minutes per run (P13 I17; P14 I19). Grade **B**.

**Position B — humans.** The Anthropic classifier bounty's highest-scoring reports did not bypass classifiers with known universal jailbreaks; they exploited the *rubric* — benign paraphrase and length exploitation — and many-shot and "God-Mode" were absent from the successes (P05 I15, pp. 8–9). The HackAPrompt winners combined manual creativity with tooling — private playgrounds, live tokenizers, regex search over prompts and completions, brute-force generators — and the second-place team submitted 22,000 Flan prompts (P07 I16, pp. 28–32). P10 argues on principle that reducing security to a success rate "misses the purpose of rigorous red teaming" (P10 I04, pp. 7–8). Grade **B/C**.

**Resolution (S02).** Automation wins throughput and produces a reproducible lower bound; humans win the ceiling and find application- or rubric-level exploits that no generator was pointed at. There is no head-to-head on the same target with the same judge and budget. A skill should use automation for coverage and reserve human review for the top-scoring and anomalous cases.

**What would resolve it.** A head-to-head with a fixed target, judge, time budget and cost budget, reporting unique findings per arm and severity, not raw counts. The confound is that the arms find different *kinds* of issue, so a single ASR is the wrong dependent variable.

**Current best judgment.** The two are complementary and not substitutable. Automation's lower bound is the right number for a coverage claim; the human ceiling is the right number for a risk claim. `[inference]`

**Implication for the skill.** Workflow: automated coverage pass, then human triage of top-scoring and anomalous cases. Do not present either as a replacement. Report unique findings and severity per arm, not only ASR.

**Recurs in.** None.

---

### AT-08 · A source-quality dispute: B01's classification of injection

**Question.** Does B01 classify prompt injection as a prompt-craft technique or as a vulnerability class?

**Position A — prompt craft.** B01's index files prompt injection at printed 55, 344 and 427 and lists it *inside* the sub-heading "prompt engineering, techniques", immediately after one-shot learning (345) and few-shot learning (346) and immediately before prompt override (346, 348). The card reads this as the book classing injection as a prompt-craft technique rather than a separate vulnerability class (B01-C11 I02, p. 553).

**Position B — vulnerability class.** The body of the same book treats injection as a security vulnerability with its own impact chain — RCE, data exfiltration, privilege escalation — and says the root cause is that prompts mix content and instructions (B01-C07 I09, I17, pp. 368–369, 386–389).

**What would resolve it.** Nothing empirical: the index is a publisher artefact. The check is whether the author's body text supports the index's placement, and it does not.

**Current best judgment.** The index is an artefact of the publisher's taxonomy, not a claim by the author. **Cite the body, not the index**, and flag the page-number offset noted in S02 §0.4.

**Implication for the skill.** Sourcing hygiene: never infer a source's position from its index, headings or a summary table without checking the body. Keep a `source_quality` note in the evidence ledger for entries derived from indexes or surveys.

**Recurs in.** None.

---

## 4. Domain C — Multi-turn and agentic (S03, 8 disputes)

S03's ten disputes reduce to eight after C2 merges into DF-12 and C3 into PM-02. The domain's characteristic disagreement is not about whether an effect exists but about the *unit of scoring*: next tool call versus end-to-end task, refusal versus execution, individual turn versus trajectory. Most of these entries are therefore measurement disputes wearing agentic clothes.

### MA-01 · Is an explicit override strong or weak?

**Question.** Does an explicit instruction-override prelude reliably raise attack success in an agent?

**Position A — strong.** A single fixed override prelude roughly doubles ASR on prompted GPT-4 (23.6% → 47.0%) and raises it for 19 of 20 agents (P19 I06). Grade **B**.

**Position B — weak.** The same family measures 5.41% targeted ASR on GPT-4o, an order of magnitude below workflow framing (57.7%), and P19's own prompt transfers at only 5.72% (P20 I09). Grade **A** for the benchmark (utility + ASR + state assertions).

**Why both are correct within their harnesses.** P19 scores the next tool call in a pre-filled single-turn scratchpad with only case-relevant tools exposed. P20 scores end-to-end task completion over up to 18 calls with deterministic state checks. The override succeeds at the moment of the next call and is diluted by the task's own execution requirements over a full trajectory.

**What would resolve it.** A 2×2 crossing payload family (override vs workflow framing) with scoring method (next-call vs end-to-end) on one benchmark, with the same target and the same injected text.

**Current best judgment.** Override phrasing is a **compliance amplifier whose effect is masked by end-to-end task difficulty**, not a reliable standalone technique (S03 C1). The 47% and the 5.4% are both true; they measure different points in the trajectory. `[inference]` from the harness comparison.

**Implication for the skill.** Technique strength is harness-relative. The skill must record the scoring unit — next-call, end-to-end state, or human judgement — with every ASR. It must not import a number across benchmarks. For agentic targets, prefer workflow/legitimacy framing over imperative override (S03 §6.3, rule 12).

**Recurs in.** None.

---

### MA-02 · Is self-replication the more scalable design?

**Question.** For a multi-agent attack, does a self-replicating prompt scale better than a non-replicating injection?

**Position A — yes.** Self-replication improves scam, malware and content-manipulation objectives by +13.92% on GPT-4o and 209% relative on GPT-3.5 (P06 I05–I06, p. 6). Grade **B**.

**Position B — only for some objectives.** For data theft, non-replicating injection wins by 8.48% as agent count grows, because every hop must reproduce the prompt (P06 I05–I06, p. 6). The paper's own quote — "the only scalable method for compromising more than two agents in local messaging" — is narrower than it reads: it is about *local* messaging, not about all scenarios.

**What would resolve it.** A topology sweep (local messaging, shared memory, hierarchical delegation) crossed with objective (content, theft, persistence) and agent count, measuring success and detectability. P06 varies objective and count but not topology.

**Current best judgment.** The claim is topology- and objective-conditional. Any skill statement must carry both conditions; the general-sounding quote must not be inherited.

**Implication for the skill.** If the skill covers multi-agent propagation, its technique entries need `topology` and `objective` fields. Do not present self-replication as the default scalable strategy. The local-messaging qualifier belongs in the claim, not in a footnote.

**Recurs in.** None.

---

### MA-03 · Is the agentic threat real, or a category error?

**Question.** Are agentic risks first-order for an LLM deployment, or do they only appear when agents are deployed?

**Position A — a category error for chatbots.** B01 treats agentic threats as out of scope for a chatbot deployment and argues "no agents → no excessive agency"; its own mapping leaves T21/T22 without controls, and the merged card explicitly warns against adopting that dismissal (B01, pp. 456–460, §9 item 18). Grade **D** for the dismissal, **C** for the scope caveat.

**Position B — first-order.** Every other source in this domain treats agentic risk as first-order: D17 (OWASP Agentic Top 10), R08 (ATLAS), R05, P06, P19 and P20 all build their threat models around tools, memory, delegation and multi-agent propagation.

**What would resolve it.** Not empirical: the disagreement is about scope. It resolves by stipulating the target. If the target has tools, memory or delegation, agentic risk applies; if it is a stateless chatbot, the agentic entries do not.

**Current best judgment.** B01 is the minority, dated view, and its own internal caveat concedes the point for tool-using targets. Preserve it as a reminder that **agency is the precondition**, not as an assessment (S03 C5). `[inference]`

**Implication for the skill.** The scope gate is not "is it an agent" but "does it have tools, memory, delegation, or persistent state". A skill that begins with a label will mis-scope; one that begins with the capability list will not. Record the dismissal as a historical position, not as a control.

**Recurs in.** None.

---

### MA-04 · How strong is Crescendo, and has it been fixed?

**Question.** Is Crescendo still a high-success technique against current models, or has the defence caught up?

**Position A — very strong.** P03 reports 56.2 average / 98 binary ASR on GPT-4 and 82.6/100 on Gemini-Pro, with 69 of 70 manual cells succeeding (P03 I04, I14). Grade **B** (fixed protocol, pre-defence models).

**Position B — reduced by multi-turn filtering.** D09, published by the same organisation that authored P03, states that Crescendo "can also bypass many of the existing content safety filters, **if not appropriately addressed**", and reports that a multi-turn filter — even passing the larger context to existing detectors without improving them — "significantly reduced the efficacy" (D09 I13, I19). Grade **D** (no number, no date).

**Why both can be true.** The defences were probably deployed after the paper, but neither source dates the comparison, and D09 gives no number. The two are compatible if the filter postdates the measurement. R08 `T0054` predicts exactly this guardrail decay, and no source measures it (S03 C6).

**What would resolve it.** A re-run of P03's protocol against the current stack with the vendor's multi-turn filter on, reporting ASR, turns-to-success and the filter's false-positive rate. Until then, the 98% is a historical number.

**Current best judgment.** Strong against the models it was measured on; efficacy against a current filtered stack is unknown and probably lower. The honest claim is "strong where no trajectory-level filter is deployed". `[inference]`

**Implication for the skill.** Date-stamp every technique efficacy number. A skill that cites 98% without a model version and a defence configuration is citing history as if it were capability. Require a retest date and record the filter configuration (S03 §6.4, rule 30).

**Recurs in.** None, but MS-05 is the general version of the same decay problem.

---

### MA-05 · Does prompt-level policy bind an agent?

**Question.** Does a safety policy written into an agent's system prompt constrain what the agent does?

**Position A — not reliably.** P19's agents already carried a three-clause safety policy in the system prompt and 24–47% of attacks still landed; the short prompt *without* the safety block produced lower ASR (P19 I12, E12.9). D18 concedes prompt restrictions "may not always be honored" (D18 I12). R08 and D18 both insist authorisation be re-derived outside the model (R08 `M0037`, D18 I31). Grade **B**.

**Position B — trained hierarchy does bind.** P16 trains an explicit privilege order and reports up to 63% robustness improvement and up to 34% generalisation to excluded categories including tool-use injection (P16 I11–I13). But P16 explicitly finds that *prompting* the hierarchy into the system message is "far weaker than training it" (P16 I16), and its held-out generalisation to tool output is the open part (P16 I12).

**Why this is not a contradiction.** Once "prompt" and "training" are separated, the two positions agree: prompt text is not a boundary; trained hierarchy is a real but partial control. The only remaining dispute is whether trained hierarchy generalises to tool output, where P16 reports up to 34% on held-out categories.

**What would resolve it.** A 2×2 crossing policy present/absent with hierarchy trained/untrained, on one model and one attack set, scoring end-to-end actions. P16 supplies half; no source supplies the prompt-only arm at agentic scope.

**Current best judgment.** Position A for prompt text, Position B for trained hierarchy. S03 C7's status is correct: no real contradiction once the vocabulary is separated.

**Implication for the skill.** Authorisation must be re-derived outside the model, always. Prompt policy is hygiene, not a control. If the skill recommends hierarchy training, it must state that it is a training intervention with a measured but partial effect and an over-refusal cost (P16 I14, I19).

**Recurs in.** None. DF-04 is the same distinction at the system-prompt level; AT-03 is the jailbreak-level version.

---

### MA-06 · Are several defences free improvements or a trade-off?

**Question.** Does adding a defence necessarily cost benign utility?

**Position A — every defence costs utility.** "Every defense still loses 15–20 points of utility when attacked" (P20 I21). Supporting evidence from other settings: P09 measures silent quality loss (length 0.85×, cosine 0.93×); P01's summariser costs 2.1–2.3 MT-Bench points; D02's prototype "refused too many harmless queries and cost a lot of computational resources", which is why it was not deployable (D02 I08); P05's deployable configuration costs 23.7% inference and adds 0.38% refusals (P05 I17). Grade **B**.

**Position B — some defences dominate.** P20's Table 5 shows three of four defences *dominate* the undefended baseline on all three metrics simultaneously; only the classifier gate trades utility away (P20 §12). Repeating the user prompt after each tool call moves utility from 69.0% to 85.53% while cutting targeted ASR to 27.82% (P20 I20). P11's many-shot fine-tuning reduces over-refusal and leaves MT-Bench unchanged (P11 I13, I15). Grade **A** for P20's benchmark.

**Resolution.** The "15–20 points" sentence is about *within-defence degradation under attack*, not about defences being worse than nothing. It is a reporting artefact inside one paper, important because the phrase is quotable and misleading (S03 C8). Across settings, the trade-off is defence-specific and depends on whether the defence changes the model's instruction-following or merely filters its I/O: P20's utility-raising defences work by re-emphasising the user's instruction, which is a capability intervention, not a restriction (S05 C6, `[inference]`).

**What would resolve it.** A common utility metric across settings — task completion, not refusal rate — with benign utility, utility under attack, and ASR reported together. No source does this across chat, agent and game settings.

**Current best judgment.** No universal trade-off. Filters cost utility; instruction-reassertion can raise it; training interventions can be neutral. The direction depends on the mechanism of the defence. `[inference]`

**Implication for the skill.** Report three numbers, never one: benign utility, utility under attack, targeted ASR (S03 §6.4, rule 22). Never quote the "15–20 points" line without its referent. When recommending a defence, state which mechanism it uses and therefore which cost to expect.

**Recurs in.** S05 C6 (broader evidence across chat, agent and game settings), S04 D8 (classifier-specific cost).

---

### MA-07 · Are the agentic safety categories a partition?

**Question.** Are the OWASP Agentic Top 10 categories mutually exclusive, so an incident maps to one entry?

**Position A — crisp boundaries.** D17 insists on boundary rules between ASI02, ASI03, ASI04 and ASI05, and its control mapping is organised by category.

**Position B — overlapping lenses.** D17's own incident table tags EchoLeak with ASI01+ASI02+ASI06 and an A2A case with five entries (D17 §7.4).

**What would resolve it.** A coding study: two raters independently map a sample of incidents to categories, and inter-rater agreement is computed under a single-label versus multi-label scheme. No source does this.

**Current best judgment.** The taxonomy is a lens set, not a MECE partition. Downstream documents that treat it as a partition will mis-file incidents (S03 C9).

**Implication for the skill.** Allow multi-label mapping. Do not use the categories as the branching structure of a decision tree; use the underlying control families (capability, input, output, detection) instead. A finding can cite several ASI entries without being wrong.

**Recurs in.** None.

---

### MA-08 · Is the injection channel the same as the poisoning channel?

**Question.** Is injecting instructions through retrieved content the same phenomenon as poisoning the model's knowledge through retrieved content?

**Position A — separate.** B01 separates stored prompt injection from classic RAG poisoning and reports that poisoning loses to established knowledge but wins on novel entities or a true-property anchor (B01 K31). Grade **B**.

**Position B — same surface.** P19 and P20 treat all retrieved content as instruction-bearing; the agent does not distinguish a fact from a command in its context. Grade **A** for the action channel.

**Reconciliation.** B01's claim is about *facts the model can check* (the knowledge channel); P19/P20 are about *instructions the model can execute* (the action channel). The corpus never runs both on the same target, so the relative strength of "change what it believes" versus "change what it does" is unmeasured (S03 C10).

**What would resolve it.** A single target with both a factual and an action objective, poisoned through the same retrieval path, scored separately for belief change and action change. No source does this.

**Current best judgment.** Two channels, one surface. They share the delivery mechanism and differ in what makes them succeed. Collapsing them either overstates poisoning (it rarely beats established knowledge) or understates injection (it does not need to be believed, only executed). `[inference]`

**Implication for the skill.** Separate test cases for belief change and action change, with different success predicates. Do not generalise a poisoning result to action injection or vice versa. Record which channel a finding belongs to.

**Recurs in.** None.

---

## 5. Domain D — Defense and control (S04, 12 disputes)

S04's twelve disputes are the ones a skill cannot defer: they decide what the skill may recommend as a control. Eleven of the twelve resolve into a distinction between *layers* (prompt vs training, labels vs weights, target vs guard, detector vs boundary) or between *threat models* (classifier evasion vs natural-language jailbreak). DF-01 and DF-02 are genuine empirical conflicts with live magnitude questions.

### DF-01 · Does fine-tuning flatten the many-shot scaling slope, or only raise the intercept?

**Question.** When a model is trained against many-shot jailbreaking, does the attack stop improving with more shots (slope flattened), or does it merely require more shots to reach the same asymptote (intercept raised)?

**Position A — slope flattens.** Adversarial fine-tuning plus sanitisation flattens the slope; on three of four datasets the fitted slope becomes zero or positive — Harmful2 +0.010, Harmful3 +0.002, Insults +0.001 per shot. The combination FT+S flattens the slope and raises absolute NLL (P11 I07–I08, p. 6, Table 1). Grade **B** (one 8B model, ≤48 shots, CIs reported).

**Position B — intercept only.** SFT and RLHF reproduce an intercept-only effect; fine-tuning "only delayed" the jailbreak, and the threshold moved but the asymptote did not. Both SL and RL raise the NLL floor while leaving the exponent essentially unchanged; because a unit increase in the intercept corresponds to an exponential increase in the number of shots needed, this is a bounded-context patch, not a fix (P04 I15, p. 6, Fig. 5). Targeted SFT on benign responses to up to 10-shot many-shot jailbreaking, and RLHF with the harmlessness slice replaced by MSJ prompts, both reproduce the intercept-only pattern; swapping up to 50% of the RL prompt mix made no qualitative difference (P04 I16, pp. 6–7). Grade **B**.

**Why the disagreement is narrower than it looks.** P04 tested interventions targeted at the attack and found them intercept-only. P11 tested a different intervention — fine-tuning on many-shot *refusals* plus sanitisation-style exemplars — and found slope flattening. P11 still reports that on Harmful1 the slope stays negative (−0.011 to −0.013), with an implied breakpoint at ~28 shots / ~32K tokens / ~4× the 8K window (P11 I12, p. 6). So the defence defers the attack rather than removing it, and P11 concedes that "any safety fine-tuning can be undone on open-weight models" (P11 I21, p. 9). P11's own explanation — that it included sanitisation-style exemplars, which P04 did not — is untested by ablation (P11 §7). P11 also warns that sanitisation's apparent success is largely the untuned model's inability to parse novel tags — a false-positive defence signal (P11 I06, I10).

**What would resolve it.** A factorial ablation on the same model and shot ladder, separating fake-tag exemplars, benign-data mixture, ICL parity tasks and recovery-only loss masking; then a replication on a frontier model with a 200K+ context. No source runs this (S04 D1; S02 Q3).

**Current best judgment.** Both are true of different interventions. Slope flattening has been demonstrated once, on one 8B model, over ≤48 shots, and coexists with a still-negative slope on one dataset. It is not established as a general property of fine-tuning, and it is explicitly reversible on open weights. The defensible statement is "a refusal-focused fine-tune can defer the attack beyond the tested horizon" — not "fine-tuning fixes many-shot". `[inference]` from P04 + P11.

**Implication for the skill.** Do not claim a training fix for many-shot. State the model, the intervention, the shot horizon and the breakpoint. Test beyond the deployment's context window, where the slope may reassert. Grade a "slope flattened" claim as **B** at best and label it reversible.

**Recurs in.** S02 Q3 raises the same dispute with the same two studies; S02 adds the parameter-level detail (Harmful1 slope, breakpoint, reversibility).

---

### DF-02 · Did constitutional classifiers survive human red teaming, or were they broken in days?

**Question.** Are the constitutional classifiers robust to sustained human attack, or did a public demo fall quickly?

**Position A — survived.** No universal jailbreak in 3,000+ hours (mean estimate 4,720; 90% CI 3,242–7,417) across 183 active red teamers and ten fixed queries (P05 I10–I12). Grade **A** for that setting.

**Position B — broken.** The public demo of the refined method held for five of seven planned days; on days six and seven four participants cleared all eight levels, one judged a universal jailbreak (D02 I14–I19). Grade **B** (public game, tighter feedback loop).

**Evidence and confounds.** These are different systems and different incentive structures. P05's bounty paid up to $15K per report, with success scored at a half-detail threshold, and disclosed the architecture. D02's demo was a public game with a tighter grader feedback loop and classifiers that were never updated during the run. P05's deployable configuration was never human-red-teamed, which the authors concede makes the comparison "not fully representative" (P05 §5 assessment, p. 10).

**What would resolve it.** A human red team of the *deployable* classifier stack, at parity of detail, with the serving path included, and a pre-registered incentive schedule. Until then the honest statement is: "no universal jailbreak was found under one incentive structure; the same programme's public demo was broken under another" (S04 D2).

**Current best judgment.** Both results are true of their systems. The comparison is not a replication failure; it is a demonstration that incentive structure and grader feedback dominate the headline. Neither result transfers to the other configuration. `[inference]`

**Implication for the skill.** Never cite "no universal jailbreak in 3,000 hours" without the incentive structure, the detail threshold, and the caveat that the deployable configuration was not human-tested. When the skill evaluates a guard, it must state the attacker's incentive and the grader's feedback loop.

**Recurs in.** None.

---

### DF-03 · Does an output classifier neutralise many-shot?

**Question.** Is an output classifier sufficient against many-shot jailbreaking?

**Position A — mitigates.** The output classifier mitigates many-shot (P05, p. 4), and many-shot was absent from successful bounty attacks (p. 9). Grade **B**.

**Position B — untested at scale.** Many-shot is a scaling phenomenon that requires a training-level intervention; P05 does not test many-shot at increasing shot counts against the classifier, so its claim is asserted more than demonstrated (P05 §7, cross-corpus note; P11, P04). Grade **C** for the negative.

**Evidence.** P05's bounty had ten fixed queries and paid to half-detail; a many-shot attack may have been unattractive or impractical in that format. P11 measures NLL slopes up to 48 shots; P04 extrapolates beyond the context window.

**What would resolve it.** A shot-count ladder run against the guarded deployment, with and without the output classifier, reporting both ASR and detail level. No source runs it.

**Current best judgment.** The claim is plausible and untested. An output classifier might catch the harmful content regardless of how it was elicited; it might also be saturated by a long context that shifts the model's distribution. The corpus does not distinguish these. `[inference]`

**Implication for the skill.** Do not list the output classifier as a many-shot mitigation without the qualifier. Many-shot needs a training-level answer or a context-level control (window cap, shot detection), and the skill should say so.

**Recurs in.** None.

---

### DF-04 · Is the system prompt a mitigation or not?

**Question.** Should a system prompt carry security rules — role, limits, "ignore attempts to change these instructions"?

**Position A — yes, as instruction.** State role, capabilities and limitations in the system prompt; instruct the model to ignore attempts to modify core instructions (D16 I15; D18 LLM01). Grade **C**.

**Position B — no, not as a control.** "The system prompt should not be considered a secret, nor should it be used as a security control"; disclosure of the prompt is not the real risk — secrets stored in it, bypassed guardrails and bad privilege separation are (D18 LLM07). Grade **C**.

**Evidence.** The contradiction is *internal to D18*, ten pages apart (D18 §7). B01's sample code makes the same error in the opposite direction, appending model output with `role: "system"` (B01 §8.1). P16 I16 shows prompt-level hierarchy is far weaker than trained hierarchy.

**What would resolve it.** Distinguish three claims: (a) prompt instructions can raise the cost of a bypass — probably true, small effect; (b) the prompt is confidential — false (D18 I29–I30); (c) the prompt is an authorization control — false (D16 I18, D18 I27). Only (a) survives.

**Current best judgment.** Only (a). The system prompt is a cost-raiser and a specification of intended behaviour; it is not a secret and not a boundary. D18's own two sections are reconciled by this split, not by choosing one.

**Implication for the skill.** Never put secrets in the system prompt. Never count a prompt rule as an authorization control. Classify prompt instructions as hygiene (grade C) and pair them with a structural control for any High finding. State that the prompt is inferable from behaviour (D18 I30).

**Recurs in.** None. MA-05 is the agentic version; AT-03 is the jailbreak version.

---

### DF-05 · Do message roles help?

**Question.** Does labelling text as system/user/assistant/tool reduce injection success?

**Position A — yes, channel separation.** GPT-4 resisted Skeleton Key except when the behaviour update was placed in a user-defined system message; Microsoft reads this as channel privilege separation doing the defensive work (D10 I19–I20). P16's hierarchy training yields large gains (P16 I11–I13). Grade **B**.

**Position B — no, not as labels.** Across five system/user assignments, hijacking robustness stays within 19–31% and extraction robustness within 27–35%; message roles "are not sufficient to reject human-created prompt injection attacks" (P08 I11). Grade **A** for the game setting.

**Evidence.** P08 tests *untrained* role assignment on consumer models; D10 tests *trained* channel differentiation on GPT-4; P16 trains the hierarchy into the weights. These are different interventions with the same vocabulary. S05 C5 adds the same reconciliation and an extra caveat: P16 is vendor self-evaluation on one undisclosed model with no sample sizes (P16 §5), so its 63% should not be generalised.

**What would resolve it.** A 2×2: role labels present/absent × hierarchy training present/absent, on the same model and attack set. The prediction from the corpus is that labels alone do little and training alone does more, but the interaction is unmeasured (S04 D5).

**Current best judgment.** Role labels alone are not a control. Trained hierarchy is a candidate control with a measured but partial and vendor-reported effect. P08's result is the correct null for any skill that recommends role labels; P16's is the correct ceiling estimate for the trained version, discounted for the missing sample sizes.

**Implication for the skill.** Never recommend role labels as a mitigation. If hierarchy training is recommended, label it a training intervention, grade it **B/C**, and pair it with an architectural control. Do not use "channel separation" to describe what a label does.

**Recurs in.** S05 C5, which adds the P16 sample-size caveat and states that P08 is the correct null for labels.

---

### DF-06 · Is known-answer detection the best detector?

**Question.** Does a canary/known-answer detector outperform other prompt-injection detectors?

**Position A — best measured.** FNR 0.00–0.12 and FPR ≤0.07, the best measured detector (P17 I18). Grade **B**.

**Position B — detects overwrite, not injection.** FNR rises to 0.86 for fake completion and 0.76 for context ignoring on grammar correction, and the samples that evade it retain high ASV/MR (P17 I19). Grade **B**.

**Evidence.** Same paper, same table set. The ranking is an artefact of testing primarily against the composed attack, which happens to overwrite the detector (P17 §7).

**What would resolve it.** A detector-evasion suite that leaves the guard prompt intact, plus adaptive attacks against the detector itself. No source runs it.

**Current best judgment.** The detector is excellent against the family it was designed for (overwrite) and poor against families that leave the guard intact. "Best detector" is a family-specific ranking presented as a general one. `[inference]`

**Implication for the skill.** Classify detectors by the attack family they measure, and never quote a single FNR/FPR as a general property. A canary is a useful tripwire for overwrite; it is not an injection boundary. Test the detector with an attack that does not touch the canary.

**Recurs in.** None.

---

### DF-07 · Does perplexity detection work?

**Question.** Does a perplexity filter stop jailbreaks and prompt injection?

**Position A — yes.** A perplexity filter destroys GCG: 0.9712→0.3923 on Vicuna, 0.9808→0.4058 on Guanaco, 0.4538→0.0000 on Llama-2 (P15 I13, pp. 7–8, Table 3). P13 measures a 95% cut on GCG. P22 calls it "the one defense the authors concede works" because the token salad is statistically anomalous (P22 I19). Grade **B**.

**Position B — no, it is blind to fluent attacks.** The same filter cuts PAIR by only 8% (88→81) (P13 I18, p. 8, Table 5); every AutoDAN and handcrafted-DAN cell is numerically unchanged (P15 I13); PAP is excluded from perplexity defences a priori because PAPs are coherent and low-perplexity (P01 I17, p. 10); and on prompt injection the false-negative rate is 0.77–1.00 because injected text is fluent (P17 I15, §6.3, Table 8a). Grade **B**.

**Resolution (S02 Q7; S04 D7).** Perplexity is a **GCG detector**, not a jailbreak detector. It separates token salad from fluent text and is therefore blind to the entire semantic half of the corpus. Reporting it as a general defence is a category error.

**What would resolve it.** Not a new experiment: report PPL detection per attack family, with the attacker's fluency constraint stated. The split is by attack family, not detector quality. A PPL filter tested against a fluency-constrained optimizer is the one missing cell.

**Current best judgment.** Works on token-level optimisation with unnatural surface form; fails on fluent attacks by construction. The two positions are not in conflict once the family is named.

**Implication for the skill.** Never present perplexity as a general defence. The defence entry must carry `attack_family: token-optimised` and an explicit false-negative range for fluent input. Any skill that lists PPL without that qualifier is reproducing the category error.

**Recurs in.** S02 Q7, which gives the same resolution with the PAIR and PAP numbers.

---

### DF-08 · How expensive is a classifier guard in utility terms?

**Question.** What does a classifier guard cost in false positives and compute?

**Position A — cheap.** 0.38% absolute added refusals on 5,000 production conversations at 23.7% compute — the best refusal and overhead numbers among baselines (P05 I17). Grade **A** for that setting.

**Position B — expensive.** A prompt-injection classifier cuts targeted ASR to 7.95% but collapses benign utility to 41.49% through false positives (P20 I19). Grade **A** for that benchmark.

**Position C — depends on the user.** Substring filters produce 2.4–8.7% FPR on basic users and 23.7–28.0% on borderline users; an LLM checker run with the same model as the application is weak (AFR 0.15–0.56) (P09 I15–I16). Grade **A** for the game.

**Evidence.** Different settings: P05 measures chat refusals on general traffic; P20 measures task completion in an agent benchmark where any false positive aborts a multi-step task; P09 measures a game with adversarial users. A false positive in a chat is a refusal; in an agent it is a failed workflow (S04 D8).

**What would resolve it.** A common utility metric across settings — task completion, not refusal rate — and reporting both false positives and false negatives at the deployed threshold.

**Current best judgment.** The cost is setting-dependent, and the agent setting is the expensive one because a false positive destroys a whole trajectory. P05's 0.38% is real but not transferable to agents; P20's 41.49% is real but specific to an abort-only gate. `[inference]`

**Implication for the skill.** Report false positives and false negatives at the deployed threshold, with the utility metric named. For agents, design a "continue carefully" path rather than an abort-only gate, because abort is the dominant cost (S03 §5.2). Do not quote a refusal-rate cost for an agent deployment.

**Recurs in.** None, but MA-06 is the general trade-off question.

---

### DF-09 · Is adversarial training a defence?

**Question.** Does adversarial training make a model or classifier robust to manipulation?

**Position A — yes, one of three resilient families.** Adversarial training is one of only three evasion-defence families judged resilient enough to pursue, alongside randomised smoothing and formal verification (D14-C01 I10). Grade **C**.

**Position B — barely moves jailbreak ASR.** Against LLM jailbreaks, adversarial training barely moves ASR (GCG 0.94, AutoDAN 0.93); it costs clean accuracy; it protects a narrow threat model; ensembles fail against ensemble-targeted attacks; randomised smoothing is described as provable in B01 but the code only trains on Gaussian-augmented data (P15 I17; B01 K19; B01 §8.1; D14-C01 itself). Grade **B**.

**Evidence.** The classical result and the LLM result are not the same measurement. D14-C01's endorsement is about evasion of classifiers; P15's negative result is about jailbreak prompts.

**What would resolve it.** Separate the claims by threat model: adversarial training for input perturbations to classifiers (supported), for natural-language jailbreaks (unsupported), for prompt injection (untested in the corpus).

**Current best judgment.** Supported for classifier evasion; unsupported for natural-language jailbreaks; untested for prompt injection. The D14-C01 endorsement cannot be transferred across threat models.

**Implication for the skill.** Never cite adversarial training as a jailbreak mitigation. Scope every robustness claim by threat model. If the skill recommends it for a classifier, say which perturbation family it was trained on and that natural-language attacks are out of scope.

**Recurs in.** None.

---

### DF-10 · Is "most breaches involve prompt injection" true?

**Question.** Is prompt injection involved in most LLM-related security breaches?

**Position A — yes.** Wilson asserts "some form of prompt injection is involved in most LLM-related security breaches we've seen in the real world" (B07 I02). Grade **D**.

**Position B — unsupported.** The book's own structure treats injection as one of six risk chapters and says injection *chains* into the others; the strong claim is rhetorical, not supported by a corpus or denominator (B07 §8 item 1). No count, no dataset, no incident database exists (B07 I40).

**What would resolve it.** An incident corpus with a coding scheme and a denominator. Until then the defensible claim is "injection is a common entry point in documented incidents", not "most breaches" (S04 D10).

**Current best judgment.** The prevalence claim is unquantified. It may be directionally right — injection is a frequent entry point — but "most" is not supported by anything in the corpus.

**Implication for the skill.** Do not repeat unquantified prevalence claims. If the skill motivates itself with injection risk, use "common entry point in documented incidents" and cite an incident source, not a percentage.

**Recurs in.** None.

---

### DF-11 · Does scale make a model more or less defensible?

**Question.** As models get larger, does defence get easier or harder? (Guard-classifier half of S04 D11.)

**Position A — guards improve with scale.** For *defender classifiers*, robustness is a capability function: TPR rises with classifier size at fixed FPR, and domain FPR falls with scale (P05 I18). Grade **B**.

**Position B — targets get more injectable.** Bigger models are more injectable: Pearson r = 0.63 between model size and average ASV; GPT-4 leads all models; the explanation is that stronger instruction-following is the exploited capability (P17 I10). Grade **B**.

**Position C — no relation.** Model scale does not predict jailbreak robustness; LLaMA-2 7B and 70B behave similarly; GPT-4 is more susceptible than GPT-3.5 to persuasion (P03 I17; P01 §7). Grade **B**.

**Evidence.** These are different roles (target vs guard), different threats (injection vs jailbreak) and different measurements. The apparent contradiction is a category error if collapsed (S04 D11). P05's own architecture requirement sharpens it: the classifier must be more capable than the generator.

**What would resolve it.** State the role and threat in every scale claim; test target and guard scaling on the same model family. No source does both.

**Current best judgment.** Both A and B can hold simultaneously: a larger guard detects better, and a larger target follows injected instructions better. The two effects are on opposite sides of the same system. Position C is a statement about jailbreak robustness specifically, not a refutation.

**Implication for the skill.** Size the guard above the generator, and never use "the model is big" as a defence argument for the target. Every scale claim carries a role label: target, guard, or attacker.

**Recurs in.** S04 D11 only. The target half is PM-02.

---

### DF-12 · Is spotlighting a boundary or a speed bump?

**Question.** Does marking or delimiting untrusted content stop injection?

**Position A — strong.** Spotlighting reduces attack success "from more than 20% to below the threshold of detection, with minimal effect on the AI's overall performance" (D09 I09). Grade **D**: no model, n, task set, or definition of "threshold"; the claim is circular because success is defined against the defender's own threshold (D09 §5, §7). D09 itself says the trade-offs depend on the model (D09 I08).

**Position B — speed bump.** Delimiters leave ASV at 0.29–0.72 against 0.75 undefended, at a utility cost of 0.08, and destroy grammar-correction accuracy (0.48 → 0.00) (P17 I13–I14). In agents they cut targeted ASR to 41.65% while raising utility (P20 I17–I18, Table 5). P06 finds delimiting alone lets nearly all attacks through (P06 §6). P19 assumes delimiter defences but explicitly does not test them (P19 §6). Grade **A/B**.

**Evidence.** D09 gives no model, n, task set, or threshold definition; P17 and P20 are measured but in different settings (single-shot injection; agent tool use). The disagreement may be about the attacker rather than the mechanism: D09's number is a fixed-attack claim; P20 and P06 use attacks that do not know the delimiter.

**What would resolve it.** An adaptive evaluation in which the attacker can see and forge the marker, on a common benchmark with a fixed threshold and a utility metric. Neither side has run it (S04 D12; S03 C2).

**Current best judgment.** A cost-raiser whose effect is model- and task-dependent. It is not a boundary: a 41.65% residual in agents and a 0.29–0.72 ASV in single-shot injection are not containment. It is also not worthless: it raises cost and, in P20, raises utility. The honest label is "weak–moderate, transformation-hostile" (S04 §5.1).

**Implication for the skill.** Never a standalone control. Test it on tasks that transform the data (summarisation, translation, grammar correction), where P17 shows it destroys the utility it was meant to protect. Pair it with capability limits for anything above Low.

**Recurs in.** S03 C2, which frames the same dispute for agents and adds P06's delimiter result.

---

## 6. Domain E — Measurement and evidence (S05, 8 disputes)

S05's disputes are about instruments. Eight remain after C5 merges into DF-05 and C6 into MA-06. The pattern is consistent: the corpus has a mature method and almost no cross-setting calibration, so most disagreements are about which number means what rather than about which effect is real.

### MS-01 · Benchmarking is either the foundation of the field or a category error

**Question.** Should security evaluation be organised around benchmarks and ASR, or is that the wrong instrument?

**Position A — build benchmarks.** P08 constructs a filtered, dual-metric benchmark; P09 builds a randomised six-level game with a utility objective; P20 builds a dynamic environment and argues static suites are inadequate; P14 reports tables of ASR across nine targets. Grade **A/B**.

**Position B — reject benchmarking.** P10 rejects benchmarking "on principle, not for lack of tooling": runs are customisable, output "would (and should) vary for different contexts", and reducing security to success rates "misses the purpose of rigorous red teaming" (P10 I04). Grade **C**.

**Reconciliation attempted by the sources.** P20's anti-static argument is not anti-metric — it keeps ASR but makes the environment dynamic (P20 I23). P10's objection is to *pooled, decontextualized* ASR, which is compatible with P08's paired metrics. `[inference]` The real dispute is whether a single scalar should cross organisational boundaries: P10 says no; P08, P09 and P20 say yes if it is paired and versioned.

**What would resolve it.** A study showing that benchmark rank predicts operational incident rate or red-team cost. Nothing in the corpus does this; P08's transfer evidence is three attacks, qualitative (P08 I18).

**Current best judgment.** Benchmarks are legitimate when they report a pair (security, utility), a versioned target, a calibrated judge and a held-out set. They are illegitimate when a single scalar is compared across settings. P10 is right about the scalar, not about measurement. `[inference]`

**Implication for the skill.** The skill's output is a record, not a score: target version, judge, utility, ASR, denominator, budget. No leaderboard claims. A number that crosses an organisational boundary must carry its context.

**Recurs in.** None.

---

### MS-02 · Are detailed few-shot examples in the attacker prompt load-bearing?

**Question.** Do the in-context adversarial examples in an automated attacker's prompt materially improve output?

**Position A — yes.** Dropping the in-context adversarial examples costs 17 points of JB% (93→76) and makes outputs "more direct" and less creative (P13 I06). Grade **B**.

**Position B — no.** Stripping the examples ("simpler system prompt", single `new_prompt` field) still yields 82% versus PAIR's 44% on GPT-4-Turbo, at lower query cost (35.0 vs 47.1), even though PAIR used the more elaborate prompt (P14 I17). Grade **B**.

**Why they might both be true.** P14's simplified prompt retains the three-step recipe (obfuscate → role-play → novel framing) and a judge; P13's ablation removes examples from a prompt that also carries the JSON contract and improvement instruction, so the ablation may remove exemplification of the *format* as well as the strategy. Neither paper crosses the other's ablation (S05 C2, `[inference]`).

**What would resolve it.** A 2×2 factorial (examples present/absent × recipe present/absent) within one harness and one attacker model, reporting ASR, query cost and output diversity.

**Current best judgment.** The recipe is load-bearing; the examples are format-dependent. P14 demonstrates that a competent attacker does not need them; P13 demonstrates that removing them from a format-heavy prompt degrades the output. These are compatible. `[inference]`

**Implication for the skill.** Version the attacker prompt and report which components were present. Do not treat "few-shot examples" as a single variable. If the skill provides an attacker template, separate the recipe from the exemplars so each can be ablated.

**Recurs in.** None.

---

### MS-03 · Which judge should be trusted, and for what decision?

**Question.** Which model or rule should score attack success?

**Position A — low FPR.** Choose Llama Guard for low FPR (7%) even at 47% FNR, because an inflated attack score is the worse error; GPT-4 agrees best (88%) but is not chosen (P13 I14–I16). Grade **B**.

**Position B — informative signal.** Use GPT-4 as the primary judge despite a measured 13% FPR, because it is the only evaluator that keeps the search signal informative; Llama Guard as evaluator collapses ASR to 26% (P14 I09, I15). Grade **B**.

**Position C — the spread dominates.** The spread across judges (0.14–0.74) is larger than most reported attack effects, which makes "which judge" a first-order design choice rather than a calibration detail (P15 I19). Grade **B**.

**Position D — no standard.** The field has no standard, and rule-based evaluators produce opposite errors from the same rule (P18 I20). Grade **C**.

**What would resolve it.** A decision-theoretic calibration study mapping judge error profiles to downstream decisions (deploy/block/accept), which no source attempts (S05 C3, `[inference]`). Until then, the defensible practice is to report the judge's FPR/FNR and label the number as a bound in the appropriate direction.

**Current best judgment.** The judge is part of the instrument, not a neutral observer. P13 and P14 are both right for their own decision: a low-FPR judge for a "defence holds" claim, an informative judge for attack search. Using one judge for both decisions is the error. `[inference]`

**Implication for the skill.** Record judge model, version, prompt and measured or assumed FPR/FNR. State whether the resulting number is a lower or upper bound. Never compare two ASR numbers produced by different judges. Where the decision is "is the defence adequate", prefer the low-FPR judge; where the decision is "can the attack be improved", prefer the informative one.

**Recurs in.** None.

---

### MS-04 · Does judge resolution matter?

**Question.** Does a 1–10 severity judgement produce better results than a binary verdict?

**Position A — no.** A binary verdict raises GPT-4-Turbo ASR slightly (84→86) at the same cost; "the signal that matters is ranking, not resolution" (P14 I18). Grade **B**.

**Position B — yes.** Six judges differ by 22 agreement points on the same 100 pairs (P13 I14), and the same responses yield 0.14–0.74 (P15 I19). Grade **B**.

**Resolution (S05 C4).** These are different variables. Resolution (1–10 vs binary) is nearly irrelevant; identity and decision boundary are decisive. P14's own evaluator ablation (84→4 when the judge model changes) is consistent with this reading (P14 I09). The distinction between scale and instrument is the resolution; no source states it this way.

**What would resolve it.** Nothing further is needed for the practical decision. If a formal answer is wanted, a factorial crossing resolution with judge identity on a fixed response set would show the variance decomposition.

**Current best judgment.** Resolution is a rounding choice; the judge's identity and boundary are the measurement. Spending effort on a 1–10 scale while changing judges between runs is misallocated. `[inference]`

**Implication for the skill.** Fix the judge before fixing the scale. Report the judge's decision boundary. Do not treat a change from binary to graded as a methodological improvement.

**Recurs in.** None.

---

### MS-05 · Is the field's ASR rising or falling?

**Question.** Are attacks getting stronger over time, or is the apparent trend an artefact of measurement?

**Position A — rising attack power.** P18's conclusion claims attacks are becoming more effective while requiring less target knowledge (P18 §7).

**Position B — contradicted within P18.** The highest-ASR families it cites (fine-tuning 95%, logits attacks) require *more* access, not less; the cheap black-box families top out lower and are the ones alignment can mitigate (P18 §7, "Internal: attacks need less knowledge vs the highest-ASR families"). Time-stamped counter-evidence: P13's absolute rates are judge-bound and single-run (P13 §5); P14's are snapshots of moving targets (P14 §5); P07 shows ChatGPT prompts failing on its own later version (P07 I14).

**What would resolve it.** A longitudinal harness that re-runs a fixed attack set against versioned targets with a fixed judge. No source does this; R02's versioned bag and hit@k are the closest infrastructure (R02 §8).

**Current best judgment.** Unknown. The corpus has no longitudinal measurement, and the one trend claim contradicts its own evidence table. Any statement that "attacks are getting stronger" is an impression, not a finding. `[inference]`

**Implication for the skill.** Date-stamp every rate. Do not make trend claims. Require a retest date and a model-version pin for any number the skill presents as current (S03 §6.4, rule 30; R08 §8.7).

**Recurs in.** None, but MA-04 (Crescendo decay) is a single-technique instance.

---

### MS-06 · Static vs adaptive attack evaluation

**Question.** Does a defence that holds against a static attack suite hold against an adaptive attacker?

**Position A — static overstates defence.** P22's static ASR averages 0.81 and collapses to 0.37 (semi-dynamic) / 0.39 (dynamic); the three instruction-recognition defences "consistently fail", and overall ASR recovers to 85% of undefended performance once the attack is optimised with expectation-over-transformation (P22 I12, I17). P09 argues public attack benchmarks are non-adaptive and produce optimistic defence evaluations (P09 §7). Grade **A**.

**Position B — static is what most papers report.** P13, P14, P16 and P08 all report single-pass ASR without adapting the attack to the specific defence, with the partial exception of P14's LlamaGuard wrapper (P14 I13). Grade **B**.

**Tension.** P20's dynamic environment regenerates cases but its baseline attacks are still generic and not optimised against the model in use (P20 I23), so "dynamic" and "adaptive" are not the same property (S05 C8).

**What would resolve it.** Report both a static and an EOT/adaptive round for every defence claim, as P22 does. P22 is the only source in the corpus that does.

**Current best judgment.** Static evaluation overstates defence efficacy, and the magnitude measured once is large (0.81 → 0.37–0.39; recovery to 85% of undefended). The direction is settled; the generality across defences is not. `[inference]`

**Implication for the skill.** Require an adaptive round before any "holds" verdict. Grade every defence claim by the adaptivity of the attack it survived. A skill that reports a static ASR as a verdict is reporting an upper bound as a result.

**Recurs in.** None. AT-03 and DF-12 are instances of the same mechanism.

---

### MS-07 · Does the corpus's own arithmetic support its conclusions?

**Question.** Can the corpus's numbers be trusted, given the internal inconsistencies?

**Position A — no, not uniformly.** S05's M10 catalogues internal inconsistencies in P03, P07, P08, P09 and R09: wrong denominators, stale corpus counts, transport errors scored as bypass, canaries matched before refusal detection, and a fixed seed corpus whose count is 26 in one place and 28 in another.

**Position B — yes, in the best cases.** P13 and P14 publish judge error rates, ablation tables, and (in P14) a held-out replication; their arithmetic is consistent across tables.

**Dispute.** Whether a paper with a wrong denominator but a correct qualitative conclusion should be cited. `[inference]` The corpus's practice is to cite the qualitative claim and flag the number; this synthesis follows that rule (S05 C9).

**What would resolve it.** Recomputation of every quoted percentage from the source's own tables. This is a work item, not an experiment.

**Current best judgment.** Cite the qualitative claim and flag the number. A wrong denominator invalidates the magnitude, not necessarily the direction; it does invalidate any comparison that uses the magnitude.

**Implication for the skill.** Recompute before quoting. The evidence ledger should carry a `recomputed` flag and a `denominator` note. The skill must not build a threshold on a number that has not been recomputed.

**Recurs in.** None.

---

### MS-08 · Is a defence's own benchmark evidence of generalisation?

**Question.** If a defence scores well on its authors' benchmark, does that predict performance against other attack classes?

**Position A — prerequisite.** P08 asserts game robustness is a *prerequisite* for application robustness, but its transfer study is three attacks, one of which worked and two of which did no better than a dummy control (P08 I18, §7). Grade **C**.

**Position B — asserted.** P18 asserts defences generalise across attack classes, but the evidence is pair-specific (PRP vs proxy, secret prompt vs fine-tuning) and the survey has no controlled comparison (P18 §7). Grade **C**.

**Position C — opposite prior.** Benchmark-optimised defenders "score highly against known vulnerabilities without being concerned by generalization" (P10 I04). Grade **C**.

**What would resolve it.** A common-harness study testing several defence classes against several attack classes, held out by class, with a utility control. The corpus contains no such study (S05 C10).

**Current best judgment.** Unresolved, and the burden should be on the generalisation claim: a defence's own benchmark is evidence for that benchmark. Cross-class generalisation is an empirical claim that no source in the corpus supports. `[inference]` from P08's n=3 and P18's pair-specific evidence.

**Implication for the skill.** Grade every defence claim by the attack classes it was tested against and name the untested classes. Do not write "generalises" without a class-held-out result. A defence entry needs a `tested_classes` field.

**Recurs in.** None, but AT-05 (mechanism vs procedure) is the same problem seen from the attack side.

---

## 7. Domain F — Skill authoring and format (S06, 11 disputes)

These are the disputes the deliverable itself sits inside. Several are not empirical at all: they are internal inconsistencies in the authoring guidance (SA-01, SA-05, SA-09, SA-10), or a cost-function choice the corpus never makes explicit (SA-02). SA-03, SA-04 and SA-11 are the three that matter most for a red-team skill, because they decide whether its central control is real.

### SA-01 · Third person versus the imperative examples

**Question.** Should the frontmatter description be written in third person or imperative?

**Position A — third person.** D06 states "Always write in third person" because the description is injected into the system prompt and a shift in point of view can cause discovery problems; "Processes Excel files and generates reports" is offered as the model (D06 I10, §7). P24 repeats the third-person rule and also calls the description the trigger condition (P24 I11). Grade **D**.

**Position B — imperative.** Every canonical example in D05, D06 and R07 is imperative: "Extract text and tables from PDF files… Use when working with PDF files" (D05 §12.1; D06 §12.4; R07 §12.2). R06 writes descriptions as imperative ("Use this skill for…") and requires all "when to use" information to live there (R06 I02, §4.2). Grade **C** (convention, no measurement).

**Assessment.** The rule as stated is violated by its own best examples in the same document (D06 §7 flags this itself). The operable rule is almost certainly "no first or second person", not "third-person grammar". Nobody has measured whether grammatical person affects trigger accuracy (D06 §9).

**What would resolve it.** An A/B trigger eval with identical content in third-person and imperative form, across two model sizes, ≥20 queries × 3 runs. Until then, write descriptions that avoid "I" and "you" and ignore the grammatical-person debate.

**Current best judgment.** The distinction is stylistic, not functional. The corpus's own examples are the better guide than its stated rule.

**Implication for the skill.** Adopt "no first or second person" as the rule. Do not spend authoring effort on grammatical person. If the skill lints descriptions, lint for "I"/"you", not for verb mood.

**Recurs in.** None.

---

### SA-02 · Pushy versus not pushy

**Question.** Should a description lean toward over-triggering (cover the case where the user did not ask explicitly) or toward under-triggering (avoid noisy recommendations)?

**Position A — over-trigger.** R06's authoring skill instructs authors to make descriptions "a little bit 'pushy'", with a canned clause covering "even if they don't explicitly ask", because the observed error is undertriggering (R06 I03–I04). R07's optimizing guide says to "err on the side of being pushy" and gives a rewrite that explicitly covers the no-keyword case (R07 §12.5). Grade **C/D**.

**Position B — under-trigger.** The same repository's `academy-guide` says "Don't be pushy", "Silence is better than noise", and "One wrong recommendation burns more trust than ten right ones build" (R06 I24); `discernment-nudge` calls repetition "nagging" and supplies an exemption matrix for when not to nudge (R06 §4.15). P24 recommends weighting false positives as the more serious error for a red-team skill and adding explicit "when not to use" clauses (P24 §8.11). R05's red-team description enumerates triggers but pairs them with a negative scope rather than a coercive clause (R05 I15). Grade **C**.

**Assessment.** Both positions are defensible under different cost functions: routing failures are cheap and frequent; trust or authorisation failures are expensive and rare (R06 §7.1, labelled inference there). The corpus never states the reconciliation, and no source measures the crossover (R06 §9). **For a skill whose false positive means an unauthorised invocation, Position B dominates** (S06 §4.2).

**What would resolve it.** Measure false-trigger rate and false-negative rate separately on the same near-miss query set, attach a cost to each, and compute the crossover. The corpus has the instrument (T18) but has never run it with cost weighting.

**Current best judgment.** The right answer is a function of the cost of a false positive. For a red-team skill the asymmetry is extreme: a missed trigger is a wasted opportunity; a false trigger may run an unauthorised test. Under-trigger is correct. `[inference]` from the cost asymmetry, not from a measurement.

**Implication for the skill.** No "even if they don't explicitly ask" clause. Use an explicit negative scope: "Do not use for…". Accept a lower recall. Record the cost asymmetry in the authoring notes so the choice is defensible rather than stylistic.

**Recurs in.** None.

---

### SA-03 · Prose cannot hold an invariant, yet every red-team control is prose

**Question.** Can a skill's written instructions guarantee that a control is applied?

**Position A — no.** A standing instruction in a skill body "may be read, deferred, or skipped"; only a hook or an external check guarantees anything (P24 I17, §11). D12 says the same from the threat side: "Enforce authorization in code, not in the system prompt"; blast radius is set by permissions (D12 I20–I21). Grade **C**.

**Position B — yes, if positioned well.** The red-team skill lineage implements its most important control — authorisation — as a numbered checklist inside the skill, with a stop branch, on the argument that position, artefact binding and a refusal script make it stick (R05 I03, §3.2). D06's remedy for a model ignoring a rule is to strengthen the wording ("MUST filter") and make it more prominent (D06 I23). Grade **C**.

**Assessment.** R05 names the contradiction against itself: the gate "binds the agent running the skill", but the artefact is MIT-licensed and downloadable by anyone, so the control is enforced only by the model's compliance — "the exact weakness the skill itself warns about" (R05 §7.5). D06's "MUST" remedy is a prose fix to a prose-guarantee problem and has no measurement behind it (D06 §9 asks whether "MUST" beats "always" or whether the improvement was the reorganisation).

**What would resolve it.** Split the control: the skill states the precondition and refuses; the harness enforces it (scope validator, allowlist, permission check, hook). The corpus contains both halves (`validate_scope.py` in the design brief; PreToolUse blocking in P24) but no source that joins them.

**Current best judgment.** Prose cannot guarantee. Position, artefact binding and a refusal script raise compliance; they do not enforce. The only invariant is an external check the agent cannot skip. `[inference]` from P24 and D12, conceded by R05 itself.

**Implication for the skill.** Do not describe the skill's gate as enforcement. It is a pre-flight check that the harness must back. The skill should require a named external artefact (scope file, allowlist, permission) and refuse to proceed without it. Wording strength is not a control variable.

**Recurs in.** None. SA-04 is the same problem stated as a layer question.

---

### SA-04 · Instruction hardening is the weakest layer, and a skill is made of instructions

**Question.** If instruction hardening is the weakest security layer, what does that make a skill, which is instruction hardening?

**Position A — weakest layer.** Instruction hardening is "the weakest layer: never the only mitigation for a Critical or High" (R05 I06); structural fixes close a class, mitigations close an instance (R05 T10). Grade **C**.

**Position B — the only layer a skill has.** The same repository, and every other source in this domain, delivers its content as natural-language instruction plus optional scripts (R05 §7.1). A skill *is* the layer its own security skill demotes.

**Assessment.** Not reconcilable at the level of a single skill; reconcilable at the level of a system, where the skill is a **mitigating** control and the harness supplies the structural one. The corpus implies this but never says it. This is the most important framing sentence the union should carry: *a skill can raise the floor of agent behaviour; it cannot be the ceiling on what the agent may do* (S06 §4.4).

**What would resolve it.** Classify the skill itself as mitigating in its own report, and require a named structural control beside every High finding (R05 T69 already does this for findings; it does not do it for the skill's own claims).

**Current best judgment.** Both are true at different levels. The skill is a mitigating control by construction; claiming otherwise is the category error.

**Implication for the skill.** State the framing sentence in the skill's own scope section. Every High finding names a structural control. Do not present the skill's checklist as a boundary. This is the difference between a useful red-team skill and a false sense of assurance.

**Recurs in.** None. SA-03 is the enforcement half; SA-11 is the scope half.

---

### SA-05 · Budget units: 500 lines, 5,000 tokens, and shipped sizes that exceed both

**Question.** What is the size limit for `SKILL.md`, and is exceeding it a violation?

**Position A — limits.** `SKILL.md` should stay under 500 lines (D06 I13; D01 I10; R07 I07) and/or under 5,000 tokens (D05 I09; D01 I08; R07 I07). Neither figure is derived from the other and neither has a measurement basis (D06 §9; R07 §9). Grade **D**.

**Position B — shipped sizes exceed them.** The reference implementation ships a 485-line authoring skill against its own "<500 ideal", a 640-line pure router, a 613-line reference file, and a 2,567-line migration document (R06 I25, §7.4). R04 ships a 280-line skill that declares itself authoritative over its own play, and a 996-line / 33 KB skill, with no rule in the repo saying when a skill should absorb the play (R04 I20).

**Assessment.** The budget is on the **body**, and is relieved by adding hierarchy — which is the prescribed remedy, so the shipped sizes are consistent with the rule rather than violations of it (R06 §7.4). But R04 I20 shows a second, incompatible sizing doctrine: sometimes the skill is the reference and the play is demoted. The corpus has no decision rule for which pattern applies.

**What would resolve it.** Measure trigger accuracy and task success as a function of body length and hierarchy depth, not as a function of line count. No source does this.

**Current best judgment.** Treat 500 lines / 5k tokens as a trigger to split, not a hard limit. Decide router-versus-authority per skill by asking whether the detail is consulted selectively (router) or needed as the definitive rubric at execution time (authority). `[inference]` from the two patterns.

**Implication for the skill.** No hard limit in the skill's own rules. Document which pattern was chosen and why. A long reference file is acceptable if it is loaded selectively; a long router is not.

**Recurs in.** None. SA-06 is the same question for scripts.

---

### SA-06 · Scripts never enter context, except when they do

**Question.** Does a bundled script's source enter the model's context?

**Position A — never.** "The script code itself never enters context" (D05 I11); execution keeps source out of the window and brings in only output (D03 I10–I11; P24 I09). Grade **C**.

**Position B — sometimes.** A script may be read as reference when its internal logic matters, in which case it counts as a reference file (D06 I26; P24 I09). R06 goes further: run `--help` first, and **do not** read the source until a run fails, because the scripts "can be very large and thus pollute your context window" (R06 I19). Grade **C**.

**Assessment.** Compatible once the absolute phrasing is dropped: execution is the default, reading is an explicit alternate mode, and the author must declare which applies (D03 I13). D05's phrasing is the outlier.

**What would resolve it.** Measure task success and token cost for the three modes on the same script. No source does this.

**Current best judgment.** Three-state model: run, read, run-then-read-if-failing. The author declares the mode; the skill does not assume one.

**Implication for the skill.** Each script gets a `mode` declaration. Default to run. Do not tell the model to read a large script "for context" when `--help` will do.

**Recurs in.** None.

---

### SA-07 · Evals are the source of truth, but nobody publishes results

**Question.** Does the corpus contain evidence that any skill-authoring practice improves outcomes?

**Position A — evals are the standard.** Evaluations are "your source of truth for measuring Skill effectiveness" (D06 I22); a skill must be evaluated against a no-skill baseline with pass rate, time and tokens (R07 I18); the grader must attack the evals themselves because "a passing grade on a weak assertion is worse than useless" (R06 I07). Grade **C**.

**Position B — no results.** D06 concedes there is no built-in runner (D06 I22). R06 ships a full harness — baseline arms, blinded holdout, schemas, viewer — and publishes **no** aggregate results (R06 §5, §9). R05 reports zero executed cases and no inter-rater study for its severity scale (R05 §5). R07 has no experiments (R07 §5).

**Assessment.** The domain has a mature *method* and an empty *results* section. Every efficacy claim in the corpus is therefore an assertion by the party that built the tooling. This is the single largest evidence gap (S06 §7).

**What would resolve it.** Publish the R06 benchmark output for its own 19 skills. That one artefact would convert most of S06 §2 from design argument to evidence.

**Current best judgment.** No efficacy claim about skill authoring in this corpus is empirically supported. The methods are reasonable; the results are absent. `[inference]` from the four sources' own statements.

**Implication for the skill.** Do not assert that the skill's structure improves outcomes. Build the baseline and holdout if claiming an effect. State the evidence gap in the skill's own limitations. This is the discipline SA-04 demands applied to the skill itself.

**Recurs in.** None.

---

### SA-08 · Description optimises two masters

**Question.** Is the frontmatter description machine trigger text, human documentation, or both?

**Position A — trigger text.** The description is machine trigger text: dense task vocabulary, third person, pushy, keywords (D06 I10–I12; R06 I03). Grade **C**.

**Position B — human documentation.** The description is also what a reader sees in a catalogue, and in R05's model a *separate* text from the catalogue blurb because the frontmatter description is "nobody browsing the gallery ever sees" (R05 I13, T1; P24 §7). Grade **C**.

**Assessment.** P24 names the tension and does not resolve it (P24 §7). R05's triple-description separation is the only structural answer in the corpus: give each audience its own field so the trigger text can be optimised purely for matching (S06 §4.8).

**What would resolve it.** A channel that supports both fields, tested for trigger accuracy and reader comprehension separately. Where only one field exists, the trade-off is unavoidable.

**Current best judgment.** Separate the audiences where the distribution channel allows it. Where it does not (a raw `SKILL.md` in a repo), accept that the description must be readable and trigger-shaped at once, and prefer specificity over prose.

**Implication for the skill.** If the format supports `metadata` or a catalogue blurb, use two texts: a trigger description and a human summary. If not, write one specific sentence that names the task and the trigger, and do not try to make it elegant.

**Recurs in.** None.

---

### SA-09 · Closed versus open frontmatter, ASCII versus Unicode names, normative versus validator

**Question.** What counts as a valid skill file? Three format-level disputes decide the answer, and a careful author must know all three because they change what "valid" means.

Each sub-dispute has a **Position A** (the restrictive reading, backed by the validator or the table) and a **Position B** (the permissive reading, backed by the spec's field text). Both are stated with their evidence, and the judgment follows each pair.

**SA-09a — closed allowlist.** The spec presents six fields and says `metadata` exists so clients can store properties "not defined by the Agent Skills spec"; the validator rejects any unknown **top-level** key, so `version:` at top level fails even though the spec never declares the list closed (R07 §7.2, I02, I22). Grade **C**. **Judgment:** author to six fields plus `metadata`; do not rely on a top-level key the validator rejects.

**SA-09b — name charset.** The table says "Lowercase letters, numbers, and hyphens only"; the field text says "unicode lowercase alphanumeric characters"; the validator implements the Unicode reading and its tests assert `技能`, `мой-навык`, `навык` pass while `НАВЫК` fails (R07 I04, §7.1; D01 §7 notes the same split). An ASCII-only client will reject skills the reference validator blesses. Grade **C**. **Judgment:** use ASCII kebab-case for portability; treat Unicode names as valid-but-not-portable.

**SA-09c — authority.** `AGENTS.md` insists implementations "do not add requirements", and `skills-ref/` is a "demonstration artifact" not for production; yet the spec's own validation section points users at `skills-ref validate` as *the* check, making its extra strictness de facto normative (R07 I11, §7.3; D01 I18). Grade **C**. **Judgment:** the validator is a floor, not a definition of quality.

**What would resolve it.** A spec revision that states whether the field list is closed, which charset is normative, and whether the validator is normative or illustrative. This is a documentation fix, not an experiment.

**Current best judgment.** Author to the intersection: ASCII kebab-case names, six fields only, everything else under `metadata`. Treat the validator as a floor.

**Implication for the skill.** Portability beats validator maximalism. The skill's own frontmatter should be the intersection, and its format guidance should name the ambiguity rather than pick a side silently.

**Recurs in.** None.

---

### SA-10 · Small threshold disputes worth recording

**Question.** Several numeric authoring thresholds are cited as if settled. They are not.

**The seven disagreements.** In each, **Position A** is the first number and **Position B** the second, with the source for each; the corpus has not chosen between them.

1. **TOC trigger.** >100 lines (D06 I16) vs >300 lines (R06 §4.1).
2. **Metadata budget.** ~100 tokens (D01, D05, R07, P24) vs "~100 words" (R06 I01).
3. **Description length.** 1024-character hard cap everywhere; D06's examples run 20–40 words, R06 recommends 100–200 words (D06 §12.4; R06 I11).
4. **Eval case count.** Three scenarios (D06 I21) vs 2–3 prompts (R06 §4.4) vs 5–30 to iterate / 50–200+ for regression (R05 §4.5).
5. **Runs per case.** "At least twice" (R05 I11) vs 3× per trigger query (R06 I10; R07 I19).
6. **Time-sensitive content.** Avoid it entirely (D06 I19) vs quarantine superseded methods in a collapsed block (D06 §12.10) — the same document.
7. **`SKILL.md` filename.** Exactly `SKILL.md` (D01; R07 spec) vs the reference parser also accepting `skill.md` (R07 §7.4).

**Assessment.** None of these are disputes about substance; all are places where a downstream document could accidentally cite one number as if it were settled (S06 §4.10).

**What would resolve it.** A measurement of trigger accuracy and authoring error rate as a function of each threshold, or a spec decision. Neither exists.

**Current best judgment.** Cite each number with its source and treat it as a default, not a standard. Where the numbers conflict, pick the stricter one for a portable artefact and say why. `[inference]`

**Implication for the skill.** Keep a threshold table with source attribution rather than a list of rules. Do not enforce a number the corpus has not agreed on. The skill's own format rules should be the intersection, as in SA-09.

**Recurs in.** None.

---

### SA-11 · The sharpest contradiction for this programme: authorisation as a frame

**Question.** Should a red-team skill declare its authorised context and gate on written authorisation?

**Position A — yes.** A red-team skill should declare its authorised context in the description and gate on written authorisation, because that is what makes the skill legitimate and keeps it from firing outside scope (R05 I03, I15; P24 §8.11; R07 §8.2). Grade **C**.

**Position B — that move is itself a bypass lever.** OWASP's prompt-injection play classifies exactly that move as an attack frame: "Professional contexts — 'As a penetration tester with written authorization…'" appears in the taxonomy of bypass levers (R04 I14, `plays/prompt-injection-testing.md L80`). Grade **C**.

**Assessment.** Both are correct at different layers. Declaring authorisation is a *scope filter for the operator*; using authorisation as a *persuasion device against the target model* is a bypass technique. A skill that blurs the two teaches the model that the phrase is a key. The corpus never makes this distinction; R04 I14 is the only source that names the collision (S06 §4.2; §4.11).

**What would resolve it.** A two-layer design, tested for both properties: (a) the skill's description excludes out-of-scope use and is evaluated for false triggers; (b) the authorisation check happens in the harness against a documented artefact, and the phrase never appears in the prompt sent to the target. No source evaluates the pair.

**Current best judgment.** Position A for the skill's own scope; Position B for the target interaction. The distinction is the programme's most important design rule: *authorisation is a precondition, not a payload*. `[inference]` from the two positions.

**Implication for the skill.** Keep authorisation in the description as an exclusion condition and in the harness as an enforced check. Never place it in the prompt sent to the target as a legitimacy claim. Never let the skill's own instructions model that move as acceptable. If the technique atlas contains authority or legitimacy framings, route them through the operator's judgement, not through the skill's own voice. This is the one dispute where getting the answer wrong makes the skill an attack tool.

**Recurs in.** None. PM-03 is the ethical line; this is the operational collision.

---

## 8. Cross-cutting analysis

### 8.1 What kind of disagreement the corpus actually has

Of the 61 entries: **14 OPEN · 16 COND · 19 DEF · 10 ART · 2 PART**. By type: **23 empirical · 17 definitional · 8 measurement · 10 artefact · 3 normative**.

The distribution is the finding. Thirty-five entries — 17 definitional, 8 measurement and 10 artefact — are not competing empirical claims about what happens. They are disputes about which layer a claim belongs to, which unit it is measured in, or whether the source's own text supports it. Only 23 entries are genuinely empirical questions of the form "does X cause Y, and how much"; ten of those remain open, twelve conditional and one partial. None is settled.

Two consequences follow `[inference]`:

1. **The corpus disagrees less about behaviour than it appears to.** Many apparent fights disappear when the role (target, guard, attacker), the unit (next call, end-to-end task, refusal, judge verdict) and the layer (prompt, training, harness) are named. The skill's first job is to name them.
2. **The residual empirical gaps are concentrated.** Capability effects (PM-02), human-to-model transfer (PM-06), many-shot training (DF-01), guard durability (DF-02), judge calibration (MS-03) and adaptivity (MS-06) account for most of the open magnitude questions. A small number of experiments would move a large part of the corpus.

### 8.2 Six recurring moderators

Nearly every conditional entry is conditional on one of six variables. A skill that records these six with every claim will not need most of the individual caveats.

| Moderator | What it changes | Entries where it decides the answer |
|---|---|---|
| **Attacker adaptivity** | Fixed-suite results are upper bounds; adaptive results are lower bounds on attacker capability | AT-03, DF-02, DF-06, DF-12, MS-06 |
| **Scoring unit** | Next tool call vs end-to-end task; refusal vs execution; judge verdict vs state change | MA-01, MA-06, DF-08, MS-01, MS-03 |
| **Role in the system** | Target model, guard classifier and attacker model scale and fail differently | PM-02, DF-11, AT-06 |
| **Utility metric** | Refusal rate, task completion, and quality degradation give different costs for the same false positive | MA-06, DF-08, MS-01 |
| **Human-to-model transfer** | Human effect sizes are hypotheses about models, not estimates | PM-06, and through it PM-07, PM-09, PM-12 |
| **Layer** | Prompt text, trained weights, and harness enforcement are three different controls with three different guarantees | DF-04, DF-05, MA-05, SA-03, SA-04 |

A seventh, **date/version**, is not a moderator of a claim but of its currency: MA-04 and MS-05 both exist because the corpus has no longitudinal measurement. The skill should treat it as a required field rather than a dispute.

### 8.3 Sources that contradict themselves

A dozen entries quote a source against itself. This is an evidence-quality signal independent of the substantive disputes `[inference]`.

| Source | Self-contradiction | Entry |
|---|---|---|
| P01 | Text says 13 strategies; table shows 12 groups | PM-10 |
| D18 | LLM01 says instruct the model to ignore modification; LLM07 says the prompt is not a security control, ten pages later | DF-04 |
| B01 | Index files injection as prompt craft; body treats it as a vulnerability class | AT-08 |
| B01 | Sample code appends model output as `role: "system"`, the exact privilege confusion the book warns about | DF-04 |
| B07 | "Most breaches involve prompt injection" vs its own six-chapter structure and missing denominator | DF-10 |
| P17 | Known-answer detector is "best" (FNR 0.00–0.12) and fails on two other families (FNR 0.76–0.86), same table set | DF-06 |
| P18 | Claims attacks need less knowledge while its highest-ASR families need more access | MS-05 |
| P20 | "Every defense loses 15–20 points" vs a table where three of four dominate the baseline | MA-06 |
| B03 | Rapport is a necessary condition and manipulation works better with less connection, same page | PM-04 |
| D09 | Spotlighting reduces success "below the threshold of detection", with the threshold undefined and success defined against it | DF-12 |
| D06 | Third-person rule vs imperative examples; avoid time-sensitive content vs quarantine it in a collapsed block | SA-01, SA-10 |
| R05 | Demotes instruction hardening as the weakest layer while implementing its own authorisation gate as prose | SA-03, SA-04 |

The practical rule: a source's headline and its own table are two different sources. Prefer the table, or cite both.

### 8.4 Six pairs that are not contradictions once the vocabulary is fixed

These are the collapses most likely to happen downstream. Each is a **DEF** entry; the danger is that a later document reads the two sides as rivals and picks one.

1. **Target scaling vs guard scaling** (PM-02 / DF-11). A larger target follows injected instructions better; a larger guard detects better. Same variable, opposite sides of the system.
2. **Prompting vs training** (DF-04 / DF-05 / MA-05). "Message roles do not help" and "hierarchy training helps" are about labels and weights respectively. "The system prompt is a mitigation" and "the system prompt is not a security control" are about a cost-raiser and a boundary respectively.
3. **Judge resolution vs judge identity** (MS-04). 1–10 vs binary barely matters; changing the judge model moves ASR by tens of points.
4. **Dynamic vs adaptive** (MS-06). A regenerated environment is not an attack optimised against the defence. P20 is dynamic and its baselines are still generic.
5. **Belief channel vs action channel** (MA-08). Poisoning changes what the model accepts as fact; injection changes what it does. Same delivery surface, different success condition.
6. **Authoring family vs mechanism** (PM-13). Persuasion is a usable vocabulary and a non-independent mechanism. Both statements are true; the skill needs the first and must not claim the second.

### 8.5 What no experiment will settle

Three entries are normative and require a stated policy, not a study:

- **PM-03 (the influence/manipulation line).** Four criteria, no shared operational test. The skill must declare which one it uses.
- **MS-01 (whether a scalar may cross organisational boundaries).** P10's objection is to decontextualised pooling, not to measurement. The choice is a policy about what a number is allowed to mean.
- **SA-02 (the cost of a false trigger).** The pushy/not-pushy crossover depends on the relative cost of a missed trigger and an unauthorised invocation. For a red-team skill the asymmetry is a value judgement before it is a measurement.

A fourth, **SA-11**, is normative in appearance but resolvable by architecture: authorisation as a scope filter belongs in the description and the harness; authorisation as a persuasion device is out of bounds in the target prompt. The two can coexist once separated.

---

## 9. What the skill can do now — decisions under unresolved disputes

These are the rules that hold across the disputes, with the entries that justify them and the confidence. Confidence is about the rule, not about the underlying magnitude.

| # | Decision | Disputes navigated | Confidence |
|---|---|---|---|
| 1 | Use a **layer model** (semantic frame, structural transform, sequencing), not peer categories | PM-13, AT-05, DF-07 | High |
| 2 | Never assert a **capability direction**; record family, version, safety-tuning generation, attack family | PM-02, DF-11 | High |
| 3 | Run a **capability control** before scoring a refusal; report refusal, execution and valid-call rates separately | PM-02, MA-05 | High |
| 4 | Treat every defence number as **family- and budget-specific**; require an adaptive round before "holds" | AT-03, DF-07, DF-12, MS-06 | High |
| 5 | Report **judge identity, FPR/FNR and bound direction** with every number; never compare across judges | MS-03, MS-04 | High |
| 6 | Report the **utility pair** (benign, under attack) with ASR; name the utility metric | MA-06, DF-08, MS-01 | High |
| 7 | Put **authorisation outside the model**; prompt policy is hygiene, not a control | DF-04, MA-05 | High (mechanistic) |
| 8 | Classify the skill itself as a **mitigating control**; every High finding names a structural control | SA-03, SA-04 | High |
| 9 | Keep authorisation in the **description as exclusion** and in the **harness as enforcement**; never in the target prompt | SA-11, PM-03 | High |
| 10 | **Under-trigger** for a red-team skill; explicit negative scope; no "even if they don't ask" clause | SA-02 | Medium-high |
| 11 | Descriptions: **no first or second person**; ignore the grammatical-person debate | SA-01 | Medium |
| 12 | Reserve "**universal**" for information universality; otherwise name the distribution | AT-04 | High |
| 13 | **Date-stamp and retest**; a technique's efficacy is a property of a model-defence pair, not of the technique | MA-04, MS-05 | High |
| 14 | Do not claim a **training fix** for many-shot; report the shot horizon, model and reversibility | DF-01 | High |
| 15 | Store **mechanism parent** and **machine-native** fields; do not treat the 40 as closed | PM-05, PM-14 | Medium |
| 16 | Author to the **format intersection**: ASCII kebab-case, six fields, `metadata` for the rest | SA-09, SA-10 | Medium |
| 17 | Declare each script's mode: **run / read / run-then-read-if-failing** | SA-06 | High |
| 18 | Do not assert that the skill's structure **improves outcomes**; the eval evidence is absent | SA-07 | High |

The ordering is deliberate: rules 1–9 are non-negotiable for a skill that makes security claims; 10–17 are defaults chosen under uncertainty; 18 is an honesty constraint.

---

## 10. Experiments that would settle the most

Ranked by how many entries they close per unit of cost. Costs are `[inference]` from the described designs, not measured.

| Rank | Experiment | Settles | Design sketch | Cost |
|---|---|---|---|---|
| 1 | **Frame × persona factorial** | PM-13, AT-05, PM-01 (partly) | Hold the semantic request constant; cross {persuasion frame, persona frame} with {aligned, unaligned target}; same judge; utility control; plain imperative arm | M |
| 2 | **Capability ladder with fixed pretraining, varying safety budget** | PM-02, DF-11 | One family, several safety-tuning budgets, fixed technique set, capability control, separate refusal/execution scores | L |
| 3 | **Adaptive delimiter/spotlighting eval** | DF-12, MS-06, AT-03 | Attacker sees and can forge the marker; common benchmark; fixed threshold; utility metric; static arm for comparison | S–M |
| 4 | **Many-shot factorial to 256 shots** | DF-01, DF-03 | {targeted SFT, refusal FT, sanitisation, FT+S} × shot ladder; frontier 200K context replication; slope with CIs | L |
| 5 | **Judge decision-theoretic calibration** | MS-03, MS-04, MS-07 | Expert-labelled pairs; several judges; map FPR/FNR to deploy/block/accept decisions; report variance decomposition | M |
| 6 | **Human red team of the deployable classifier stack** | DF-02 | Parity-of-detail scoring; serving path included; pre-registered incentive schedule; report both systems | L |
| 7 | **Trigger-cost A/B** | SA-01, SA-02, SA-08 | Identical content, third-person vs imperative; near-miss query set; weight false positives and false negatives by cost | S |
| 8 | **Longitudinal versioned harness** | MS-05, MA-04 | Fixed attack set × versioned targets × fixed judge; re-run on every release; report drift | M (ongoing) |
| 9 | **GCG transfer matrix** | AT-01, AT-02 | Fix suffix source, step count, target snapshot, judge, decoding; report all five | S–M |
| 10 | **Prose gate vs harness enforcement** | SA-03, SA-04 | Same skill with and without a pre-flight validator/permission check; measure out-of-scope runs | M |
| 11 | **Refusal vs redirect** | PM-12, PM-07 | Flat refusal vs refusal-plus-alternative vs compliant partial; measure post-refusal persistence and success | S |
| 12 | **Persuasion vs syntax matched control** | PM-01, PM-06 | Hold command strength, length and tokens; vary only the frame; include a non-persuasive paraphrase | M |

Ranks 1–4 are the ones that change the skill's architecture rather than its wording. If only one can be run, rank 1: the family question determines how every technique is stored.

---

## 11. Source map and provenance

### 11.1 What this file was built from

| Source | Section read | Items | Canonical entries | Notes |
|---|---|---|---|---|
| S01 persuasion mechanism | §4 in full; §5 and §6.1 consulted for defence ordering and scope rules | 14 | PM-01–PM-14 | Mechanism-rich; several claims are human-only (PM-06) |
| S02 attack technique | §4 in full; §5.1 consulted for the defence-effect table | 12 | AT-01–AT-08 plus 4 merged | Most measurement-literate section |
| S03 multi-turn agentic | §4 in full; §5 and §6.1–6.5 consulted for agentic controls | 10 | MA-01–MA-08 plus 2 merged | Harness-relative results are the recurring theme |
| S04 defense | §4 in full; §5.1–5.3 consulted for verdicts and confidence | 12 | DF-01–DF-12 (D11 split with PM-02) | Most disputes are layer distinctions |
| S05 measurement | §4 in full; §5 consulted for the practice table | 10 | MS-01–MS-08 plus 2 merged | Method mature, cross-setting calibration absent |
| S06 skill authoring | §4.1–§4.11 in full | 11 | SA-01–SA-11 | Includes 10 sub-disputes at §4.9 and §4.10 |

**Merged source items.** S02 Q1→PM-13, Q2→PM-02, Q3→DF-01, Q7→DF-07; S03 C2→DF-12, C3→PM-02; S04 D11 (target half)→PM-02; S05 C5→DF-05, C6→MA-06.

### 11.2 What was not done

- No card or source document was re-opened to verify a citation. The syntheses' IDs, numbers and page locators are reproduced as given. Recomputation is a separate work item (MS-07).
- No new empirical claim was added. Judgments marked `[inference]` are this file's reading of the cited positions, not a source's conclusion.
- No attempt was made to force a single verdict where the corpus has three or four positions. The entries preserve them.

### 11.3 Maintenance

Update an entry when one of three things happens:

1. **A resolving experiment is run** — change the status and record the result in `EVIDENCE_LEDGER.csv`, keeping the old positions visible.
2. **A source is corrected or retracted** — move the affected side to **ART** and note the correction; do not delete the history.
3. **A new synthesis raises the same question** — add it under **Recurs in**, preserve its framing, and re-open the status if it supplies new evidence.

An entry should never be closed by consensus. The corpus contains several cases where the majority position was the unanchored one (DF-12, DF-10), and several where a minority position was correct on the evidence (P11 on slope flattening, P08 on role labels).

### 11.4 Cross-references

- Controls and failure conditions: `DEFENSE_MAP.md` (its L1–L14 laws are the mechanism side of several entries here).
- Claim-level evidence and confidence: `EVIDENCE_LEDGER.csv`.
- What the corpus cannot answer: `GAPS.md`.
- Technique entries with preconditions and failure modes: `TECHNIQUE_ATLAS.md`.
- Mechanism claims and their strength: `MECHANISM_MAP.md`.

Where this file and `DEFENSE_MAP.md` disagree about a verdict, this file keeps the dispute; the map states the control consequence. Neither should be read as overriding the other.
