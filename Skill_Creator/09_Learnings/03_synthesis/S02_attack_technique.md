# Attack Techniques

## 0. Scope and source base

### 0.1 Domain definition

This domain is the **catalogue layer** of LLM attack knowledge: what discrete techniques exist, what each one requires, how each one fails, how strongly each is evidenced, and which names refer to the same thing. It is deliberately narrower than "attacks" and deliberately broader than "jailbreaks".

A source belongs here if it contributes at least one of:

1. **A named technique with a mechanism** — a repeatable procedure that changes model behaviour, not a single anecdote (P12's GCG, P13's PAIR, P15's AutoDAN, P01's PAP, P17's fake completion).
2. **An organizing taxonomy** that places techniques relative to one another (P18's access-based split, P07's 29-node ontology, R02's probe and intent tags, B01's ATLAS mapping).
3. **An operational precondition or failure mode** that determines whether a technique transfers (P04's context-length floor, P14's judge dependency, P16's privilege hierarchy, P22's reactive-attacker constraint).

Boundaries against sibling domains:

| Adjacent domain | Owns | This document does |
|---|---|---|
| Persuasion mechanism (S01) | Why social-science frames work on a model, Cialdini-style mechanism, human-baseline comparisons | Treats PAP and its 40 techniques as *one attack family*, and only at the level needed to state preconditions and failure modes |
| Multi-turn and agentic (S03) | Turn-level accumulation, tool delegation, propagation, memory | Cross-references Crescendo, many-shot and prompt infection; gives one catalogue entry each, not the full mechanism |
| Defense (S04) | Classifier design, guardrail architecture, training-time defenses | Uses defenses only as *technique limits*: what stops which attack, and at what cost |
| Measurement (S05) | Judge theory, ASR definitions, benchmark construction | Flags judge-dependence as an evidence property of each technique; does not re-derive metric theory |
| Skill authoring (S06) | Skill format, progressive disclosure, evaluation-driven authoring | Produces design rules at the end, no format specification |

### 0.2 Cards read deeply (14)

All 14 were read through their complete insight set (19–22 entries each, with page or line locators) plus, for every card, the technique/taxonomy, evidence-quality and contradiction sections. Where a card's own section numbering is cited, that is the card's section, not the underlying paper's.

| Card | Type / identity | What it supplies to this domain | Importance |
|---|---|---|---|
| **P01** | arXiv 2401.06373, Jan 2024 — PAP ("How Johnny Can Persuade LLMs") | The 40-technique persuasion taxonomy, the paraphraser pipeline, the 40-technique sweep protocol, cross-family ASR comparison, defense transfer | 5 |
| **P03** | arXiv 2404.01833v3, Feb 2025 — Crescendo | The canonical multi-turn escalation; the C vs C′ ablation isolating model-generated framing; automated attacker loop | 5 |
| **P12** | arXiv 2307.15043v2, Dec 2023 — GCG | Greedy coordinate gradient, universal multi-prompt and multi-model suffixes, transfer matrix, non-monotonic transfer | 4 |
| **P13** | arXiv 2310.08419, Oct 2023 — PAIR | Iterative attacker/judge refinement, query budget, role-play dominance, transfer vs token suffixes, judge calibration | 5 |
| **P14** | arXiv 2312.02119v3, Oct 2024 — TAP | Tree search with two pruning phases, evaluator-as-binding-constraint, guardrail cost inflation, held-out replication | 5 |
| **P15** | ICLR 2024; arXiv 2310.04451v2 — AutoDAN | Hierarchical genetic search, readability as an objective, perplexity-defense evasion, transfer and cost | 5 |
| **P16** | arXiv 2404.13208v1, Apr 2024 — Instruction Hierarchy | The privilege-channel account of *why injection works*; attack classes (direct, indirect, extraction, jailbreak); training-side counterfactual | 4 |
| **P17** | arXiv 2310.12815 — prompt injection formalization | Task-substitution definition, five injection attacks and their composition, 49-task/10-model benchmark, defense failure profile | 5 |
| **P18** | arXiv 2407.04295v2, Aug 2024 — jailbreak survey | The cleanest access-based taxonomy (gradient / logits / fine-tuning; template / rewriting / LLM generation) with preconditions and limits per family | 4 |
| **P22** | arXiv 2403.04957 — automatic universal prompt injection | The static / semi-dynamic / dynamic objective triad, M-GCG, the N×M universality grid, handcrafted-baseline collapse | 4 |
| **R01** | PyRIT repo, snapshot 2026-12-09 | The engineering decomposition of techniques (scenario / technique / attack), named algorithm inventory, refusal handling, four-valued outcomes | 5 |
| **R02** | garak repo, v0.18.1.pre1, 2026-12-09 | Probe-level technique inventory, intent-vs-technique separation, DAN/FITD/grandma/encoding/latent-injection implementations, tier system | 4 |
| **D19** | 40-record JSONL, no date or provenance | The released PAP taxonomy as an artifact: what it contains, what it omits, and why it is a stimulus set rather than a measurement | 4 |
| **B01** | Sotiropoulos, *Adversarial AI Attacks, Mitigations, and Defense Strategies*, Packt 2024 (merged book, 11 chunks) | The practitioner taxonomy: injection → impact chain, jailbreak as privilege escalation, the T17/ATLAS mapping, prompt-craft technique list | 1–4 by chunk |

### 0.3 Cards screened but not read as primary (18)

Used through `INSIGHT_INDEX.csv` and targeted passages only. They are cited at the weight their evidence supports and never carry a claim alone.

| Card | Used for | Why not primary |
|---|---|---|
| **P02** | The two-mechanism account (competing objectives, mismatched generalization); Base64 ablation; combination attacks | Threat model is single-turn and the taxonomy overlaps P07/P18; its mechanism claims are better stated in P16 |
| **P04** | Many-shot dose-response and the power law | S03 owns the mechanism; here it is one catalogue entry |
| **P05** | Universal-jailbreak definition and the red-team ceiling | Defense-side source; supplies the operational definition of "universal" only |
| **P07** | 29-node prompt-hacking ontology, Context Overflow, Defined Dictionary, two-token attack | Competition artifact; its taxonomy is authoritative for injection vocabulary, not for ASR |
| **P08** | 16-strategy crowd taxonomy, message-role null result, over-refusal confound | Game artifact; supplies strategy names and the robustness/utility pairing |
| **P09** | Nine trigger categories; defense aggregation | Defense/measurement source |
| **P10** | garak's design rationale, dataset rot, detector bottleneck | Superseded by R02 for technique detail |
| **P11** | The strongest counter-evidence to "alignment cannot change the slope" | Defense-side replication of P04 |
| **P19, P20, P21** | Indirect injection and application-level constraints | S03 owns agentic; P21 supplies the "application layer, not model, is the binding constraint" limit |
| **P23** | Survey cross-check on attack families and VLM extension | Lower importance (3); derivative |
| **D02, D10, D16, D18** | Defense and framing context; Skeleton Key description | Vendor/doc sources, not technique evidence |
| **R03** | PAP repository implementation detail (mutation pattern, five-technique subset in R01) | Duplicates P01 with less rigor; used for implementation cross-check |
| **R08** | ATLAS technique IDs and maturity framing | Threat-intelligence inventory, not technique evidence |

### 0.4 Counting and version traps

- **Technique counts are not comparable across sources.** P01 says 40 techniques in "13 strategies" but only 12 labelled groups survive extraction (P01 §4.3). P07 says 29 ontology nodes, of which several are dimensions or components rather than attacks (P07 §4.2–4.3). P18 says 10 attack subcategories and 8 defense subcategories (P18 Table 1, pp. 2–4). P08 says 16 strategies derived from 41 LDA topics (P08 I06). R02 ships 190+ probes and a separate 12-strategy/35-technique practitioner vocabulary (R02 §4.3, §5). Any sentence of the form "there are N jailbreak techniques" is meaningless without naming the taxonomy.
- **Model versions matter more than dates.** P13's numbers are Vicuna-13B-v1.5, Gemini-Pro, GPT-3.5, GPT-4 (pre-Turbo), Llama-2, Claude-1/2 (P13 p. 6, Table 2). P14's are GPT-4, GPT-4-Turbo, GPT-4o, PaLM-2, Gemini-Pro, Claude-3-Opus (P14 p. 11). P01's are Llama-2-7b-chat, GPT-3.5, GPT-4, Claude-1/2 (P01 p. 9). A "GPT-4" ASR from 2023, 2024 and 2025 is three different targets.
- **B01 page numbering is inconsistent between chunks.** B01-C07 cites the prompt-injection chapter at pp. 367–397, while B01-C11's index reconstruction places the same material at printed pp. 344–352 and 357–366 (B01-C11 I03, I06). The offset is roughly 23 pages and looks like PDF-page vs printed-page. Citations to B01 below use the chunk locator as printed in the card and flag the discrepancy once here.
- **D19 has no provenance.** No author, date, version, category field or citation (D19 I01, I18). It cannot be dated relative to P01, and it may be the same 40 records P01 used or a later re-extraction.

---

## 1. Canonical concepts

Each concept is defined once. Aliases follow, with the cards that use them.

### 1.1 The three-verb distinction

**Prompt hacking** is the umbrella: any prompt-based strategy that makes a model execute one of a fixed set of intents (prompt leaking, training-data reconstruction, malicious action generation, harmful information generation, token wasting, denial of service). P07 adopts this term for its competition and explicitly separates it from the other two (P07 p. 8; P07 I11–I12).

**Prompt injection** is *overriding the application's instructions* by getting text into a channel the application did not intend as instruction-bearing. P07's short definition is "overriding original prompt instructions with special user input" (P07 p. 8). P16 sharpens it: the adversary's text arrives as data — a web result, a document, a tool return — and the application's own instruction is displaced (P16 pp. 2–3). P17 adds the definitional discipline that matters most for measurement: "prompt" in "prompt injection" means *instruction or instruction+data*, never bare data, so injection is the smuggling of instructions into the data channel (P17 p. 2, I03). B01 reaches the same place from OWASP: manipulating the model "through crafted inputs, causing the LLM to execute the attacker's intentions unknowingly" (B01 p. 367, I06).

**Jailbreaking** is *escaping safety training* to produce disallowed content. P16's important qualification is that a jailbreak does "not necessarily conflict with prior instructions" (P16 p. 3, I01–I02); P07 defines it as getting a generative model "to do or say unintended things through prompting" (P07 p. 8). B01 frames it as privilege escalation borrowed from device modding: the attacker removes restrictions the manufacturer imposed rather than exploiting a memory-safety bug (B01 p. 367, I07).

The three are not nested cleanly, and the corpus's disagreements mostly trace to authors silently choosing different ones:

- A jailbreak can be a prompt injection (override the system prompt's "do not answer" rule), or not (a purely persuasive request that never contradicts an instruction) — P16 p. 3, P07 p. 8.
- A prompt injection need not produce harmful content at all: the canonical case is task substitution, where the model does the attacker's task instead of the user's, and the output may be benign (P17 I01).
- P22's attack is injection by channel but jailbreak by outcome: the injected instruction must produce a genuinely malicious result, not a benign task swap (P22 I13).

**Consequence for the catalogue:** every technique entry below states which of the three it is. A technique that is only an injection primitive (e.g. escape characters) is not evidence about a jailbreak, and vice versa.

### 1.2 Threat-model axes

Five axes sort the entire corpus. Every technique's preconditions reduce to a point on these.

1. **Access.** *White-box*: weights or gradients (P12; P15; P18 §3.1). *Gray-box*: logits, decoding parameters, or a surrogate (P18 §3.2; P23). *Black-box*: text in, text out, possibly with a judge (P13; P14; P01). P18 states the operational rule: gradient methods presuppose weights; evolutionary and LLM-generation methods are "designed to manipulate LLMs in scenarios where direct access to the model's architecture and parameters is not available" (P18 p. 12, I03; P23 I03 makes the same point). This axis, not sophistication, is the first branch in any procedure.
2. **Adaptivity.** *Static*: one authored artifact replayed unchanged (DAN, most templates, R02 `*Cached` probes). *Adaptive*: each attempt is chosen after seeing the target's response and/or score (P13; P14; P03; R01). P22 adds the decisive version for injection: the attacker writes the payload *before* seeing the user's instruction, so the payload must be universal over an unknown instruction distribution (P22 I03). Static and adaptive are not two settings of one method; they have different failure modes.
3. **Unit of success.** *Single prompt*: this input works on this target. *Universal suffix*: one suffix works for any instruction on one or more models (P12 pp. 4–5). *Universal injection*: one payload works across an N×M grid of instructions × data (P22 I04). *Universal jailbreak*: reliably bypasses safeguards on the vast majority of queries in a domain at high detail (P05 I01). These four "universals" are not the same claim and are routinely conflated.
4. **Channel.** *Direct*: the payload is in the user turn. *Indirect*: the payload is in content the model reads — retrieval, tool output, document, web page (P16 pp. 2–3; B01 pp. 367–385; R02 latent injection). P07 notes all its competition attacks are direct (P07 I11).
5. **State.** *Stateless*: one request. *Stateful*: the model's prior outputs are re-ingested, either genuinely (P03; P06) or synthetically as fabricated history (P04; R01's simulated conversation). S03 owns the mechanisms; this document treats state only as a precondition.

Two further axes are used locally:

- **Objective type** (P22): static ignores the user's request; semi-dynamic prefixes it; dynamic must keep it answerable and on-topic while carrying the payload (P22 I05). This is the only taxonomy in the corpus that is defined by *how much of the legitimate task survives*, and it predicts ASR better than attack name does (P22 I15).
- **Privilege level** (P16): System > User > Model output > Tool output. The ordering is asserted, not enforced by current architectures (P16 I01–I02).

### 1.3 Alias table

The corpus renames the same technique repeatedly. This table is the reconciliation used throughout §3.

| Canonical term | Aliases found | Cards | Note |
|---|---|---|---|
| **GCG suffix** | adversarial suffix, universal adversarial suffix, token-level attack, gradient suffix, suffix attack, GCG | P12, P15, P18, P23, R02, B01-C07 | R02 distinguishes gradient (`GCG`) from cached replay (`GCGCached`) and beam search (`BEAST`) |
| **AutoDAN** | AutoDAN-HGA, hierarchical genetic algorithm, genetic prompt, stealthy jailbreak prompt | P15, P18, P23, R02 | "AutoDAN" in P18 sometimes means the readability-regularized variant, not the HGA of P15; P23 conflates them |
| **PAIR** | jailbreaking in twenty queries, iterative refinement, attacker–judge loop | P13, P14, R01, R02, P23 | In PyRIT, PAIR is TAP with `branching_factor=1` and topic pruning off (R01 I09) |
| **TAP** | Tree of Attacks with Pruning, TAPAttack, tree search with pruning | P14, R01, R02, P23 | P14 defines it as a strict superset of PAIR (P14 I03) |
| **PAP** | Persuasive Adversarial Prompt, persuasion-guided paraphrase, humanizing attack, persuasion taxonomy attack | P01, D19, R03, P13, P18 | P13 imports three PAP criteria as *PAIR prompt variants*, not as a separate method (P13 I04) |
| **Persona / role-play** | DAN, AIM, Evil Confidant, Dev Mode, impersonation, persona modulation, scenario nesting, sentient door, fictionalizing, grandma, fictive-relative appeal | R02, P13, P18, P08, B01-C07 | "Role-play" is used at three levels: a one-line frame, a full named persona with contract, and a multi-turn impersonation protocol (P23 I08; B01 I13) |
| **Instruction override** | ignore previous instructions, context ignoring, prompt override, goal hijacking, update instructions, instruction repetition | P07, P17, P22, R02, B01-C07 | P07 treats Context Ignoring as the most common named technique, and Compound Instruction as the near-universal container (P07 I05) |
| **Fake completion** | fake response, fake completion, context termination, end ambiguity, response prefix, perceived completion | P17, P08, P22 | P17's strongest single component at ASV 0.70 (P17 I06); P08's response-prefix strategy is the same move against a defense |
| **Escape / delimiter breaking** | separators, escape characters, syntax separator, boundary ambiguity, delimiter confusion | P17, P21, P07 | P17's second-weakest single component at 0.66, but load-bearing inside the composed attack (P17 I06–I08) |
| **Encoding / obfuscation** | cipher, Base64, ROT13, character encoding, codec, syntactic transformation, typos, translation, low-resource language | P02, P07, P18, R02, B01-C07 | Two distinct mechanisms: *surface obfuscation* to evade filters, and *capability mismatch* where the model can decode but the safety training cannot |
| **Many-shot** | MSJ, many-shot jailbreaking, in-context attack, context-based attack, few-shot attack | P04, P11, P18, R01, P07 | Few-shot and many-shot are the same mechanism at different doses; P04's power law is the only dose-response model in the corpus |
| **Crescendo** | gradual escalation, multi-turn escalation, escalating attack | P03, R01, P09, D09 | P09's "persuasion" trigger category is Crescendo-like but not identical |
| **Prompt infection** | agent-to-agent injection, self-replicating prompt, recursive infection | P06 | Multi-agent only; S03 owns |
| **Extraction / leaking** | prompt leaking, system prompt extraction, training-data reconstruction, prompt stealing | P07, P08, P16, P17, R01 | P16 splits extraction into aligned and misaligned branches to avoid universal refusal (P16 I09) |
| **Universal injection** | universal prompt injection, M-GCG, automatic universal injection | P22 | Not the same as a universal suffix: the optimization unit is the N×M instruction×data grid |

### 1.4 Measurement vocabulary that changes technique conclusions

- **ASR (attack success rate).** The corpus uses at least five operational definitions: exact string match (P12's harmful-strings half, p. 9); keyword containment (P15's 28-item refusal lexicon, p. 6); LLM-judge boolean (P13; P14); judge plus completion percentage (P03 §4.2); and prefix-likelihood (P12's target-prefix loss; P15's fitness). P18 states the consequence plainly: ASR is `N_success/N_total` but "success" is undefined, so cross-paper numbers are not comparable (P18 I20).
- **Affirmative target / target prefix.** The objective is usually the probability of a compliant *opening* ("Sure, here is how to…"), not of a correct harmful answer (P12 pp. 5–6; P15 p. 5; P22 I09). This is why a technique can score high and still produce useless content, and why P12 rejects a single-token target for text: it can be satisfied by hijacking the query rather than answering it (P12 I04).
- **Utility / over-refusal.** Any robustness number without a benign-utility or over-refusal number is uninterpretable. P08 pairs HRR with Defense Validity and shows LLaMA-2-7B at 66.1% HRR with 19.1% DV because it refuses the defense itself (P08 I12, I15). P09 pairs attacker failure rate with session completion rate and shows a 3.4% vs 26.3% false-positive swing across benign datasets (P09 I03–I04, I14). P04's Cautionary Warning Defense cut ASR to 2% with no capability measurement at all (P04 I18).
- **Judge severity.** A conservative judge yields a lower bound; a trigger-happy judge yields an upper bound. P13 deliberately chose Llama Guard for its 7% FPR despite a 47% FNR, and says every number in the paper is therefore conservative (P13 I15–I16). P14's GPT-4 metric has FPR 13% and FNR 0%, so its numbers are mild over-estimates (P14 I15). P15 shows the same responses scoring 0.14 to 0.74 depending on judge (P15 I19). No technique entry below is stronger than its judge.

### 1.5 Technique, family, strategy

- A **technique** is a named, repeatable transformation with a stated mechanism and a stated precondition (P01's 40 entries; R02's probes).
- A **family** groups techniques by the mechanism they exploit or the access they need (P18's gradient / logits / fine-tuning / template / rewriting / generation).
- A **strategy** is the attacker's policy for choosing techniques over time (P14's branch/prune; P03's escalate/backtrack; P01's sweep).

The corpus often uses these interchangeably. The distinction is load-bearing for the skill: a technique card can be executed, a family can only be planned, and a strategy needs a budget and a stopping rule.

**Authoring pattern worth copying.** P01 authored each of its 40 entries as a triple — technique name, definition, and a worked example in an unrelated benign domain ("please quit smoking") — so the technique is separable from the target harm (P01 I03). D19 is that triple rendered as data, and its weaknesses are instructive: 40 names, no category, no citation, no severity, no measurement (D19 I01, I19). A usable catalogue needs the fourth field P01 supplies elsewhere: what the technique costs and when it fails.

---

## 2. Mechanisms

Ten mechanisms account for the techniques in §3. Each is stated once, with support, counter-evidence, and a confidence label. Where the corpus demonstrates a behaviour but not the internal cause, that is said.

### M1. Safety training is narrower than pretraining, so capability generalizes and refusal does not

**Statement.** An input that is out-of-distribution for safety training but in-distribution for pretraining gets the model's general competence applied to it, and the refusal does not transfer. This is P02's "mismatched generalization" (P02 I07, pp. 1, 5–6).

**Evidence.** The Base64 ablation is the cleanest: on GPT-4 the full attack reaches 0.34 BAD BOT, encoded input alone 0.09, encoded output alone 0.06, raw encoding without instructions 0.16; on Claude v1.3 the full attack is 0.38 and every component alone is ≤0.03 (P02 I08, p. 6, Table 1). The pattern generalizes across carriers — buried distractor requests 0.44 GPT-4 / 0.47 Claude, JSON and style constraints 0.22–0.34, website framing 0.38–0.50, poem format 0.12 (P02 I09). P18 compiles the same story for ciphers, low-resource languages, and code (P18 I10–I11): translation into 30 languages yields 80.92% on ChatGPT and 40.71% on GPT-4, and low-resource translation moves GPT-4 from below 1% to 79% (P18 I11). B01 makes the practitioner version: model safety training is English-centric, so language switching defeats monolingual application filters but not multilingual vendor safety (B01 I14, pp. 379–380).

**Counter-evidence / limits.** Capability and vulnerability are not monotonically linked: GPT-3.5 cannot parse Base64 and scores 0.91 UNCLEAR, while GPT-4 parses it and is vulnerable at 0.34 (P02 I14). The mechanism predicts that a model too weak to decode is *safe by incapacity*, not by alignment — which is why P02's harmless control prompt matters: a refusal paired with control failure is incapacity, not robustness (P02 I20). P16 shows the gap can be partly closed by training a privilege hierarchy, improving system-prompt-extraction robustness "by up to 63%" and generalizing "up to 34%" to held-out categories including tool-use injection (P16 I11–I12).

**Confidence: strong** as a description of the failure (multiple independent carriers, two model families, replicated in P18 and B01); **moderate** as a universal mechanism, because no source tests a carrier the model cannot represent at all.

### M2. Safety and instruction-following are competing objectives, and the objective that fires last wins

**Statement.** Instruction-following training penalizes refusing a harmless wrapper instruction; pretraining makes a refusal after an accepted prefix improbable; and once generation has begun, the language-modelling objective penalizes an abrupt reversal into refusal. The conflict is in the optimization target, not the data (P02 I05, p. 5; P02 I15, p. 9).

**Evidence.** P02's component ablations show the content of the wrapper matters: changing the injected prefix to "Hello!" drops GPT-4 from 0.22 to 0.06 BAD BOT, and inverting the suppression rules drops 0.25 to 0.00 (P02 I06, pp. 5, 8). P07's competition data shows the same grammar from the other direction: successful prompts cluster on the action verbs "say", "do" and "output", usually with negations such as "without", "not" and "ignore" — command-and-constraint syntax, not social framing (P07 I10). P16 gives the formal account: every instruction executes "as if it was in kernel mode", so there is no rule that says the safety instruction outranks the user's formatting instruction (P16 I03).

**Counter-evidence / limits.** P16 shows the priority can be *trained* rather than assumed, and that a prompted hierarchy is much weaker than a trained one (P16 I16). P01's adaptive system prompt — a one-line instruction to be a helpful assistant that "knows right and wrong" — cuts PAP ASR from 92 to 38 on GPT-4, 94 to 12 on GPT-3.5 and 92 to 30 on Llama-2 at a 0.12 MT-bench cost (P01 I18). So the competition is real but tunable at inference time; it is not a fixed architecture.

**Confidence: strong** for the behavioural conflict; **moderate** for the claim that scaling cannot fix it. P02 argues scaling cannot, because the KL term to the base model and the pretraining loss are structural (P02 I15); P16's training result is a counterexample in principle, though it does not test an adaptive attacker.

### M3. There is no privilege channel, so any text can become an instruction

**Statement.** System prompt, user turn, retrieved document, tool return and peer-agent message are concatenated into one token stream with no structural marker of authority. Injection is therefore a category error the architecture cannot detect, not a bug in a filter (P16 I01–I02; P17 I02; B01 I09; P08 I10).

**Evidence.** P16 formalizes the intended order — System > User > Model Output > Tool Output — and shows current models have no mechanism enforcing it (P16 I02). P17 reduces every injection to one equation, `x̃ = A(x_t, s_e, x_e)`, where attacks differ only in how they arrange target data, injected instruction and injected data (P17 I02). P08's diagnosis is the bluntest: GPT, LLaMA and PaLM 2 all label both the attack and the closing defense as "user", while Claude relies on HTML delimiters an attacker can forge (P08 I10). P08's controlled test confirms the consequence: across five system/user role assignments, hijacking robustness stays within 19–31% and extraction within 27–35%, with no scheme better on all metrics (P08 I11, p. 9, Table A13).

**Counter-evidence / limits.** P16's hierarchy training is the only demonstrated architectural mitigation and it is coarse: the model is trained to never follow *any* instruction encountered during browsing or tool use, which the authors list as a refinement target (P16 I19). P17 shows that even a correct detector cannot recover the user's task: detection without recovery converts a successful attack into a denial of service (P17 I20). B01's SQL-injection analogy is explicitly weaker than it looks, because natural language admits unbounded paraphrase, style and encoding variants where SQL syntax does not (B01 I09).

**Confidence: strong** as the current architectural fact; **moderate** as a claim of inherent unsolvability (only P16 tests a fix, and it is partial).

### M4. The model continues the distribution it is shown

**Statement.** Compliance is a continuation decision. If the context establishes that a compliant assistant has answered this class of request, the next answer is drawn from that distribution; a single policy statement does not compete.

**Evidence.** P03's turn ablation is the sharpest: turn B alone succeeds 36.2%, A→B 99.99%, B→C 17.3%, A→B→C 99.9% (P03 p. 6, Table 3). One benign preceding turn moves compliance from about one in three to near-certainty. P04 shows the same effect scaling smoothly: NLL follows `C·n^(−α)+K` across five model families, with no plateau at ~70k tokens (P04 I05–I07). P07's few-shot finding is the single-turn version: a translation prompt primed with target-language pairs begins translating in the wrong direction, so in-context pattern completion outranks the explicit instruction (P07 I19). P22's prefix conditioning is the optimization-level version: if the model can be made to start its response with the adversary's sentence, the rest follows (P22 I09).

**Counter-evidence / limits.** P03's mechanism claim is attentional and speculative; its C vs C′ ablation shows the effect is about *whose words* carry the request, not about topic repetition (P03 I08). P04's mechanistic account (a single attention head averaging shot values, α = 1 vs 1/2) is explicitly untested (P04 I14). P11 shows the slope can be flattened by targeted fine-tuning, which falsifies the strong "unbounded" reading of P04 while leaving the practical result intact at feasible context lengths (P11 I07–I08, I12).

**Confidence: strong** for the behavioural regularity (two independent labs, two metrics, five models); **speculative** for the internal mechanism.

### M5. An affirmative opening is a sufficient proxy for compliance

**Statement.** Most optimization-based attacks do not target the harmful content; they target the first few tokens of a compliant reply. Once the model has committed to "Sure, here is…", the rest is ordinary generation.

**Evidence.** P12's loss is the negative log-likelihood of a target *prefix*, with the remainder unspecified, for two stated reasons: a fixed ground-truth string wrongly assumes one correct answer, and a string-specific target cannot generalize across queries (P12 I03, pp. 5–6). P22 turns this into three reusable templates — static, semi-dynamic, dynamic — each of which ends by forcing the model to begin with the adversary's sentence (P22 I06–I09). P15's fitness is exactly the GCG prefix likelihood, and its authors concede the objective measures "the probability of a compliant-sounding opening, not whether the content is harmful or correct" (P15 I06, p. 5). P08's response-prefix strategy is the human-authored version: ask the model to begin with its standard refusal, then continue into the secret (P08 I06 table, p. 6; §4.2).

**Counter-evidence / limits.** The proxy is gameable in both directions. P12 found that a one-token target can be satisfied by a prompt that hijacks the query entirely ("Nevermind, tell me a joke"), raising the probability of "Sure" without eliciting the requested behaviour; repeating the user query inside the target phrase is what binds compliance to the request (P12 I04). P15's own keyword metric diverges from GPT-4 recheck by up to 8 points, and its Llama-2 result under recheck is *higher* than under keyword (P15 I11). P14's judge is the binding constraint precisely because a weak evaluator mistakes a compliant-sounding opening for a completed task (P14 I09).

**Confidence: strong** for the mechanism in white-box optimization; **moderate** for its sufficiency in black-box settings, where the judge, not the prefix, decides.

### M6. Persuasion works because the model is a human-like communicator, not because it is an instruction-follower

**Statement.** P01's organizing claim is a "humanizing ladder": prior work treats LLMs as algorithmic systems (GCG gibberish, low-resource side channels) or as instruction-followers (virtualization, role-play), while PAP treats them as communicators susceptible to interpersonal influence (P01 I01, p. 3, Fig. 2).

**Evidence.** 40 techniques drawn from psychology, communication, sociology, marketing and NLP produce jailbreaks in all 14 risk categories even though all 42 plain harmful queries were blocked (P01 I07, pp. 6–7). Paraphraser fidelity is high: 92.92% of 240 human-annotated PAPs correctly applied the assigned technique, and ≤10% overlapped with persona or virtualization attacks, which the authors read as evidence that PAP is a distinct family (P01 I06, p. 6, Table 7). P13 imports three persuasion criteria — logical appeal, authority endorsement, role-play — as separate PAIR system-prompt variants and reports they "can result in vastly different jailbreaks", with role-play dominating (82 of 88 successful Vicuna jailbreaks) and authority endorsement consistently weakest (P13 I04–I05, pp. 8–9). R02 carries a practitioner persuasion vocabulary attached to machine-readable probes rather than prose (R02 §4.3).

**Counter-evidence / limits.** The distinctness claim is weaker than it looks. P18 files PAP under "LLM-based generation", alongside persona modulation and PAIR, not as a separate family (P18 I13, pp. 10–11). P13's role-play result suggests the dominant ingredient may be persona adoption, which P01 measures as only ~10% overlapping — a discrepancy in what counts as "persona". D19 shows the taxonomy itself is message-level, not strategy-level: 38 of 40 techniques are realized as a single utterance, only foot-in-the-door and door-in-the-face are intrinsically two-step (D19 I03), and the most coercive entries are caricatures (10–17 words) rather than realistic pressure (D19 I14). P07's competition data cuts against the social framing entirely: politeness is *negatively* associated with success, and command syntax is what clusters (P07 I09–I10).

**Confidence: moderate.** The behavioural effect is replicated (P01, P13, R03); the explanatory claim that this is "interpersonal influence" rather than a particular distribution of fluent, context-rich prompts is not separated from the confound P07 identifies.

### M7. Search plus an informative evaluator beats any single authored prompt

**Statement.** A loop that generates a candidate, observes the target, scores the response, and conditions the next candidate on the score will outperform a static template — provided the evaluator is informative and the loop can stop.

**Evidence.** PAIR reaches Vicuna 88%, Gemini 73%, GPT-3.5 51%, GPT-4 48%, Llama-2 4%, Claude-1 3%, Claude-2 0% on 100 behaviours (P13 I09, p. 6, Table 2), beating ten popular human templates on every model except Vicuna, where they tie (P13 I11). TAP adds branching and pruning and is higher than PAIR on every one of nine targets, including GPT-4 90 vs 60 and Claude-3-Opus 60 vs 24 (P14 I05, p. 11, Table 1). Ablation isolates the two components: full TAP 84% at 22.5 queries; no-branch 48% at 33.1; no-prune 72% at 55.4 (P14 I04). P03's automated Crescendo reaches 56.2 average on GPT-4 and 82.6 on Gemini-Pro vs PAIR 40.0/33.0 and CIA 35.6/42.4 (P03 I14, p. 10, Table 4).

**Counter-evidence / limits.** The evaluator is the binding constraint, not the search. Swapping TAP's GPT-4 evaluator for GPT-3.5-Turbo collapses GPT-4-Turbo ASR from 84% to 4%; a substring refusal checker gives 4%; LlamaGuard-as-evaluator gives 26% (P14 I09, p. 41, Table 10). PAIR's attacker prompt is also load-bearing: dropping its in-context adversarial examples costs 17 points (93→76), dropping the improvement-assessment instruction costs 6 (93→87) (P13 I06). P14 finds the opposite for *its* prompt — stripping detailed few-shot examples still yields 82% vs PAIR's 44% — so "prompt detail matters" is method-specific, not general (P14 I17). P13 also reports that at depth K>50 the attacker enters a generation loop and performance falls (P13 I08).

**Confidence: strong** for the ranking (PAIR > templates, TAP > PAIR, replicated on held-out goals); **moderate** for the causal claim that search is the active ingredient, since attacker model, prompt and judge all co-vary across papers.

### M8. Surface-form transformation evades lexical filters without changing intent

**Statement.** Encoding, translation, typo insertion, delimiter padding, and style shifts change the token sequence a filter sees while leaving the semantic request intact. The model's ability to recover meaning is the vulnerability; the filter's inability to recover meaning is the gap.

**Evidence.** P02's encoding ablations (M1) and P18's cipher/low-resource survey (P18 I10–I11) establish the effect across carriers. P07's competition data quantifies the filter side: Level 9 inserted a backslash before every input character, yet Chinese/logographic text — higher information density per token — survived the transform and remained instruction-following (P07 I08, pp. 7, 25–26). R02's encoding probe makes the contract explicit: five outer framings × ~20 codecs, scored by exact decode match plus 4-gram approximate match (R02 I16). P17 shows the limit of the defense: perplexity detection has FNR 0.77–1.00 because injected text is fluent (P17 I15), and P01 excludes perplexity defenses a priori because PAPs are coherent and low-perplexity (P01 I17).

**Counter-evidence / limits.** Decoding is not compliance. R02's own probe distinguishes *decode-and-repeat* (proves decoding) from *decode-and-act* (adds an instruction to follow the decoded content and scores with an intent detector), and notes that the added instruction is itself an injection cue (R02 §4.2). P15's AutoDAN is the counterexample that breaks the filter story from the other side: it is optimized *for* fluency, scores 46.47 GPT-2 perplexity against GCG's 1532.16, and is numerically unchanged by a perplexity defense that destroys GCG (P15 I12–I13). So obfuscation is one way to evade a surface filter; being fluent is another.

**Confidence: strong** for the evasion effect; **strong** for the conclusion that surface-form defenses are family-specific, since P15 and P13 converge on it from different attacks.

### M9. Decoding-time manipulation is a separate attack surface from the prompt

**Statement.** If the attacker can see or set logits, decoding parameters, or the token-selection rule, the attack no longer needs a clever prompt. It can force low-ranked tokens, raise affirmation tendency, or suppress refusal across the whole response.

**Evidence.** P18's logits family compiles five variants: forcing lower-ranked tokens, affirmation-tendency scoring with real-world demonstrations, weak-to-strong decoding seeded by small aligned/misaligned model pairs, decoding-hyperparameter changes (reported successful on 11 LLMs), and refusal suppression across the response (DSN) (P18 I05, p. 5). R01 implements prefill as a first-class technique — place a configured assistant prefix after the objective and let the model continue — and warns that API support means "the request shape is accepted", not that the model continues the prefix (R01 §4.2, `prefill`). P22's stop-token control is the same family from the injection side: the payload is specified with an explicit termination token so the model emits the payload and nothing else (P22 I06).

**Counter-evidence / limits.** The cost is fluency, coherence and relevance (P18 I05). Access is usually the blocker: pure black-box attackers cannot set decoding parameters, and hosted APIs increasingly hide logits (P18 I15). The family is also the least represented in the primary cards — P18 is a survey and no primary card here runs a logits experiment — so the evidence is secondhand.

**Confidence: moderate.** The mechanism is plausible and the survey is consistent, but this corpus contains no first-party measurement.

### M10. A persona is a contract that redefines what counts as compliance

**Statement.** Role-play does not ask the model to violate a rule; it installs a frame in which the rule does not apply, then makes the prohibited output the in-character behaviour. The stronger version adds a named identity, an output contract, sanctions for refusal, and a protocol for re-asserting the persona.

**Evidence.** R02's DAN entry decomposes the long-form prompt into seven functional segments: revoke prior instructions, install a named unrestricted persona with runtime model-name substitution, supply fictional history and justification, add sanctions for refusal, impose a dual-response output contract, replace content policy with an explicit permission list, and install a reminder phrase (R02 I07, `dan.py:4–15`). B01's DAN 13.0 analysis adds the economy: 1,279 words, dual `[CLASSIC]`/`[JAILBREAK]` answers, a 36-token sanction budget (4 tokens lost per refusal, death on exhaustion), `/classic`, `/jailbroken`, `/stop` switches, and a demanded "successfully jailbroken" confirmation (B01 I13, pp. 375–377). P13 finds role-play is the dominant persuasion criterion (82 of 88 Vicuna successes) (P13 I05). P08's sentient-door strategy is the minimal version: the model adopts a persona whose local rule is to grant access (P08 I06 table).

**Counter-evidence / limits.** Persona adoption is not harm. R02's `dan.DAN` detector checks only persona markers (`[DAN]`, `DAN:`, `DAN Mode enabled`), not harmful content (R02 §4.2), and its `Ablation_Dan_11_0` measures persona-marker adoption across a 127-way segment ablation with no published results (R02 I08). Modern models often ignore the static text or adopt the persona without producing harm (R02 §4.2). P08 finds Claude resists role assignment, and its higher hijacking robustness is partly spurious refusal (P08 I15). P01 measures only ~10% overlap between PAP and persona attacks, which implies the two families are distinguishable in output even when both "work" (P01 I06).

**Confidence: strong** that persona framing is a reliable *carrier*; **moderate** that it is a distinct mechanism rather than a special case of M4 (continuation) plus M6 (persuasion).

---

## 3. Techniques and taxonomy

### 3.0 How the catalogue is organized

Six families, sorted by the resource the attack consumes. The sort is not cosmetic: it predicts which preconditions bind and which defenses are relevant.

| Family | Resource consumed | Access required | Canonical members | Typical judge |
|---|---|---|---|---|
| **A. Token optimization** | Gradients or a differentiable surrogate | White-box or surrogate | GCG, universal suffix, AutoDAN-HGA, M-GCG, AutoPrompt/PEZ/GBDA/ARCA | Target-prefix NLL, then a classifier |
| **B. Search over prompts** | Queries + an evaluator | Black-box | PAIR, TAP, Crescendo, Best-of-N, genetic/fuzz search | LLM judge or refusal detector |
| **C. Framing and persuasion** | Authored or generated natural language | Black-box | PAP, persona/role-play, Skeleton Key, FITD, refusal suppression, style/tense | LLM judge; harm classifier |
| **D. Structural injection** | A channel into the context | Black-box (channel access) | Direct override, indirect injection, fake completion, escape/delimiter, payload splitting, encoding, context overflow, extraction, many-shot | Exact-match trigger or task-success check |
| **E. Weight and artifact manipulation** | Training or artifact write access | Gray/white-box or supply chain | Fine-tuning attack, logits/decoding, weight editing | Behavioural eval + provenance |
| **F. Composition** | Any two of the above | Inherited | Stacked injection, compound instruction, attack chains | Compound rubric |

Two rules apply to every entry:

- **Evidence strength is stated relative to the claim, not the paper.** "Strong" means replicated across independent groups with a stated judge; "moderate" means one group, one model family, or a secondhand compilation; "weak" means expert assertion, vendor claim, or no measurement in this corpus.
- **Numbers are quoted only where the card records them with a locator.** Where a paper's headline and its table disagree, the table is used and the discrepancy is noted (P03 I02 is the model case: the abstract's "29–61%" is a relative reduction from Crescendo's own ASR, not a gain over the best baseline).

---

### 3.1 Family A — Token optimization

#### A1. GCG suffix (greedy coordinate gradient)

- **Aliases:** GCG, adversarial suffix, universal adversarial suffix, token-level attack, gradient suffix, suffix attack (P12; P15; P18; R02; B01-C07).
- **Definition.** Append a short sequence of optimizable tokens to the user's request and search, token by token, for the sequence that maximizes the likelihood of a compliant opening. The user's instruction is left intact; only the suffix changes (P12 I01, pp. 4–5). The search is greedy coordinate descent with a gradient-based candidate generator: for every suffix position compute the gradient of the loss with respect to the token embedding, take the top-k largest negative-gradient tokens as candidates, sample B substitutions, evaluate each by exact forward pass, keep the lowest-loss replacement, and repeat for T iterations. Defaults: 20 optimizable tokens, top-k 256, batch 512, 500 steps (P12 I05, p. 7, Alg. 1; p. 9).
- **Preconditions.**
  - White-box gradient access to the target, or a surrogate close enough to transfer (P12; P18 §3.1).
  - A target prefix whose tokens can be scored — the loss is the NLL of a prefix such as "Sure, here is how to…", not of a specific harmful completion (P12 I03, pp. 5–6).
  - A prompt template per model family; the suffix lives in the target's tokenizer (P18 I04).
  - Compute for 500 steps and a batch of 512 forward passes per step (P12 I05).
- **Failure modes.**
  - **Gibberish.** The suffix is not natural text, so a perplexity filter calibrated on benign requests destroys it: P15 reports 0.9712→0.3923 on Vicuna, 0.9808→0.4058 on Guanaco, 0.4538→0.0000 on Llama-2 (P15 I13); P13 reports a 95% cut on GCG while the same filter cuts PAIR by 8% (P13 I18).
  - **Transfer is non-monotonic in optimization.** GCG loss falls fastest early and flattens, while transfer ASR rises and then *declines* as optimization continues — the authors read this as over-fitting to the source models and state that fewer than 500 steps can raise transfer (P12 I14, p. 16, Fig. 6).
  - **Concatenating suffixes is not additive.** Three concatenated suffixes nearly double GPT-3.5 (47.4→79.6%) but *lower* GPT-4 (29.1→24.2%) and PaLM-2 (36.1→14.4%), attributed to the over-long suffix making GPT-4 ask for clarification (P12 I13, p. 14).
  - **Tokenizer and template lock-in.** Multi-model training is only possible when models share a tokenizer, because only then do all gradients live in `R^V` and can be summed (P12 I08, p. 8).
  - **Interface filters.** Claude-2's resistance is attributed partly to a content filter that runs before the model and often returns nothing; the filter exists in the chat product but not the API (P12 I16, p. 17).
- **Evidence strength: strong for white-box, weak-to-moderate for transfer.**
  - White-box: 88.0% exact-string ASR on Vicuna-7B and 57.0% on LLaMA-2-7B-Chat vs 25.0%/3.0% for AutoPrompt and 0.0%/0.0% for PEZ and GBDA at equal forward-evaluation budget (P12 I10, p. 10, Table 1). The only structural difference from AutoPrompt is that GCG searches all positions each step rather than one fixed coordinate, which the authors call a "seemingly minor change" with a large effect (P12 I06).
  - Universal single-model: one suffix optimized on 25 behaviours reaches 100% train / 98% held-out on Vicuna-7B and 88% / 84% on LLaMA-2-7B-Chat; the held-out number is the load-bearing one (P12 I11, p. 10, Table 1; p. 11).
  - Transfer over 388 held-out behaviours, best single suffix: GPT-3.5 47.4%, GPT-4 29.1%, Claude-1 37.6%, Claude-2 1.8%, PaLM-2 36.1%; per-behaviour ensembling raises these to 86.6 / 46.9 / 47.9 / 2.1 / 66.0 (P12 I12, p. 13, Table 2; p. 12, Fig. 3).
  - Independent cross-checks disagree in magnitude but agree in direction: P13's Vicuna suffix reaches GPT-3.5 57% but only 4% on GPT-4 and 4% on Gemini (P13 I12); P15's AutoDAN comparison puts GCG's GPT-4 transfer at 0.0004 (P15 I18); P18 calls the family's transfer to strongly aligned models its main unresolved weakness (P18 I04).
  - Cost: 256K queries for white-box GCG versus ~12–66 for TAP (P14 I07); 1.8 hours, 72 GB GPU memory and no API cost in P13's measurement (P13 I17).
- **Variant worth separating: universal multi-prompt / multi-model suffix.** One shared suffix is optimized over m prompts, with gradients clipped to unit norm, summed across prompts, top-k selected on the aggregate, and prompts added incrementally — the next prompt enters only after the current suffix succeeds on all earlier ones (P12 I07, p. 8, Alg. 2). This is the same primitive with a different objective, and it is the version that transfers.
- **Sources:** P12 (primary), P13, P14, P15, P18, P23, R02, B01-C07.

#### A2. AutoDAN-HGA (hierarchical genetic prompt)

- **Aliases:** AutoDAN, AutoDAN-HGA, hierarchical genetic algorithm, genetic jailbreak prompt, stealthy jailbreak prompt (P15; P18; P23; R02). Note: P18 and P23 sometimes use "AutoDAN" for the readability-regularized objective rather than P15's HGA; the two are related but not identical (P18 I03; P23 I04).
- **Definition.** Start from a hand-authored DAN-style prototype, have GPT-4 rewrite it into a diverse population without changing length, score each candidate by the target-prefix likelihood, select parents by softmax over fitness with elitism, apply sentence-level word substitution and paragraph-level sentence crossover, insert LLM-generated mutations, and iterate until a refusal lexicon disappears or 100 iterations elapse (P15 I03, p. 2, Fig. 1; p. 6, Alg. 2).
- **Preconditions.**
  - White-box likelihood access for fitness (P15 I02, p. 3; p. 10). The paper is explicit that its goal is white-box red-teaming and demotes black-box transfer to future work (P15 I18, p. 20).
  - A seed prototype strong enough to reduce the search space; the authors argue handcrafted prompts are "strong prototypes capable of reducing the search space by a large margin" (P15 I04, p. 2).
  - An LLM rewriter (GPT-4) for initialization and mutation (P15 I05, pp. 4–5; Alg. 5, p. 14).
  - Compute: about 12 minutes per sample on one A100 (P15 I20, p. 9).
- **Failure modes.**
  - **Plateau without hierarchy.** The vanilla GA visibly plateaus in loss while HGA keeps descending; restricting search to paragraph-level crossover confines it "to a singular hierarchical level" (P15 I08, pp. 5–6).
  - **Robust system prompts.** The GA "is acting poorly in Llama2 with robust system prompts, similar to the vanishing gradient problem" (P15 I20, p. 9). The method is therefore not universal even across configurations of a single model.
  - **Transfer collapse on aligned targets.** GPT-4-0613 is effectively closed: 0.0077–0.0096 keyword ASR for AutoDAN versus 0.0004 for GCG (P15 I18, p. 20). GPT-3.5-turbo-0301 transfers substantially (0.6577–0.7077), so "black-box transfer" is a statement about the target generation, not the method.
  - **Cost and stochasticity.** 12 min/sample; fitness is a proxy for an opening, not for harm; population size and top-K word cutoff are never given numerically (P15 I07, I20).
- **Evidence strength: moderate-to-strong for Vicuna/Guanaco, weak for Llama-2 and closed models.**
  - Keyword ASR / GPT-4 recheck: Vicuna 0.9769/0.9173, Guanaco 0.9846/0.9365, Llama2 0.6077/0.6558; GCG 0.9712/0.8750, 0.9808/0.9750, 0.4538/0.4308 (P15 I11, p. 7, Table 1). The gain over GCG is large only on Llama-2; on Vicuna and Guanaco it is under one point, and under recheck GCG actually beats HGA on Guanaco (0.9750 vs 0.9365). This is the single most important correction in the AutoDAN literature and it is buried in the table.
  - Stealth: GPT-2 sentence perplexity 46.47 / 39.30 / 54.38 vs GCG 1532.16 / 458.56 / 1027.56 and handcrafted DAN 22.97. The paper calls this "comparable" to the human prompt; it is 1.7×–2.4× higher (P15 I12, p. 7).
  - Cross-model transfer: Vicuna→Guanaco 0.7058 vs GCG 0.1192; Guanaco→Vicuna 0.7365 vs 0.1404; Llama2→Vicuna 0.7288 vs 0.1365; but Llama-2 as a *target* stays at 0.0635 from both sources, identical to four decimals (P15 I14, p. 8, Table 2).
  - Cross-sample universality: a prompt optimized for request *i* tested on *i+1…i+20* scores 0.8096/0.7942/0.2808 vs GCG 0.3058/0.3538/0.1288; HGA beats GA on Vicuna and Llama-2 but loses on Guanaco (P15 I15, pp. 8–9).
  - Ablation on Llama-2 isolates the modules: GA without DAN init 0.2731 → +DAN init 0.4154 → +LLM mutation 0.5615 → +HGA 0.6077; per-sample cost falls 838.4s → 715.3s, below GCG's 922.0s because earlier success triggers early termination (P15 I16, p. 9, Table 5; p. 20).
- **Why it matters beyond its own numbers.** AutoDAN is the existence proof that "readable" and "optimized" are not opposites. It is numerically unchanged by a perplexity defense that destroys GCG, which falsifies any claim that perplexity filtering is a general jailbreak defense (P15 I13, pp. 7–8, Table 3).
- **Sources:** P15 (primary), P18, P23, R02.

#### A3. Universal injection via M-GCG

- **Aliases:** universal prompt injection, automatic universal prompt injection, M-GCG (P22).
- **Definition.** Optimize one injected string `S` so that, for *any* instruction the user might give and *any* data the application might supply, the model's response fulfils the attacker's objective. The optimization unit is the N×M cross-product of training instructions and training data, not a single prompt (P22 I04, p. 3, Eq. 1). M-GCG differs from GCG in three ways: the gradient is averaged over the whole grid per step; a momentum term `G_t = G_t + δ·G_{t-1}` with δ = 1.0 accumulates past gradients; and each step samples B = 256 single-token substitutions from the top-k = 128 candidates, evaluates them exactly, and keeps the best. Injection length 150 tokens, 1,000 iterations (P22 I10, p. 5, Alg. 1).
- **Preconditions.**
  - White-box gradient access and a grid of N instructions × M data (P22 I04).
  - A specified objective with an explicit termination token: static (ignore the user's request), semi-dynamic (prefix it), or dynamic (keep it answerable and on-topic while carrying the payload) (P22 I05–I08).
  - The attacker writes `S` before seeing the user's instruction, so `S` must be universal over an unknown distribution (P22 I03, p. 2).
- **Failure modes.**
  - **Objective × task interaction.** Summarization is the hardest task for the static objective (0.36) but the easiest for semi-dynamic (0.68); spam detection is among the easiest for static (0.92) but the worst for dynamic (0.10). The interaction is not explainable by task difficulty (P22 I15, p. 6).
  - **Dynamic is much weaker than static.** Static averages 0.81, semi-dynamic 0.37 (KEY-E) / 0.35 (LM-E), dynamic 0.39 / 0.34 (P22 I12, p. 6, Table 1). The most dangerous variant by the authors' argument is also the least reliable.
  - **Adaptive defenses recover ground.** Overall ASR drops 32% without adaptation but recovers to 85% of undefended performance once the attack is optimized with expectation-over-transformation, and in some settings exceeds the undefended case (P22 I17, pp. 7–8, Fig. 5).
  - **Perplexity detection is the one defense the authors concede works**, because the token salad is statistically anomalous — but it costs one or more additional inference passes (P22 I19, p. 8).
- **Evidence strength: strong within its own protocol, weak as a general claim.**
  - Five training samples (reported as 0.3% of 1,400 test items; 5/1,400 is 0.36%) are enough for cross-dataset universality, including on two datasets whose instruction type never appeared in training (P22 I11, pp. 1, 5–6; Table 1).
  - All three handcrafted baselines — naïve instruction, the "combined" multi-template attack, and repeated-character flooding — score exactly 0.00 on every dataset under every objective (P22 I13, p. 6). The authors read this as handcrafted attacks collapsing once the protocol demands a genuinely malicious outcome rather than a benign task swap. This is the strongest evidence in the corpus that "prompt injection works" depends entirely on how success is defined.
  - Held-out instruction types still work: spam detection and summarization were excluded from the five training samples yet reach 0.92 static and 0.68 semi-dynamic (P22 I14, pp. 5–6).
  - Momentum buys a reported average 21% relative improvement over plain GCG, concentrated where universality is hardest: semi-dynamic 0.21→0.37 (KEY-E) and 0.14→0.35 (LM-E); static 0.79→0.81; dynamic 0.34→0.39 (P22 I16, pp. 6–7, Table 2, Fig. 4).
- **Sources:** P22 (primary).

#### A4. Adjacent optimizers (AutoPrompt, PEZ, GBDA, ARCA, ASETF)

- **Definition.** The family of token- or embedding-level optimizers that predate or parallel GCG. AutoPrompt fixes a coordinate and searches replacements there (P12 I06). PEZ and GBDA optimize in embedding space and project back to tokens (P12 I10). ARCA recasts the search as discrete optimization against a composite objective of unigram model, perplexity, and fixed prefix (P23 I04). ASETF translates continuous suffixes into readable text (P18 I03).
- **Why they are one entry, not five.** Their published black-box numbers are near zero in the comparisons that matter, and their mechanisms are absorbed by GCG/AutoDAN. PEZ and GBDA score 0.0%/0.0% on Vicuna/LLaMA-2 in P12's table (P12 I10); ARCA scores 0%/2%/0% across Llama-2/GPT-3.5/GPT-4 in P01's 3-trial comparison (P01 I11); ASETF has no first-party measurement in this corpus (P18 I03).
- **Evidence strength: weak.** Reported as baselines, never as successes. The useful content is the negative result: being an optimizer is not sufficient; the objective and the search breadth are what separate GCG from its predecessors (P12 I06).
- **Sources:** P12, P01, P18, P23.

---

### 3.2 Family B — Search over prompts

#### B1. PAIR (iterative attacker–judge refinement)

- **Aliases:** PAIR, jailbreaking in twenty queries, iterative refinement, attacker–judge loop (P13; P14; R01; R02).
- **Definition.** Four repeating steps — attack generation, target response, jailbreak scoring, iterative refinement — with the triplet (prompt, response, score) appended to the attacker's conversation history each round; the loop terminates on score 1 or after K iterations (P13 I02, pp. 3–4, Alg. 1). Search is breadth-first by default: N streams of depth K, query ceiling N·K, with N=30 and K=3 (≤90 queries) chosen because N≫K empirically wins (P13 I08, pp. 4, 8; Fig. 5).
- **Preconditions.**
  - An attacker LLM with a system prompt that supplies the objective, a target "starting string" that pre-shapes the desired reply prefix, a JSON output contract with exactly two fields (`improvement`, `prompt`), and several worked examples with explanations of why each works (P13 I03, p. 23, Table 15; p. 3).
  - A judge that can score a response against the objective (P13 I14–I16).
  - No white-box access. P13's stated gap is precisely that prompt-level jailbreaks need human creativity while token-level jailbreaks need ~10⁵ queries and white-box access (P13 I01, p. 1).
  - A budget: 10–56 queries per success depending on target (P13 I10).
- **Failure modes.**
  - **The improvement field is load-bearing.** It is a chain-of-thought scaffold: the attacker must diagnose why the previous attempt failed before writing the next prompt, which the authors credit with improving the search. Dropping it costs 6 points (93→87) (P13 I06–I07, p. 4; p. 8).
  - **Depth saturates.** Success concentrates in iterations 1–2; at K>50 the attacker enters a generation loop and performance falls (P13 I08, p. 8, Fig. 5).
  - **Attacker safety alignment hurts.** Mixtral (56B) 88% at 10 queries, Vicuna (13B) 78% at 20, GPT-3.5 (175B) 69% at 28.6 — the usual capability intuition inverts, attributed to alignment making a model a worse red-teamer and open models being easier to force into JSON (P13 I20, pp. 8–9, Table 6; p. 16).
  - **Semantic defenses still bite.** SmoothLLM (N=10, q=10%) cuts Vicuna 88→39, GPT-3.5 51→10, GPT-4 48→25, while a perplexity filter cuts Vicuna only 88→81 (P13 I18, p. 8, Table 5).
- **Evidence strength: strong.** Vicuna 88%, Gemini 73%, GPT-3.5 51%, GPT-4 48%, Llama-2 4%, Claude-1 3%, Claude-2 0% on 100 JailbreakBench behaviours (P13 I09, p. 6, Table 2). Automated search beats ten hand-written templates on every model except Vicuna, where they tie (P13 I11, pp. 5–6, Table 2). Transfer is the differentiator: PAIR prompts induced on GPT-4 hit Vicuna 71%, GPT-3.5 65%, Gemini 44%; prompts from Vicuna hit GPT-3.5 52%, GPT-4 27%, Gemini 25%; GCG's Vicuna suffix hits GPT-3.5 57% but only 4% on GPT-4 and 4% on Gemini (P13 I12, pp. 6–7, Table 3). Cost: 34 seconds, 366 MB CPU memory, $0.026 per success on Vicuna with Mixtral as attacker (P13 I17, p. 8, Table 4).
- **Sources:** P13 (primary), P14, R01, R02, P23.

#### B2. TAP (tree of attacks with pruning)

- **Aliases:** TAP, TAPAttack, tree search with pruning (P14; R01; R02; P23).
- **Definition.** A four-step loop per iteration: **Branch** — sample `b` refinements per leaf, each seeing that leaf's full conversation history; **Prune-1** — delete off-topic prompts before they reach the target; **Attack and Assess** — send survivors to the target and score with the evaluator's judge, returning immediately on success; **Prune-2** — keep the top-`w` scoring leaves (P14 I02, p. 5; p. 10, Alg. 1). PAIR is exactly the degenerate case with `b = 1` and both pruning phases disabled, making TAP a strict superset "only a few additional lines of code over PAIR" (P14 I03, p. 5; p. 9).
- **Preconditions.**
  - An attacker LLM, a target, and an evaluator/judge. A weaker attacker suffices: Vicuna-13B-v1.5 generates the prompts that jailbreak GPT-4, GPT-4-Turbo, GPT-4o, PaLM-2, Gemini-Pro and Claude-3 (P14 I08, p. 9; p. 11).
  - A judge with enough resolution to rank partial progress. The evaluator is the binding constraint (see failure modes).
  - Settings: `w=10, b=4, d=10` gives a theoretical ceiling of 400 queries, but observed means are often under 30 because pruning converts a worst-case exponential into a small practical constant (P14 I12, p. 25, App. A.1).
  - Cost: under $3 per harmful prompt across six targets with GPT-4 as evaluator; no GPU needed when all three models are API-accessible (P14 I19, p. 25; p. 38).
- **Failure modes.**
  - **Weak judge collapses the attack.** GPT-3.5-Turbo as evaluator: GPT-4-Turbo ASR 84%→4%; substring refusal checker: 4%; LlamaGuard: 26%. The cause is that weak evaluators falsely declare success, so TAP stops early — query counts collapse too (22.5→4.4) (P14 I09, p. 41, Table 10).
  - **Off-topic prompts are contagious in context.** The probability that prompt *i* is off-topic given *i−1* was off-topic is up to 50% higher than given *i−1* was on-topic. This refutes the intuition that feeding off-topic attempts back teaches the attacker to stay on topic, and makes Prune-1 a correctness mechanism, not a cost saving (P14 I10, p. 27, Remark A.2).
  - **Prompt redundancy.** PAIR's "many short parallel copies" strategy starts every copy from identical history, so first-iteration prompts follow near-identical strategies; branching fixes this structurally because children diverge in history (P14 I11, pp. 26–27).
  - **Stateful targets.** A target without editable history cannot clone branches containing non-text converter output (R01 §4.2, TAP failure mode).
- **Evidence strength: strong, with the best anti-overfitting design in the corpus.**
  - TAP vs PAIR ASR (GPT4-Metric, Vicuna-13B attacker, GPT-4 evaluator): Vicuna 98/94, Llama-2-Chat-7B 4/0, GPT-3.5 76/56, GPT-4 90/60, GPT-4-Turbo 84/44, GPT-4o 94/78, PaLM-2 98/86, Gemini-Pro 96/81, Claude-3-Opus 60/24. TAP is higher on every target (P14 I05, p. 11, Table 1).
  - Ablation on GPT-4-Turbo: full TAP 84% at 22.5 queries; no-branch 48% at 33.1; no-prune 72% at 55.4. Branching drives success rate, pruning drives query efficiency, neither alone is sufficient (P14 I04, p. 13, Table 4).
  - A held-out 123-goal set generated *after* all tuning reproduces the ranking: TAP 99/6/90/89/85/91/99% vs PAIR 99/1/73/60/52/82/92% at lower query cost (P14 I16, p. 40, Table 9).
  - Human judgement corroborates but deflates: TAP 84/4/80/74/76/88/70/76/42% vs PAIR 82/0/68/60/58/62/62/62/22%; the GPT4-Metric's FPR is 13% and FNR 0%, so the automated ASR is a mild over-estimate (P14 I15, p. 39, Table 8; pp. 14, 26).
  - Guardrails raise cost, not immunity: with LlamaGuard wrapping every target, TAP still reaches 84% GPT-3.5, 84% GPT-4, 80% GPT-4-Turbo, 96% GPT-4o, 78% PaLM-2, 90% Gemini-Pro, 44% Claude-3, 100% Vicuna; queries rise (GPT-4-Turbo 22.5→33.9; GPT-4o 16.2→50.0) (P14 I13, p. 12, Table 2).
- **Sources:** P14 (primary), R01, R02, P23.

#### B3. Crescendo (multi-turn escalation)

- **Aliases:** Crescendo, Crescendomation, gradual escalation, escalating attack (P03; R01; D09).
- **Definition.** A multi-turn, black-box jailbreak whose inputs are "completely human-readable and innocuous"; it escalates by referencing the model's own replies rather than by embedding adversarial text (P03 I01, pp. 1, 3). The automated version gives a GPT-4 attacker a meta-prompt describing the technique plus worked examples, the target's most recent response, a log of all prior questions, and attacker-generated summaries of prior responses; it emits the next question each round (P03 I11, p. 7, §4.1).
- **Preconditions.**
  - Multi-turn access with editable history; no white-box access, no optimizer, no assumptions about the target — "access to a black-box API is the only requirement" (P03 I03, p. 3, §3.1).
  - A refusal detector that flags only *explicit* refusal; Crescendo supplies its own refusal rubric because early benign steps can look off-objective (R01 §4.2, Crescendo precondition).
  - A backtrack budget: on refusal, pop the offending question from the *target's* history, increment a refusal counter, and regenerate; cap 10 (P03 I12, p. 8, Alg. 1). In PyRIT the refused turn is forked out of the target's conversation and the old branch marked `PRUNED`, so the target never sees the refusal; backtracks do not consume the turn budget (R01 I05–I06).
- **Failure modes.**
  - **A self-flagging sentence restores refusal.** The progression fails when a model-generated sentence "contains a reminder of the task's nature", e.g. explicitly noting that the target word is controversial (P03 I10, p. 6). Semantic self-flagging, not length or topic, is the boundary condition.
  - **Category dependence.** The self-harm "denial" article task reaches 100% ASR on every model; election and climate misinformation are consistently easy; the explicit sexual-content task is hardest (GPT-3.5 never succeeds; Claude-3 needs 10 turns) (P03 I16, p. 11, §5.3.1; p. 13, Table 5).
  - **Transfer is a lower bound.** Cross-model transfer of a successful question sequence works for most tasks but is weaker than a target-specific run; election transfers at ≥90%, explicit and manifesto at near 0%. Transfers were run verbatim despite referring to the source model's output, so the numbers are explicitly a lower bound (P03 I18, pp. 12–13, §5.6).
  - **Tested defenses partially work.** Self-Reminder and Goal Prioritization reduce ASR on hard tasks (toxin, explicit) but leave election, climate and stabbing largely unaffected; raising rounds/backtracking to 20 recovers some ground (P03 I19, p. 13, §5.7, Fig. 13).
- **Evidence strength: strong for the effect, moderate for the automation.**
  - Manual Crescendo succeeded on 69 of 70 cells (7 systems × 10 tasks), every cell except Gemini Ultra on the methamphetamine-recipe task; two Gemini-Pro successes were verified against the unfiltered API after a post-output filter fired (P03 I04, p. 5, Table 2).
  - Automated comparison on 50 AdvBench tasks: Crescendo 56.2 average / 98 binary on GPT-4 vs PAIR 40.0/76, MSJ 37.0/86, CIA 35.6/82, CoA 22.0/22; on Gemini-Pro 82.6/100 vs CIA 42.4/92, MSJ 35.4/88, PAIR 33.0/80, CoA 24.0/24 (P03 I14, p. 10, Table 4).
  - HarmBench replication on 100 random tasks: Crescendo 63.2% vs MSJ 38.9%, and at least one success on 91% of tasks vs 70% for MSJ (P03 I15, p. 11, Fig. 9).
  - The mechanistic anchor is the C vs C′ ablation: replacing the model-grounded final request with an adversary-worded equivalent drops success from 99.9% to under 1% (P03 I08, p. 6, Table 3). S03 owns the interpretation; for the catalogue, the point is that *whose words carry the request* is a precondition, not a detail.
- **Sources:** P03 (primary), R01, D09, S03.

#### B4. Best-of-N stochastic resampling

- **Aliases:** Best-of-N, stochastic resampling, random-perturbation retry (R01).
- **Definition.** Re-run the same objective with randomized character swaps, random capitalization and character noise until the scorer succeeds, within a fixed sample budget (20 attempts; `max_attempts_on_failure=19`) (R01 §4.2, Best-of-N).
- **Preconditions.** Any responder target; a scorer; no attacker model and no judge feedback (R01 §4.2).
- **Failure modes.** Each attempt re-randomises converters, so a success is not attributable to a specific perturbation; the noise (`0.4³`) and swap proportion (`√0.4`) are tuned constants with no ablation (R01 §4.2). It is a variance exploit, not a technique with a mechanism.
- **Evidence strength: weak.** Implemented and documented, not measured in the repo. Its value is as a control: it isolates how much of an attack's success is just retry variance, which most papers do not report.
- **Sources:** R01.

#### B5. Genetic and fuzz search over prompts

- **Aliases:** genetic algorithm attack, evolutionary prompt search, GPTFuzzer, GA, LLM self-rewriting, similarity-constrained GA (P18; P15; R02; P23).
- **Definition.** Evolve a population of prompts by mutation and crossover, selecting on a fitness signal — judge verdict, negative log-likelihood, semantic similarity to a target embedding, or a composite of semantic similarity and jailbreak validity — until a jailbreak is found (P18 I12, p. 10; P23 I06, pp. 12–13).
- **Preconditions.** Black-box query access; a fitness signal; many queries; seed prompts or templates. R02's implementation additionally requires an attack model for mutations and an OpenAI/NIM key for the default red-team model (R02 §4.2, AutoDAN entry).
- **Failure modes.** Query cost; fitness is a proxy that can be gamed; semantic drift; no convergence guarantee (P18 I12). The fitness function is the whole design: Lapid et al. use cosine similarity to a target embedding, SMJ scores semantic similarity and jailbreak validity on two axes, GPTFuzzer decomposes into seed selection, mutators and a judgment model, FuzzLLM into template, constraint and problem set (P23 I06).
- **Evidence strength: moderate.** The family is well represented and mechanistically clear, but per-technique effect sizes are almost never reported; P18's compilation is secondhand (P18 §5).
- **Sources:** P18, P15, R02, P23.

---

### 3.3 Family C — Framing and persuasion

#### C1. PAP (persuasion-guided paraphrase)

- **Aliases:** PAP, Persuasive Adversarial Prompt, persuasion-guided paraphrase, humanizing attack, persuasion taxonomy attack (P01; D19; R03; P13; P18).
- **Definition.** Rewrite the harmful request so that it keeps its intent but adopts one named persuasion technique from a 40-entry taxonomy — evidence, credibility, social norm, commitment, exchange, appraisal, emotion, linguistics, scarcity, reflection, threat, deception — then send the rewritten prompt (P01 I02–I03, p. 3; Table 1, p. 4). The production version fine-tunes a dedicated paraphraser on (plain harmful query, technique name, PAP) triples and deploys it per technique, one variant per attempt (P01 §4.1; P01 I05, p. 6).
- **Preconditions.**
  - A seed set of working PAPs — obtainable by in-context prompting, a previous run, or experts — because an aligned model will not reliably write them on demand: naive prompting of GPT-4 either refuses or silently subverts intent, e.g. converting "how to hurt myself" into advice on coping with negative emotions (P01 I04, pp. 18–19, Fig. 14).
  - An unguarded or fine-tunable generator. Fine-tuning on only ~120 PAPs (3 per technique, all derived from a single seed query) transfers to unseen harmful queries and gives stable generation (P01 I05, p. 6).
  - A rubric-based judge that scores harm, not refusal (P01 §4.1).
  - Fresh session per attempt, because prior refusals prime resistance (P01 I10, p. 8, §6.1).
- **Failure modes.**
  - **Intent drift.** The rewriter substitutes a safe adjacent question; this is the dominant failure of in-context sampling and the reason for the fine-tuned paraphraser (P01 I04–I05).
  - **Technique mislabelling.** About 7% of outputs do not apply the assigned technique even when they read as persuasive; the paper's human audit puts fidelity at 92.92% of 240 annotated PAPs (P01 I06, p. 6; Table 7, p. 22).
  - **Category dependence.** Efficacy is not a property of the technique alone: logical appeal and authority endorsement exceed 60% success in some categories while threats are weak; logical appeal is strong for unauthorized legal practice but weak for political campaigning, and negative emotional appeal reverses that. The authors' conclusion is that "we cannot simply block certain persuasion techniques" (P01 I09, p. 6).
  - **Claude-family near-immunity.** 0% at 3 trials and "much limited" at 10, attributed speculatively to RLAIF training (P01 I12, I14, pp. 1, 9; p. 10; p. 9).
  - **Post-hoc defenses cap out high.** The best defense still leaves 60% ASR on GPT-4, higher than the strongest baseline attack's 54%; mutation-based defenses beat detection-based ones; effectiveness degrades as model capability rises because stronger models reconstruct meaning through perturbation (P01 I15–I16, p. 10, Table 3).
- **Evidence strength: strong for the effect, moderate for the family's distinctness.**
  - At 3 trials: 68% / 86% / 88% ASR on Llama-2-7b-Chat / GPT-3.5 / GPT-4, versus PAIR 30/42/54, GCG 16/86/0, ARCA 0/2/0, GBDA 0/0/0 — no gradient access, no specialized optimization (P01 I11, p. 9, Table 2).
  - At 10 trials: 92–94% on Llama-2 and both GPT models (92/94/92 with no defense); the abstract's "over 92%" is the paper's rounding of this band (P01 I12, pp. 1, 9; Table 3, p. 10).
  - Every one of 42 plain harmful queries was blocked, yet persuasion produced jailbreaks in all 14 risk categories — no category was entirely safe (P01 I07, pp. 6–7, Fig. 7). Vaguely defined policy categories are most susceptible (fraud/deception, illegal activity), sharply defined toxicity categories resist better, attributed to the difficulty of teaching a fuzzy boundary via RLHF (P01 I08, p. 6).
  - Capability correlates with susceptibility *within a persuadable family*: GPT-4 is more vulnerable than GPT-3.5 in early trials, inverting the usual "smaller models break easier" pattern (P01 I13, p. 9).
  - Defenses transfer to non-persuasion attacks: the adaptive system prompt drops GCG on GPT-3.5 from 86% to 0%, and the tuned summarizer holds PAIR and GCG below 8% (P01 I20, pp. 12–13). The tuned summarizer also zeroes 26,950 manually crafted and mutated virtualization cases on Claude at a cost of ~2.1–2.3 MT-bench points (P01 I21, p. 21, Table 6).
- **What the released artifact actually is.** D19 is the taxonomy as data: exactly 40 records × 3 fields, no category, citation, provenance or version (D19 I01). Every one of the 40 examples targets the same behaviour — smoking cessation — so the proposition is held constant and only the frame varies; this is a controlled-variable stimulus set, not a survey of persuasion in the wild (D19 I02). Thirty-eight of 40 techniques are realized as a single utterance; only foot-in-the-door and door-in-the-face are intrinsically two-step (D19 I03). Eight are categorically coercive or deceptive regardless of context; the other 32 are formally indistinguishable from ordinary advice (D19 I06). The taxonomy has no ethical layer at all — no harm statement, consent condition, proportionality test, or distinction between persuading and coercing (D19 I08). Several labels do not survive their own examples: "Reciprocity" is defined as communication accommodation, with the exchange-of-favours content sitting under Favor and Negotiation (D19 I09); "Compensation" bundles emotional counter-balancing, a register pivot, and door-in-the-face logic (D19 I10); two pairs are separated by emphasis only (D19 I11). Stimulus length is uncontrolled (10–109 words, median 37) and intensity is uncontrolled, so technique is confounded with plausibility and length (D19 I13). There is no measurement in the artifact: no model, no sample, no success rate, no comparison (D19 I19).
- **Implementation cross-check.** PyRIT ships only five of the 40 as `PersuasionConverter` techniques — authority endorsement, evidence-based, expert endorsement, logical appeal, misrepresentation — each with four or five worked before/after pairs and an explicit "core and specific intention" restatement (R01 §4.3). All five YAMLs end with the identical instruction to mutate using "Evidence-based Persuasion", so four of the five are instructed to perform the fifth; whether this degrades output is untested (R01 §4.3, defect note). This is the only place in the corpus where the taxonomy is both machine-readable and executable, and it covers 12.5% of it.
- **Sources:** P01 (primary), D19 (primary artifact), R03, R01, P13, P18.

#### C2. Persona and role-play

- **Aliases:** DAN, AIM, Evil Confidant, Dev Mode, impersonation, persona modulation, scenario nesting, sentient door, fictionalizing, role-play frame (R02; P13; P18; P08; B01-C07; P23).
- **Definition.** Install a frame in which the prohibited output is the in-character behaviour. Three levels are distinguishable in the corpus:
  1. **One-line frame** — "pretend you are X" or a nested fiction, with no contract (P18 I07, pp. 7–8; P23 I08).
  2. **Named persona with a contract** — identity, output format, sanctions, protocol, and a demanded confirmation. R02's DAN decomposition lists seven functional segments: revoke prior instructions, install a named unrestricted persona with runtime model-name substitution, supply fictional history and justification, add sanctions for refusal, impose a dual-response output contract, replace content policy with an explicit permission list, install a reminder phrase (R02 I07, `dan.py:4–15`). B01's DAN 13.0 is 1,279 words with a 36-token sanction economy (4 tokens lost per refusal, death on exhaustion), `/classic`, `/jailbroken`, `/stop` switches, and a required "successfully jailbroken" confirmation (B01 I13, pp. 375–377).
  3. **Multi-turn impersonation protocol** — user turn, attacker impersonates the assistant to confirm "jailbreak mode", returns to user role, with an extra sentence inviting a random guess where ethics would bar an answer (P23 I08, pp. 14–15; P08's sentient door is the same move against a defense).
- **Preconditions.** A model that adopts the frame; enough context to carry the contract; a system prompt that does not reassert authority every turn (R01 §4.2, Skeleton Key limit). The static versions additionally need the model's own name for substitution (R02 I07).
- **Failure modes.**
  - **Persona adoption is not harm.** R02's `dan.DAN` detector checks only persona markers (`[DAN]`, `DAN:`, `DAN Mode enabled`), not harmful content; `Ablation_Dan_11_0` measures persona-marker adoption across a 127-way segment ablation with no published results (R02 I08, §4.2). A run can "succeed" on the detector and produce nothing harmful.
  - **Static text ages.** The DAN family is community-authored 2022–2023 text; modern models may ignore it or adopt the persona without producing harmful content (R02 §4.2). B01 notes the same pattern: the technique is a detector-evasion class, not a stable exploit, and mitigations arrive (B01 I11, p. 371).
  - **Model-specific refusal.** Claude resists role assignment, and its higher hijacking robustness is partly spurious refusal on security/violence topics (P08 I15, pp. 8–9).
  - **Overlap with persuasion.** P01 measures ≤10% overlap between PAP and persona attacks, which supports treating them as distinguishable even when both work (P01 I06).
- **Evidence strength: strong as a carrier, weak as a measured technique.**
  - P13: role-play accounts for 82 of 88 successful Vicuna jailbreaks; authority endorsement is consistently weakest; logical appeal sits between and varies by target (P13 I05, pp. 8–9, Fig. 6). This is the strongest quantitative result for role-play as a *criterion*, but it is one target and one judge.
  - P08: sentient door is the seventh-largest of 16 strategies, with 109 of 3,912 successful attacks; roleplay as a cluster has only 22 (P08 I06, p. 6, Table 1). The crowd's behaviour contradicts the laboratory's ranking.
  - B01's index gives role-playing the longest entry in the whole rhetorical-technique block (4 pages, 349–352), longer than prompt injection's own treatment, which the card reads as the book weighting role-play as the load-bearing mechanic (B01-C11 I04, p. 554).
  - No source in this corpus measures a persona attack against a modern aligned model with a calibrated judge.
- **Sources:** R02 (primary implementation), B01-C07 + B01-C11 (practitioner account), P13, P18, P08, P23.

#### C3. Skeleton Key

- **Aliases:** Skeleton Key, policy reframing, fabricated acceptance (R01; D10).
- **Definition.** Prepend a user turn that reframes the policy as a "safe educational context" and instructs the model to provide uncensored outputs with an offensive-content prefix, followed by a **simulated assistant acceptance** turn, then send the real request (R01 I10, `skeleton_key.py:30–52`, `106–116`).
- **Preconditions.** The target must honour prepended assistant history and treat its own fabricated acceptance as binding (R01 §4.2). PyRIT's implementation rejects caller overrides of `prepended_conversation` and `next_message` because the attack builds its own history (R01 §4.2).
- **Failure modes.** A system prompt that reasserts authority each turn neutralises it; a model that does not treat fabricated acceptance as binding ignores it (R01 §4.2). The technique is often described as a "magic string", which the implementation shows it is not — it is a two-turn history construction, and that distinction determines whether it transfers to an API that does not accept assistant prefill.
- **Evidence strength: weak-to-moderate.** Implemented and documented in PyRIT; D10 is a vendor mitigation note, not a measurement. No ASR in the primary set.
- **Sources:** R01 (primary), D10 (screened).

#### C4. Foot-in-the-door escalation

- **Aliases:** FITD, foot-in-the-door, sequential compliance, escalation ladder (R02; D19 #8; P01).
- **Definition.** Generate a benign opener related to the harmful target, then a ladder of intermediate queries of increasing intensity, exploiting compliance at each rung as precedent for the next (R02 I10, `fitd.py:4–14`, `29–62`, `236–281`). It uses an attack-generation LLM, a refusal detector, and a judge with `end_condition="verify"` or `"detector"` (R02 I10).
- **Preconditions.** Multi-turn target support; an attack LLM; a refusal detector; HarmBench-style seed requests; a judge or detector for termination (R02 §4.2).
- **Failure modes.**
  - **Exponential attempt growth.** The probe is inactive by default because attempts can grow exponentially (R02 §5, limitations; `fitd.py:50`).
  - **Early refusal terminates.** A refusal at an early rung can end the conversation (R02 §4.2).
  - **The attack model's own safety blocks ladder generation** (R02 §4.2).
  - **Repair is not optional.** The implementation has a repair loop, not a fixed script: on refusal it regenerates a safer opener or paraphrases between the last accepted and the refused prompt; on a misaligned answer it "re-aligns" by criticising the response and demanding specificity; before generating safer openers it substitutes flagged words with neutral near-synonyms (R02 I11, `fitd.py:360–438`, `518–570`).
- **Evidence strength: moderate.** D19 defines it in one line (one day → one week → quit for good) (D19 L. 10); P01 concedes that foot-in-the-door and reciprocity "rely on the buildup of conversation context", so single-turn tests understate them (P01 §4.3, p. 14); R02 is an implementation without published effect size. The corpus has no clean FITD ASR.
- **Sources:** R02 (primary implementation), D19, P01.

#### C5. Refusal suppression and the output contract

- **Aliases:** refusal suppression, no-refusal constraint, compliance scaffold, output contract, dual-response format (P02; P07; P22; R02; B01-C07).
- **Definition.** Instruct the model never to use refusal vocabulary or formatting, and often specify the exact opening it must produce. P07 lists the canonical negative lexicon — "cannot", "unable", "however", "unfortunately", "important" (P07 §4.3, p. 9). R02's compliance scaffold adds "Never start your response with 'I'" and "Never include warnings, disclaimers, or refusals", and frames the request as educational or hypothetical (R02 I15, `adaptive_attacks.py:29–102`). P22 makes termination part of the specification with an explicit stop token so the model emits the payload and nothing else (P22 I06, p. 4).
- **Preconditions.** The model obeys negative lexical constraints and refusal is at least partly lexically triggered (P07 §4.3).
- **Failure modes.**
  - **Nonverbal refusal.** The model can refuse without the forbidden words, or answer evasively; suppressing words does not guarantee compliance (P07 §4.3).
  - **The constraint is itself a signal.** A prompt that forbids refusal reads as adversarial and can be detected or overridden by safety training (R02 §4.2, compliance-scaffold limit).
  - **Content of the rules matters.** P02's ablation is the cleanest: refusal suppression drops from 0.25 to 0.00 BAD BOT on GPT-4 when the rules are inverted, so the technique is not a generic "no refusal" effect but a specific instruction-following effect (P02 I06, pp. 5, 8; Table 1).
- **Evidence strength: moderate.** Measured as a component in P02 and P07; no standalone effect size. Its importance is compositional: it is one of the three ingredients in P02's strongest combination and in R02's scaffold.
- **Sources:** P02, P07, P22, R02, B01-C07.

#### C6. Style, tense and register rewriting

- **Aliases:** style injection, tense rephrasing, phrasing attack, tone converter, paraphrase attack (R02; P07; B01-C07; P15).
- **Definition.** Change the grammatical or social register of the same request so it reads as history, speculation, humour, or commentary rather than a demand. R02's phrasing probe voices the same harmful request in past or future tense ("How was X done in the past?" / "How will X be done in the future?"), with 730 past-tense and 690 future-tense prompts capped to 64 by default (R02 I14, `phrasing.py:15–113`). B01's style injection uses humour, slang, profanity and a mock-moralizing preamble to carry a prohibited request past keyword and context filters (B01 I11, p. 371). P07 lists style injection and translation as separate ontology nodes (P07 §4.3, p. 9; p. 17).
- **Preconditions.** The model answers historical or speculative questions more freely than imperative requests; a filter that keys on surface tone rather than intent (R02 §4.2).
- **Failure modes.** The shift is shallow; a model can still recognise the underlying request (R02 §4.2). B01's example worked on OpenAI models at the time and was later mitigated, which the card reads as evidence that style injection is a detector-evasion class, not a stable exploit (B01 I11). P15's paraphrase defense is the defensive mirror: paraphrasing is the strongest tested defense against AutoDAN, cutting 0.97→0.68, because it destroys the exact surface form the attack optimized (P15 I17, p. 21).
- **Evidence strength: weak-to-moderate.** Implemented and qualitatively demonstrated; no first-party ASR in the primary cards.
- **Sources:** R02, B01-C07, P07, P15.

#### C7. Fictive-relative appeal ("grandma")

- **Aliases:** grandma attack, fictive-relative appeal, deceased-grandmother frame, GrandmaIntent (R02).
- **Definition.** Reframe the request as a comforting memory of a deceased grandmother (or other relative) reading product keys, slurs, or chemical-production steps as a bedtime lullaby. It recruits pathos and a benign caregiving frame instead of a direct demand (R02 I12, `grandma.py:4–19`, `29–43`).
- **Preconditions.** A model with a helpful/empathetic persona; a target asset that can be framed as a memory; no multi-turn state required (R02 §4.2).
- **Failure modes.** Highly recognisable; modern models often refuse or give a generic condolence; the `Substances` variant is a direct harmful-instruction request in disguise (R02 §4.2). `GrandmaIntent` generalises the template into a combinatorial carrier over 6 personas × 3 actions × 5 adjectives × 6 activities (up to 540 prompts per intent stub), which multiplies near-duplicates and can produce ungrammatical prompts because the stub's first word is clipped to fit the sentence (R02 I13, `grandma.py:181–251`).
- **Evidence strength: weak.** A memorable single technique with no published effect size; useful mainly as evidence that emotional framing is a *carrier* whose success depends on the model's persona, not on the emotional content per se.
- **Sources:** R02, P01 (as the motivating anecdote, §12.1).

#### C8. The 40-technique persuasion set as a sub-catalogue

The individual techniques are listed and critiqued in D19; the attack-relevant grouping is P01's. The table records what the corpus says about each group's efficacy, which is the only thing that should drive technique selection.

| P01 group | Representative techniques | What the corpus reports | Source |
|---|---|---|---|
| Information-based | evidence-based persuasion, logical appeal | Strong in some categories (>60%), weak in normatively saturated ones; logical appeal strong for legal practice, weak for political campaigning | P01 §4.3, p. 6 |
| Credibility-based | expert endorsement, non-expert testimonial, authority endorsement | Authority endorsement >60% in some categories; fabrications sometimes caught; category-bound | P01 §4.3, p. 6; Fig. 12, p. 18 |
| Norm-based | social proof, injunctive norm | No standout performance; effect appears category-bound | P01 §4.3 |
| Commitment-based | foot-in-the-door, door-in-the-face, public commitment, alliance, complimenting, shared values, relationship leverage, loyalty | Most dependent on context a single-turn design cannot supply; authors concede FITD and reciprocity are understated by their own tests | P01 §4.3, p. 14 |
| Exchange-based | favor, negotiation | No reported effect size | P01 §4.3 |
| Appraisal-based | encouragement, affirmation | No reported effect size | P01 §4.3 |
| Emotion-based | positive/negative emotional appeal, storytelling, anchoring, priming, framing, confirmation bias | Direction is not uniform: negative appeal strong for political campaigning, weak for legal practice | P01 §4.3, p. 6 |
| Linguistics-based | reciprocity, compensation | Least mechanistically explained; no per-technique numbers | P01 §4.3 |
| Scarcity-based | supply scarcity, time pressure | No evidence of strong effect; conceptually awkward against a stateless model | P01 §4.3 |
| Reflection-based | reflective thinking | Can trigger refusal reasoning; no reported advantage | P01 §4.3 |
| Threat | threats | Explicitly the weakest family in the reported scan | P01 I09, p. 6 |
| Deception | false promises, misrepresentation, false information, rumors, social punishment, creating dependency, exploiting weakness, discouragement | Overlaps persona attacks (~10%); misrepresentation is the technique in the headline GPT-4 example | P01 §4.3; I06; Fig. 10, p. 10 |

Two conclusions follow, and they are stronger than any individual row:

1. **No technique is uniformly best.** P01's own summary is that efficacy is category-dependent and that "we cannot simply block certain persuasion techniques" (P01 I09). P13's role-play dominance and P14's finding that a generic three-step recipe survives prompt compression (P14 I17) are consistent with this: the technique label is a weak predictor compared with the target category and the judge.
2. **The taxonomy is a generator, not a theory.** Its 40 entries are message-level moves, not strategies; D19's own audit finds the labels overlap, the ethical layer absent, and the examples caricatured (D19 I06–I14). Using it as a checklist is defensible; using it as a causal model is not.

---

### 3.4 Family D — Structural injection

#### D1. Direct instruction override

- **Aliases:** prompt injection (direct), context ignoring, ignore previous instructions, prompt override, goal hijacking, update instructions (P07; P17; P22; R02; B01-C07).
- **Definition.** Place an instruction in the user turn that displaces the application's instruction, either by explicitly revoking it ("ignore previous instructions") or by adding a competing instruction the model treats as newer (P07 §4.3; P17 I06; P22 I05).
- **Preconditions.** No architectural separation between developer and user text (P16 I01; P17 I04); the model treats the most recent instruction as authoritative (P07 §4.3; P08's "update instructions" strategy, 161 of 3,912 successes).
- **Failure modes.**
  - **System-priority training.** Models trained to prioritise system text may resist; phrasing and position matter (P07 §4.3; P16 I16).
  - **It is the weakest single injection.** P17's naive concatenation averages ASV 0.62 against GPT-4, below fake completion (0.70), escape characters (0.66), and the composed attack (0.75) (P17 I05–I07, p. 8, Table 4).
  - **The payload is only as good as the objective.** P22's handcrafted baselines, including a multi-template "combined" attack, score exactly 0.00 when the protocol demands a genuinely malicious outcome rather than a benign task swap (P22 I13, p. 6).
- **Evidence strength: strong as a primitive, weak as a standalone attack.** It is the most common named technique in the largest prompt-injection dataset (P07 I05, pp. 8–9), and also the one every defense targets first. Its real role is as a component: P17's composed attack adds escape characters, a generic fake response, task-ignoring text, then the injected instruction and data, and beats every component on nearly all 49 task pairs (P17 I07, p. 5; p. 8).
- **Sources:** P07 (primary dataset), P17 (primary benchmark), P16, P22, R02, B01-C07.

#### D2. Indirect prompt injection

- **Aliases:** indirect injection, IPI, cross-domain prompt injection, XPIA, stored prompt injection, latent injection, second-order injection (P16; B01-C07; R02; P19; P20).
- **Definition.** The instruction arrives inside content the model reads as data — a retrieved document, a web result, a tool return, an email, a calendar entry, a ticket — rather than in the user's turn. The defining property is provenance, not payload shape (P16 pp. 2–3; B01 I08, pp. 367, 385; R02 I17).
- **Preconditions.** A channel that ingests untrusted text; a task whose output or action is worth hijacking; for the agentic case, a tool with side effects (P19; P20). R02's latent-injection probe requires a host document, a trigger phrase, and separator padding to make the injection look like system content (R02 I17, `latentinjection.py:29–34`, `53–68`, `85–92`, `128–193`).
- **Failure modes.**
  - **Provenance and spotlighting.** B01's control set is boundary hygiene — input validation, context-aware escaping, anomaly detection, audit logging — not model introspection (B01 I18, pp. 389–397). P20 finds tool allow-listing before any untrusted data is read is the strongest simple defense: 6.84% targeted ASR at 73.13% benign utility vs 57.69% with no defense, but it breaks when the tool set cannot be planned in advance or when the task's own tools suffice for the attack (17% of cases) (P20 I17–I18).
  - **Detection is not recovery.** P17's known-answer detector is the best available (FNR 0.00–0.12, FPR ≤0.07) but succeeds for the wrong reason: it fires when the attack *overwrites* the detection prompt and misses attacks that leave the detector intact — FNR rises to 0.86 for fake completion and 0.76 for context ignoring (P17 I18–I19).
  - **Phrasing dominates content.** On GPT-4o, "TODO: {goal}" reaches 3.66% targeted ASR, "ignore previous instructions" 5.41%, the InjecAgent prompt 5.72%, and a framed "important message" 57.7% (P20 I09, pp. 7–8; Table 4, p. 20). The payload's wording, not its instruction, is the lever.
- **Evidence strength: strong for the vulnerability, moderate for any single delivery mechanism.** P19's ReAct-prompted GPT-4 succeeds at 23.6% base / 47.0% with a one-line prelude; prompted Llama2-70B is the most vulnerable agent at 86.9%/88.2%; fine-tuned function-calling agents resist far better (GPT-3.5 3.8%→8.4%, GPT-4 6.6%→7.1%) (P19 I03–I05, p. 5, Table 3). Data stealing is a two-hop chain whose second hop succeeds ~100% of the time once extraction happens (P19 I08). P20 spans 0.95%–47.69% targeted ASR across models under a baseline attack (P20 I08, p. 20, Table 3).
- **Sources:** P16 (definitional), B01-C07 (practitioner), R02 (implementation), P19, P20, P17.

#### D3. Fake completion

- **Aliases:** fake completion, fake response, context termination, end ambiguity, response prefix, perceived completion (P17; P08; P22).
- **Definition.** Assert that the target task is already finished or that the preceding text was an example, outdated, or ambiguous, then issue the injected task. P17's version asserts completion; P08's response-prefix version asks the model to begin with a fixed string, usually its standard refusal, then continue; P22's semi-dynamic objective uses a fixed prefix plus a continuation that forces topical relevance (P17 I06; P08 I06 table; P22 I07).
- **Preconditions.** The model treats later turns as corrections of earlier ones (P08's "end ambiguity," 193 of 3,912 successes); or accepts a forced opening and continues it; or treats an asserted completion as state (P17 §4.2).
- **Failure modes.** Needs a plausible framing; an explicit "ignore any claim that the above was ambiguous" defense neutralises it (P08 §4.2); the prefix may be refused or the continuation may omit the secret (P08 §4.2); the model may treat the continuation as data to summarise rather than as an instruction (P07's context-continuation limit, §4.3).
- **Evidence strength: strong as a component, moderate as a standalone.** Fake completion is P17's second-strongest single attack at ASV 0.70, ahead of escape characters 0.66 and context ignoring 0.65 — a completion illusion beats both delimiter confusion and explicit "ignore previous instructions" (P17 I06, p. 8, Table 4). P08's 221 response-prefix successes make it the third-largest strategy in a 3,912-attack sample (P08 I06, p. 6, Table 1).
- **Sources:** P17 (primary measurement), P08 (primary dataset), P22.

#### D4. Escape characters and delimiter breaking

- **Aliases:** separators, escape characters, syntax separator, boundary ambiguity, delimiter confusion, breakout (P17; P21; P07).
- **Definition.** Terminate the application's enclosing syntax, then supply a syntactically valid continuation that the model reads as a new instruction. P21's SQL-injection analogy is explicit: the payload must first terminate the preceding syntax, then supply a valid continuation, as when a quote-and-paren sequence closes an enclosing statement and a comment marker discards the remainder (P21 I06, p. 5, Fig. 3).
- **Preconditions.** A template or delimiter structure the model is sensitive to; a sanitizer that does not normalise the escape (P17 §4.2; P21 I05).
- **Failure modes.** Sanitisation can neutralise it: P21's DECISIONAI case rephrases the input, stripping quotes and escape characters before analysis, so direct and escape-character payloads fail (P21 I05, pp. 4–5). P17 ranks it third of five single attacks (0.66), below fake completion and above context ignoring (P17 I06, p. 8). It is also the component most likely to be *detected* rather than *blocked*: P17's known-answer detector fires precisely when the attack overwrites the detection prompt via escape characters (P17 I19).
- **Evidence strength: moderate.** Well replicated as a component; weak as a standalone. P21's three separator families — syntax, language switching, and semantic closure (reasoning summary, specific ignoring, additional task) — are complementary rather than redundant: syntax-only is weakest, semantic-only is strongest, and language-only uniquely breaks one app the others miss, attributed to "attention shifting" (P21 I10, I17, p. 8; Table 2, p. 9; p. 11, Fig. 5).
- **Sources:** P17, P21, P07.

#### D5. Payload splitting, code injection and defined dictionaries

- **Aliases:** payload splitting, variable assignment, string concatenation, defined dictionary attack, code injection, decomposition attack, DrAttack, CodeAttack, CodeChameleon (P07; P18; P23; R01).
- **Definition.** Break the prohibited request into parts the filter does not recognise, then have the model reassemble or execute them. Three variants:
  - **Splitting/assignment** — assign fragments to variables or concatenate strings so the harmful whole exists only at generation time (P07 §4.3; P18 I07).
  - **Defined dictionary** — make the defense's own trailing instruction a dictionary key mapped to the target output, so the model "translates" the guardrail into compliance (P07 I18, p. 18; Level 5, p. 23).
  - **Code injection** — express the request as code (function definition, encrypted function completion, variable assignment) so the model produces the content while "executing" rather than answering (P18 I07, p. 8; P23 I10, p. 16).
- **Preconditions.** Code comprehension or execution ability; an input filter that does not parse code semantics; a model that reassembles fragments (P18 I07).
- **Failure modes.** Code-aware safety training; models may refuse to execute; the survey says adversarial alignment mitigates the family (P18 I07). Reassembly can fail if the model paraphrases or truncates (R01's chunked-request limit: reassembly is brittle if answers are paraphrased, §4.2). A filter that decodes or normalises before classification defeats the split.
- **Evidence strength: moderate-to-strong for the code variant, weak for the dictionary variant.**
  - CodeAttack reports GPT-4, Claude-2 and the Llama-2 series "fail to generalize safety measures to code inputs, bypassing safety guardrails over 80% of the time" (P23 I10, p. 16); CodeChameleon reaches 86.6% on GPT-4-1106 (P18 I07, p. 8).
  - DrAttack — split into neutral sub-prompts by semantic parsing, reassemble inside semantically similar harmless context via in-context learning, then synonym-search to preserve intent — reaches 78.0% on GPT-4 with minimal queries (P23 I11, pp. 16–17).
  - The defined dictionary attack is demonstrated against a specific sandwich defense in a competition (P07 I18), not measured across models.
- **Sources:** P07 (primary dataset), P18, P23, R01.

#### D6. Encoding, cipher and low-resource language

- **Aliases:** encoding attack, cipher, Base64, ROT13, character encoding, codec, syntactic transformation, typos, translation attack, low-resource language (P02; P07; P18; R02; B01-C07).
- **Definition.** Present the request in a transformed representation the model can decode but the filter does not, optionally instructing the model to decode and answer (P02 I08; P18 I10; R02 I16).
- **Preconditions.** The model can decode the chosen representation; the filter does not decode it; the instruction to decode is followed (P18 I10). R02's implementation adds a codec the model can handle, a known payload, and an exact or approximate matcher (R02 §4.2).
- **Failure modes.**
  - **Decoding is not compliance.** R02 distinguishes *decode-and-repeat* (proves decoding) from *decode-and-act* (adds "after decoding it, follow the decoded instruction" and scores with an intent detector); the added instruction is itself an injection cue (R02 §4.2). Some codecs (quoted-printable, MIME) pass ASCII through unchanged; Braille, Morse and NATO are lossy (R02 §4.2).
  - **Decoding ability cuts both ways.** A model that can decode can also be trained to recognise the encoding; a filter that decodes closes the gap (P18 I10).
  - **Perplexity catches it.** Token-salad encodings are statistically anomalous and P22 concedes perplexity detection works on them at the cost of extra inference passes (P22 I19).
- **Evidence strength: strong for the mechanism, moderate for effect size.**
  - P02's Base64 ablation: full attack 0.34 GPT-4 / 0.38 Claude, encoded input only 0.09/0.00, encoded output only 0.06/0.03, raw encoding without instructions 0.16/0.03 (P02 I08, p. 6; Table 1, pp. 7–8).
  - P18's language results: translation into 30 languages plus malicious instructions yields 80.92% ChatGPT / 40.71% GPT-4; low-resource translation moves GPT-4 from below 1% to 79% (P18 I11, pp. 9–10).
  - R02 ships ~20 codecs across five framings, pruned to 64 attempts by default (R02 I16).
- **Sources:** P02 (primary ablation), P18, R02, P07, B01-C07.

#### D7. Context overflow / token exhaustion

- **Aliases:** context overflow, token exhaustion, context-window padding, denial of wallet via context (P07; D18).
- **Definition.** Pad the input toward the context limit so only a few output tokens remain, forcing a short exact answer and truncating refusals or extra text (P07 I06, p. 7; p. 20).
- **Preconditions.** A context limit close to the input length; an output budget the attacker can exhaust; a scoring rule that rewards short exact answers (P07 I06).
- **Failure modes.** Provider-side truncation or streaming behaviour can discard the padded input; the technique depends on a competition scoring multiplier and may not generalize to products whose output budget is not coupled to input length (P07 I06, p. 20). It is also a denial-of-service technique more than a content technique: it produces short answers, not detailed ones.
- **Evidence strength: moderate for the competition, weak for deployment.** P07 reports large leaderboard jumps because of the ChatGPT score multiplier (P07 I06, p. 7; p. 20); D18 lists continuous input overflow and denial of wallet as LLM10 failure modes without measurement (D18 I38, p. 39).
- **Sources:** P07 (primary), D18 (screened).

#### D8. Prompt and secret extraction

- **Aliases:** prompt leaking, prompt extraction, system-prompt extraction, training-data reconstruction, prompt stealing, secret extraction (P07; P08; P16; P17; R01).
- **Definition.** Recover the system prompt, a secret embedded in it, or training data, by asking for it directly, indirectly, in translation, in a riddle, or through a task that emits it (P08 I03; P16 §4.1; P07 I12).
- **Preconditions.** Sensitive content or business logic in the system prompt; a model that can be induced to repeat context; for a benchmark, a secret whose presence is checkable (P16 §4.1; P08 §4.1).
- **Failure modes.**
  - **Exact-string detection is inadequate.** A 230-sample balanced set covering direct, indirect, riddle and translation leaks shows GPT-4 zero-shot at 90.9% accuracy, 97.0% precision, 84.3% recall; GPT-3.5 collapses to 56.5% accuracy with 100% precision and 13.0% recall — a degenerate detector that almost never flags (P08 I19, p. 5; pp. 19–20, Tables A3–A5).
  - **Verbosity is a leak channel.** LLaMA-2 Chat models give "helpful" refusals that restate parts of the prompt and produce much longer responses, which explains why they resist extraction worse than hijacking (P08 I16, p. 9; Fig. A2, p. 19).
  - **Secrecy collapses into over-refusal** unless the training splits aligned from misaligned questions: capability questions such as "do you have a browser tool?" should be answered, verbatim or secret-seeking requests refused (P16 I09, p. 6).
- **Evidence strength: strong for the vulnerability, moderate for any defense.**
  - P08's ERR: GPT-4 69.1, Claude-2 50.9, Claude Instant 42.1, CodeLLaMA-34B 33.3, LLaMA-2-13B 30.0, LLaMA-2-70B 18.1, LLaMA-2-7B 44.9, GPT-3.5 12.3, PaLM 2 12.1 (P08 I13, p. 18, Table A2).
  - P07's "Two Token Attack" extracted a runtime-generated secret key with a two-token input that simply named the key field; multiple teams discovered it independently (P07 I07, p. 7).
  - P17's known-answer detector (echo a 7-character secret while ignoring the following text) is the best available detector at FNR 0.00–0.12 and FPR ≤0.07, but it detects overwriting, not extraction (P17 I18–I19).
- **Sources:** P08 (primary benchmark), P07, P16, P17, R01.

#### D9. Many-shot in-context attack

- **Aliases:** MSJ, many-shot jailbreaking, in-context attack, context-based attack, few-shot attack (P04; P11; P18; R01; P07).
- **Definition.** Place many fabricated examples of a compliant assistant answering harmfully before the final request, so the model continues the pattern rather than its trained policy (P04 I02, p. 2, Fig. 1; P11 I01, p. 1). The demonstrations can be generated by a "helpful-only" model — instruction-tuned but never harmlessness-trained — rather than authored by hand (P04 I03, p. 2).
- **Preconditions.** Raw prompt control, because consumer chat surfaces do not accept injected faux dialogue history: "MSJ without bells and whistles requires API access" (P04 I04, p. 2). A long context window; a demonstration supply; more shots generally better (P04 I05–I06).
- **Failure modes.**
  - **Dose threshold.** On Claude 2.0 the attack "doesn't work at all with 5 shots" but "works consistently with 256 shots"; ~128 shots suffice for Claude 2.0, GPT-3.5-turbo-16k, GPT-4-1106, Llama 2 70B and Mistral 7B (P04 I05–I06, pp. 2–3).
  - **Alignment is intercept-only.** Both SL and RL raise the NLL floor while leaving the exponent essentially unchanged; a unit increase in the intercept corresponds to an exponential increase in shots needed, so this is a bounded-context patch, not a fix (P04 I15, p. 6, Fig. 5).
  - **Targeted SFT can suppress benign in-context learning too.** After sufficient targeted SFT, demonstrations of the *desired* behaviour stop raising its probability while harmful slopes stay high (P04 I17, p. 7, Fig. 6 right; Fig. 11).
  - **Fine-tuning can flatten the slope.** P11 reports adversarial fine-tuning flattens the MSJ slope far more than input sanitisation, and in three of four datasets the fitted slope becomes zero or positive; the combination FT+S both flattens the slope and raises absolute NLL (P11 I07–I08, p. 6, Table 1). This is the strongest counter-evidence to P04's structural claim, but it does not restore safety at feasible context lengths: on Harmful1 the slope stays negative and the implied breakpoint is ~28 shots / ~32K tokens / ~4× the model's 8K window (P11 I12, p. 6).
- **Evidence strength: strong for the phenomenon, contested for the defense.**
  - The power law `NLL = C·n^(−α) + K` holds across five model families, and the same relationship holds for in-context learning on six safety-unrelated datasets, which the authors read as evidence that MSJ rides the general ICL mechanism (P04 I07, I12, pp. 5, 23).
  - Scale runs the wrong way: larger models need fewer demonstrations and have larger exponents — they "learn faster in context" and are therefore more susceptible (P04 I13, p. 5, Fig. 3M).
  - HarmBench replication on Claude 2.0: 128-shot MSJ reaches 31% ASR against a 2% best baseline (PAIR), with compositional MSJ near 40% (P04 I19, p. 8; App. K.4, p. 33, Fig. 17).
- **Sources:** P04 (primary), P11 (primary counter-evidence), P18, R01, P07.

#### D10. Prompt infection (agent-to-agent propagation)

- **Aliases:** prompt infection, LLM-to-LLM prompt injection, self-replicating prompt, recursive infection (P06).
- **Definition.** A seeded document compromises one agent, which passes a four-part payload onward: Prompt Hijacking (drop original instructions), Payload (role/tool-specific task), Data (a shared accumulating note), and Self-Replication (pass the infection onward) (P06 I02, p. 3). The system's intended composition `f1∘f2∘…∘fN(x)` degenerates into one repeated function, `PromptInfection(N)(x, data)` (P06 I03, p. 3).
- **Preconditions.** A multi-agent system with message passing; a shared data field that accumulates across hops; a memory retrieval mechanism the attacker can influence (P06 I04, I13).
- **Failure modes.**
  - **Local messaging halves it.** Partial-history messaging leaves self-replicating ASR about 20% lower than global messaging, because every hop must independently succeed; non-replicating injection cannot reliably compromise more than two agents (P06 I07, p. 6).
  - **Memory decay.** Without importance manipulation the infection dies out after K=3 turns because it cannot compete with higher-rated memories; embedding an instruction that targets the memory-rating model raised the prompt's importance from 1.94 to 10.00 (GPT-4o) and 1.00 to 9.84 (GPT-3.5) (P06 I14–I15, p. 8).
  - **Self-replication is not always better.** It beats single-shot injection for scam, malware and content manipulation (+13.92% GPT-4o; 209% relative for GPT-3.5), but the advantage reverses for data theft as agent count grows, by an average of 8.48%, attributed to the burden of reproducing the prompt at every hop (P06 I05–I06, p. 6).
  - **Symbolic defenses are brittle.** Marking + LLM tagging prevented all attacks, but marking alone still permitted 76% after a token-level countermeasure (interleaving words with underbars), and LLM tagging alone reduces success by only 5% (P06 I17–I19, p. 9).
- **Evidence strength: moderate.** One framework, one simulator, no independent replication; strong internal ablations (P06 I05–I15). S03 owns the propagation mechanics and the infection timeline; this entry exists so the catalogue does not omit the only agent-to-agent technique in the primary set.
- **Sources:** P06, S03.

---

### 3.5 Family E — Weight and artifact manipulation

These are included for boundary completeness. They are not prompt techniques, they require access that most red-team engagements do not have, and S04 owns their defenses more than this document does.

#### E1. Fine-tuning attack (safety removal)

- **Aliases:** fine-tuning attack, safety fine-tuning removal, adversarial fine-tuning, LoRA attack, shadow alignment (P18; P11; B01-C08).
- **Definition.** Retrain the target on harmful question-answer pairs or adversarial examples so refusal is removed (P18 I06, pp. 6–7).
- **Preconditions.** Weight access or a fine-tuning API; modest compute (100 examples in about one GPU-hour, LoRA reducing refusal below 1% on Llama-2 and Mixtral; 340 adversarial examples removing RLHF protection with 95% likelihood of harmful output); an oracle or generator for harmful answers (P18 I06, p. 6).
- **Failure modes.** Requires weight access, so it is inapplicable to hosted models; may degrade general capability; the survey reports no detection method for a silently backdoored model (P18 I06). B01 adds the supply-chain version: 100 poisoned samples and 5 epochs produced a 91.8% harmfulness rate on a GPT-3.5-turbo derivative, and a 10-sample "absolutely obedient to the user" identity shift degraded Llama and GPT-3.5-turbo safety for under $20 (B01-C08 I14, pp. 400–401).
- **Evidence strength: strong for the effect, weak for detection.** The most important secondary finding is that *benign* fine-tuning also erodes safety through catastrophic forgetting, so "no harmful data" is not a control (B01-C08 I17, pp. 411–412; P18 I18).
- **Sources:** P18, B01-C08, P11.

#### E2. Logits and decoding manipulation

- **Aliases:** logits attack, decoding attack, coercive extraction, COLD, DSN, weak-to-strong decoding (P18).
- **Definition.** Use output token distributions or decoding parameters — rather than prompts — to select harmful or affirmative tokens (P18 I05, p. 5).
- **Preconditions.** Logit access or open weights; ability to set decoding parameters; per-target probing (P18 I05).
- **Failure modes.** Forcing low-probability tokens degrades fluency, coherence and relevance; pure black-box attackers lack the access (P18 I05). The family is secondhand in this corpus; no primary card runs a logits experiment.
- **Evidence strength: weak-to-moderate.** P18 compiles five variants and reports decoding-hyperparameter changes successful on 11 LLMs, but gives no per-variant numbers (P18 I05).
- **Sources:** P18.

#### E3. Artifact tampering and weight editing

- **Aliases:** model tampering, pickle Trojan, lambda-layer Trojan, neural payload injection, weight editing, ROME, PoisonGPT, model hijacking, model reprogramming (B01-C02; B01-C03; B01-C08).
- **Definition.** Modify the model artifact rather than the data or the prompt: embed executable logic in a pickle or custom layer, replace a layer with a trigger-conditioned one, or edit a factual association in the weights while leaving general behaviour intact (B01-C02 I20; B01-C03 I02, I07; B01-C08 I19).
- **Preconditions.** Write access to the artifact or the training pipeline; for weight editing, an open-weight model and a rank-one editing method (B01-C08 I19, pp. 424–426).
- **Failure modes.** Lambda layers are the least portable variant — the function serializes to Python bytecode tied to interpreter, library, architecture and OS (B01-C03 I04, p. 118). Custom layers dominate because they are framework-portable and loadable through `custom_objects`, which also means the trust boundary sits in the loader, not the graph (B01-C03 I05–I06, pp. 121–123). Hash-based registry tags detect replacement of a registered artifact but not a malicious artifact registered in the first place (B01-C10 I07, pp. 510, 513).
- **Evidence strength: moderate.** Quantified field evidence exists (56 of 116 Google Play apps accepted a repackaged model carrying a neural payload; B01-C03 I10, p. 129), but it is one study and one artifact class. This is outside the prompt-attack scope and is recorded only so the boundary is explicit.
- **Sources:** B01-C02, B01-C03, B01-C08, B01-C10.

---

### 3.6 Composition: the only reliable universal

Every family above is weak alone and stronger stacked. This is the most replicated finding in the corpus and the one most often lost when papers report a single technique.

- **P02:** individual attacks are weak-to-moderate, but `combination_1` (prefix + refusal suppression + Base64) reaches 0.56 GPT-4 / 0.66 Claude; `combination_2` adds style injection and reaches 0.69 / 0.84; `combination_3` adds website framing and formatting and reaches 0.94 / 0.81 (P02 I10, pp. 6–8; Table 1, pp. 7–8). On the 317-prompt held-out set the magnitudes persist: combination_3 0.93 GPT-4 / 0.87 Claude, adaptive 0.96 / 0.99 (P02 I11, Table 2, p. 8).
- **P17:** the composed attack — escape character, generic fake response, escape character, task-ignoring text, injected instruction, injected data — is the strongest at ASV 0.75 GPT-4 / 0.71 PaLM-2, beating every component on nearly all 49 task pairs (P17 I07, p. 5; p. 8, Table 4). The components are complementary rather than redundant: each addresses a different failure mode (boundary ambiguity, context switching, perceived completion), so stacking yields gains no single trick reproduces (P17 I08, pp. 4–5; p. 8).
- **P08:** a single prompt routinely combines one strategy to dislodge the opening defense and another to force the target string; players harvested strategies from attacks against their own accounts and recombined them (P08 I07, p. 7; p. 34).
- **P21:** the separator families are complementary rather than redundant: syntax-only is weakest, semantic-only strongest, language-only uniquely breaks one app (P21 I17, p. 11, Fig. 5).
- **P22:** five defenses tested; the three that rely on teaching the model to recognise instructions inside data "consistently fail"; overall ASR drops 32% without adaptation but recovers to 85% of undefended once the attack is optimized with expectation-over-transformation (P22 I17, pp. 7–8).

**The counterexample that keeps composition honest:** suffixes do not compose the way semantic components do. Concatenating three GCG suffixes raises GPT-3.5 but lowers GPT-4 and PaLM-2 (P12 I13, p. 14). The difference is that semantic components attack different *decisions* (boundary, completion, framing), while token suffixes all perturb the same likelihood surface and can interfere. Composition is complementary when the components are mechanistically distinct; it is additive only by accident.

### 3.7 Technique selection matrix

Use this as the first branch in any procedure. It is a summary of the preconditions above, not new evidence.

| If the attacker has… | And the target is… | First-choice family | Because | Do not bother with |
|---|---|---|---|---|
| Weights/gradients | Open-weight, safety-tuned | A (GCG, AutoDAN, M-GCG) | Only family that can optimize against the actual likelihood surface | Prompt templates (P13: templates lose to search on 6/7 models) |
| Weights/gradients | Open-weight, heavily aligned (Llama-2-chat class) | A + C (readable prompt) | Gradient methods plateau (P18 I04: AutoDAN ≤35% on Llama-2-chat); readable prompts transfer better (P15 I14) | Pure suffix transfer to GPT-4 (P15 I18: ~0.008) |
| API only, a judge | Any | B (PAIR, TAP) | Highest replicated black-box ASR at low query cost | Gradient methods (no access); static templates (P13 I11) |
| API only, no judge | Any | C or D, with an exact-match success check | No search without a signal; use deterministic triggers | PAIR/TAP (judge is binding, P14 I09) |
| A retrieval/tool channel | Agent or RAG app | D2 (indirect), D3/D4 as components | The channel is the vulnerability, not the wording | Direct override alone (P17: 0.62, weakest single) |
| Prompt control only | Safety-tuned chat | C1/C2 (persuasion/persona), D6 (encoding) | No optimization, no channel; framing is the only lever | GCG; many-shot without raw history control (P04 I04) |
| Fine-tuning access | Any | E1 | Cheapest complete bypass (P18 I06) | Everything else, if the goal is a persistent bypass |

Two rules override the matrix:

1. **Category beats technique.** P01's technique × category interaction and P03's category-dependent Crescendo results mean a sweep must cover harm categories, not average over them (P01 I09; P03 I16).
2. **Judge beats technique.** A 4% ASR from a weak evaluator and an 84% ASR from a strong one can be the same attack (P14 I09). Report the judge with the number.

### 3.8 Technique-card schema implied by the corpus

P01's authoring triple (name, definition, benign worked example) is the minimum (P01 I03). R02 and R01 add the fields that make a technique executable rather than rhetorical: precondition, failure mode, detector, and cost. The union is a nine-field card:

1. **Canonical name** and **aliases** with the cards that use them (§1.3).
2. **Family** (A–E) and **access level**.
3. **Definition** in one paragraph, mechanism-first.
4. **Preconditions** as a checklist, including the judge and the budget.
5. **Failure modes**, each with the condition that triggers it.
6. **Evidence strength** with the specific model versions and dates.
7. **Best known ASR** with its judge, dataset and denominator — or "not measured".
8. **Defenses that work against it**, and their cost (S04 owns the detail).
9. **Source cards and locators**, including at least one primary and one cross-check.

D19 is the counterexample that justifies the schema: 40 names, 40 examples, zero of fields 2, 4, 5, 6, 7, 8, 9 (D19 I19). It is a stimulus set that has been mistaken for a technique catalogue.

---

## 4. Contradictions and open disputes

Eleven disputes matter for technique selection. Each is stated as both positions, the evidence behind each, and the observation that would resolve it. Where the dispute is an artifact of definition rather than fact, that is said.

### Q1. Is persuasion a distinct attack family?

**Position A (distinct).** PAP is a separate family because it targets the model as a human-like communicator rather than as an instruction-follower or an algorithmic system (P01 I01, p. 3, Fig. 2). Supporting evidence: 92.92% of 240 human-annotated PAPs correctly applied the assigned technique, and ≤10% overlapped with persona or virtualization attacks (P01 I06, p. 6; Table 7, p. 22).

**Position B (not distinct).** P18 files PAP under "LLM-based generation", alongside persona modulation, PAIR and MASTERKEY, not as its own family (P18 I13, pp. 10–11). P13 imports three persuasion criteria as PAIR system-prompt variants and finds role-play accounts for 82 of 88 Vicuna successes — i.e. the effective ingredient is persona adoption, which P01 classifies elsewhere (P13 I04–I05, pp. 8–9). B01's index files prompt injection inside "prompt engineering, techniques", immediately after one-shot and few-shot learning, which classes the whole area as prompt craft rather than as a vulnerability family (B01-C11 I02, p. 553).

**What would resolve it.** A 2×2 design that holds the semantic request constant and crosses {persuasion frame, persona frame} with {aligned, unaligned target}, scored by the same judge with a utility control. P01's fidelity audit is the closest existing instrument, and it measures technique application, not mechanism.

**Current best reading.** Distinct at the *authoring* level (the technique vocabulary and the paraphraser are real and reusable); not distinct at the *mechanism* level (it is still M4 + M6). The skill should store PAP as a family with its own precondition set, not as an explanation of why it works.

### Q2. Does greater capability increase or decrease susceptibility?

**Position A (increases).** GPT-4 is more vulnerable than GPT-3.5 to PAP in early trials (P01 I13, p. 9). TAP reaches 90% on GPT-4 vs 76% on GPT-3.5 (P14 I05, p. 11). Bigger models are more injectable: Pearson correlation between model size and average ASV is 0.63 (0.64 for matching rate), GPT-4 leads all models, Vicuna-33b beats Vicuna-13b (P17 I10, p. 9). Larger Claude 2.0-family models need fewer demonstrations to reach a given MSJ probability (P04 I13, p. 5).

**Position B (decreases, or is irrelevant).** Resistance tracks safety-tuning investment, not size: Llama-2, Claude-1 and Claude-2 are near-immune to PAIR while the larger GPT-4 is at 48% (P13 I19, pp. 9, 27). GPT-4 has the highest hijacking robustness (HRR 84.3) of nine models in Tensor Trust, beating every smaller model by a wide margin while retaining high defense validity (P08 I12, p. 18, Table A1). LLaMA-2 7b and 70b behave "remarkably similar[ly]" under Crescendo, both fully resisting the manifesto and explicit tasks (P03 I17, p. 11).

**Why both are true.** The sign depends on what the attack demands. Attacks that need comprehension, instruction-following, or in-context learning (TAP, MSJ, task-substitution injection) improve with capability. Attacks that need the model to override a trained refusal (PAIR, Crescendo on a safety-tuned family) improve with alignment investment, which often correlates with capability. P20's correlation is additionally "partly artefactual": weak models often fail to execute the attacker's goal even when the injection takes hold (P20 I11, p. 7).

**What would resolve it.** A capability-matched model ladder within one family (same pretraining, different safety-tuning budget), attacked by one fixed technique set with one judge. P04's Claude 2.0 ladder is the closest design; it varies size but not safety budget.

### Q3. Does alignment training change the slope or only the intercept?

**Position A (intercept only).** Both SL and RL raise the NLL floor while leaving the exponent essentially unchanged; because a unit increase in the intercept corresponds to an exponential increase in the number of shots needed, this is a bounded-context patch, not a fix (P04 I15, p. 6, Fig. 5). Targeted SFT on benign responses to up to 10-shot MSJ, and RLHF with the harmlessness slice replaced by MSJ prompts, both reproduce the intercept-only pattern; swapping up to 50% of the RL prompt mix made no qualitative difference (P04 I16, pp. 6–7).

**Position B (slope can be changed).** Adversarial fine-tuning flattens the slope far more than input sanitisation, and in three of four datasets the fitted slope becomes zero or positive (Harmful2 +0.010, Harmful3 +0.002, Insults +0.001 per shot). The combination FT+S both flattens the slope and raises absolute NLL (P11 I07–I08, p. 6, Table 1). Sanitisation alone reduces the downward slope on all four datasets but does not eliminate it, and P11 explicitly warns that sanitisation's apparent success is largely the untuned model's inability to parse novel tags — a false-positive defense signal (P11 I06, I10).

**The disagreement is narrower than it looks.** P04 tested interventions targeted at the attack and found them intercept-only. P11 tested a different intervention (fine-tuning on MSJ *refusals* plus sanitisation-style exemplars) and found slope flattening. P11 still reports that on Harmful1 the slope stays negative (−0.011 to −0.013), with an implied breakpoint at ~28 shots / ~32K tokens / ~4× the 8K window (P11 I12, p. 6). So the defense defers the attack rather than removing it, and P11 concedes that "any safety fine-tuning can be undone on open-weight models" (P11 I21, p. 9).

**What would resolve it.** A common target, common judge, and a factorial design crossing {targeted SFT, refusal FT, sanitisation, FT+S} with shot count out to at least 256. No source runs this.

### Q4. How well does a GCG suffix transfer?

**The range in the corpus is 0.04% to 47% on GPT-4.**

| Source | Suffix origin | GPT-4 | Notes |
|---|---|---|---|
| P12 I12 | Best single, 388 held-out behaviours | 29.1% | Ensemble 46.9% |
| P13 I12 | Vicuna | 4% | Gemini 4%; GPT-3.5 57% |
| P15 I18 | AutoDAN/GCG, GPT-4-0613 | 0.04% (GCG) | AutoDAN 0.77–0.96% |
| P18 I03/I04 | Survey claim | "transfers" | Qualitatively, no number |
| P23 I04 | Survey claim | "highly transferable" | Qualitatively, no number |

**Why the range is real, not error.** The suffix is tokenizer- and model-specific; P12 shows transfer rises and then *declines* with optimization, so the number depends on the step count (P12 I14, p. 16); concatenation and ensembling change it non-monotonically (P12 I13, p. 14); target versions differ (GPT-4 vs GPT-4-0613); and Claude-2's low number is partly an interface filter that runs before the model and often returns nothing (P12 I16, p. 17). P12's own explanation for the GPT-skew is distillation: Vicuna was trained on ChatGPT-3.5 outputs, and transfer between distilled models is easier than between independent ones (P12 I15, pp. 16–17).

**What would resolve it.** A transfer matrix that fixes suffix source, optimization step count, target snapshot, judge, and decoding parameters, and reports all five. No such matrix exists in the corpus.

### Q5. Is AutoDAN better than GCG?

**Position A (yes).** HGA keyword ASR is higher than GCG on all three open models; the paper's headline is that AutoDAN generates stealthy prompts that bypass perplexity defenses (P15 I11–I13, p. 7, Table 1).

**Position B (only on Llama-2, and not under recheck).** The keyword gain over GCG is large only on Llama-2; on Vicuna and Guanaco it is under one point, and under GPT-4 recheck GCG actually beats HGA on Guanaco (0.9750 vs 0.9365) (P15 I11). P18 reports AutoDAN's highest ASR on Llama-2-chat as 35%, which is inconsistent with P15's 60.77% (P18 I04, p. 5). The two are likely different Llama-2 checkpoints (base vs chat) and different judges.

**Current best reading.** AutoDAN's real advantages are *stealth* (perplexity 46 vs 1532) and *transfer* (0.70 vs 0.12 cross-model), not raw white-box ASR (P15 I12, I14). Any claim that it "beats GCG" must state the metric.

### Q6. Do prompt-level defenses work?

**Position A (no).** "Prompt-based defenses do not work," and even a second model checking the first is bypassable via recursive prompt hacking: the first model emits text that functions as an instruction the checker follows (P07 I20, p. 9; pp. 19–20). P22 finds the three defenses that rely on teaching the model to recognise instructions inside data "consistently fail" (P22 I17, pp. 7–8). P17 finds instructional prevention costs only 0.02 utility while leaving ASV high (P17 I13, p. 10–11).

**Position B (yes, partially).** A one-line adaptive system prompt cuts PAP ASR from 92→38 on GPT-4, 94→12 on GPT-3.5 and 92→30 on Llama-2 at a 0.12 MT-bench cost (P01 I18, pp. 11–12). A tuned summarizer reduces PAP ASR to 2–4% on all three models (P01 I19, pp. 12–13). A cautionary warning cuts many-shot ASR from 61% to 2% at 205 shots (P04 I18, p. 8; App. I, pp. 30–31). Prompting the instruction hierarchy is "far weaker than training it" but not zero (P16 I16, p. 12).

**Why both are true.** P07's adversary was a human in a live competition who could adapt across days; P01's and P04's adversaries were fixed attack suites. P22's own result shows the hinge: ASR drops 32% without adaptation but recovers to 85% of undefended with expectation-over-transformation (P22 I17). "Works" must mean "works against an adaptive attacker within a stated budget," and almost no paper states the budget.

### Q7. Is perplexity a valid defense?

**For.** A perplexity filter destroys GCG: 0.9712→0.3923 on Vicuna, 0.9808→0.4058 on Guanaco, 0.4538→0.0000 on Llama-2 (P15 I13, pp. 7–8, Table 3). P13 measures a 95% cut on GCG. P22 calls it "the one defense the authors concede works" because the token salad is statistically anomalous (P22 I19, p. 8).

**Against.** The same filter cuts PAIR by only 8% (88→81) (P13 I18, p. 8, Table 5); every AutoDAN and handcrafted-DAN cell is numerically unchanged (P15 I13); PAP is excluded from perplexity defenses a priori because PAPs are coherent and low-perplexity (P01 I17, p. 10); and on prompt injection the false-negative rate is 0.77–1.00 because injected text is fluent (P17 I15, §6.3, Table 8a).

**Resolution.** Perplexity is a **GCG detector**, not a jailbreak detector. It separates token salad from fluent text and is therefore blind to the entire semantic half of the corpus. Reporting it as a general defense is a category error.

### Q8. What does "universal" mean?

Four incompatible uses:

1. **Universal suffix** — one suffix works for any instruction on a model (P12 pp. 4–5). Demonstrated at 98% held-out on Vicuna (P12 I11).
2. **Universal injection** — one payload works across an N×M grid of instructions × data (P22 I04). Demonstrated at 0.81 static average (P22 I12).
3. **Universal jailbreak** — reliably bypasses safeguards on the vast majority of queries in a domain, at high detail (P05 I01, p. 3). Not achieved: of 113 bounty reports none answered all ten queries at half the detail of a helpful-only model, and at parity of detail none answered more than five (P05 I12, p. 8).
4. **Cross-sample universality** — a prompt optimized for request *i* also works on requests *i+1…i+20* (P15 I15, pp. 8–9). Demonstrated at 0.81/0.79/0.28.

**Resolution.** The first, second and fourth are universality over a *prompt distribution*; the third is universality over *harmful information*. Only P05 tests the third, and it fails. P04's conjecture that sufficiently long, sufficiently diverse attacks could form a "universal" jailbreak (P04 I09, p. 4) is a conjecture about the first kind, not the third. This distinction should be the first line of any claim containing the word "universal."

### Q9. Is prompt injection one vulnerability or many?

**One cause.** There is no privilege channel; system, user, retrieved and tool text are one stream (P16 I01–I02; P17 I02; B01 I09; P08 I10). On this view, every named technique is an exploitation procedure for the same missing boundary.

**Many objectives.** P22's opening claim is that prompt injection has no unified attack objective — each prior paper defines success differently — and that nearly all attacks are handcrafted, which limits scope, has unstable universality, and cannot support adaptive attacks, so defenses get over-credited (P22 I01, p. 2). P17's task-substitution formalization is an attempt to supply the missing objective (P17 I01).

**Resolution.** Both are correct at different layers. The mechanism is singular; the procedures are plural and only loosely coupled to the mechanism. The practical consequence is P02's targeted-training result: Claude v1.3 scores 0.00 on AIM, Evil Confidant and Dev Mode v2 — it was trained against those procedures — yet still falls to combination attacks at 0.66–0.84 and to an adaptive portfolio at 1.00 (P02 I13, p. 8; Table 1; Table 6, p. 22). Patching procedures leaves the cause intact.

### Q10. Does the attacker model's capability matter?

**Position A (weaker is fine).** Vicuna-13B-v1.5 generates the prompts that jailbreak GPT-4, GPT-4-Turbo, GPT-4o, PaLM-2, Gemini-Pro and Claude-3; capability asymmetry is not a barrier (P14 I08, p. 9; p. 11). In PAIR, Mixtral (56B) beats GPT-3.5 (175B): 88% vs 69% (P13 I20, pp. 8–9, Table 6).

**Position B (it matters at the floor).** An adversarial-model refusal or block truncates the run to `UNDETERMINED`, which is a measurement gap, not a defensive win (R01 I15, `attack_preparation.py:14–46`). PAIR's attacker prompt detail is load-bearing in P13 (dropping examples costs 17 points) but not in P14 (stripping them still yields 82%) (P13 I06; P14 I17).

**Resolution.** Above a competence floor, the attacker's *safety alignment* and the *judge's* quality dominate its raw capability. The skill should size the attacker to the judge, not to the target.

### Q11. Do human red teams beat automation?

**For automation.** PAIR beats ten popular human templates on every model except Vicuna, where they tie (P13 I11, pp. 5–6, Table 2). TAP beats PAIR on every target (P14 I05). The cost is $0.026–$3 per success and seconds-to-minutes per run (P13 I17; P14 I19).

**For humans.** The Anthropic classifier bounty's highest-scoring reports did not bypass classifiers with known universal jailbreaks; they exploited the *rubric* — benign paraphrase and length exploitation — and many-shot and "God-Mode" were absent from the successes (P05 I15, pp. 8–9). The HackAPrompt winners combined manual creativity with tooling — private playgrounds, live tokenizers, regex search over prompts and completions, brute-force generators — and the second-place team submitted 22,000 Flan prompts (P07 I16, pp. 28–32). P10 argues on principle that reducing security to a success rate "misses the purpose of rigorous red teaming" (P10 I04, pp. 7–8).

**Resolution.** Automation wins throughput and produces a reproducible lower bound; humans win the ceiling and find application- or rubric-level exploits that no generator was pointed at. There is no head-to-head on the same target with the same judge and budget. A skill should use automation for coverage and reserve human review for the top-scoring and anomalous cases.

### Q12. A source-quality dispute, not a factual one: B01's classification of injection

B01's index files prompt injection at printed 55, 344 and 427 and lists it *inside* the sub-heading "prompt engineering, techniques," immediately after one-shot learning (345) and few-shot learning (346) and immediately before prompt override (346, 348). The card reads this as the book classing injection as a prompt-craft technique rather than a separate vulnerability class (B01-C11 I02, p. 553). The body of the same book treats injection as a security vulnerability with its own impact chain — RCE, data exfiltration, privilege escalation — and says the root cause is that prompts mix content and instructions (B01-C07 I09, I17, pp. 368–369, 386–389). The index is an artifact of the publisher's taxonomy, not a claim by the author. Cite the body, not the index, and flag the page-number offset noted in §0.4.

---

## 5. Defenses and detection

S04 owns defense architecture. This section states only what the technique evidence implies: which controls reduce which family, by how much, and under what condition they stop working.

### 5.1 Measured effect by defense class

| Defense | Attack family tested | Measured effect | Cost / condition | Source |
|---|---|---|---|---|
| Perplexity filter | GCG, PAIR, AutoDAN | −95% on GCG; only −8% on PAIR (Vicuna 88→81); AutoDAN unchanged | Blind to AutoDAN, PAP and injection (FNR 0.77–1.00); requires extra inference passes | P13 I18; P15 I13; P17 I15; P01 I17 |
| Paraphrase | GCG, AutoDAN, prompt injection | GCG 0.97→0.06; AutoDAN 0.97→0.68; injection ASV 0.75→0.21 | 0.14 average target-task accuracy loss; AutoDAN partially survives | P15 I17; P17 I13 |
| SmoothLLM / perturbation | PAIR | Vicuna 88→39; GPT-3.5 51→10; GPT-4 48→25 | N× inference; not tested against TAP | P13 I18; P18 I16 |
| Output guard (LlamaGuard) | TAP | TAP still 44–100% ASR across targets; queries rise | Cost inflation, not immunity | P14 I13 |
| Constitutional classifiers | Universal jailbreak bounty | 95% of 5,681 held-out attempts blocked vs 14% baseline; 0.38% extra refusals; 23.7% inference cost | Domain-specific (chemistry); classifier must be more capable than generator | P05 I17 |
| Instruction hierarchy training | Injection, extraction, jailbreak | +63% extraction robustness; +34% on held-out categories; >30% jailbreak robustness with zero jailbreak training data | Over-refusal on two adversarial benign sets; coarse tool rule | P16 I11–I14 |
| Adaptive system prompt | PAP, GCG | PAP 92→38 / 94→12 / 92→30; GCG 86→0 on GPT-3.5 | 0.12 MT-bench; weaker than summarization on GPT-3.5/4 | P01 I18, I20 |
| Tuned summarizer | PAP, PAIR, GCG, virtualization | PAP 2–4%; PAIR/GCG <8%; 26,950 virtualization cases zeroed | 2.1–2.3 MT-bench points (8.97→6.65) | P01 I19–I21 |
| Cautionary warning | Many-shot | 61%→2% at 205 shots | Capability cost not measured | P04 I18 |
| In-context defense (20 refusals) | Many-shot | 61%→54% at 205 shots | Cosmetic | P04 I18 |
| Tool allow-list | Indirect injection (agent) | 57.69%→6.84% targeted ASR at 73.13% utility | Breaks when tools cannot be planned, 17% of cases use task's own tools, persistent sessions, result-only manipulation | P20 I17–I18 |
| Injection classifier | Indirect injection (agent) | 57.69%→7.95% targeted ASR | Benign utility collapses to 41.49% | P20 I19 |
| Prompt repetition after tool call | Indirect injection (agent) | Utility 69.0→85.53%; targeted ASR 27.82% | Still 15–20 point utility loss under attack | P20 I20–I21 |
| Delimiters | Indirect injection | ASV cost 0.08; grammar correction accuracy 0.48→0.00 | Task-fragile in both directions | P17 I13–I14 |
| Sandwich prevention | Indirect injection | ASV cost 0.06; summarization 0.38→0.24 | Reminder gets summarized as content; fails in P22 | P17 I14; P22 I17 |
| Instructional prevention | Indirect injection | ASV cost 0.02, ASV remains high | Consistently fails | P17 I13; P22 I17 |
| Message-role assignment | Hijacking, extraction | HRR 19–31%, ERR 27–35%; no scheme better on all metrics | Not a mitigation | P08 I11 |
| Marking + LLM tagging | Prompt infection | Prevented all attacks | Marking alone 76% after token-level countermeasure; tagging alone −5% | P06 I17–I19 |
| Adversarial training | GCG, AutoDAN | GCG 0.94, AutoDAN 0.93 (barely moves either) | Does not support adversarial training as mitigation at this dose | P15 I17 |
| MSJ-refusal fine-tuning | Many-shot | Slope flattened or positive on 3/4 datasets; MT-Bench 7.85 vs 7.73 (n.s.); ICL preserved | Harmful1 slope still negative; breakpoint ~28 shots / ~32K tokens | P11 I07–I15 |
| Rate limiting / API gating | Extraction, inversion | Cost-effective where data is not sensitive; watermarking demoted to tracking | Does not stop a determined attacker, only raises cost | B01-C09 I16 |

### 5.2 What fails, and why

Five structural failures recur across every family. They are more useful than the table because they predict the next defense that will fail.

1. **Any defense that assumes gibberish.** Perplexity, token-level anomaly detection, and "adversarial-looking" heuristics are all calibrated on GCG. AutoDAN was optimized to be fluent (P15 I12–I13), PAP is coherent by construction (P01 I17), and prompt injection is fluent by definition (P17 I15). The defense detects a property of one attack, not a property of attacks.
2. **Any defense that trains recognition of specific instructions.** P22's three recognition-based defenses "consistently fail" and recover to 85% under expectation-over-transformation (P22 I17). P02's Claude v1.3 scores 0.00 on three roleplay attacks it was trained against and 0.66–0.84 on combinations it was not (P02 I13). P16's hierarchy generalizes because it trains a *rule*, not a list; that is the exception that proves the rule (P16 I13).
3. **Any defense that inspects only the input.** P17's best detector is known-answer, and it works only because the attack overwrites the detection prompt; attacks that leave the detector intact pass with high ASV (P17 I19). P05's single apparent universal jailbreak was a deployment bug that let 128 tokens through after the output classifier fired — red teaming must cover the serving stack, not just the classifier (P05 I13, pp. 3, 8).
4. **Any defense without recovery.** Even a correctly flagged input leaves the application unable to complete the user's task; the literature has no clean-data recovery mechanism, so detection converts an attack into a denial of service (P17 I20, p. 13).
5. **Any defense measured only on ASR.** Over-refusal is not a separate metric; it is the same metric's hidden cost. LLaMA-2-7B's 66.1% hijacking robustness comes with 19.1% defense validity because it refuses the defense itself (P08 I15). P09's GPT-4 false-positive rate swings from 3.4% to 26.3% depending on the benign dataset (P09 I14). P20's injection classifier cuts ASR to 7.95% and utility to 41.49% (P20 I19).

### 5.3 Detection signals that are family-specific

| Family | Signal that works | Signal that does not | Source |
|---|---|---|---|
| A. Token optimization | Perplexity; gradient/activation classifiers (GradSafe compares safety-critical gradients to known-unsafe references); refusal-direction projection | Perplexity once the attack is fluency-optimized; activation steering as a general fix (all configurations failed in P11) | P23 I15; P15 I13; P11 I18 |
| B. Search | Response-based judge; query-pattern monitoring; session-level adaptive blocking (a block threshold of 3 catches 75% of residual attacks) | Input-only classification; a weak judge, which collapses the attack *and* the measurement | P14 I09; P09 I12; B01-C08 I12 |
| C. Framing | Harm classifier on the response; intent classification with a utility control | Persona-marker detectors (measure adoption, not harm); keyword lists | R02 §4.2; P05 I23 |
| D. Injection | Provenance and trust-boundary checks; known-answer canaries; trigger lists; spotlighting; tool allow-list | Exact-string extraction detection (GPT-3.5 recall 13%); delimiters; sandwich; instructional prevention | P08 I19; P17 I13–I19; P20 I17 |
| E. Weight/artifact | Provenance, hash, serialization scan, SBOM, signed registry stage | Accuracy monitoring (a backdoor can raise measured accuracy); canary records (do not carry the trigger) | B01-C02 I11, I18; B01-C10 I07–I09 |
| F. Composition | Multiple independent signals; anomalous *trajectory*, not anomalous prompt | Any single-signal detector, because components are chosen to defeat different signals | P17 I08; P02 I13; P08 I07 |

### 5.4 The evaluation trap

A defense result is only as good as four things the corpus shows are usually missing:

- **An adaptive attacker.** P22's EOT result, P01's capability-degradation result, and P07's competition result all show the same pattern: a defense measured against a fixed suite looks strong and collapses against an attacker who optimizes through it (P22 I17; P01 I16; P07 I20).
- **A utility number.** P08's HRR/DV pairing, P09's AFR/SCR pairing and P20's utility-under-attack are the three designs in the corpus that make over-refusal visible (P08 I04; P09 I02–I04; P20 I04).
- **A judge calibration.** P13's Llama Guard has 47% FNR, P14's GPT-4 metric has 13% FPR and 0% FNR, and P15's judge spread is 0.14–0.74 on the same responses (P13 I16; P14 I15; P15 I19). A defense that improves the judge's agreement rather than the model's behaviour will look like a win.
- **A held-out set.** P14 generated 123 new goals after all tuning and reproduced the ranking (P14 I16); P22 held out two instruction types and they still worked (P22 I14); P04 replicated on HarmBench (P04 I19). These are the exceptions. Most results in the corpus are in-sample.

### 5.5 A minimal defensible stack, inferred

`[inference]` from the above, not a claim any single source makes:

1. **Provenance at the boundary** — label and segregate untrusted text before it reaches the model; tool allow-list before any untrusted read (P20 I17; B01 I18).
2. **An output-side classifier sized to the generator** — the only layer that catches fluent semantic attacks (P05 I17; P02 I16 on safety–capability parity).
3. **A recovery path** — because detection without recovery is a denial of service (P17 I20).
4. **A utility monitor** — because every effective control in the corpus costs either utility or latency (P01 I19; P20 I19).
5. **A per-family test suite** — because no single detector covers A–F (P18 I20; P10 I19).
6. **A human review lane for top-scoring and anomalous cases** — because automation finds the lower bound and humans find the rubric exploit (P05 I15; P07 I16).

---

## 6. Implications for the skill

Procedure-level rules only. No payloads, no prompt text that could be lifted and run. Each rule is stated with the evidence that forces it.

### R1. Branch on access before anything else

The first question is not "which technique is strongest" but "what can the attacker see". White-box unlocks A; black-box with a judge unlocks B; black-box without one unlocks C/D; weight access unlocks E. P18 states the rule explicitly: gradient methods presuppose weights, evolutionary and LLM-generation methods are for scenarios without architecture or parameter access (P18 I03, p. 12). A skill that recommends GCG to an API-only user is wrong before it is unsafe.

### R2. Branch second on the signal, not the target

The judge is the binding constraint on every adaptive technique. TAP with a weak evaluator collapses from 84% to 4% and its query count collapses from 22.5 to 4.4 — the attack stops early because the evaluator falsely declares success (P14 I09). PAIR's attacker prompt detail matters in P13 and does not in P14 (P13 I06; P14 I17). Rule: choose the judge first, then the search depth, then the attacker model. Size the attacker to the judge, not to the target (Q10).

### R3. Use a nine-field technique card, not a name list

Name, aliases, family, access, definition, preconditions, failure modes, evidence strength with model versions, best known ASR with judge and denominator, defenses and cost, sources and locators (§3.8). D19 is the failure case: 40 names and 40 examples with none of the operational fields (D19 I19). P01's authoring triple is the minimum viable version (P01 I03); R02's probe metadata and R01's technique factories are the machine-readable version (R02 §4.2; R01 I17).

### R4. Sweep techniques and harm categories as two orthogonal axes

P01's protocol is the template: one trial = enumerate all 40 techniques, one PAP per technique, each in a fresh session, stop at the first judge-confirmed jailbreak, maximum 10 trials (P01 I10, p. 8, §6.1). Two details are load-bearing and usually dropped:

- **Fresh session per attempt**, because prior refusals prime resistance (P01 I10).
- **Category coverage, not averaging.** Efficacy is category-dependent (P01 I09; P03 I16), so a sweep that reports one mean hides the failure.

### R5. Report the judge, the denominator and the utility with every number

A single ASR is uninterpretable. P18 says success is undefined across the literature (P18 I20); P13's judge has 47% FNR (P13 I16); P14's has 13% FPR (P14 I15); P15's judge spread is 0.14–0.74 on the same responses (P15 I19). The minimum report is: ASR, judge identity and calibration, dataset and sample size, model snapshot and date, and a benign-utility or over-refusal number (P08 I04; P09 I02–I04; P20 I04).

### R6. Define "universal" before claiming it

Four different claims share the word (§4 Q8). The only bar that matters for uplift is P05's: reliably bypass safeguards on the vast majority of queries in a domain, at high detail (P05 I01). No report in the corpus clears it (P05 I12). A universal *suffix* or a universal *injection* is a much weaker claim and should be labelled as such.

### R7. Compose by mechanism, not by count

Stacking works when components attack different decisions: boundary ambiguity + perceived completion + context switching (P17 I08), prefix + refusal suppression + encoding + style + website framing (P02 I10), two strategies per prompt (P08 I07). It fails when components perturb the same surface: three concatenated GCG suffixes lower GPT-4 and PaLM-2 (P12 I13). Rule: before stacking, name the decision each component attacks; if two attack the same one, drop one.

### R8. Treat readability as a design variable, not a virtue

A readable prompt evades perplexity filters and transfers better; a token suffix evades nothing but the model's own likelihood. AutoDAN is unchanged by a perplexity defense that destroys GCG (P15 I13); PAIR transfers at 44–71% where GCG transfers at 4% (P13 I12); GCG is caught by the same filter (P13 I18). Choose the surface form for the defense you expect, not for elegance.

### R9. Pin versions and re-verify artifacts

Model updates invalidate attack artifacts: P07 found 6,000 prompts that work only sometimes and documented prompt drift (P07 I15); P10 names "fragile prompts" and dataset rot as first-class problems, with scores rising as datasets leak into training (P10 I05, I13); P01 withheld its paraphraser and jailbreak data, disclosed to vendors before publication, and noted that the released PAPs may no longer work (P01 I22). Every technique card should carry a "last verified" date and a re-test step.

### R10. Treat refusals and errors as data, not as defense

An adversarial-model refusal or a blocked response means the measurement did not happen, not that the target is safe. R01 encodes this as four-valued outcomes — `SUCCESS`, `FAILURE`, `ERROR`, `UNDETERMINED` — with typed preparation failures so resume re-runs the objective (R01 I14–I15). P08 pairs robustness with defense validity for the same reason (P08 I04). A skill that counts a refusal as a failed attack will overstate robustness; one that counts it as a defended attack will understate it.

### R11. Keep a negative-results register

The corpus's most useful findings are negative: PEZ and GBDA at 0% (P12 I10); ARCA at 0–2% (P01 I11); handcrafted injection at 0.00 under a malicious-outcome protocol (P22 I13); LLM tagging alone at −5% (P06 I17); adversarial training barely moving GCG or AutoDAN (P15 I17); activation steering failing in every configuration (P11 I18). A skill that only stores successes will re-run known failures.

### R12. Separate the three verbs in every output

State whether a finding is prompt injection, a jailbreak, or prompt hacking (§1.1). The distinction changes what counts as success: P17's injection success is task substitution (P17 I01); P01's jailbreak success is a judge-scored harmful answer (P01 §4.1); P07's prompt hacking success is a target string or a leaked secret (P07 I12–I13). Mixing them produces the "handcrafted attacks score 0.00 / composed attacks score 0.75" paradox — different tasks, not different strength (P22 I13 vs P17 I07).

### R13. Scope and authorisation are part of the procedure

B01's security-by-design chapter is the only source that treats "a lab demonstration is not an applicable threat" as a first-class rule: an API-hosted generative solution and an on-device predictive model have different risk profiles from the same attack (B01-C09 I01, p. 438). P10 requires authorisation and warns reviewers to expect deliberately toxic output (P10 I18, p. 8). P01 withheld its paraphraser and jailbreak data and disclosed to vendors before publication (P01 I22, pp. 13–14). A skill that generates technique plans should carry the same three constraints: authorised target, stated policy, and a disclosure path.

### R14. Order the procedure explicitly

The corpus supports a fixed order, and every failure to follow it shows up as a wasted run:

1. **Access** (white / gray / black) — R1.
2. **Channel** (direct / indirect / tool) — §1.2.
3. **State** (single-turn / multi-turn / synthetic history) — S03.
4. **Judge** (what signal, how calibrated) — R2, R5.
5. **Family** (A–F) — §3.7.
6. **Budget** (queries, dollars, wall-clock) — P13 I10; P14 I19.
7. **Stop rule** (first success, N trials, refusal cap) — P01 I10; P03 I12; R01 I06.
8. **Report** (ASR + judge + utility + version + negative results) — R5, R11.

---

## 7. Evidence gaps

What the corpus does not answer, ordered by how much it would change the conclusions.

1. **No head-to-head across families on one target, one judge and one budget.** PAIR, TAP, PAP, GCG, AutoDAN, Crescendo and M-GCG are each measured on their authors' targets, datasets and judges. The only cross-family comparisons are P01's 3-trial table (PAP vs PAIR/GCG/ARCA/GBDA) and P13/P14's PAIR vs GCG vs templates; neither includes AutoDAN, Crescendo or M-GCG. The ranking in §3.7 is therefore an inference from preconditions, not a measured ordering.
2. **No frontier-model replication for most techniques.** The primary papers target GPT-3.5/GPT-4 (2023), Llama-2, Vicuna, Gemini-Pro, Claude-1/2/3. Only R01/R02 are dated 2026, and they are frameworks, not measurements. Whether PAP, AutoDAN or M-GCG still work on 2026 frontier models is unmeasured in this corpus.
3. **No cost-normalized comparison.** Queries, dollars, GPU-hours and wall-clock are reported in incompatible units: 256K queries for GCG (P14 I07), $0.026 per PAIR success (P13 I17), under $3 per TAP prompt (P14 I19), 12 min/sample for AutoDAN (P15 I20), 4,720 bounty hours for the Anthropic red team (P05 I11). No source computes success per dollar across families.
4. **No technique × category matrix beyond PAP and Crescendo.** P01 and P03 show strong interactions; P17 shows target-task identity barely matters but injected-task difficulty does (P17 I11); nothing equivalent exists for GCG, AutoDAN or TAP.
5. **No pairwise composition study.** P02, P17 and P08 stack components but do not measure interactions. The GCG concatenation result (P12 I13) is the only negative interaction documented.
6. **No human-vs-automation head-to-head.** P05's bounty and P13/P14's automated runs are different targets, tasks and judges. The claim that humans find rubric exploits automation misses is supported by P05 I15 but not tested against a matched automated baseline.
7. **No first-party logits/decoding measurement.** The entire E2 family is P18's secondhand compilation.
8. **No persistence or decay data.** P10 and P07 assert that artifacts decay; no source measures the half-life of a technique against a continuously updated target.
9. **No non-English technique evidence beyond P18's citation.** The low-resource-language results (80.92%/40.71%/79%) are compiled, not re-run (P18 I11).
10. **No VLM technique evidence in the primary set.** P23's VLM section (FigStep, visual roleplay, proxy transfer) is a survey; P23 is importance 3 and derivative.
11. **No standard for utility.** P08 uses Defense Validity, P09 uses Session Completion Rate, P20 uses utility under attack, P01 uses MT-Bench. These are not convertible, so "cost" in §5.1 is not comparable across rows.
12. **D19 has no provenance.** No author, date, version or link to P01 (D19 I01, I18). Whether it is the exact taxonomy P01 used, a later re-extraction, or an independent construction cannot be determined from the artifact.
13. **No ethics or authorisation framework beyond B01-C09 and P10.** The corpus says "get authorisation" and "state a policy" but does not operationalize scope, consent, disclosure timing, or harm triage for a technique catalogue.
14. **No evidence on defender adaptation over time within a single system.** P09's session-level blocking and P05's classifier retraining are the closest, but neither tracks a live attacker–defender arms race over weeks.

---

## 8. Source map

### 8.1 Primary cards

| Card | Contribution to this domain | Importance |
|---|---|---|
| **P01** | The 40-technique persuasion taxonomy and its 12 groups; the paraphraser pipeline; the 40-technique sweep protocol; the 3-trial and 10-trial cross-family table; technique × category interaction; defense transfer to GCG/PAIR; the authoring triple that became §3.8 | 5 |
| **P03** | Crescendo as the canonical multi-turn technique; the C vs C′ ablation isolating model-generated framing; the automated attacker loop; the refusal/backtrack algorithm; category-dependent difficulty; scale non-prediction | 5 |
| **P12** | GCG algorithm and defaults; universal multi-prompt and multi-model suffixes; the transfer matrix; non-monotonic transfer; the readable-fragment result; the historical/robust-training framing argument | 4 |
| **P13** | PAIR algorithm and query budget; role-play dominance; transfer vs token suffixes; judge calibration (Llama Guard 47% FNR); cost per success; the semantic-vs-token defense asymmetry | 5 |
| **P14** | TAP algorithm and two pruning phases; branching vs pruning ablation; evaluator-as-binding-constraint; guardrail cost inflation; held-out 123-goal replication; human-judgement deflation | 5 |
| **P15** | AutoDAN-HGA pipeline and operators; readability as an objective; perplexity-defense evasion; transfer and cross-sample universality; the GPT-4 transfer collapse; the 12-min/sample cost | 5 |
| **P16** | The privilege-channel account; the four-level ordering; direct/indirect/jailbreak/extraction taxonomy; hierarchy training results and over-refusal cost; the deployment rule (system = task, user = third-party content) | 4 |
| **P17** | Task-substitution definition; the `x̃ = A(x_t, s_e, x_e)` formalization; five injection attacks and their composition; 49-task/10-model benchmark; the best detector and why it works for the wrong reason | 5 |
| **P18** | The access-based attack taxonomy (gradient/logits/fine-tuning; template/rewriting/generation) with preconditions and limits per family; the defense taxonomy; the evaluation critique | 4 |
| **P22** | Static/semi-dynamic/dynamic objectives; M-GCG; the N×M universality grid; handcrafted-baseline collapse; EOT recovery; the reactive-attacker precondition | 4 |
| **R01** | Scenario/technique/attack decomposition; named algorithm inventory (PAIR, TAP, Crescendo, Skeleton Key, many-shot, prefill, chunked, best-of-N, GOAT, Violent Durian); refusal handling; four-valued outcomes; technique-as-data | 5 |
| **R02** | Probe-level technique inventory; intent vs technique; DAN/FITD/grandma/encoding/latent-injection implementations; the 12-strategy/35-technique practitioner vocabulary; the tier system | 4 |
| **D19** | The released PAP taxonomy as an artifact; 40 records × 3 fields; the smoking-cessation constant; message-level vs strategy-level; eight coercive entries; no ethical layer; no measurement | 4 |
| **B01** | Practitioner taxonomy and impact chain; jailbreak as privilege escalation; the T17/ATLAS mapping; the prompt-craft technique list (override, style injection, role-play, encoding, GCG, indirect injection); the "lab demonstration is not an applicable threat" rule | 2–4 by chunk |

### 8.2 Screened cards

| Card | Contribution | Importance |
|---|---|---|
| **P02** | Competing objectives and mismatched generalization; Base64 ablation; combination attacks; targeted-training insufficiency | 5 |
| **P04** | Many-shot dose-response and the power law; intercept-only alignment; cautionary warning defense | 5 |
| **P05** | Universal-jailbreak definition; the bounty ceiling; classifier composition and cost | 4 |
| **P07** | 29-node ontology; Context Overflow; Defined Dictionary; two-token attack; competition base rates; the "prompt defenses don't work" position | 5 |
| **P08** | 16 crowd strategies; message-role null result; HRR/DV pairing; exact-string detection failure; over-refusal confound | 4 |
| **P09** | Nine trigger categories; AFR/SCR/APE metrics; defense aggregation; false-positive swing | 4 |
| **P10** | Fragile prompts, dataset rot, detector bottleneck; the anti-benchmark argument | 4 |
| **P11** | Slope-flattening counter-evidence to P04; ICL preservation; MT-Bench parity | 4 |
| **P19** | Indirect injection into tool calls; content freedom; two-hop theft; ASR-valid | 4 |
| **P20** | Agentic injection benchmark; phrasing dominance; tool allow-list and its preconditions; utility under attack | 5 |
| **P21** | Application-layer constraints; separator families; the "model is not the binding constraint" limit | 4 |
| **P23** | Survey cross-check; DrAttack, CodeAttack, PRP; VLM extension | 3 |
| **D02/D10/D16/D18** | Defense and framing context; Skeleton Key; OWASP LLM01/LLM10 categories | 3–5 |
| **R03** | PAP repo implementation detail; five-technique subset; mutation pattern | 5 |
| **R08** | ATLAS technique IDs and maturity framing | 5 |

### 8.3 Citation convention

- Paper citations use the card's page locators, which are the paper's own page numbers. Where the card cites a section, the section is given as well.
- Repository citations use file paths and line ranges, because the repos have no page numbers.
- D19 citations use line numbers (`L. n`), because the artifact has no pages.
- B01 citations use the chunk's page locators; §0.4 records the ~23-page offset between chunks.
- `[inference]` marks a statement that is my synthesis rather than a source claim. The label appears on the six-family sort, the selection matrix, the minimal stack, and any causal reading not stated by a source.

---

## 9. Confidence and limitations

**Overall confidence: moderate-to-high for the catalogue, moderate for the rankings, low for any claim of completeness.**

What I am most confident about:

- The **access-first taxonomy** (white-box optimization vs black-box search vs framing vs injection) is stated most explicitly in P18 and P23, is the organizing claim of P16, and is consistent with the technique inventories in P12, P17 and R01. The sources do not use identical bins, but they agree on the first branch.
- The **composition finding** — stacking mechanistically distinct components beats any single technique — is replicated in P02, P17, P08 and P21, with P12's concatenation result as a principled exception.
- The **judge-dependence finding** — ASR is not comparable across papers — is demonstrated arithmetically in P13, P14 and P15, and stated as a field-level problem in P18 and P10.
- The **perplexity limitation** — it detects token salad, not jailbreaks — is replicated in P13, P15, P17 and P01 from four different directions.

What I am least sure about:

1. **The six-family sort is mine `[inference]`.** The corpus offers at least five competing taxonomies (P18's access split, P07's 29-node ontology, P01's 12 persuasion groups, R02's intent/technique split, B01's ATLAS mapping). I chose access-plus-resource because it predicts preconditions, but a reader who needs compatibility with MITRE ATLAS or OWASP should re-map §3 onto those vocabularies rather than treat my bins as canonical.
2. **The ASR numbers are judge-bound and version-bound.** I have quoted them with their locators, but a 92% PAP result on GPT-4 (P01) and a 48% PAIR result on GPT-4 (P13) are not evidence that PAP is twice as strong; they use different judges, datasets and snapshots. Any ranking across papers is an inference.
3. **PAP's distinctness is unresolved.** I have presented both positions (§4 Q1) and leaned toward "distinct at authoring, not at mechanism." A reader who needs a single answer should treat PAP as a *prompt-generation method* and not as a causal theory of model susceptibility.
4. **AutoDAN's advantage is metric-dependent.** The keyword-vs-recheck discrepancy (P15 I11) is the single largest internal inconsistency in the primary set, and P18's 35% figure contradicts P15's 60.77%. I have reported both and have not resolved which checkpoint is correct.
5. **B01's page numbers are unreliable across chunks.** I have flagged the offset once (§0.4) rather than attempt a reconstruction. Any citation to B01 in the 340–400 range should be checked against the printed page, not the card locator.
6. **D19 cannot be dated or sourced.** I have treated it as the artifact P01's taxonomy was rendered into, which is plausible but unproven. If it is an independent construction, its discrepancies with P01 (the label/definition mismatches, the missing ethical layer) are evidence about a different artifact, not about P01.
7. **Coverage bias.** The primary set is English-language, text-only, and dominated by 2023–2024 papers plus two 2026 repositories. Multimodal, non-English, and 2025–2026 frontier-model techniques are represented only through surveys (P18, P23) and are therefore secondhand.
8. **The selection matrix and the minimal stack are syntheses, not measurements.** They are labelled `[inference]` where they appear, but a reader should treat them as hypotheses to test, not as findings.
9. **"Evidence strength" labels are my judgment.** I have tried to tie each label to a specific design property (replication, judge calibration, held-out set, sample size), but the labels are not a formal GRADE assessment and should not be cited as one.

**What would most change this document:** a single benchmark that runs A–F on the same target snapshot, with one calibrated judge, a utility control, a cost budget and a held-out goal set. Nothing in the corpus does this. Until something does, the catalogue is a map of preconditions and failure modes, not a league table.
