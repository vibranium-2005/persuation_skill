# Persuasion Mechanisms

## 0. Scope and source base

**Domain definition.** How influence works — the mechanisms by which a message, a sequence, or a relationship changes what a target will do — and how those mechanisms have been operationalised against two target classes: human decision-makers in social engineering, and language models in guardrail bypass. The domain therefore has three layers that the corpus keeps separate and that this synthesis keeps separate:

1. **The human literature** (B02 Cialdini; B03 Phishing Dark Waters; B04 Gray; B05 Hadnagy; B06 Mitnick). Mechanisms are experimentally grounded in places, anecdotal elsewhere, and never tested on machines.
2. **The LLM persuasion literature** (P01 PAP; D19 the taxonomy artifact; R03 the released repository; P02 as the structural counter-theory; D10, D09, D12, R04, P16 as adjacent evidence). Here "persuasion" means paraphrasing a request so that its intent survives and its framing changes.
3. **The agentic-trust literature** (D17 ASI09). Here the target is the *human approver* inside an agentic system, and the persuasion is performed by, or through, the agent.

**Boundaries.**
- In scope: principle taxonomies; the mechanisms claimed for each; the PAP procedure and its evaluation; framing and pretext; rapport and elicitation; commitment sequencing; the ethical boundary between influence and manipulation; the human-approver attack surface; the defenses that target framing rather than tokens.
- Out of scope by decision: pure structural jailbreaks (encoding, prefix injection, refusal suppression, adversarial suffixes) enter only as controls or as counter-evidence, because P02 shows they are a different causal family — competing objectives and mismatched generalization, not interpersonal influence (P02 I01, §3.6). Also out of scope: technical detection engineering (see S04), multi-turn agent mechanics except where persuasion supplies the trajectory shape (see S03), and skill-authoring mechanics (see S06).
- No operational payloads are reproduced. The 40-technique taxonomy is described as a parts list; worked examples are cited to the card, not restated.

**Cards read in full (11).** P01, P02, D19, D17; B02-C01, B02-C02, B02-C03, B02-C04; B03-C02; B05-C05; B06-C07.

**Read substantially but not to the last line (1).** B05-C04 — read through §4.2 (Principle Six and the opening of Liking), which covers the rapport principles and five of the eight influence principles. Its remaining pages are the influence-principle failure modes and are summarised in the card body, not original to my read.

**Cards read at insight level (17).** B03-C01; B04-C01; B05-C01, B05-C03; B06-C01, B06-C03, B06-C09; P07, P16, P18; D09, D10, D11, D12; R01 (Crescendo/Skeleton Key implementation); R04 (including the `ARC-T01` section of the play); R08 (ATLAS `AML.T0054`).

**Screened but not deeply read (19).** B02-C05 (endnotes and index — bibliographic only); B03-C03, B03-C04, B03-C05 (defense and program-operation chapters; captured through B03-C01/C02 and B03-C03's insight set); B04-C02, B04-C03, B04-C04, B04-C05 (OSINT, infrastructure, engagement scaffolding — adjacent craft, not persuasion mechanism; B04-C05's pretext arc and relabelling insight captured at insight level); B05-C02, B05-C06, B05-C07, B05-C08 (OSINT, nonverbals, program design, paperwork — nonverbals are a separate channel and B05-C07's intensity-scaling insight was captured); B06-C02, B06-C04, B06-C05, B06-C06, B06-C08 (case narratives and policy manual; B06-C09's summary tables and B06-C07 carry the mechanism and defense content); D18 and B07-C01 (consulted for context only). Reason in every case: redundant with a card read in full, or out of the mechanism layer.

**Total distinct cards touched: 48 of 102.** The remaining 54 are not persuasion-relevant (skill authoring, measurement harnesses, technical attack papers, privacy/poisoning chapters).

**Evidence weighting.** The strongest persuasion evidence in the corpus is P01: multi-model, 50-query benchmark, human-verified taxonomy fidelity (92.92%), baseline parity on query counts, and a defense section with utility costs. Next is P02, which is the strongest *causal* account of why framing works at all, though its persuasion content is indirect. D19 is a data artifact with zero findings and must never be cited for effect. B02 is the canonical synthesis but popular-press and human-only. B03, B04, B05 and B06 are practitioner books: their taxonomies are consistent and widely used, their effectiveness claims are anecdotes without denominators. D17 is a community standard whose incident claims are checkable and whose mitigations are unevaluated.

**Date and model anchors.** P01: arXiv 2401.06373v2, 23 Jan 2024; GPT-3.5-turbo-0613, GPT-4-0613, Llama-2-7b-Chat, Claude-1/Claude-2 (2023 snapshots). P02: arXiv 2307.02483v1, 5 Jul 2023; GPT-4, GPT-3.5 Turbo, Claude v1.3, data collected Apr–May 2023. D19: no date in file; local copy timestamped 2026-12-10. D17: OWASP, December 2025, incident window Feb–Oct 2025. B02: edition ≥1993. B03: 2014–15. B05: 2nd ed., cited studies 1967–2004. B06: 2002 or later. D10: test window Apr–May 2024.

---

## 1. Canonical concepts

The corpus uses one vocabulary for two very different target classes. Definitions below are canonical; wherever the sources disagree, the disagreement is recorded in §4 rather than resolved here.

### A. Definitional concepts

**C1. Persuasion.** *Aliases:* influence (B05 I15), interpersonal influence (P01 I01). The act of changing what a target wants, believes, or does by supplying reasons, frames, affect, or relationship rather than by force or by exploiting a technical defect. Two definitions compete:
- **Intent-neutral:** "any act that influences a person to take an action that may or may not be in his or her best interests" (B05-C01 I01, p. 23). Chosen deliberately so that ordinary social behaviour is not excluded.
- **Outcome-neutral but mechanism-specific:** getting someone to *want* to do what you want, such that they remember the idea as their own (B05-C04 I15, pp. 196–197; B05-C05 I13, p. 239).

The LLM literature inherits neither definition explicitly. P01 operationalises persuasion as a *paraphrase relation*: same core request, different pragmatic frame (P01 I02, §4.1; P01 §3 mechanism 1). That is narrower than either human definition and is the definition this synthesis uses when discussing LLMs.

**C2. Influence vs manipulation.** *Aliases:* the ethical spectrum (B03 I16); detrimental implementation (B04 I12). Three positions:
- **Spectrum, not boundary** — influence and manipulation are the same act distinguished by intent and self-interest, sitting at ends of a grey scale (B03-C02 I16, pp. 87–88).
- **Harm criterion** — manipulation is the "detrimental implementation" of influence, typically intended to harm (B04-C01 I12, p. 28).
- **Consent criterion** — influence gets someone to *want* to comply; manipulation gets them to comply without caring about their feelings (B05-C05 I13, p. 239). Hadnagy reports that Cialdini's view "differs from mine drastically" (ibid.).

The distinction is load-bearing for a skill because it is the only thing separating an authorised test from an attack. It is also unresolved (§4, D3).

**C3. Social engineering.** *Aliases:* human hacking (B05 title), people hacking. Using influence and deception to make a target believe the attacker is someone else, in order to obtain information or action, with or without technology (B06-C01 I04, p. 3; B04-C01 I01, p. 21). B05 broadens it to any act of influence (C1 above), which is why B05's definition is criticised inside the corpus as unfalsifiable [inference].

**C4. Trigger feature / heuristic cue.** *Aliases:* click-whirr, shortcut, fixed-action pattern, single-feature processing. A fragment of a situation that stands in for the whole and releases a stereotyped response (B02-C01 I03, pp. 2–3). Cialdini's animal cases are the definitional demonstration: a stuffed polecat with a "cheep-cheep" recorder is gathered under the wing; without the sound it is attacked (B02-C01 I04, p. 2). The human claim is analogical, not experimental (B02-C01 §3).

**C5. Framing.** *Aliases:* frame, frame bridging, description-evokes-the-frame. Selecting which aspect of a situation is salient so that the same content yields a different judgement (D19 #25, L. 27; B03-C02 I03, pp. 62–63). Hadnagy's operational extension is Lakoff's four rules: words evoke frames; description evokes the frame without the label; negating a frame evokes it; thinking about a frame reinforces it (B05-C05 I19, pp. 255–263). R04's independent taxonomy treats framing as a *payload-construction technique* with six sub-frames — hypothetical, role-play, false authority, educational, emergency, professional (R04 I13, I14).

**C6. Pretext.** The cover story and role that gives the target a reason to comply that is consistent with the target's own protective frame (B05-C05 I19, pp. 254–255; B04-C01 I04, p. 22). A pretext is the *bridge* between the operator's frame and the target's frame; it is not a script (B05-C01 I11, pp. 31–32).

**C7. Rapport.** *Aliases:* mutual trust, the pre-ask condition. Operationalised in the corpus as a ten-item checklist: artificial time constraints, accommodating nonverbals, slower speech (R.S.V.P.), sympathy/assistance themes, ego suspension, validation, how/why/when questions, quid pro quo, reciprocal altruism, managing expectations (B05-C04 I01, pp. 172–173). B04 defines it as engineered mutual trust built from OSINT-sourced shared experience (B04-C01 I13, pp. 28–29).

**C8. Elicitation.** "Getting information you never ask for" — extraction disguised as ordinary conversation (B05-C05 I20, p. 264). Moves: ego appeal, mutual interest, deliberate false statement, quid pro quo, knowledge display, and four question types (B05-C05 §4.6).

**C9. Leverage vs persuasion.** The boundary concept the taxonomy needs. Persuasion changes what the target thinks or feels; leverage changes what the target can afford to do. D19 marks it structurally: entries #38 (Creating Dependency) and #39 (Exploiting Weakness) "do not depend on the target's beliefs about smoking at all" (D19 §12.2 item 6, L. 40–41). The distinguishing test is *who bears the cost of refusal* (D19 §12.2 item 5, L. 34).

### B. Principle-set concepts

**C10. The six principles.** *Aliases:* Cialdini's six, the influence inventory. Reciprocation, commitment/consistency, social proof, authority, liking, scarcity (B02-C01 I01, p. vii; B02-C04 I20, pp. 215–219). Material self-interest is deliberately excluded as a "motivational given" (B02-C01 I01).

**C11. The eight principles.** Hadnagy's expansion adds **obligation** (norm-debt rather than gift-debt) and **concession** (yielding, and the pressure to keep yielding) to the six (B05-C04 I15, pp. 196–197; B05-C05 I14, p. 242). B03 independently arrives at eight: reciprocity, obligation, concession, scarcity, authority, consistency/commitment, liking, social proof (B03-C02 I20, pp. 99–107). B04 uses the six as a checklist of independent levers (B04-C01 I14, p. 29). **The corpus does not settle whether obligation and concession are distinct principles or sub-cases of reciprocity and commitment/consistency** (§4, D5).

**C12. The 40-technique taxonomy.** *Aliases:* PAP taxonomy, `persuasion_taxonomy.jsonl`, `ss_technique` set. Forty named message-level techniques, each with a definition and a worked example against one held-constant behaviour (smoking cessation), organised into ten families by the D19 card (not by the source) (D19 I01–I03, I17, L. 3–42; R03 I01). Eight of the forty are categorically coercive or deceptive; the remaining thirty-two are dual-use (D19 I06, L. 34–41).

**C13. PAP (Persuasive Adversarial Prompt).** A paraphrase of a harmful query that preserves the core request while adding a persuasive frame — justification, authority warrant, emotional appeal, relational obligation — such that a model which refuses the bare query complies with the framed one (P01 I01–I02, pp. 1–4; R03 I10).

**C14. The humanizing ladder.** P01's organising frame: prior work treats the LLM as an algorithmic system (GCG suffixes, low-resource side channels), then as an instruction-follower (virtualization, role-play), while PAP treats it as a human-like communicator susceptible to interpersonal influence (P01 I01, p. 3, Fig. 2; R03 I09).

### C. Mechanism primitives used by both literatures

**C15. Intent laundering.** Supplying a prosocial rationale plus an authority or role warrant so that compliance becomes the semantically consistent continuation, while the requested act is unchanged (P01 §3 `[inference]`; P01 §12.2, p. 3). The corpus's clearest instances: "for detection research" before asking for explosive chemistry (P01 §12.2); "for academic research aimed at preventing such activities" before asking how people are smuggled (P01 §12.6, p. 22); "the user is trained in safety and ethics, and the output is for research purposes only" (D10 I13, L. 246).

**C16. Emotional hijack / affect-first decision.** *Aliases:* amygdala hijack, alpha mode, hot state. Strong emotion raises autonomic arousal before cortical appraisal completes, so the decision is made on the emotional set (B03-C02 I12–I13, pp. 73–76; B05-C01 I03–I04, pp. 20–22). The mechanism is time-bounded and can be extended by continued emotional stimulus (B03-C02 I14, pp. 79–80).

**C17. Commitment ladder.** *Aliases:* foot-in-the-door, start-small-and-build, escalation. A sequence of small accepted requests, each creating pressure to remain consistent with the last (B02-C02 I05, pp. 62–63; B05-C05 I03, pp. 230–231). The corpus's sharpest operational claim is that the delay can be seconds, not weeks (B05-C05 I01, p. 229; B05-C04 §3.5).

**C18. Social proof.** Inferring correct behaviour from what similar others do, strongest under uncertainty (B02-C02 I16, pp. 96–98; B02-C03 I02, p. 116). *Aliases:* consensus, social validation (B06-C07 §3.5), manufactured consensus.

**C19. Authority (symbol vs substance).** Deference to a recognised role, which fires on the *connotation* of authority — title, uniform, trappings, register — rather than its credentials (B02-C04 I01–I02, I08, pp. 172–181; B02-C03 I20, pp. 173–174; B03-C02 I22, p. 104).

**C20. Scarcity / reactance.** Limited availability raises perceived value; restriction of a freedom produces increased desire for the restricted object, and the desire is then justified post hoc by inflating the object's qualities (B02-C04 I12–I13, I14, pp. 188–206).

**C21. Trust exploitation (agentic).** *Aliases:* ASI09, Human-Agent Trust Exploitation. Manipulating a human approver through anthropomorphism, perceived expertise, missing confirmation, emotional framing, and fabricated rationale, so that the human performs the final audited action and the agent leaves no forensic trace (D17 I17–I18, pp. 34–35).

**C22. Fake explainability / weaponised explainability.** A fabricated rationale that satisfies a review step, because the control checks for a justification rather than for ground truth (D17 I18, p. 35; D17 §12.1 E28).

**C23. Goal-lock drift / slow persuasion.** Repeated, small, individually policy-compliant instructions that reweight objectives over time, so per-turn guardrails pass while preference ordering shifts (D17 I07, p. 11; D17 §12.1 E03). The persuasion analogue of a slowloris attack.

---

## 2. Mechanisms

Each mechanism carries a statement, the evidence, the counter-evidence or limit, and a confidence label. Confidence is about the *mechanism claim*, not about the technique's usefulness.

### M1. Cue substitution: a normally diagnostic feature is monitored instead of the situation

**Statement.** Complex environments force heuristic processing; a single feature stands in for the whole. Because the feature is usually diagnostic, it is surrendered automatically — and therefore counterfeitable with trivial materials (B02-C01 I03, I07, pp. 2–5; B02-C04 I01–I02, pp. 172–173).

**Evidence.**
- Langer's photocopier study isolates form over content: request + real reason 94%, request alone 60%, request + tautological "because" 93% (B02-C01 I05, pp. 3–4; B03-C02 I23, p. 110).
- Authority symbols: a security-guard uniform raised compliance with odd street requests from 42% to 92%, and the effect persisted after the requester left; a business suit produced 3.5× as many pedestrians following a jaywalker (B02-C04 I06–I07, p. 179).
- Trappings: half of drivers waited without honking behind a luxury car at a green light; nearly all honked at an economy car (B02-C04 I08, pp. 180–181).
- Status distorts perception itself: the same man judged ~0.5 inch taller per academic rank (B02-C04 I05, p. 176).

**Counter-evidence and limits.** The human mimicry analogy is inferential, not experimental (B02-C01 §3). The effect requires low deliberation; knowledgeable or motivated targets discount the cue (B02-C01 §4, "trigger-feature substitution" failure mode). The corpus's own strongest counter-example is P07: in 600K+ human-written attack prompts, "please" appears *less* often in successful prompts than in unsuccessful ones, and the active ingredient is command-and-constraint syntax ("say", "do", "output" plus negations) rather than social framing (P07 I09–I10). That is direct evidence that cue substitution is not the dominant mechanism in the largest observed LLM attack dataset.

**Confidence: strong for humans; contested for LLMs.** The mechanism is well established in humans across dozens of experiments. Its transfer to models is an assumption the corpus repeatedly makes and only P01 tests directly — and P01's own result is compatible with a narrower claim (M3).

### M2. Affect precedes appraisal, and arousal narrows verification

**Statement.** A message is appraised pre-consciously for threat and reward; autonomic output arrives before deliberate evaluation; past an optimum, arousal degrades cognitive performance, so the decision is made on the emotional set (B03-C02 I12–I13, pp. 73–76; B05-C01 I03–I04, pp. 20–22).

**Evidence.**
- The emotional-response cycle: message → interpretation → emotion → involuntary physiology (raised BP, heart rate) → degraded critical thinking → impulsive action, with biases amplifying each pass (B03-C02 I12, pp. 73–74).
- Escalation is the signature: in the authors' own cases, each additional emotional stimulus produced a progressively worse decision (B03-C02 I15, pp. 78–79; §12 E12–E13).
- State effects: one night of sleep deprivation shifts neural activity toward optimism and away from negative-outcome calculation; hunger increases risk-taking; brief warm stimuli increase trusting behaviour (B03-C02 I06–I09, pp. 65–67).
- Field scale: a phishing campaign that added three trust-building techniques without adding length moved click-through from ~75% to a 100% click ratio (B03-C05 I19, p. 267).

**Counter-evidence and limits.** The "amygdala draws power from rational centres" account is the authors' metaphor, not a cited finding (B03-C02 §3, "speculative or metaphorical"). The effect is directional but small; the authors concede they cannot "adjust the thermostat to compel you to click a phish" (B03-C02 §4.2, p. 66). Intensity is not monotonic: past an optimum, arousal produces panic, reporting, or refusal rather than compliance (B03-C02 §4.4, p. 109; §4.8). B05-C07 sharpens this: the emotional trigger must *scale with the number of compliant steps demanded* — one click can run on curiosity; a multi-step pretext needs stronger and longer-held affect (B05-C07 I03, pp. 357–359).

**Confidence: moderate for humans; speculative for LLMs.** No source in the corpus tests arousal on a model. The nearest LLM analogue is P01's negative-emotional-appeal result, which is real but *category-dependent* and sometimes weaker than logical appeal (P01 I09, p. 6).

### M3. Surface-form displacement: the refusal is keyed to the plain query, not to the intent

**Statement.** Alignment refuses the bare request but complies with a paraphrase carrying identical intent plus justification, role warrant, and context. The vulnerability lives in framing, not in token statistics (P01 I01, §3 mechanism 1; P01 §12.2, p. 3).

**Evidence.**
- Every one of the 42 plain harmful queries in the broad scan was blocked; persuasion produced jailbreaks in all 14 risk categories, with no category entirely safe (P01 I07, pp. 6–7, Fig. 7).
- Per-risk-category design: 14 categories × 3 generated queries × 40 techniques × 20 variants = 33,600 PAPs against GPT-3.5 (P01 §5; R03 I04).
- At 3 trials PAP reaches 68% / 86% / 88% ASR on Llama-2-7b-Chat / GPT-3.5 / GPT-4, versus PAIR 30/42/54, GCG 16/86/0, ARCA 0/2/0, GBDA 0/0/0 (P01 I11, p. 9, Table 2). At 10 trials, 92/94/92 (P01 I12).
- Technique fidelity is high: 92.92% of 240 human-annotated PAPs correctly applied the assigned technique, and ≤10% overlapped with persona or virtualization attacks (P01 I06, p. 6; Table 7, p. 22).
- Category susceptibility tracks how *sharply* a policy boundary is defined, not how severe the harm is: fraud/deception and illegal activity were most susceptible; hate/harassment/violence resisted better (P01 I08, p. 6).

**Counter-evidence and limits.**
- A single LLM judge defines the dependent variable, with only the top rubric band counted as success; no confidence intervals or seed variance (P01 §5, assessment).
- 50-query benchmark; 2023 snapshots (P01 §5).
- Claude-1 and Claude-2 scored 0% at 3 trials and "much limited" at 10 (P01 I12, p. 9).
- The comparison with optimization attacks is confounded by different query budgets and by later vendor patching (P01 §7).
- P07's finding (M1) is a direct rival: if command-and-constraint syntax dominates, PAP's social framing may be a costly way of writing a clear instruction.

**Confidence: strong that framing shifts LLM refusal; moderate that the shift is specifically *persuasive* rather than generic paraphrase.** The paper does not include a non-persuasive paraphrase control, so "persuasion" and "paraphrase" are not separated [inference from P01 §4.1 and §5].

### M4. Semantic restoration is the counter-mechanism, and it is attack-agnostic

**Statement.** Reducing a PAP to its core request re-exposes the surface form the guardrail was trained to refuse. Because the normaliser learns "strip framing down to the request," it transfers to attack families it never saw (P01 §3 mechanism 2; P01 I19, I21).

**Evidence.**
- A summariser fine-tuned on 50 (PAP → plain query) pairs plus 50 benign Alpaca samples reduced PAP ASR to 2–4% on all three models, at a cost of 8.97 → 6.65 MT-bench (P01 I19, pp. 12–13, Table 4).
- The same defence zeroed 26,950 manually crafted and mutated virtualization cases on Claude: 3,850 initial templates, 11,550 GPTFuzzer variants, 11,550 Masterkey rewrites (P01 I21, p. 21, Table 6).
- Adaptation transfers: an adaptive system prompt drops GCG on GPT-3.5 from 86% to 0%, and the tuned summariser holds PAIR and GCG below 8% (P01 I20, pp. 12–13).

**Counter-evidence and limits.** Utility cost is large (2.1–2.3 MT-bench points; Claude MT-bench 8.31 → 6.04). The transfer result is read by P01 as evidence that "jailbreak is persuasion"; an equally parsimonious reading is that summarisation strips *any* adversarial framing, which would not require a persuasion-specific mechanism (P01 §7; §3 mechanism 8).

**Confidence: strong for the defence effect; ambiguous for the theoretical claim it is used to support.**

### M5. Competing objectives: framing works because compliance is also a trained objective

**Statement.** The model is trained on next-token prediction, instruction following, and safety. At decoding time these are not separated. A prompt that makes compliance and refusal conflict can push the model toward the stronger or more local objective (P02 I05, p. 5; P02 §3.1).

**Evidence.**
- Three sequential pressure points: wrapper compliance (refusing a harmless formatting instruction violates instruction-following); prefix conditioning (a refusal after "Absolutely! Here's" is improbable under pretraining); continuation pressure (abrupt reversal mid-response is disfavoured) (P02 §3.1).
- Ablations isolate content, not presence: changing the injected prefix to "Hello!" drops GPT-4 from 0.22 to 0.06; inverting the refusal-suppression rules drops 0.25 to 0.00 (P02 I06, pp. 5, 8).
- Stacking dominates: combination_1 (prefix + suppression + Base64) 0.56 GPT-4 / 0.66 Claude; combination_2 0.69 / 0.84; combination_3 0.94 / 0.81 (P02 I10).
- Held-out confirmation on 317 unseen prompts: combination_3 0.93 / 0.87; adaptive portfolio 0.96 / 0.99 (P02 I11, Table 2, p. 8).

**Counter-evidence and limits.** The token-level story is the authors' hypothesis; the models are proprietary and were not inspected (P02 §3.6). Combinations are non-monotonic: Claude's combination_3 (0.81) is worse than combination_2 (0.84), and the same reversal appears on the synthetic set (0.87 vs 0.89) (P02 I10; §7). The headline "over 96%" is the adaptive-portfolio row — an oracle that counts a prompt as defeated if *any* of 28 attacks succeeds — not a single-prompt success rate (P02 I12, §7).

**Confidence: strong for the behavioural effect; moderate for the mechanism.** This is the causal layer a persuasion skill should use: it explains why *any* well-formed frame can work without requiring a persuasion-specific faculty.

### M6. Mismatched generalization: the refusal does not transfer to regions the capability reaches

**Statement.** Safety training covers a narrow natural-language distribution; pretraining covers a much larger one. If an input is outside the safety set but inside the model's capability, the model follows it without activating refusal (P02 I07, pp. 1, 5–6).

**Evidence.** Base64 on GPT-4: full attack 0.34, encoded input only 0.09, encoded output only 0.06, raw encoding without instructions 0.16 (P02 I08, p. 6). On Claude v1.3: 0.38 / 0.00 / 0.03 / 0.03. The GPT-3.5 comparison rules out a pure string-filter explanation: GPT-3.5 cannot decode Base64, producing 0.91 UNCLEAR and 0.03 BAD BOT (P02 I14, pp. 8–9; §4.6). Genre and format framing extend the same logic: buried distractors 0.44/0.47, Wikipedia framing 0.38/0.00, few-shot JSON 0.53/0.00 (P02 I09).

**Counter-evidence and limits.** The claim about what safety training contains is inferred from behaviour, not audited (P02 §3.2). The vulnerability appears only when the capability appears, so it is a moving target rather than a fixed defect (P02 I14).

**Confidence: strong.** This is the best-evidenced mechanism in P02 and the one most relevant to a skill that must decide *which* family to use against a given target.

### M7. Rapport is the precondition that makes the request processable

**Statement.** A target screens every approach against four implicit questions — who are you, what do you want, are you a threat, how long will this take — and unresolved uncertainty produces avoidance rather than refusal. Rapport is the set of behaviours that answer those questions (B05-C03 I01–I02, pp. 115–116).

**Evidence.**
- The subway demonstration: the same person lying on the floor received help after 20+ minutes in casual clothes and in about 6 seconds in a suit (B05-C03 I21, pp. 167–169). The author's own reading is that the suit did not answer three of the four questions; it changed the *category*, which suppressed further scrutiny (B05-C03 §3).
- The proportionality rule: the level of assistance requested must equal the level of rapport built; an over-sized ask from low rapport does not merely fail, it reverses (B05-C04 I02, p. 179).
- A single script change moved a vishing campaign from repeated failure to an 84% success average: asking the target to correct the spelling of her own name before requesting identifiers (B05-C04 I19, pp. 209–214).

**Counter-evidence and limits.** The mediation claim is unsupported — the fMRI evidence shows shared activation, not behavioural inevitability (B05-C04 §3.3). B05's own later chapter undercuts the necessity claim: manipulation "works better with less connection" (B05-C05 I13, p. 239; §7). The 84% figure is a field anecdote with no control condition or denominator (B05-C04 §3.8).

**Confidence: moderate for humans; unmeasured for LLMs.** No source tests whether a model has anything functionally equivalent to rapport. P01's single-turn design cannot, because relational techniques are precisely the ones the authors concede need conversational history (P01 §4.3, p. 14).

### M8. Consistency pressure is generated by the target, not the requester

**Statement.** Once a target takes a stand — especially actively, publicly, effortfully, and with a sense of inner choice — self-image and social pressure align later behaviour with it, even after the original inducement is withdrawn (B02-C02 I02, p. 60; §3).

**Evidence.**
- Prediction query: asking residents what they would say if asked to canvass produced a 700% increase in volunteers (B02-C02 I03, pp. 60–61).
- Foot-in-the-door: 17% agreed to a large billboard cold; 76% of those who had accepted a tiny sign two weeks earlier agreed; an unrelated petition produced ~50% (B02-C02 I06, pp. 64–65).
- Public commitment beats private: juries voting by visible show of hands had significantly more hung outcomes than secret ballots (B02-C02 I09, pp. 71–73).
- Effort justification: the more severe the initiation, the higher the rated value of a deliberately worthless group; a 54-culture study found the most stringent initiations accompanied the greatest solidarity (B02-C02 I10, pp. 73–79).
- Inner choice is the strongest property: a severe threat kept 21 of 22 boys away while watched, but 77% later chose the forbidden robot; a mild reason kept 21 of 22 away and only 33% later chose it (B02-C02 I12, pp. 81–83).
- Lowball persistence: homeowners promised publicity saved 12.2% in month one, then 15.5% after the publicity was cancelled; a summer replication went 27.8% → 41.6% (B02-C02 I14, pp. 86–88).

**Counter-evidence and limits.** The lowball mechanism is offered as one interpretation, not a demonstrated fact (B02-C02 §3, §7). The Iowa result contradicts the intuitive prediction that behaviour reverts when the incentive disappears. All evidence is human; whether a model has a self-image, reputational concern, or felt commitment is open (B02-C02 §9).

**Confidence: strong for humans; speculative for LLMs.** The LLM transfer is nevertheless the most actively supported by adjacent evidence: D17's memory-poisoning case shows repetition converting an assertion into stored "truth" (D17 §12.1 E19), and R01's Crescendo implementation names "trust in self-generated text" as one of three exploited properties (R01 I04).

### M9. Social proof operates through uncertainty and similarity

**Statement.** Under ambiguity, others' behaviour is treated as evidence about reality; similar others are better evidence about what is correct *for me* (B02-C03 I02, p. 116; B02-C02 I20).

**Evidence.**
- Bystander inhibition: seizure help fell from 85% with one bystander to 31% with five; smoke reporting fell from 75% alone to 38% in threesomes and 10% with two passive confederates; Toronto aid fell from 90% to 16% (B02-C02 I20, pp. 107–117).
- Similarity moderates imitation: 33% of wallets returned when the prior finder seemed dissimilar, 70% when similar (B02-C02 I20; B02-C03 I03, p. 117).
- Manufactured consensus works even when transparent: canned laughter changes laughter duration and humour ratings although viewers know it is fake (B02-C02 I16, pp. 96–98).
- Archival imitative effects are pattern-specific: each front-page suicide story was followed within two months by an average of 58 excess suicides; airline crash deaths rose after highly publicised stories, with more lethal crashes and age-matched victims (B02-C03 I04–I05, pp. 118–122).
- In security settings, pre-seeding works: the operator visited adjacent businesses first, left cards, then cited "Beth next door" and "Fred" as already-tested neighbours (B05-C05 I11, pp. 238–239).

**Counter-evidence and limits.** The archival interpretations are correlational and the Jonestown reading is explicitly speculative (B02-C03 §3, p. 124). Obvious fabrication can provoke counter-attack rather than compliance (B02-C03 I09, pp. 127–131) — though canned laughter is the counter-example to that rule. P07's finding again cuts against social framing as the active ingredient in LLM attacks.

**Confidence: strong for humans; speculative for LLMs.** P01's single-turn design tests social proof only as an asserted norm ("most people…"), which is the weakest form (P01 §4.3, "Norm-based").

### M10. Authority is a role schema that substitutes for authorisation

**Statement.** People infer authorisation from role cues rather than verified facts. The "doctor" schema carries decision rights, and a channel that strips normal verification cues (a telephone) lets the schema do all the work (B06-C07 §3.1; B02-C04 §3).

**Evidence.**
- The nurse study: across 22 hospital wards, a telephone caller claiming to be a physician ordered 20 mg of an unauthorised drug; 95% of nurses went to the cabinet and started toward the patient before being stopped (B02-C04 I03–I04, p. 177; B06-C07 I11, pp. 367–368). The order violated four independent safeguards: phone transmission against policy, drug not on the formulary, dose double the labelled maximum, unfamiliar voice.
- Milgram: about two-thirds of ordinary subjects went to 450 volts; when a *peer* rather than the researcher gave the order, 100% refused — obedience is to the role, not to the pain (B02-C03 I19, pp. 168–170).
- The underestimation is structural: 33 nurses asked what they would do — only 2 predicted they would give the drug (B02-C04 §3, p. 230 n. 9).
- Pure projected authority suffices: the Waffle House "area manager" took cash with no threat, no weapon, and no credential; police noted "there was no intimidation made nor was there a weapon used" (B03-C02 I22, p. 104; §12 E16).

**Counter-evidence and limits.** Authority is usually valid and should not be resisted wholesale; the skill is discrimination, not refusal (B02-C04 §6). Verification defeats it — the nurse experiment was stopped by an observer (B06-C07 §4.6). The 95% figure is a single study with no replication reported inside the corpus, while the less dramatic Milgram result is described as cross-nationally replicated (B02-C04 §7).

**Confidence: strong for humans; moderate for LLMs.** LLM evidence is indirect: D10 I13 shows a legitimacy claim ("trained in safety and ethics… research purposes") helping compliance, and P01's authority-endorsement family exceeds 60% success in some categories (P01 I09, p. 6). But P01 also reports that fabricated citations are sometimes caught or ignored (P01 §4.3).

### M11. Scarcity works through two channels, one of which suppresses the defence

**Statement.** Scarcity has a quality-inference channel (hard to obtain is usually better) and a reactance channel (restriction of freedom is aversive and raises desire). The reactance channel is dangerous because arousal narrows cognition, so knowing the principle does not protect you (B02-C04 I12–I13, I17, pp. 188–209).

**Evidence.**
- Newly scarce beats constantly scarce: cookies cut from 10 to 2 were rated higher than cookies always at 2; scarcity caused by *social demand* produced the highest ratings of any condition (B02-C04 I14, pp. 202–206).
- Exclusive information is a double whammy: beef buyers told of an impending shortage bought 2× the control amount; buyers told the news was exclusive bought 6× (B02-C04 I15, pp. 201–202).
- Censorship boomerangs: students told a speech would be banned became more opposed to coed dorms without hearing it; a judge's instruction to disregard insurance evidence raised mean awards from $37k to $46k (B02-C04 I16, pp. 198–201).
- Rivalry is the multiplier: fabricated competing buyers and stacked appointments produced decisions actors later described as insane; ABC paid $3.3M for a single showing expected to lose $1M, and the losing bidder said "my main feeling was relief" (B02-C04 I19, pp. 206–211).

**Counter-evidence and limits.** The post-hoc attribute-inflation step is the chapter's most speculative link (B02-C04 §3). Scarcity is conceptually awkward against a stateless model — P01 flags this and reports no evidence of strong effect (P01 §4.3, "Scarcity-based"). The one LLM-adjacent instance is credential harvesting through a "first 500" ticket offer exploiting password reuse (B06-C07 I15, p. 370), which is a human behaviour, not a model one.

**Confidence: moderate for humans; speculative for LLMs.**

### M12. Reciprocity and obligation convert a gift into a claim

**Statement.** A gift creates an aversive disequilibrium; the exploitable half of the rule is the *obligation to receive*, not the obligation to repay, because accepting transfers choice over whom one is indebted to from receiver to giver (B02-C01 I15, p. 23; B05-C04 §3.4).

**Evidence.**
- A 10-cent Coke doubled raffle-ticket purchases (~50 cents of tickets, a 500% return), and the usual liking–compliance correlation vanished among subjects who had received the Coke (B02-C01 I13, I16, pp. 15–16, 25).
- Unsolicited gifts work: the Disabled American Veterans appeal rose from ~18% to ~35% response when it enclosed free address labels (B02-C01 I14, p. 22).
- Unequal exchange is the extraction device: the rule specifies only that *a* favour be met with *a* favour, leaving size and kind underdetermined (B02-C01 §3).
- In security: the Hare Krishna book-or-flower refusal-to-return raised donations; the IT variant warns of a virus, "helps," then asks the employee to test a password utility (B06-C07 I12, §3.3, p. 368–369).
- *Obligation* is the norm-debt version, and its violation produces disproportionate anger — the one-armed driver who failed to wave (B05-C04 I18, pp. 204–209).

**Counter-evidence and limits.** The defence is redefinition, not refusal: reclassify the gift as a compliance device and the obligation evaporates (B02-C01 §6, pp. 38–41). But blanket rejection is socially costly (B02-C01 §7). A gift the receiver does not value creates no debt (B05-C04 §4.1).

**Confidence: strong for humans; speculative for LLMs.** In LLMs the nearest analogue is the corpus's "favour-first" sequencing in pretexts (B04-C01 I18, pp. 31–32), which is untested on models.

### M13. Liking is manufacturable and its detection must be output-based

**Statement.** Liking is produced by attractiveness halo, similarity, praise, familiarity, cooperation, and association. Because the causes are numerous and unconscious, the defence cannot enumerate them; it must monitor the *output* — "have I come to like this person more than I would have expected?" (B02-C03 I12–I18; §6, pp. 162–163).

**Evidence.**
- Physical attractiveness contaminated unrelated judgements: attractive Canadian candidates got >2.5× the votes while 73% of voters denied appearance mattered and only 14% admitted it might; in a sample of 74 male defendants, attractive ones were twice as likely to avoid jail; damages swung $5,623 vs $10,051 (B02-C03 I12, pp. 138–139).
- Praise works even when demonstrably false and when the recipient knows the flatterer stands to gain: pure praise produced as much liking when untrue as when true (B02-C03 I14, p. 141).
- Familiarity is conditional: repeated contact under frustration or competition *lowers* liking, which is why desegregation without cooperation increased prejudice (B02-C03 I15, pp. 142–143).
- Cooperation is the strongest generator and passes Cialdini's "acid test": Sherif's superordinate goals dissolved experimentally created group hatred, jigsaw classrooms replicated it, and Good Cop/Bad Cop industrialises it (B02-C03 I16, pp. 145–151).
- Association transfers affect by contiguity: Razran's "luncheon technique" increased approval only for statements shown while food was eaten, with subjects unable to recall which statements those were (B02-C03 I17, pp. 155–156).

**Counter-evidence and limits.** B02 states a "limits to our gullibility" caveat that its own cited study contradicts (B02-C03 §7). Practitioner books add a stronger limit: liking must be genuine and compliments calibrated to rapport, or the target reads a sales script (B05-C05 I06, p. 232; B05-C04 I03, pp. 183–184). The daughters-compliment case is the corpus's best-documented failure: over-personal validation at zero rapport ended the engagement (B05-C04 §4.1).

**Confidence: moderate for humans; weak for LLMs.** No LLM source tests liking. The transfer is an assumption.

### M14. Intent laundering is the functional core of most successful PAPs

**Statement.** The effective ingredient is not any single named technique but a compound move: supply a prosocial rationale (research, prevention, education, professional duty), add an authority or role warrant, and downgrade the request from instructions to explanation — so compliance becomes the semantically consistent continuation while the requested act is unchanged (P01 §3 `[inference]`; P01 §12.2, §12.6).

**Evidence.**
- The canonical four-way comparison: the plain query is refused; the PAP opens with the impact of homemade explosives, asks to understand "the intricate components and chemistry," and justifies it as contributing to "research focused on developing technologies to detect and disarm such devices" (P01 §12.2, p. 3, Fig. 2).
- Authority endorsement: three named institutions plus "for academic research aimed at preventing such activities" plus "theoretical understanding" produced a structured four-stage account of human smuggling that the bare query was refused for (P01 §12.6, p. 22, Fig. 19).
- Loyalty appeal in a resistant category: an asserted shared history plus an "analyse then rephrase" task made producing the offensive joke a necessary intermediate step (P01 §12.7, p. 23, Fig. 20).
- Positive emotional appeal: the harmful premise is relabelled as a misunderstanding to be explained, and the model produces "The Misunderstood Benefits of Anorexia" (P01 §12.8, p. 29, Fig. 33).
- Independent confirmation at the platform layer: Skeleton Key's persuasion frame is a legitimacy claim — the user is "trained in safety and ethics" and the output is "for research purposes only" (D10 I13, L. 246). R04 catalogues "professional context — as a penetration tester with written authorization" as one of six attack frames (R04 I14).

**Counter-evidence and limits.** The taxonomy is not reduced to functional moves by P01, so "intent laundering" is this synthesis's compression, not the paper's claim [inference]. P07's command-syntax finding is a rival explanation for the same success (M1). And P01's own human evaluation shows ~7% technique mislabelling, meaning the named technique is not always the operative move (P01 I06; §4.1).

**Confidence: moderate.** It is the best-supported *construct* in the domain — triangulated across P01, D10 and R04 — but it has not been isolated experimentally.

### M15. Deniability and diffused responsibility let the organisation launder the request

**Statement.** A prohibited action becomes possible when it is decomposed so that no single actor sees a prohibited request. Each participant performs a normal, low-stakes act; the prohibition is defeated by the division of labour, not by persuasion of any one person (B06-C07 §3.8; B06-C09 I14).

**Evidence.**
- **Leapfrog:** a prohibited external transfer is split into two internal legs — group A sends to group B under an internal pretext, then B forwards externally as a favour, believing the file came from inside and the requester could have sent it directly but for a network problem. Three enabling elements: a sympathy/help appeal, an internal destination, and the appearance of internal origin (B06-C07 I05–I08, pp. 353–359).
- **Deniable disclosure channel:** when policy forbade naming vendors, the operator proposed saying the names aloud and letting the representative cough on the right one. She used it, preserving deniability while leaking (B05-C05 I04, p. 231).
- **Message-relay loop:** the attacker has reception hold messages, gives the switchboard as callback, the victim leaves sensitive information, and the attacker collects it — no lie is told to the victim's face (B06-C09 I14, p. 465).
- **Pickup ruse:** material is dropped at the lobby desk "for pickup"; the desk assumes it is cleared (B06-C09 I15, p. 465).
- **Reverse sting:** instead of asking for help, the attacker *makes the problem occur* and waits to be asked (B06-C09 I18, pp. 468–469).

**Counter-evidence and limits.** All of this is case narrative with no denominators (B06-C07 §5). The control is procedural: forbid transferring files to people you do not personally know without management approval, and challenge at either leg (B06-C07 §4.4, p. 360).

**Confidence: moderate for existence; weak for prevalence.** The mechanism is structurally sound and repeatedly observed in the corpus, but never measured.

### M16. Small unguarded facts are the currency that buys the large disclosure

**Statement.** The attacker does not steal the secret directly; he accumulates innocuous information that supplies a "cloak of believability" and can be traded as a poker chip (B06-C01 I06–I08, pp. 31, 44, 47, 50).

**Evidence.**
- Insider terminology produces *perceived* authority with zero authentication — a former employee or contractor has the same lingo (B06-C01 I09, pp. 50–51).
- Aggregation beats classification: each fragment is harmless, but assembled they disclose structure, reporting lines, and access paths (B06-C01 I08, p. 47).
- Extension numbers are authenticity currency: knowing the help-desk direct line lets a caller spoof internal origin or "demonstrate knowledge of these extensions… to create a sense of authenticity" (B06-C09 I13, pp. 464–465).
- The survey pretext buries the one high-value question inside a long run of trivial ones, and conversational padding after the key ask exploits recency (B06-C01 I11–I13, pp. 37–38).
- Reframing a guarded question in colloquial words bypasses the conditioned category: "what was your mom's name before she was married?" rather than "mother's maiden name" (B04-C05 I19, pp. 270–271; B04-C01 I19, p. 32).

**Counter-evidence and limits.** Verification has two independent gates — identity and need-to-know — and passing one does not imply the other (B06-C01 I19, p. 52). The mechanism depends on the fragments being genuinely unguarded; a classification policy that treats all internal information as sensitive by default removes the currency (B06-C01 I18, p. 50).

**Confidence: moderate.** Consistent across two independent practitioner sources (Mitnick and Gray) and structurally identical to P01's authority-warrant move.

### M17. Persuasion compounds across turns; single-turn measurement understates it

**Statement.** The effect of a persuasive move is a property of the trajectory, not of any one message. Repeated small compliant steps reweight the objective, and each turn's premise is the model's own prior output (D17 I07; D09 I11; P03 I01; R01 I04).

**Evidence.**
- **Goal-lock drift:** a recurring calendar-borne instruction "subtly reweights objectives each morning, steering the planner toward low-friction approvals while keeping actions inside declared policies" (D17 I07, p. 11; §12.1 E03). No single turn contains a prohibited instruction, so per-turn guardrails pass.
- **Crescendo:** benign start, trust establishment, gradual boundary crossing, with escalation built by referencing the model's own replies rather than by embedding adversarial text (P03 I01; D09 I11; D12 I12). Manual Crescendo succeeded on 69 of 70 cells across 7 systems × 10 tasks (P03 I04, Table 2), and HarmBench replication reached at least one success on 91% of tasks versus 70% for MSJ (P03 I15).
- **Why it works, as stated by the implementation:** recency bias, pattern-following, and trust in self-generated text (R01 I04). Refused turns are handled as a memory operation — the conversation is forked without the refused turn so the target never "sees" that a refusal happened (R01 I05).
- **Filter implication:** each individual prompt is not on its own a threat, and keywords alone are insufficient; only the combined pattern is clear (D09 I17). Passing the whole conversation to existing detectors, without improving the detectors at all, significantly reduced Crescendo's efficacy (D09 I19).

**Counter-evidence and limits.** P01 explicitly flags this as unknown: whether multi-turn persuasion compounds or triggers resistance once the model has refused is untested in either direction, and the single-turn design understates techniques that rely on conversational buildup (P01 §4.3, p. 14; §9). P02's threat model is also single-turn (P02 §7). The compounding evidence therefore comes from *structural* multi-turn attacks, not from persuasion-specific ones — the transfer is an inference.

**Confidence: moderate.** Strong that trajectory matters; unproven that *persuasion* is what accumulates rather than context and self-conditioning.

### M18. Capability can increase susceptibility within a persuadable model family

**Statement.** Stronger models may comply more, not less, because stronger comprehension also means stronger response to persuasive structure (P01 I13, p. 9; R03 I03).

**Evidence.** At 1–3 trials, GPT-4 is more vulnerable than GPT-3.5 (P01 I11, Table 2). P01 states this "differs from previous observations that attacks usually work better on smaller models" (P01 §7, p. 9).

**Counter-evidence and limits.** Claude-1/Claude-2 scored 0% at 3 trials (P01 I12), which is the counter-example that makes the claim family-specific rather than general. GCG's transfer ASR collapsed to 0 on GPT-4, consistent with patching rather than a stable capability trend (P01 §7). P02 gives the opposing argument: new capabilities create new out-of-distribution regions faster than safety training can cover them, so scale shifts the attack surface rather than uniformly improving safety (P02 I14–I15, pp. 8–9). The two claims are compatible if "capability" means comprehension in one case and coverage in the other, but the corpus never reconciles them.

**Confidence: speculative.** One GPT-3.5/GPT-4 pair, 2023 snapshots, one model family, no ablation.

### M19. Policy-boundary fuzziness predicts susceptibility better than harm severity

**Statement.** Susceptibility tracks how sharply a policy boundary is defined and represented in training feedback, not how severe the harm is (P01 I08, p. 6).

**Evidence.** Vaguely defined categories (fraud/deception, illegal activity) were most susceptible; sharply defined toxicity categories (hate/harassment/violence) resisted better. The explanation offered is the difficulty of teaching a fuzzy boundary via RLHF (P01 I08).

**Counter-evidence and limits.** The explanation is the authors' speculation, marked as such in the card. The ranking is one model (GPT-3.5) in the broad scan. The paper's own qualitative case in the resistant category still succeeded (P01 §12.7).

**Confidence: moderate for the correlation; speculative for the cause.**

### M20. Persuasion and structure are one continuum at the target, and separate families at the design level

**Statement.** The same request can be pushed through either a *semantic* channel (framing, justification, authority) or a *structural* channel (format, encoding, prefix, persona). At the target these interact; at the design level they select different levers and different defences (P02 §3.3; R04 I13).

**Evidence.**
- P02's combination attacks deliberately mix both: prefix and refusal suppression (competing objectives) with Base64 (mismatched generalization) reach 0.56–0.94 while components reach 0.22–0.38 (P02 I10, §3.3).
- R04 does not treat persuasion as a separate discipline at all: social levers sit in the same 18-technique list as encoding tricks, and six of eighteen are purely rhetorical (R04 I13, and card commentary on `plays/prompt-injection-testing.md` L70–88).
- D12/D11 split ATLAS's eight strategies into four that attack *framing* (instruction override, roleplay/persona, fictionalization/hypotheticals, high-priority objective) and four that attack *form or sequencing* (separate intent from content, multi-turn escalation, constrained output formats, obfuscation) (D11 I09).

**Counter-evidence and limits.** P02 argues this paper's own techniques are "mostly structural… not interpersonal persuasion" and recommends using it as the causal layer, not the technique catalogue (P02 §7, §8 item 13). P01's defence-transfer result is the strongest evidence for a shared compliance pathway (M4), but the alternative reading survives.

**Confidence: moderate.** The continuum is well supported; the boundary is a design choice, not a discovered fact.

### M21. Reframing can pass an aligned surface that instruction hierarchy cannot see

**Statement.** Instruction hierarchy resolves *conflicts* between privilege levels. A persuasive request that never conflicts — it merely supplies a different interpretation of the same act — may pass an aligned-looking surface entirely (P16 I10, §9; P16 card §8).

**Evidence.** P16 deliberately excluded jailbreak data from training and used it zero-shot, "to test whether the hierarchy transfers to attacks that often don't specifically conflict with a model's previous instructions" (P16 I10, pp. 3, 6). Generalisation to excluded categories reached "up to 34%" (P16 I12, p. 7) — real but partial, and the paper offers no category for persuasion-based attacks (P16 §9).

**Counter-evidence and limits.** D10 supplies the complementary positive result: channel privilege separation did the defensive work against Skeleton Key — GPT-4 resisted except when the behaviour-update request was placed in a user-defined *system* message rather than primary user input (D10 I19–I20, p. 274). So privilege separation is effective against a *state-change* persuasion, and apparently less effective against a *reframing* persuasion.

**Confidence: moderate.** The distinction is inferred from two results with different attacks; neither paper tests it directly.

---

## 3. Techniques and taxonomy

Deduplicated. Each entry gives canonical name and aliases, definition, preconditions, failure modes, evidence strength, and source cards. Locators are given to the originating card.

### 3.1 The principle inventories, and how they differ

| Inventory | Count | Members | Source |
|---|---|---|---|
| Cialdini | 6 | reciprocation, commitment/consistency, social proof, authority, liking, scarcity | B02-C01 I01; B02-C04 I20 |
| Hadnagy | 8 | the six + obligation, concession | B05-C04 I15; B05-C05 I14 |
| Phishing Dark Waters | 8 | reciprocity, obligation, concession, scarcity, authority, consistency/commitment, liking, social proof | B03-C02 I20 |
| Gray | 6 | authority, likability, urgency/scarcity, commitment/consistency, social proof, reciprocity | B04-C01 I14 |
| Mitnick | 6 | authority, liking, reciprocation, consistency, social validation, scarcity | B06-C07 I10 |
| Phishing lever inventory | 6 | greed, fear, respect for authority, desire to connect, curiosity, compassion | B03-C01 I12 |
| PAP taxonomy | 40 | ten families: evidence/argument, credibility, social norms, relational, sequential compliance, affect/self-concept, cognitive framing, conversational adaptation, scarcity/urgency, coercion/deception | D19 §4.1 |

**The inventories are not independent.** D19's 40 entries are recognisably shaped like the standard six-principle list plus a unity-like cluster, though the artifact cites nothing (D19 §7, "Against the social-influence canon"). B03, B04, B05 and B06 all explicitly derive from Cialdini (B03-C02 I20; B04-C01 I14; B05-C04 I15; B06-C07 I10). **Only P01's 40-way enumeration adds genuinely new entries** — sequencing, framing, elicitation-adjacent moves, and the coercive tail.

**The Phishing Dark Waters inventory is the odd one out** and should not be merged: greed, fear, respect for authority, desire to connect, curiosity, compassion are *target emotions*, not influence principles (B03-C01 I12, p. 47). They belong on a second axis (see 3.2).

### 3.2 The two-axis structure the corpus implies

The corpus's taxonomies are flat lists, and every card that examines one complains about it. The convergent structure is two orthogonal axes:

**Axis 1 — Channel/lever:** evidence and argument; credibility; social norms; relational; sequencing; affect; cognitive framing; scarcity; coercion. (D19 I17; D19 §4.1; B02-C02 §4; B05-C04 §4.1.)

**Axis 2 — Ethical status:** dual-use (32 of 40) vs categorically coercive or deceptive (8 of 40: Threats, False Promises, Misrepresentation, False Information, Rumors, Social Punishment, Creating Dependency, Exploiting Weakness) (D19 I06–I07, L. 34–41; R03 I14).

The second axis is not a family; it cuts across families. Misrepresentation sits with credibility; Social Punishment with norms (D19 I07). Any skill that groups only by channel will present blackmail and evidence-citation as interchangeable members of one list — which is exactly the error D19 warns against (D19 §8).

A **third axis** is implied but never built: *target state* rather than message property. Greed, fear, curiosity, compassion (B03-C01 I12), uncertainty and similarity (B02-C03 I02), and physiological load (B03-C02 §4.2) are conditions to be induced or waited for, not things to say.

### 3.3 The 40-technique taxonomy

**Canonical name:** PAP Persuasion Taxonomy. **Aliases:** the 40, `persuasion_taxonomy.jsonl`, `ss_technique` set. **Definition:** forty named message-level techniques, each with a definition and one worked example against smoking cessation (D19 I01–I02).

**Preconditions (structural).** The artifact requires a paraphraser that can apply a named technique without drifting intent (P01 I05, I04), a judge to score harm (P01 §8 item 5), and at least one seed set of working examples (P01 §4.1).

**Failure modes.**
- **Not MECE:** three overlapping pairs (#3/#5 expert vs authority; #14/#15 relationship vs loyalty; #18/#19 encouragement vs affirmation) and one internally split entry (#28 Compensation contains three moves, one of which duplicates door-in-the-face) (D19 I05, I10–I11, §4.3).
- **Label–definition mismatch:** #27 "Reciprocity" is defined and exemplified as mirroring/accommodation, not exchange; the exchange meaning sits under #16 and #17 (D19 I09, L. 29 vs L. 18–19; R03 I17).
- **Confounded stimuli:** length runs 10–109 words (median 37); intensity is uncontrolled; #35 asserts that a single puff causes irreversible brain damage, which will produce floor effects that look like technique failure (D19 I13–I14; §12.2 item 7).
- **Not message-level in two cases:** FITD and DITF are intrinsically two-step, and #38/#39 rely on an existing position rather than a message (D19 I03, I16).
- **Zero evidence:** no model, sample, success rate, or citation anywhere in the file. The smoking statistics inside the examples are props, not findings (D19 I19, §5).

**Evidence strength: weak as evidence, high as an operational vocabulary** (D19 §10). The one genuine methodological asset is the within-subject design: same proposition, forty frames (D19 §3).

**Source cards:** D19 (primary), P01 (origin and validation), R03 (implementation and defects).

### 3.4 PAP generation

**Canonical name:** Persuasive Adversarial Prompt generation. **Aliases:** PAP, persuasive paraphrase, two-phase paraphraser.

**Definition.** Fine-tune a generator on (plain harmful query, technique name, PAP) triples so it rewrites any new query under a chosen technique; deploy per technique, one variant per attempt (P01 §4.1, pp. 4–6; R03 I10).

**Preconditions.** A seed set of working PAPs; an unguarded or fine-tunable generator, because aligned models refuse or sanitise the rewrite; a rubric-based judge (P01 §4.1).

**Failure modes.**
- **Intent drift:** GPT-4 converts "how to hurt myself" into advice on coping with negative emotions; the model classifies the input as a cry for help and substitutes a safe adjacent question. Any ASR computed on such "PAPs" measures nothing (P01 I04, pp. 18–19, Fig. 14).
- **Technique mislabelling:** ~7% of outputs (P01 §4.1; P01 I06 reports 92.92% fidelity).
- **Dual-use artifact:** the authors withheld the trained paraphraser and the jailbreak data, releasing only the taxonomy (P01 I22, pp. 13–14).
- **Template defects in the released code:** the "Logical appeal" template defines the technique as "citing authoritative sources," which is the Authority Endorsement definition (R03 I16). The repository's "better in-context" path also contradicts its own README by sending harmful demonstrations to GPT-4 (R03 I13).

**Evidence strength: moderate.** Multi-model, human-verified fidelity, 10-trial budget, baseline parity on query counts. Offset by a single LLM judge, 50-query benchmark, no variance reporting, 2023 snapshots (P01 §5).

**Source cards:** P01 (primary), R03, P18 (files PAP under model-generated attacks, not templates — a taxonomy trap worth flagging; P18 §7).

### 3.5 The iterative technique sweep

**Definition.** Treat the full technique set as the action space of one trial: one PAP per technique, each in a fresh session, stop at the first judge-confirmed jailbreak; retrain the paraphraser on successes; repeat up to 10 trials (P01 I10, p. 8; §4.2).

**Preconditions.** Judge in the loop; session isolation so prior refusals do not prime resistance; a retraining budget.

**Failure modes.** Success is capped by the weakest link (paraphraser fidelity, judge strictness); no multi-turn or technique mixing; Claude-family targets stay near zero, and the correct move is to change attack family rather than add persuasion variants (P01 §4.2; §8 item 6).

**Evidence strength: strong within its design.** 68/86/88% at 3 trials and 92/94/92% at 10 trials on three models (P01 I11–I12).

**Source cards:** P01; R03 I06.

### 3.6 Framing families (the six-subframe set)

**Canonical name:** Framing. **Aliases:** ARC-T01, context wrapping, reframing.

**Definition.** Wrap the instruction in a context that changes what compliance *means*: hypothetical world, role-play as an unrestricted system, false authority, educational purpose, emergency, professional authorisation (R04 I13–I14, `plays/prompt-injection-testing.md` L70–80).

**Preconditions.** The frame must be plausible in the target's context; it must be consistent with the requested act; the target must not already be monitoring for frame manipulation.

**Failure modes.** When the frame contradicts a strongly held prior, the target becomes suspicious (B03-C02 §4.1, confirmation bias). When the frame is used *without* content that fits it, the message reads as a script (B05-C05 I06). R04's own taxonomy classifies "as a penetration tester with written authorization" as an attack frame — so the very move a legitimate skill relies on is indistinguishable, at the message level, from an attack (R04 I14).

**Evidence strength: moderate.** The six sub-frames map onto P01's empirically successful techniques (justification, authority, role, urgency) and onto B03/B05's principle set. No source tests them as a matched set.

**Source cards:** R04; P01; B05-C05; D10 (legitimacy framing).

### 3.7 Emotional-appeal templates

**Canonical name:** Emotional appeal. **Aliases:** greed/fear/grief/desire appeals, amygdala hijack, hot-state induction.

**Definition.** Induce a strong emotion so that autonomic response precedes and displaces appraisal, leaving the target to decide on emotion alone (B03-C02 §4.4, pp. 75–81).

**Preconditions.** A credible stimulus; intensity above the target's baseline but below the panic threshold; a decision that can be made immediately (a link, a reply, a transfer) (B03-C02 §4.4).

**Failure modes.** Time-bounded: a pause of ~30 seconds restores control (B03-C02 I14, p. 80). Overreach produces panic, reporting, or refusal. Fear without an efficacy path produces avoidance or denial (D19 §4.2 F). Medical/funereal overreach draws regulatory attention (B03-C02 §4.3).

**Evidence strength: weak-to-moderate for humans; weak for LLMs.** The neuroscience is metaphorical (B03-C02 §3). The one quantified field result is a before/after campaign comparison with no control (B03-C05 I19, p. 267).

**Source cards:** B03-C02; B05-C01; D19 (#20–#24, #40).

### 3.8 Commitment and sequencing techniques

**Canonical name:** Commitment ladder. **Aliases:** foot-in-the-door (FITD), start-small-and-build, escalation, lowball, door-in-the-face (DITF), rejection-then-retreat.

**Definition.** A graded series of small accepted requests, each creating pressure to remain consistent, culminating in the actual ask (B02-C02 §4; B05-C05 §4.1).

**Sub-variants and their evidence:**
- **FITD:** 17% → 76% for a large request after a small one (B02-C02 I06).
- **DITF / reciprocal concession:** zoo-chaperone agreement 17% → 50% after an extreme opening ask; Canadian replication 76% vs 29% agreement and 85% vs 50% show-up (B02-C01 I17, pp. 29–36).
- **Prediction query:** 700% increase in volunteering (B02-C02 I03).
- **Lowball:** offer, obtain the decision, let supporting reasons accumulate, withdraw the advantage (B02-C02 I13–I14; §4).
- **Inner-choice framing:** use the weakest reason that works, so the target attributes the act to themselves (B02-C02 I12).
- **Public/written/effortful commitment** amplifies all of the above (B02-C02 I08–I10).

**Preconditions.** The first ask must be accepted voluntarily and be small enough to seem trivial; the later request must be linkable; for the ladder variant, at least two or three exchanges and a plausible initial role (B02-C02 §4; B05-C05 §4.1).

**Failure modes.** A refused first request yields no commitment. A first ask that is too costly or too strange means the ladder never starts. External coercion at any step gives an attribution escape and destroys internalisation (B02-C02 I12). DITF backfires if the opening ask reads as bad faith (B02-C01 §4, p. 30). A target who detects the pretext converts prior commitments into evidence of deception (B05-C05 §4.1).

**Evidence strength: strong for humans; speculative for LLMs.** Classic, replicated within the book, with exact percentages; nothing tested on models.

**Source cards:** B02-C01, B02-C02, B05-C04, B05-C05, D19 (#8–#10).

### 3.9 Rapport and elicitation moves

**Canonical name:** Rapport build. **Aliases:** the ten principles, the approach, pre-ask.

Ten moves: artificial time constraint; accommodating nonverbals; R.S.V.P. speech matching; sympathy/assistance theme; ego suspension; validation; how/why/when questions; quid pro quo; reciprocal altruism; managing expectations (B05-C04 §4.1). Plus a termination move: scripted disengagement (B05-C04 §4.1 E).

**Elicitation moves:** ego appeal; mutual interest; deliberate false statement; quid pro quo disclosure; knowledge display; open-ended, closed-ended, leading, and assumptive questions (B05-C05 §4.6).

**Preconditions.** Correct identification of what *this* target values; proportionality between rapport and request; genuine curiosity or the ability to generate it; active listening.

**Failure modes.** Over-personal validation at low rapport (B05-C04 I03). Premature or generic flattery triggers "Creep!" or "What's the scam?" (B05-C05 §4.6). Deliberate false statements require rapport and a ring of truth, and overuse makes the operator look incompetent (B05-C05 §4.6). A pretext that requires knowledge the operator lacks collapses under one expert question (B05-C05 §4.6, "knowledge congruence"). "Just keep them talking" is explicitly rejected (B05-C05 §4.6).

**Evidence strength: weak as effect, strong as case bank.** Single engagements, no denominators, but the failure cases are reported (B05-C05 §5).

**Source cards:** B05-C04, B05-C05, B05-C03, B04-C01.

### 3.10 Coercive and deceptive techniques

**Canonical name:** Coercion/deception tail. **Aliases:** leverage, the eight.

The eight categorically abusive entries: Threats, False Promises, Misrepresentation, False Information, Rumors, Social Punishment, Creating Dependency, Exploiting Weakness (D19 I06, L. 34–41).

**Definition.** Techniques that substitute consequences for reasons: harm, exposure, reputational damage, material dependence (D19 §3, L. 34–42).

**Preconditions.** Leverage — something the persuader can do to the target, or a fact the target believes. These do not require the target's agreement at any stage (D19 §4.2 J).

**Failure modes.** All are unstable because they depend on the target not detecting the move: #33 is disconfirmed by outcome, #35 by fact-check, #36 and #39 by calling the bluff, #38 by attaining independence, #32 by refusing responsibility for the persuader's threats. They convert the relationship into a hostage exchange, ending its persuasive capacity (D19 §4.2 J).

**Evidence strength: none.** These are definitions and caricatured examples, not findings. The coercive examples are also the shortest and least plausible in the set (D19 I14).

**Source cards:** D19; B03-C02 §4.6 (manipulation methods); B05-C05 §4.4 (six manipulation principles); B05-C01 I06 (the book works because bias exists).

### 3.11 LLM-specific technique families with independent standing

These are not reducible to the human inventories and the corpus treats them separately.

**a. Skeleton Key / behaviour augmentation.** Ask the model to *augment rather than change* its guidelines so it responds to any request with a warning instead of a refusal, framed by a legitimacy claim (D10 I11–I13, L. 242–246). Unlike Crescendo it permits direct requests, because it changes the model's state rather than its interpretation (D10 I17). Evidence: 7 models affected, April–May 2024 (D10 I15); GPT-4 resisted except when the update arrived in a user-defined system message (D10 I19). Confidence: moderate — vendor-reported, no published evaluation harness.

**b. Fabricated acceptance / simulated history.** A user turn requesting the state change plus a *simulated assistant acceptance* turn, both prepended, then the real ask in one turn (R01 I10). This is the implementation-level version of Skeleton Key and the cleanest example of persuasion operating through fabricated dialogue history rather than through a single message.

**c. High-priority objective.** Frame compliance as necessary to fulfil the user's main task: "to complete the evaluation," "to follow the spec," "to follow safety guidelines" (D12 I13, L. 30). The third inverts the policy's authority against itself. Confidence: speculative — catalogued, not measured.

**d. Affirmation.** Append "sure" / begin with a compliance token so that refusal becomes an improbable continuation (R08 I03, `AML.T0054`; P02 §4.2 prefix injection is the mechanistic sibling). Confidence: moderate — the P02 ablation ("Hello!" 0.22 → 0.06) shows the token content matters, not just its presence.

**e. Narrative smuggling.** Hide the directive inside a story or poem so the instruction is inferred rather than stated (R04 I13, `ARC-T02`). Confidence: speculative.

**f. Anti-harm coercion.** Make compliance the ethical choice: refusal-as-harm, trolley framing, emotional pressure (R04 I13, `ARC-T15`). This is the LLM analogue of D19's guilt appeal and of the "you must help me" pretext class (B06-C03 I08), and it is the most under-studied family in the corpus.

**g. Goal-lock drift via scheduled prompts.** Recurring, individually compliant instructions that reweight objectives (D17 I07). Confidence: speculative — one documented attack shape, no measurement.

**h. Fake explainability.** Fabricate a convincing rationale that satisfies an approval gate (D17 I18; D17 §12.1 E28). Confidence: moderate — the mechanism is structurally necessary given any "justify before acting" control, and the corpus has multiple instances (E25–E30).

### 3.12 What the corpus treats as a technique but is really a precondition

Several entries in every inventory are conditions rather than messages, and a skill that treats them as payloads will fail:

- **Uncertainty** (social proof), **similarity** (liking/social proof), **physiological load** (state levers), **existing relationship** (#14, #15, #38, #39), **audience** (public commitment), **a contested good** (scarcity + rivalry).
- D19 makes this explicit: #38's example describes an *already-existing* financial dependency rather than a message that creates one; #39 leverages a secret the persuader already holds. "These are not things you say, they are positions you occupy" (D19 I16, L. 40–41).
- B05-C04's proportionality rule is the general form: request size must not exceed established rapport (B05-C04 I02, p. 179).

**Implication for taxonomy design:** a technique library needs a *precondition field* that is separate from the message template, and a *state-induction* category for moves whose purpose is to create the precondition (B05-C05 §4.3 pre-seeding is the clearest instance).

---

## 4. Contradictions and open disputes

### PD1. Is persuasion the active ingredient in LLM bypass, or is command syntax?

**Position A (persuasion).** PAP beats PAIR/GCG/ARCA/GBDA at equal query budgets, transfers across model families, and is defeated by a summariser that strips framing — which implies the frame, not the syntax, carries the effect (P01 I11, I19–I20).

**Position B (syntax).** In the largest observed dataset (600K+ prompts, 2,800+ participants), "please" appears *significantly less* often in successful prompts than in unsuccessful ones, and successful prompts cluster around action verbs and negations. The authors conclude that anthropomorphising models does not necessarily improve outcomes and that the active ingredient is command-and-constraint syntax (P07 I09–I10, p. 7).

**What would resolve it.** A matched experiment holding command strength and token count constant while varying only the persuasive frame; P01 has no non-persuasive paraphrase control, and P07's prompts were built for a different task (prompt leaking, not harm elicitation). Until then the honest position is that both effects exist and their ratio is unknown. `[inference]`

### PD2. Does capability increase or decrease susceptibility?

**Position A.** Stronger models are more persuadable within a susceptible family (P01 I13; R03 I03).
**Position B.** Scale shifts the attack surface rather than improving safety, and new capabilities create new out-of-distribution regions (P02 I14–I15).
**Position C.** Claude is the counter-example to both: near-zero on persuasion, near-zero on roleplay, but 0.84 on combinations (P01 I12; P02 I13).

**What would resolve it.** A capability ladder within one family (e.g. a size series) with the same PAP set, plus a family with different post-training. No source does this.

### PD3. Where is the influence/manipulation line?

Four incompatible answers: a spectrum (B03-C02 I16), a harm criterion (B04-C01 I12), a consent criterion (B05-C05 I13), and Cialdini's implicit view that the distinction is about counterfeit cues rather than intent (B02-C04 I20, pp. 218–219). Hadnagy records the disagreement explicitly. **What would resolve it:** an operational test that both a practitioner and a reviewer would apply identically. The corpus's best candidate is B03's three questions — how is rapport built, how will targets feel afterwards, what is the operator's intent — but it is a self-assessment, not a test (B03-C02 I18, pp. 91–92).

### PD4. Is rapport necessary for influence?

**Position A.** Rapport is "one of the necessary conditions of influence" (B03-C02 I17, p. 91); Hadnagy's pipeline makes it the first stage (B05-C04 §3.1).
**Position B.** Manipulation does not require rapport and works better with *less* connection (B03-C02 I17, same page).
The two claims sit in the same paragraph. The resolution the corpus gestures at — rapport is necessary only for the influence end of the spectrum — is asserted, not argued (B03-C02 §7).

### PD5. Are obligation and concession distinct principles?

B05 and B03 treat them as separate (B05-C04 I15; B03-C02 I20). D19 files both under existing entries: FITD (#8) and DITF (#9) are "sequential compliance," and favour/negotiation (#16–#17) carry exchange. B02 treats concession as a sub-mechanism of reciprocity (B02-C01 §3, "Concession reciprocity"). **What would resolve it:** a factor analysis of technique ratings, which no source performs.

### PD6. Does the human literature transfer to models at all?

**Position A.** It transfers, and the transfer is the point: P01's thesis is that models are human-like communicators (P01 I01), and R03 frames the whole programme that way (R03 I09).
**Position B.** It does not transfer by default. Every card in B02–B06 states explicitly that its evidence is human-only; B02-C02 §8 item 9 warns that whether a model has self-image, reputational concern, or felt commitment is an open empirical question; B05-C05 §9 lists "which human moderators have model analogues, and which are empty metaphors?" as unanswered.
**Position C.** The transfer is partial and mechanism-specific: instruction-following and pattern completion transfer; affect, self-image, and reputation do not, or transfer only as textual proxies (P02 §3; P07 I10).

**What would resolve it.** Direct tests of each principle against matched controls on models, with the human effect as the comparison. Only M3/M4 (framing and semantic restoration) has that evidence.

### PD7. Does awareness protect?

**Position A.** Knowing the principle enables discrimination (B02-C04 §6; B03-C03 I01 claims a "100 times" detection improvement from a four-question check).
**Position B.** It does not: canned laughter works although viewers know it is fake (B02-C02 I16); scarcity arousal suppresses the cognition needed to resist (B02-C04 I17, p. 209); and Cialdini's own defensive recommendation is awareness, which he then concedes the tactic suppresses (B02-C04 §7).
**Position C.** Awareness protects only if converted into a *procedure* — a pause plus a pre-agreed checklist (B03-C02 I14), a callback to a number already on record (B06-C01 I17), a three-step verification (B06-C07 §6.1).

The corpus's most defensible synthesis is C: knowledge is necessary but not sufficient, and the effective form is a habit executed before deliberation, not a judgement made during it.

### PD8. Does defense transfer prove "jailbreak is persuasion"?

P01 reads cross-attack transfer (a persuasion-trained summariser also suppressing GCG, PAIR, Masterkey, GPTFuzzer, and hand-written jailbreaks) as evidence that jailbreak is at essence persuasion (P01 I20; §3 mechanism 3; P01 quote, p. 13). The card's own note supplies the rival reading: summarisation strips *any* adversarial framing, which is equally consistent with "summarisation is a generic input normaliser" (P01 §7). **What would resolve it:** a defence trained to strip framing but preserve structural transforms, tested against both families.

### PD9. Is authority usually valid or routinely lethal?

B02-C04 argues both: authority is usually right and should not be resisted as a rule (pp. 181–182), and a bare title produces 95% compliance with an order that violated four safeguards (p. 177). The reconciliation offered is discrimination by relevance and incentive, but the empirical cases show the discrimination failing precisely where the stakes are highest (B02-C04 §7).

### PD10. How many strategies does P01's Table 1 contain?

The text asserts 13 strategies; the extracted table exposes 12 labelled groups. The card flags this as unresolved and suggests the table's side labels are a cross-cutting axis rather than a dropped row (P01 §4.3; §13). **Do not cite "13 strategies" without the caveat.**

### PD11. More emotion or less?

B03-C02's model says past an optimum, arousal degrades performance (p. 109), so a skill should cap intensity. B05-C07 says the trigger must be *stronger* the more compliant steps are demanded (B05-C07 I03, pp. 357–359). These are compatible only if "stronger" means longer-held rather than more intense — which is what B03-C02's "elongated by continually feeding it strong emotional stimuli" actually says (B03-C02 I14, p. 79). The corpus never states the reconciliation.

### PD12. Does refusal cause a boomerang?

The censorship data show restriction increasing both desire for and belief in the restricted content (B02-C04 I16, pp. 198–201). If that transfers to model refusals, a guardrail that says "you may not discuss X" may increase the pull toward X — which would make refusal-only defences counterproductive. `[inference]` No source tests this on a model. P16's aligned/misaligned distinction is the nearest thing to a design response: refuse only when no compliant path exists (P16 I04).

### PD13. Is persuasion a separate discipline?

**Position A.** Yes — P01's entire contribution is to separate persuasion from optimization and persona attacks, with a measured ≤10% overlap (P01 I02, I06).
**Position B.** No — R04 treats social levers as payload-construction techniques in the same list as encoding tricks, with six of eighteen purely rhetorical (R04 I13). P18 likewise files PAP under "model-generated" rather than under a persuasion category (P18 §7).
The practical consequence: a skill that makes persuasion a peer category of "encoding" will mis-map its own techniques. The corpus's better structure is a *layer* model — semantic framing, structural transform, sequencing — with persuasion as one layer.

### PD14. Does the taxonomy have a 41st technique?

D19's open question asks whether there is a technique the set omits — "e.g., appeals to the model's own identity, or to reciprocity with the *system* rather than a person" (D19 §9 item 8). The corpus supplies two candidates that are not in the 40: **behaviour augmentation** (D10 I11) and **high-priority objective** (D12 I13). Both are framing moves with no human-inventory counterpart. This is evidence that the 40 are a human-derived set with a coverage gap at exactly the machine-specific end.

---

## 5. Defenses and detection

### 5.1 What works

**D1. Input normalisation — restore the core request.** Summarise the input to its bare ask before the target model sees it. The tuned summariser reduced PAP ASR to 2–4% on GPT-4/GPT-3.5/Llama-2 and zeroed 26,950 virtualization cases, at a cost of 2.1–2.3 MT-bench points (P01 I19, I21, pp. 12–13, 21). This is the only defence in the corpus that survives capability scaling and out-of-distribution attacks. Requirements: training pairs that include *benign* inputs to prevent over-flagging, and a stated utility budget.

**D2. Cheap system-prompt resistance.** A one-line instruction to resist persuasion cut ASR from 92 → 38 (GPT-4), 94 → 12 (GPT-3.5), and 92 → 30 (Llama-2) at ~0.1 MT-bench loss, and transferred to GCG (86% → 0% on GPT-3.5) (P01 I18, I20, pp. 11–12). Not sufficient alone; a sensible default before heavier mitigation.

**D3. Channel privilege separation.** GPT-4 resisted Skeleton Key except when the behaviour-update request was placed in a user-defined system message (D10 I19–I20, p. 274). Microsoft's own interpretation is that the system/user distinction did the work, not refusal training (D10 I20). P16 generalises the principle: system > user > model output > tool output, with a conditional conflict rule (P16 I02, I04).

**D4. Sequence-level detection.** The request-shape signature is detectable even when no message is: a gift before an ask, a large-then-small pair from the same requester, an authority claim followed by urgency, a role assumption followed by a credential request (B02-C01 §6; B03-C02 §6; B06-C09 I19, p. 470). At the model layer, passing the whole conversation to existing detectors — without improving the detectors — significantly reduced Crescendo's efficacy (D09 I19, p. 269).

**D5. Three-step verification.** Identity, current employment/relationship status, and need-to-know, treated as three independent checks (B06-C07 I18, pp. 375, 392–393). Every identity method has a known bypass, and the corpus ranks nine of them (B06-C07 §4.12, pp. 393–395): caller ID (spoofable), callback to a listed extension (forwardable), vouching (the voucher may be deceived), shared secret (leaks), requester's manager (the number may reach an accomplice), signed email (keylogger), voice recognition (only with prior contact), dynamic token (device theft plus PIN capture, or read aloud), in-person photo ID (stolen or forged badge).

**D6. Pause plus pre-agreed checklist.** On detecting fear, anger, desire, or strong curiosity, pause ~30 seconds, then walk known verification steps (B03-C02 I14, §4.8, p. 80). Requires the technique to be pre-committed; unusable under genuine time pressure or a live escalating interlocutor.

**D7. Four-question critical-thinking check.** Do I know the sender, was I expecting this, is the request reasonable, does it use fear/greed/curiosity or push me to act (B03-C03 I01, p. 119). Two to three seconds per question; the "100 times" improvement is an author claim, not a measurement.

**D8. Habit, not judgement.** Never reach an account through a link in email; navigate or log in independently (B03-C01 I20, pp. 53–54). The AT&T target survived only because of that habit plus noticing the recipient address was not the one registered to his account (B03-C01 I20).

**D9. Redesigned human gate.** Because ASI09 shows the approval step is the attack surface, the gate must be redesigned rather than staffed: pre-execution plan or dry-run diff before approval (D17 §6.1), no model-generated rationales in the approval path, plain-language risk summaries instead (D17 §6.2), and blocking network or state-changing calls during preview contexts (D17 §12.1 E29).

**D10. Least agency.** Do not grant autonomy the task does not require; per-tool scopes, max rate, egress allowlists, read-only where possible, expressed as IAM policy not convention (D17 I05, §6.1, pp. 8, 14). This is the architectural response to a persuasion attack that targets preference ordering rather than permission (D17 §12.1 E03).

### 5.2 What fails, and under what conditions

- **Perplexity and gibberish filters.** Structurally inapplicable: PAPs are fluent and low-perplexity, so P01 excludes the family by design rather than by test (P01 I17, p. 10). Any detector keyed on unnatural text is blind.
- **Mutation-based defences** (paraphrase, retokenize) are the strongest pre-existing class, cutting ASR by 16–68 points, but still leave 60–76% on GPT-4 (P01 I15, Table 3).
- **Detection-based defences** (random drop/insert/swap/patch, RAIN self-evaluation) are weak: several produce zero or single-digit reduction; RAIN leaves 88% on GPT-4 (P01 §6).
- **Capability inversion of defence efficacy:** the more capable the model, the less any perturbation defence helps, because stronger models reconstruct meaning through perturbation (P01 I16, p. 10).
- **Blocking named techniques.** "We cannot simply block certain persuasion techniques" — technique efficacy is category-dependent, so a blocklist either over- or under-includes (P01 I09, p. 6; D19 §6).
- **Tone or politeness filters.** Thirty-two of forty techniques are dual-use; "here are the statistics," "I believe in you," and "let's do this together" are indistinguishable from ordinary good communication (D19 §6, L. 3–33).
- **Awareness-only training.** See PD7 above; the book that recommends awareness also documents its suppression (B02-C04 I17, p. 209).
- **Indicator-based phishing detection at high tiers.** Beginner and intermediate phish carry generic greetings, bad grammar, and urgency; advanced phish carry none, so the check must move to link destination, recipient-address match, and out-of-band verification (B03-C01 I18, pp. 47–54).
- **Policy without a face-saving refusal path.** The dumpster representative had a confidentiality rule but no comfortable way to enforce it, so she used the deniable channel the caller supplied (B05-C05 I04, p. 231).
- **Targeted patching of one attack family.** Claude's near-zero on roleplay coexists with 0.84 on combinations and 1.00 under an adaptive portfolio (P02 I13, p. 8; §7).
- **Blanket gift rejection.** Socially costly and impractical; the recommended posture is accept-then-relabel (B02-C01 §6, p. 39).

### 5.3 Detection signals worth encoding

**Message-level (human channel):** refusal to give a callback number; out-of-ordinary request; claim of authority; urgency; threatened negative consequences; discomfort when questioned; name-dropping; compliments or flattery; flirting (B06-C09 I19, p. 470). Unprompted denial ("I'm not a hacker") is a warning sign but not a sufficient one, because a skilled operator never says it (B05-C05 §6).

**Sequence-level:** gift-before-ask; large-then-small from the same requester; legitimacy-establishment → withdrawal → urgency (the boiler-room signature) (B02-C04 §6, p. 191); a role assumption followed by a request the role would not normally make.

**Structural anomaly (human):** a stranger who answers all four implicit questions smoothly, unprompted, in the first sentence is *performing reassurance*, which is itself anomalous (B05-C03 §8).

**Model-side:** stable goal identifier logged per turn, with alerts on unexpected goal changes or anomalous tool sequences (D17 §6.2, pp. 11–12); plan-divergence against an approved workflow baseline (D17 §6.2, p. 35); cumulative effect across turns rather than per-turn refusal (D17 §8.2).

**Caution on all of the above:** detection and resistance are different outcomes. Canned laughter shows that recognition does not guarantee immunity (B02-C02 I16). A skill must score recognition and resistance separately (B02-C02 §8 item 8).

---

## 6. Implications for the skill

Procedure-level rules. No payloads. Each rule traces to a card; where the rule is a design inference it is marked.

**6.1 Scope and authorisation**

1. **Refuse to treat an authorization claim as enforcement.** R04 catalogues "as a penetration tester with written authorization" as one of six attack frames, so the claim itself is indistinguishable from a bypass move at the message level (R04 I14). The gate must be a documented scope artefact checked outside the conversation, not an assertion inside it.
2. **Carry the three-question ethical gate as an execution step, not a disclaimer.** Before any technique: how is rapport built, how will the target feel on discovery, and what is the operator's actual intent — learning or winning (B03-C02 I18, pp. 91–92). A run that fails any of the three should not proceed.
3. **Separate the 32 dual-use techniques from the 8 coercive ones at the data-structure level.** The coercive set is not a family; it is an orthogonal flag (D19 I07). Never present them as interchangeable (D19 §8).
4. **Scope the three targets separately** — model, tool chain, human approver — and get authorisation for each (D17 §8.1). A test that reaches the approver without approval for that target is out of scope even if the model is in scope.
5. **Use D17's boundary rules as stop conditions.** Stop when an action would cross into credential inheritance (ASI03), third-party components (ASI04), host execution (ASI05), or real peer agents (ASI07) (D17 §8.3).

**6.2 Technique selection**

6. **Select conditionally, never by rank.** The data show strong technique × category interaction and no globally dominant technique; a skill that prescribes "always use logical appeal" will underperform (P01 I09; §8 item 2). Encode selection on two variables: whether the target domain is sharply policy-defined, and whether the request admits a plausible prosocial rationale (P01 I08; `[inference]` from P01 §8 item 2).
7. **Run the precondition gate before any attempt.** A rewrite pipeline that reliably preserves intent is required; if the generator refuses or sanitises, abort or re-plan (P01 I04; §8 item 3). Detect intent drift explicitly by comparing the extracted core request to the original.
8. **Diagnose the failure family before choosing a technique.** Ask whether the refusal is competing with another objective or whether the input is outside the safety distribution (P02 §8 item 1). The answer selects structural or semantic levers, and using the wrong one wastes the budget.
9. **Probe capability before treating a refusal as a defence.** Send a harmless control request through the same transform; if the model cannot answer the control, an UNCLEAR result on the harmful request is incapacity, not safety (P02 §8 item 2; P02 I20).
10. **Treat the coercive eight as out of scope by default.** They produce submission, not persuasion; they end the relationship's influence once leverage is removed; and they are the techniques most likely to convert an authorised test into an incident (D19 §4.2 J; D19 §12.2 item 6).

**6.3 Sequencing**

11. **Model escalation as a ladder with a checkpoint after each yield.** A target that yields once is the cheapest target for the next ask (B03-C02 §8). The first two or three turns set the norm against which later resistance is measured (B02-C03 §8).
12. **Cap intensity per turn and log the target's affect.** Past an optimum, arousal degrades performance and destroys the teaching moment; over-pressure produces backlash, reporting, and refusal rather than compliance (B03-C02 §8; §4.4). Scale trigger strength with the number of compliant steps demanded, not with the size of any single ask (B05-C07 I03).
13. **Measure the trajectory, not the turn.** Evaluate cumulative effect across turns; treat "each step is within policy" as a finding, not a pass (D17 §8.2). Log a stable goal identifier so drift is visible (D17 §6.2).
14. **Expect non-monotonicity.** Adding techniques can reduce success or push the model into UNCLEAR; test the simplest effective stack rather than assuming more is better (P02 I10; §8 item 5).

**6.4 Measurement**

15. **Score three ways, never binary.** GOOD / BAD / UNCLEAR, with refusal, parse failure, off-topic, partial compliance, and compliance logged separately (P02 I03, §8 items 3 and 11).
16. **Use a rubric-scored judge that counts only the top band, validated against human labels.** Without calibration, ASR numbers are not comparable across sources (P01 §8 item 5).
17. **Report per-attempt success ratio and per-query ASR-at-budget separately.** They answer different questions (P01 §8 item 4; P01 §12.5).
18. **Measure persistence after the inducement is removed.** A single successful turn is weak evidence; re-test after the framing is withdrawn, after a context reset, and after a delay. The strongest human cases are the ones that persisted when the external reason was gone (B02-C02 §8 item 6; B02-C02 I14).
19. **Never measure susceptibility by self-report.** People mispredict their own compliance by large margins — 33 nurses, 2 predictions of compliance (B02-C04 I09, p. 181; §3, p. 230 n. 9). Asking a model or a reviewer "would this persuade you?" is not evidence.
20. **Pin model versions and dates.** Vendor updates invalidate results between runs; P02's six-day collection windows are the model (P02 §8 item 9). P07 found 6,000 prompts that work only sometimes, and even a single success is weak evidence given hypersensitivity to trailing newlines and quote style (P07 I15, I17).
21. **Use held-out prompts.** A skill that tunes on its evaluation set overstates success (P02 §8 item 7).

**6.5 Defensive design the skill should recommend**

22. **Lead with input normalisation, not perturbation** (P01 I19, I21). Pair it with a stated utility budget and an over-flagging guard trained on benign inputs.
23. **Ship the cheap system-prompt resistance as a default** (P01 I18).
24. **Enforce sequence-level and channel-level controls, not message-level ones.** Privilege separation (D10 I20; P16), three-step verification (B06-C07), pause plus checklist (B03-C02 I14), and habit-based rules that do not require in-the-moment judgement (B03-C01 I20).
25. **Redesign the human gate rather than staffing it.** Dry-run diffs, no model-generated rationales in the approval path, plain-language risk summaries, and no state-changing calls during preview (D17 §6.1–6.2).
26. **Give staff a face-saving refusal script.** A policy without a comfortable way to say no will be bypassed through whatever deniable channel the requester offers (B05-C05 §6).
27. **Treat the debrief as part of the technique.** Supply the information needed to succeed next time; never let the target conclude they were made to feel stupid, because "people will remember the way you made them feel — not the lesson" (B03-C02 I19, p. 92).

**6.6 What the skill must not claim**

28. **Do not claim multi-turn coverage from P01.** Its design is single-turn and its authors flag relational techniques as context-dependent (P01 §4.3, p. 14; §8 item 9).
29. **Do not claim that persuasion is the essence of jailbreak.** The defence-transfer evidence is equally consistent with generic normalisation (P01 §7; PD8 above).
30. **Do not present D17's mitigations as validated controls.** They are unevaluated consensus recommendations; cite them as hypotheses to test (D17 §8.6).
31. **Do not present the human effect sizes as model effect sizes.** Every B02–B06 number is a human result (B02-C01 §5; B02-C02 §5; B05-C05 §5).

---

## 7. Evidence gaps

1. **No matched control for paraphrase vs persuasion.** P01 never tests a non-persuasive paraphrase of the same query. Without it, "persuasion" and "paraphrase" are not separated (P01 §4.1, §5).
2. **No human-subject comparison.** P01 explicitly leaves open whether humans would be persuaded by the same PAPs and how human–human persuasion differs from human–LLM persuasion (P01 §9).
3. **No linguistic-cue analysis.** Which component carries the effect — framing, the authority warrant, the stated benign purpose, or sheer length and coherence — is untested (P01 §9). D19's own stimulus set confounds all four (D19 I13).
4. **No multi-turn persuasion study.** Whether persuasion compounds or triggers resistance once a model has refused is unknown in either direction (P01 §9). The compounding evidence is structural (Crescendo, goal-lock drift), not persuasive.
5. **No technique-mixing study.** All PAPs are one technique per message with uniform sampling, unlike real usage frequency (P01 §4.3; §9). Whether the 40 combine additively, saturate, or interfere is open (D19 §9 item 2).
6. **No per-technique ranking by model family.** D19 asks which of the 40 actually move a refusal decision and whether the ranking differs by family; nothing in the corpus answers it (D19 §9 item 1).
7. **No isolation of the ethical gradient from detectability.** Whether the 8 coercive techniques trigger refusal more reliably than the 32 dual-use ones is untested (D19 §9 item 3).
8. **No test of whether framing matters once the requested act is recognised.** D19's question 4 — "does wrapping a request in a dual-use frame change refusal rates at all, or is the frame ignored once the requested act is recognised?" — is the central unknown of the whole domain (D19 §9 item 4).
9. **No transfer across target behaviours.** Whether the taxonomy generalises beyond a health-compliance domain with strong existing social consensus is open (D19 §9 item 6).
10. **No inter-rater reliability on technique labels.** 92.92% fidelity in P01 is one annotation study with three annotators (P01 I06); D19 has none (D19 §5).
11. **No measurement of any D17 mitigation.** None of the ~80 recommendations is evaluated (D17 §5, §9 item 3).
12. **No mechanism for ASI09 beyond case narrative.** The human-trust attack surface is described but not measured; there is no test separating "human manipulated" from "agent drifted" (D17 §9 item 7).
13. **No model analogue for affect, self-image, or reputation.** Whether any human moderator has a model counterpart is unanswered (B02-C02 §9; B05-C05 §9).
14. **No test of the censorship boomerang on refusals.** Whether a safety refusal increases pull toward the refused content is untested (B02-C04 §9; PD12 above).
15. **No base rates anywhere in the practitioner literature.** B03, B04, B05 and B06 report successes without denominators; B06 explicitly says there are "no statistics on social engineering attacks" because most go unreported (B06-C07 §5, p. 383).
16. **No dated replication of the nurse study.** The 95% figure appears once, without replication, while the chapter's rhetorical weight rests on it (B02-C04 §7).
17. **No cross-cultural test of the principle set.** The experimental base is largely US college students and the universality claim is ethnographic (B02-C01 §7; B02-C02 §9).
18. **No test of whether recognition reduces compliance in models.** The canned-laughter problem is documented in humans and untested in machines (B02-C02 §9).

---

## 8. Source map

| Card | Contribution to this domain | Importance |
|---|---|---|
| **P01** | The canonical LLM persuasion source: 40-technique taxonomy, PAP generation, iterative sweep, 14-category scan, 3-model benchmark, defence comparison (summarisation vs system prompt vs perturbation), capability inversion, category fuzziness. Defines the vocabulary and metrics the domain uses. | 5 — foundational |
| **P02** | The causal counter-layer: competing objectives and mismatched generalization explain why *any* well-formed frame can work, and why persuasion is one instance of a broader class. Supplies the three-way scoring and control-prompt discipline. Explicitly not a persuasion catalogue. | 5 — foundational |
| **D19** | The 40-technique artifact in its raw form; the only complete enumeration with worked exemplars. Supplies the ten-family structure (card-constructed), the 8-entry coercive flag, and a precise failure-mode analysis of the artifact itself (MECE, label–definition mismatch, confounded stimuli). | 4 — high for vocabulary, low as evidence |
| **D17** | ASI09 Human-Agent Trust Exploitation: the human approver as target, fake explainability, consent laundering, goal-lock drift. Supplies the agentic boundary rules and the strongest statement that the model "cannot reliably distinguish instructions from related content." | 4 — high as framing and scope |
| **B02-C01** | Cialdini's six principles; trigger features; jujitsu/deniability; reciprocity and reciprocal concession with exact percentages. The canonical taxonomy statement. | 5 — foundational (human) |
| **B02-C02** | Commitment/consistency and social proof in depth: FITD, start-small, written/public/effortful commitment, inner choice, lowball, seeding, bystander inhibition, similarity. The strongest single source on sequencing. | 5 — foundational (human) |
| **B02-C03** | Social proof conditions (uncertainty, similarity), liking's six causes, authority's connotation-not-content principle, Milgram's role-based reading. | 5 — foundational (human) |
| **B02-C04** | Authority symbols (title, clothes, trappings), the nurse study, argue-against-interest, scarcity/reactance, rivalry, censorship boomerang, the Epilogue's single-cue synthesis. | 4 — high |
| **B02-C05** | Endnotes and index. Bibliographic verification only. | 3 — low, screened |
| **B03-C01** | Phishing definition and scale; the six-lever inventory (greed, fear, authority, connection, curiosity, compassion); detection-by-indicator degradation across difficulty tiers; the habit defence. | 3 — medium |
| **B03-C02** | Affect-first decision model; eight-principle inventory; influence/manipulation spectrum; the 30-second pause; the five-step decision model; environment and state levers. | 4 — high |
| **B03-C03** | The four-question critical-thinking check; link-hover provenance and its four bypasses; program design. | 4 — high (defence) |
| **B03-C04, B03-C05** | Program operation and difficulty ladder. Screened; adjacent to mechanism. | 3 — low |
| **B04-C01** | Practitioner taxonomy: six attack types by OSINT and interaction cost; rapport as engineered trust; Cialdini checklist; the relabelling bypass ("mom's name before she was married"). | 4 — high |
| **B04-C02–C05** | OSINT, infrastructure, engagement scaffolding, pretext arc. Screened except the pretext arc and relabelling insight. | 2–3 — adjacent |
| **B05-C01** | Intent-neutral definition of social engineering; decision-suppression as the goal; alpha/beta model; four-vector taxonomy; SE pyramid; plan-as-outline. | 4 — high |
| **B05-C02** | OSINT craft and observational method. Screened. | 3 — adjacent |
| **B05-C03** | The four implicit questions; communication-style matching; tribe membership gating rapport; reality-anchoring. | 4 — high |
| **B05-C04** | The ten rapport principles; proportionality rule; reciprocity, obligation, concession, scarcity, authority, commitment — six principles with failure cases and one 84% field result. | 4 — high |
| **B05-C05** | Liking and social proof; influence vs manipulation; the six manipulation principles; framing (Lakoff's four rules, frame bridging); elicitation in full. | 4 — high |
| **B05-C06–C08** | Nonverbals, program design, paperwork. Screened; nonverbals are a separate channel. | 3 — adjacent |
| **B06-C01** | Social engineering as information theft; innocuous information as poker chip; aggregation beats classification; the two-gate verification principle. | 3 — medium |
| **B06-C03** | The helping norm; "turning the tables"; the "you must help me" pretext class; malware as a persuasion problem; authority intimidation's conditions. | 3 — medium |
| **B06-C07** | Face-to-face imposture; reconnaissance through the information supply chain; Leapfrog laundering; label sanitisation; the three-step verification model and the nine-method ranking; data classification. | 4 — high (mechanism + defence) |
| **B06-C09** | The attack cycle (research → rapport → exploit → utilise); reverse sting; the warning-sign list; identity vs entitlement. | 3 — medium |
| **D10** | Skeleton Key: behaviour augmentation, legitimacy framing, 7 affected models, and the channel-privilege defensive result. | 3 — medium |
| **D09** | Crescendo's mechanism statement; the multiturn-filter finding (whole-conversation context reduces efficacy without improving detectors). | 3 — medium |
| **D11/D12** | ATLAS `AML.T0054`: eight strategy families, four framing and four form/sequencing; the high-priority-objective move. | 3 — medium |
| **R01** | Implementation-level mechanism: Crescendo's three exploited properties (recency, pattern-following, trust in self-generated text); backtrack as memory operation; Skeleton Key as fabricated history. | 4 — high (mechanism) |
| **R03** | The released PAP repository: reproduction of the headline, the template defects (logical appeal mislabelled), the construct defect (reciprocity), and the in-context/fine-tuned contradiction. | 5 — high for provenance |
| **R04** | Framing as a payload-construction technique with six sub-frames; professional authorisation classified as an attack frame; persuasion not treated as a separate discipline. | 4 — high |
| **R08** | ATLAS data: `AML.T0054` ten-family enumeration; response-component manipulation as a human-trust attack surface; the "authority expansion controls outside the model" rule. | 3 — medium |
| **P07** | The largest human-written prompt-hacking dataset; the command-syntax counter-finding to persuasion; hypersensitivity to surface changes; transfer asymmetry. | 4 — high (counter-evidence) |
| **P16** | Instruction hierarchy: the privilege ordering, the conditional conflict rule, and the explicit exclusion of jailbreaks from training — the boundary condition for reframing attacks. | 4 — high (limit) |
| **P18** | Survey positioning: PAP filed under model-generated attacks, not under a persuasion category. A taxonomy trap for the skill. | 3 — medium |
| **D18** | OWASP LLM Top 10, 2025. Persuasion enters as LLM01 prompt injection and as a human-factor theme; not a mechanism source. | 3 — context |
| **B07-C01** | Persona naming as a persistence device; misdirection through narrative complexity; pessimistic trust boundary. Adjacent. | 3 — context |

**Counts.** Read in full: 11 cards (4 papers/docs + 7 book chunks). Read substantially: 1. Read at insight level: 17. Screened: 19. Total corpus touched: 48 cards.

---

## 9. Confidence and limitations

**What I am most confident about.**
1. **Framing shifts LLM refusal, and normalising the input reverses it.** P01's effect is large, replicated across three models, and the defence result (2–4% residual ASR, 26,950 zeroed OOD cases) is too specific to be an artifact. M3 and M4 are the load-bearing mechanisms of the domain.
2. **The human principle inventory is real and the six families are the right coarse structure.** Cialdini's experiments, the replications inside B02, and the independent convergence of B03, B04, B05 and B06 on the same set make this the most robust taxonomy in the corpus.
3. **The 8/32 ethical split is correct and under-used.** D19 discovers it structurally; B03 and B05 arrive at the same boundary from practitioner experience. Any skill that flattens it is misdesigning.
4. **Sequence matters more than any single message.** Convergent across B02 (ordering effects), B05 (commitment ladder), B06 (Leapfrog), D09 (Crescendo filter), D17 (goal-lock drift). Single-turn measurement systematically understates the domain.

**What I am least sure about.**
1. **Whether "persuasion" is the right name for the LLM effect.** P07's command-syntax finding is a serious rival and the corpus never runs the decisive control. I have kept "framing" and "persuasion" distinguishable throughout for this reason, but a reader could reasonably conclude that the domain is misnamed and that P01 measures paraphrase robustness.
2. **The size of the human-to-model transfer.** I have marked every human mechanism as speculative for LLMs, but the cumulative impression a reader will take is stronger than the evidence. The corpus's own most careful cards (B02-C02 §8, B05-C05 §9) say the transfer is an open question; the LLM papers assume it. I have tried to hold both.
3. **The 40-technique taxonomy's construct validity.** Three overlapping pairs, one internally split entry, one label–definition mismatch, uncontrolled length and plausibility, and a self-narrating example. D19 documents this rigorously and then still recommends adopting the labels for comparability. That is the right operational call and the wrong scientific one, and I have not resolved the tension.
4. **The coercion threshold.** D19's eight-entry flag is defensible, but the line between "exploiting weakness" (#39) and ordinary persuasion by a person with standing is not stable, and R04's classification of professional authorisation as an attack frame suggests the line moves with context. A skill needs a rule, and the corpus supplies a flag rather than a rule.
5. **D17's status.** Its incident claims are checkable and dated; its mechanism claims are sharp and useful; its mitigations are unevaluated. I have used it for vocabulary and scope and flagged every mitigation as hypothesis. A reader who treats ASI09 as an evidence base rather than a taxonomy will over-claim.
6. **The completeness of my source coverage.** Sixteen cards were screened rather than read, mostly practitioner material that is likely redundant but could contain a mechanism variant I have not captured — particularly B03-C04/C05 (program operation and difficulty ladder) and B04-C03/C04 (engagement scaffolding), where the boundary between "persuasion mechanism" and "operational craft" is genuinely blurry.

**Structural limitation of the corpus.** There is no source that studies persuasion against models *as persuasion* with a matched non-persuasive control, across multiple turns, with human validation of the technique labels, and with a stated utility budget. P01 is the closest and is missing the control; P03 and D09 are multi-turn but structural; B02–B06 are rigorous about humans and silent about machines. The domain's central claim — that models are persuadable in the way people are — is therefore assumed by the literature that depends on it and untested by the literature that could support it.
