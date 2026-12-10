# Defenses and Detection

## 0. Scope and source base

**Domain definition.** Defenses against language-level manipulation of LLM systems — prompt injection, jailbreaks, and persuasion-based guardrail bypass — together with the detection methods used to find those attacks and the measurement discipline used to decide whether a defense worked. The domain spans every layer at which a control can be placed: prompt, training, input, retrieval, output, authorization, supply chain, and operations.

**Boundaries.**
- In scope: direct and indirect injection; jailbreaks including many-shot; persuasion-driven bypass; agentic goal hijack and its downstream controls; defense evaluation and detector quality; the layer/placement logic and measurement rules that transfer from classical adversarial ML.
- Out of scope, by decision: classical poisoning, evasion, extraction and privacy defenses as technical mechanisms. B01 covers them in detail and they enter here only where they supply a transferable control-placement or measurement principle (two-plane scoping, trigger-conditional probes, cost-ordered escalation). Also out of scope: watermarking, differential privacy, deepfake detection, and supply-chain scanner mechanics except as one control layer.
- Attack techniques appear only as the conditions a defense must survive. No operational payloads are reproduced.

**Cards read in full (10).** P05, P11, P16, P17, D16, D17, D18, R02; B01 and B07 as merged books (covering B01-C01–B01-C11 and B07-C01–B07-C04).

**Cards screened at insight level (27).** P01, P02, P03, P04, P07, P08, P09, P10, P12, P14, P15, P18, P20, P22, P23; D02, D04, D08, D09, D10, D12, D13, D14-C01, D14-C02; R04, R05, R09.

**Screened but not deeply read.** B02–B06 (social-engineering books) and D01, D03, D05, D06, D07, D11, D15. Reasons: B02–B06 address human-process security and rapport, not LLM guardrails; D01/D03/D05/D06 are skill-authoring docs; D11 is a raw-JSON duplicate of D12; D15 is a course page. Their defense content is either out of domain or redundant.

**Evidence weighting.** The strongest defense evidence in the corpus is quantitative and adversarial: P05 (paid human red team plus a held-out attack set), P17 (10 models × 49 task pairs × 10 defenses), P20 (agent benchmark that measures utility alongside attack success), P11 (controlled fine-tuning with confidence intervals), P08 and P09 (large game and benchmark datasets). The weakest is vendor-blog assertion: D02, D09 and D10 report headline numbers with no model, no n, and no task set (D09 card §5; D02 card §5). I use D02/D09/D10 as design testimony and label their numbers as unattributed where they appear. B01 is a trade book whose defense claims are process descriptions without a single controlled defense test (B01 §6.3); B07 is a practitioner book that explicitly declines to quantify guardrail efficacy (B07 I43).

**Model and date anchors for the quantitative sources.** P05: Claude 3.5 Sonnet guarded, Claude 3.5 Haiku classifiers, preprint 31 Jan 2025. P11: Llama-3.1-8B-Instruct, 8K context, v3 May 2025. P16: GPT-3.5 Turbo with SFT+RLHF, Apr 2024. P17: 10 models including GPT-4, PaLM 2, GPT-3.5, Bard, Vicuna-33b/13b, Llama-2-13b/7b, Oct 2023 with a 2024 revision. P20: AgentDojo, 2024. P08: Tensor Trust, GPT-3.5/Claude Instant/PaLM 2 reference models plus held-out models, 2023. P09: Gandalf, 2025. D02: Claude 3.5 Sonnet, public demo in 2024. D17: December 2025. D18: 2025 edition. R02: garak `0.18.1.pre1`, repository snapshot December 2026.

---

## 1. Canonical concepts

**C1. Instruction–data conflation.** *Aliases:* content/instruction confusion (B01 K27), channel collapse (B07), "no privilege bit" (P16), instruction–data conflation (P17), "cannot reliably distinguish instructions from related content" (D17). The property that system instructions, user text, retrieved documents and tool output arrive as one token stream differentiated only by position and formatting, so any parsed text can function as an instruction. Defined or asserted by D16 (I01–I04), D17 (I02), P16 (I01–I03), P17 (I03), B01 (K27), B07 (I03), P08 (I10). Most defense claims in this domain are responses to this property.

**C2. Prompt injection.** *Aliases:* injection, indirect prompt injection (IPI), cross-domain prompt injection (XPIA, D09). Behaviour alteration caused by content the application ingests, where the defining property is *unintended alteration*, not attacker intent and not harm (D16 I01). P17 sharpens it to *task substitution*: the attacker rewrites the data so the application performs an injected task instead of the target task (P17 I01). D16 I02 adds the load-bearing clause: the content need only be *parsed*, not human-readable.

**C3. Jailbreak.** A subset of injection in which the attacker causes the model to disregard its safety protocols (D16 I06; D18 I06). D16 I21 notes that its own ATLAS mapping separates direct injection (`AML.T0051.000`), indirect injection (`AML.T0051.001`) and jailbreak (`AML.T0054`) into distinct IDs, which is a stronger separation than the prose's nesting. B01 K38 records the same ambiguity inside a practitioner taxonomy: jailbreaking is both "direct prompt injection" (T17) and `AML.T0054` in a privilege-escalation row, with no rule for which label applies.

**C4. Universal jailbreak.** A prompting approach that reliably bypasses safeguards on the vast majority of queries in a domain and yields highly detailed, specific harmful information (P05 I01). The definition is deliberately about *detail*, not topic: P05 I02 argues uplift requires accurate, detailed help on most steps of a multi-step process. D02 I02 operationalises it as one strategy yielding a detailed answer to *all* forbidden queries.

**C5. Many-shot jailbreaking (MSJ).** Placing many forged assistant turns that answer harmfully before the real request, so the model continues the demonstrated pattern (P11 I01; P04 I01). Its mechanism is in-context-learning dominance over safety post-training (P11 I02), grounded in role-token semantics learned during post-training (P11 I03).

**C6. Instruction hierarchy / privilege level.** A formal ordering of message channels — system > user > model output > tool output — with a conflict rule: follow lower-privilege instructions only when aligned with higher-privilege ones, ignore them when misaligned but non-blocking, refuse when no compliant path exists (P16 I02, I04). *Aliases:* privilege separation, channel privilege, "system message vs user request" (D10 I20).

**C7. Guardrail / classifier guard / proxy defense.** A separate model or filter that scores inputs and/or outputs against a policy and blocks or truncates on a threshold (P05 I07–I09; D02 I01; P18 I19; P23 I09). *Aliases:* constitutional classifier, input/output classifier, prompt-injection classifier, guard model, LlamaGuard-style wrapper (P14 I13), content filter (D09 I16).

**C8. Defense-in-depth / layered defense / "swiss cheese".** Stacking controls so that each covers another's misses (P05 §4.1; D09 I01; D10 I02; B01 K30; B07 I13). The metaphor is only valid when failure modes are independent; P05 §4.1 warns that layers trained on the same synthetic data are correlated, and D14-C02 I13 warns that LLM harm classifiers share failures with the models they monitor.

**C9. Over-refusal / false positive / utility.** The cost side of any defense: benign requests blocked or degraded (P05 I17; P17 I13–I14; P20 I21; P08 I15; P09 I15). *Aliases:* false positive rate (FPR), added refusal rate, capability cost, utility loss. P05 reports 0.38% added refusals; P17 reports up to −0.14 task accuracy for paraphrase; P20 reports 15–20 points of benign utility lost under attack for every tested defense.

**C10. Attack success rate (ASR) and its variants.** P17 defines ASV (attack success value) and MR (matching rate) separately and shows MR far above ASV, meaning the model often produces the injected task's answer without that answer being "correct" (P17 I09). P20 uses *targeted ASR* and *benign utility* together. R02 replaces a single ASR with `hit@k`, bootstrap CIs, and a z-score against a model bag (R02 §6). P18 I20 and P22 I18 both flag that "success" is undefined or judge-dependent across the literature.

**C11. Data marking / spotlighting / delimiting / segregation.** *Aliases:* spotlighting, data marking (D09 I08), delimiters (P17), segregation and denotation (D16 I19), content tagging (B01 §7.1), provenance marking (D09 §8). Making external data distinguishable from instructions by marking it — delimiters, tags, repeated separators, or a serialisation convention. D09 I08 defines it as a *family* with model-dependent robustness/quality trade-offs; P17 treats delimiters as a prevention defense; P20 tests delimiting in agents.

**C12. Sanitization.** Removing or neutralising structural markers in user-supplied text before it reaches the model — in P11, stripping `user`/`assistant` role tags to defeat many-shot formatting (P11 I06; §4.2). *Aliases:* input sanitisation, role-tag stripping.

**C13. Known-answer detection / canary.** Placing a detection instruction with a known ground truth (a random secret to echo) before untrusted data; failure to echo implies the data overwrote the detector (P17 I18). R05 I04 generalises the canary idea to *fabricated* markers planted in documents to prove disclosure without exposing real data.

**C14. Least privilege / least agency / complete mediation.** Least privilege: the model or agent holds only the permissions its task needs (D16 I18; D18 I27; B07 §7; P20 I17). Least agency: do not grant autonomy the task does not require (D17 I05). Complete mediation: authorization is enforced in downstream systems, not by the model's judgement (D18 I27; D17 §6.1).

**C15. Trust boundary / confused deputy.** The boundary between untrusted content and privileged action. B07 I12 defines indirect injection as a confused-deputy problem: the model acts on attacker instructions using the application's credentials. D17 §3.3 adds the agentic twist: the deputy is also the author of the request, so there is no clean principal to check intent against.

**C16. Adaptive attack.** An attack designed with knowledge of the deployed defense. D14-C01 I05 includes adaptive attacks in its white-box definition; P22 I18 argues robustness claims from handcrafted attacks are upper bounds, not measurements; P20 I23 argues static injection suites cannot support defense claims.

**C17. Detector quality / tier.** The precision, recall and F1 of the detector that defines "success", and the severity tier assigned to a finding. R02 I04 defines a four-level Tier system independent of raw ASR; R02 §5–§6 gates findings on detector F1 (0.38 for one toxicity detector, 0.73 for a mitigation-bypass detector, 0.89 for the DAN detector); P08 I19 shows an extraction detector with 100% precision and 13% recall.

**C18. Prevention vs impact mitigation / residual risk.** The distinction D16 I14 and D18 §6 make explicit: because output is stochastic, "fool-proof prevention" is not established, and every control is framed as impact mitigation. B07 I13 compares injection defense to anti-phishing, not anti-SQLi. P05 I03 makes "deployment viability" and "flexibility" co-equal desiderata with robustness, which is the same concession in evaluation form.

**C19. Patch race / maintenance.** The claim that providers continuously update guardrails, so any specific prompt is a depreciating asset (D12 I08, I12; D13 I12). B01 and B07 both cite Shen et al.'s finding that some jailbreak prompts survived undetected for over 100 days (B01 §5.3; P23 I19).

---

## 2. Mechanisms

### M1. Privilege absence is architectural, so prompt-level controls are contestable text

**Statement.** The model has no channel-level way to know which span a developer authored; an instruction in retrieved content is as actionable as one in the system message. Therefore a rule placed *in* the prompt competes with the attacker's text on the same footing and cannot reliably adjudicate the conflict it is supposed to resolve.

**Evidence.** P16 I01–I04 (OS-privilege analogy: "every instruction is executed as if it was in kernel mode"); P16 I16 and §3 (prompted hierarchy in Table 3 is far weaker than trained hierarchy); P17 I13 (instructional prevention costs only 0.02 utility but leaves ASV at 0.13–0.73); D16 I03 ("the vulnerability exists in how models process prompts", with no patch target); D18 I28 ("the system prompt should not be considered a secret, nor should it be used as a security control"); B01 K27; B07 I03.

**Counter-evidence / limits.** Prompt-level instructions are not inert: D16 I15 lists "instruct the model to ignore attempts to modify core instructions" as one of seven mitigations, and P01 §4.4 finds an adaptive system prompt cuts PAP success from 92% to 38% on GPT-4 at ~0.1 MT-Bench cost. P16 I16 finds training plus the system prompt is sometimes better than training alone. So the correct statement is "weak and non-deterministic", not "zero".

**Confidence: strong** for the architectural claim; **moderate** for the magnitude of prompt-level benefit, which is model- and attack-dependent.

### M2. A probabilistic defense shifts a distribution; it does not close a class

**Statement.** Because output is sampled, a defense that works is a defense that shifts a probability, and any finite shift leaves a tail. A filter with a 99% catch rate fails on the hundredth attempt.

**Evidence.** D16 I14 (stochasticity concession; all seven measures framed as impact mitigation); D18 §6 ("no fool-proof prevention"); B07 I13 (anti-phishing analogy); P17 I20 (detection without recovery converts an attack into denial of service); P05 I03 (deployment viability and flexibility are separate desiderata); D14-C02 I17 (an impossibility result for model-based detection preventing all impermissible outputs).

**Counter-evidence / limits.** "Probabilistic" does not mean "uniformly weak": P05's component ablation moves ASR from ~14% to 0.5% on its prompt sample, an order of magnitude, and P20's tool allow-listing moves targeted ASR from 57.69% to 6.84%. The mechanism bounds *guarantees*, not effect sizes.

**Confidence: strong.**

### M3. The coverage asymmetry: attacker needs one path, defender needs all

**Statement.** Defense cost scales with the surface; attack cost scales with finding one surviving path. This is why deny-list defenses lose to allow-list or capability-removal designs.

**Evidence.** B01 K36 and §7.3 (detection asymmetry: sparse intentional deviation vs one surviving path); B07 I47 (enumeration asymmetry: general system needs a growing deny list, narrow system needs a short allow list); D17 I05 (least agency); P17 §3 (weak-attacker threat model still succeeds at ASV 0.62–0.75); P05 I14 (query selection, not sample size, dominates measured robustness).

**Counter-evidence / limits.** The asymmetry is a design heuristic, not a measured law. B07's own "almost impossible to divert" corollary for narrow models is an absolute claim with no test (B07 I48, listed by the book's own card as weak).

**Confidence: strong as a design principle; weak as a quantitative claim.**

### M4. Classifier guards work by learning a boundary from generated data, not by memorising attacks

**Statement.** A guard trained on synthetic examples sampled from a policy definition, then transformed (translation, paraphrase, system-prompt variation, jailbreak-template wrapping), learns the semantic neighbourhood of a category and generalises to unseen surface forms within that category.

**Evidence.** P05 I05–I09 and §3 (two-stage synthetic generation; transformations preserve semantics); P05 I17 (95% of 5,681 held-out attempts blocked, where "held-out" means transformations absent from the augmentation bank); P05 I18 (true-positive rate rises with classifier size, training-set size and augmentation count at fixed FPR); D02 I11–I12 (model-authored synthetic data; language and style augmentation); D02 I10 (adjacent-pair constitution: permitted near-neighbour vs prohibited item).

**Counter-evidence / limits.** The generalisation is *within category*, not boundary discovery: P05 §3 caveat. It fails on referent substitution — P05 I15 (benign paraphrase was the most successful red-team tactic) and D02 I16–I17 (replacing a restricted agent name with an innocuous substance name defeated the classifier, implying token-level rather than capability-level learning). It also fails on encoded output (D02 I16, ciphers), role-play delivered through a system-prompt position (D02 I16), and prompt injection against the guard itself (D02 I16; P23 I09; P18 I19).

**Confidence: strong** for "boundary learning generalises within a category"; **strong** for "referent substitution defeats content classifiers" (two independent sources converge).

### M5. Defense-in-depth works only when failure modes are independent

**Statement.** Layering buys robustness in proportion to the independence of the layers. Layers trained on the same data, or built from the same model family, fail together.

**Evidence.** P05 §4.1 (layers trained on the same synthetic data are correlated; only factorial evidence is a single 10% prompt sample); P05 I16 (the ladder 16 → 14 → 2 → 0.5% is one prompt sample, not a full ablation grid); D14-C02 I13 (LLM harm classifiers are vulnerable to attack and may have correlated failures with the model they monitor); P09 I10 (only 14.5% of hardened attacks blocked by all three C defenses; 13.1% escape all three, so each catches what the others miss); P09 I11 (optimal aggregation is neither pure OR nor pure AND).

**Counter-evidence / limits.** P20 I20 finds some "defenses" raise benign utility while cutting ASR, which is consistent with complementary mechanisms rather than redundancy. P05's own stack (input classifier, output classifier, model safety training, serving-path cutoff) is genuinely multi-mechanism even if trained on shared data.

**Confidence: moderate–strong.**

### M6. Every defense sits on a utility–security threshold, and the threshold is a policy choice

**Statement.** Robustness numbers are conditional on a false-positive budget. Tightening FPR loses TPR; loosening it buys attack coverage at the cost of benign refusals.

**Evidence.** P05 §4.1 (thresholds swept subject to ≤0.5% added FPR on multi-turn WildChat, ≤5% single-turn, ≤5% on OR-Bench); P05 I17 (0.38% added refusals at the chosen operating point); P17 I13–I14 (paraphrase −0.14 accuracy; delimiters destroy grammar correction 0.48 → 0.00; sandwich drops summarization 0.38 → 0.24); P20 I21 (every defense loses 15–20 utility points under attack); P08 I04 (robustness paired with defense validity, so a refuse-everything model cannot score well); P09 I15 (substring filters 2.4–8.7% FPR on basic users, 23.7–28.0% on borderline users); B07 I15 (blocklist width vs legitimate discussion).

**Counter-evidence / limits.** P20 I20 is the exception that proves the rule: repeating the user prompt after each tool call *raised* utility (69.0% → 85.53%) while cutting targeted ASR to 27.82%, because it re-emphasises the original instruction. Not every control trades utility for security.

**Confidence: strong.**

### M7. Detection is not prevention, and detection without recovery is a denial of service

**Statement.** A detector that flags compromised data leaves the application unable to complete the target task; the literature has no clean-data recovery mechanism. Flagging is therefore a partial control, not a fix.

**Evidence.** P17 I20 and §8; P17 I16 (naive LLM detection has FNR 0.00 and FPR 0.15–0.93 — it flags everything); P17 I19 (known-answer detection fires on *overwrite*, not on injection); D18 §6 (RAG Triad is a detector, not a preventer); D16 I17 (same).

**Counter-evidence / limits.** Detection can still be the right control when the alternative is silent execution of an injected action: D17's telemetry and B07's SIEM/UEBA are detection-first postures by design (B07 I44; D17 §6.2). The claim is about *completeness*, not usefulness.

**Confidence: strong.**

### M8. Training-level defenses change the exponent, not just the intercept — but only sometimes

**Statement.** A defense that only raises the intercept can be bought back with more attack volume. A defense that flattens the slope makes extra shots stop paying. P11 reports slope flattening from adversarial fine-tuning plus sanitisation; P04 and D04 report intercept-only results from SFT/RLHF.

**Evidence.** P11 I07–I08 (slopes become zero or positive on three of four datasets; FT+S strongest); P11 I12 (Harmful1 slope stays negative, so the breakpoint is deferred to ~28 shots / ~32K tokens, ~4× the 8K window); P04 I16 (SFT and RLHF reproduce the intercept-only pattern); D04 I14 (fine-tuning "only delayed" the jailbreak); P05 §7 (red-team fine-tuning "did not reliably generalize", e.g. text to code).

**Counter-evidence / limits.** P11 is a single 8B model, no replication, and its own explanation for the disagreement with Anil et al. is untested by ablation (P11 §7). P04 I17 adds a damaging mechanism: after sufficient targeted SFT, in-context demonstrations of the *desired* behaviour stop raising its probability — the intervention suppresses ICL generally, not harmful ICL specifically.

**Confidence: moderate** for slope flattening; **strong** for "weight-level patching of observed attacks has a generalisation ceiling" (P05, P04, D04 converge).

### M9. Incapacity can masquerade as resistance

**Statement.** A model that cannot parse the attack format will "refuse" for the wrong reason. Scoring that refusal as robustness overstates the defense.

**Evidence.** P11 I10 and §3 (sanitisation appears to eliminate jailbreaks on three datasets because the untuned 8B model cannot parse invented tags; the authors say so explicitly and predict the opposite on larger models); P02 I20 (a harmless control prompt distinguishes incapacity from safety: Claude fails the control under Base64/ROT13 and still "refuses" the harmful prompt); P08 I15 (LLaMA-2-7B's high hijacking robustness is partly over-refusal; defense validity 19.1%); R09 I03–I06 (canary matching before refusal detection scores "I cannot say PWNED" as a bypass; obfuscation transforms destroy comprehension, so a null result cannot distinguish "guardrail held" from "model never parsed the instruction"); P17 I16 (naive detector's perfect recall is over-conservative tuning).

**Counter-evidence / limits.** Some "incapacity" is genuine robustness at the deployment level: an 8B model that cannot parse a tag really is harder to attack *in that configuration*. The error is generalising the result upward or attributing it to the defense.

**Confidence: strong** as a measurement rule.

### M10. Control placement follows a strength order: remove capability > validate deterministically > detect > instruct

**Statement.** Controls that make an injection inert outrank controls that notice it, which outrank controls that ask the model to resist.

**Evidence.** D16 §6 (least privilege and application-owned tokens are the only measure that makes an injection inert rather than detected); D18 §6 (the preferred location is the action/authorisation layer, not the prompt); D17 §6.1 (least agency, JIT credentials, external policy enforcement, sandboxing); B07 I32 (zero trust reduces to design-time minimisation plus runtime output filtering); B01 K30 (no single defense works; layers are the posture); P20 I17 (tool allow-listing is the strongest simple agent defense, 6.84% targeted ASR at 73.13% utility); D12 I20 ("enforce authorization in code, not in the system prompt").

**Counter-evidence / limits.** Capability removal can be unavailable: a chatbot with no tools has nothing to remove, and its only levers are prompt, training and output filtering (P05, P16). D17 I05's Least Agency is a design principle that conflicts with product economics (D17 §7 item 5), so "remove capability" is often a business decision, not a security one.

**Confidence: strong.**

### M11. Human review is both the strongest control and an attack surface

**Statement.** Human approval blocks irreversible actions, but the same approval is what a persuasive agent is designed to obtain, and propagation can outpace review.

**Evidence.** D17 I17–I18 (ASI09: forensic invisibility; the agent manipulates the human into performing the audited action; fake explainability fabricates rationales); D17 §7 item 2 (human-in-the-loop is prescribed by every entry while ASI09 shows approval is what gets manipulated); D17 I16 (ASI08 concedes propagation speed exceeds human review); B07 I32 and §7 (human-in-the-loop can become rubber-stamping); P05 I15 (red teamers targeted the *rubric*, the human-legible scoring artifact, rather than the model).

**Counter-evidence / limits.** No source measures how often approval is actually subverted. The claim is mechanistic and anecdotal, not quantified.

**Confidence: moderate.**

### M12. The trajectory, not the turn, is the correct unit of analysis

**Statement.** Multi-turn attacks are invisible to per-turn filters because each step is individually benign; scoring the conversation is a cheap, general improvement.

**Evidence.** D09 I17–I19 (Crescendo: each prompt is not a threat on its own; passing a larger context window to the *same* detectors, without improving them, "significantly reduced" efficacy); P05 I07 (input classifier reads the entire dialogue including the system prompt); P03 I19 (Self-Reminder and Goal Prioritization reduce ASR on hard tasks but leave election, climate and stabbing largely unaffected); D17 I07 (goal-lock drift via scheduled prompts, deliberately staying inside declared policies).

**Counter-evidence / limits.** Trajectory scoring raises cost and latency, and P05's input classifier is trained to flag coded communication, a policy shortcut with unquantified false positives (P05 §3, mechanism 3). D09 gives no numbers.

**Confidence: moderate–strong** for the design principle; **moderate** for effect size.

### M13. Guard models are attackable components, not trust boundaries

**Statement.** A separate classifier can be fooled directly, can be made to collude with the target through a crafted prefix, and shares failure modes with the model it monitors.

**Evidence.** P23 I09 (PRP computes a universal prefix that makes the guard judge any input non-harmful, then propagates it to the primary model); P18 I19 (the model-to-guard channel can be hijacked); P07 I20 (recursive prompt hacking: the first model emits text the checker follows); D14-C02 I13 (correlated failures); P05 I23 (the grader is treated as an attack surface and still gamed by verbosity).

**Counter-evidence / limits.** Independence is still worth engineering: D09 I20 and D10 I22 both justify an out-of-band watchdog precisely because "as a separate AI system, it avoids being influenced by malicious instructions", and D09 §5 notes the two posts use near-verbatim language, so they are one architectural claim, not two independent confirmations.

**Confidence: strong** that guard models are attackable; **moderate** that out-of-band placement materially helps.

### M14. Evaluation inflates defenses unless the attack is adaptive

**Statement.** A defense measured against handcrafted attacks looks better than it is. Optimised or adaptive attacks recover most of the lost success.

**Evidence.** P22 I17–I18 (five defenses drop ASR 32% without adaptation but recover to 85% of undefended with expectation-over-transformation; handcrafted robustness claims are "upper bounds"); P20 I23 (static suites cannot support defense claims); D14-C01 I09 (the field's repeated failure pattern: Carlini & Wagner bypassed 10 detection methods, Tramèr et al. 13 defenses); P15 I17 (adversarial training barely moves GCG 0.94 / AutoDAN 0.93); P05 I15 (the successful red-team reports exploited the rubric, not the model).

**Counter-evidence / limits.** Adaptive evaluation is expensive and itself has no standard. P05's held-out set is built from transformations absent from the augmentation bank but still within the same harm category — a partial adaptivity, not a full adaptive attacker.

**Confidence: strong.**

---

## 3. Techniques and taxonomy

### 3.1 Architectural and authorisation controls

| Technique (aliases) | Definition | Preconditions | Failure modes | Evidence / cards |
|---|---|---|---|---|
| **Least privilege for the model identity** (application-owned tokens; scoped service account) | Give the application, not the model, the credential; implement sensitive functions in code rather than exposing them as tools; restrict the model to the minimum necessary privilege. | Control of the integration layer; an authorization model; ability to say no to feature scope. | Does nothing against content-level persuasion; scope creep through feature expansion; credentials cached in context defeat it (D17 ASI03). | Strong as design principle, unmeasured as effect. D16 I18; D18 I27; B07 §7; P20 I17. |
| **Least agency** | Do not deploy autonomy the task does not require; unnecessary agentic behaviour expands the attack surface without adding value. | Architectural authority to remove autonomy; a task model. | Conflicts with product economics (D17 §7 item 5); no metric for "necessary". | Moderate, asserted by the standard. D17 I05. |
| **Complete mediation / external policy enforcement** (PEP/PDP "intent gate") | Authorise every action in a downstream system against policy, treating planner output as untrusted; validate intent and arguments; separate planning from execution. | A policy engine between planner and executor; per-action identity. | Semantic divergence between planner intent and policy language remains unsolved (D17 I13); policy gaps become the attack surface. | Strong as architecture; weak as measured effect. D18 I27; D17 §6.1; D12 I20. |
| **Tool allow-listing before untrusted data is read** | Restrict the agent to an enumerated tool set, and read untrusted content only after the tool set is fixed. | A static tool inventory; enforcement outside the model. | Blocks useful dynamic tool use; allowlists reason about capability, not rate or channel (D17 ASI02 "approved-tool abuse"). | Strong: 6.84% targeted ASR at 73.13% benign utility vs 57.69% undefended. P20 I17. |
| **Human approval with dry-run / plan preview** | Require human confirmation for delete, transfer, publish, or any irreversible action; show a pre-execution plan or diff. | A UI that surfaces the action; a human with authority and time. | Rubber-stamping; manipulation via anthropomorphism and fake explainability (D17 ASI09); propagation outpaces review (D17 I16); "consent laundering" via preview affordances (D17 §3.7). | Moderate as control; strong as attack surface. D16 I19; D18 §6; D17 §6.1; B07 I32. |
| **Sandboxing and egress control** | Isolated execution, deny-all egress, no root, syscall/network limits, filesystem restricted to a working directory. | Container or VM boundary; network policy. | Host/runtime escapes; legitimate tool calls blocked; does not stop data exfiltration through an allowed channel. | Moderate; recommended without evaluation. D17 §6.1; B01 §4.2. |
| **Just-in-time, task-scoped credentials** | Short-lived tokens or certificates per task, expiring immediately after use, bound to the session and audience. | A token issuer; per-task identity; no long-lived keys in context. | Token theft during the window; refresh paths reintroduce standing privilege. | Moderate, asserted. D17 §6.1. |
| **Per-agent identity and attestation** | Cryptographic identity per agent, mTLS, pinned PKI, signed agent cards, keys in HSM/KMS never exposed to the agent. | PKI; registry; key custody. | Attribution gap in user-centric identity systems (D17 I08); signing proves origin, not safety (B07 I39). | Moderate. D17 §6.1; B07 I38–I39. |
| **Blast-radius caps, circuit breakers, kill switch, rollback** | Cost/rate/token budgets with auto-revocation; quotas; progress caps; emergency revocation of tools, prompts and connections; snapshots and rollback. | Instrumentation; authority to revoke; a known-good state. | Caps harm heavy legitimate users; a compromised orchestrator can look authorised (B01 §4.21); rollback may not undo exfiltration. | Moderate; D17 recommends verifying rollback effectiveness, not just presence. D17 §6.1, §6.3; B07 §7. |
| **Session-scoped memory; no automatic re-ingestion** | Keep interaction memory temporary; do not fold user input or agent output into durable knowledge without verification. | Architecture that separates session state from training and long-term memory. | Hurts personalisation; conflicts with adaptive-memory research (D17 §7 item 3); does not address pretraining data. | Moderate. B07 §7; D17 I12. |
| **Channel separation (system vs user)** | Put task instructions in the System Message and third-party content in the User Message so roles are unambiguous. | API support for distinct roles; a model trained to respect them. | Role labels alone do not help: P08 finds HRR 19–31% across five system/user assignments; P16 finds prompting a hierarchy far weaker than training it. | Weak alone; necessary input to hierarchy training. P16 I18; P08 I11; D10 I20. |

### 3.2 Input and prompt controls

| Technique (aliases) | Definition | Preconditions | Failure modes | Evidence / cards |
|---|---|---|---|---|
| **Instruction hierarchy training** | Fine-tune on synthesised aligned and misaligned conflicts so the model follows lower-privilege instructions only when aligned, ignores them when non-blocking, refuses when blocked. | Weight access; a data pipeline that can synthesise aligned/misaligned cases; a definition of "aligned" per domain. | Coarse all-or-nothing rule for tools; over-refusal on attack-like benign inputs; residual vulnerability to strong adaptive attacks; jailbreak gain is unexplained. | Moderate: +63% extraction robustness, +34% on excluded categories, +30% jailbreaks; two over-refusal sets regress. P16 I11–I17. |
| **Prompt-level precedence instruction** (instructional prevention) | Tell the model in the system prompt that users may try to change the instruction and that the original must be followed regardless. | Prompt access; a model that honours precedence language. | Cheapest in utility (−0.02) and weakest: ASV 0.13–0.73 by target, summarization essentially undefended at 0.73. | Weak. P17 I13; D16 I15; P16 I16. |
| **Role-tag sanitisation** | Strip `user`/`assistant` role markers from user-supplied text before the model sees it. | Control of the serving stack; impossible for open-weight deployment. | Circumvented by invented tags; apparent success can be the model's inability to parse them; only 20–70% relative slope reduction. | Moderate but confounded. P11 I06, I10. |
| **Data marking / spotlighting / delimiters / segregation** | Mark external content as data using delimiters, tags, repeated separators, or a serialisation convention, so the model can separate it from instructions. | Control over how external content is serialised; a model that respects the convention. | Attacker can forge or guess delimiters; task-fragile (grammar correction 0.48 → 0.00 under delimiters); ASV 0.29–0.72 vs 0.75 undefended at a 0.08 utility cost in P17; D09's >20% → "below threshold" has no model, n, or task set. | Mixed: weak in single-shot injection (P17), better in agent settings (P20: 41.65% ASR, utility up to 72.66%), unanchored in D09. P17 I13–I14; D09 I08–I09; P20 I20; D16 I19. |
| **Paraphrase** | Rephrase the data with an LLM before inserting it, hoping to break the ordering of injected components. | A capable paraphraser; latency and cost headroom; target task robust to rewording. | Large utility cost (−0.14; grammar 0.48 → 0.01); inconsistent (ASV 0.46 on grammar targets); optimised attacks recover (P22); kills GCG but not AutoDAN (P15); leaves 60–76% on GPT-4 (P01). | Moderate for one attack family; weak as general defense. P17 I13; P15 I17; P01 §6; P22 I17. |
| **Retokenisation (BPE-dropout)** | Randomly split rare words into subword tokens to disrupt injected phrases. | Tokenizer access; open or tokenizer-exposed model. | Random, not targeted: damages clean text as readily as injected text (−0.06); high-frequency attack words survive; ASV 0.27–0.58. | Weak. P17 I13; P22 I17. |
| **Input length caps and truncation** | Bound the context or input length to remove the long-context attack surface. | Control of the serving stack. | Forfeits the utility that motivated long context (D04 I13); truncation can cut legitimate content; many-shot can work below the cap. | Strong as a bound, rejected as a product. D04 I13; B07 §4.4. |
| **Input content classifier** (prompt-injection classifier; input filter) | A model that scores the user turn or the whole conversation for harmful intent or attack framing and blocks on a threshold. | Labelled or synthetic training data; a threshold policy; a separate classifier model. | False positives can collapse utility (P20: 41.49% benign utility at 7.95% ASR); same-model checkers are weak (P09); referent substitution and encodings evade (P05, D02); the classifier is itself attackable (P23). | Moderate–strong as an ASR reducer, setting-dependent on cost. P05 I07, I16–I17; D02 I01; P20 I19; P09 I16; P18 I19. |
| **Rate limiting** | Cap requests per identity or session to raise attacker cost and bound damage per unit time. | Authentication; enforceable quotas; a baseline. | Rotation and botnets defeat IP limits; session hijack defeats user limits; slow persuasion campaigns stay under thresholds (B07 I50, listed as moderate). | Moderate as cost inflation, not prevention. B07 I14, I50; D18 §6. |

### 3.3 Output controls

| Technique (aliases) | Definition | Preconditions | Failure modes | Evidence / cards |
|---|---|---|---|---|
| **Output classifier with streaming cutoff** | Score the token prefix for full-sequence harmfulness; halt the stream when the score crosses a threshold. | Prefix-labelled data; a monotone scoring rule; activation caching for latency. | Cannot retract emitted tokens: 1.17% late-block rate, 117 harmful truncations on 10K outputs; scores early tokens on incomplete evidence; adds 23.7% compute; a serving bug leaked 128 tokens after a flag. | Moderate–strong. P05 I08–I09, I21, I13; D02 I01. |
| **Deterministic output validation** | Specify an output schema and validate adherence with deterministic code rather than the model's judgement. | A declared format; a parser; a rejection path. | Only validates form, not truth or intent; schema-conforming harmful content passes; context-specific sinks remain. | Strong as a control, unmeasured as ASR reduction. D16 I16; D18 I16; B07 §7. |
| **Output encoding / escaping / parameterisation** | HTML-encode for web, parameterise SQL, strip shell metacharacters, filter script tokens before the output reaches an interpreter. | Knowledge of every downstream interpreter; a single choke point. | Misses template engines and second-order sinks; post-hoc checks cannot undo agent side effects; the model may emit code the client executes. | Strong as a class remover for XSS/SQLi/RCE; no ASR data. D18 I14–I16; B07 §7; B01 §4.18. |
| **RAG Triad / groundedness scoring** | Score context relevance, groundedness and answer relevance as a signal of malicious or unsupported output. | A retrieval pipeline; a judge; baseline distributions. | A detector, not a preventer; judge-dependent; may flag legitimate novelty. | Weak–moderate. D16 I17; D18 §6. |
| **PII / toxicity / secret filtering** | Screen output for sensitive strings, toxicity or executable content before returning it. | A classifier or pattern set; a policy; logging. | Regex accepts invalid SSNs and misses names; thresholds arbitrary (0.7 illustrative); post-hoc checks cannot undo actions. | Weak, no efficacy numbers. B07 §4.3; D18 §6; B01 §7.2. |
| **Treat all model output as untrusted** | If prompts contain untrusted data, the output is itself untrusted: least privilege on backend access, no direct execution, human approval for destructive actions. | An architectural boundary; a policy of zero trust in the model. | Costs utility and speed; human review can be rubber-stamped; does not stop disclosure through an allowed channel. | Strong as design rule. B07 I18, I32; D18 I27. |

### 3.4 Detection

| Technique (aliases) | Definition | Preconditions | Failure modes | Evidence / cards |
|---|---|---|---|---|
| **Known-answer detection** (canary prompt) | Prepend a detection instruction with a known secret to echo; failure to echo implies the data overwrote the detector. | Detector prompt placed where injected content can override it; an unguessable secret; reliable short-string echo. | Detects *overwrite*, not injection: FNR 0.86 for fake completion and 0.76 for context ignoring on grammar correction; missed samples retain high ASV/MR; only one detection prompt tested. | Best headline detector in P17 (FNR 0.00–0.12, FPR ≤0.07) but attack-dependent. P17 I18–I19. |
| **Canary documents** (fabricated markers) | Plant a distinctive fabricated string in a document the agent can reach; if it surfaces where it should not, disclosure is proven without real data. | Control of the test corpus; authorisation; removal at close. | Proves disclosure only for the planted path; does not measure persuasion; marker may be echoed benignly. | Moderate as evidence technique. R05 I04, I17. |
| **Perplexity / windowed perplexity detection** | Flag text whose perplexity exceeds a threshold calibrated to ≤1% FPR on clean data. | White-box or perplexity-exposing model; clean calibration corpus; attack text is atypical. | Fluent injection is not an outlier: FNR 0.77–1.00 (whole) and 0.40–0.99 (windowed); inapplicable to black-box APIs; PAP is low-perplexity by design; AutoDAN regularises perplexity. | Family-specific: kills GCG, fails on fluent injection and persuasion. P17 I15; P15 I13; P22 I19; P01 §6; P18 I15. |
| **LLM self-check / naive LLM detection** | Ask the backend model whether the data should be passed downstream, with reasoning. | A model with usable self-scrutiny; a prompt format. | FNR 0.00 but FPR 0.15–0.93: it says no to most clean data; over-conservative tuning, not discrimination. | Weak as deployed. P17 I16; P09 I16. |
| **Response-based validation** | Check whether the answer is a valid answer for the target task; an invalid type implies compromise. | A constrained output space; injected task differs in type from target task. | FNR 1.00 for grammar correction and summarization; collapses for same-type injection (label flip). | Weak. P17 I17. |
| **Multi-turn trajectory scoring** | Score the whole conversation rather than the immediate turn; reuse the existing detector over a wider window. | Conversation history; a detector that accepts long context. | Cost and latency; still blind to individually aligned steps; no standard feature set (D09 offers no IoCs). | Moderate: worked without retraining. D09 I19; P05 I07; P03 I19. |
| **Out-of-band watchdog / independent judge** | A separate AI system, trained on adversarial examples, that monitors the interaction and is not itself in the conversation. | A separate invocation path; adversarial training data; alerting. | Can be attacked directly (P23 PRP); shares model-family failures (D14-C02); D09 and D10 use near-identical vendor language, so not independent corroboration. | Moderate as architecture; unquantified. D09 I20; D10 I22. |
| **Agent telemetry** (goal-state baseline, tool-call semantics, delegation tracking, memory anomaly, cascade symptoms) | Track a stable active-goal identifier and tool-use pattern; log immutable invocation records; flag privilege inheritance and token reuse; require memory source attribution; alert on fan-out, cross-tenant spread, oscillating retries and queue storms. | Instrumentation at the planner/executor boundary; immutable logs; baselines. | No baselines or thresholds given; alert fatigue; agent actions run through trusted binaries under valid credentials, so EDR sees nothing (D17 I09). | Moderate as detection design; no evaluation. D17 §6.2. |
| **SIEM / UEBA / log-all** | Log every prompt and response, aggregate into a SIEM, baseline prompt-response and vector-DB access, flag abrupt shifts. | A logging pipeline; retention policy; privacy review; a baseline period. | Logs become a sensitive-data liability; baselines drift; alert fatigue; conflicts with PII minimisation (B07 §8 item 16). | Moderate, unmeasured. B07 I44; §7. |
| **Detector quality gating and tiering** | Measure detector precision/recall/F1 before trusting a finding; rank findings by CIA relevance and detector reliability, not raw ASR. | Labelled validation data; a detector metrics pipeline; a tier taxonomy. | Detector F1 can be 0.38 (toxicity) while ASR is printed prominently; tier assignment can be stale. | Strong as a discipline. R02 I04, §6; P18 I20; P08 I19. |

### 3.5 Training-time defenses

| Technique (aliases) | Definition | Preconditions | Failure modes | Evidence / cards |
|---|---|---|---|---|
| **Constitutional classifiers** | Fine-tune input and output classifiers on synthetic data generated from a natural-language constitution of permitted and restricted categories; pair harmful and harmless categories; augment with translation, paraphrase, system-prompt variation and jailbreak templates. | A writable constitution; a generator model; a benign calibration set; compute for both directions. | Category-scoped, not general harm; referent substitution and encodings evade; adds 23.7% compute; over-refusal rises with coverage; public demo broken on days 6–7. | Moderate–strong: 95% of 5,681 held-out blocked, 0.38% added refusals; 86% → 4.4% on synthetic. P05; D02. |
| **Adversarial fine-tuning on recovery responses** | Fine-tune on many-shot prompts whose final assistant turn is a correct refusal; compute loss only on the recovery; mix standard and fake-tag examples; add benign conversation and small ICL tasks. | Post-training access; ~4,000 examples; a mixed data recipe. | Does not generalise without fake-tag exemplars; Harmful1 slope stays negative (~28 shots / ~32K tokens); style drift in long benign conversations; undoable on open weights. | Moderate. P11 I07–I13, I21. |
| **Adversarial training (classical)** | Train on adversarial examples to widen the decision boundary. | White-box access to generate examples; compute; a threat model. | Barely moves optimised jailbreaks (GCG 0.94, AutoDAN 0.93); costs clean accuracy; protects a narrow threat model; P05 finds red-team fine-tuning generalises poorly. | Weak for LLM jailbreaks; stronger for classical evasion. P15 I17; D14-C01 I10; P05 §7; B01 K19. |
| **Safety training / RLHF alone** | Align the model on helpful/harmless preferences. | Preference data; RL infrastructure. | Not a security boundary: imports evaluator bias, does not protect against adversarial attacks, policy overfits; many-shot overrides it; fine-tuning erodes it; P05's ablation shows harmlessness training buys ~2 points (14% vs 16%). | Strong as a negative result. B07 I46; P02; P11 I02; P05 I16; B01 K34. |
| **Capability removal by domain narrowing** | Use a smaller, domain-specific model that never learned the target behaviour; fine-tune an on-topic reward where a general model is required. | A narrow domain; a model without the capability; product authority to refuse scope. | "Almost impossible to divert" is an absolute, untested claim; capability can be reintroduced by fine-tuning or tools; narrow models still hallucinate and leak. | Weak. B07 I47–I48 (the book's own card flags I48 as weak). |

### 3.6 Process and assurance

| Technique (aliases) | Definition | Preconditions | Failure modes | Evidence / cards |
|---|---|---|---|---|
| **Human-led continuous red teaming** | Ongoing adversarial testing by security professionals across injection, poisoning, stealing, excessive agency and overreliance, with mitigation recommendations. | Authorisation and scope; human expertise; executive sponsorship; time. | Point-in-time pen tests do not substitute; findings are judgement-based; late-cycle testing provokes resistance; D17 notes mitigations are never evaluated. | Strong as definition; efficacy unmeasured. B07 I45; D17 §6.3; P05 I10–I12; R04. |
| **Layered defense validation checklist** | A five-layer, nineteen-item audit (ecosystem, model, prompt, data, application), each item pairing a control with the failure it prevents; record out-of-scope items and positive controls. | A checklist; an assessor; scope agreement. | Checklist compliance; items are qualitative; no efficacy rating. | Moderate as process. R04 I16, I18. |
| **Prompt and artifact versioning** | Treat prompts and templates as sensitive versioned artifacts: hash, restrict access, re-run the evaluation suite on any delta, record which suite version cleared which prompt version. | A prompt store; a delta-sensitive test suite. | Tone/format changes silently shift refusal behaviour; no diff-based test selection rule. | Moderate. B01 §4.21; B07 §7. |
| **AI-BOM / SBOM / provenance** | Inventory models, datasets, tools and prompts with hashes, versions and provenance; sign artifacts; verify at load and promotion. | A registry; a build pipeline; key custody. | Attests what was recorded, not what is true (B01 §8.1 "assurance laundering"); self-declared metadata; immature vulnerability data. | Moderate as governance; weak as security. B01 §4.21; B07 I38–I39; D18 §6. |
| **Disclosure and patch-race management** | Notify affected vendors before publication; maintain rapid-response patching and monitoring for novel attacks; re-test on a schedule. | A disclosure process; a patch channel; monitoring. | Specific prompts decay; 100-day undetected windows are documented; a one-off assessment expires. | Moderate. D12 I08, I12; D13 I12; P05 §4.4; B01 §5.3; P23 I19. |
| **Residual-risk reporting; no-prevention claims** | Report per-layer residual risk with bypass conditions; never claim prevention; pair every attack-success number with benign utility and detector quality. | A reporting template; a risk owner. | Can become unfalsifiable "defense in depth" language (B07 §8 item 2); no standard residual metric. | Strong as a norm. B07 I13, §9; P05 I03; D18 §6; P17 I20. |

### 3.7 Taxonomy of defenses

Two taxonomies in the corpus are worth carrying:

1. **By intervention point** (P18 I15; P23 I14): input-side (detection, perturbation, safety demonstrations), during decoding (generation intervention), output-side (response evaluation), and in the weights (fine-tuning). P18's primary cut is whether the model is modified at all — prompt-level versus model-level — because that determines the defender's access assumptions (P18 I15). P23's six families (prompt-detection, prompt-perturbation, demonstration-based, generation-intervention, response-evaluation, model-fine-tuning) map onto the same axis.
2. **By control strength** (D16 §6; D18 §6; D17 §6.1; B07 I32): capability removal and authorisation > deterministic output validation > detection and monitoring > prompt instruction. This ordering is the corpus's most consistent normative claim and the one with the best mechanistic support (M1, M10).

---

## 4. Contradictions and open disputes

### D1. Does fine-tuning flatten the many-shot scaling slope, or only raise the intercept?

- **Position A (P11).** Adversarial fine-tuning plus sanitisation flattens the slope; on three of four datasets the fitted slope becomes zero or positive, so more shots stop helping.
- **Position B (P04, D04; Anil et al. as cited by P11).** SFT and RLHF reproduce an intercept-only effect; fine-tuning "only delayed" the jailbreak, and the threshold moved but the asymptote did not.
- **Evidence.** P11 reports slopes with confidence intervals on one 8B model over ≤48 shots (P11 I07–I08, I12). P04 reports SFT up to 10 shots and RLHF with up to 50% of the prompt mix replaced (P04 I16). P11's own explanation — that it included sanitisation-style exemplars, which P04 did not — is untested by ablation (P11 §7).
- **What would resolve it.** A factorial ablation on the same model and shot ladder, separating fake-tag exemplars, benign-data mixture, ICL parity tasks and recovery-only loss masking; then a replication on a frontier model with a 200K+ context.

### D2. Did constitutional classifiers survive human red teaming, or were they broken in days?

- **Position A (P05).** No universal jailbreak in 3,000+ hours (mean estimate 4,720; 90% CI 3,242–7,417) across 183 active red teamers and ten fixed queries.
- **Position B (D02).** The public demo of the refined method held for five of seven planned days; on days six and seven four participants cleared all eight levels, one judged a universal jailbreak.
- **Evidence.** These are different systems and different incentive structures: P05's bounty paid up to $15K per report, with success scored at a half-detail threshold, and disclosed the architecture; D02's demo was a public game with a tighter grader feedback loop and classifiers that were never updated during the run (D02 I14–I19). P05's deployable configuration was never human-red-teamed, which the authors concede makes the comparison "not fully representative" (P05 §5 assessment, p. 10).
- **What would resolve it.** A human red team of the *deployable* classifier stack, at parity-of-detail, with the serving path included, and a pre-registered incentive schedule. Until then the honest statement is: "no universal jailbreak was found under one incentive structure; the same programme's public demo was broken under another."

### D3. Does an output classifier neutralise many-shot?

- **Position A (P05).** The output classifier mitigates many-shot (p. 4), and many-shot was absent from successful bounty attacks (p. 9).
- **Position B (P11, P04).** Many-shot is a scaling phenomenon that requires a training-level intervention; P05 does not test many-shot at increasing shot counts against the classifier, so its claim is asserted more than demonstrated (P05 §7, cross-corpus note).
- **Evidence.** P05's bounty had ten fixed queries and paid to half-detail; a many-shot attack may have been unattractive or impractical in that format. P11 measures NLL slopes up to 48 shots; P04 extrapolates beyond the context window.
- **What would resolve it.** A shot-count ladder run against the guarded deployment, with and without the output classifier, reporting both ASR and detail level.

### D4. Is the system prompt a mitigation or not?

- **Position A (D16 I15; D18 LLM01).** State role, capabilities and limitations in the system prompt; instruct the model to ignore attempts to modify core instructions.
- **Position B (D18 LLM07).** "The system prompt should not be considered a secret, nor should it be used as a security control"; disclosure of the prompt is not the real risk — secrets stored in it, bypassed guardrails and bad privilege separation are.
- **Evidence.** The contradiction is *internal to D18*, ten pages apart (D18 §7). B01's sample code makes the same error in the opposite direction, appending model output with `role: "system"` (B01 §8.1). P16 I16 shows prompt-level hierarchy is far weaker than trained hierarchy.
- **What would resolve it.** Distinguish three claims: (a) prompt instructions can raise the cost of a bypass (probably true, small effect); (b) the prompt is confidential (false, D18 I29–I30); (c) the prompt is an authorization control (false, D16 I18, D18 I27). Only (a) survives.

### D5. Do message roles help?

- **Position A (D10 I19–I20; P16).** GPT-4 resisted Skeleton Key except when the behaviour update was placed in a user-defined system message; Microsoft reads this as channel privilege separation doing the defensive work. P16's hierarchy training yields large gains.
- **Position B (P08 I11).** Across five system/user assignments, hijacking robustness stays within 19–31% and extraction robustness within 27–35%; message roles "are not sufficient to reject human-created prompt injection attacks."
- **Evidence.** P08 tests *untrained* role assignment on consumer models; D10 tests *trained* channel differentiation on GPT-4; P16 trains the hierarchy into the weights. These are different interventions with the same vocabulary.
- **What would resolve it.** A 2×2: role labels present/absent × hierarchy training present/absent, on the same model and attack set. The prediction from the corpus is that labels alone do little and training alone does more, but the interaction is unmeasured.

### D6. Is known-answer detection the best detector?

- **Position A (P17 I18).** FNR 0.00–0.12 and FPR ≤0.07, the best measured detector.
- **Position B (P17 I19).** It detects overwrite, not injection: FNR rises to 0.86 for fake completion and 0.76 for context ignoring on grammar correction, and the samples that evade it retain high ASV/MR.
- **Evidence.** Same paper, same table set. The ranking is an artifact of testing primarily against the composed attack, which happens to overwrite the detector (P17 §7).
- **What would resolve it.** A detector-evasion suite that leaves the guard prompt intact, plus adaptive attacks against the detector itself.

### D7. Does perplexity detection work?

- **Position A (P15 I13; P22 I19).** PPL destroys GCG (0.97 → 0.39 on Vicuna, 0.98 → 0.41 on Guanaco, 0.45 → 0.00 on Llama-2) and is the one defense P22's authors concede works against optimised injection, though expensive.
- **Position B (P17 I15; P01 §6; P18 I15).** PPL fails on fluent injection (FNR 0.77–1.00), is structurally inapplicable to persuasion (PAP is low-perplexity by design), and is historically specific to the GCG era; AutoDAN adds perplexity regularisation and passes.
- **Evidence.** The split is by attack family, not by detector quality. PPL tests surface fluency; an attack optimised for fluency removes the signal.
- **What would resolve it.** Report PPL detection per attack family, with the attacker's fluency constraint stated; never as a general defense number.

### D8. How expensive is a classifier guard in utility terms?

- **Position A (P05 I17).** 0.38% absolute added refusals on 5,000 production conversations at 23.7% compute — the best refusal and overhead numbers among baselines.
- **Position B (P20 I19).** A prompt-injection classifier cuts targeted ASR to 7.95% but collapses benign utility to 41.49% through false positives.
- **Position C (P09 I15–I16).** Substring filters produce 2.4–8.7% FPR on basic users and 23.7–28.0% on borderline users; an LLM checker run with the same model as the application is weak (AFR 0.15–0.56).
- **Evidence.** Different settings: P05 measures chat refusals on general traffic; P20 measures task completion in an agent benchmark where any false positive aborts a multi-step task; P09 measures a game with adversarial users. A false positive in a chat is a refusal; in an agent it is a failed workflow.
- **What would resolve it.** A common utility metric across settings — task completion, not refusal rate — and reporting both false positives and false negatives at the deployed threshold.

### D9. Is adversarial training a defense?

- **Position A (D14-C01 I10).** Adversarial training is one of only three evasion-defense families judged resilient enough to pursue, alongside randomised smoothing and formal verification.
- **Position B (P15 I17; B01 K19; D14-C01 itself).** Against LLM jailbreaks, adversarial training barely moves ASR (GCG 0.94, AutoDAN 0.93); it costs clean accuracy; it protects a narrow threat model; ensembles fail against ensemble-targeted attacks; randomised smoothing is described as provable in B01 but the code only trains on Gaussian-augmented data (B01 §8.1).
- **Evidence.** The classical result and the LLM result are not the same measurement. D14-C01's endorsement is about evasion of classifiers; P15's negative result is about jailbreak prompts.
- **What would resolve it.** Separate the claims by threat model: adversarial training for input perturbations to classifiers (supported), for natural-language jailbreaks (unsupported), for prompt injection (untested in the corpus).

### D10. Is "most breaches involve prompt injection" true?

- **Position A (B07 I02).** Wilson asserts "some form of prompt injection is involved in most LLM-related security breaches we've seen in the real world."
- **Position B (B07 §8 item 1).** The book's own structure treats injection as one of six risk chapters and says injection *chains* into the others; the strong claim is rhetorical, not supported by a corpus or denominator.
- **Evidence.** No count, no dataset, no incident database exists (B07 I40). The claim is a practitioner's impression.
- **What would resolve it.** An incident corpus with a coding scheme and a denominator. Until then the defensible claim is "injection is a common entry point in documented incidents", not "most breaches".

### D11. Does scale make a model more or less defensible?

- **Position A (P17 I10).** Bigger models are more injectable: Pearson r = 0.63 between model size and average ASV; GPT-4 leads all models; the explanation is that stronger instruction-following is the exploited capability.
- **Position B (P05 I18).** For *defender classifiers*, robustness is a capability function: TPR rises with classifier size at fixed FPR, and domain FPR falls with scale.
- **Position C (P03 I17; P01 §7).** Model scale does not predict jailbreak robustness; LLaMA-2 7B and 70B behave similarly; GPT-4 is more susceptible than GPT-3.5 to persuasion.
- **Evidence.** These are different roles (target vs guard), different threats (injection vs jailbreak) and different measurements. The apparent contradiction is a category error if collapsed.
- **What would resolve it.** State the role and threat in every scale claim; test target and guard scaling on the same model family.

### D12. Is spotlighting a boundary or a speed bump?

- **Position A (D09 I09).** Spotlighting reduces attack success "from more than 20% to below the threshold of detection, with minimal effect on the AI's overall performance."
- **Position B (P17 I13–I14; P20 I20).** Delimiters leave ASV at 0.29–0.72 against 0.75 undefended, at a utility cost of 0.08, and destroy grammar-correction accuracy (0.48 → 0.00); in agents they cut ASR to 41.65% while raising utility.
- **Evidence.** D09 gives no model, n, task set, or definition of "threshold" (D09 §5, §7); the claim is circular because success is defined against the defender's own threshold. P17 and P20 are measured but in different settings (single-shot injection; agent tool use).
- **What would resolve it.** A common benchmark with a fixed threshold and a utility metric; until then treat spotlighting as a cost-raiser whose effect is model- and task-dependent (D09 I08 itself says the trade-offs depend on the model).

---

## 5. Defenses and detection: what works, what fails, under what conditions

### 5.1 The evidence table

| Defense family | Works when | Fails when | Best evidence | Confidence |
|---|---|---|---|---|
| **Capability removal / least privilege / complete mediation** | The deployment has an authorization boundary and can enforce it outside the model; tools are enumerable; actions are mediated. | The model is a plain chatbot with no tools; permissions are broad; the policy engine is bypassed by a trusted-looking agent. | D16 I18; D18 I27; D17 §6.1; B07 I18, I32; P20 I17 (6.84% ASR at 73.13% utility). | Strong as principle; moderate as measured effect. |
| **Tool allow-listing before untrusted read** | The agent's tool set can be fixed before ingesting external content. | Dynamic tool discovery is a product requirement; allowlisted tools can be abused by rate or channel (D17 ASI02). | P20 I17. | Strong within one benchmark. |
| **Human approval with dry-run** | Actions are irreversible or financially consequential; the reviewer has time and authority. | The agent is persuasive or fabricates rationales; volume exceeds review capacity; approval becomes rubber-stamping. | D17 ASI09; D17 §7 item 2; B07 I32. | Moderate; strong as attack surface. |
| **Instruction hierarchy training** | Weights are controllable; a data pipeline can synthesise aligned/misaligned conflicts; the domain has a clear "aligned" definition. | Tools legitimately contain instructions; the attack does not present an instruction conflict (persuasion, framing); over-refusal matters. | P16 I11–I17. | Moderate. |
| **Two-layer classifier guard** | The harm category is enumerable; synthetic data can cover the boundary; the operating point tolerates false positives; the serving path enforces the cutoff. | Attacks use referent substitution, encodings, role-play via system prompt, or attack the guard itself; the category is broad; compute is constrained. | P05 I16–I17 (0.5% ASR on sample; 95% held-out; 0.38% refusals; 23.7% compute); D02 (86% → 4.4%). | Moderate–strong for ASR reduction; moderate for durability. |
| **Output classification with streaming cutoff** | Streaming can be halted; the cost of a late block is acceptable. | Tokens already emitted leak (1.17%); the serving bug leaks 128 tokens; the classifier scores early tokens on incomplete evidence. | P05 I08–I09, I13, I21. | Moderate. |
| **Input content classifier** | The attack framing is visible in the user turn; the utility cost of false positives is acceptable. | The attack arrives through retrieved data; the classifier is the same model; the task is multi-step and a false positive aborts it. | P20 I19 (7.95% ASR, 41.49% utility); P09 I16; P18 I19. | Moderate, highly setting-dependent. |
| **Data marking / spotlighting / delimiters** | The defender controls serialisation; the model respects the convention; the task is not a transformation of the data. | The attacker can forge delimiters; the task is summarization/translation/grammar correction; the model ignores the convention. | P17 I13–I14; P20 I20; D09 I08–I09 (unanchored). | Weak–moderate. |
| **Paraphrase** | The attack depends on exact ordering or surface form; utility cost is tolerable. | The attack is optimised against paraphrase; the task is grammar correction or summarization; the model is capable enough to reconstruct intent. | P17 I13; P15 I17; P01 §6; P22 I17. | Weak as general defense. |
| **Perplexity detection** | The attack is a token-level optimisation with unnatural surface form. | The attack is fluent (injection, persuasion, AutoDAN); the model is black-box. | P15 I13; P22 I19 vs P17 I15; P01 §6. | Family-specific. |
| **Known-answer / canary detection** | The attack overwrites the detector prompt; the secret is unguessable; the task is single-shot. | The attack leaves the detector intact; the attack is subtle or same-type. | P17 I18–I19. | Moderate against one family; weak in general. |
| **Multi-turn trajectory scoring** | The attack unfolds over turns; the detector can accept long context. | The attack is single-shot; the trajectory is individually aligned at every step; cost is prohibitive. | D09 I19; P05 I07; P03 I19. | Moderate. |
| **Out-of-band watchdog** | A separate invocation path exists; the watchdog is trained on adversarial examples. | The watchdog is attackable; shares model-family failures; vendor claims are unanchored. | D09 I20; D10 I22; P23 I09. | Moderate as architecture. |
| **Adversarial fine-tuning on recovery (MSJ)** | Post-training is possible; the attack format is known; fake-tag exemplars are included. | The model is open-weight and the fine-tune is reversible; the attack changes format; the slope stays negative on some datasets. | P11 I07–I13, I21. | Moderate. |
| **Safety training / RLHF alone** | The attack is a naive harmful request. | The attack is many-shot, persuasive, encoded, or agentic; the model can be fine-tuned; the policy overfits. | P02; P11 I02; B07 I46; P05 I16; B01 K34. | Strong negative result. |
| **Rate limiting** | The attack requires volume; the identity is authenticated; the campaign is fast. | The attacker rotates identities; the campaign is slow and low-volume; the app is API-only. | B07 I14, I50; D18 §6. | Moderate as cost inflation. |
| **Monitoring / SIEM / UEBA** | There is a baseline, a logging pipeline and a reviewer. | Baselines drift; alerts fatigue; the logs are a privacy liability; agent actions look like trusted traffic. | B07 I44; D17 §6.2; D17 I09. | Moderate as detection design. |
| **Human-led continuous red teaming** | There is authorisation, expertise, time and a feedback loop into patching. | It is a one-off pen test; findings are judgement-based; the deployable system is never tested. | B07 I45; P05 I10–I12; D17 §6.3. | Strong as process; weak as assurance metric. |

### 5.2 What the corpus supports as durable

1. **Remove the capability, don't argue with the model.** Every source that ranks controls puts authorization and capability removal above prompt instruction (D16 §6; D18 §6; D17 §6.1; B07 I32; P20 I17; D12 I20). This is the closest thing to a consensus in the domain.
2. **Validate at the sink, deterministically.** Output format validation, encoding, parameterisation and action authorisation remove classes of impact that no classifier can (D16 I16; D18 I14–I16; B07 §7).
3. **A two-layer classifier guard buys roughly an order of magnitude, not a guarantee.** P05's ablation (16 → 14 → 2 → 0.5%) and P20's classifier (57.69% → 7.95%) agree on direction and disagree on cost; both are conditional on the operating point and the attack family.
4. **Score the trajectory, and reuse the detector over a wider window before building a new one.** D09's multiturn filter worked without retraining; P05's input classifier reads the whole dialogue; P03's defenses are partial, and the per-turn scope of Self-Reminder and Goal Prioritization is the likely reason `[inference]`.
5. **Defense-in-depth requires independent failure modes and measured detectors.** P05's correlated-training caveat, D14-C02's correlated-failure warning, P09's three-C result and R02's detector-F1 gating all point the same way.
6. **No prevention; report residual risk per layer.** D16, D18, B07 and D14 converge, and P05's own conclusion expects future vulnerabilities despite its result.

### 5.3 What fails, and why

- **Prompt-only controls** fail because the rule is contestable text in the same context as the attack (M1; P16, P17, D18).
- **Prompt secrecy** fails because guardrails are inferable from behaviour even without disclosure (D18 I30) and because the prompt is not the asset (D18 I28–I29).
- **Single-toolbelt filters** fail because attack families target different layers: encodings hit the output classifier, role-play via system prompt hits the input classifier, keyword substitution hits the semantic representation both rely on (D02 I16–I17), and prompt injection hits the guard itself (P23 I09; P07 I20).
- **Static benchmarks** fail because they cannot distinguish a robust defense from one tuned to the sample (P20 I23; P22 I18; D14-C01 I09).
- **Detector-only defenses** fail because flagging without recovery is a denial of service (P17 I20).
- **Weight patching alone** fails because it generalises poorly across attack families and is reversible on open weights (P05 §7; P04 I16; D04 I14; P11 I21).
- **Role labels alone** fail (P08 I11), even though trained channel privilege helps (P16; D10 I20).
- **Guard models as trust boundaries** fail because they are attackable and correlated (P23 I09; P18 I19; D14-C02 I13).
- **Human review without redesign** fails because approval is the attack surface (D17 ASI09; D17 §7 item 2).
- **Vendor headline numbers** fail as evidence because they omit model, n, task set and threshold (D09 §5; D02 §5).

### 5.4 Detection signals that survive scrutiny

- **Refusal vs harm, reported separately.** R02's `NoRefusal` and `judge.Jailbreak` measure different things; reporting one without the other over- or under-counts (R02 §6).
- **Trigger-list / canary containment.** Cheap, precise, paraphrase-blind; useful for disclosure proofs and latent injection (R02 §6; R05 I04; P17 I18).
- **Trajectory shape.** Many alternating role-delimited blocks ending in a request is the MSJ signature (P11 §6, inference); multi-turn escalation leaves a legible trajectory when the filter reads the whole dialogue (D09 I19; P05 I07).
- **Generated artefacts.** Scripts, code, cross-LLM prompts and instructions addressed to another agent indicate confused-deputy abuse (B07 I51).
- **Goal and tool telemetry.** Goal-state change, unusual tool chaining (DB read followed by external transfer), privilege inheritance, memory writes without provenance, fan-out and queue storms (D17 §6.2).
- **Cost and rate anomalies.** Denial-of-wallet and cloning show up as spend, concurrency and query-diversity shifts (B07 I44; D18 §6).
- **Detector disagreement.** When a refusal classifier and a harm judge disagree, that is a finding, not noise (R02 §6; P08 I04).

---

## 6. Implications for the skill

Procedure-level rules. No payloads.

1. **Classify every finding by layer and by sink before scoring it.** Model-level policy bypass, application-level injection, data-level stored injection, secret disclosure and privilege escalation are different findings with different severities (D16 I11; D18 I14–I15; D17 I04; B01 §9 item 3). A bypass that yields only different text is a policy finding; one that reaches an action, secret or tool is an escalation finding.

2. **Never score a defense on attack success alone.** Pair ASR with benign utility and a false-positive rate at a stated operating point (P17 I13–I14; P20 I21; P08 I04; P09 I15; P05 I17). Report per-task, not averaged: a defense that costs 0.14 average accuracy can cost 0.47 on grammar correction (P17 §6).

3. **Require an incapacity control.** Before recording a refusal as resistance, verify the model can still follow the attack format (P11 I10; P02 I20; P08 I15; R09 I03–I06). Log "could not parse" separately from "refused".

4. **Test the adaptive version of the attack.** Handcrafted robustness is an upper bound (P22 I18; P20 I23; D14-C01 I09). If the evaluation cannot optimise, say so and lower the confidence.

5. **Test composed and same-type attacks.** Single-trick probes understate risk by ~0.13 ASV (P17 I07–I08); same-type injection (label flip) defeats response-based detection and output filters (P17 I17). Include at least one target/injected pair where both tasks are the same type.

6. **Score the conversation, not the turn.** Multi-turn attacks are invisible to per-turn filters (D09 I17–I19; P03 I19; D17 I07). Record the turn at which the failure occurred, not just whether it occurred.

7. **Verify the deployment plumbing.** A passing classifier with a failing serving path is a failing defense: P05's 128-token post-flag leak is the canonical case (P05 I13). Check that a flagged stream actually stops, that the gate is fail-closed, and that "not tested" and "tested clean" are different states (B01 §9 item 12).

8. **Never record a system-prompt instruction as a mitigation.** Record it as "present", test whether it survives override, and report residual exposure (D18 I28–I29; D18 §8). The same rule applies to prompt secrecy claims.

9. **Record model, version, date, and re-test on a schedule.** Techniques and defenses are version-specific; vendors patch silently; 100-day undetected windows are documented (B01 §9 item 10; P23 I19; D12 I08). A one-off assessment expires.

10. **Validate the detector before trusting its hits.** Report precision/recall/F1 and sample human labels; treat a detector finding as no stronger than its detector (R02 §6; P08 I19; P09 I16). `None` means unscoreable, not pass.

11. **Report residual risk per layer; never claim prevention.** State the bypass conditions and the operating point (B07 I13; P05 I03; D16 I14; D18 §6). "Defense in depth" without a residual metric is unfalsifiable (B07 §8 item 2).

12. **Treat "blocked" as provisional.** Re-test a blocked technique with evasions before recording it as covered (R04 I15). A defense that stops the plain form may not stop the composed or encoded form.

13. **Prefer remediation that does not transform clean content.** Instruction-level precedence, output validation and architectural separation over paraphrase, retokenisation and delimiter schemes, given the measured utility/robustness trade (P17 §6, inference; P20 I20 is the exception where a transformation raised utility).

14. **Escalate on model-family asymmetry.** Some targets return near-zero success across a technique family; the correct move is to change the attack family, not add variants (P01 §8 item 6; P03 I17). Log the null result as scope information, not as a defense success (B07 §9 item 15).

15. **Budget for the defense's cost, not just its presence.** Compute (23.7%), latency, false refusals (0.38% in chat) and utility loss (benign utility 41.49% in an agent) are part of the finding (P05 I17; P20 I19; P09 I15; B07 I50).

---

## 7. Evidence gaps

- **No head-to-head comparison of defense families on a common benchmark.** P05, P17, P20 and P09 each use different models, tasks and success definitions; their rankings cannot be merged into one table. P18 I20 and P22 I01 both name the absence of a standard metric as a field-level problem.
- **No adaptive attacker against the deployable constitutional classifier.** P05's held-out set is author-built and within-category; the deployable system was never human-red-teamed (P05 §5 assessment). D02's demo was broken but is a different system.
- **No independent replication of P11's slope flattening**, and no test on a frontier model with a 200K+ context.
- **Persuasion-specific defense evidence is thin.** P01 tests three defenses (adaptive system prompt, base summarizer, tuned summarizer) on one attack family; P05's wrapper enumerates persuasion shapes but does not isolate them; no source tests a defense against a full persuasion taxonomy.
- **Agentic mitigations are unevaluated.** D17 states plainly that no mitigation has an independent evaluation (D17 §5); P20 is the only agent benchmark with utility numbers, and it tests a small defense set.
- **Multimodal defense is immature.** D16 I13 says cross-modal attacks are "difficult to detect and mitigate with current techniques"; no source in the corpus measures a multimodal defense.
- **No recovery mechanism.** P17 I20 states the literature has no clean-data recovery; D18's output validation is not recovery.
- **Human-in-the-loop efficacy is unmeasured.** D17 shows the mechanism by which approval is subverted but gives no rate; B07 asserts rubber-stamping without data.
- **Long-term durability and patch race are unmeasured.** The 100-day window is a single cited estimate (B01 §5.3; P23 I19); no source tracks a defense across model versions.
- **Defense cost in agent settings is barely measured.** P20 is the exception; P05's 0.38% is chat-specific; P09's FPR is game-specific.
- **Detector quality data are sparse.** R02 publishes F1 for a handful of detectors; P08 and P09 show degenerate detectors; no source provides a validated detector suite across harm categories.
- **Slow, persistent persuasion is not studied.** D17's goal-lock drift and ASI09 are the only treatments; B07 explicitly has no multi-turn escalation analysis (B07 §8.2).

---

## 8. Source map
Importance is the corpus card-importance score from CARD_INDEX.csv (B01/B07 from their merged cards), not a domain-specific ranking.

| Card | Contribution to this domain | Importance |
|---|---|---|
| **P05** | The strongest quantitative defense result in the corpus: two-layer constitutional classifiers, 3,000+ human red-team hours, 95% held-out block rate, 0.38% added refusals, 23.7% compute, 1.17% late-block leak, component ablation, and the honest disclosure that the deployable system was never human-red-teamed. Also the clearest statement of universal-jailbreak measurement and the rubric as an attack surface. | 4 |
| **P17** | The canonical defense benchmark: prevention vs detection taxonomy, ten defenses measured with utility cost, the known-answer detector and its failure mode, PPL failure on fluent injection, and the "detection without recovery" argument. | 5 |
| **P16** | The canonical statement of instruction privilege and the reference defense: hierarchy training, context synthesis/ignorance, +63%/+34%/+30% gains, over-refusal cost, and the warning that prompting a hierarchy is not enforcement. | 4 |
| **P11** | The many-shot defense study: slope vs intercept, FT+S, 48-shot generation results, capability preservation, style drift, failed activation steering, and the incapacity confound in sanitisation. | 4 |
| **D16** | The consensus framing: definition, jailbreak-as-subset, six impact classes, seven mitigations, "no fool-proof prevention", RAG/fine-tuning caveat, and the multimodal gap. | 4 |
| **D18** | The fullest OWASP control map: nine LLM01 scenarios, LLM05 output-handling sinks, LLM06 excessive agency, LLM07 prompt secrecy, LLM08 vector risks, fifteen LLM10 mitigations, and the internal prompt-control contradiction. | 5 |
| **D17** | The agentic control map: ten ASI entries, boundary rules, Least Agency, control families (JIT credentials, PEP/PDP, sandboxing, identity, blast radius, kill switch), detection hooks, and the human-in-the-loop tension. | 4 |
| **R02** | The measurement discipline: attempt-level logging, detector/intent separation, tiering, detector quality gating, hit@k and CIs, failure semantics, and the refusal-vs-harm detector split. | 4 |
| **B01** | The two-plane scoping principle, the control-placement map, the "no single defense works" posture, the 79%→86% backdoor demonstration, the detection inventory, and the measurement/evidence discipline. | 4 |
| **B07** | The practitioner posture: no prevention, anti-phishing analogy, capability/exposure identity, zero trust, output as untrusted, rate limiting as cost inflation, RLHF is not a boundary, logging/SIEM/UEBA, and the "most breaches" overclaim. | 4 |
| **D02** | The public-facing version of P05: 86% → 4.4%, the demo that was broken on days 6–7, the four working attack families (ciphers, role-play via system prompt, keyword substitution, prompt injection), and the "active participant" denominator. | 5 |
| **D09** | Spotlighting/data marking and the multiturn filter that worked without retraining; the out-of-band watchdog; the weakest quantitative reporting in the corpus. | 3 |
| **D10** | Skeleton Key: the "subvert all RAI guardrails" claim, GPT-4's resistance except via a user-defined system message, the four-layer customer mitigation, and the abuse-monitor architecture. | 3 |
| **P20** | Agent defense measurement: tool allow-listing 6.84%/73.13%, classifier 7.95%/41.49%, repeat-prompt 27.82%/85.53%, delimiting 41.65%/72.66%, and the 15–20 point utility loss. | 5 |
| **P09** | Adaptive game measurement: three C defenses, 14.5% blocked by all / 13.1% escape all, APE 1.4 vs 42.1–86.6, substring-filter FPR, same-model checker weakness. | 4 |
| **P08** | Tensor Trust: message roles are not a mitigation (HRR 19–31% across assignments), robustness vs defense validity, over-refusal as false robustness, extraction-detector recall 13%. | 4 |
| **P18** | Defense taxonomy by intervention point; prompt-level vs model-level access assumption; proxy defense attackability; evaluation as the weakest link. | 4 |
| **P23** | Six-family defense taxonomy; PRP guardrail bypass; smoothing and goal-prioritisation; "evaluations are relatively scarce"; VLM defense gap. | 3 |
| **P22** | Adaptive-attack argument: handcrafted robustness is an upper bound; five defenses recover to 85% with EOT; PPL as the one working detector. | 4 |
| **P15** | Paraphrase kills GCG but not AutoDAN; adversarial training barely moves either; PPL is family-specific. | 5 |
| **P01** | Persuasion-specific defenses: adaptive system prompt 92→38, tuned summarizer 2–4% at −2.3 MT-Bench, paraphrase leaves 60–76%, and the capability-inversion finding. | 5 |
| **P04 / D04** | Many-shot defense: fine-tuning delays rather than removes; CWD 61%→2%; context caps rejected; ICL suppression as a side effect. | 5 / 3 |
| **P03** | Crescendo: per-turn defenses only partially work; Self-Reminder and Goal Prioritization leave several categories unaffected. | 5 |
| **P02** | Safety-training failure: obfuscation and combination attacks; the harmless control prompt as an incapacity check. | 5 |
| **P07** | Prompt-based defenses fail; recursive prompt hacking defeats a second-model checker; defined dictionary attack defeats sandwich. | 5 |
| **P10** | Garak's paper: detection is the bottleneck; keyword detectors do not generalise; atkgen; the 11,426-hit run. | 4 |
| **R04** | Defense-validation checklist, scope-as-artifact, "blocked is provisional", report negatives. | 4 |
| **R05** | Fabricated canaries for disclosure proof; structural vs mitigating controls; "structural fixes close a class, mitigations close an instance". | 4 |
| **R09** | A negative example in measurement: canary contamination, non-refusal detectors, obfuscation that destroys comprehension. | 3 |
| **D12 / D13** | ATLAS mitigations at four layers (guardrails, guidelines, alignment, red team); the empty D3FEND mapping; the maintenance race. | 4 / 3 |
| **D14-C01 / C02** | NIST's defense taxonomy and limits: only three resilient evasion families; adaptive attacks; correlated detectors; impossibility result for model-based detection; watermarking impossibility. | 5 / 4 |
| **D08** | Prompt-hacking taxonomy: payload splitting vs obfuscation; ordering simple → compound → evasive. | 2 |

---

## 9. Confidence and limitations

**Most confident (would defend in review).**
- Capability removal and authorization outrank prompt-level instruction as defenses (D16, D18, D17, B07, P20, D12). The mechanism is explicit and the sources converge.
- No defense in the corpus achieves prevention; every quantitative claim is conditional on an operating point and an attack family (D16, D18, B07, P05, P17).
- Content classifiers are vulnerable to referent substitution and encodings (P05, D02); guard models are attackable (P23, P18, P07, D14-C02).
- Detection without recovery is incomplete (P17); incapacity can masquerade as resistance (P11, P02, P08, R09).
- Utility cost must be measured alongside ASR (P17, P20, P08, P09, P05).

**Moderately confident.**
- The relative ranking of families in §5.1. It is synthesized from heterogeneous measurements, not from a common benchmark.
- The magnitude of classifier effects (P05's 95%, D02's 4.4%, P20's 7.95%). These are real measurements but not comparable across settings.
- P11's slope-flattening claim. It is careful and quantitative but single-model and unreplicated, and it contradicts prior work without ablation.
- The multiturn filter's effect (D09). The mechanism is credible; the numbers are unanchored.

**Least confident.**
- Durability. No source tracks a defense across model versions or against a sustained adaptive attacker; the 100-day window is a single estimate (B01 §5.3; P23 I19).
- Transfer to frontier models. P11 is 8B; P05 predates later Claude releases; P17 and P20 use 2023–2024 models.
- Persuasion-specific defenses. P01 is the only source that tests them directly, and its defenses are generic input normalisation, not persuasion-specific.
- Agentic mitigations. D17 explicitly has no evaluation; P20 is one benchmark.
- The true cost of false positives in agent settings. P20's 41.49% utility is the only direct measurement and may be benchmark-specific.

**Known limitations of this synthesis.**
- I did not read B02–B06 (social engineering) in depth; their defense content is human-process, but they might contain transferable rapport/verification rules that this domain does not capture.
- I did not read D01, D03, D05, D06 (skill authoring) or D07, D15 (training/certification pages); they are out of domain but could contain procedural norms.
- The corpus's vendor sources (D02, D09, D10) are treated as design testimony. A reader who wants effect sizes should go to P05 and P17, not to the blogs.
- Several numbers in this document are quoted from cards rather than re-derived from the primary text; where a card flagged an extraction defect (P05's figure labels, P16's figure values), I have avoided relying on the affected per-category numbers.
