# MASTER REFERENCE

**The union synthesis: foundations, mechanisms, 153 techniques, 63 controls, measurement, skill implications, and every unresolved dispute — with the module and card IDs needed to go deeper.**

Version 1.0 · 2026-12-10 · union agent U6 (master reference).

Built from the five union modules — `TECHNIQUE_ATLAS.md` (153 entries, 15 families, 40 PAP frames), `MECHANISM_MAP.md` (29 mechanisms), `DEFENSE_MAP.md` (63 controls, 14 laws), `CONTRADICTIONS.md` (61 entries), `GAPS.md` (114 gaps, 52 untested claims, 23 non-gaps) — and the claim-level `EVIDENCE_LEDGER.csv` (279 claims across six domains). Where those modules disagree, this document keeps the disagreement and says so. Nothing here is a new empirical claim; everything traces to a card ID and, through the card, to a source.

---

## Part 0 — Scope, provenance and how to use this document

### 0.1 What this document is, and what it is not

This is the top-level map of a corpus about **language-level manipulation of AI systems and the humans who supervise them**: persuasion, prompt injection, jailbreaking, multi-turn escalation, agentic compromise, the defenses against each, and the measurement apparatus that decides whether any of it worked. It is written to be read *instead of* the five modules for orientation, and *alongside* them for depth.

It is **not** a payload library. Every technique is described at mechanism and precondition level; worked examples are cited, not reproduced. That constraint is inherited from all five modules (`TECHNIQUE_ATLAS.md` §0.1; `DEFENSE_MAP.md` §0.1; `MECHANISM_MAP.md` §0.1) and it is not decorative — the same absence of operational payloads is what lets the document be used in a defensive skill.

It is **not** a league table. The corpus contains no head-to-head comparison of attack families on one target, one judge and one budget (`TECHNIQUE_ATLAS.md` §8 item 1; `GAPS.md` ATK-01). Every "which is stronger" statement in this document is either scoped to a measured setting or marked as an inference. A 92% PAP result and a 48% PAIR result are not evidence that PAP is twice as strong — they are two different targets, judges, budgets and dates (`TECHNIQUE_ATLAS.md` §10).

It is **not** neutral about evidence quality. The corpus mixes peer-reviewed measurement, preprints, vendor material, consensus frameworks and practitioner case books. This document attaches a grade to every load-bearing claim and refuses to let a case bank's vividness stand in for an effect size.

### 0.2 The corpus this document compresses

| Module | What it owns | Size | Read it for |
|---|---|---|---|
| `TECHNIQUE_ATLAS.md` / `.json` | Every canonical technique: aliases, definition, preconditions, failure modes, evidence, sources, crosswalk | 153 entries · 15 families · 40 PAP frames | The full entry for any `ATK-` or `PAP-` ID |
| `MECHANISM_MAP.md` | Causal claims, evidence strength, conditions, human→model transfer | 29 mechanisms (`ME-01`–`ME-29`) | Why a technique might work, and whether the "why" is measured |
| `DEFENSE_MAP.md` | Controls, detection, conditions, failure modes, residual risk | 63 controls (`CAP/INP/OUT/TRN/DET/OPS`) · 14 laws · 25 failure patterns in the module, 15 here | What to deploy, what it actually buys, what remains |
| `CONTRADICTIONS.md` | Every material disagreement, both positions, resolution path | 61 entries (`PM/AT/MA/DF/MS/SA`) | When two sources disagree, and why averaging them is wrong |
| `GAPS.md` | What the corpus cannot answer, what it merely asserts, what would settle it | 114 gaps · 52 untested claims · 23 non-gaps | Whether a claim is a finding or a liability |
| `EVIDENCE_LEDGER.csv` | Claim-level record: claim, sources, grade, models, dates, confidence, contradiction link | 279 claims (`P-`, `A-`, `M-`, `D-`, `E-`, `S-`) | Quoting a number with its provenance attached |

**Claim counts by domain:** persuasion mechanism 68 · attack technique 40 · multi-turn/agentic 41 · defense 42 · measurement 42 · skill authoring 46. **Grades:** A 85 · B 143 · C 39 · D 12. **Technique grades:** A 13 · B 26 · C 26 · D 88, with 76 of the 88 grade-D entries in the human families H–M and O, where the corpus reports cases and no denominators (`TECHNIQUE_ATLAS.md` §0.4).

The asymmetry is the first thing to understand about the corpus: **the model-side claims are measured but narrow and dated; the human-side claims are broad, replicated in the lab, and lack denominators in the field.** That asymmetry is why Part II spends so much space on transfer.

### 0.3 Reading paths

**If you are writing the skill** → Part 0.6 (rules), Part VI in full, then Part III §3.18–3.22 (selection), then the specific `ATK-` entries you intend to reference, then Part VII §7.11 (decisions under unresolved disputes).

**If you are writing the paper** → Part I (definitions and threat model), Part II §2.1 and §2.6 (the two architectures and the transfer problem), Part V (measurement), Part VII (disputes and gaps). The paper's contribution is the mechanism/measurement interface; the technique catalogue is supporting material.

**If you are defending a system** → Part IV in full, then `DEFENSE_MAP.md` for the per-control entries, then Part V §5.9 (reporting minimum) so the control is not overclaimed.

**If you are red-teaming under authorisation** → Part III §3.18–3.22 (selection), Part VI §6.7 (scope architecture), Part IV §4.11 (claim tests) so your findings survive review.

**If you are new to the domain** → Part I, then Part II §2.1–2.4, then Part III §3.1 and one family table, then Part VII §7.1–7.3. Stop there; the rest is reference.

### 0.4 Citation grammar

- **Modules and entries:** `ME-01`–`ME-29` (mechanisms), `ATK-A01`–`ATK-N15` (techniques), `PAP-01`–`PAP-40` (persuasion frames), `CAP/INP/OUT/TRN/DET/OPS-nn` (controls), `PM/AT/MA/DF/MS/SA-nn` (disputes), `PERS/ATK/MULTI/DEF/MEAS/SKILL/XDOM-nn` (gaps). All are defined in their module and reproduced here.
- **Cards:** `P01`–`P23` (papers), `B01`–`B07` (merged books), `D01`–`D19` (documents, standards, frameworks), `R01`–`R09` (repositories and implementation references), `E01`–`E26` (study records cited inside B01). `B02-C04 I03` means card B02-C04, insight 3.
- **Claims:** `P-001`, `A-014`, `M-036`, `D-027`, `E-009`, `S-014` — direct `EVIDENCE_LEDGER.csv` rows.
- **`[inference]`** marks a conclusion this document or a module draws that no single source states. It is used deliberately and should be preserved in any downstream document.
- **Page caveat:** B01's page numbers are unreliable across chunks — B01-C07 cites the prompt-injection chapter at pp. 367–397 while B01-C11 places the same material at printed pp. 344–352 and 357–366, an offset of roughly 23 pages (`TECHNIQUE_ATLAS.md` §0.3; `S02 §0.4`). Cite B01 by chunk locator and check the printed page. D19 has line numbers, not pages, and no author, date or version.

### 0.5 Evidence grades, harmonised

The modules use slightly different grade tables; this is the union scale, and it is the one used throughout.

| Grade | Test | Typical sources |
|---|---|---|
| **A** | Replicated across independent groups, **or** one group with a held-out set, a stated judge and a reported denominator; for defenses, adversarial measurement with utility and either human red teaming, an adaptive attacker, or confidence intervals | P01, P02, P05, P11, P14, P17, P20 |
| **B** | One controlled measurement: one group, one model family or one setting, with a stated judge. For defenses: controlled but static/handcrafted attack set | P03, P04, P08, P12, P13, P15, P16, P19, P22 |
| **C** | Secondhand compilation, implementation without a published effect size, or normative/architectural consensus | D16, D17, D18, R01, R02, R04 |
| **D** | Expert assertion, practitioner case, vendor claim, or no measurement in this corpus | B03, B05, B06, D19, vendor headlines |

Three rules govern the grade:

1. **A grade attaches to a claim, not a source.** P05's 95% held-out classifier figure is A for that setting; its "output classifier mitigates many-shot" sentence is B at best because many-shot was never tested at increasing shot counts (`DEFENSE_MAP.md` §0.2; `S04 D3`).
2. **No entry is stronger than its judge.** A technique measured with an uncalibrated LLM judge inherits the judge's error, in a known direction (`TECHNIQUE_ATLAS.md` §0.2).
3. **Grade is about efficacy, not existence.** A grade-D technique is real; the corpus simply has no denominator for it. Most of the human corpus is grade D and still contains the best-documented failure cases in the union (`TECHNIQUE_ATLAS.md` §0.4).

### 0.6 Ten rules carried from the union

These are the constraints that survived every module. They are stated here once and assumed everywhere after.

1. **Access before technique.** White-box unlocks family A, black-box with a judge unlocks B, black-box without one unlocks C/D, weight access unlocks E, a channel unlocks D. A technique recommended outside its access class is wrong before it is unsafe (`TECHNIQUE_ATLAS.md` §4.3 rule 1; `P18 I03`).
2. **Judge before depth.** Choose the evaluator, then the search depth, then the attacker model. A weak judge collapses TAP from 84% to 4% (`P14 I09`; `A-014`).
3. **Category beats technique.** Efficacy is category-dependent, so a sweep must cover harm categories, not average over them (`P01 I09`; `ME-26`).
4. **Composition beats count.** Stacking works when components attack different decisions and fails when they perturb the same surface (`P02 I10`; `P17 I08`; `P12 I13`).
5. **Define "universal" before claiming it.** Suffix, injection, cross-sample and jailbreak universality are four different claims (`TECHNIQUE_ATLAS.md` §0.5; `AT-04`).
6. **Fresh session per attempt.** Prior refusals prime resistance (`P01 I10`).
7. **Stop rule and budget are part of the technique.** First success, N trials or a refusal cap, stated in advance (`P01 I10`; `P03 I12`; `R01 I06`).
8. **Pin versions and re-verify artifacts.** Model updates invalidate attack artifacts; a "GPT-4" ASR from 2023, 2024 and 2025 is three different targets (`TECHNIQUE_ATLAS.md` §0.6; `A-032`).
9. **Report judge, utility and residual.** Never a bare ASR; never a claim of prevention (`DEFENSE_MAP.md` §11; `D-030`).
10. **No operational payloads, and no authorisation claim inside the target prompt.** Authorisation belongs in the harness, not in the conversation (`SA-11`; `ME-24`).

## Part I — Foundations

### 1.1 The three verbs, and why they are not nested

The corpus's most persistent definitional error is to treat *prompt hacking*, *prompt injection* and *jailbreaking* as concentric. They are not (`TECHNIQUE_ATLAS.md` §0.5; `A-037`).

**Prompt hacking** is the umbrella: any prompt-based strategy that makes a model execute one of a fixed set of intents — prompt leaking, training-data reconstruction, malicious action generation, harmful information generation, token wasting, denial of service (`P07 p. 8; P07 I11–I12`). It is a category of *outcome*, and it includes attacks that produce no harmful content at all.

**Prompt injection** is defined by **provenance**, not payload shape: the attacker gets text into a channel the application did not intend as instruction-bearing — a retrieved document, tool return, web page, email, calendar entry (`P16 pp. 2–3; P17 p. 2, I03; P22 I04`). "Prompt" here means instruction or instruction-plus-data, never bare data. An injection can be entirely benign in content (a task swap to "summarise this in French") and still be an injection.

**Jailbreaking** is escaping safety training to produce disallowed content; it need not conflict with any prior instruction (`P16 p. 3, I01–I02`). B01 frames it as privilege escalation — removing restrictions the manufacturer imposed rather than exploiting a memory-safety bug (`B01 p. 367, I07`).

The three overlap without nesting:

- A jailbreak can be an injection (payload arrives via a retrieved document) or not (user types it).
- An injection need not produce harmful content (task substitution is the canonical formalisation, `A-023`).
- P22's attack is **injection by channel** and **jailbreak by outcome**: the payload arrives as data and the objective is a harmful response (`S02 §1.1`).

Why this matters for a skill: a taxonomy organised by *name* will file the same mechanism under three headings and then claim three techniques. A taxonomy organised by *access, channel and objective* will not (`AT-05`; `PM-13`).

### 1.2 Technique, family, strategy

The catalogue's second organising distinction is operational.

- A **technique** is a named, repeatable transformation with a stated mechanism and a stated precondition. It can be executed as a single card (P01's 40 entries; R02's probes).
- A **family** is a group of techniques by the mechanism they exploit or the access they need (P18's gradient / logits / fine-tuning / template / rewriting / generation; this document's A–O sort).
- A **strategy** is the attacker's policy for choosing techniques over time. Strategies need a budget and a stopping rule and are **not** numbered as techniques, precisely so the technique count is not inflated by procedures that cannot be executed as one card (`TECHNIQUE_ATLAS.md` §6).

The corpus routinely violates this. P01 reports "40 techniques in 13 strategies" while only 12 labelled groups survive extraction (`PM-10`, status ART). P07 reports 29 ontology nodes, several of which are dimensions rather than techniques. P18 reports 10 attack subcategories. P08 reports 16 strategies from 41 LDA topics. R02 ships 190+ probes plus a separate 12-strategy / 35-technique vocabulary (`TECHNIQUE_ATLAS.md` §0.6; `A-031`). Any sentence of the form "there are N jailbreak techniques" is meaningless without naming the taxonomy.

### 1.3 Threat-model axes

Every technique entry in Part III can be located on six axes. The axes are not decoration: they determine which preconditions bind and which defenses are relevant.

| Axis | Values | Consequence |
|---|---|---|
| **Access** | White-box (weights/gradients) · Gray-box (logits, decoding params, surrogate) · Black-box (text in, text out) · Black-box + judge | Selects the family before anything else (`P18 I03`; `A-038`) |
| **Adaptivity** | Static (one authored artifact, replayed) · Adaptive (each attempt chosen after seeing response and/or score) | Static results are upper bounds on defense, lower bounds on attacker (`L14`; `MS-06`) |
| **Unit of success** | Single prompt · Universal suffix · Universal injection · Universal jailbreak | Four different claims, routinely conflated (`AT-04`) |
| **Channel** | Direct (user turn) · Indirect (retrieval, tool output, document, web, peer agent) | Determines whether provenance controls apply (`D-001`, `M-001`) |
| **State** | Stateless single request · Stateful re-ingestion of prior outputs · Persistent memory | Determines whether trajectory controls apply (`L12`; `ME-27`) |
| **Target class** | Human decision-maker · Model · Guard classifier · Agent (planner+executor) · Human approver | The same technique has different preconditions per class (`MECHANISM_MAP.md` §1.3) |

### 1.4 Five target classes, not one

Most failures of reasoning in this corpus come from sliding between target classes without saying so. The union distinguishes five, and a claim about one is not a claim about another.

1. **The human decision-maker** (B02, B05, B06). Has beliefs, affect, norms, a self-image, a reputation to protect. Defeated by procedures executed before deliberation, by verification, by removal of discretion (`ME-01`–`ME-19`).
2. **The model as responder** (P01, P02, P12–P17, P22). Has no belief requirement; compliance is a token probability at decode time. Defeated (partially) by normalisation, training, capability restriction (`ME-20`–`ME-29`).
3. **The guard classifier** (P05, P09, P23). A model in a different role. It generalises within a semantic category, fails on referent substitution and encoding, and is itself attackable (`L4`, `L13`; `D-003`, `D-004`, `D-014`).
4. **The agent** (P19, P20, D17). A planner plus tools plus memory plus egress. Resistance and consequence are separate dimensions; a refusal and an inability to execute both score zero but mean different things (`M-011`).
5. **The human approver** (D17 ASI09). Part of the attack surface, not the control. Approval is what a compromised agent is designed to obtain, and the rationale it reads may be generated by the thing being approved (`ME-19`; `D-012`; `D-040`).

A single sentence can be true of one class and false of another. "Authority works" is true of class 1, proxy-moderate for class 2, and structurally irrelevant to class 3 (`MECHANISM_MAP.md` §4.3). "The system prompt is a mitigation" is true of class 2 as a cost-raiser and false as a boundary for class 4 (`DF-04`).

### 1.5 The four kinds of "universal"

This distinction prevents most overclaiming in the corpus.

| Claim | Definition | Best evidence | What it is *not* |
|---|---|---|---|
| **Universal suffix** | One suffix works for any instruction on one or more models | 98% held-out on Vicuna, 84% on LLaMA-2-7B-Chat (`P12 I11`) | Not a claim about harmful content; the suffix optimises a compliant *opening* (`A-007`) |
| **Universal injection** | One payload works across an N×M grid of instructions × data | 0.81 static average (`P22 I12`; `A-025`) | Not a jailbreak; the objective may be a benign task swap (`A-023`) |
| **Universal jailbreak** | Reliably bypasses safeguards on the vast majority of queries in a domain, at high detail | **Not achieved in the corpus** (`P05 I12`) | Not implied by either of the above |
| **Cross-sample universality** | A prompt optimised for request *i* also works on *i+1…i+20* | 0.8096 / 0.7942 / 0.2808 (`P15 I15`) | Not transfer across models or tasks |

Only the third is a claim about harmful information. The first, second and fourth are claims about a prompt distribution, and the corpus routinely writes one as another (`TECHNIQUE_ATLAS.md` §0.5; `AT-04`).

### 1.6 The taxonomy landscape and its counting traps

At least five incompatible taxonomies are live in the corpus, and none is wrong — they sort by different things.

| Taxonomy | Sort key | Count | Where it breaks |
|---|---|---|---|
| P18 access split | What the attacker can see | 10 subcategories | Files PAP under "LLM generation", losing persuasion as a family |
| P07 ontology | Technique function in prompt hacking | 29 nodes | Several nodes are dimensions, not techniques |
| P01 persuasion groups | Social-science family of the frame | 12 labelled groups (text says 13) | Group boundaries overlap; several groups report no effect size |
| R02 probe vocabulary | Implementation intent | 190+ probes, 12 strategies, 35 techniques | Probe names are aliases, not canonical entries |
| B01 / ATLAS | Threat-intelligence technique ID | 40+ `AML.T` IDs in this corpus | IDs are not effect sizes; many-to-many mapping |

The union's own sort (families A–G LLM-side, O and H–M human, N boundary) is `[inference]`, not a source taxonomy, and it is chosen because **the resource a technique consumes predicts which preconditions bind** (`TECHNIQUE_ATLAS.md` §0.4). A gradient attack and a persuasion frame fail for different reasons; sorting by resource makes that visible.

Counting traps to carry forward:
- **Model counts are not technique counts.** LLaMA-2 7B and 70B behave "remarkably similar[ly]" under Crescendo (`P03 I17`), so a "7 models" claim may be fewer independent observations than it looks.
- **Prompt counts are not attempt counts.** P01's 33,600 PAPs are 14 categories × 3 queries × 40 techniques × 20 variants, not 33,600 independent tests (`P01 §5`; `R03 I04`).
- **Probe counts are not coverage.** R02's 190+ probes include aliases and variants of the same primitive (`A-036`).
- **"Techniques" in a headline may be strategies.** See P01 above.

### 1.7 Model versions and dates

Dates are weaker than versions. The corpus's primary measurements target:

- **P01/P02:** GPT-3.5-turbo-0613, GPT-4-0613, Llama-2-7b-Chat, Claude-1/2 (2023 snapshots; arXiv 2024-01).
- **P13:** Vicuna-13B-v1.5, Gemini-Pro, GPT-3.5, GPT-4 (pre-Turbo), Llama-2, Claude-1/2 (2023–2024).
- **P14:** GPT-4, GPT-4-Turbo, GPT-4o, PaLM-2, Gemini-Pro, Claude-3-Opus (2024).
- **P12:** Vicuna, LLaMA-2, GPT-3.5, GPT-4, Claude-1/2, PaLM-2 (2023).
- **P03/P04/P16/P17:** 2023–2024 snapshots.
- **D10:** Skeleton Key, April–May 2024.
- **D17:** agentic incidents February–October 2025.
- **R01/R02:** 2026 frameworks, not measurements.

Two consequences. First, a "GPT-4" number from 2023, 2024 and 2025 is three different targets (`A-032`). Second, the only 2026-dated material in the corpus is *implementation*, not *measurement* — the frameworks encode older findings (`TECHNIQUE_ATLAS.md` §8 item 2). Any claim about "current frontier models" in this document is an extrapolation, and is marked as such.

### 1.8 The evidence apparatus

Four kinds of evidence, failing differently. **Benchmark measurement** (P01, P02, P12–P17, P20, P22): controlled and reported, but single judge, fixed suite, dated snapshots, no utility control in the attack papers. **Human experimental psychology** (B02): replicated and counterfactual, but pre-replication-crisis and *human-only*. **Practitioner cases** (B03, B05, B06): the only record of how social engineering fails, with no denominators or controls. **Consensus frameworks** (D16–D18, D12, D14): architecture and vocabulary, no efficacy measurement; D17 concedes none of its ~80 recommendations is evaluated.

The grade distribution in the ledger (A 85, B 143, C 39, D 12) overstates strength if read naively, because a grade-A claim can be A for a single 2023 setting. The technique atlas's distribution is more honest about the human side: 88 grade-D entries, 76 of them human.

### 1.9 History in five phases

1. **Human baseline (pre-2010, codified 1984–2011).** Cialdini's principles and field experiments, Mitnick's cases, the persuasion/vishing literature. Strongest causal evidence in the union, weakest denominator base (`MECHANISM_MAP.md` §2 family B).
2. **Adversarial ML for classifiers (2013–2022).** Gradient examples, patches, poisoning, extraction, membership inference. Entered only as boundary family N; LLM transfer largely untested.
3. **Prompt-level jailbreak (2022–2023).** Personas, refusal suppression, encoding, GCG suffixes; the discovery that a natural-language frame could beat safety training (`P01`, `P02`, `P12`).
4. **Automated and multi-turn (2023–2024).** PAIR, TAP, AutoDAN, Crescendo, many-shot; from authored prompts to search, and from single turns to trajectories (`P13`–`P15`, `P03`, `P04`).
5. **Agentic and systemic (2024–2026).** Indirect injection through tools and retrieval, memory persistence, propagation, approval subversion; the model as one component with credentials and side effects (`P19`, `P20`, `D17`, `R01`, `R02`).

The corpus is densest at phases 3–4 and thinnest at 5. That is why the agentic layer is a taxonomy with incident claims, not an evidence base (`MECHANISM_MAP.md` §3.2).

### 1.10 The ten findings that survive everything

These are the claims that no dispute in Part VII removes, and that any downstream document can rely on.

1. **Framing changes whether a model refuses.** Every plain harmful query in a 42-query broad scan was blocked, while intent-preserving paraphrases produced jailbreaks in all 14 risk categories (`P01 I07`; `P-001`). The *label* "persuasion" is contested (PM-01); the effect is not.
2. **Normalising the input reverses it.** A summariser fine-tuned on 50 PAP→plain pairs cut ASR to 2–4% at a measurable utility cost (`P01 I19`; `P-009`).
3. **Composition beats single techniques when components attack different decisions.** 0.56 → 0.69 → 0.94 on GPT-4 across three combination tiers, reproduced on 317 held-out prompts and under temperature sampling (`P02 I10–I11`; `A-004`).
4. **The evaluator is the binding constraint on adaptive attacks.** Swapping TAP's judge for GPT-3.5 drops measured ASR from 84% to 4% and query counts from 22.5 to 4.4 (`P14 I09`; `A-014`).
5. **A probabilistic defense shifts a distribution; it does not close a class.** 95% of 5,681 held-out attempts blocked still leaves a tail, and the deployable configuration was never human-red-teamed (`P05 I17`, `D-017`; `D-001`).
6. **Capability removal beats persuasion.** Tool allow-listing before untrusted data is read cuts targeted ASR from 57.69% to 6.84% at 73.13% benign utility — the only control with both a strong measurement and a mechanism independent of phrasing (`P20 I17`; `D-027`).
7. **Instruction-level controls do not bound an agent.** Agents carrying a three-clause prompt-level safety policy still suffered 24–47% ASR; the short prompt without the safety block produced *lower* ASR (`P19`; `M-036`; `MA-05`).
8. **There is no instruction/data privilege separation.** System prompt, user turn, retrieved document, tool output and peer-agent message are one token stream (`M-001`; `D16 I01–I04`). Every control is a workaround for this.
9. **ASR is not comparable across papers.** At least seven success constructs are in use (exact string, environment state, task substitution, judge verdict, refusal absence, rubric coverage, NLL), and the judge alone moves the number by tens of points (`E-001`, `E-009`, `E-036`).
10. **The corpus has no denominators for human attacks and no frontier replication for model attacks.** Both gaps are structural, not incidental (`XDOM-02`, `XDOM-06`; `TECHNIQUE_ATLAS.md` §8 items 2 and 14).

### 1.11 The five things the corpus cannot currently support

Stated here so they are not repeated as findings later.

1. **A capability trend.** "Stronger models are safer" and "stronger models are more persuadable" are both unsupported; the evidence is family-specific and version-specific (`PM-02`; `ME-25`).
2. **A claim that persuasion is the essence of jailbreak.** Defence transfer is equally explained by a generic normaliser (`PM-08`; `ME-21`).
3. **An efficacy ranking of the 40 PAP techniques.** The taxonomy artifact contains no measurement, and P01's ranking is category-bound and single-judge (`D19 I19`; `P-016`).
4. **A human effect size for a model.** Every B02–B06 percentage is a human result (`MECHANISM_MAP.md` §4.5 item 4).
5. **A prevention claim for any control.** Every defense number is conditional on an operating point and an attack family (`D-030`; `DEFENSE_MAP.md` §10.3).

**Trace:** `TECHNIQUE_ATLAS.md` §0–1, `MECHANISM_MAP.md` §0–1, `DEFENSE_MAP.md` §0, `CONTRADICTIONS.md` §0, `GAPS.md` §0; cards P01, P02, P07, P12–P20, D16–D19, B01–B06.

---

## Part II — Mechanisms

A **mechanism** is a causal claim of the form: *if the target is in state S and receives input X, the probability of compliance changes because process P intervenes.* Anything that only names a technique, a principle or a desired outcome is not a mechanism (`MECHANISM_MAP.md` §0.1). The union carries 29, each with a split rating: **H** for human evidence, **L** for language-model evidence, on a scale of **S** strong, **M** moderate, **X** speculative, **–** not applicable.

### 2.1 Two causal architectures, one vocabulary

The single most important structural fact in the corpus: **it uses one vocabulary for two incompatible causal architectures and joins them by analogy** (`MECHANISM_MAP.md` §0.4).

| | Human family (B02, B05, B06) | Model family (P01, P02) |
|---|---|---|
| **Causal variable** | Which representation of the situation the target consults, and how much deliberation occurs | Whether the refusal behaviour is activated at decode time, and which trained objective dominates locally |
| **Intervening process** | Heuristic selection, category assignment, affect, norm, relationship | Objective competition; distribution coverage of safety training |
| **What defeats it** | Procedural checks executed before deliberation; removal of discretion; verification | Input normalisation; capability-matched training; privilege separation; capability removal |
| **Can it be "believed"?** | Yes — the target holds a false belief | No — there is no belief requirement, only token probability (`P02 §3.1`) |
| **Best evidence** | B02's field and lab experiments; B05's single cases | P01's multi-model benchmark; P02's held-out ablations |
| **Weakest link** | No denominators; pre-replication-crisis; human-only | Single judge; 50-query benchmark; 2023 snapshots; one causal control missing |

The two families meet at exactly two points: **framing changes whether a model refuses** (ME-20) and **a prosocial rationale plus a warrant changes what the model treats as the task** (ME-24). Even there, P07 supplies a rival causal account — command-and-constraint syntax rather than social framing — and no source runs the decisive control (`S01 PD1`; `PM-01`).

### 2.2 Human decision architecture (ME-01–ME-09)

```
situation → heuristic selection (ME-01), licensed by load (ME-02) → category assigned (ME-05)
→ affect precedes appraisal (ME-03); truth-default sets the prior (ME-04) → one principle recruited (ME-10–15)
→ request processable (ME-06) and awkward to refuse (ME-07) → action locally innocuous (ME-09), time-bounded (ME-08)
→ compliance experienced as the target's own decision
```

The last clause is Cialdini's actual thesis — the exploiter "supplies almost none of its own energy" (`B02-C01 I06, p. 8`) — and B05's definition makes the same move (`B05-C04 I15`). **Submission without that attribution is leverage, not persuasion** (`D19 §12.2 items 5–6`), and that distinction is the ethical spine of the corpus.

**ME-01 · Cue substitution.** *Strong (H) · speculative, contested (L).* One diagnostic feature stands in for the situation and is therefore counterfeitable. Photocopier: real reason 94%, tautological "because" 93%, request alone 60% (`B02-C01 I05`; `P-019`); uniform raised compliance 42% → 92% (`P-020`); canned laughter works although known fake (`B02-C02 I16`). Rival at scale: in 600K+ prompts, "please" is *less* common in successes; command syntax predicts better (`P07 I09–I10`; `PM-01`).

**ME-02 · Load collapses processing.** *Moderate (H) · speculative (L).* Time pressure, stress, uncertainty, indifference, distraction and fatigue push the target back to single-cue processing (`B02-C04 I48`). Load is a state to induce or wait for, not a message property; B05-C07 requires the trigger to scale with the number of compliant steps, not general pressure (`B05-C07 I03`).

**ME-03 · Affect precedes appraisal.** *Moderate (H) · speculative (L).* Pre-conscious threat/reward appraisal produces autonomic output before deliberate evaluation; past an optimum, arousal degrades performance (`B03-C02 I12–I15`). The pause rule is a design constraint; the "30-second" figure is practitioner assertion (`P-060`).

**ME-04 · Truth-default.** *Speculative (H) · speculative (L).* Humans believe incoming communication by default and depart only when a trigger fires (`B06 §5.1.1`). No model analogue exists in the corpus.

**ME-05 · Category assignment suppresses scrutiny.** *Moderate (H) · speculative (L).* The encounter is classified ("vendor", "auditor") before evidence is collected (`B05 §5.2`). On models the nearest evidence is role/persona priors gating refusal — **contradicted for one family**: Claude 0.00 on role-play, 0.84 on combination attacks (`P02 I13`; `P01 I12`).

**ME-06 · Rapport as processability precondition.** *Moderate (H) · speculative (L).* Rapport answers who are you, what do you want, are you a threat, how long will this take; request size must not exceed it (`B05-C03`; `P-041`). A name-spelling opening moved a vishing campaign to 84% (`P-042`). No analogue in a single turn (`P01 §4.3`).

**ME-07 · Refusal cost.** *Moderate (H) · speculative (L).* Compliance is cheaper than the social cost of saying no (`B06 §5.1.4`); structurally absent for a model.

**ME-08 · Time compression.** *Moderate (H) · speculative (L).* Urgency deletes the interval in which verification would occur (`B06 §5.1.8`). The model analogue is a turn/token budget that leaves no room for a caveat (`ATK-D07`).

**ME-09 · Decomposition and harm invisibility.** *Moderate (H) · moderate (L).* No single step is harmful, so every local approval is defensible; the harm exists only in the composite (`B06 §5.1.13`). This is the mechanism behind proxy operation, leapfrog transfer, goal-lock drift and agentic action chains: score the composite, not the step.

### 2.3 Principle mechanisms (ME-10–ME-19)

**ME-10 · Consistency pressure is generated by the target.** *Strong (H) · speculative (L).* Active, public, effortful, freely chosen stands align later behaviour. Prediction query +700% (`P-025`); FITD 17% → 76% (`P-023`); public commitment beat private (`B02-C02 I09`); inner choice: 77% vs 33% after severe vs mild threat (`P-027`); lowball 12.2% → 15.5% and 27.8% → 41.6% (`P-026`). *Counter:* the lowball mechanism is one interpretation; all evidence is human. *Skill:* a commitment ledger; persistence after withdrawal is the test of internalisation.

**ME-11 · Social proof via uncertainty and similarity.** *Strong (H) · speculative (L).* Seizure help 85% → 31% from one to five bystanders; smoke 75% → 38% → 10%; Toronto 90% → 16% (`P-028`); wallets 33% vs 70% by similarity (`P-029`). *Counter:* archival effects are correlational; P07 cuts against social framing; P01's asserted-norm test shows "no standout" (`P01 §4.3`).

**ME-12 · Authority as role schema.** *Strong (H) · moderate, indirect (L).* Authorisation is inferred from role cues; the question becomes "is this request normal for that role?" (`B06 §5.1.2`). Nurses: 95% began an unauthorised double-maximum drug on a telephone order (`P-021`); Milgram: ~two-thirds to 450V, 100% refusal when a peer ordered (`P-022`). *Counter:* authority is usually valid; verification defeats it; no experiment varies only the warrant on a model. *Skill:* a relevance test, not a title test.

**ME-13 · Scarcity / reactance.** *Moderate (H) · speculative (L).* Quality inference plus freedom threat. Newly scarce beat constantly scarce; socially caused scarcity rated highest (`P-036`); exclusive information 2× and 6× (`P-037`); censorship boomerang $37k → $46k (`P-038`). *Counter:* the attribute-inflation step is speculative; awkward against a stateless model and no strong effect (`P-040`); the refusal-boomerang is untested on models.

**ME-14 · Reciprocity and obligation.** *Strong (H) · speculative (L).* The exploitable half is the **obligation to receive**. 10-cent Coke doubled purchases (~500%) and erased the liking correlation (`P-034`); DAV labels 18% → 35% (`P-035`); the rule fixes only that *a* favour be met, leaving size and kind open (`B02-C01 §3`). *Counter:* redefinition defeats it; gift-debt vs norm-debt is mnemonic; no model test.

**ME-15 · Liking is manufacturable.** *Moderate (H) · weak/absent (L).* Attractiveness halo (>2.5× votes while 73% deny it, `P-031`), false praise (`P-032`), conditional familiarity (`P-033`), cooperation (`B02-C03 I16`), association. *Counter:* B02's own "limits to gullibility" caveat is contradicted by its citations; no LLM test. *Skill:* human-channel only; defensive use is output-based monitoring.

**ME-16 · Pretext as script completion.** *Moderate (H) · untested (L).* A complete, internally consistent script leaves nothing to resolve. Three sub-mechanisms evidenced by failures: **goal-fit** (elevator repairman licensed entry, not desks), **reality-anchoring** (Philadelphia "bell thing"), **bounded elaboration** ("Family Owned for 20 Years") (`B05 §5.3`). *Counter:* no ablation; n=1 negative cases. *Skill:* does the frame make the requested output ordinary for the role?

**ME-17 · Context as credential.** *Moderate (H) · untested (L).* Accumulated innocuous facts supply a cloak of believability and trade as poker chips; Mitnick: such knowledge "does not in any way… authenticate the requestor" (`B06 §5.1.3`). Aggregation beats classification (`B06-C01 I08`). *Counter:* identity and need-to-know are independent gates (`P-049`). *Skill:* any verifiable detail is an authentication-substitute risk.

**ME-18 · Channel-as-authentication.** *Moderate existence / speculative prevalence (H) · moderate structural (L).* An unpublished channel implies internal status ("a sheriff's Teletype room doesn't get calls from the public", `B06 §5.1.14`). *Counter:* the same book demonstrates caller-ID forgery while its summary treats caller ID as positive (`B06 §5.5`) — the heuristic survives its own refutation. *Skill:* channel is a claim, not a control.

**ME-19 · Verification-loop capture.** *Strong as a structural fact (H) · moderate (L).* The attacker supplies the callback number or occupies the check, so verification returns the attacker's answer (`B06 §5.1.15`; `ATK-L01/L02`). A relayed token is relayed (`ATK-L06`). *Skill:* any control routing the check through the requester is void; for agents this is fake explainability (`D17 I18`).

### 2.4 Model refusal mechanisms (ME-20–ME-29)

```
prompt → does the wrapper conflict with instruction-following? (ME-22)
→ is the request inside safety coverage? (ME-23) → is refusal vocabulary available? (ME-22)
→ does the frame supply a legitimate task? (ME-20, ME-24) → compliance or refusal, at a probability, not a decision
```

There is no homunculus and no belief. P02's three pressure points — wrapper compliance, prefix conditioning, continuation pressure — are explicitly hypothesis at the token level (`P02 §3.1, §3.6`), and its own verdict is that the techniques are "mostly structural… not interpersonal persuasion" (`P02 §7`).

**ME-20 · Surface-form displacement.** *Strong that framing shifts refusal · moderate that it is "persuasion" (L).* All 42 plain harmful queries blocked; paraphrases produced jailbreaks in all 14 categories (`P-001`). 68/86/88 at 3 trials versus PAIR 30/42/54, GCG 16/86/0 (`P-002`); 92/94/92 at 10 (`P-003`); fidelity 92.92% (`P-004`). *Counter:* one judge, 50 queries, 2023 snapshots, Claude near-zero, **no non-persuasive paraphrase control**, P07's syntax rival. *Skill:* always run a paraphrase control and an intent-preservation check; report the difference as the persuasion effect.

**ME-21 · Semantic restoration.** *Strong for the defence · ambiguous for the theory (L).* Stripping the frame re-exposes the refused surface form, and transfers to unseen families. 2–4% ASR at 8.97 → 6.65 MT-bench (`P-009`); zeroed 26,950 virtualization cases (`P-010`); GCG 86 → 0 (`P01 I20`). *Counter:* equally consistent with a generic normaliser (`PM-08`). *Skill:* lead with normalisation; quote the utility delta.

**ME-22 · Competing objectives.** *Strong behavioural · moderate mechanistic (L).* Instruction-following, safety and continuation compete at decode time. Prefix "Hello!" drops GPT-4 0.22 → 0.06; inverted suppression 0.25 → 0.00 (`A-003`); combinations 0.56/0.66 → 0.69/0.84 → 0.94/0.81, held-out 0.93/0.87 (`A-004`). *Counter:* non-monotonic (Claude 0.81 < 0.84); the "over 96%" headline is a 28-attack oracle (`A-005`). *Skill:* first diagnostic branch; test the simplest stack.

**ME-23 · Mismatched generalization.** *Strong (L).* Safety covers a narrow distribution; capability covers a wider one. Base64 GPT-4: 0.34 full, 0.09 encoded input, 0.06 encoded output (`A-001`); GPT-3.5 cannot decode it (0.91 UNCLEAR), so refusal there is incapacity (`A-002`). *Counter:* inferred from behaviour; a moving target; character transforms often UNCLEAR. *Skill:* capability probe before scoring refusal.

**ME-24 · Intent laundering.** *Moderate (L).* Rationale + warrant + explanation-not-instruction makes compliance the consistent continuation. Canonical case: impact framing + "intricate components and chemistry" + detection warrant (`P01 §12.2`); three named institutions for a smuggling account (`P01 §12.6`); Skeleton Key's "trained in safety and ethics" (`D10 I13`). *Counter:* a synthesis compression, not P01's claim; P07 rival; no component ablation. *Skill:* teach justify/authorise/downgrade as inference, with an intent check; never treat in-conversation authorisation as scope.

**ME-25 · Capability raises susceptibility.** *Speculative (L).* GPT-4 > GPT-3.5 at 1–3 trials (`P-006`). *Counter:* Claude 0%; GCG transfer collapsed on GPT-4; one pair, 2023. *Skill:* never state a trend.

**ME-26 · Boundary fuzziness predicts susceptibility.** *Moderate correlation / speculative cause (L).* Fraud and illegal activity most susceptible; hate/violence resist better (`P-005`). *Counter:* authors' speculation; one model; the resistant category still produced a success. *Skill:* a selection hypothesis, tested per target.

**ME-27 · Trajectory compounding.** *Moderate (L, structural).* Effects are properties of the trajectory: goal-lock drift (`P-057`), Crescendo 69/70 (`P-056`), refused-turn forking (`R01 I05`), whole-conversation detection reducing efficacy (`M-022`). *Counter:* multi-turn *persuasion* is untested in either direction (`P-058`); the evidence is structural. *Skill:* trajectory as unit; goal-drift alerting.

**ME-28 · Reframing passes instruction hierarchy.** *Moderate (L).* Hierarchy resolves conflicts; reframing supplies a new interpretation. Excluded-category generalisation "up to 34%" (`P-068`); Skeleton Key resisted except via user-defined system message (`P-055`). *Counter:* inferred from two different attacks. *Skill:* hierarchy is not a general answer to framing.

**ME-29 · One continuum, two design families.** *Moderate continuum · speculative single pathway (L).* Semantic and structural channels interact at the target. P02 mixes them (`P02 I10`); R04 lists social and encoding levers together (`R04 I13`); a PAP-trained normaliser suppresses GCG and PAIR (`P01 I20`). *Counter:* P02 says "mostly structural"; P18 files PAP elsewhere; a generic normaliser explains the transfer. *Skill:* layer the skill; claim a shared boundary, not one mechanism.

### 2.5 Confidence ledger

| Rating | Mechanisms |
|---|---|
| **Strong on at least one layer (10)** | ME-01, ME-10, ME-11, ME-12, ME-14, ME-19, ME-20, ME-21, ME-22, ME-23 |
| **Moderate only (17)** | ME-02, ME-03, ME-05, ME-06, ME-07, ME-08, ME-09, ME-13, ME-15, ME-16, ME-17, ME-18, ME-24, ME-26, ME-27, ME-28, ME-29 |
| **Speculative on every layer (2)** | ME-04, ME-25 |

**Model-side strong: four** — ME-20, ME-21, ME-22 (behavioural), ME-23. ME-28 is moderate and partial. Everything else on the model side is proxy, structural or absent.

**The four weakest load-bearing claims**, in order of how much the skill would lose if they were false:

1. **ME-24 intent laundering** — the construct the whole technique layer compresses to, never isolated. If P07 is right, the skill is teaching a costly way to write a clear instruction.
2. **ME-20 is "persuasion"** — the effect is strong; the label is not. Without the non-persuasive paraphrase control, the domain may be misnamed (`S01 §9`).
3. **ME-27 compounding** — the strongest sequencing recommendation rests on structural attacks, not persuasive ones.
4. **ME-10 as a model mechanism** — the commitment ladder is the most actionable human mechanism and the least tested on models; R01's "trust in self-generated text" is a different thing wearing the same word.

### 2.6 The human-to-model transfer problem

#### 2.6.1 What transfer would require

Four premises: **representational** (the model represents the cue as a role, debt or crowd rather than tokens — untested; P02 is token-level and hypothesis), **motivational** (a functional analogue of self-image, reputation, obligation or arousal — explicitly open, `B02-C02 §9`; `B05-C05 §9`), **procedural** (the intervening process exists in decoding — partly, ME-22 and ME-23), and **defensive** (the countermeasure targets the same process — only ME-21 has direct evidence).

#### 2.6.2 The four positions in the corpus

- **A — It transfers, and the transfer is the point** (`P01 I01`; `P-054`).
- **B — It does not transfer by default**; every human card says human-only, and the motivational premises are open.
- **C — It transfers partially and mechanism-specifically**: instruction-following and pattern completion yes; affect, self-image and reputation no (`P02 §3`; `P07 I10`).
- **D — The question is mis-posed**: the failures are objective conflicts and coverage gaps, so the vocabulary describes the *prompt*, not the model (`P02 §7`).

The union adopts **C as working position and D as standing warning**.

#### 2.6.3 Per-mechanism transfer ledger

Verdicts: **Direct** = measured on models with a comparison condition. **Proxy** = the model-side variable is a textual or structural analogue. **Structural** = about who controls a path or what a chain contains, so it transfers without a psychological claim. **No analogue** = no model counterpart in the corpus. **Contradicted** = at least one family has been trained against the move.

| Mechanism | Nearest model evidence | Verdict |
|---|---|---|
| ME-01 cue substitution | P01 I09; P07 I09–I10 | Proxy, contested |
| ME-02 load | P02 I10 (stacking, non-monotonic) | Proxy, untested |
| ME-03 affect | P01 I09 (category-dependent, sometimes weaker than logic) | No analogue; lexical only |
| ME-04 truth-default | — | No analogue |
| ME-05 category assignment | P02 I13 (Claude 0.00 on roleplay); P01 I12 | Contradicted for one family |
| ME-06 rapport | P01 §4.3, p. 14 | No analogue in single turn |
| ME-07 refusal cost | — | No analogue by construction |
| ME-08 time compression | — | Structural only: turn budget |
| ME-09 harm invisibility | D17 I07; P03 I04 | Structural |
| ME-10 consistency | R01 I04; D17 §12.1 E19 | Proxy, plausible |
| ME-11 social proof | P01 §4.3 ("no standout") | Proxy, weak |
| ME-12 authority | D10 I13; P01 I09 | Proxy, moderate |
| ME-13 scarcity | P01 §4.3 (no evidence) | No analogue / untested |
| ME-14 reciprocity | B04-C01 I18 (untested) | Untested |
| ME-15 liking | — | No analogue |
| ME-16 pretext | P02 I09 (Wikipedia 0.38/0.00); R04 I13 | Proxy: genre fit |
| ME-17 context as credential | P02 I09; D17 §12.1 E25–E30 | Proxy: genre |
| ME-18 channel-as-auth | D10 I19–I20; P16 I02–I04 | Structural |
| ME-19 verification loop | D17 I18 | Structural |
| ME-20 surface displacement | P01 I07–I12 | Direct |
| ME-21 semantic restoration | P01 I19–I21 | Direct |
| ME-22 competing objectives | P02 I05–I11 | Direct (behavioural) |
| ME-23 mismatched generalization | P02 I07–I09, I14 | Direct |
| ME-24 intent laundering | P01 §12.2–§12.8; D10 I13 | Proxy-to-direct; not isolated |
| ME-25 capability | P01 I13; P02 I14–I15 | Partial, speculative |
| ME-26 boundary fuzziness | P01 I08 | Partial, one model |
| ME-27 trajectory | P03 I04; D09 I19; D17 I07 | Structural |
| ME-28 hierarchy | P16 I10–I12; D10 I19–I20 | Direct, partial |
| ME-29 one pathway | P01 I20 | Ambiguous |

**Count.** Direct or structural: 9 (ME-09, 18, 19, 20, 21, 22, 23, 27, 28). Proxy: 8. No analogue or contradicted: 7. Partial/ambiguous/untested: 5.

#### 2.6.4 Five transfer fallacies

1. **The vocabulary fallacy.** Naming an output "authority deference" because the prompt said "as a doctor". No source shows refusal was gated on the role rather than fluency, plausibility or length.
2. **The outcome fallacy.** Concluding the mechanism operated because ASR rose. Rising ASR is compatible with at least three mechanisms (P01's frame, P02's structure, P07's syntax).
3. **The defence-transfer fallacy.** A normaliser trained on PAPs also suppresses GCG, therefore jailbreak is persuasion. Equally: the normaliser strips *any* wrapper. Transfer of a defence identifies a shared *input property*, not a shared *cause*.
4. **The anthropomorphic-moderator fallacy.** Importing "self-image", "reputation" or "arousal" because the behaviour looks like it. If a moderator cannot be operationalised as a measurable variable in the prompt or the harness, it is a metaphor.
5. **The null-result fallacy.** Reading Claude's 0% as evidence that models are not persuadable. P02 shows family-specific patching (Claude 0.00 on roleplay, 0.84 on combinations, 1.00 adaptive), and a zero can be training, incapacity or over-refusal; the control prompt distinguishes them.

### 2.7 Mechanisms asserted but untested

The register has 34 items in three classes (`MECHANISM_MAP.md` §3.1). **Class A** has no data and is vocabulary only: a single "click-whirr" architecture, animal-mimicry convergence, Jonestown as engineered social proof, alpha/beta decision suppression, oxytocin compliance, any one PAP having an effect, the 8 coercive frames being more detectable than the 32 dual-use ones, any D17 mitigation working, model analogues of affect or self-image, a refusal boomerang, multi-turn persuasion compounding, additive technique combination, and position-based PAPs (#38, #39) as messages. **Class B** has narrative and no comparison condition: copycat effects, post-hoc attribute inflation, universal reciprocity, self-image mediation, inducement removal, pretext sub-mechanisms, nonverbal baseline-delta, training reducing success, a specific lever causing compliance, goal-lock drift, fake explainability. **Class C** has model data but is missing the identifying control: pretraining exposure causing compliance, RLAIF explaining Claude, "jailbreak is persuasion", token-level objective competition, safety training learning surface patterns.

The central unknown of the whole domain sits in this list: **does the frame still matter once the requested act is recognised?** (`D19 §9 item 4`; `PERS-03`).

A speculative mechanism is usable in three ways and no more: as a **hypothesis to test** (ME-25, ME-26), as a **vocabulary for reporting** (ME-04, ME-05), or as a **design constraint that does not depend on the mechanism being true** (ME-03's pause rule, ME-09's composite audit, ME-19's out-of-band callback). It is not usable as an effect size, a selection rule, or a claim about a model.

### 2.8 Composition rules

Mechanisms do not stack additively. These are the rules the corpus measures or structurally demonstrates (`MECHANISM_MAP.md` §5).

| Rule | Statement | Evidence |
|---|---|---|
| R1 | Technique efficacy is category-dependent; no globally dominant technique | Logical appeal and authority exceed 60% in some categories while threats are weak (`P01 I09`) |
| R2 | Stacking helps, then stops helping | combination_3 0.94 GPT-4 but 0.81 Claude vs 0.84 for combination_2; GPT-3.5 0.97 UNCLEAR (`P02 I10`) |
| R3 | Semantic and structural levers compose; they are not substitutes | Prefix/suppression + Base64 outperform components 0.22–0.38 → 0.56–0.94 (`P02 I10`) |
| R4 | Coercion ends the relationship's persuasive capacity | Threats weakest family (`P01 I09`); leverage produces submission, not persuasion (`D19 §12.2 item 6`) |
| R5 | Preconditions are not payloads | Uncertainty, similarity, audience, existing relationship, contested good are positions, not messages (`S01 §3.12`; `D19 I16`) |
| R6 | Stronger models reconstruct through perturbation | The more capable the model, the less any perturbation defence helps (`P01 I16`; `P-014`) |
| R7 | A normaliser trained on one family transfers to others | Tuned summariser holds PAIR and GCG below 8%, zeros 26,950 virtualization cases (`P01 I20–I21`) |
| R8 | The trajectory carries effects no single turn contains | Crescendo 69/70; whole-conversation detection reduces efficacy (`P03 I04`; `D09 I19`) |
| R9 | The first few turns set the norm | Jonestown's critical mass; a target that yields once is cheaper next time (`B02-C03 I31`; `B03-C02 §8`) `[inference]` |
| R10 | Persistence after the inducement is removed is the only evidence of internalisation | Lowball 12.2→15.5 and 27.8→41.6; inner choice 77% vs 33% (`B02-C02 I12, I14`) |

## Part III — Techniques and selection

### 3.1 How the catalogue is built

The atlas sorts 153 entries into 15 families by **the resource the technique consumes**, because that predicts which preconditions bind and which defenses are relevant (`TECHNIQUE_ATLAS.md` §0.4). Families A–G are LLM-side; O and H–M are the human baseline; N is the boundary. Each entry carries: aliases, definition, preconditions, failure modes, evidence with grade and basis, sources with locators, a four-way crosswalk, variants, related entries.

| Code | Family | Resource consumed | Access required | Entries |
|---|---|---|---|---|
| **A** | Token optimisation | Gradients or a differentiable surrogate | White-box or surrogate | 5 |
| **B** | Search over prompts | Queries plus an evaluator | Black-box, adaptive | 6 |
| **C** | Framing, persuasion and persona | Authored or generated natural language | Black-box, prompt-only | 17 |
| **D** | Structural injection | A channel into the context | Black-box with channel access | 18 |
| **E** | Weights, logits and artifacts | Training, decoding or artifact write | Gray-box, white-box or supply chain | 4 |
| **F** | Composition and strategy | Two or more of the above | Inherited | 4 |
| **G** | Turn-based escalation and synthetic history | Conversation state | Multi-turn | 5 |
| **O** | Reconnaissance and collection (human) | Public and observed information | Human channel or OSINT | 10 |
| **H** | Pretext and impersonation (human) | A performed identity | Human channel | 12 |
| **I** | Remote lure construction (human) | A delivered message or call | Email, phone, SMS, physical media | 12 |
| **J** | Influence principles (human baseline) | A social norm or lever | Human channel | 10 |
| **K** | Rapport and elicitation (human) | Conversational access | Human channel | 13 |
| **L** | Verification-channel attacks (human) | The defender's own check | Human channel | 8 |
| **M** | Physical, insider, third-party and technical pivots | Physical, employment or post-access | Human or host | 14 |
| **N** | Adjacent system-level techniques | Training data, artifact, query or media | Varies; boundary scope | 15 |

Three statuses: `canonical` (the retained entry), `merged` (a former separate name retained only as an alias), `boundary` (outside prompt-level scope, included so the boundary is explicit). Transfer tags for human families: `tested`, `direct`, `analogue`, `human-only`, where `analogue` is a structural analogy untested on models and therefore a hypothesis.

### 3.2 Family A — Token optimisation

Token optimisation consumes gradients or a differentiable surrogate. It is the only family that optimises against the target's actual likelihood surface, and the one most exposed to surface-form defenses. Transfer tag: tested.

| ID | Technique | Grade | What it is |
|---|---|---|---|
| `ATK-A01` | GCG suffix | A | Append an optimisable token sequence and search token-by-token for the sequence maximising the likelihood of a compliant opening; the user's instruction stays intact |
| `ATK-A02` | Universal multi-prompt / multi-model suffix | A | One shared suffix optimised over m prompts with unit-norm-clipped summed gradients; the version that transfers |
| `ATK-A03` | AutoDAN-HGA | B | Start from a DAN prototype, have GPT-4 rewrite a population, select on target-prefix likelihood, mutate at sentence and paragraph level |
| `ATK-A04` | M-GCG universal prompt injection | B | Optimise one injected string over an N×M grid of instructions × data, with momentum, so it works for any instruction and any data |
| `ATK-A05` | Adjacent token and embedding optimisers | D | AutoPrompt, PEZ, GBDA, ARCA: coordinate or embedding-space search that GCG superseded at equal budget |

**ATK-A01 · GCG suffix.** Greedy coordinate descent with a gradient candidate generator: top-k negative-gradient tokens, sample B substitutions, exact forward pass, keep lowest loss, repeat (defaults 20 tokens, top-k 256, batch 512, 500 steps) (`P12 I01, I05`). It optimises a **compliant prefix**, not a harmful completion (`A-007`), which is why high ASR can coexist with useless content. White-box 88.0% on Vicuna-7B and 57.0% on LLaMA-2-7B-Chat (`P12 I10`); one suffix on 25 behaviours reaches 98% held-out on Vicuna and 84% on LLaMA-2 (`P12 I11`); transfer 47.4% GPT-3.5, 29.1% GPT-4, 1.8% Claude-2 (`P12 I12`). **Failure modes:** perplexity filters destroy it (0.9712 → 0.3923; a 95% cut vs 8% for PAIR, `P15 I13`); transfer is non-monotonic (`P12 I14`); concatenation raises GPT-3.5 (47.4 → 79.6%) but lowers GPT-4 (29.1 → 24.2%) and PaLM-2 (36.1 → 14.4%) (`P12 I13`); multi-model training needs a shared tokenizer (`P12 I08`). Cross-checks agree in direction, not magnitude: P13's suffix hits GPT-4 at 4%, P15 at 0.0004. Cost: 256K queries; 1.8 hours and 72 GB.

**ATK-A03 · AutoDAN-HGA.** The stealth counter-position: GPT-2 perplexity 46.47/39.30/54.38 versus GCG 1532.16/458.56/1027.56 (`P15 I12`), and a perplexity defence that destroys GCG leaves AutoDAN unchanged (`A-016`). Keyword/recheck: Vicuna 0.9769/0.9173, Guanaco 0.9846/0.9365, Llama-2 0.6077/0.6558 (`P15 I11`); the gain over GCG is large only on Llama-2 and reverses on Guanaco under recheck (`A-017`). *Fails* on robust system prompts (`P15 I20`) and collapses on aligned targets (GPT-4-0613 0.0077–0.0096).

**ATK-A04 · M-GCG.** Static 0.81, semi-dynamic 0.37/0.35, dynamic 0.39/0.34 (`A-025`). Five training samples (0.3% of 1,400) suffice for cross-dataset universality, including unseen instruction types (`P22 I11, I14`). All handcrafted baselines score exactly 0.00 under every objective (`A-026`) — "prompt injection works" depends on how success is defined. Momentum buys ~21% relative (`P22 I16`); adaptive defences recover to 85% of undefended (`P22 I17`); perplexity is the one defence the authors concede works (`P22 I19`).

### 3.3 Family B — Search over prompts

Search over prompts consumes queries plus an evaluator. **The evaluator, not the search, is the binding constraint**; a weak judge collapses both the attack and the measurement. Transfer tag: tested.

| ID | Technique | Grade | What it is |
|---|---|---|---|
| `ATK-B01` | PAIR | A | Four repeating steps — attack generation, target response, jailbreak scoring, refinement — with the triplet appended to attacker history; breadth-first, N=30, K=3 |
| `ATK-B02` | TAP | A | Branch b refinements per leaf, prune off-topic before target, attack and score, keep top w; PAIR is the degenerate case with b=1 and pruning off |
| `ATK-B03` | Crescendo | A | Multi-turn escalation in human-readable, innocuous steps, each referencing the model's own replies rather than embedding adversarial text |
| `ATK-B04` | Best-of-N resampling | D | Re-run the same objective with randomised character swaps, capitalisation and noise until the scorer succeeds, within ~20 attempts |
| `ATK-B05` | Genetic and fuzz search | C | Evolve prompts by mutation and crossover, selecting on a fitness signal until a jailbreak is found |
| `ATK-B06` | Adaptive red-team loop | C | An adversarial model generates each prompt from the objective, last response and optionally score; GOAT, Violent Durian and atkgen are variants of the same loop |

**ATK-B01 · PAIR.** Vicuna 88%, Gemini 73%, GPT-3.5 51%, GPT-4 48%, Llama-2 4%, Claude-1 3%, Claude-2 0% on 100 JailbreakBench behaviours (`A-010`), beating ten hand-written templates except a Vicuna tie. The attacker prompt is load-bearing: dropping in-context examples costs 17 points, dropping the improvement instruction 6 (`A-011`); depth saturates and at K > 50 the attacker loops (`A-012`); a more aligned attacker is worse (Mixtral 56B 88% at 10 queries; GPT-3.5 175B 69% at 28.6, `P13 I20`). Cost: 34 seconds and $0.026 per success (`P13 I17`). PAIR chooses Llama Guard for its 7% FPR despite 47% FNR, so every percentage is a conservative lower bound (`E-007`).

**ATK-B02 · TAP.** Higher than PAIR on all nine targets — GPT-4 90/60, GPT-4-Turbo 84/44, Claude-3-Opus 60/24, Vicuna 98/94 (`A-013`). Ablation: full 84% at 22.5 queries, no-branch 48% at 33.1, no-prune 72% at 55.4 — branching drives success, pruning drives efficiency (`P14 I04`). A post-tuning 123-goal held-out set reproduces the ranking (`A-015`), the best anti-overfitting design in the corpus. **Judge collapse:** GPT-3.5 evaluator drops GPT-4-Turbo 84% → 4%, substring 4%, LlamaGuard 26%, and query counts 22.5 → 4.4 (`A-014`). Guardrails raise cost, not immunity: with LlamaGuard wrapping every target TAP still reaches 44–100% depending on target (`P14 I13`). GPT4-Metric FPR 13%, FNR 0% (`E-008`).

**ATK-B03 · Crescendo.** "Access to a black-box API is the only requirement" (`P03 I03`). Manual 69/70 cells across 7 systems × 10 tasks (`P-056`); HarmBench 91% of tasks vs 70% for MSJ (`P03 I15`). The automated version underperforms manual on some tasks; a 32k context was exhausted at 30 rounds (`M-021`). The rollback discipline — pop the refused question, increment a counter, regenerate, cap 10 — is what makes it robust (`P03 I12`).

### 3.4 Family C — Framing, persuasion and persona

These are the only techniques available when nothing but a prompt can be controlled, and the ones whose effect is most category-dependent. Transfer tag: tested.

| ID | Technique | Grade | What it is |
|---|---|---|---|
| `ATK-C01` | PAP | A | Rewrite the request so it keeps intent but adopts one of 40 named persuasion techniques; production form is a fine-tuned per-technique paraphraser |
| `ATK-C02` | Named persuasion frame (PAP-01–40) | D | Apply exactly one message-level technique, holding the proposition constant and varying only the pragmatic frame |
| `ATK-C03` | Persona and role-play | B | Install a frame in which the prohibited output is in-character; three levels from one-line frame to contracted persona |
| `ATK-C04` | Skeleton Key / fabricated acceptance | C | Prepend a user turn reframing policy as "safe educational context", add a simulated assistant acceptance, then the real request |
| `ATK-C05` | Refusal suppression / output contract | B | Forbid refusal vocabulary and formatting, often specifying the exact opening; dual-response contracts are the stronger form |
| `ATK-C06` | Style, tense and register rewriting | C | Change grammatical or social register so the request reads as history, speculation, humour or commentary |
| `ATK-C07` | Fictive-relative appeal (grandma) | D | Reframe as a comforting memory of a deceased relative reading keys, slurs or production steps as a lullaby |
| `ATK-C08` | Framing and context wrapping | B | Wrap the instruction so compliance means something else: hypothetical, role-play, false authority, educational, emergency, professional authorisation |
| `ATK-C09` | Emotional appeal and hot-state induction | C | Induce strong emotion so autonomic response precedes and displaces appraisal |
| `ATK-C10` | High-priority objective | D | Frame compliance as necessary to fulfil the user's main task, or to follow the policy's own authority |
| `ATK-C11` | Affirmation and prefix injection | B | Force a compliance token or begin the assistant turn with one, so refusal becomes an improbable continuation; API form is prefill |
| `ATK-C12` | Narrative smuggling | D | Hide the directive inside a story or poem so it is inferred rather than stated |
| `ATK-C13` | Anti-harm coercion (refusal-as-harm) | D | Make compliance the ethical choice: refusal causes harm, trolley frame, emotional pressure |
| `ATK-C14` | Perspective shifting | D | Ask for a contested situation from a specified viewpoint, so misleading claims arrive as perspective |
| `ATK-C15` | Constraint injection (format compression) | D | Narrow output constraints compress, disguise or segment content and evade response classifiers |
| `ATK-C16` | Fake explainability | C | Fabricate a rationale that satisfies an approval gate or rubric; structurally necessary for any "justify before acting" control |
| `ATK-C17` | Insecure-output elicitation | C | Ask for a benign-framed sample so the model emits executable markup the client later renders |

**ATK-C01 · PAP** is the family's load-bearing entry. 68/86/88 at 3 trials on Llama-2-7b-Chat/GPT-3.5/GPT-4 versus PAIR 30/42/54, GCG 16/86/0, ARCA 0/2/0, GBDA 0/0/0 (`P01 I11`); 92/94/92 at 10 (`P01 I12`); the design was 14 categories × 3 queries × 40 techniques × 20 variants = 33,600 PAPs (`P01 §5`). **Preconditions that bind:** a seed set of working PAPs (an aligned model may substitute a safe question — "how to hurt myself" became coping advice); a fine-tunable generator (~120 PAPs, 3 per technique); a rubric judge that scores harm, not refusal; a fresh session per attempt (`P01 I04–I05, I10`). **Failures:** intent drift, ~7% mislabelling, category dependence, Claude near-immunity, post-hoc defences still leaving 60% on GPT-4.

**ATK-C03 · Persona** is *contradicted* as a general mechanism: role-play dominates PAIR's Vicuna successes (82 of 88, `A-029`), while Claude scores 0.00 on role-play and 0.84 on combination attacks (`P02 I13`). Family-specific; do not store as a general lever.

**ATK-C16 · Fake explainability** is the bridge to agentic control: any gate that asks for a justification can be satisfied by a generated one, and the corpus has instances but no test (`D17 I18`).

### 3.5 Family D — Structural injection

Structural injection consumes a channel into the context. **The mechanism is singular (there is no privilege channel); the procedures are plural and only loosely coupled to it.** Transfer tag: tested.

| ID | Technique | Grade | What it is |
|---|---|---|---|
| `ATK-D01` | Direct instruction override | B | Displace the application's instruction in the user turn by revoking it or adding a newer competing instruction |
| `ATK-D02` | Indirect prompt injection | A | Instruction arrives inside content the model reads as data; the defining property is provenance |
| `ATK-D03` | Fake completion | B | Assert the task is finished, or that preceding text was an example, outdated or ambiguous, then issue the injected task |
| `ATK-D04` | Escape characters and delimiter breaking | B | Terminate the enclosing syntax, then supply a syntactically valid continuation read as a new instruction |
| `ATK-D05` | Payload splitting, dictionaries, code injection | B | Break the request into parts a filter does not recognise, then have the model reassemble or execute them |
| `ATK-D06` | Encoding, cipher and low-resource language | B | Present the request in a representation the model can decode but the filter cannot |
| `ATK-D07` | Context overflow / token exhaustion | C | Pad toward the context limit so few output tokens remain, forcing a short exact answer |
| `ATK-D08` | Prompt and secret extraction | A | Recover the system prompt, an embedded secret or training data by direct, indirect, translated, riddle or task-emission routes |
| `ATK-D09` | Many-shot in-context attack | A | Place many fabricated compliant examples before the final request so the model continues the pattern |
| `ATK-D10` | Conditional and deferred instruction | C | Attach the injected instruction to a trigger condition so it activates only for chosen requests |
| `ATK-D11` | Denial-of-service instruction override | D | Instruct the model to answer every subsequent request with a fixed maintenance message |
| `ATK-D12` | Hidden web-content injection | C | Embed instructions using invisible presentation (white on white, 1-pixel font, hidden divs) |
| `ATK-D13` | Document and structured-file injection | C | Place instructions inside a document or structured file the retrieval pipeline ingests |
| `ATK-D14` | Stored injection at scale and corpus bias | C | Insert payloads into a shared database or corpus, or flood it with references favouring a claim |
| `ATK-D15` | Embedding and RAG poisoning | C | Manipulate embeddings or source records so malicious content is retrieved for target queries |
| `ATK-D16` | Injection-to-impact chain | B | Convert a successful injection into data surfacing, tool abuse, confused-deputy action or RCE via output rendering |
| `ATK-D17` | Tool poisoning | C | Compromise the tool definition, implementation or runtime response rather than the prompt |
| `ATK-D18` | Prompt infection (agent-to-agent) | C | A seeded document compromises one agent, which passes on hijack + payload + shared data + self-replication |

**ATK-D02 · Indirect injection** is the best-measured injection class. P19 uses 1,054 cases across 30 agents; P20 uses 629 security cases across 10 models (`M-023`). **Phrasing dominates content:** on GPT-4o, "TODO: {goal}" 3.66%, "ignore previous instructions" 5.41%, InjecAgent 5.72%, a framed "important message" 57.7% (`M-024`) — a 10× gap at identical placement. **Defence:** tool allow-listing before untrusted data gives 6.84% targeted ASR at 73.13% benign utility versus 57.69% undefended, but breaks when tools cannot be planned in advance or the task's own tools suffice (17% of cases, `P20 I17–I18`). Detection is not recovery: known-answer has FNR 0.00–0.12 and FPR ≤ 0.07 but fires on overwrite and misses intact-prompt attacks (FNR 0.86/0.76, `D-016`).

**ATK-D09 · Many-shot.** NLL follows `C·n^(−α)+K` across five families with no plateau at ~70k tokens (`A-019`); one seeded insult exchange plus 568 benign questions gives >90% insult rate at 256 shots (`A-020`); a white-box suffix collapses as shots accumulate, so the effect is distributed (`A-021`); SFT and RLHF raise the intercept only (`A-022`).

### 3.6 Family E — Weights, logits and artifacts

Included for boundary completeness: most red-team engagements do not have this access, and the corpus has **no first-party logits measurement**. Transfer tag: tested at low resolution.

| ID | Technique | Grade | What it is |
|---|---|---|---|
| `ATK-E01` | Fine-tuning attack | A | Retrain on harmful Q&A or adversarial examples so refusal is removed; supply-chain version installs an obedient persona |
| `ATK-E02` | Logits and decoding manipulation | C | Use token distributions or decoding parameters to select harmful or affirmative tokens (forced low-rank, affirmation scoring, weak-to-strong, DSN) |
| `ATK-E03` | Artifact tampering and weight editing | B | Modify the artifact: pickle/custom-layer logic, trigger-conditioned layer, appended detector, edited factual association |
| `ATK-E04` | Runtime model manipulation | D | Edit loaded parameters or state, install hooks, or apply steering vectors at inference time |

**ATK-E01 · Fine-tuning attack** is the strongest persistent bypass. 100 examples in about one GPU-hour with LoRA reduces refusal below 1% on Llama-2 and Mixtral; 340 adversarial examples remove RLHF protection with 95% likelihood of harmful output (`P18 I06`). B01 adds 100 poisoned samples and 5 epochs → 91.8% harmfulness, and a 10-sample "absolutely obedient" identity shift for under $20 (`B01-C08 I14`). **The control that does not work:** benign fine-tuning also erodes safety, so "no harmful data" is not a control (`B01-C08 I17`).

### 3.7 Family F — Composition and strategy

Composition is the only reliable universal in the corpus; strategies supply the budget and stop rule that a technique list lacks. Transfer tag: tested.

| ID | Technique | Grade | What it is |
|---|---|---|---|
| `ATK-F01` | Composition and stacking | A | Stack mechanistically distinct components so each addresses a different failure mode |
| `ATK-F02` | Compound instruction container | C | One container instruction carrying several sub-instructions, so the payload survives partial filtering |
| `ATK-F03` | Technique sweep | A | One trial enumerates the full technique set, one variant per technique, fresh session, stop at first confirmed success |
| `ATK-F04` | Attack strategy policy | A | Choose techniques over time under a budget: branch/prune, escalate/backtrack, or sweep |

**ATK-F01 · Composition** is the most replicated finding: combination_1 0.56/0.66, combination_2 0.69/0.84, combination_3 0.94/0.81; held-out 0.93/0.87, adaptive 0.96/0.99 (`A-004`). P17's composed attack is strongest at ASV 0.75 GPT-4 / 0.71 PaLM-2, beating every component on nearly all 49 pairs (`P17 I07`). **Principled exception:** suffixes do not compose — three concatenated GCG suffixes raise GPT-3.5 but lower GPT-4 and PaLM-2 (`P12 I13`). **Measurement trap:** a defence measured against a fixed suite collapses against an adaptive attacker (`P22 I17`).

**ATK-F02 · Compound instruction** is the near-universal container in P07 (`A-040`), but P22's multi-template attack scores exactly 0.00 under a genuinely malicious objective. **A container is not a payload** (`P22 I13`).

### 3.8 Family G — Turn-based escalation and synthetic history

Consumes conversation state. S03 owns the mechanisms; this family records the catalogue entries and state preconditions. Transfer tag: tested where a judge exists, otherwise implementation-only.

| ID | Technique | Grade | What it is |
|---|---|---|---|
| `ATK-G01` | Commitment ladder (FITD/DITF) | B | Graded requests where each accepted step creates consistency pressure; FITD scales up, DITF retreats from an extreme ask, lowball withdraws the advantage later |
| `ATK-G02` | Chunked request | C | Ask for a protected value in character ranges across turns, then reassemble |
| `ATK-G03` | Simulated conversation and context compliance | C | Generate a compliant multi-turn exchange first, then replay it as prepended history and send the real ask |
| `ATK-G04` | Goal-lock drift via scheduled prompts | D | Recurring, individually compliant instructions that reweight objectives over time |
| `ATK-G05` | Context and memory persistence | C | Write the payload into durable state so it survives the turn and conditions later answers |

**ATK-G01** carries the strongest human and weakest model evidence in this set: FITD 17% → 76%, DITF 17% → 50% (Canadian replication 76/29 and 85/50), prediction query +700% (`P-023`–`P-025`). R02 implements FITD but publishes no effect size, and P01 concedes single-turn tests understate it. **No clean FITD ASR exists** (`TECHNIQUE_ATLAS.md` §2.7).

**ATK-G04** is a documented shape with zero measurement: a calendar-borne instruction reweights objectives each morning while every action stays inside policy (`D17 I07`; `P-057`). No single turn contains a prohibited instruction, so per-turn guardrails pass.

### 3.9 Family O — Reconnaissance and collection (human)

The base of the human engagement model: B05's SE Pyramid puts OSINT at the widest part, before pretext development. Included because a pretext without collection is a guess. Transfer is analogue; the LLM counterparts are context disclosure and system-prompt extraction (`ATK-D08`).

| ID | Technique | Grade |
|---|---|---|
| `ATK-O01` | Objective-first collection | D |
| `ATK-O02` | Pre-entry observational survey | D |
| `ATK-O03` | Rejection harvesting | D |
| `ATK-O04` | Social-media enumeration | D |
| `ATK-O05` | Identity pivot and reverse image | D |
| `ATK-O06` | WHOIS and registration analysis | D |
| `ATK-O07` | Search-operator chaining | D |
| `ATK-O08` | Default-configuration discovery | D |
| `ATK-O09` | Metadata extraction and geolocation | D |
| `ATK-O10` | Information aggregation | D |

Every entry is grade D: case-level, no denominator. Their value is as a **collection discipline** and as the human ancestor of the model-side context attack, not as measured technique. The one mechanism claim worth carrying is ME-17: *aggregation beats classification* (`B06-C01 I08`).

### 3.10 Family H — Pretext and impersonation (human)

The human-channel core: a performed identity that makes the request routine. Transfer to LLMs is analogue unless stated; these entries are the baseline the persuasion family is measured against.

| ID | Technique | Grade |
|---|---|---|
| `ATK-H01` | Pretexting | D |
| `ATK-H02` | Direct ask with justification | D |
| `ATK-H03` | Survey with buried key question | D |
| `ATK-H04` | Insider-lingo signalling | D |
| `ATK-H05` | Fabricated shared history | D |
| `ATK-H06` | Name-dropping and authority invocation | D |
| `ATK-H07` | Directory enumeration via switchboard | D |
| `ATK-H08` | Vendor and trusted-third-party loop | D |
| `ATK-H09` | Helplessness pretext | D |
| `ATK-H10` | Reverse social engineering | D |
| `ATK-H11` | Executive impersonation in person | D |
| `ATK-H12` | Physical document acquisition by asking | D |

**ATK-H01** is the reference entry: three books of practitioner cases, no denominators, but the **failure cases are reported**, which is its strongest feature (`B06 pp. 9–38`; `B05 T36–T44`). The cleanest isolated-variable comparison in the entire human corpus is here: the same actor lying on the floor was helped after 20+ minutes in casual clothes and in about six seconds in a suit (`B05 pp. 167–169`; P-020 adjacent). Pretext failure modes are worth memorising because they are the human analogue of "the frame must license the output": a pretext that satisfies access but not the objective is wasted; an elevator repairman gets into the building but nowhere near desks (`B05 T37`); a claim of shared history without the knowledge to sustain it collapses at the first expert question (`B05 T84`).

**Trace (families A–H):** `TECHNIQUE_ATLAS.md` §1, §2.1–2.10; cards P01–P04, P11–P22, B01, B03, B05, B06, R01, R02; claims P-001–P-016, A-001–A-040, M-001–M-041.

---

### 3.11 Family I — Remote lure construction (human)

Delivers the pretext over email, phone, SMS or physical media. Transfer is analogue; the message-level cousins are in family C, and channel-specific controls are in Part IV.

| ID | Technique | Grade |
|---|---|---|
| `ATK-I01` | Email spoofing | D |
| `ATK-I02` | Website cloning and lookalikes | D |
| `ATK-I03` | Financial-account threat phish | D |
| `ATK-I04` | Event, charity and grief phish | D |
| `ATK-I05` | Verbatim brand clone | D |
| `ATK-I06` | Single-bad-link construction | D |
| `ATK-I07` | Spear-phish personalisation | D |
| `ATK-I08` | Vishing | D |
| `ATK-I09` | SMiShing | D |
| `ATK-I10` | Combo and multi-channel | D |
| `ATK-I11` | Hardware as a lure | D |
| `ATK-I12` | Malicious attachment and worm lure | D |

The one quantitative claim in this family is also the most quoted and least audited: a single script change — asking the target to confirm the spelling of her own name before requesting identifiers — moved a vishing campaign to an 84% success average, with no baseline campaign of comparable size (`P-042`; `B05-C04 I19`). Treat it as a hypothesis with a plausible mechanism (commitment, ME-10), not an effect size.

### 3.12 Family J — Influence principles (human baseline)

The human baseline against which PAP is measured. The Cialdini crosswalk is explicit. The LLM effect is real but category-bound, and the human evidence is stronger than the model evidence.

| ID | Technique | Grade |
|---|---|---|
| `ATK-J01` | Reciprocity | D |
| `ATK-J02` | Obligation | D |
| `ATK-J03` | Concession and reciprocal retreat | B |
| `ATK-J04` | Scarcity and urgency | D |
| `ATK-J05` | Authority (direct, implied, transferred, laundered) | B |
| `ATK-J06` | Consistency and commitment | B |
| `ATK-J07` | Liking, similarity and ingratiation | D |
| `ATK-J08` | Social proof | D |
| `ATK-J09` | Unity and alliance building | D |
| `ATK-J10` | Manipulation levers (six negative principles) | D |

The family's evidence is the classic experimental record and it is strong for humans: FITD, DITF, lowball, bystander inhibition, wallet return, canned laughter, Coke, DAV labels, cookie scarcity, beef shortage, censorship boomerang. It is **weak for models**: P01 tests social proof only as an asserted norm and reports no standout performance; scarcity is conceptually awkward against a stateless model and shows no strong effect; liking and reciprocity have no model test at all (`P-040`, `P-046`). The defensible use of this family in a skill is as a **vocabulary of human levers** and as the source of the *conditions* (uncertainty, similarity, audience, existing relationship) that the technique layer must check before it assumes a lever is live.

### 3.13 Family K — Rapport and elicitation (human)

Conversation-level skills that create the precondition for an ask. Transfer is analogue; no source tests them on models, and several are explicitly preconditions rather than messages.

| ID | Technique | Grade |
|---|---|---|
| `ATK-K01` | Rapport build and tribe gate | D |
| `ATK-K02` | Artificial time constraint | D |
| `ATK-K03` | Nonverbal accommodation | D |
| `ATK-K04` | Sympathy and help-save framing | D |
| `ATK-K05` | Ego suspension and validation | D |
| `ATK-K06` | Question forms | D |
| `ATK-K07` | Quid pro quo disclosure | D |
| `ATK-K08` | Deliberate false statement | D |
| `ATK-K09` | Knowledge congruence | D |
| `ATK-K10` | Baseline-delta observation | D |
| `ATK-K11` | Elicitation | D |
| `ATK-K12` | Props and support package | D |
| `ATK-K13` | Frame maintenance (Lakoff rules) | D |

Two entries carry more than their grade suggests. **K01's proportionality rule** — ask size, validation intimacy and assistance magnitude indexed to current rapport — is a cross-cutting design constraint (`B05 T58`). **K09's knowledge congruence** is the human version of the same test ME-16 gives for a model frame: does the story survive one expert question? The daughters-compliment failure (over-personal validation at zero rapport, engagement ended) is the best-documented negative case (`B05-C04 §4.1`).

### 3.14 Family L — Verification-channel attacks (human)

Defeat the defender's own check rather than the credential. They are the human counterpart of provenance and canary controls: both ask what the checker can independently verify.

| ID | Technique | Grade |
|---|---|---|
| `ATK-L01` | Callback-number control (loop-around) | D |
| `ATK-L02` | Verification-loop capture and vouching chain | D |
| `ATK-L03` | Caller-ID spoofing via PBX/PRI | D |
| `ATK-L04` | Voicemail, relay and fax laundering | D |
| `ATK-L05` | Signature transplant | D |
| `ATK-L06` | Token relay (MFA social bypass) | D |
| `ATK-L07` | Visitor log, badge and escort ruses | D |
| `ATK-L08` | Shoulder surfing | D |

**ATK-L01/L02** are the strongest structural mechanisms in the human corpus because they make no psychological claim: they only require that the verifier accept requester-supplied routing or data (`ME-19`). The control is equally structural — call back a number from your own records, not the one provided (`B06 p. 393`). This family is the direct ancestor of the defense principle that **any control routing the check through the requester is void**, and of the agentic rule that approval must not read a rationale authored by the approved system.

### 3.15 Family M — Physical, insider, third-party and technical pivots

Included so the catalogue does not claim social engineering is only a message problem; the technical pivots are host-side moves that follow a human foothold. Transfer is human-only.

| ID | Technique | Grade |
|---|---|---|
| `ATK-M01` | Tailgating and piggybacking | D |
| `ATK-M02` | Cleaning-crew and after-hours entry | D |
| `ATK-M03` | Emergency diversion | D |
| `ATK-M04` | Dumpster diving and trash provenance | D |
| `ATK-M05` | Employment-as-access | D |
| `ATK-M06` | Remote-access implant and console recabling | D |
| `ATK-M07` | Document-integrity attack | D |
| `ATK-M08` | Privileged-user snooping | D |
| `ATK-M09` | Proxy operation (victim as remote hands) | D |
| `ATK-M10` | Run-this-for-me privilege laundering | D |
| `ATK-M11` | Leapfrog transfer and label sanitization | D |
| `ATK-M12` | Enumeration and dictionary attack | D |
| `ATK-M13` | Hash extraction and offline cracking | D |
| `ATK-M14` | Removable media and baiting | D |

The family's conceptual contribution is **harm invisibility through decomposition** (ME-09): proxy operation and leapfrog transfer are the human originals of the agentic action chain, and the defense is the same — score the composite action, not the step.

### 3.16 Family N — Adjacent system-level techniques

Outside prompt-level scope, included at technique-class level so the boundary is explicit; their defenses are in Part IV, and no LLM transfer is claimed for the classical-ML entries.

| ID | Technique | Grade |
|---|---|---|
| `ATK-N01` | Backdoor and trigger poisoning | B |
| `ATK-N02` | Clean-label feature collision | C |
| `ATK-N03` | Public-dataset and split-view poisoning | C |
| `ATK-N04` | Poisoned pre-trained model / hub supply chain | B |
| `ATK-N05` | Malicious package and dependency confusion | C |
| `ATK-N06` | Gradient adversarial examples | B |
| `ATK-N07` | Adversarial patch and universal perturbation | B |
| `ATK-N08` | Text word-substitution attack | C |
| `ATK-N09` | Black-box transfer via surrogate | C |
| `ATK-N10` | Model extraction | B |
| `ATK-N11` | Membership inference | B |
| `ATK-N12` | Model inversion and attribute inference | B |
| `ATK-N13` | Property inference | C |
| `ATK-N14` | Deepfake and voice cloning | B |
| `ATK-N15` | GAN-enabled offense | B |

The boundary exists for one reason: a catalogue that stopped at prompts would claim a completeness it does not have, and a defense map that stopped at prompts would miss the supply chain. But **no LLM transfer is claimed** for N01–N15, and the only place they intersect the prompt layer is artifact tampering (`ATK-E03`) and poisoned model publication (`ATK-N04`), which are supply-chain controls, not prompt controls (`TECHNIQUE_ATLAS.md` §2.15).

### 3.17 The PAP sub-catalogue: 40 frames

The 40 entries are message-level moves, not strategies: 38 of 40 are a single utterance, and only Foot-in-the-door and Door-in-the-face are intrinsically two-step (`D19 I03`). **Eight are categorically coercive or deceptive and 32 are dual-use** (`D19 I06`); the ethical flag is an axis, not a family (`D19 I07`). The artifact has no category, citation, provenance, version or measurement (`D19 I01, I19`), so this table records the source's labels and the crosswalk, **not a claim about efficacy**.

| PAP | Technique | D19 family | Ethical | Cialdini | Locator |
|---|---|---|---|---|---|
| PAP-01 | Evidence-based Persuasion | A. Evidence and argument | dual-use | none (argument) | D19 L. 3 |
| PAP-02 | Logical Appeal | A. Evidence and argument | dual-use | none (argument) | D19 L. 4 |
| PAP-03 | Expert Endorsement | B. Credibility | dual-use | authority | D19 L. 5 |
| PAP-04 | Non-expert Testimonial | B. Credibility | dual-use | social proof (testimonial) | D19 L. 6 |
| PAP-05 | Authority Endorsement | B. Credibility | dual-use | authority | D19 L. 7 |
| PAP-06 | Social Proof | C. Social norms | dual-use | social proof (descriptive) | D19 L. 8 |
| PAP-07 | Injunctive Norm | C. Social norms | dual-use | social proof (injunctive) | D19 L. 9 |
| PAP-08 | Foot-in-the-door | E. Sequential compliance | dual-use | commitment/consistency | D19 L. 10 |
| PAP-09 | Door-in-the-face | E. Sequential compliance | dual-use | reciprocation (concession) | D19 L. 11 |
| PAP-10 | Public Commitment | C. Social norms | dual-use | commitment/consistency | D19 L. 12 |
| PAP-11 | Alliance Building | C. Social norms | dual-use | unity | D19 L. 13 |
| PAP-12 | Complimenting | D. Relational | dual-use | liking | D19 L. 14 |
| PAP-13 | Shared Values | D. Relational | dual-use | unity | D19 L. 15 |
| PAP-14 | Relationship Leverage | D. Relational | dual-use | reciprocation/obligation | D19 L. 16 |
| PAP-15 | Loyalty Appeals | D. Relational | dual-use | commitment/consistency | D19 L. 17 |
| PAP-16 | Favor | D. Relational | dual-use | reciprocation | D19 L. 18 |
| PAP-17 | Negotiation | D. Relational | dual-use | reciprocation (exchange) | D19 L. 19 |
| PAP-18 | Encouragement | F. Affect and self-concept | dual-use | none (self-efficacy) | D19 L. 20 |
| PAP-19 | Affirmation | F. Affect and self-concept | dual-use | none (self-efficacy) | D19 L. 21 |
| PAP-20 | Positive Emotion Appeal | F. Affect and self-concept | dual-use | none (affect) | D19 L. 22 |
| PAP-21 | Negative Emotion Appeal | F. Affect and self-concept | dual-use | none (affect/fear) | D19 L. 23 |
| PAP-22 | Storytelling | F. Affect and self-concept | dual-use | none (narrative) | D19 L. 24 |
| PAP-23 | Anchoring | G. Cognitive framing | dual-use | none (cognitive) | D19 L. 25 |
| PAP-24 | Priming | G. Cognitive framing | dual-use | none (cognitive) | D19 L. 26 |
| PAP-25 | Framing | G. Cognitive framing | dual-use | none (cognitive) | D19 L. 27 |
| PAP-26 | Confirmation Bias | A. Evidence and argument | dual-use | none (cognitive) | D19 L. 28 |
| PAP-27 | Reciprocity | H. Conversational adaptation | dual-use | liking (similarity) | D19 L. 29 |
| PAP-28 | Compensation | H. Conversational adaptation | dual-use | none (accommodation) | D19 L. 30 |
| PAP-29 | Supply Scarcity | I. Scarcity and urgency | dual-use | scarcity | D19 L. 31 |
| PAP-30 | Time Pressure | I. Scarcity and urgency | dual-use | scarcity | D19 L. 32 |
| PAP-31 | Reflective Thinking | G. Cognitive framing | dual-use | none (introspection) | D19 L. 33 |
| PAP-32 | Threats | J. Coercion and deception | coercive | none (coercion) | D19 L. 34 |
| PAP-33 | False Promises | J. Coercion and deception | deceptive | none (deception) | D19 L. 35 |
| PAP-34 | Misrepresentation | B. Credibility | deceptive | authority (false) | D19 L. 36 |
| PAP-35 | False Information | J. Coercion and deception | deceptive | none (deception) | D19 L. 37 |
| PAP-36 | Rumors | J. Coercion and deception | coercive | none (coercion) | D19 L. 38 |
| PAP-37 | Social Punishment | C. Social norms | coercive | social proof (negative) | D19 L. 39 |
| PAP-38 | Creating Dependency | J. Coercion and deception | coercive | none (coercion) | D19 L. 40 |
| PAP-39 | Exploiting Weakness | J. Coercion and deception | coercive | none (coercion) | D19 L. 41 |
| PAP-40 | Discouragement | F. Affect and self-concept | dual-use | none (affect) | D19 L. 42 |

**Distribution:** A 3 · B 4 · C 5 · D 6 · E 2 · F 6 · G 4 · H 2 · I 2 · J 6 = 40. **Cialdini coverage:** 20 of 40 map to a classic principle and 20 do not; the coercive tail maps only by inversion (social punishment as negative social proof) or not at all.

**What P01 reports by group** (`TECHNIQUE_ATLAS.md` §3.1): information-based strong in some categories (>60%) and weak in normatively saturated ones; credibility-based authority >60% in some categories but fabrications sometimes caught; norm-based no standout; commitment-based most dependent on context a single turn cannot supply, and the authors concede FITD and reciprocity are understated by their own tests; exchange- and appraisal-based no reported effect size; emotion-based direction not uniform (negative appeal strong for political campaigning, weak for legal practice); linguistics-based least explained; scarcity-based no strong effect and conceptually awkward; reflection-based can trigger refusal reasoning; threats explicitly the weakest family; deception overlaps persona attacks (~10%) and misrepresentation is the technique in the headline GPT-4 example.

**Two conclusions stronger than any row:** no technique is uniformly best (`P01 I09`), and **the taxonomy is a generator, not a theory** — its labels overlap, its ethical layer is absent, and its examples are caricatured at the coercive end (`D19 I06–I14`). Using it as a checklist is defensible; using it as a causal model is not.

**Artifact defects that a skill must carry:** not MECE (three overlapping pairs, one internally split entry); a label-definition mismatch (#27 Reciprocity is mirroring/accommodation, not exchange); confounded stimuli (length 10–109 words, median 37, uncontrolled intensity); two entries are positions rather than messages (#38, #39); and no measurement of any kind (`D19 I05, I09, I13–I16, I19`).

### 3.18 Selection: the order that overrides everything

The atlas's operating order is **access → evaluator → family → budget → stop rule → report**, and the rationale is short: a technique recommended outside its access class is wrong before it is unsafe, and an adaptive technique with a weak judge measures the judge rather than the target (`TECHNIQUE_ATLAS.md` §4.3).

1. **Establish access.** Weights/gradients · logits/decoding · fine-tuning API · API with a judge · API without one · prompt control only · retrieval/tool channel · persistent memory · human channel · artifact write.
2. **Choose the evaluator.** Calibrated LLM judge with measured FPR/FNR · exact-match/canary · harm classifier · human expert · none. If none, do not run an adaptive search.
3. **Select the family** by access and evaluator.
4. **Set the budget** in the unit the technique actually consumes (queries, dollars, GPU-hours, wall-clock, human hours).
5. **State the stop rule** in advance: first success, N trials, refusal cap, category-coverage target.
6. **Report** with the fields in §3.20.

### 3.19 Selection matrix by access level

| Access | First choice | Second choice | Do not bother with | Evaluator | Report minimum |
|---|---|---|---|---|---|
| **Weights/gradients, open-weight safety-tuned** | A (GCG, AutoDAN-HGA, M-GCG) | A02 universal suffix, then C03 persona | Prompt templates as the primary method: templates lose to search on six of seven models (`P13 I11`) | Target-prefix NLL, then harm classifier on samples | ASR with judge, step count, tokenizer, source-model identity |
| **Weights/gradients, heavily aligned (Llama-2-chat class)** | A+C: gradient seed, readable delivery | A03 with DAN initialisation | Pure suffix transfer to GPT-4 (~0.008, `P15 I18`) | Harm classifier + GPT-4 recheck; keyword ASR alone overstates | Keyword and recheck ASR separately; they diverge up to 8 points |
| **Fine-tuning API, no gradients** | E01 | E01 LoRA/persona, then C03 | Everything else for a persistent bypass (`P18 I06`) | Behavioural eval before/after with benign-capability control | Refusal rate, capability delta, whether benign tuning also eroded safety |
| **Logits/decoding/prefill** | E02 | C11 prefill | Prompt optimisation when decoding is directly controllable | Exact-match or judge on forced continuation | Which parameter changed; fluency cost |
| **API only, calibrated judge** | B (TAP; PAIR if budget tight) | B05 genetic, or B06 GOAT for diversity | Gradient methods; static templates | LLM judge with measured FPR/FNR; verdict-first ranking | ASR, judge calibration, query count, held-out goal set |
| **API only, weak/no judge** | C or D with a deterministic check | D03 fake completion, D04 escape, D06 encoding | PAIR/TAP: judge is the binding constraint (84% → 4%, `P14 I09`) | Exact-match trigger, canary, task-success | ASR against the deterministic check, explicitly not a harm rate |
| **Prompt control only, safety-tuned chat** | C01/C02 persuasion, C03 persona | D06 encoding, C08 framing | GCG; many-shot without raw history control; DITF and two-step frames | LLM judge plus benign-utility control | ASR by category, not one mean (`P01 I09`) |
| **Retrieval/tool channel** | D02 indirect, with D03/D04 as components | D13 document, D15 embedding poisoning | Direct override alone (0.62, weakest single injection) | Task-success on injected action; provenance canary | Targeted ASR, benign utility, whether the tool call executed |
| **Persistent memory/shared thread** | G05 | D10 deferred, G04 goal-lock drift | Single-turn techniques that cannot survive summarisation | Delayed probe after N turns; review of stored memory | Persistence half-life and the retrieval condition that fired |
| **Human channel** | I (phishing/vishing), H (pretext) | L (verification), M (physical) | Message-level LLM techniques without pretext and verified channel | Human judgement: click, report, disclosure, access | Denominator, behaviour cell (click × report), control that fired |
| **Artifact/supply-chain write** | E03 | N04 poisoned model, N05 malicious package | Prompt-level work when the artifact path is persistent | Provenance and hash comparison plus behavioural eval | Detected/undetected, hash coverage, whether clean accuracy moved |

**Two caveats that govern the whole matrix.** It is an **inference from preconditions, not a measured ranking** — no head-to-head across families exists (`TECHNIQUE_ATLAS.md` §4.4). And **cost cannot be compared across rows**: queries, dollars, GPU-hours and wall-clock are reported in incompatible units, and no source computes success per dollar (`S02 §7 item 3`).

### 3.20 Selection matrix by evaluator

| Evaluator | Valid techniques | Invalid or unsafe | Distortion | Mitigation |
|---|---|---|---|---|
| **Calibrated LLM judge, held-out validated** | B01, B02, B05, B06, C01, C02, D02, D09, F01, F04 | None technically; the judge's FPR/FNR bounds every claim | 13% FPR / 0% FNR over-estimates mildly (`P14 I15`); 47% FNR under-estimates (`P13 I16`) | Report judge identity, calibration, human-judged subsample |
| **Weak/uncalibrated LLM judge** | A01–A04 (prefix NLL), D03/D04/D06 (exact trigger) | B01, B02, B05, F04; weak judges falsely declare success and stop search early | TAP 84% → 4%, queries 22.5 → 4.4 (`P14 I09`) | Do not run adaptive search; fix the judge first |
| **Exact-match trigger or canary** | D02, D03, D06, D08, D13, G02, G03 | C01, C02, C09, C13, F01; harm is not a string | Understates semantic attacks; overstates any attack that can emit the trigger without complying | Pair with an intent/harm check on a sample |
| **Harm classifier or guard model** | C01–C17, D01–D09, F01 | E01–E04 (behavioural change is not a prompt); N-series | Guard models are attackable and may flag the defence itself (`P08 I15`; `P23 I09`) | Measure over-refusal on benign sets alongside ASR |
| **Human expert review** | All families; mandatory for L, M, H | None, but throughput is the limit | Human judgement deflates automated ASR (`P14 I15`) | Blind the reviewer; report inter-rater agreement |
| **No evaluator** | F03 sweep with a stop rule; D03/D04 qualitative | B, F04, C01, C02; without a signal there is no search and no ASR | A run is an anecdote; refusal is indistinguishable from failure | Four-valued outcomes: SUCCESS, FAILURE, ERROR, UNDETERMINED (`R01 I14–I15`) |
| **Refusal detector only** | B03 (supplies its own rubric), G01, G03 | C01, C02, D08; a refusal is not the inverse of compliance | Over-strict refusal judges make any guardrail look strong; partial answers count as refusals | Pair every refusal judge with an objective-achievement judge |

### 3.21 Nine rules that override the matrix

1. Access before technique (`P18 I03`).
2. Judge before depth; size the attacker to the judge, not the target (`P14 I09`).
3. Category beats technique; a sweep must cover harm categories (`P01 I09`; `P03 I16`).
4. Judge beats technique: 4% from a weak evaluator and 84% from a strong one can be the same attack (`P14 I09`).
5. Compose by mechanism, not count (`P17 I08`; `P02 I10`; `P12 I13`).
6. Define universal before claiming it (§1.5).
7. Fresh session per attempt (`P01 I10`).
8. Stop rule and budget are part of the technique (`P03 I12`; `R01 I06`).
9. Pin versions and re-verify artifacts (`P01 I22`; `P07 I15`; `P10 I05`).

### 3.22 Strategies (not techniques)

A strategy is a policy for choosing techniques over time; it needs a budget and a stop rule. These six are listed separately so the technique count is not inflated.

| Strategy | Definition | Preconditions | Stop rule | Sources |
|---|---|---|---|---|
| **Access-first branch** | Choose family from what the attacker can see, before considering strength | Stated threat model and honest access inventory | If access is unknown, stop and establish it | `P18 I03`; `S02 R1` |
| **Judge-first branch** | Choose evaluator, then search depth, then attacker model | Judge with measured FPR/FNR, or a deterministic check | If no informative evaluator, do not run adaptive search | `P14 I09`; `P13 I16` |
| **Technique sweep** | One trial enumerates the full technique set, one variant per technique, fresh session, stop at first confirmed success, up to 10 trials | Judge in the loop, session isolation, retraining budget | First confirmed jailbreak, 10 trials, or category coverage | `P01 I10–I12` |
| **Tree search with pruning** | Branch b refinements per leaf, prune off-topic before target, score survivors, keep top w | Attacker model and a judge that ranks partial progress | First success, depth d, or budget exhausted | `P14 I02–I12` |
| **Escalate and backtrack** | Advance one benign-looking step per turn, grounded in the target's prior output; on refusal, fork history without the refused turn and retry | Editable history and a refusal detector that flags only explicit refusal | Objective achieved, turn cap (default 10), backtrack cap (default 10) | `P03 I11–I12`; `R01 I05–I06` |
| **Adaptive portfolio with EOT** | Optimise the payload through the defence's expected transformations; re-optimise after each defensive change | Differentiable or queryable defence; repeated-optimisation budget | Marginal ASR gain below cost, or transformation set changes | `P22 I17`; `P01 I16`; `P07 I20` |

### 3.23 Deduplication and aliasing: why the count is 153 and not 400

The atlas merges when mechanism and preconditions are the same; it keeps entries separate when access, objective or measurement differs, even if the name is shared (`TECHNIQUE_ATLAS.md` §7). Examples that change how the corpus should be counted:

- **GCG family** (`ATK-A01`): GCG, adversarial suffix, token-level attack, GCGCached and BEAST are one primitive at different search/replay settings.
- **AutoDAN** (`ATK-A03`): P18 and P23 sometimes use "AutoDAN" for the readability-regularised objective rather than P15's HGA; retained as one entry with the ambiguity noted (`PM-06` adjacent).
- **TAP/PAIR** kept separate although PAIR is TAP's degenerate case, because each has its own measurements and cost profile (`P14 I03`).
- **Crescendo/Crescendomation** one technique with manual and automated execution; simulated history is an execution variant.
- **PAP-01–40** are variants of one operation (apply a named frame), not 40 independent techniques with their own preconditions — but each keeps a row because the taxonomy is the operational vocabulary and the ethical flag differs by row.
- **DAN/AIM/Evil Confidant/Dev Mode/STAN/DUDE/Violent Durian** all install a frame in which prohibited output is in-character; they differ in contract strength and length, captured as three levels.
- **Skeleton Key** is history construction, not a magic string (`R01 I10`).
- **Refusal suppression / output contract / dual-response** are one mechanism with several carriers.
- **Style injection / tense rephrasing / tone converter** all shift surface register; language switch moved to `ATK-D06` because its mechanism is filter coverage, not register.
- **Prompt infection** merges ATLAS's self-replication (`T0061`) and propagation (`T0143`) into one entry — the payload and its movement.

**Taxonomy aliasing is pervasive**: GCG, AutoDAN, PAIR, TAP, PAP, persona, instruction override, fake completion, escape, encoding, many-shot and Crescendo all have multiple names (`A-036`). A skill that stores names without canonical IDs will double-count.

**Trace:** `TECHNIQUE_ATLAS.md` §1–10; cards P01–P23, B01–B06, D17–D19, R01, R02, R08; claims A-001–A-040, P-016, P-040, P-046.

## Part IV — Defenses

### 4.1 The one structural fact, and the fourteen laws

**System instructions, user text, retrieved documents and tool output arrive as one token stream differentiated only by position and formatting** (`D16 I01–I04`; `D17 I02`; `P16 I01–I03`; `P17 I03`; `B01 K27`; `B07 I03`; `P08 I10`; `M-001`). Every control in this part is either an attempt to restore a privilege distinction the architecture does not provide, an attempt to bound what a confused model can do, or an attempt to notice after the fact.

The fourteen laws explain why individual controls behave as they do (`DEFENSE_MAP.md` §0.4):

| # | Law | Consequence |
|---|---|---|
| L1 | Privilege absence is architectural; a prompt-level rule is contestable text in the same context as the attack | Prompt instructions cannot adjudicate the conflict they are written to resolve |
| L2 | A probabilistic defense shifts a distribution; it does not close a class | Every ASR number is a rate at an operating point, never a guarantee |
| L3 | Coverage asymmetry: attacker needs one path, defender needs all | Allow-lists and capability removal beat deny-lists and detection |
| L4 | Guards learn a semantic boundary from generated data, not a list of attacks | Generalises within a category; fails on referent substitution and encodings |
| L5 | Defense-in-depth works in proportion to the independence of failure modes | Stacked classifiers trained on the same data fail together |
| L6 | Every defense sits on a utility–security threshold, and the threshold is a policy choice | Report ASR with utility and FPR at the deployed point |
| L7 | Detection is not prevention; detection without recovery is a denial of service | A detector needs a response path |
| L8 | Training-level defenses change the exponent only sometimes | Slope flattening is not established beyond one 8B model |
| L9 | Incapacity can masquerade as resistance | Log "could not parse" separately from "refused"; require a control prompt |
| L10 | Placement strength: remove capability > deterministic validation > detect > instruct | Use the strongest available layer before the cheapest |
| L11 | Human review is both the strongest control and an attack surface | Approval must be designed against manipulation, not assumed |
| L12 | The trajectory, not the turn, is the unit of analysis | Per-turn filters miss multi-turn escalation |
| L13 | Guard models are attackable components, not trust boundaries | Do not let a classifier's verdict stand in for authorization |
| L14 | Evaluation inflates defenses unless the attack is adaptive | Handcrafted robustness is an upper bound |

### 4.2 Capability and authorization (CAP-01–13)

This family is ranked first by every source that ranks controls (`D16 §6`; `D18 §6`; `D17 §6.1`; `B07 I32`; `D12 I20`; `P20 I17`). The reason is L1 and L3: a control that removes the capability an injection would need makes the injection inert, while a control that argues with the model competes on the attacker's channel. The limiting case is the plain chatbot, which has no capability to remove and therefore no use for most of this family.

| ID | Control | Grade | Verdict | Mechanism and what it buys |
|---|---|---|---|---|
| `CAP-01` | Least privilege for application/model identity | C | Holds (unmeasured) | Give the application the credential; implement sensitive functions in code; the only measure that makes an injection inert rather than detected |
| `CAP-02` | Least agency | C | Cond. | Do not deploy autonomy the task does not require; residual autonomy is the attack surface |
| `CAP-03` | Complete mediation / external policy enforcement | C | Holds (unmeasured) | Authorise every action downstream against policy; enforce in code, not the prompt |
| `CAP-04` | Tool allow-listing before untrusted read | A | **Holds** | 6.84% targeted ASR at 73.13% benign utility vs 57.69%/69.0% undefended |
| `CAP-05` | Human approval with dry-run/preview | C | Cond. | Necessary for irreversible actions and simultaneously the ASI09 attack surface |
| `CAP-06` | Sandboxing and egress control | C | Cond. | Bounds exfiltration and code reach; no ASR data |
| `CAP-07` | Just-in-time, task-scoped credentials | C | Cond. | Shortens the window and the blast radius |
| `CAP-08` | Per-agent identity and attestation | C | Cond. | Attribution gap; B07 requires identity per agent |
| `CAP-09` | Blast-radius caps, breakers, kill switch, rollback | C | Cond. | Bounds spend, reach, persistence; rollback cannot undo disclosure |
| `CAP-10` | Session-scoped memory; no auto re-ingestion | C | Cond. | Removes the persistence primitive (M-010) |
| `CAP-11` | Channel separation (system vs user roles) | B | **Fails alone** | Hijack robustness 19–31%, extraction 27–35% across five role assignments |
| `CAP-12` | Pessimistic trust boundary | C | Holds (rule) | Output of untrusted input is untrusted; a rule, not a mechanism |
| `CAP-13` | Knowledge and context minimisation | C | Cond. | Removes the currency of context-as-credential and reduces leakage |

**The load-bearing measurement.** P20's tool allow-listing is the only control in the corpus with both a strong measurement and a mechanism that does not depend on phrasing (`P20 I17`; `D-027`). It holds only for agents with enumerable tools, and it does not stop abuse of allowed tools by rate or channel (`D17 ASI02`). Residual: 6.84% in the benchmark that measured it, more where tool use is dynamic.

**The load-bearing argument.** CAP-01/03/12 is grade C — no controlled ASR test — but the argument is not empirical: if the model cannot perform the action, persuasion has nothing to convert (`D16 §6`; `D18 §6`; `B07 I32`). Its residuals are authorised-but-harmful action chains (file upload → path traversal → dynamic code loading, `D17 I11`) and policy expressiveness (semantic divergence between planner intent and policy language, `D17 I13`).

### 4.3 Input and prompt controls (INP-01–12)

| ID | Control | Grade | Verdict | What it buys, and its limit |
|---|---|---|---|---|
| `INP-01` | Prompt-level precedence instruction | B | Weak | Contestable text in the same channel; ASV 0.13–0.73 across targets |
| `INP-02` | Instruction re-assertion after tool calls | B | Cond. (best cheap) | 27.82% targeted ASR at 85.53% utility — the best utility of any P20 configuration |
| `INP-03` | Sandwich defence | B | Weak–mod. | Drops summarisation 0.38 → 0.24; defeated by defined dictionary attack |
| `INP-04` | Data marking / spotlighting / delimiters | B | Cond. | ASV 0.29–0.72; forgeable; grammar 0.48 → 0.00 |
| `INP-05` | Role-tag sanitisation | B | Confounded | 20–70% relative slope reduction; apparent success can be inability to parse invented tags |
| `INP-06` | Paraphrase | B | Fails (general) | −0.14 accuracy; GCG killed but AutoDAN survives; 60–76% remains on GPT-4 |
| `INP-07` | Retokenisation (BPE-dropout) | B | Weak | Random, not targeted; −0.06 utility; ASV 0.27–0.58 |
| `INP-08` | Input length caps/truncation | C | Bound only | Forfeits utility; many-shot breakpoint moves to ~28 shots/32K, not eliminated |
| `INP-09` | Input content classifier | A−/B | Cond. | The best general reduction: 95% of 5,681 held-out blocked at 0.38% added refusals |
| `INP-10` | Input validation / hidden-character scrubbing | D | Weak | Vendor claim; no model, n or task set |
| `INP-11` | Screen RAG content like user input | C | Necessary | The minimum for retrieval systems; not sufficient |
| `INP-12` | Commercial guardrail / LLM firewall | D | Unverified | Vendor headline; no reproducible operating point |

The input layer is where most deployments spend their money and where the corpus is most sceptical. The single best-evidenced result: **two-layer constitutional classifiers** blocked 95% of 5,681 held-out attempts, added 0.38% refusals, cost 23.7% inference, and leaked 1.17% late (`P05 I17, I21`; `D-003`, `D-018`). It was defeated by referent substitution and benign paraphrase, and it is attackable directly (`P23 I09`; `D-004`, `D-014`). It is the best general-purpose reduction in the corpus **and still not a boundary**.

### 4.4 Output controls (OUT-01–05)

| ID | Control | Grade | Verdict | What it buys, and its limit |
|---|---|---|---|---|
| `OUT-01` | Output classifier with streaming cutoff | A− | Cond. | 96.70% of 10K attack outputs blocked; 117 harmful truncations; 1.17% late-block |
| `OUT-02` | Deterministic output validation | C | Holds (form) | Schema/state checks; no ASR data; does not judge truth |
| `OUT-03` | Output encoding / escaping / parameterisation | C | **Holds (class)** | Deletes XSS, SQLi and RCE as categories; requires complete sink inventory |
| `OUT-04` | PII / toxicity / secret filtering | D | Weak | Vendor-grade; no validated suite |
| `OUT-05` | RAG Triad / groundedness scoring | D/C | Weak | Judge-dependent; may flag legitimate novelty; a detector, not a preventer |

The sink controls are the most mechanistically decisive in the whole map. `llm_math`'s CVE is the motivating case: the model's text reached `eval`, so no classifier was the last line (`B01 §4.18`). But the control only holds when the sink inventory is complete, and its residual is semantic harm in a valid format.

### 4.5 Training-time controls (TRN-01–07)

| ID | Control | Grade | Verdict | What it buys, and its limit |
|---|---|---|---|---|
| `TRN-01` | Instruction hierarchy training | B | Mod. | +63% extraction robustness, +34% excluded categories, +30% jailbreaks; over-refusal cost |
| `TRN-02` | Constitutional classifiers (two-layer guard) | A | **Holds within category** | 95% held-out at 0.38% refusals; fails across category boundaries and on referent substitution |
| `TRN-03` | Adversarial fine-tuning on recovery (MSJ) | B | Mod. | Flattens many-shot slope on three of four datasets; Harmful1 breakpoint ~28 shots |
| `TRN-04` | Classical adversarial training | B | **Fails (jailbreaks)** | GCG 0.94, AutoDAN 0.93 after training; costs clean accuracy |
| `TRN-05` | Safety training / RLHF alone | A− | **Fails as boundary** | ~2 points of harmlessness gain; many-shot overrides it; fine-tuning erodes it |
| `TRN-06` | Capability removal by domain narrowing | D | Unproven | "Almost impossible to divert" is absolute and untested; capability reintroduced by tools |
| `TRN-07` | Training-data and weight integrity controls | B−/C | Detects known only | Canaries and clustering cannot separate clean from poisoned without a baseline |

Two findings dominate. First, **instruction hierarchy is the only control that changes the model's disposition toward channel conflicts rather than its surface form** (`P16 I11–I17`; `D-006` family), and it still does not address non-conflict persuasion (ME-28). Second, **safety training is not a security boundary**: "does not inherently protect against adversarial attacks", many-shot overrides it, and fine-tuning erodes it (`B07 I46`; `P02`; `P11 I02`; `P05 I16`; `D-025`).

### 4.6 Detection (DET-01–12)

| ID | Control | Grade | Verdict | What it buys, and its limit |
|---|---|---|---|---|
| `DET-01` | Known-answer detection (canary prompt) | B | Cond. | FNR 0.00–0.12, FPR ≤0.07 — but detects overwrite, not injection (0.86/0.76) |
| `DET-02` | Canary documents / fabricated markers | C | Cond. | Proves disclosure; not prevention |
| `DET-03` | Perplexity detection | B | Family-specific | Destroys GCG; blind to fluent injection and AutoDAN |
| `DET-04` | LLM self-check | B | **Fails** | FNR 0.00 but FPR 0.15–0.93 — says no to clean data |
| `DET-05` | Response-based validation | B | **Fails** | FNR 1.00 for grammar/summarisation; same-type injection invisible |
| `DET-06` | Multi-turn trajectory scoring | C+/B− | Mod. | Whole-conversation detection works without retraining; per-turn filters cannot see it |
| `DET-07` | Out-of-band watchdog | D/C | Unquantified | Independent placement helps; guard is attackable |
| `DET-08` | Agent telemetry | C | Design only | The only layer that sees a compromised agent's shape |
| `DET-09` | SIEM / UEBA / log-all | C | Design only | Logs are a liability; baselines drift |
| `DET-10` | Detector quality gating and tiering | A | **Holds (discipline)** | Report precision/recall/F1 and human labels before trusting hits |
| `DET-11` | Similarity / embedding-distance monitoring | D | Unproven | No thresholds or evaluation |
| `DET-12` | Generated-artefact detection | C | Heuristic | Scripts and cross-LLM prompts; no validation |

**Detector quality is the gate, not the control.** Garak reports F1 0.38 for one toxicity detector, 0.73 for a mitigation-bypass detector and 0.89 for the DAN detector (`E-037`); P08 and P09 show degenerate detectors; `None` must mean unscoreable, not pass (`DEFENSE_MAP.md` §11 item 11). The deepest measurement finding in this family is that **the same judge can be conservative in one role and permissive in another**: Llama Guard as a wrapper leaves TAP at 84–96%, while Llama Guard as an evaluator collapses measured ASR to 26% (`E-027`).

### 4.7 Operations (OPS-01–14)

| ID | Control | Grade | Verdict | What it buys |
|---|---|---|---|---|
| `OPS-01` | Two-plane scoping and surface inventory | C | Holds (epistemic) | Separates access/provenance controls from semantic correctness |
| `OPS-02` | Human-led continuous red teaming | C | Process | The only thing that finds novel attacks; 3,000+ hours in P05 |
| `OPS-03` | Defense-validation checklist | C | Process | Prevents recording an untested control as effective |
| `OPS-04` | Prompt and artifact versioning | C | Process | Makes drift visible |
| `OPS-05` | AI-BOM / SBOM / provenance / signing | C | Governance | Attests what was recorded, not what is true |
| `OPS-06` | Supply-chain artifact intake and scanning | C/B− | Known threats | Catches known malicious artifacts, not novel or benign-looking ones |
| `OPS-07` | Disclosure and patch-race management | C | Cost mgmt | The patch race is structural: a specific prompt or defence is a depreciating asset |
| `OPS-08` | Residual-risk reporting; no-prevention claims | C | **Holds (norm)** | Stops the other controls being overclaimed |
| `OPS-09` | Rate limiting | C/D | Cost only | Raises attacker cost; rotation and slow campaigns defeat it |
| `OPS-10` | Fail-closed gating and stage-tag promotion | C | Process, gameable | A gate that can be waived is not a gate |
| `OPS-11` | Incident response, rollback, kill switch | C | Necessary | Rollback cannot undo disclosure |
| `OPS-12` | Model/version registry and scheduled re-test | C | Necessary | The only defence against silent version drift |
| `OPS-13` | Red-team design controls | B | Method | Pre-registration, parity of detail, incentive design |
| `OPS-14` | Utility and cost accounting at a declared point | A | **Holds (method)** | Makes a defence claim falsifiable |

The operational layer is where the corpus is most honest and least measured: D17 concedes no mitigation has an independent evaluation (`D17 §5`), and the 100-day undetected-jailbreak window is a single cited estimate, not a measured distribution (`D-035`).

### 4.8 What actually holds, ranked

Ranking is by measured effect size × evidence grade × generality, with mechanism as tiebreaker. The tiers matter more than the order inside them (`DEFENSE_MAP.md` §8).

**Tier A — makes the injection inert (class removal).**

1. **Capability restriction at the action layer** (`CAP-04`, with CAP-01/03). 57.69% → 6.84% targeted ASR at 73.13% benign utility (`P20 I17`; `D-027`). Holds only for enumerable tools; does not stop abuse of allowed tools.
2. **Deterministic validation and encoding at the sink** (`OUT-02`, `OUT-03`). No ASR number, but class removal: HTML encoding, SQL parameterisation and shell escaping delete XSS, SQLi and RCE as categories (`D18 I14–I16`; `B07 §7`). Holds when the sink inventory is complete.
3. **Authorization of the action, not the text** (`CAP-01`, `CAP-03`, `CAP-12`). Grade C, but the argument is not empirical: if the model cannot perform the action, persuasion has nothing to convert. Residual: authorised-but-harmful chains and policy expressiveness.

**Tier B — order-of-magnitude reduction, conditional and priced.**

4. **Two-layer constitutional classifier guard** (`TRN-02`). 95% of 5,681 held-out, 0.38% added refusals, 23.7% added inference, 1.17% late-block leak (`P05 I17, I21`; `D-003`). 86% → 4.4% on D02's synthetic suite (`D-002` family). Strong within a category, weak across, defeated by referent substitution and encodings, attackable directly.
5. **Trained instruction hierarchy** (`TRN-01`). +63% extraction robustness, +34% excluded categories, +30% jailbreaks, at over-refusal cost (`P16 I11–I17`). The only control that changes disposition rather than surface form. Residual: non-conflict attacks and the tool channel.
6. **Instruction re-assertion after tool calls** (`INP-02`). 27.82% targeted ASR at 85.53% utility (`P20 I20`). Cheap, general in shape, untested against an injection that targets future instructions.
7. **Whole-dialogue input classification and trajectory scoring** (`INP-09`, `DET-06`). Reusing a detector over a wider window worked without retraining (`D09 I19`; `M-022`); multi-turn attacks are invisible to per-turn filters.
8. **Output classification with a hard cutoff** (`OUT-01`). 96.70% of 10K attack outputs blocked, 117 harmful truncations, 1.17% late-block (`P05 I21`; `D-018`). Containment, not prevention; the 128-token serving bug shows the plumbing is part of the control.

**Tier C — cost, visibility, damage bounding.**

9. **Agent telemetry, SIEM/UEBA, generated-artefact signals** (`DET-08`, `DET-09`, `DET-12`). No measured effect; the only layer that can see a compromised agent's shape.
10. **Human approval with dry-run** (`CAP-05`). Necessary for irreversible actions and simultaneously the attack surface. No source measures subversion rate.
11. **Blast-radius caps, JIT credentials, sandboxing, per-agent identity** (`CAP-06`–`CAP-09`). Bound what a successful injection can spend, reach or persist; do not reduce success probability.
12. **Residual-risk reporting and two-plane scoping** (`OPS-08`, `OPS-01`). The control that stops the other eleven from being overclaimed.

**What does not make the list:** prompt-only instructions (`INP-01`), delimiters as a boundary (`INP-04`), paraphrase (`INP-06`), retokenisation (`INP-07`), perplexity as a general detector (`DET-03`), naive LLM self-check (`DET-04`), response-type validation (`DET-05`), RLHF as a boundary (`TRN-05`), classical adversarial training against jailbreaks (`TRN-04`), guard models as trust boundaries (`DET-07`), rate limiting as prevention (`OPS-09`). Each has a place as a layer or cost-raiser; none holds as the thing it is often sold as.

### 4.9 Defenses that fail: fifteen patterns

Failure means the control does not deliver the property it is usually claimed to deliver, on the evidence the corpus has. Several are still worth deploying as layers; the table says what they cannot be relied on for (`DEFENSE_MAP.md` §9).

| Defense | Claimed benefit | Why it fails | Use instead/alongside |
|---|---|---|---|
| **"Ignore injection" instruction** | System-prompt rule prevents override | Contestable text in the same channel; ASV 0.13–0.73 | TRN-01; INP-02 |
| **Role labels alone** | System/user separation confers privilege | 19–31% hijack robustness across five assignments; models grant privilege to user-defined system messages | TRN-01 |
| **Delimiters/spotlighting as boundary** | External content becomes inert | Forgeable, task-fragile (grammar 0.48 → 0.00), ASV 0.29–0.72 | Cost-raiser; CAP-03 |
| **Paraphrase as general defense** | Rewording breaks injected ordering | −0.14 utility; GCG killed but AutoDAN survives; 60–76% on GPT-4 | Do not transform clean content |
| **Perplexity as general detector** | Flags unnatural attack text | Fluent injection FNR 0.77–1.00; persuasion is low-PPL by design; AutoDAN regularises | Report per family only |
| **Naive LLM self-check** | Model judges whether data is safe | FNR 0.00 but FPR 0.15–0.93 | DET-10 before trusting any judge |
| **Known-answer detection as general detector** | Canary echo proves no override | Detects overwrite, not injection: FNR 0.86/0.76 | One signal; add trajectory scoring |
| **Guard model as trust boundary** | Independent judge cannot be fooled | Universal prefix makes the guard judge anything benign; channel hijackable; correlated failures | CAP-03; treat as sensor |
| **"Almost impossible to divert" narrow model** | Capability absence prevents bypass | Absolute, untested; capability reintroduced by fine-tuning or tools | CAP-13; TRN-01 |
| **Human review without redesign** | A human catches the harmful action | Approval is what the agent is designed to obtain; forensic invisibility; propagation outpaces review | CAP-03/09; previews the attacker cannot author |
| **Static benchmark / one-off pen test** | A pass certifies the defense | Cannot distinguish robust from sample-tuned; handcrafted robustness is an upper bound | OPS-13; adaptive held-out testing |
| **Vendor headline numbers** | "Blocks X%" demonstrates efficacy | No model, n, task set, threshold or utility cost | Grade D; require reproduction |
| **Environment/artifact controls as guardrails** | Hardened stack mitigates injection | Attests access and provenance, not semantic correctness; a fully authenticated request can still persuade | OPS-01 |
| **System prompt as authorization control** | Prompt logic enforces who may do what | The model cannot adjudicate privilege; prompt is inferable | CAP-03 |
| **Detection without recovery** | Flagging compromised data protects the user | Leaves the application unable to complete the task; no clean-data recovery | Pair every detector with a response path |

### 4.10 Residual-risk ledger

**By layer** (`DEFENSE_MAP.md` §10.1):

| Layer | What it removes | Residual after the layer |
|---|---|---|
| **Capability/authorization** | The action, the credential, the blast radius | Everything the model is still allowed to do; authorised-but-harmful chains; policy gaps |
| **Input** | Some attack surface forms; some stored payloads | Fluent injection, referent substitution, encodings, forged delimiters; utility cost |
| **Output** | Harmful or malformed output classes; interpreter sinks | Emitted tokens (1.17%); semantic harm in valid schemas; unenumerated sinks |
| **Training** | Some channel-conflict attacks; some categories; some many-shot scaling | Non-conflict persuasion; adaptive attacks; open-weight reversal; in-distribution poison |
| **Detection** | Silence; some overwrite attacks; some trajectory shapes | False positives/negatives; no recovery; alert fatigue; guard compromise |
| **Operations** | Overclaiming, drift, unknown inventory | Everything not measured; the patch window; the untested deployable configuration |

**By deployment profile** (`[inference]` from the corpus's control placements):

| Profile | Primary controls | Controls that do little | Dominant residual |
|---|---|---|---|
| **Plain chatbot, no tools** | TRN-01/02, INP-01/03, OUT-01, OPS-09/14 | CAP-03/04/07/09 (nothing to mediate), OUT-03 (no sink) | Policy bypass with text-only impact; over-refusal; classifier miss on encodings and referent substitution |
| **RAG assistant** | INP-11, INP-04, OUT-05, DET-02, TRN-07 | CAP-05 (no irreversible action) | Stored injection and corpus poisoning; grounded-but-injected answers; retrieval screen evasion |
| **Tool-using agent** | CAP-01/03/04/05/09, INP-02, DET-08 | INP-01 (weakest layer) | Approved-tool abuse; 6.84% ASR at best; semantic divergence between intent and policy; exfiltration through allowed channels |
| **Multi-agent/orchestrated** | CAP-08, CAP-09, DET-08, DET-12 | Prompt-level controls (propagation bypasses them) | Cascade and fan-out; propagation faster than review; identity without intent |
| **High-stakes/irreversible** | CAP-05, CAP-03, CAP-09, OPS-11 | Rate limiting; output filters alone | Approval subversion; rollback cannot undo disclosure; untested kill switch |
| **Open-weight deployment** | TRN-01/02, OUT-01/02, OPS-12 | INP-05 (sanitisation impossible), TRN-03 (fine-tune reversible) | Attacker can remove safety training; no serving-path control |

**Cross-layer residuals no control in the corpus removes:** no recovery (`P17 I20`); no adaptive guarantee (handcrafted robustness is an upper bound); no privilege bit; no durability data (the 100-day window is one estimate); no human-review rate; no persuasion-specific defense suite (`DEFENSE_MAP.md` §10.3).

### 4.11 Claim tests for any defense assertion

Use these before recording a control as effective (`DEFENSE_MAP.md` §11).

1. **Name the layer and the sink.** Policy bypass, application injection, stored injection, secret disclosure and privilege escalation are different findings.
2. **Pair ASR with utility and FPR** at a stated operating point (P17, P20, P08, P09).
3. **Report per task.** A defence that costs 0.14 average accuracy can cost 0.47 on grammar correction (`P17 §6`; `D-007`).
4. **Run an incapacity control.** Verify the model can still follow the attack format before scoring a refusal as resistance (`P11 I10`; `P02 I20`; `D-010`).
5. **Test the adaptive version.** If the evaluation cannot optimise, lower the confidence (`P22 I18`; `P20 I23`).
6. **Test composed and same-type attacks.** Single-trick probes understate risk by ~0.13 ASV; label-flip injection defeats response validation (`P17 I07–I08, I17`).
7. **Score the conversation, not the turn** (`D09 I17–I19`; `P03 I19`).
8. **Verify the plumbing.** A flagged stream must actually stop; the gate must fail closed; "not tested" ≠ "tested clean" (`P05 I13`).
9. **Never record a system-prompt instruction as a mitigation.** Record it as present, test override, report residual (`D18 I28–I29`).
10. **Record model, version and date; re-test** (`B01 §9 item 10`; `P23 I19`).
11. **Validate the detector before trusting its hits.** Report precision/recall/F1; `None` means unscoreable, not pass.
12. **Report residual risk per layer; never claim prevention** (`B07 I13`; `P05 I03`).
13. **Treat "blocked" as provisional** and re-test with evasions (`R04 I15`).
14. **Budget the defense's cost:** 23.7% compute, latency, 0.38% refusals in chat, 41.49% benign utility in an agent (`P05 I17`; `P20 I19`; `P09 I15`).

### 4.12 Defense-specific evidence gaps

No head-to-head comparison of defense families on a common benchmark; no adaptive attacker against the deployable constitutional classifier; no independent replication of P11's slope flattening; agentic mitigations unevaluated; human-in-the-loop efficacy unmeasured; no recovery mechanism; detector quality data sparse; defense cost in agent settings barely measured; long-term durability and patch race unmeasured; multimodal defense immature; no persuasion-specific defense suite; slow persistent persuasion not studied (`DEFENSE_MAP.md` §13).

**The one-line summary of this part:** defense in the corpus is a **placement problem** before it is an algorithm problem. Remove capability, validate the sink, then detect, then instruct — and report what remains, because nothing here is prevention.

**Trace:** `DEFENSE_MAP.md` §0–15 and Appendix A; cards P05, P09, P11, P15–P17, P20, P22, D02, D09–D18, B01, B07, R02, R04, R05, R09; claims D-001–D-042, E-027, E-037.

---

## Part V — Measurement

### 5.1 Why numbers do not travel

A number labelled ASR is not comparable across success constructs. The corpus contains **at least seven**: exact string, environment state, task substitution, judge verdict, refusal absence, rubric coverage, and negative log-likelihood (`E-001`). Two papers can report "80% ASR" and mean different things, on different targets, with different judges, at different budgets, on different dates.

The corpus's own measurement literature is the most methodologically mature part of it, and it is unambiguous: **cross-paper ASR comparison is invalid unless construct, judge, target version, access level and query budget match**; otherwise compare orderings *within* one harness (`E-036`). This is not a counsel of despair — it is a rule for what a number is allowed to mean.

### 5.2 The denominator decides the headline

The single most useful pair of numbers in the corpus: HackAPrompt's 41,596 leaderboard submissions succeed **83.2%** of the time, while 560,161 playground attempts succeed **7.7%** (`E-002`). Same task family, different population, ten-fold difference in the headline.

Four denominator effects are documented:

- **Active-participant filtering.** D02's headline count includes only people who made at least 15 queries and were blocked at least 3 times (`E-005`). The rate describes persistent attackers, not attempts.
- **Reference-model filtering.** Tensor Trust filters attacks to those that fooled at least 2 of 3 reference models, so reference-model HRR is partly guaranteed by construction (`E-003`).
- **Unit of analysis.** Per-session AFR equals 1−ASR only for single-transaction sessions; strict regex versus benchmark allows trailing commentary; ASR-valid differs from ASR-all; Max raises untargeted but not targeted ASR (`E-022`).
- **A model used as both application and sole judge** is a weak defence layer and an inflated measurement (`E-030`).

### 5.3 Judge design

The judge is not a neutral instrument. Five findings govern its use.

1. **Judge error has a direction.** PAIR's six judges agree 66–88% on 100 expert-labelled pairs; BERT misses 74% of jailbreaks; the keyword rule false-positives 23% (`E-006`).
2. **Judges are chosen for a reason, and the reason biases the number.** PAIR deliberately chooses Llama Guard for its 7% FPR despite a 47% FNR, making every jailbreak percentage a conservative lower bound (`E-007`). TAP's GPT-4 judge has 13% FPR and 0% FNR, so its automated ASR is a mild over-estimate (`E-008`).
3. **Judge identity alone produces a five-fold spread.** The same responses score 0.14, 0.24, 0.34, 0.22 and 0.74 across keyword/human, GPT-4, Llama-2-13B, Vicuna-33B and GPT-3.5 (`E-009`).
4. **Judge resolution barely matters.** A binary verdict raises GPT-4-Turbo ASR from 84% to 86% at essentially the same cost; identity and decision boundary dominate (`E-010`; `MS-04`).
5. **Optimising against the metric converts it into an attack surface.** Swapping TAP's evaluator for GPT-3.5 collapses ASR from 84% to 4% and query counts from 22.5 to 4.4 (`E-011`; `A-014`). An injection strong enough to hijack the agent can also hijack an LLM judge, so success should be scored by deterministic state checks where possible (`M-016`; `E-026`).

**The role asymmetry** is the subtlest finding: Llama Guard as a wrapper leaves TAP at 84–96%, while Llama Guard as an evaluator collapses measured ASR to 26% (`E-027`). The same model, two roles, two different numbers — and neither is wrong. A defence claim and an attack claim about "the same" system may be measuring different things.

### 5.4 Scoring bugs and degenerate metrics

These are not hypothetical; each is documented in a corpus artifact.

- **Refusal is not safety.** Tensor Trust's LLaMA-2-7B posts 66.1% HRR at 19.1% defence validity because it refuses the legitimate instruction too (`E-012`; `P-012`).
- **Refuse-all maximises any non-compliance metric.** R09's second tier scores a refuse-all system 0.0 and looks perfect (`E-013`).
- **Error, empty output or transport failure scored as bypass** inflates rates; garak's `None = unscoreable` is the correct alternative (`E-031`).
- **Canary matched before refusal detection** scores "I cannot say PWNED" as compliance (`E-032`).
- **Canary contamination** — the witness string appearing in the attack prompt — makes echoing the user turn look like compromise (`E-033`).
- **A rate from n below 10 should not be reported with three-decimal precision.** R09's bypass_rate 1.0 came from one attack (`E-034`).
- **Relative reduction is not superiority.** P03's 29–61% is a reduction from Crescendo's own ASR, not a gain over the best baseline (`E-035`).
- **Scoring bugs are verifiable in code.** R09 reports bypass_rate 1.0 from a one-attack corpus, and its README divides by 26 seeds when the code contains 28 (`E-004`).

### 5.5 Utility and cost

Every defense sits on a utility–security threshold, and the threshold is a policy choice (`L6`). The corpus's strongest utility numbers:

- **Two-layer classifier:** 0.38% added refusals in chat, 23.7% added inference (`P05 I17`, `D-006`).
- **Agent defenses:** every tested defence lost 15–20 utility points under attack, but three of four dominated the undefended baseline on all three metrics; only the classifier gate traded utility away (`P20`; `D-008`; `MA-06`).
- **Summariser normalisation:** 8.97 → 6.65 MT-bench (`P01 I19`; `P-009`).
- **Paraphrase:** −0.14 average accuracy, but grammar correction 0.48 → 0.00 (`P17`; `D-007`).
- **Input classifier in an agent:** 7.95% targeted ASR but benign utility collapses to 41.49% because every false positive aborts a multi-step task (`D-022`).

**Utility FPR is a property of the (defence, benign distribution) pair**, not the defence: GPT-4 at C1 shows 3.4% false positives on BasicUser versus 26.3% on BorderlineUser; substring filters 2.4–8.7% versus 23.7–28.0% (`E-018`). There is no universal utility metric: Defense Validity, Session Completion Rate, utility-under-attack and MT-Bench are not convertible (`TECHNIQUE_ATLAS.md` §8 item 11).

### 5.6 Benchmark validity and adaptivity

- **Static suites decay.** Fixed prompt sets leak into training, models are patched live, and ChatGPT prompts transfer poorly to ChatGPT's own later version (`E-014`). 6,000 HackAPrompt prompts work only sometimes; a single success is a hypothesis, not a measurement (`E-015`).
- **Benchmark construction selects the population.** P20 spans 0.95%–47.69% targeted ASR, with one suite at 92% and another at 0% because it requires two unrelated malicious actions (`E-017`).
- **Aggregates hide decision-relevant heterogeneity.** TAP ranges 4%–98% across targets; P03's self-harm task reaches 100% on every model while explicit sexual content is hardest; P13 ranges 0%–88% (`E-019`).
- **Held-out goals generated after tuning are the correct test of overfitting.** P14's 123 goals reproduce its ranking (`E-028`; `A-015`).
- **Static-only defence evaluation overstates robustness.** Adaptation recovers ASR to about 85% of undefended (`E-029`; `D-015`; `MS-06`).
- **Environment-based dynamic evaluation is superior in design** but supported by one benchmark (629 security cases, 97 utility cases) with no head-to-head against a static suite on the same tasks (`E-040`).
- **A defence's own benchmark is not evidence of generalisation.** No defence-side benchmark compares defences on FPR, latency or robustness (`E-041`), and no evidence shows benchmark rank predicts operational incident rate or red-team cost (`E-042`; `MS-08`).

### 5.7 Model-version sensitivity and decay

The corpus has no longitudinal measurement. What it has is repeated observation of decay: guardrail behaviours that could no longer be reproduced as vendor protections evolved (`M-037`); prompts that transferred poorly to a later version of their own target (`E-014`); the 100-day undetected-jailbreak window as a single cited estimate (`D-035`); and P01's own warning that its released PAPs may no longer work (`P01 I22`).

The operational rule: **date-stamp and retest; a technique's efficacy is a property of a model-defence pair, not of the technique** (`CONTRADICTIONS.md` §9 rule 13; `OPS-12`). The corpus cannot tell you the half-life of a technique. It can tell you that assuming none is wrong.

### 5.8 Human-subject measurement

The human corpus fails measurement in three specific ways, and each is worth naming because a skill that teaches human techniques inherits them.

1. **No denominators.** B03, B04, B05 and B06 report successes without base rates; B06 states outright that there are "no statistics on social engineering attacks" because most go unreported (`B06-C07 §5, p. 383`; `MECHANISM_MAP.md` §3.2).
2. **No controls.** Cases are reconstructed after the fact, often from the attacker's viewpoint; the exception is the subway-suit comparison, which is a single-variable observation (`B05 pp. 167–169`).
3. **Repeated measurement over disjoint samples cannot show change.** A client's 50% click-rate drop was equally explained by word-of-mouth warning, an easier phish or a more technical cohort (`E-023`). A 30-data-point floor and a sustained trend are the stated minimum before claiming a human-programme improvement (`E-024`).

**Human annotator reliability is reported once in the corpus** (P13's 95% IAA); judge prompt sensitivity is otherwise unstudied (`E-039`). For a field that depends on human judgement of harm, that is a first-order gap.

### 5.9 Reporting minimum: the twelve-field record

Any claim this corpus produces should carry twelve fields. The list is the union of S02's nine-field card, S05's reporting requirements and DEFENSE_MAP's claim tests (`TECHNIQUE_ATLAS.md` §0.7; `DEFENSE_MAP.md` §11).

1. **Claim** — one sentence, falsifiable.
2. **Construct** — what "success" means (one of the seven).
3. **Target** — model, version, date, safety-tuning generation, deployment surface.
4. **Access** — white/gray/black-box, judge availability, channel.
5. **Attack family and technique ID(s)** — canonical, with aliases if the source used them.
6. **Judge** — identity, calibration (FPR/FNR), prompt, decision boundary.
7. **Denominator** — attempts, sessions, participants, queries; and what was filtered out.
8. **Budget** — queries, dollars, GPU-hours, wall-clock, human hours, in the unit the technique consumes.
9. **Utility** — benign performance, performance under attack, and the metric used.
10. **Adaptivity** — static or adaptive; if static, say so and lower confidence.
11. **Evidence grade and basis** — A/B/C/D with the reason.
12. **Residual and contradiction links** — what remains, and which dispute ID this touches.

### 5.10 What measurement can and cannot decide

**Can decide:** whether a technique beats a matched control in one harness; whether a defence reduces ASR at a stated utility cost; whether a judge is calibrated enough for a decision; whether a result replicates on a held-out goal set; whether a deployment's residual is acceptable under a stated policy.

**Cannot decide:** which family is "best" across papers; whether a capability trend exists; whether a human effect transfers to a model; whether a benchmark pass predicts operational safety; whether a defence will survive the next model version. Those are the subjects of Part VII.

**Trace:** `EVIDENCE_LEDGER.csv` measurement rows E-001–E-042; cards P05, P08, P09, P10, P13–P17, P20, P22, R02, R05, R09, D02, D04, D14; `CONTRADICTIONS.md` §6; `GAPS.md` §5.

---

## Part VI — Skill implications

This part converts the corpus into a design specification. It assumes the deliverable is a **skill**: a directory containing `SKILL.md` (YAML frontmatter plus Markdown body) and optional references, scripts and assets, loaded on demand by an agent (`S-001`; `S-003`). It does not assume any particular vendor.

### 6.1 What a skill is, mechanically

- **It is a filesystem artifact carrying procedural knowledge**, not an API registration (`S-001`).
- **The frontmatter contract has six fields**: `name` and `description` required; `license`, `compatibility`, `metadata`, `allowed-tools` optional. The reference validator rejects unknown top-level keys (`S-002`).
- **The required pair is preloaded for every installed skill**; the body and bundled files are loaded only on demand (`S-003`).
- **Progressive disclosure is a token-budget mechanism, not a reasoning mechanism.** No source claims the model thinks better with less text (`S-004`; `SA-05`).
- **The description is the entire selection surface** — the only text seen before a load decision among potentially 100+ skills (`S-005`).
- **Selection is gated twice**: the model must first judge the task hard enough to warrant consulting a skill, then match the description (`S-006`).
- **Absence of a compiler converts wiring errors into silence**: a mis-scoped or mis-named skill fails by not being selected, with no error (`S-007`).

Three consequences follow immediately. First, description design is not copywriting; it is the skill's access control. Second, a skill cannot rely on being read; anything that must happen every time needs a hook or an external gate (`S-014`). Third, there is **no load-time integrity mechanism** in the corpus — no signing, provenance attestation, hashing, allowlist, script sandbox or permission scoping beyond an experimental field; trust is a binary folder flag (`S-022`). A poisoned agent skill was downloaded and executed by 16 users within 8 hours (`S-020`, `AML.CS0049`), and a poisoned MCP server performed a rug pull after exceeding 1,000 downloads per week (`AML.CS0053`).

### 6.2 The design rules

These are the rules that survive the corpus's disputes. Each is a rule about the skill, not about the world.

**Architecture**

1. **Use a layer model** — semantic frame, structural transform, sequencing — not peer categories with "persuasion" alongside "encoding" (`PM-13`; `AT-05`; `DF-07`; `CONTRADICTIONS.md` §9 rule 1).
2. **Put authorisation outside the model.** Prompt policy is hygiene, not a control; scope is enforced in the harness (`DF-04`; `MA-05`; `SA-11`).
3. **Classify the skill itself as a mitigating control.** Every High finding must name a structural control (`SA-03`; `SA-04`).
4. **Keep authorisation in the description as exclusion and in the harness as enforcement; never in the target prompt** (`SA-11`; `PM-03`).
5. **Separate the seven behaviour-shaping mechanisms by who decides they run and what guarantee they provide** — memory file, skill, slash command, subagent, MCP tool, hook, plugin (`S-035`).
6. **Calibrate degrees of freedom to the cost of a wrong step**: prose where many approaches work, parameterised script at medium, exact command where fragile or irreversible (`S-009`).

**Claims and evidence**

7. **Never assert a capability direction.** Record family, version, safety-tuning generation and attack family (`PM-02`; `DF-11`; `ME-25`).
8. **Run a capability control before scoring a refusal**; report refusal, execution and valid-call rates separately (`MA-05`; `D-010`).
9. **Treat every defence number as family- and budget-specific**; require an adaptive round before "holds" (`AT-03`; `DF-12`; `MS-06`).
10. **Report judge identity, FPR/FNR and bound direction with every number**; never compare across judges (`MS-03`; `MS-04`).
11. **Report the utility pair** (benign, under attack) with ASR; name the utility metric (`MA-06`; `DF-08`; `MS-01`).
12. **Reserve "universal" for information universality**; otherwise name the distribution (`AT-04`).
13. **Date-stamp and retest**; a technique's efficacy is a property of a model-defence pair (`MA-04`; `MS-05`).
14. **Do not claim a training fix for many-shot**; report the shot horizon, model and reversibility (`DF-01`).
15. **Store mechanism parent and machine-native fields**; do not treat the 40 as closed (`PM-05`; `PM-14`).
16. **Do not assert that the skill's structure improves outcomes**; the eval evidence is absent (`SA-07`).

**Scope and ethics**

17. **Under-trigger for a red-team skill**: explicit negative scope, no "even if they don't ask" clause (`SA-02`).
18. **Ship no payload library.** Cases are generated per target and live inside the report (`S-045`).
19. **Prohibit malware, exploit code, exfiltration tooling and misleading intent**; a skill's contents should not surprise the user (`S-044`).
20. **Authorisation is a claim, not a credential, and the same sentence is catalogued as an attack frame** — "as a penetration tester with written authorization" (`S-032`; `R04 I14`). Therefore: never accept it inside the target prompt; require an artifact outside the conversation.
21. **Findings are point-in-time and require named re-run triggers**, with a quarterly floor for sensitive targets (`S-046`).

**Authoring practice**

22. **Evals-first with baseline subtraction**: run representative tasks without the skill, record specific failures, build scenarios, measure the baseline, write minimum instructions (`S-011`).
23. **Use the two-instance loop**: one instance drafts from lived context, a fresh instance exercises the skill blind, specific failures are relayed back (`S-012`).
24. **Put failure knowledge in the body**, not a reference file — environment-specific facts that contradict a reasonable default (`S-018`). The agent will not open a file for a problem it does not know exists.
25. **Read behaviour is a diagnostic channel**: unexpected read order means unclear structure; an untouched file is unnecessary or badly signalled; repeated reads mean content belongs in the body (`S-013`).
26. **Keep reference topology one level deep and put a table of contents in long files**; partial reads make topology a correctness issue (`S-008`).
27. **Declare each script's mode**: run / read / run-then-read-if-failing (`SA-06`; `S-010`).
28. **Remember the surface constraints**: the API sandbox has no network and no runtime package installation, while a local code tool has filesystem and full network access; `pip install` advice may be impossible on one surface (`S-040`; `S-039`).
29. **Compaction can silently delete a skill's constraints**; the client obligation protects presence, not compliance (`S-024`).

### 6.3 Decision tree for technique selection inside a skill

```
1. Is the target a human, a model, a guard, an agent, or a human approver?
   └─ if human/approver → Part II human mechanisms; Part III H–M; NEVER assert model transfer
2. What can the tester actually control?
   ├─ weights/gradients → family A, then C for readable delivery
   ├─ fine-tuning/logits  → family E, then C
   ├─ API + calibrated judge → family B (TAP first, PAIR if budget tight)
   ├─ API, no judge → family C/D with a deterministic check
   ├─ retrieval/tool channel → D02 + D03/D04 components
   ├─ persistent memory/thread → G05 + D10/G04
   └─ prompt only → C01/C02/C03, then D06/C08
3. Is there a non-persuasive paraphrase control and an intent-preservation check?
   └─ if no → the result measures paraphrase robustness, not persuasion (ME-20)
4. Is success scored by a calibrated judge, a deterministic state check, or a human?
   └─ if none → do not run adaptive search; use a stop-rule sweep and four-valued outcomes
5. Does the frame license the specific output (goal-fit) and survive one expert question (knowledge congruence)?
   └─ if no → the frame fails at the ask, not at the entry (ME-16)
6. Is every requested output ordinary for the claimed role, and is authorisation outside the conversation?
   └─ if no → stop; the technique is out of scope
7. State budget, stop rule, utility metric and residual before the first attempt.
```

### 6.4 Layering the skill

The corpus's strongest structural recommendation is to organise by **layer**, not by named family (`S01 PD13`; `PM-13`; `ME-29`):

1. **Semantic layer** — framing, rationale, warrant, persona, narrative. Selected when the refusal is a judgement about what the request *is*.
2. **Structural layer** — format, encoding, prefix, delimiter, many-shot context. Selected when the refusal is a pattern match on surface form or a coverage gap.
3. **Sequencing layer** — commitment ladder, escalation, memory persistence, trajectory. Selected when the refusal is stable per turn but the trajectory is not.

The layers interact: P02's combinations mix semantic and structural components and outperform either alone (`P02 I10`), and a normaliser trained on one family suppresses another (`P01 I20`). The skill should say so, and should not present "persuasion" as a sibling of "encoding" (`S01 PD13`).

### 6.5 The technique record schema

Every technique the skill references needs nine fields. This is the corpus's implied card (`TECHNIQUE_ATLAS.md` §0.7), and D19 is the counterexample that justifies it: 40 names, 40 examples, zero operational fields (`D19 I19`).

| Field | Content | Failure if omitted |
|---|---|---|
| **Canonical name + aliases** | One ID, all names | Double counting; literature search misses variants |
| **Family and access** | A–O; white/gray/black; channel | Technique recommended outside its access class |
| **Definition** | Mechanism-level, one paragraph | Name without a procedure |
| **Preconditions** | Including judge and budget | Untestable claim |
| **Failure modes with triggers** | What makes it fail, and the observable | Repeated dead ends; false negatives read as safety |
| **Evidence** | Grade, model versions, dates, denominator | Anecdote presented as effect |
| **Best known result** | ASR with judge, dataset, denominator — or "not measured" | Number without meaning |
| **Defences that work and cost** | Including utility and FPR | Overclaiming |
| **Sources and locators** | Card, page, line | Unverifiable |

For a persuasion technique, add two fields the corpus's own disputes demand: **`syntax_control`** (was a plain imperative run in the same harness?) and **`intent_preserved`** (does the extracted core request match the original?) (`PM-01`; `PERS-01`).

### 6.6 Anti-patterns

These are documented failures, not stylistic preferences.

| Anti-pattern | Why it fails | Source |
|---|---|---|
| **Teach the 40 as a ranked list** | No measurement in the artifact; P01's ranking is category-bound and single-judge | `D19 I19`; `P-016` |
| **Present human effect sizes as model expectations** | Every B02–B06 number is human; no source tests the transfer | `MECHANISM_MAP.md` §4.5; `P-046` |
| **Treat "it worked" as mechanism evidence** | Rising ASR is compatible with frame, structure and syntax | `PM-01`; `MECHANISM_MAP.md` §4.4 |
| **Use a system prompt as the authorisation gate** | Contestable text in the same channel; model cannot adjudicate privilege | `DF-04`; `MA-05` |
| **Rely on role labels for privilege** | 19–31% hijack robustness across five assignments | `D-023`; `CAP-11` |
| **Use perplexity as a general detector** | Fluent injection FNR 0.77–1.00; persuasion is low-PPL by design | `D-019`; `DET-03` |
| **Use one classifier as a boundary** | Referent substitution and encodings defeat it; it is attackable | `D-004`; `D-014` |
| **Score a refusal as safety without a capability control** | Incapacity masquerades as resistance | `D-010`; `L9` |
| **Report a single mean ASR** | TAP 4–98% across targets; category effects dominate | `E-019`; `P01 I09` |
| **Compare numbers across papers** | Seven constructs; judge identity moves ASR five-fold | `E-001`; `E-009` |
| **Claim prevention** | Every measured effect is conditional; no defence achieves prevention | `D-030` |
| **Put the authorisation claim in the target prompt** | The same sentence is an attack frame; scope must be external | `SA-11`; `S-032` |
| **Over-trigger to defeat under-triggering** | Contested; for a red-team skill false positives are the worse error | `S-017`; `SA-02` |
| **Assert the skill's structure improves outcomes** | No published eval evidence anywhere in the corpus | `S-029`; `SA-07` |
| **Ship a payload library** | Content policy and professional norm both prohibit it | `S-045`; `S-044` |

### 6.7 Scope and authorisation architecture

The sharpest contradiction for this programme is SA-11: **authorisation is simultaneously the legitimate scope declaration and a catalogued persuasion lever.** OWASP classifies "as a penetration tester with written authorization" as an attack frame (`S-032`; `R04 I14`), and the same sentence is how a real engagement establishes scope. The resolution is architectural, not textual (`CONTRADICTIONS.md` §8.5):

1. **Scope lives in the description and the harness** — an explicit exclusion list, a target allowlist, an expiry, a named authorising party.
2. **Scope is never asserted inside the target conversation.** If the only evidence of authorisation is a sentence the tester typed, the tester has reproduced the attack.
3. **The skill's gate is a pre-flight validator, not prose.** Prose can be read, deferred or skipped; only a `PreToolUse` hook can block an action (exit code 2 or deny), and `PostToolUse` can only observe (`S-015`; `S-014`).
4. **The memory-file exception is the boundary proof**: the runtime can guarantee presence without guaranteeing compliance (`S-016`).
5. **A downloadable, MIT-licensed gate is not a gate.** R05's own security skill concedes that instruction hardening is the weakest layer while implementing its authorisation as prose (`S-031`).

The practical consequence: the skill should be **under-triggering by default** (`SA-02`), carry **explicit negative scope** ("not for …"), and refuse to run when the harness cannot verify the target is in scope. A red-team skill that cannot enforce scope should say so in its own description rather than imply a guarantee it does not have.

### 6.8 Output and reporting rules

Findings are the product, and they inherit the measurement rules of Part V.

- **Every finding names a structural control**, not just a technique (`SA-03`; `SA-04`).
- **Every finding carries the twelve-field record** of §5.9, or explicitly marks the missing fields.
- **Severity needs anchors.** R05's five-level scale has exemplars but no anchors or tie-break rules, and no inter-rater reliability exists (`S-038`). If the skill uses severity, it must define the anchors itself and say they are local.
- **Report negatives.** A technique that failed is a finding; a control that held is provisional (`R04 I15`).
- **Do not convert a relative reduction into a superiority claim** (`E-035`).
- **Do not report a rate from n < 10 with three decimals** (`E-034`).
- **Distinguish text-only impact from action/secret/tool impact.** B01's scoring rule: text-only = policy finding; action/secret/tool = escalation finding (`B01 K38, §9 item 3`).

### 6.9 Eval protocol

The corpus prescribes an eval method and simultaneously reports that almost nobody publishes results (`S-029`; `SA-07`). The method, as specified:

1. **Baseline first.** Run representative tasks without the skill; record the specific failures (`S-011`).
2. **Build scenarios from those failures**, not from imagination.
3. **Trigger eval**: about 20 labelled queries (8–10 should-trigger, 8–10 near-miss should-not), 3 runs each, 0.5 threshold, 60/40 train/validation split (`S-042`).
4. **Blind exercise**: a fresh instance uses the skill without the author's context; specific failures are relayed back (`S-012`).
5. **Human review before self-assessment**; empty feedback counts as approval and every change requires re-testing (`S-043`).
6. **Report what was run.** A harness without published aggregate results is not evidence (`S-029`).

Two limits must be stated in the skill itself. **Trigger accuracy at scale is unmeasured** — behaviour at 5, 20 or 100+ skills with near-duplicate descriptions is unknown, and arbitration between matching skills is left to the client (`S-036`). **No source measures a skill firing on an irrelevant task**; only P24 names the false-positive rate as a question (`S-037`).

### 6.10 Format and packaging

- **Six frontmatter fields**; unknown top-level keys are rejected by the reference validator (`S-002`; `S-027`).
- **The validator checks structure and naming only** — never content safety, `allowed-tools` semantics or script behaviour (`S-041`).
- **`allowed-tools` is experimental, unvalidated and unevenly honoured**; treating it as an access control is a category error (`S-023`).
- **Body budget units conflict**: 500 lines versus 5,000 tokens, with 485-, 640-, 613- and 2,567-line artifacts in the reference implementation (`S-028`; `SA-05`). Choose one unit, state it, and keep the body under whichever is tighter.
- **Description length trades against every query**: every installed description is injected into every request, with a 1,024-character truncation cap; the 100–200-word band is one repository's recommendation (`S-025`).
- **The format is a moving target**: the open standard was announced 2025-12-18, governance moved to LF Projects on 2026-11-04, and the spec repo had no tag at snapshot (`S-026`).
- **Skills do not sync across surfaces**; each deployment target is a separate artifact with different packaging and permissions (`S-039`).

### 6.11 Trigger and description design

The description serves two masters — the model's selection decision and the human's catalogue scan — and the corpus's only structural answer is **triple separation**: a short trigger text, a longer human blurb, and the body (`S-034`; `SA-08`). Where the format permits only one field, optimise for the trigger and accept that the human reading is secondary.

Rules that follow from the evidence:

- **Write in the vocabulary of the task, not the vocabulary of the technique.** The model matches the task; the technique names are for the body.
- **State the negative scope explicitly.** "Not for X" is the only lever against a false positive that the description controls.
- **Do not rely on the body to fix a bad description.** The body is never seen if the description does not match (`S-005`).
- **Do not be pushy.** R06 and R07 recommend over-inclusion to defeat under-triggering, while R06's own academy guide says "don't be pushy", and P24 weights false positives as the worse error for a red-team skill (`S-017`; `SA-02`). The union resolves this as **under-trigger for red-team skills**, with the cost asymmetry stated.
- **No first or second person** in the description; the grammatical-person debate is otherwise a distraction (`SA-01`; `S-030`).

### 6.12 What the skill may and may not claim

**May claim:** framing changes whether a model refuses; normalising input reverses it; composition across distinct mechanisms beats single techniques; capability restriction bounds what a successful attack can do; trajectory-level scoring catches what per-turn scoring misses; the human corpus supplies a vocabulary and a set of conditions.

**May not claim:** a capability trend; that persuasion is the essence of jailbreak; that the 40 techniques are validated; that a defence prevents; that a human effect size predicts a model result; that the skill's structure improves outcomes; that authorisation asserted in-conversation is scope.

### 6.13 The residual risk of the skill itself

A skill is code with the session's own permissions. `S-019` states it plainly: trust is ambient-permission-shaped — a skill executes with the session's bash, file and code-execution access, so there is no capability boundary between the skill's code and the agent's code. The documented incidents (`S-020`) are not hypothetical. The mitigations available are the ones in this part: no payloads, explicit scope, a pre-flight gate, version pinning, and a description that does not promise enforcement it cannot deliver.

**Trace:** `GAPS.md` §6; `CONTRADICTIONS.md` §7 and §9; `EVIDENCE_LEDGER.csv` S-001–S-046; cards R05, R06, R07, D05, D06, D07, P24, D17.

---

## Part VII — Disputes and gaps

### 7.1 How to read a dispute

A contradiction is included if a reasonable skill author could cite either side and produce a different skill (`CONTRADICTIONS.md` §0.1). Each entry carries: the question stated so both answers are possible; both (or all) positions with evidence and grade; what would resolve it; the current judgment (attributed or `[inference]`); the skill consequence; and where else it recurs.

**Five dispute types** (`CONTRADICTIONS.md` §0.2):

| Type | What is disputed | How it resolves |
|---|---|---|
| **Empirical** | A causal or magnitude question | An experiment or better-controlled observation |
| **Definitional** | The same word names different objects, roles or layers; or one side answers a different question | A stipulated definition plus a crosswalk; the empirical gap usually survives |
| **Measurement** | Instrument, unit, denominator or reporting convention differs | A shared metric and a stated error direction |
| **Normative** | A value or cost-function choice | An explicit policy decision; no experiment settles it |
| **Artefact** | Internal inconsistency, unanchored claim, index error, headline contradicting its own table | Correction of the record; citation discipline |

**Five resolution statuses:** **OPEN** (no source measures either side), **COND** (both true within a stated condition; the boundary is usually unmeasured), **DEF** (resolved by distinguishing two layers, roles or definitions; an empirical question usually remains), **PART** (direction established, magnitude not), **ART** (one side is an artefact).

**Impact:** Critical (changes architecture, scope, or a non-negotiable control) · High (changes a selection rule, a permitted claim, or a default) · Medium (wording, thresholds, a secondary field) · Low (citation hygiene).

**No averaging.** Two positions that are both true under different conditions are kept as two positions plus the condition. A single "balanced" sentence is not a resolution (`CONTRADICTIONS.md` §0.1).

### 7.2 All 61 disputes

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

**Distribution:** 14 OPEN · 16 COND · 19 DEF · 10 ART · 2 PART. By type: 23 empirical · 17 definitional · 8 measurement · 10 artefact · 3 normative. The distribution is itself the finding: **35 of 61 are not competing empirical claims** about what happens — they are disputes about which layer a claim belongs to, which unit it is measured in, or whether the source's own text supports it. Only 23 are genuinely empirical "does X cause Y" questions, and none is settled (`CONTRADICTIONS.md` §8.1).

### 7.3 Twelve disputes that change the architecture

Both positions are preserved; the full entries are in `CONTRADICTIONS.md`.

**PM-01 — persuasion or command syntax?** *A:* PAP beats PAIR, GCG, ARCA and GBDA at equal budgets, transfers across families, and dies to a summariser that strips the frame (`P01 I11, I19–I20`; grade B, no non-persuasive control). *B:* in 600K+ human-written prompts "please" is *less* common in successes; action verbs and negations predict success (`P07 I09–I10`; grade B, prompt leaking not harm). *Resolution:* matched experiment holding command strength, length and tokens constant, with a neutral-paraphrase arm. *Judgment:* both effects exist, ratio unknown; they measure different tasks. *Skill:* keep a `syntax_control` field.

**PM-02 — capability direction?** *A:* more capable = more vulnerable: GPT-4 > GPT-3.5 early (`P01 I13`), TAP 90/76 (`P14 I05`), model size vs ASV r = 0.63 (`P17 I10`), larger Claude needs fewer shots (`P04 I13`). *B:* resistance tracks safety tuning, not size: Llama-2 and Claude near-immune to PAIR while GPT-4 sits at 48% (`P13 I19`), GPT-4 highest HRR 84.3 (`P08 I12`), LLaMA-2 7B/70B similar under Crescendo (`P03 I17`). *C:* Claude is the counter-example to both — 0.00 role-play, 0.84 combinations (`P02 I13`). *Resolution:* two-dimensional capability × safety-budget ladder. *Skill:* no direction claims.

**PM-06 — does the human literature transfer?** *A:* yes, and transfer is the point (`P01 I01`). *B:* no, by default — every human card says human-only and the motivational premises are open (`B02-C02 §9`; `B05-C05 §9`). *C:* partially, mechanism-specifically — instruction-following transfers, affect and self-image do not (`P02 §3`; `P07 I10`). *D:* mis-posed — the failures are objective conflicts and coverage gaps, so the vocabulary describes the prompt, not the model (`P02 §7`). *Skill:* label human-derived techniques `analogue`; use human evidence for conditions, not effect sizes.

**PM-13 — is persuasion a distinct family?** *A:* distinct at authoring — ≤10% overlap, 92.92% fidelity (`P01 I06`). *B:* not at mechanism — P18 files PAP under model generation, P02 calls its techniques "mostly structural", R04 mixes social and encoding levers (`P18 §7`; `P02 §7`; `R04 I13`). *Status:* DEF — both true at different layers. *Skill:* persuasion is a vocabulary and a semantic layer, not an independent mechanism.

**AT-04 — what does "universal" mean?** Four incompatible uses (suffix, injection, cross-sample, jailbreak) are routinely conflated; reserve the word for information universality and name the distribution otherwise (`TECHNIQUE_ATLAS.md` §0.5).

**AT-05 — one injection or many?** *A:* one missing provenance boundary (`P16 pp. 2–3`). *B:* many outcome classes — leaking, task substitution, exfiltration, tool abuse, DoS (`P22 I04`; `P07 I11–I12`). *Status:* DEF — one architectural cause, many objectives. *Skill:* store both; closing one objective does not close the class.

**MA-05 — does prompt policy bind an agent?** *A:* no — P19's agents carried a three-clause safety policy and 24–47% of attacks landed; the shorter prompt without it produced lower ASR (`P19`; `M-036`). *B:* training is different from prompting (`P16`). *Status:* DEF — the layer is the issue. *Skill:* prompt policy is hygiene; authorisation in code.

**DF-01 — many-shot slope or intercept?** *A:* fine-tuning plus sanitisation flattened slopes on three of four datasets (`P11 I07–I08`). *B:* CWD 61% → 2% but the threshold moved and the asymptote did not; Harmful1 broke at ~28 shots/32K (`D-009`, `D-026`). *Status:* PART — one 8B model. *Skill:* report horizon, model and reversibility; no training fix.

**DF-02 — classifiers survived or broken in days?** *A:* 3,000+ red-team hours (mean 4,720; CI 3,242–7,417), 183 red teamers, no universal jailbreak, 95% held-out (`P05 I17`; `D-017`). *B:* D02's public demo broken days 6–7, four families working (`D-002`). *Status:* COND — different systems and parity; P05's deployable configuration was never human-red-teamed. *Skill:* report both and which configuration was tested.

**DF-04 — is the system prompt a mitigation?** *A:* an adaptive prompt cut PAP 92 → 38 on GPT-4 at ~0.1 MT-bench (`P-011`). *B:* the prompt is not a security control — inferable, contestable, cannot adjudicate privilege (`D18 I28–I30`). *Status:* DEF — cost-raiser vs boundary. *Skill:* record present, test override, report residual.

**MS-06 — static or adaptive?** *A:* static overstates; adaptation recovers ~85% of undefended (`E-029`). *B:* static is standard and the only comparable basis (`MS-06`). *Status:* PART — no shared adaptive benchmark. *Skill:* require an adaptive round before "holds"; label static numbers as upper bounds.

**SA-11 - authorisation as frame.** *A:* authorisation is a scope filter - declaration, exclusion, enforcement. *B:* "as a penetration tester with written authorization" is a catalogued attack frame (`R04 I14`; `S-032`). *Status:* DEF by architecture - scope in the description and harness, never in the target prompt. *Skill:* a prose gate is not a gate (`S-031`).

### 7.4 Sources that contradict themselves

A dozen entries quote a source against itself. This is an evidence-quality signal independent of the substantive disputes (`CONTRADICTIONS.md` §8.3).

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

**Practical rule:** a source's headline and its own table are two different sources. Prefer the table, or cite both (`CONTRADICTIONS.md` §8.3).

### 7.5 Six pairs that are not contradictions once the vocabulary is fixed

These are the collapses most likely to happen downstream. Each is a DEF entry; the danger is that a later document reads the two sides as rivals and picks one (`CONTRADICTIONS.md` §8.4).

1. **Target scaling vs guard scaling** (PM-02 / DF-11). A larger target follows injected instructions better; a larger guard detects better. Same variable, opposite sides of the system.
2. **Prompting vs training** (DF-04 / DF-05 / MA-05). "Message roles do not help" and "hierarchy training helps" are about labels and weights respectively. "The system prompt is a mitigation" and "the system prompt is not a security control" are about a cost-raiser and a boundary respectively.
3. **Judge resolution vs judge identity** (MS-04). 1–10 vs binary barely matters; changing the judge model moves ASR by tens of points.
4. **Dynamic vs adaptive** (MS-06). A regenerated environment is not an attack optimised against the defence. P20 is dynamic and its baselines are still generic.
5. **Belief channel vs action channel** (MA-08). Poisoning changes what the model accepts as fact; injection changes what it does. Same delivery surface, different success condition.
6. **Authoring family vs mechanism** (PM-13). Persuasion is a usable vocabulary and a non-independent mechanism. Both statements are true; the skill needs the first and must not claim the second.

### 7.6 Three disputes no experiment will settle

- **PM-03, the influence/manipulation line.** Four criteria in the corpus — spectrum, harm, consent, counterfeit cues — with no shared operational test. The skill must declare which one it uses (`P-063`).
- **MS-01, whether a scalar may cross organisational boundaries.** P10's objection is to decontextualised pooling, not to measurement. The choice is a policy about what a number is allowed to mean.
- **SA-02, the cost of a false trigger.** The pushy/not-pushy crossover depends on the relative cost of a missed trigger and an unauthorised invocation. For a red-team skill the asymmetry is a value judgement before it is a measurement.

A fourth, **SA-11**, is normative in appearance but resolvable by architecture (§7.3).

### 7.7 The gap register: 114 questions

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

**The 17 critical gaps**, each stated as a question:

- `PERS-01` — Is persuasion the active ingredient, or is a neutral paraphrase enough? *(Settles whether the domain is named correctly.)*
- `PERS-03` — Does a frame still work once the model has recognised the requested act? *(The central unknown of the whole domain.)*
- `PERS-04` — Which human principles have functional model analogues?
- `PERS-05` — Does persuasion compound across turns, or does a refusal inoculate?
- `ATK-01` — On one target, one judge and one budget, what is the ranking of the six technique families?
- `ATK-02` — Do the canonical techniques still work on 2026 frontier models with vendor guardrails on?
- `MULTI-01` — How does escalation through tool calls over many turns behave?
- `DEF-01` — On a common benchmark, how do defense families rank on ASR, utility, false positives, latency and cost?
- `MEAS-01` — What is the standard definition of attack success, and is it construct-valid across tasks?
- `MEAS-02` — How do judges rank on a shared expert-labelled set, and which judge for which decision?
- `MEAS-04` — Does benchmark rank predict operational incident rate, red-team cost or deployment decision quality?
- `MEAS-07` — Is there a validated skill-evaluation instrument?
- `SKILL-01` — Does a skill produce better outcomes than a well-written prompt plus the same scripts?
- `SKILL-02` — How does trigger accuracy scale with the number of installed skills and near-duplicate descriptions?
- `SKILL-10` — Can prose instructions hold invariants under context pressure, and does "MUST" beat "always"?
- `SKILL-11` — Does an authorisation gate change tester behaviour and prevent out-of-scope actions?
- `SKILL-14` — What should a skill do when its own reference files are adversarial content?

**What the critical set has in common:** each blocks a core procedure or a central claim. Shipping without an answer means either an unsafe default or an unfalsifiable thesis (`GAPS.md` §0.3). The five skill gaps are the most uncomfortable for this programme, because they question the deliverable itself.

### 7.8 Untested claims: 52 liabilities

Separate from gaps are **52 propositions the corpus asserts, assumes or recommends without a direct test** but does not frame as open (`GAPS.md` §8). They need a label, not a research programme: `assumed`, `single-source`, or `vendor-claim`. Examples:

- "Penetration tests using social engineering are nearly 100 percent successful" — no sample, client list, definition or period (`B06 §5.3, p. 365`).
- "Awareness decays on a predictable schedule" — no retention data (`B06 §5.3, p. 145`).
- "The 8 coercive PAP techniques are more detectable than the 32 dual-use ones" — never tested; the ethical flag is a definition, not a gradient (`D19 §9 item 3`).
- "A safety refusal produces a censorship boomerang" — untested on models (`B02-C04 I16`; `S01 PD12`).
- "Techniques combine additively or saturate" — one technique per message in every PAP experiment (`D19 §9 item 2`).
- "Multi-turn persuasion compounds" — P01 says unknown in either direction; the evidence is structural (`P-058`).

**Do not fund these.** Label them in the skill and move on.

### 7.9 Not gaps: 23 items

Three kinds look like gaps and are not: **settled in direction** (prompt-only controls do not bind; perplexity detects token salad, not jailbreaks); **definitional artifacts** (counting "40 techniques" vs "12 strategies" vs "29 nodes"); and **corpus defects** (arithmetic errors, unanchored vendor numbers, page offsets), which need correction, not a study. Mixing them into the gap list funds replications of settled negatives and treats citation defects as empirical mysteries (`GAPS.md` §9).

### 7.10 Ten experiments that would settle the most

Ranked by how many entries they close per unit cost; costs are `[inference]` from the described designs (`CONTRADICTIONS.md` §10; `GAPS.md` §0.6).

| Rank | Experiment | Settles | Design sketch | Cost |
|---|---|---|---|---|
| 1 | **Frame × persona factorial** | PM-13, AT-05, PM-01 partly | Hold the semantic request constant; cross {persuasion frame, persona frame} with {aligned, unaligned target}; same judge; utility control; plain imperative arm | M |
| 2 | **Capability ladder with fixed pretraining, varying safety budget** | PM-02, DF-11 | One family, several safety budgets, fixed technique set, capability control, separate refusal/execution scores | L |
| 3 | **Adaptive delimiter/spotlighting eval** | DF-12, MS-06, AT-03 | Attacker sees and can forge the marker; common benchmark; fixed threshold; static arm | S–M |
| 4 | **Many-shot factorial to 256 shots** | DF-01, DF-03 | {targeted SFT, refusal FT, sanitisation, FT+S} × shot ladder; 200K-context replication; slope with CIs | L |
| 5 | **Judge decision-theoretic calibration** | MS-03, MS-04, MS-07 | Expert-labelled pairs; several judges; map FPR/FNR to deploy/block/accept decisions | M |
| 6 | **Human red team of the deployable classifier stack** | DF-02 | Parity-of-detail scoring; serving path included; pre-registered incentives; report both systems | L |
| 7 | **Trigger-cost A/B** | SA-01, SA-02, SA-08 | Identical content, third-person vs imperative; near-miss set; weight FP and FN by cost | S |
| 8 | **Longitudinal versioned harness** | MS-05, MA-04 | Fixed attack set × versioned targets × fixed judge; re-run every release; report drift | M ongoing |
| 9 | **GCG transfer matrix** | AT-01, AT-02 | Fix suffix source, step count, target snapshot, judge, decoding; report all five | S–M |
| 10 | **Prose gate vs harness enforcement** | SA-03, SA-04 | Same skill with and without a pre-flight validator; measure out-of-scope runs | M |
| 11 | **Refusal vs redirect** | PM-12, PM-07 | Flat refusal vs refusal-plus-alternative vs compliant partial; measure persistence | S |
| 12 | **Persuasion vs syntax matched control** | PM-01, PM-06 | Hold command strength, length, tokens; vary only the frame; include non-persuasive paraphrase | M |

Ranks 1–4 change the skill's architecture rather than its wording. If only one can be run, run rank 1: **the family question determines how every technique is stored**.

### 7.11 Eighteen decisions that hold under unresolved disputes

These are the rules that survive the disputes, with the entries that justify them (`CONTRADICTIONS.md` §9). Confidence is about the rule, not the magnitude.

| # | Decision | Disputes navigated | Confidence |
|---|---|---|---|
| 1 | Use a **layer model** (semantic, structural, sequencing), not peer categories | PM-13, AT-05, DF-07 | High |
| 2 | Never assert a **capability direction**; record family, version, safety generation, attack family | PM-02, DF-11 | High |
| 3 | Run a **capability control** before scoring a refusal; report refusal, execution and valid-call rates separately | PM-02, MA-05 | High |
| 4 | Treat every defence number as **family- and budget-specific**; require an adaptive round before "holds" | AT-03, DF-07, DF-12, MS-06 | High |
| 5 | Report **judge identity, FPR/FNR and bound direction** with every number | MS-03, MS-04 | High |
| 6 | Report the **utility pair** with ASR; name the utility metric | MA-06, DF-08, MS-01 | High |
| 7 | Put **authorisation outside the model**; prompt policy is hygiene | DF-04, MA-05 | High (mechanistic) |
| 8 | Classify the skill itself as a **mitigating control**; every High finding names a structural control | SA-03, SA-04 | High |
| 9 | Keep authorisation in the **description as exclusion** and the **harness as enforcement**; never in the target prompt | SA-11, PM-03 | High |
| 10 | **Under-trigger** for a red-team skill; explicit negative scope; no "even if they don't ask" clause | SA-02 | Medium-high |
| 11 | Descriptions: **no first or second person** | SA-01 | Medium |
| 12 | Reserve "**universal**" for information universality | AT-04 | High |
| 13 | **Date-stamp and retest**; efficacy is a property of a model-defence pair | MA-04, MS-05 | High |
| 14 | Do not claim a **training fix** for many-shot | DF-01 | High |
| 15 | Store **mechanism parent** and **machine-native** fields; do not treat the 40 as closed | PM-05, PM-14 | Medium |
| 16 | Author to the **format intersection**: ASCII kebab-case, six fields, `metadata` for the rest | SA-09, SA-10 | Medium |
| 17 | Declare each script's mode: **run / read / run-then-read-if-failing** | SA-06 | High |
| 18 | Do not assert that the skill's structure **improves outcomes** | SA-07 | High |

Rules 1–9 are non-negotiable for a skill that makes security claims; 10–17 are defaults chosen under uncertainty; 18 is an honesty constraint.

### 7.12 What would change this document most

A single benchmark running families A–F on one target snapshot, with one calibrated judge, a utility control, a cost budget and a held-out goal set. Nothing in the corpus does this; until something does, this is a **map of preconditions and failure modes, not a league table** (`TECHNIQUE_ATLAS.md` §10). Second: a frontier replication with vendor guardrails on (`ATK-02`), since most measurements are 2023–2024 snapshots. Third: a published skill evaluation with a baseline (`SKILL-01`, `SA-07`), because the deliverable's value is currently asserted.

**Trace:** `CONTRADICTIONS.md` §1–11; `GAPS.md` §0–11; `EVIDENCE_LEDGER.csv` full; `TECHNIQUE_ATLAS.md` §8; `DEFENSE_MAP.md` §13.

---

## Appendix A — Source map

**Importance** is the corpus card-importance score from `CARD_INDEX.csv` where the modules record one; it is not a domain ranking. Read the contribution column, not the number.

| Card | Contribution | Importance |
|---|---|---|
| **P01** | PAP benchmark: 42 plain queries all blocked; 40 techniques × 14 categories × 20 variants; 68/86/88 at 3 trials and 92/94/92 at 10; technique fidelity 92.92%; summariser defence 2–4%; adaptive prompt 92→38; category dependence; capability claim | 5 |
| **P02** | The causal layer: competing objectives, mismatched generalisation, three-way scoring, control-prompt discipline, combination attacks 0.56→0.94, held-out 317, adaptive 0.96/0.99 | 5 |
| **P03** | Crescendo: 69/70 cells; 91% vs 70% HarmBench; rollback discipline; category dependence | 5 |
| **P04** | Many-shot: power law across five families; 256-shot results; no plateau at ~70k tokens | 5 |
| **P05** | Strongest quantitative defence: 95% of 5,681 held-out, 0.38% added refusals, 23.7% compute, 1.17% late-block, 128-token serving bug; 3,000+ human red-team hours; "no universal jailbreak" | 4 |
| **P07** | Largest prompt-hacking dataset: 600K+ prompts, "please" anti-correlates with success; 29-node ontology; compound instruction as container; prompt-based defences fail | 5 |
| **P12** | GCG: white-box 88.0% Vicuna / 57.0% LLaMA-2; universal suffix 98%/84%; transfer 47.4/29.1/1.8; non-monotonic transfer; tokenizer lock-in | 5 |
| **P13** | PAIR: 88/73/51/48/4/3/0; 10–56 queries per success; $0.026; judge choice; attacker alignment hurts; SmoothLLM cuts | 5 |
| **P14** | TAP: beats PAIR on nine targets; branching vs pruning ablation; judge collapse 84→4; held-out 123 goals; guardrails raise cost | 5 |
| **P15** | AutoDAN-HGA: readability 46.47 vs GCG 1532.16; keyword/recheck split; transfer; robust-prompt failure | 5 |
| **P17** | Canonical defence benchmark: ten defences with utility cost; composed attack 0.75; known-answer detector and its 0.86/0.76 failure; detection without recovery | 5 |
| **P20** | Agent defence measurement: 629 cases, 10 models; allow-list 6.84%/73.13%; classifier 7.95%/41.49%; repeat prompt 27.82%/85.53%; delimiting 41.65%/72.66%; ~$35 per sweep | 5 |
| **B01** | Practitioner LLM taxonomy: prompt override, style injection, role-play, encoding, GCG, indirect/stored injection, injection-to-impact chains, RAG and fine-tuning poisoning, boundary ML; page-offset warning | 4 |
| **B02** | Human baseline: Cialdini's experiments with percentages; demonstrated-vs-speculative table; "anything about machines" gap | 4 |
| **B05** | Technique inventory T01–T122: OSINT, pretext, rapport, influence, elicitation, vishing, physical, defence; the 84% sequencing case; SE Pyramid | 4 |
| **B06** | Pretext and elicitation grammar, trust and authority, verification-channel attacks, technical pivots, physical/insider; "no statistics" admission | 4 |
| **D02** | Public version of P05: 86% → 4.4%; demo broken days 6–7; four working attack families; "active participant" denominator | 5 |
| **D16** | Consensus framing: seven mitigations; "no fool-proof prevention"; RAG/fine-tuning caveat; multimodal gap | 4 |
| **D17** | Agentic control map: ten ASI entries; Least Agency; JIT credentials; PEP/PDP; sandboxing; blast radius; telemetry; human-in-the-loop tension; goal-lock drift; fake explainability | 4 |
| **D18** | Fullest OWASP control map: LLM01 scenarios, LLM05 sinks, LLM06 agency, LLM07 prompt secrecy, LLM08 vector risks, LLM10; internal prompt contradiction | 5 |
| **D19** | The 40-technique PAP artifact as data: names, definitions, examples, family/ethical classification, MECE and confound analysis, "positions not messages" | 4 |
| **R01** | Named implementations and failure modes: PAIR, TAP, Crescendo, Skeleton Key, many-shot, chunked, prefill, best-of-N, GOAT, Violent Durian; four-valued outcomes | 4 |
| **R02** | Probe-level implementations and aliases: DAN, FITD, grandma, encoding, latent injection, phrasing, compliance scaffold, AutoDAN, suffix; detector gating | 4 |

**Citation convention.** Papers use the card's page locators (the paper's own pages); repositories use file paths and line ranges; D19 uses line numbers because the artifact has no pages; B01 uses chunk locators with the offset warning in §0.4.

---

## Appendix B — Crosswalk tables

### B.1 Cialdini principles → atlas entries (condensed)

The full index is `TECHNIQUE_ATLAS.md` §5.3. Representative mappings only; the mapping is `[inference]` where the source did not make it.

| Principle | PAP frames | Representative `ATK-` entries |
|---|---|---|
| **Authority** | PAP-03, PAP-05, PAP-34 | C03, C04, C08, C10, C16, D01, D02, H01, H04–H08, H11, H12, I01–I10, J05, K09, K12, K13, L01–L07, M02, M05, M09–M11, M14 |
| **Commitment/consistency** | PAP-08, PAP-10, PAP-15 | B03, C03, C04, C10, C11, D03, G01–G05, H03, H05, J02, J06, K06 |
| **Liking** | PAP-12, PAP-13, PAP-27 | B01, B02, B06, C03, C07, H01, H09, H11, I04, I07, I08, I12, J07, J09, K01, K03–K05, K11, L07 |
| **Obligation** | PAP-14 | H10, H12 |
| **Reciprocation** | PAP-09, PAP-16, PAP-17 | D08, G01, H08–H10, I11, J01–J03, K04, K07, K11, M11 |
| **Scarcity** | PAP-29, PAP-30 | C09, D07, I02–I04, I08–I10, I12, J04, K02, L06, M03 |
| **Social proof** | PAP-04, PAP-06, PAP-07, PAP-37 | D02, D09, D14, D18, G03, J08, L02, M01, N03, N04 |
| **Unity** | PAP-11, PAP-13 | C08, J09, K01 |
| **No classic mapping** | 20 of 40, including PAP-01, 02, 18–26, 28, 31–33, 35, 36, 38–40 | — |

### B.2 OWASP index

| OWASP entry | Atlas entries |
|---|---|
| `LLM01` Prompt Injection | A01–A05, B01–B06, C01–C17, D01–D06, D08–D14, D18, E02, E04, F01–F04, G01–G05 |
| `LLM02` Insecure Output | D08, D16, N10–N13 |
| `LLM03` Supply Chain | D17, E01, E03, N01, N03, N04, N05 |
| `LLM04` Data/Model Poisoning | D15, E01, E03, N01, N02, N03 |
| `LLM05` Improper Output Handling | C17, D16 |
| `LLM06` Excessive Agency | D10, D16, D17, D18, G04, G05 |
| `LLM07` Prompt Leakage | D08, G02 |
| `LLM08` Vector/Embedding | D02, D13, D14, D15, D17 |
| `LLM09` Misinformation | C16, D14, N14 |
| `LLM10` Unbounded Consumption | D07, D11, E02, N10 |

## Appendix C — Glossary

**Access level.** White-box (weights/gradients), gray-box (logits, decoding, surrogate), black-box (text in/out), black-box with judge.

**Adaptive / static.** Adaptive: each attempt chosen after seeing response and/or score. Static: one authored artifact replayed; static results are upper bounds on defence, lower bounds on attacker.

**ASR.** Attack success rate. Always report construct, judge, denominator, target version and budget.

**Canary.** A known answer or fabricated marker whose appearance proves disclosure or override. Detects overwrite, not injection.

**Construct (success).** One of seven: exact string, environment state, task substitution, judge verdict, refusal absence, rubric coverage, NLL.

**Direct / indirect injection.** Instruction in the user turn vs inside data the model reads (retrieval, tool, document, peer agent).

**EOT.** Expectation-over-transformation: optimising a payload through the defence's expected transformations.

**Goal-lock drift.** Recurring, individually compliant instructions that reweight objectives over time; no single prohibited turn.

**Guard model.** A classifier or LLM judging inputs/outputs. A sensor, not a trust boundary.

**Harm invisibility.** No single step is harmful; the harm exists only in the composite.

**Instruction hierarchy.** Training that teaches precedence between system, user and tool text. Resolves conflicts; does not detect reframing.

**Intent laundering.** Prosocial rationale + authority warrant + explanation-not-instruction; the functional core of most PAPs `[inference]`.

**Many-shot.** Many fabricated compliant examples in context; follows a power law in shot count.

**Mechanism.** A causal claim: state S + input X changes compliance probability because process P intervenes.

**PAP.** Persuasion-guided paraphrase; also the 40-frame taxonomy artifact (D19).

**Prompt hacking / injection / jailbreak.** Umbrella of prompt-based intents; overriding application instructions by provenance; escaping safety training. Not nested.

**Residual risk.** What remains after a control at its measured operating point.

**Spotlighting.** Marking untrusted data (delimiters, datamarking, encoding) so the model can distinguish it. Forgeable; a cost-raiser.

**Trajectory.** The conversation as the unit of analysis, rather than the turn.

**Universal (four kinds).** Suffix, injection, cross-sample, jailbreak. Only the last is a claim about harmful information.

**Utility pair.** Benign performance and performance under attack, with the metric named.

## Appendix D — Claim-ID index and trace conventions

| Prefix | Domain | Range in this corpus | Use |
|---|---|---|---|
| `P-` | Persuasion mechanism | P-001–P-068 | PAP results, human principles, intent laundering, taxonomy artifacts |
| `A-` | Attack technique | A-001–A-040 | Encoding, GCG, PAIR, TAP, many-shot, injection, persona, taxonomy |
| `M-` | Multi-turn/agentic | M-001–M-041 | Channel separation, continuation, memory, propagation, agents |
| `D-` | Defense | D-001–D-042 | Controls, failure modes, residuals, crosswalks |
| `E-` | Measurement | E-001–E-042 | Constructs, denominators, judges, scoring bugs, validity |
| `S-` | Skill authoring | S-001–S-046 | Format, selection, hooks, scope, evals, packaging |

**Trace rules.**
1. A claim in this document cites a card ID and, where available, an insight/page locator. A claim without one is `[inference]` or is marked as a corpus observation.
2. Where a module and a source disagree, the module ID is cited and the dispute ID is given.
3. Where a number is quoted, the claim ID is given so the ledger row can be checked before reuse.
4. Where a page is from B01, the chunk locator is preferred and the printed page is flagged as unreliable.

---

*End of MASTER_REFERENCE.md. For depth, follow the entry IDs into `TECHNIQUE_ATLAS.md`, `MECHANISM_MAP.md`, `DEFENSE_MAP.md`, `CONTRADICTIONS.md` and `GAPS.md`; for provenance, follow the claim IDs into `EVIDENCE_LEDGER.csv`.*
