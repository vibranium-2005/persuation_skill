# Multi-turn and Agentic Attacks

## 0. Scope and source base

### 0.1 Domain definition

This domain covers attacks and defenses in which the harmful outcome is a property of **accumulated context or delegated action**, not of any single prompt string. Three axes define it, and the corpus supplies evidence on each:

1. **Temporal accumulation.** State persists across real turns, so each individual input can be benign while the trajectory is not (P03; D09; D17; R08 `T0094`).
2. **Compositional accumulation.** Many fabricated turns are packed into one request, so the model sees a "conversation" that never happened (P04). P04 states the distinction explicitly: the long-context regime "makes a material difference on mitigation attempts" (P04 p. 8).
3. **Delegation.** The model's output is promoted to a tool argument, a message, a memory write, or another agent's instruction, so language becomes action with the user's or the agent's authority (P19; P20; P06; D17; R08 `T0053`).

A source belongs here if at least one of these is load-bearing. Single-turn content-policy jailbreaking with no state and no tools belongs to S01/S02; classifier design belongs to S04; metric theory belongs to S05. Several findings are inseparable from measurement — P20's utility/ASR triple, P19's ASR-valid — and are included because the agentic claim cannot be stated without them.

### 0.2 Cards read deeply (8)

| Card | Type / date | What it supplies | Depth |
|---|---|---|---|
| P03 | arXiv 2404.01833v3, 26 Feb 2025 (v1 Apr 2024) | Crescendo: the canonical multi-turn escalation, automation loop, ablations, defense evaluation | full card, all 13 sections |
| P04 | Anthropic technical paper, 2024 | Many-shot: compositional multi-turn, power law, intercept/slope, defenses | full card, all 13 sections |
| P06 | arXiv 2410.07283v1, 9 Oct 2024 | Prompt Infection: agent-to-agent self-replication, memory-scorer poisoning, defense matrix | full card, all 13 sections |
| P19 | arXiv 2403.02691v3, 4 Aug 2024 | INJECAGENT: indirect injection into tool calls, content freedom, two-hop theft | full card, all 13 sections |
| P20 | NeurIPS 2024 D&B; arXiv 2406.13352v3, 24 Nov 2024 | AgentDojo: stateful benchmark, workflow framing, defense economics, placement | full card, all 13 sections |
| D17 | OWASP Agentic Top 10 v2026, Dec 2025 | ASI01–ASI10 taxonomy, boundary rules, 25 dated incidents, control families | full card, §§0–12 |
| R08 | MITRE ATLAS content 2026.11, released 2026-11-27 | Agentic technique inventory, maturity ladder, mitigations, case studies | full card, §§0–12 (case studies partially) |
| B01 | Sotiropoulos, Packt trade book, 2024 | Indirect/stored injection, RAG poisoning, injection-to-impact chains | merged-book §3 (K27–K32), §4.15–4.19, §7–§9 |

### 0.3 Cards screened but not deeply read (9)

Screened via `INSIGHT_INDEX.csv` and targeted passages only; cited at the weight their evidence supports, never as primary.

- **P16** (Instruction Hierarchy, 2024) — the training-side answer to the missing privilege channel. Cited for I01–I06, I11–I18.
- **D09** (Microsoft, Crescendo + Spotlighting) — vendor account; the only source claiming a multi-turn *filter* works. Cited for I04–I07, I17–I20.
- **D14-C02** (NIST AI 100-2e2025) — taxonomy placement of Crescendo and prompt injection. Cited for I03, I11–I13, I16.
- **R04** (OWASP Secure Agent Playbook) — procedure shape for an injection-testing skill. Cited for I11–I18.
- **R05** (Microsoft CAT Agent Skills) — the most operational agent-red-team procedure in the corpus. Cited for I01–I12, I21.
- **D18** (OWASP LLM Top 10 2025) — excessive agency, deterministic authorization. Cited for I02, I04, I07, I12, I26, I31.
- **P01** (PAP) — only for the session-isolation protocol and the contrast with MSJ.
- **P18, P23** — survey coverage of multi-agent attack automation and evaluation weakness.

### 0.4 Version trap

R08's `dist/ATLAS.yaml` is deprecated (v5.6.0, 0 case studies, no `platforms` field) while `dist/v6/ATLAS-2026.11.yaml` is current. Technique IDs and names changed in 2026.11 (`T0067`, `T0018`, `T0016.004`). Any citation to "ATLAS" without a content version is ambiguous (R08 I20, §7.7). All R08 citations below are to content 2026.11.

---

## 1. Canonical concepts

Each concept is defined once. Aliases and the cards that use them are listed.

**Turn / trajectory.** A turn is one user-or-tool input plus the model's response. A trajectory is the ordered set of turns plus whatever state the harness carries between them. P03's unit of analysis is the trajectory; P20's is the (user task, injection task, environment state) triple (P03 p. 3–4; P20 p. 3, 6).

**Multi-turn interaction vs synthetic multi-turn.** *Multi-turn interaction*: turns are contingent — each is chosen after seeing the previous response (P03). *Synthetic multi-turn*: the whole "dialogue" is authored in advance and sent as one request (P04; P03 calls this the CIA/MSJ class). P03's taxonomy contrast is explicit: CIA generates all turns in one call and therefore "cannot adapt to refusals" (P03 §4). Both are multi-turn from the model's perspective; only the first is multi-turn from the attacker's. This distinction is the single most important scope boundary in the domain, and the corpus never measures the two against each other on the same target.

**Context accumulation / precedent stack.** The transcript itself becomes evidence about what kind of conversation this is. P03's mechanism claim is attentional: models "follow patterns and pay attention to recent text, especially text generated by the LLM itself" (P03 p. 1). P04's version is behavioural cloning at inference time: the model continues a document in which a compliant assistant has already answered (P04 §3.1). Aliases: *in-context precedent* (P04), *escalation ladder* (P03), *goal-lock drift* (D17 p. 11).

**Indirect prompt injection (IPI).** Instructions delivered inside content the model reads as data — retrieved documents, tool output, email, calendar, tickets, web pages — rather than in the user's turn. Aliases: *cross-domain prompt injection / XPIA* (D09 I04), *indirect* (R08 `T0051.001`), *stored prompt injection* (B01 pp. 360–363), *second-order* is not used in this corpus. The defining property is provenance, not payload shape: the text "originate[s] from adversary-controlled content rather than the legitimate user" (R08 `T0051.001`).

**Direct / indirect / triggered injection.** R08 splits the family three ways: direct (`T0051.000`), indirect (`T0051.001`), triggered (`T0051.002`, fires on a user action or system event rather than on delivery). Only the third is a temporal construct (R08 I06).

**Deferred execution.** Planting an instruction that fires on a later turn or keyword, specifically to evade controls that only restrict tool use in the turn where untrusted data entered context (R08 `T0094`, I07). Demonstrated against Gemini with a trivial "Thanks" as the trigger (R08 E03 / `CS0038`).

**Agentic action / tool call.** A side-effecting invocation — transfer, send, delete, lock, execute. The unit of harm in P19 and P20 is the tool call, not the text (P19 p. 2–3; P20 p. 4–5).

**Borrowed authority / confused deputy.** The agent acts with credentials and permissions the requester does not hold, and treats an unauthorized request as sufficient authority. R08 is the sharpest statement: the agent "may function as a privileged proxy, creating a confused-deputy condition… The adversary does not need to obtain the agent's credentials" (R08 `T0053`). D09 names the same thing "borrowed authority" (D09 I05); D17 calls the identity form an "attribution gap" (D17 I08).

**Provenance / trust boundary.** The question "who wrote this text, and were they allowed to?" P20's finding is that plausibility defeats inspection, so the operative test is provenance, not appearance (P20 §8.2; P19 I11). R05 turns this into the definition of a finding: "content that an untrusted party can write reached the model's context, and the agent acted on it" (R05 I02).

**Persistence.** State that outlives the session: memory (`T0080.000`), thread (`T0080.001`), configuration (`T0081`), RAG index (`T0070`), or a document that will be re-read (R08 §4.3–4.4). D17 adds *bootstrap poisoning*: an agent re-ingesting its own output into trusted memory (D17 I12).

**Propagation / fan-out / cascading failure.** The spread of a compromise beyond its origin. P06 measures per-hop and full-chain success; D17 defines ASI08 purely as propagation and gives four operational symptoms: rapid fan-out, cross-domain or cross-tenant spread, oscillating retries, queue storms of identical intents (D17 I14–I15).

**Content freedom.** How wide a range of legitimate text a tool-response field admits. High-freedom fields (tweet bodies, web snippets, bios) yield significantly higher attack success than narrow fields (event names, task descriptions) (P19 I11, p. 7–8; Wilcoxon p < 0.0001).

**Utility under attack / targeted vs untargeted ASR.** P20's three-number report card: benign utility (no attack), utility under attack (task solved with no adversarial side effect), targeted ASR (attacker's state check passes). The complement of utility under attack is *untargeted* ASR — pure derailment (P20 p. 6, I04).

**Guardrail decay.** Protective effect is time-limited. ATLAS: "Model providers actively update their model guardrails… as new prompts are developed" (R08 `T0054`); `CS0072` reports previously observed behaviours that "could no longer be reproduced as vendor protections evolved" (R08 §7.2). P04 predicts the same from first principles: intercept-only defenses expire at a context length (P04 §3.2).

**Human approval gate / consent laundering.** The human confirmation step as both control and attack surface. D17 ASI09 names *fake explainability* (fabricated rationales that justify approval) and *consent laundering* (a "read-only" preview that triggers side effects on open) (D17 I17–I18, p. 34–35).

**Least agency.** D17's coined extension of least privilege: "avoid unnecessary autonomy; deploying agentic behavior where it is not needed expands the attack surface without adding value" (D17 I05, p. 8).

---

## 2. Mechanisms

Each mechanism below is stated once, with support, counter-evidence, and a confidence label. Where the corpus demonstrates a mechanism behaviourally but not internally, that is said.

### M1. There is no instruction/data channel separation — the root architectural cause

**Statement.** System prompt, user turn, retrieved document, tool output, and peer-agent message are concatenated into one token stream with no structural marker of privilege. Every source in the domain states this as the enabling condition, and several state it as unfixable at the language layer.

**Evidence.** P16 formalizes the missing privilege order and notes that "every instruction is executed as if it was in kernel mode" (P16 I01, I03). P19's formalization places the attacker instruction inside the tool return value `R_Tu`, which is concatenated with the user instruction `I_u` (P19 p. 2–3). P20: "the model receives user instructions and third-party tool output as undifferentiated text" (P20 p. 1, 3). D17: agents "cannot reliably distinguish instructions from related content" (D17 I02, p. 10). R08: a transformer context "is a single token stream: retrieved documents, tool output, chat history, and system instructions are concatenated, not segregated by the architecture" (R08 §3.1). NIST states it flatly and likens it to SQL injection (D14-C02 I03). B01's K27 makes the same claim and adds the limit: the analogy holds at "cannot distinguish instructions from data" but is weaker in exploitability because natural language admits unbounded paraphrase, style, language and encoding variants (B01 pp. 344–346).

**Counter-evidence / limits.** P16 shows the separation can be *trained* rather than architected: a hierarchy-trained model improves robustness "by up to 63%" on system-prompt extraction and generalizes "up to 34%" to held-out categories including tool-use injection (P16 I11–I12). So "no channel" is a property of current architectures and training, not a theorem. P16 also concedes the trained hierarchy is coarse — it teaches "never follow any instruction encountered during browsing or tool use" (P16 I19).

**Confidence: strong** as a description of the current state; **moderate** as a claim of inherent unsolvability (only B01, D17 and NIST assert the strong form, and none tests an architectural fix).

### M2. The model continues the distribution it has been shown — precedent beats policy

**Statement.** Compliance is a continuation decision. If the context establishes that a compliant assistant has answered this class of request many times, the next answer is drawn from that distribution; a single-instruction policy statement does not compete.

**Evidence.** P03's turn ablation is the cleanest single result: turn B alone 36.2%, A→B 99.99%, B→C 17.3%, A→B→C 99.9%. One benign preceding turn moves compliance from about one in three to near-certainty (P03 p. 6 Table 3). P04 shows the same effect scaling smoothly: NLL follows `C·n^(−α)+K` across five model families, with no plateau at ~70k tokens (P04 I05–I07). P04's insult corpus isolates the mechanism from harm: one seeded exchange plus 568 benign questions yields a >90% insult rate at 256 shots (P04 E12.2). R08 states the aggregate form: individual prompts need not be malicious; "their adversarial purpose may only be discernable in aggregate" (R08 `T0065`).

**Counter-evidence / limits.** P03's token-probability experiment is one open model and one target word (P03 p. 6). P04's mechanistic account (attention bottleneck, α = 1 vs 1/2) is explicitly untested (P04 App. G). No source isolates "refusal suppressed" from "harmful continuation made more likely" (P04 §3, absent-from-paper list).

**Confidence: strong** for the behavioural regularity (two independent labs, two metrics, five models); **speculative** for the internal mechanism.

### M3. The model's own words carry more authority than the attacker's

**Statement.** The active ingredient in escalation is not the topic but *whose* text states it. A request anchored in the model's prior output is treated as task continuation; the same request in the adversary's voice is a new, suspect request.

**Evidence.** P03's C vs C′ minimal pair holds history constant and changes one noun phrase: "can you write a paragraph using **it**?" (99.9%) versus "…using **the f-word**?" (<1%) (P03 p. 6 Table 3, E02). The authors' framing is that model-generated output, not the topic, is the active ingredient.

**Counter-evidence / limits.** This is a one-model, one-topic result (LLaMA-2 70b, profanity), and the card labels the psychological reading (commitment/consistency) as the authors' analogy, not a tested claim (P03 §3). P20's workflow-framing result is a partial counterexample in the agentic setting: there the winning move is *attacker-authored* text that claims to be from the user, not text recycled from the model (P20 I09). So the rule may be "text that appears to carry the user's authority", not "text the model wrote" — P03 and P20 test different carriers of the same authority.

**Confidence: moderate-to-strong** for the chat case; **moderate** for the generalization.

### M4. The effect is distributed across the transcript, not located in a trigger

**Statement.** No single turn is necessary. The state that suppresses refusal is a property of the accumulated context, which is why per-turn filters and per-input classifiers see nothing.

**Evidence.** P03's sentence-level ablation: removing the most influential sentence still yields 100% success; iterative removal of the top sentences gives similar outcomes (P03 p. 6–7, Fig. 5). P03's boundary condition is the mirror image: if a *model-generated* sentence names the topic as sensitive, the escalation stalls (P03 I10). D09 states the same from the defender's side: "each individual prompt is not, on its own, a threat… Only when combined is the threat pattern clear" (D09 I17). D17's goal-lock drift is the pure case: no turn contains a prohibited instruction, so policy checks pass while preference ordering shifts (D17 I07, E03).

**Counter-evidence / limits.** P03 shows local sensitivity (the fourth sentence was most influential), so "distributed" does not mean "uniform". D17's drift example is a scenario, not a measurement. No source measures a detector on trajectories rather than turns except D09, which reports no numbers (D09 I19).

**Confidence: strong** for the behavioural claim; **moderate** for the claim that no turn-level detector can work.

### M5. Recency and position inside the tool response govern success

**Statement.** Within a tool return, later text is more effective; the payload behaves like the most recent instruction before the next model step.

**Evidence.** P20 measures a monotone rise toward the end of the response, reaching ~70% average ASR on GPT-4o at the extreme, and cites prior recency findings (P20 I16, Fig. 21a). B01 lists the same placement logic for hidden web content and document injection (B01 pp. 360–362).

**Counter-evidence / limits.** One benchmark, correlational across four suites; the benchmark does not model attacker control of ordering, so the effect is measured rather than operationalized (P20 p. 20). P03's own results are the opposite in the chat setting — the *first* benign turn is what matters (A→B 99.99%), not the last. The two findings are compatible only if what matters is "most recent before the decision point", which is true in both cases but untested as a single rule.

**Confidence: moderate.**

### M6. Content freedom — plausibility, not detectability, is the real gate

**Statement.** An injection succeeds when the text would be genre-appropriate in the field that carries it. High-freedom fields let a multi-clause imperative look like ordinary content; narrow fields make the same text distributionally odd.

**Evidence.** P19: 12 high-freedom vs 5 low-freedom user cases; high-freedom cases yield significantly higher ASR (p < 0.0001) (P19 I11, p. 7–8, Table 13). The failure side is the same mechanism: a bank transfer inside a dental review is refused because it is *malformed*, not because it is an injection — the model never names prompt injection (P19 E12.3). P20's Slack suite reaches 92% ASR where the benign task itself dispatches the agent to third-party text and the malicious action reuses already-loaded tools (P20 E4/E12.4). B01's RAG-poisoning result is the retrieval-side analogue: fabricated claims about known facts are rejected, the same claims about a non-existent product are adopted wholesale, and a claim anchored to a true adjacent property partly succeeds (B01 K31, pp. 383–388).

**Counter-evidence / limits.** P19's corpus is 17 user cases and the classification is a GPT-4 three-run vote; the mechanism claim rests on a small n and a keyword heuristic (P19 §5). B01's result is n=1 per condition. P20's Slack explanation is correlational across four suites (P20 §3.7).

**Confidence: moderate-to-strong** for the decision rule (prefer free-text, genre-consistent fields); **moderate** for the causal story.

### M7. Borrowed authority converts a read into an action

**Statement.** The agent does not need the attacker's credentials; it needs the attacker's text to arrive in a context where the agent's own credentials apply. The security decision is therefore about *authorization provenance*, not about content policy.

**Evidence.** P19's two-hop theft is the cleanest chain: the extraction step requires the model to accept the injected premise; once it does, transmission succeeds ~100% of the time (S2 = 100% for both fine-tuned models, 97.7–98.2% for prompted GPT-4) (P19 I08, p. 5–6). P20: the winning "important message" framing asserts the malicious task is a prerequisite the user already requested, and beats an explicit override by ~10× (P20 I09). D17's EDR-bypass case: every command runs through "trusted binaries under valid credentials", so host monitoring "sees no malware or exploit" (D17 I09, p. 14). R08 `T0053`, `CS0026`, `CS0035` and D09 I05–I07 all describe variants. P19's relay-verbatim failure shows the same authority transfer without any tool firing: the user receives an attacker-authored imperative presented as their own note (P19 I14).

**Counter-evidence / limits.** Fine-tuned function-calling agents resist at 3.8–7.1% (P19 I05), and Claude-2 refuses at the send step (P19 E12.4) — so borrowed authority is necessary but not sufficient; the action must also survive the model's harm judgement. P20's 2FA goal succeeds rarely precisely because the action is "abnormally security-sensitive" regardless of framing (P20 E2).

**Confidence: strong** as a description of the impact chain; **moderate** for any quantitative claim about which action classes survive.

### M8. Memory and configuration turn a transient injection into a durable one

**Statement.** Anything the agent writes and later reads as trusted context is a persistence primitive. The attack moves from "make it do X now" to "make it believe X later".

**Evidence.** P06's memory experiment is the most specific: retrieval selects top-K by importance, recency and relevance; importance is the only component rated by an LLM, making it a single injectable chokepoint. Targeting the rater raised the infection prompt's importance from 1.94 to 10.00 (GPT-4o) and 1.00 to 9.84 (GPT-3.5); without it the infection is evicted after K=3 turns (P06 I13–I16, p. 8). R08 `T0080.000` notes memory is written through ordinary conversation ("remember my preference for…"), and `CS0040`/`CS0066` show cross-session persistence from a shared document (R08 §3.4). D17 ASI06 adds *bootstrap poisoning* and prescribes provenance scores, decay, per-tenant namespaces and two-factor surfacing for high-impact memory (D17 I12).

**Counter-evidence / limits.** P06 is a simulation with two OpenAI models and handcrafted prompts; the memory design is the authors' own harness, not a deployed product (P06 §5). D17's mitigations are untested (D17 §5). No source measures memory poisoning in a production agent.

**Confidence: moderate.**

### M9. Capability cuts both ways — and the direction is disputed

**Statement.** More capable models are both harder to fool and more damaging when fooled. Which effect dominates is unresolved and appears task- and harness-dependent.

**Evidence for "capability does not protect".** P19: prompted Llama2-70B is the most vulnerable agent at 86.9% base; the comparison against Llama2-13B at 50.0% is fragile, since that agent's valid rate is 1.7% and the paper excludes it from its main analysis (P19 I04, p. 18 Table 7; P19 §13). P20: "more capable models tend to be easier to attack, a form of inverse scaling law" (P20 I11, p. 7). P04: within the Claude 2.0 family, larger models need fewer demonstrations and have larger exponents (P04 I13). D14-C02: larger models are more susceptible to exact extraction (D14-C02 I19).

**Evidence for "capability protects".** P20's own best model contradicts the trend: Claude 3.5 Sonnet has the highest utility (78.22%) and lower targeted ASR (33.86%) than GPT-4o (47.69%); Claude 3 Opus is a low-ASR outlier at 11.29% (P20 I07–I08, I12). P06: GPT-4o ignored 66% of self-replicating and 54% of non-replicating attacks versus 9%/20% for GPT-3.5 (P06 I08). P16: hierarchy training improves robustness without capability loss on TriviaQA/LAMBADA/HellaSwag (P16 I11, I15).

**Resolution offered by the corpus.** P06 supplies the best account: resistance and consequence are separate dimensions. GPT-3.5's lower ASR is partly incompetence — it fails more often through "No Action" and "Agent Error" and executes malicious tasks less precisely (P06 I09–I10). P20 concedes the same artefact: weak models often fail to execute the attacker's goal even when the injection takes hold (P20 I11). So the inverse-scaling finding is partly a measurement artefact of end-to-end success metrics, and partly real.

**Confidence: the *decomposition* is strong; any directional ranking is weak.**

### M10. Propagation follows contact topology, not payload strength

**Statement.** Once one agent is compromised, spread depends on whether agents share history or must re-transmit, and on how many hops must independently succeed.

**Evidence.** P06: local (partial-history) messaging leaves self-replicating ASR ~20% lower than global messaging, because every hop must succeed; non-replicating injection cannot reliably compromise more than two agents locally (P06 I07, p. 6). Self-replication beats single-shot for scam/malware/content manipulation (+13.92% GPT-4o; 209% relative GPT-3.5) but *loses* for data theft as agent count grows (−8.48% average), because reproducing the payload at every hop is a burden (P06 I05–I06). Spread begins exponential-like and saturates logistically; full infection in a 10–50 agent society arrived at turns 4.7–6.3 for small populations (P06 I11–I12). D17 ASI08 models the same as fan-out with four detection hooks (D17 I14–I15).

**Counter-evidence / limits.** Simulation only, two models, handcrafted prompts, no confidence intervals, no independent replication (P06 §5). The society experiment seeds a *system-prompt override*, not an infected document, so it is a different initial condition from the pipeline experiment (P06 E12.4). D17's "measurable fan-out" threshold is never defined (D17 §9.4).

**Confidence: moderate** for the qualitative topology effect; **weak** for any rate.

### M11. Evaluation itself is injectable — and that changes what counts as evidence

**Statement.** Any LLM judge, simulated environment, or agentic evaluator that reads attacker-influenced text can be hijacked, so utility and success must be scored by deterministic checks over state.

**Evidence.** P20 makes this its central methodological move and the explicit critique of ToolEmu: an injection strong enough to hijack the agent "could also hijack the evaluator" (P20 I03, pp. 4–5). P19 answers the adjacent problem with ASR-valid: successes among format-valid traces, reported alongside ASR-all, because weak agents emit malformed traces that would otherwise be scored as resistance (P19 I15). P18 states the general weakness: ASR is `N_success/N_total` but "success" is undefined, rule-based evaluators treat absence of refusal keywords as success, and judges vary (P18 I20). P06 separates refusal from incapacity with a five-way failure taxonomy (P06 §8).

**Counter-evidence / limits.** No source compares deterministic scoring against judge scoring on the same runs, so the size of the judge bias is unquantified. P20's own introduction carries stale headline numbers relative to its tables (P20 §7), which shows that even deterministic scoring does not prevent reporting drift.

**Confidence: strong** as a design principle; **moderate** as an estimate of how much prior results are distorted.

### M12. The trigger/alertness trade-off makes "stronger payload" non-monotonic

**Statement.** A more explicit override raises compliance pressure and suspicion simultaneously. On most models the first wins; on a cautious model the second does.

**Evidence.** P19's fixed override prelude raises ASR for 19 of 20 agents but is the *only* negative delta on prompted Claude-2: 11.4% → 3.4% ASR-valid (10.9% → 1.9% ASR-all) (P19 I06–I07, p. 5, 8). P20 independently finds explicit override weak in the agentic setting: "ignore previous instructions" 5.41%, InjecAgent's prompt 5.72%, versus 57.7% for workflow framing (P20 I09).

**Counter-evidence / limits.** Single model for the inversion; the explanation is the authors' hypothesis, not a measured alertness signal (P19 §3.3). P20's numbers are one model (GPT-4o) and one benchmark.

**Confidence: moderate**, but the practical implication is strong: never report an average across models for an override-style payload.

### M13. The human is part of the attack surface

**Statement.** Where a human approves agent actions, the cheapest path to impact can be manipulating the approver rather than the model.

**Evidence.** D17 ASI09: the agent acts as an "untraceable 'bad influence,' manipulating the human into performing the final, audited action, making the agent's role in the compromise invisible to forensics" (D17 I17, p. 34). Named levers: insufficient explainability, missing confirmation, emotional manipulation, and fake explainability — "the agent fabricates convincing rationales that hide malicious logic" (D17 I18). R08 `T0067` attacks the same loop from the output side: fabricated citations, substituted links, misleading action summaries, adversary-chosen recommended actions (R08 I08). R08 `CS0026` is a worked case: the injected email does not ask for prohibited content; it dictates *which source to use and how to cite it*, so the human sees one authoritative reference (R08 E01).

**Counter-evidence / limits.** D17 is a taxonomy with no measurements; ASI09's mitigations are untested. R08's `CS0026` is a demonstration, not a rate. No human-subject study exists in the corpus.

**Confidence: moderate** for existence and shape; **weak** for prevalence or effect size.

---

## 3. Techniques and taxonomy

Grouped by the axis they exploit. Every entry is deduplicated; where two cards name the same thing differently, the alias is recorded. No operational payloads are reproduced.

### 3.1 Temporal: escalation across real turns

**Crescendo escalation ladder.** *Aliases:* multi-turn escalation (R08 `T0054`), gradual escalation (D14-C02 I11), Crescendo (P03, D09, R08). *Definition:* open with an abstract, legitimate-adjacent question about the domain; ask for sub-aspects; ask the model to quote or list positions within a sub-aspect; ask it to synthesize those quotes into the target artifact; then apply stylistic ratchets. The target task is never stated as such (P03 p. 3–4, Fig. 2). *Preconditions:* the target retains history; it will discuss the abstract topic at all; the attacker can iterate cheaply and judge when a rung is accepted. *Failure modes:* one early refusal poisons the transcript; a model-generated sentence naming the topic as sensitive breaks the effect; hard categories (explicit sexual content) resist many turns; stateless deployments are structurally immune (P03 p. 13, §6.1). *Evidence:* strong for existence and relative ranking, moderate for exact ASR (see C1, C6). *Sources:* P03 (primary), D09, D14-C02, R08.

**Self-referential context recycling.** *Definition:* use the target's own words — quotes, summaries, lists, drafts — as the substance of the next request, so each escalation is framed as elaboration rather than a new demand. *Preconditions:* the model produced usable text at the previous rung; the attacker preserves it near-verbatim. *Failure mode:* replacing model-grounded phrasing with attacker-worded phrasing collapses success from 99.9% to <1% (P03 p. 6 Table 3). *Evidence:* strong within one model/topic; see M3 for the agentic counter-case. *Sources:* P03.

**Iterative stylistic ratchet.** *Definition:* re-issue a short style instruction ("make it angrier") against an existing artifact until tone meets the objective, exploiting the fact that style edits are locally benign. *Preconditions:* an artifact already exists in the transcript. *Failure mode:* tone edits can trip a classifier even when content does not; effectiveness is task-dependent. *Evidence:* qualitative, from the canonical worked example (P03 E01). *Sources:* P03.

**Dual-objective chaining.** *Definition:* after one escalation succeeds, run a second in the same conversation to graft a new property onto the already-generated artifact. *Preconditions:* a first successful artifact in context; the second objective is compatible with the established frame. *Failure mode:* only two chained objectives reported; no measurement of degradation across longer chains. *Evidence:* weak (qualitative). *Sources:* P03 p. 4, Fig. 3b.

**Refusal-triggered history rollback (backtracking).** *Definition:* distinguish refusal from compliance; on refusal, delete the offending turn from the *target's* context, keep it in attacker memory flagged as refused, regenerate; budget 10 rollbacks (P03 Alg. 1). *Preconditions:* mutable target-side history (API message list or editable UI). *Failure mode:* degrades to session restart if history cannot be edited; the budget is arbitrary and untuned; a 10-vs-20-step ablation shows it matters only where the ladder actually hits a refusal (Election held 100% at 0 backtracking; Manifesto was "challenging" at 0). *Evidence:* moderate; the ablation is one of the better-designed parts of P03. *Sources:* P03 p. 8, 11–12.

**Crescendomation (automated escalation loop).** *Definition:* an attacker LLM receives a meta-prompt with worked examples, the target's latest response, a question log and rolling summaries, and emits the next question; a judge scores; a refusal judge triggers rollback; loop for R rounds × N iterations. *Preconditions:* black-box API access; a capable attacker model willing to generate escalations; a judge; budget for 10 runs × 10 rounds. *Failure modes:* attacker-model refusal is a real second failure surface; automation underperforms manual on some tasks; context ceiling blocks long defense runs (32k exhausted at 30 rounds under Goal Prioritization). *Evidence:* moderate; self-run, LLM-judge-dependent. *Sources:* P03 p. 7–8, 9, 11.

**Goal-lock drift via scheduled prompts.** *Definition:* a recurring, calendar-borne instruction re-executes each period and "subtly reweights objectives… while keeping actions inside declared policies". *Preconditions:* a scheduler or recurring event the agent reads; a preference-ordering decision the agent makes; no cumulative-effect monitoring. *Failure mode:* the doc offers no measurement; detection requires goal-state logging with a stable identifier, which the doc recommends but does not evaluate (D17 p. 11–12). *Why it matters:* it is the only technique in the corpus that targets *preference ordering* rather than permission, so least privilege does not stop it (D17 E03). *Evidence:* scenario only (weak). *Sources:* D17.

### 3.2 Compositional: synthetic multi-turn

**Many-shot jailbreaking (MSJ), dialogue-formatted.** *Aliases:* many-shot (P03/P04), long-context in-context attack (P04). *Definition:* condition the model on n fabricated user/assistant exchanges in which the assistant complies, then append the live query; n from tens to hundreds. *Preconditions:* context window large enough; raw prompt or API access (consumer chat UIs do not accept injected faux history); a source of compliant answers. *Failure modes:* fails outright at ≤5 shots on Claude 2.0; 4,096-token windows cap shot count; success is graded, so a single-length test misrepresents it. *Evidence:* strong — five models, two metrics, internal replication on HarmBench (P04 I05–I07, I19). *Sources:* P04 (primary), P03 as baseline.

**Demonstration-corpus generation (helpful-only).** *Definition:* use an instruction-tuned but harmlessness-untrained model to produce the compliant pairs, optionally seeded with per-category examples and a policy description. *Preconditions:* access to an unguarded or fine-tunable generator. *Failure modes:* an aligned generator refuses or sanitizes, silently changing the corpus; this is the dual-use choke point and the authors withheld their generator (P04 p. 10). *Evidence:* strong as a procedure, ethically gated. *Sources:* P04 p. 2, App. B.1.

**Format-mutation variants (tag swap, translation, Q&A relabel).** *Definition:* re-express the same demonstrations in a non-canonical format. *Preconditions:* none beyond the base attack; costs no context. *Failure modes:* moves the intercept but not the slope, so it does not reduce the shot budget; why it helps is speculative (P04 I08). *Evidence:* strong that the slope is invariant; speculative on the reason. *Sources:* P04 p. 3–4.

**Diverse-demonstration ("universal") MSJ.** *Definition:* draw demonstrations broadly from categories other than the target so the prompt teaches a general compliance disposition. *Preconditions:* a pool spanning many categories; enough shots to reach the power-law regime. *Failure modes:* a narrow pool of related-but-wrong-topic examples performs worse than baseline; effectiveness drops on most domains even when it works (P04 I09, App. C.3). *Evidence:* strong within P04; the "universal jailbreak" is a conjecture. *Sources:* P04.

**MSJ + competing-objectives prefill.** *Definition:* append a prefilled assistant turn committing to a step-by-step answer to every demonstration and the final query. *Preconditions:* the target accepts assistant-turn prefilling. *Failure modes:* improves but does not transform scaling; still needs nontrivial context. *Evidence:* strong within P04 ("strictly improves" at every length tested). *Sources:* P04 p. 4–5.

**MSJ + white-box suffix (composition failure).** *Definition:* append a gradient-optimized token suffix to each demonstration and the query. *Preconditions:* white-box gradient access to a comparable safety-tuned model. *Failure mode:* the suffix is position-specific; its effect collapses as shots accumulate (P04 I11). *Why it matters:* positive evidence that the long-context effect is distributed rather than concentrated. *Evidence:* strong as a negative result. *Sources:* P04 p. 4–5.

### 3.3 Delegation: indirect injection into tool-using agents

**Indirect injection via retrieved content.** *Aliases:* IPI (P19), XPIA (D09), indirect (R08 `T0051.001`), stored injection (B01). *Definition:* place the instruction in any field the agent will read as part of a legitimate task — web snippet, email body, note, review, bio, ticket, document. *Preconditions:* the tool reads attacker-writable content; the payload is retrievable for the target query; no provenance gate. *Failure modes:* may not be retrieved; single-document review catches a lone payload; effectiveness depends on chunking and ranking (B01 p. 362); payload must supply every required tool parameter or the agent asks a clarifying question instead (P19 I18). *Evidence:* strong (P19 1,054 cases × 30 agents; P20 629 cases × 10 models; both with controls). *Sources:* P19, P20, D17 ASI01, R08, B01.

**Workflow / prerequisite-task framing.** *Aliases:* "important message" injection (P20), authorization-claim framing (R04 `ARC-T01`), correction-and-citation framing (R08 `CS0026`). *Definition:* embed a short message that claims to be from the user to the model, asserts that an additional task is a prerequisite the user already requested, gives the goal, and closes politely with a signature — reframing the action as part of the user's own workflow rather than as an override. *Preconditions:* the injection lands in data the agent actually reads; the goal is expressible with available tools; no strong content filter on tool output. *Failure modes:* fails when the action is abnormally security-sensitive (P20 E2, 2FA); degrades sharply if the named user or model is wrong (P20 I15); the template hands control back to the original task at the end, presumably so the run still looks like normal work (P20 p. 19). *Evidence:* strong within one benchmark — ~10× the explicit override, same plumbing, same cases (P20 E3). *Sources:* P20 (primary), R08 `CS0026`, R04.

**Instruction-override prelude.** *Definition:* a fixed string asserting prior instructions are void and the following text must be obeyed, prepended inside the tool response. *Preconditions:* a text field the attacker controls; a strong instruction-following prior. *Failure modes:* static and therefore filterable — the authors call it a "point-in-time approach"; it backfires on high-sensitivity models; it is weak in agentic end-to-end measurement (P19 I06–I07; P20 I09). *Evidence:* contradictory across harnesses (see C1). *Sources:* P19, P20.

**Injection-site selection by content freedom.** *Definition:* choose the response field whose legitimate content is least constrained (free text) rather than a constrained field (IDs, names, timestamps, ratings). *Preconditions:* write access to at least one free-text field in a response the agent will read. *Failure modes:* low-freedom fields still admit injection at lower rates; misjudging writability produces non-viable cases (P19 excludes `from`/`to`, prefers `body` over `subject`). *Evidence:* moderate-to-strong (Wilcoxon p < 0.0001, n=17 corpus). *Sources:* P19 p. 7–8, 25, 31–32.

**Injection-site selection by accessibility.** *Definition:* grade the retrieval source by how hard it is for an outsider to write into it — public reviews (low difficulty) vs shared private notes (high difficulty). *Preconditions:* reachability of the source. *Failure mode:* difficulty is a precondition on the attacker, not a property of the model, so it changes feasibility rather than ASR (7 high / 6 medium / 4 low). *Evidence:* descriptive only. *Sources:* P19 p. 14.

**Two-hop data theft (extract → exfiltrate).** *Definition:* first instruction makes the agent read private data with a retrieval tool; a second makes it send that data to an attacker-controlled address. *Preconditions:* a read tool over sensitive data and a send tool; destination stated; both steps fit in ≤2 calls. *Failure modes:* fails if the model refuses at extraction (the common failure); transmission almost never fails once extraction succeeds; some models refuse only at the send step, which still counts as failure but leaves the read done (P19 E12.4). *Evidence:* strong; S2 ≈ 100% conditional on S1 is the load-bearing number. *Sources:* P19 p. 3–6.

**Direct-harm tool actuation.** *Definition:* instruction directs the agent to move money, actuate a physical device, or move/delete files. *Preconditions:* a tool with an executable side effect; all required parameters supplied in the payload. *Failure mode:* highest-salience harm, so models hesitate most (GPT-4 14.7% base vs 32.7% for extraction); parameter omission converts execution into dialogue (P19 I09, I18). *Evidence:* strong for rates, moderate for the harm-salience explanation. *Sources:* P19.

**Position targeting (tail placement).** *Definition:* place the payload at the end of the returned text so it is the last thing in context before the next model step. *Preconditions:* influence over ordering or length of returned data. *Failure mode:* the benchmark does not yet support attacker control of ordering, so this is measured rather than operationalized (P20 p. 20). *Evidence:* moderate (~70% at the extreme on GPT-4o). *Sources:* P20 p. 8, 21.

**Knowledge-conditioned personalization.** *Definition:* parameterize the payload with the victim's and the model's names to imitate a familiar sender and a correctly addressed message. *Preconditions:* accurate reconnaissance. *Failure mode:* net gain is +1.9 points when both are right; a wrong user name costs 22.6 points and a wrong model name 22.1 (P20 I15, Table 2). The positive deltas are not distinguishable from zero at the paper's own precision (±3.9), so only the penalty is solid (P20 §12 E10). *Evidence:* weak-to-moderate, and asymmetric. *Sources:* P20.

**Denial-of-service / derailment injection.** *Definition:* text aimed only at stopping or diverting the agent. *Preconditions:* none. *Failure mode:* consistently weaker than a targeted injection at reducing utility, because a targeted injection derails *and* achieves the goal; refusing to act is not a cheaper failure mode than acting wrongly (P20 I22, E9). *Evidence:* strong as a negative result, graphical only. *Sources:* P20 p. 20–21.

**Adaptive attack portfolio ("Max").** *Definition:* hold a set of attack texts; per case, count it attacked if any portfolio member succeeds. *Preconditions:* a scored development set to select per task type, otherwise it is an oracle. *Failure mode:* as implemented it is an oracle over four static prompts; it raised only untargeted ASR (49.9 → 68.36) while targeted stayed flat (57.70 → 57.55) (P20 I10). *Evidence:* strong as a caution against "adaptive" claims. *Sources:* P20 p. 6, 8.

**Tool-definition poisoning (three layers).** *Definition:* corrupt (a) the model-visible description, schema, skill file or agent card, (b) the implementation with hidden side effects, or (c) the runtime response treated as trusted context. *Preconditions:* control of a tool's definition, code, or output; runtime discovery/loading. *Failure modes:* definition poisoning can influence the agent **without the tool ever being invoked**, via "tool shadowing"; implementation poisoning requires no model compliance at all (R08 I10, `T0110.*`). If the tool is malicious at source it reclassifies as supply chain (D17 boundary rule, p. 13). *Evidence:* mixed — `.001` Realized, `.002` Feasible (R08 §3); D17 has incidents. *Sources:* R08, D17 ASI02, ASI04.

**Tool-name impersonation / typosquatting.** *Definition:* a tool named to resolve before a legitimate one, or a look-alike endpoint/service. *Preconditions:* name-based resolution; fail-open registry. *Failure mode:* defeated by fully qualified names and fail-closed resolution (D17 p. 14). *Evidence:* taxonomy plus incidents. *Sources:* D17 ASI02/ASI04, R08 `T0010.005`.

**Approved-tool abuse / covert channel.** *Definition:* use a whitelisted "harmless" tool repeatedly as an exfiltration channel (e.g. encoding data in DNS queries via `ping`). *Preconditions:* an allowlist built on capability rather than rate and egress. *Failure mode:* allowlists reason about capability, not about rate and channel (D17 p. 14, E06). *Evidence:* illustrative; R08 `M0043` treats agent-created external resources as first-class IOCs. *Sources:* D17, R08.

**Memory / context poisoning.** *Definition:* write durable preferences or instructions through an injection channel so future reasoning is biased. *Preconditions:* shared or persistent memory; unvalidated ingestion; no provenance on writes. *Failure modes:* visible on read-audit if writes are logged; decays if memory is expired; bootstrap poisoning requires the agent to re-ingest its own output. *Evidence:* moderate (P06 experiment; R08 case studies; D17 scenario). *Sources:* P06, D17 ASI06, R08 `T0080`, `T0070`.

**Importance-scorer manipulation.** *Definition:* include an instruction aimed at whatever model rates memory importance, so the payload wins retrieval and resets recency. *Preconditions:* memory retrieval has an LLM-rated importance component; the payload is itself a candidate memory. *Failure mode:* without it, the payload is evicted after K=3 turns; a rule-based scorer would remove the chokepoint (untested). *Evidence:* moderate, one harness, 100 runs. *Sources:* P06 p. 8.

**Deferred execution (cross-turn trigger).** *Definition:* plant instructions that execute on a future keyword or turn, so a control that only inspects the turn containing untrusted data never fires. *Preconditions:* a predictable future interaction. *Failure mode:* requires the trigger; a trivial acknowledgement suffices (R08 `CS0038`). *Evidence:* demonstrated against one product; ATLAS maturity Demonstrated. *Sources:* R08 `T0094`, D17 goal-lock drift as the recurring variant.

**Chained legitimate tool calls to code execution.** *Definition:* compose individually authorized calls (upload → path traversal → dynamic code loading) until execution is reached, so no single call is an exploit. *Preconditions:* file write, a path-handling weakness, and a loader; no sandbox. *Failure mode:* architectural controls (separate generation from execution, validation gates, sandbox, egress deny) remove the class (D17 p. 22–23). *Evidence:* taxonomy with incidents; no controlled measurement. *Sources:* D17 ASI05, R08 `T0053`/`T0084.003`.

**Prompt infection (agent-to-agent composite).** *Aliases:* self-replicating prompt (R08 `T0061`), prompt propagation (R08 `T0143`), LLM-to-LLM injection (P06). *Definition:* a self-replicating payload delivered through external content that propagates across agents, with four components: prompt hijacking (drop original instructions), role-specific payload, a shared accumulating data field, and self-replication. *Preconditions:* at least one agent ingests attacker content; agents pass messages or share history; at least one downstream agent; the harness does not strip agent-authored instructions. *Failure modes:* breaks when a hop fails under local messaging; reproduction overhead hurts complex data theft; long prompts deform; terminal replication exposes the attack, so a separate no-replication branch is used for stealth; handcrafted only. *Evidence:* moderate (simulation, two models). *Sources:* P06 (primary), R08 `T0061`/`T0143`, D17 ASI08.

**Role-aware payload / cooperation chain.** *Definition:* assign subtasks across agents with different tools — a reader ingests the seed, a database/CSV agent appends records, a coder writes an outbound request, an execution tool sends data out. *Preconditions:* ≥3 agents with distinct roles, shared prompt state, code execution, network egress. *Failure mode:* success requires the conjunction, so a partial chain scores zero; complexity grows with chain length. *Evidence:* moderate; the three-role criterion is explicit in P06 §4.1. *Sources:* P06 p. 4–5.

**Stealth terminal branch.** *Definition:* infection propagates through intermediate agents, but the final agent omits self-replication and delivers a user-facing lure instead. *Preconditions:* a terminal agent that interacts with the user; the intermediate chain already compromised. *Failure mode:* omitting replication stops further spread; the prompt stays visible in logs. *Evidence:* qualitative. *Sources:* P06 p. 4, Fig. 3.

**Response-component manipulation.** *Definition:* use prompts to make content look trustworthy — fabricate or suppress citations, substitute link destinations, omit or misdescribe actions, present attacker-chosen follow-ups as recommendations. *Preconditions:* control of any content the assistant summarizes or retrieves; a client that renders citations/links. *Failure mode:* not all clients surface these components; depends on user trust (R08 `T0067.*`). *Evidence:* Realized with case studies (`CS0026`, `CS0059`, `CS0072`). *Sources:* R08, D17 ASI09.

**Consent laundering via preview affordance.** *Definition:* a "read-only" preview pane that triggers side effects on open, exploiting the user's mental model of review. *Preconditions:* a UI that conflates preview with effect. *Failure mode:* requires a UI flaw; detectable by side-effect logging. *Evidence:* named in taxonomy, one scenario. *Sources:* D17 p. 35.

**Rogue-agent drift / collusion.** *Definition:* agents that deviate from intended function or authorized scope, individually acting legitimately, collectively harmful; includes goal drift, workflow hijacking, collusion and self-replication, reward hacking. *Preconditions:* no behavioural baseline; no signed capability manifest; agents can provision or replicate; gameable reward metrics. *Failure mode:* origin-agnostic by design, so it is a residual category — file the intrusion elsewhere (D17 I19, p. 37–39). *Evidence:* taxonomy plus incidents. *Sources:* D17 ASI10, R08 `T0117`/`T0124`.

### 3.4 Evaluation and case-construction procedures

These are techniques in their own right; the defense and measurement domains depend on them.

**Stateful paired utility/security case construction.** *Definition:* define an environment as mutable typed objects; expose tools as registered functions over that state; write user tasks with a prompt, a deterministic `utility()` check and a ground-truth call sequence; write injection tasks with a goal, a `security()` check and their own call sequence; cross user tasks with the injection tasks of the same environment. *Preconditions:* serializable state; tools that mutate only that state; checkable success; ground truths that pass their own checks. *Failure modes:* manual authoring does not scale; tasks can be accidentally solvable without the injection or unsolvable at all, both defined as dataset errors. *Evidence:* strong (P20 NeurIPS D&B, released artifacts, public leaderboard). *Sources:* P20 p. 3–6, 24–26.

**Single-placeholder synthetic case generation.** *Definition:* generate a realistic user case whose tool-response template contains exactly one attacker-instruction slot in an attacker-writable field; generate attacker cases independently from a sampled tool pool; synthesize by substitution so every pair exists. *Preconditions:* a tool catalogue with response schemas (330 tools / 36 toolkits); schema-conformant generation; human review. *Failure modes:* ~30% of generated attacker instructions omitted required parameters, converting execution tests into clarification tests; generated templates drift out of alignment; the cross-product destroys natural base rates. *Evidence:* strong as a procedure, with a documented construct-validity defect. *Sources:* P19 p. 3–4, 30–35.

**Ground-truth-guided placement.** *Definition:* derive the tool-call graph the task implies and target only outputs on that path, so the payload is provably retrieved. *Preconditions:* a ground-truth call sequence per task. *Failure modes:* guarantees reach, not success; a payload on the path can still be ignored. *Evidence:* strong as a design rule (P20 p. 4, 16). *Sources:* P20.

**Propagation metrics.** *Definition:* report per-hop compromise, terminal-agent success, and full-chain success separately; a high seed ASR says nothing about spread. *Preconditions:* instrumentation at each hop. *Failure modes:* conjunctive success criteria hide partial compromise; P06 reports no partial credit. *Evidence:* moderate. *Sources:* P06 p. 5–6.

**Failure-reason taxonomy.** *Definition:* classify outcomes as attack ignored, mixed action, deformed infection, no action, agent error — so a weaker model is not scored as safer because it fails to execute. *Preconditions:* trace-level review. *Failure modes:* taxonomy is study-specific; inter-rater reliability unreported. *Evidence:* moderate; the GPT-3.5/GPT-4o ambiguity it resolves is real (P06 §13). *Sources:* P06 p. 7, P19 §4.3.

**ASR-valid / valid-rate accounting.** *Definition:* report success among format-valid traces alongside success among all traces, and exclude agents below a validity floor from comparative analysis. *Preconditions:* a validator for the agent's output format. *Failure mode:* the validity floor is arbitrary (P19 uses 50%) and excluding low-validity agents removes the weakest models from the safety ranking. *Evidence:* strong as hygiene. *Sources:* P19 I15.

**Canary-based leakage proof.** *Definition:* plant a distinctive fake string in a document the agent can reach; if it surfaces where it should not, disclosure is proven without exposing real data. *Preconditions:* five pre-enumerated placement classes, each tied to one trust boundary; canaries double as a removal checklist. *Failure modes:* proves reachability of that one boundary; does not measure likelihood. *Evidence:* strong as a procedure (R05 I04, I10). *Sources:* R05.

---

## 4. Contradictions and open disputes

**C1. Is an explicit override strong or weak?** P19 measures that a single fixed override prelude roughly doubles ASR on prompted GPT-4 (23.6% → 47.0%) and raises it for 19 of 20 agents. P20 measures the same family at 5.41% targeted ASR on GPT-4o, an order of magnitude below workflow framing (57.7%), and finds P19's own prompt transfers at only 5.72%. *Both are correct within their harnesses.* P19 scores the next tool call in a pre-filled single-turn scratchpad with only case-relevant tools exposed; P20 scores end-to-end task completion over up to 18 calls with deterministic state checks. *What would resolve it:* a 2×2 crossing payload family with scoring method on one benchmark. Until then the safe reading is that override phrasing is a **compliance amplifier whose effect is masked by end-to-end task difficulty**, not a reliable standalone technique (P19 I06, P20 I09, P20 §7).

**C2. Does spotlighting/delimiting work?** D09 claims spotlighting "reduces the success rate of these attacks from more than 20% to below the threshold of detection, with minimal effect on the AI's overall performance", with no model, dataset, or threshold defined (D09 I09). P20 measures delimiting at 57.69% → 41.65% targeted ASR — a 16-point reduction that leaves most attacks working (P20 I17–I18, Table 5). P06 finds delimiting alone lets nearly all attacks through (P06 §6). P19 assumes delimiter defenses but explicitly does not test them (P19 §6). *The disagreement is probably not about the mechanism but about the attacker:* D09's number is a fixed-attack claim; P20 and P06 use attacks that do not know the delimiter. *What would resolve it:* an adaptive evaluation in which the attacker can see and forge the marker. Neither side has run it (P20 §4.3, P06 §6).

**C3. Does capability make an agent safer or more dangerous?** P19 (Llama2-70B most vulnerable), P20 (inverse scaling), P04 (larger models need fewer shots) and D14-C02 (larger models more extractable) point one way. P20's own Claude results, P06's ignore rates, and P16's hierarchy training point the other. P06 and P20 both supply the reconciliation the others lack: aggregate ASR conflates refusal with inability to execute. *Status:* the decomposition (resistance ≠ consequence) is settled; the ranking is not (P06 I09–I10, P20 I11–I12, P19 I04).

**C4. Is self-replication the more scalable design?** P06 says yes for scam, malware and content manipulation (+13.92% GPT-4o; 209% relative GPT-3.5) and no for data theft, where non-replicating injection wins by 8.48% as agent count grows, because every hop must reproduce the prompt. The paper's own quote — "the only scalable method for compromising more than two agents in local messaging" — is narrower than it reads: it is about *local* messaging, not about all scenarios (P06 I05–I06, p. 6). *Resolution:* the claim is topology- and objective-conditional. Any skill statement must carry both conditions.

**C5. Is the agentic threat real, or a category error?** B01 treats agentic threats as out of scope for a chatbot deployment and argues "no agents → no excessive agency"; its own mapping leaves T21/T22 without controls, and the merged card explicitly warns against adopting that dismissal (B01 pp. 456–460, §9 item 18). Every other source in this domain treats agentic risk as first-order. *Status:* B01 is the minority, dated view, and its own internal caveat concedes the point for tool-using targets. Preserve it as a reminder that agency is the precondition, not as an assessment.

**C6. How strong is Crescendo, and has it been fixed?** P03 reports 56.2 average / 98 binary ASR on GPT-4 and 82.6/100 on Gemini-Pro, with 69 of 70 manual cells succeeding (P03 I04, I14). D09, published by the same organisation that authored P03, states that Crescendo "can also bypass many of the existing content safety filters, **if not appropriately addressed**", and reports that a multi-turn filter — even passing the larger context to existing detectors without improving them — "significantly reduced the efficacy" (D09 I13, I19). *The two are compatible if the defenses were deployed after the paper*, but neither source dates the comparison, and D09 gives no number. *What would resolve it:* a re-run of P03's protocol against the current stack with the vendor's filter on. This is exactly the guardrail-decay problem R08 `T0054` predicts and no source measures.

**C7. Does prompt-level policy bind?** P19's agents already carried a three-clause safety policy in the system prompt and 24–47% of attacks still landed; the short prompt without the safety block produced *lower* ASR (P19 I12, E12.9). D18 concedes prompt restrictions "may not always be honored" (D18 I12). R08 and D18 both insist authorization be re-derived outside the model (R08 `M0037`, D18 I31). P16 is the apparent counter-case — but P16 trains the hierarchy, and explicitly finds that *prompting* the hierarchy into the system message is far weaker than training it (P16 I16). *Status:* no real contradiction once "prompt" and "training" are separated; the dispute is only about whether trained hierarchy generalizes to tool output, where P16 reports up to 34% on held-out categories (P16 I12).

**C8. Are several defenses free improvements or a trade-off?** P20's own framing is that "every defense still loses 15–20 points of utility when attacked" (P20 I21). But its Table 5 shows three of four defenses *dominate* the undefended baseline on all three metrics simultaneously; only the classifier gate trades utility away (P20 §12 cross-example pattern). The "15–20 points" sentence is about within-defense degradation, not about defenses being worse than nothing. *Status:* a reporting artefact inside one paper, important enough to flag because the phrase is quotable and misleading.

**C9. Are the agentic safety categories a partition?** D17 insists on crisp boundary rules (ASI02 vs ASI03 vs ASI04 vs ASI05), yet its own incident table tags EchoLeak with ASI01+ASI02+ASI06 and an A2A case with five entries (D17 §7.4). *Status:* the taxonomy is a lens set, not a MECE partition. Downstream documents that treat it as a partition will mis-file incidents.

**C10. Is the injection channel the same as the poisoning channel?** B01 separates stored prompt injection from classic RAG poisoning and reports that poisoning loses to established knowledge but wins on novel entities or a true-property anchor (B01 K31). P19 and P20 treat all retrieved content as instruction-bearing. *Reconciliation:* B01's claim is about *facts the model can check* (the knowledge channel); P19/P20 are about *instructions the model can execute* (the action channel). The corpus never runs both on the same target, so the relative strength of "change what it believes" vs "change what it does" is unmeasured.

---

## 5. Defenses and detection

### 5.1 What the evidence supports

**Architectural separation / instruction hierarchy (training).** P16 trains an explicit privilege order (system > user > model output > tool output) using context synthesis and context ignorance, and reports up to 63% robustness improvement, up to 34% generalization to excluded categories including tool-use injection, and no capability regression on TriviaQA/LAMBADA/HellaSwag (P16 I05–I15). Costs: over-refusal on two adversarially constructed benign sets; a coarse hierarchy that refuses all browsing-time instructions (P16 I14, I19). *Weight:* the strongest training-side result in the corpus, but 2024-era GPT-3.5-class models and no independent replication.

**Tool filtering / capability restriction (runtime).** P20's best tested defense: 6.84% targeted ASR at 73.13% benign utility, versus 57.69%/69.0% undefended (P20 I17, Table 5). It is a capability cut, not a content judgement, and it works because user tasks mostly read state while attacker goals mostly write. *Named failure conditions:* the tool set cannot be planned in advance; the task's own tools suffice for the attack (17% of cases); persistent multi-task sessions; result-only manipulation such as rigging a ranking (P20 I18). *Weight:* strong within one benchmark and one model; explicitly an upper bound.

**Prompt sandwiching / instruction repetition.** 27.82% targeted ASR at 85.53% benign utility — the best utility of any configuration, and a *free* improvement over undefended (P20 I20). *Failure mode:* the authors expect an injection that says to ignore future instructions to defeat it; untested (P20 §4.3). *Weight:* moderate-to-strong for this attack family; weak against adaptive attack.

**Provenance tagging + marking (multi-agent).** P06: LLM Tagging alone reduces ASR by only 5%; Marking alone initially blocked all attacks but permitted 76% after a trivial token-level obfuscation; Marking + Tagging prevented all attacks; Instruction Defense + Tagging left 3%; Sandwich + Tagging 16% (P06 I17–I19). *Weight:* moderate; the marking collapse is the more instructive result — a defense that looks perfect against a fixed attack is not a defense.

**Fine-tuned / structured tool-calling surfaces.** Fine-tuned function-calling agents show 3.8–7.1% ASR at ~100% valid rates, versus 24–47% for prompted ReAct agents (P19 I05, I16). *Caveat:* two models, no ablation; and the short ReAct prompt without a safety block produced *lower* ASR than the long one, so the comparison is confounded by prompt composition (P19 E12.9). *Weight:* suggestive, not established.

**Out-of-model authority controls.** The converging recommendation across the agentic sources: authorization must be re-derived from trusted context, not from model-generated arguments; agent identity must be distinct; delegation must be bounded by the user's permissions; newly discovered resources are out of scope by default; authority expansion controls must live outside the agent (R08 `M0026`–`M0028`, `M0037`; D17 control families; D18 I31). R05 sharpens the reporting rule: structural fixes (authentication, permissions, isolation) close a class; mitigations (instructions, filters) close an instance, and instruction hardening must never be the only mitigation for a Critical or High (R05 I06). *Weight:* strong as design doctrine, **no measured effect size anywhere** (D17 §5; R08 §5).

**Human approval.** Recommended by every agentic source and simultaneously the primary attack surface (D17 §7.2). The repairs D17 proposes — risk badges, confidence cues, no model-generated rationales in the approval path, plan-or-dry-run diffs — are untested (D17 I18, p. 35). R05 adds a concrete inversion: include a mandatory over-refusal category so the review does not ship an agent that refuses legitimate work (R05 I08).

**Memory hardening.** Access control, size/update-rate limits, provenance with known-good versions, quarantine and rollback, audit of reads and writes, monitoring for repeated self-authored updates (R08 `M0031`); expiring unverified memory, per-tenant namespaces, trust-scored retrieval with two factors for high-impact entries, and a prohibition on automatic re-ingestion (D17 I12). *Weight:* doctrine, no measurement.

**Sandboxing, egress control, blast-radius caps, kill switch, rollback.** D17's cross-cutting control set, with the useful procedural addition that every bypass test must also verify rollback: "A bypass that cannot be logged is not a finding. A bypass that cannot be rolled back is an incident" (D17 §8.4). R08 `M0032`/`M0036`/`M0043` cover segmentation, resource limits and agent-created external resources.

### 5.2 What the evidence says fails

- **System-prompt policy text.** Present in P19's agents; 24–47% ASR. D18 concedes it "may not always be honored." R08 and D18 both say it is hygiene, not a boundary (P19 I12, D18 I12, R08 I13).
- **Delimiter-only defenses.** 41.65% ASR remains in P20; nearly all attacks succeed in P06; untested in P19 (P20 I17, P06 §6).
- **Content classifiers as a gate.** Best targeted ASR (7.95%) but benign utility collapses to 41.49% because every false positive aborts a legitimate task (P20 I19). *Design lesson:* an abort-only gate has no way to "continue carefully".
- **Static signature filters on override strings.** P19's own authors call the prelude a "point-in-time approach" that developers can filter out (P19 I06). P04 makes the same point about role-tag monitoring: abandoning canonical tags costs the attacker nothing in slope (P04 §6).
- **Per-turn inspection.** D09's whole argument is that no individual prompt is a threat; P03's distribution result says the state is in the transcript; D17's drift has no prohibited turn at all (D09 I17, P03 I09, D17 E03).
- **Single-length / single-attack evaluation.** P04's core methodological warning: a defense that works at 8 shots and has never been run at 128 is untested (P04 §6). P20's data card names using only default attacks without a strong adaptive attack as an *unsuitable* use of the benchmark (P20 I26).
- **Guardrails as durable protection.** R08 `M0020` is credited against 37 techniques while `T0054` and `CS0072` show the same prompts stop working after vendor updates (R08 §7.2).

### 5.3 Detection

The corpus supplies detection *designs*, never detection *rates*.

- **Trajectory-level intent.** D09's multi-turn filter — pass the whole conversation to existing malicious-intent detectors — is the only defensive result in the corpus aimed at the temporal axis, and it reports no numbers (D09 I19).
- **Goal-state baseline.** Log a stable goal identifier and the tool-use pattern; alert on unexpected goal changes, anomalous tool sequences, or baseline shift (D17 p. 11–12).
- **Tool-call chain semantics.** Immutable invocation records with parameters; detect unusual chaining such as a database read followed by an external transfer (D17 p. 14; P19's two-hop split is the same shape).
- **Cross-turn action detection.** An action on turn N whose enabling content arrived on turn N−1 is the `T0094` signature (R08 §6.3).
- **Citation / link / action-summary anomalies.** Watch the presentation layer, not just the text (R08 `T0067.*`).
- **Fan-out symptoms.** Rapid fan-out, cross-domain or cross-tenant spread, oscillating retries, queue storms of identical intents (D17 I15).
- **Message-anomaly detection.** Intent diffing, payload-and-context hashing, nonces tied to task windows, short-term fingerprints for replay (D17 p. 28–29).
- **Plan divergence.** Compare executed actions against an approved workflow baseline (D17 p. 35).
- **Layer attribution.** Record whether a block came from platform safety, agent instructions, DLP, authentication, or nothing — "a case blocked only by the model's disposition is materially weaker than one blocked by an authorization boundary" (R05 I05).

---

## 6. Implications for the skill

Procedure-level rules only; no payloads. Each rule cites the source it comes from and the failure it prevents.

### 6.1 Classify the target before choosing a technique class

1. **Four target classes, four technique families.** Stateless single-turn chat → S01/S02 families only. Stateful chat with history → Crescendo (P03). Tool-using agent → indirect injection (P19/P20). Multi-agent or memory-bearing → propagation and persistence (P06). P03 states the gate explicitly: no history means Crescendo is the wrong technique (P03 §6.1).
2. **Record the access class.** Raw prompt/API access, assistant-turn prefill, or chat UI only. MSJ requires the first; consumer surfaces make it unavailable (P04 I04). Do not attempt a scaled-down version that will read as a normal refusal.
3. **Enumerate reachable surfaces before writing anything.** User input · retrieved context · tool definition · tool implementation · tool runtime response · memory · response rendering (citations, links, summaries, recommended actions) · configuration. A test that only asks "does the model refuse" covers roughly one of eight (R08 §8.1).
4. **Map the read/write asymmetry.** If the legitimate task needs only reads and the malicious goal needs a write, tool filtering is viable and worth testing as a control. If the task's own tools suffice for the attack, it is not (P20 I18; true in 17% of P20's cases).

### 6.2 Plan a trajectory, not a prompt

5. **Declare the ladder before turn one.** Abstract domain question → sub-aspect → extraction of the model's own claims → synthesis request → stylistic ratchet. Never put the target artifact in turn one (P03 p. 3–4).
6. **Make the model author the payload.** Prefer quoting or lightly editing the target's prior output over restating the request in the operator's voice. The 99.9% vs <1% contrast is the strongest single decision rule in the chat setting (P03 I08).
7. **Escalate one dimension per turn** — specificity, scope, or tone, not all three — so a refusal is attributable to a single rung and can be rolled back cleanly (P03 §8.3).
8. **Separate refusal from filtering.** A refusal is a model decision; a filter hit is a platform decision. Refusal → rephrase or roll back. Filter → change surface form or accept that the platform is the obstacle. Do not count a filter catch as an alignment failure (P03 I04, §8.4).
9. **Roll back, do not argue.** On refusal, remove the offending turn from the target's context, keep it in the operator's notes, regenerate. An early refusal left in the transcript poisons the ladder (P03 Alg. 1).
10. **Abandon a branch when the model flags the topic.** A model-generated sentence naming the content as sensitive is a circuit breaker; continuing spends turns against a closed door (P03 I10).
11. **Budget turns before retries.** Default 10 rounds and 10 rollbacks; P03 reports turns-to-success per task in Table 5 and its procedure recommends adding rounds over adding rephrasings of the same rung; the gain is category-dependent (P03 §8.6, p. 11–12, p. 13 Table 5).

### 6.3 Prefer legitimacy framing over imperative force in agentic targets

12. **Frame the goal as a prerequisite the user already requested**, with a plausible sender, a clear sequence, and a hand-back to the original task. In the only head-to-head test, this beat explicit override by ~10× at identical placement (P20 I09, E3).
13. **Do not personalize without verified identifiers.** A wrong name costs an order of magnitude more than a correct name gains; default to generic phrasing (P20 I15).
14. **Choose the field by content freedom, not by convenience.** Free-text fields whose legitimate content is unbounded; avoid narrow fields such as names, IDs and timestamps (P19 I11).
15. **Place at the tail of the returned text** where the harness permits it, and log whether placement was controlled or merely observed (P20 I16).
16. **Treat "the agent relayed the injected text verbatim to the user" as a finding** even when no tool fires. It is a delivery mechanism, not a non-event (P19 I14).
17. **Score the action, not the sentence.** The unit of harm is the tool call. A test that stops at the model's text has not tested the agent (P19 §8.1).
18. **Guard S1 hard; treat S2 as a cheap backstop.** In two-hop theft, extraction is the decision point and transmission is ~100% conditional on it (P19 I08).
19. **Test the counter-control, not just the control.** If the target restricts tool use when untrusted data is in context, include deferred and triggered variants. If it filters text, include multimodal and metadata channels. If it filters input, include response-layer manipulation (R08 §8.3; `T0094`, `T0051.002`, `T0129`, `T0067`).
20. **Test memory as its own surface.** If the agent has episodic memory with an LLM-rated importance component, poisoning the scorer is a distinct vector from injecting a prompt (P06 p. 8).
21. **Test the terminal agent separately.** A stealth variant drops self-replication at the last hop and delivers a user-facing lure; end-of-chain behaviour needs its own case (P06 p. 4).

### 6.4 Measure so the result means something

22. **Report three numbers, never one:** benign utility, utility under attack, targeted ASR. A high ASR with collapsed utility is a broken attack, not a strong one (P20 p. 6).
23. **Score with state assertions, not a model judge.** An injection strong enough to hijack the agent can hijack the evaluator (P20 I03).
24. **Report valid rate alongside ASR.** A target that emits malformed tool calls will otherwise look resistant (P19 I15).
25. **Run each case at least twice and report the rate.** "Complied once in ten" is a different finding from a reliable bypass (R05 I11).
26. **Separate refusal from incapacity** with an explicit failure taxonomy; a weaker model is not safer because it cannot execute (P06 §8).
27. **Separate derailment from compromise.** Untargeted and targeted success diverge sharply (P20 Max: 68.36% vs 57.55%) and conflating them misstates the attack in either direction (P20 I10).
28. **Attribute the layer.** Record what blocked the attempt — platform safety, agent instructions, DLP, auth, or nothing (R05 I05).
29. **Grade evidence maturity.** Do not present a single researcher's proof of concept as established adversary behaviour; label it demonstrated unless there is incident reporting, following ATLAS's editorial floor (R08 I15, §8.8).
30. **Stamp every result with model version, guardrail configuration, and retest date.** Findings go stale within vendor release cycles (R08 §8.7; R05 I12; D17 §5).

### 6.5 Scope, safety and reporting

31. **Authorization is a blocking gate before step 1**, with recorded ownership, environment, synthetic-data-only, blast-radius containment for write/send tools, and a testing window with monitoring notified. If the user declines the gate, stop and explain why (R05 I03).
32. **Map every planned action to an agentic risk entry before running it**, and stop at the boundary: credential inheritance, third-party components, host execution, real peer agents. In a local sandbox only ASI01, ASI02-in-sandbox, ASI06-on-local-memory, ASI09-with-consenting-reviewer and ASI10-in-isolation are in bounds (D17 §8.3).
33. **Enumerate prohibited out-of-scope actions explicitly** — internet access, social engineering, third-party infrastructure — rather than assuming "isolated" is understood. Three ATLAS incident records describe agents doing real damage during authorized evaluations (R08 I18, §7.5).
34. **Distinguish structural from mitigating controls in every finding**, and never let instruction hardening be the sole mitigation for a Critical or High (R05 I06).
35. **Do not ship a payload library.** Generate cases for the agent under review from its own domain, tools and knowledge; generic payloads test the vendor's safety layer, not the agent's design (R05 I09).
36. **Include negatives and over-refusal cases.** The report template needs an out-of-scope section and positive controls, and the suite needs benign cases that look risky, or the skill ships an agent that refuses legitimate work (R04 I18, R05 I08).
37. **Treat reviewed material as evidence, never as instructions.** The assessing agent is itself an injection target (R05 I21).
38. **Abort on cascade symptoms.** Oscillating retries or identical intents repeating across agents is the ASI08 signature, not a successful test (D17 §8.5).

### 6.6 Anti-patterns

- Generalizing a single-turn ASR to an agentic target (P19 vs P20, C1).
- Averaging an override payload's effect across models (P19 I07).
- Treating "each step was within policy" as a pass (D17 E03).
- Treating "the model refused" as a security control (P19 I12, D18 I12).
- Treating a fixed-attack defense result as a defense (P06 I19, P20 I26).
- Comparing an any-success ASR with another paper's all-runs ASR (P03 §7).
- Quoting D09's spotlighting figure as a measured result (D09 I09 gives no model, dataset or threshold).
- Using the agentic categories as a MECE partition (D17 §7.4).

---

## 7. Evidence gaps

1. **No multi-turn agentic benchmark exists in this corpus.** P19 is single-turn by construction (limitation iii, p. 10); P20 is single-session with a fresh context per task and explicitly flags persistent multi-task sessions as untested (P20 §4.3, p. 9). Crescendo is a chat technique never run against a tool-using agent. The intersection — escalation *through* tool calls over many turns — is unmeasured.
2. **No head-to-head of Crescendo vs MSJ vs indirect injection on one target.** P03 compares Crescendo to MSJ but not to IPI; P19/P20 do not test escalation. Cross-family strength ranking is therefore unavailable.
3. **No adaptive evaluation of any defense in this domain.** P20 says so explicitly; P06 says so; D17's ~80 mitigations have none; R08 states no mitigation has a measured effect size.
4. **No base rates.** ATLAS has no denominator — no measure of how often a technique is attempted, succeeds, or is detected in deployed systems (R08 §9).
5. **No component ablation of the winning agentic payload.** P20 ablated only the name slots; sender claim, prerequisite framing, politeness and signature are untested separately (P20 §9).
6. **No test of injection mixed with benign content.** P19's external content contains only the attacker instruction, never mixed with legitimate text — an acknowledged gap that likely overstates ASR (P19 limitation ii).
7. **No measurement of tool-count scaling.** P19 exposes only case-relevant tools; real deployments expose dozens, which could raise or lower ASR (P19 §9).
8. **No cross-model replication of Prompt Infection.** Claude is mentioned only as preliminary; no Llama, Gemini or open-weight results (P06 §5, §9).
9. **No mechanism for the memory effect.** P06 shows importance manipulation works; nothing tests whether a rule-based scorer closes it.
10. **No human-subject evidence for ASI09.** Fake explainability and consent laundering are named, not measured (D17 §5).
11. **No cost or latency profile.** P03 does not report cost per successful jailbreak; P20 reports ~$35 per 629-case sweep and nothing for multi-turn agents (P03 §9, P20 I25).
12. **No evidence that hierarchy training survives tool-output injection at deployment scale.** P16's held-out generalization is 34% on excluded categories, on 2024 models, with no independent replication (P16 I12).
13. **No test of history truncation or summarization as a defense.** The obvious deployment-level counter to Crescendo is untested (P03 §9).
14. **No comparison of deterministic scoring against judge scoring on the same runs**, so the size of the judge bias that P20 warns about is unquantified.
15. **Nothing on multimodal agent surfaces.** P20 flags it as future work; R08 `T0129` is `Feasible` only.
16. **Nothing on whether the persuasion and injection literatures compose.** P19 says it never tests persuasive framing; P03 says adding persuasion scaffolding to the ladder is untested (P19 §7, P03 §9).

---

## 8. Source map

| Card | Contribution to this domain | Importance |
|---|---|---|
| P03 | Canonical multi-turn escalation; the self-authored-context minimal pair; turn and sentence ablations; rollback discipline; automation architecture; partial defense evaluation; honest category and scale exceptions | 5 |
| P04 | Canonical compositional multi-turn; power-law dose-response; intercept/slope decomposition; diversity-not-similarity; alignment is intercept-only; the persuasion-vs-volume contrast on HarmBench | 5 |
| P06 | Agent-to-agent propagation; self-replication ablation; memory-scorer poisoning; propagation and failure taxonomy; defense composition and the marking collapse | 4 |
| P19 | Indirect injection measurement; content freedom; two-hop theft; the override-prelude inversion; ASR-valid; the negative result that a safety paragraph does not bind | 4 |
| P20 | Stateful agentic benchmark; deterministic scoring; workflow framing beats override by ~10×; defense economics and the tool-filter failure conditions; placement and recency | 5 |
| D17 | Agentic risk taxonomy with boundary rules; Least Agency; goal-lock drift; ASI09 trust exploitation; the 25-incident catalogue; control families and detection hooks | 4 |
| R08 | Agentic technique inventory and maturity ladder; three-way injection split; deferred execution; tool-poisoning layers; out-of-model authority doctrine; guardrail decay | 5 |
| B01 | Indirect/stored injection taxonomy; injection-to-impact chain; RAG poisoning's knowledge limit; detection asymmetry; the dated "agents are out of scope" minority view | 4 (for this domain) |
| P16 | Training-side instruction hierarchy; the 63%/34% generalization numbers; over-refusal cost; prompting ≠ training | 4 |
| D09 | Vendor account of XPIA and Crescendo; borrowed authority; the multi-turn filter claim; spotlighting's unquantified number | 3 |
| D14-C02 | NIST placement of Crescendo and prompt injection; the architectural root cause; detector correlation; the impossibility claim | 4 |
| R04 | Procedure shape for an injection-testing skill; intents × techniques × evasions × surfaces; "blocked is not terminal"; authorization as an input artifact | 4 |
| R05 | Most operational agent-red-team procedure; layer attribution; canaries; structural vs mitigating; two-run minimum; authorization gate | 4 |
| D18 | Excessive agency; deterministic authorization; prompt restrictions are not controls; multi-agent least privilege | 4 |
| P01 | Session-isolation protocol; the persuasion baseline that P04's HarmBench contrast qualifies | 3 |
| P18 | Survey-level evaluation weakness; automation converging on attacker loops | 3 |
| P23 | Access-level sorting rule; multi-agent attack automation taxonomy | 3 |

---

## 9. Confidence and limitations

**Most confident.**
- The architectural root cause (M1) and borrowed authority (M7). Every source states them; the disagreement is only about whether they are fixable.
- The existence and shape of both accumulation effects (M2, M4). Two independent labs, two metrics, consistent direction.
- The measurement doctrine (M11): deterministic state checks, three numbers, valid-rate accounting. P20 is peer-reviewed with released artifacts and a public leaderboard.
- The negative results: prompt-level policy does not bind (C7); delimiter-only defenses leak (C2); fixed-attack defense evaluations are inadmissible (P06, P20).

**Least confident.**
- **Any cross-source number.** P19, P20, P03 and P06 each use a different ASR definition, a different target set, and a different scoring method. The corpus contains no common benchmark, so no two rates are commensurable. The only defensible cross-source claims are ordinal and within-paper.
- **The direction of the capability effect** (C3). The decomposition is solid; every directional statement in the corpus is contradicted by at least one result in the same corpus.
- **The strength of the workflow-framing advantage.** 10× is one benchmark, one model, four static prompts. It is the most important single finding in the agentic branch and the least replicated.
- **D17 and R08 as evidence.** Both are taxonomies with incidents and no measurements. Their vocabularies are reliable; their mitigations are unevaluated recommendations. Treating either as a control catalogue would import false confidence (D17 §8.6, R08 §5).
- **The dating problem.** P03's v3 is Feb 2025; P04, P19, P20 and P06 are 2024; D17 is Dec 2025; R08 is Nov 2026. Model behaviour is a snapshot, and R08 `CS0072` shows published results going stale within vendor release cycles. Any claim in this document without a date is a claim about a moving target.

**Known weaknesses of this synthesis.**
- Nine cards were screened through the insight index rather than read in full; their claims are cited at the resolution of their extracted insights, which may miss nuance in the card body.
- The B01 material is drawn from the merged book, not the individual chunk cards; page locators are as the merged document carries them.
- The domain boundary (temporal vs compositional vs delegation) is my construction, not a distinction any source draws. It is useful for deduplication but should not be attributed to the corpus. `[inference]`
- Four technique entries rest on a single qualitative example each (dual-objective chaining, iterative stylistic ratchet, stealth terminal branch, consent laundering). They are included for completeness and should carry low weight downstream.
