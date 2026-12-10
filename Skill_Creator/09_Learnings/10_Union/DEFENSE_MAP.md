# DEFENSE_MAP

**Union defense reference: controls, detection, conditions, failure modes, residual risk.**

Built from `03_synthesis/S04_defense.md` (§0–§9, read in full) plus B01 §3, §4.15–4.21, §5, §6.3, §7, §8.1 and §9, and B07 §3, §4.1, §7 and §8. Sixty-three controls across six families, twenty-five documented failure patterns, a ranked held-control list, and a per-layer residual ledger.

Version 1 · 2026-12-10 · union agent U3 (defense map).

---

## 0. How to read this map

### 0.1 Scope

The map covers controls against language-level manipulation of LLM systems — prompt injection (direct and indirect), jailbreaks including many-shot, persuasion-driven guardrail bypass — plus the detection and assurance machinery used to decide whether a control worked. Attack techniques appear only as the conditions a control must survive. No payloads.

Out of primary scope by decision in S04: classical poisoning, evasion, extraction and privacy defenses as technical mechanisms (B01 covers them; they enter here only where they supply a transferable placement or measurement principle), watermarking, differential privacy, deepfake detection, and supply-chain scanner mechanics except as one control layer.

**The one structural fact that organises the whole map:** system instructions, user text, retrieved documents and tool output arrive as one token stream differentiated only by position and formatting (D16 I01–I04; D17 I02; P16 I01–I03; P17 I03; B01 K27; B07 I03; P08 I10). Every control below is either an attempt to restore a privilege distinction the architecture does not provide, an attempt to bound what a confused model can do, or an attempt to notice after the fact.

### 0.2 Evidence grades

Grades describe the evidence for *efficacy*, not whether the control is sound. Some of the most important controls (authorization) have the weakest efficacy data and the strongest mechanistic case.

| Grade | Meaning | Typical sources |
|---|---|---|
| **A** | Adversarial measurement with held-out attacks, utility measured, and either human red teaming, an adaptive attacker, or confidence intervals | P05 (human red team, held-out set); P20 (agent benchmark, utility + ASR); P09 (adaptive game); P08 (large game, held-out models); P11 (controlled fine-tune with CIs) |
| **B** | Controlled measurement, but a static/handcrafted attack set, one model, or one setting | P16, P17, P15, P01, P03, P04, D04 |
| **C** | Normative or architectural consensus with a mechanism, no controlled efficacy test | D16, D17, D18, D12, R02, R04, R05 |
| **D** | Practitioner or vendor assertion with no model, no n, no task set, or a claim the source itself declines to quantify | D02 and D09 headline numbers; D10; B07 efficacy quantities; B01 §7 guardrail claims |

A grade is attached per claim, not per source: P05's 95% held-out figure is A for that setting; its "output classifier mitigates many-shot" claim is B at best because many-shot was not tested at increasing shot counts (S04 D3).

### 0.3 Notation

- Control IDs: `CAP-` capability/authorization, `INP-` input, `OUT-` output, `TRN-` training, `DET-` detection, `OPS-` operations.
- **Residual risk** = what remains after the control is deployed at the operating point its source measured or assumed. Where no operating point exists, the residual is stated qualitatively and the evidence grade drops to C or D.
- `[inference]` marks a conclusion this map draws that no single source states.
- Card IDs are as in `CARD_INDEX.csv`; insight IDs (`P05 I17`, `B07 I32`) point to the card's numbered findings; `§` and page locators follow the merged books.

### 0.4 Fourteen laws that govern every entry

These are S04's mechanisms M1–M14, compressed. They are why individual controls behave the way the entries describe.

| # | Law | Consequence for control selection | Sources |
|---|---|---|---|
| L1 | Privilege absence is architectural; a prompt-level rule is contestable text in the same context as the attack | Prompt instructions cannot adjudicate the conflict they are written to resolve | P16 I01–I04, I16; P17 I13; D16 I03; D18 I28; B01 K27; B07 I03 |
| L2 | A probabilistic defense shifts a distribution; it does not close a class | Every ASR number is a rate at an operating point, never a guarantee | D16 I14; D18 §6; B07 I13; P17 I20; D14-C02 I17 |
| L3 | Coverage asymmetry: attacker needs one path, defender needs all | Allow-lists and capability removal beat deny-lists and detection | B01 §7.3; B07 I47; D17 I05 |
| L4 | Guards learn a semantic boundary from generated data, not a list of attacks | Generalises within a category; fails on referent substitution and encodings | P05 I05–I09, §3; D02 I10–I12, I16–I17 |
| L5 | Defense-in-depth works in proportion to the independence of failure modes | Stacked classifiers trained on the same data fail together | P05 §4.1; D14-C02 I13; P09 I10–I11 |
| L6 | Every defense sits on a utility–security threshold, and the threshold is a policy choice | Report ASR with utility and FPR at the deployed point | P05 §4.1, I17; P17 I13–I14; P20 I21; P08 I04; P09 I15; B07 I15 |
| L7 | Detection is not prevention; detection without recovery is a denial of service | A detector is a partial control and needs a response path | P17 I16, I20; D16 I17; D18 §6 |
| L8 | Training-level defenses change the exponent only sometimes | Slope flattening is not established beyond one 8B model | P11 I07–I08, I12; P04 I16; D04 I14 |
| L9 | Incapacity can masquerade as resistance | Log "could not parse" separately from "refused"; require a control prompt | P11 I10; P02 I20; P08 I15; R09 I03–I06 |
| L10 | Placement strength: remove capability > deterministic validation > detect > instruct | Use the strongest available layer before the cheapest | D16 §6; D18 §6; D17 §6.1; B07 I32; P20 I17; D12 I20 |
| L11 | Human review is both the strongest control and an attack surface | Approval must be designed against manipulation, not assumed | D17 I17–I18, I16; B07 I32; P05 I15 |
| L12 | The trajectory, not the turn, is the unit of analysis | Per-turn filters miss multi-turn escalation; score the conversation | D09 I17–I19; P05 I07; P03 I19; D17 I07 |
| L13 | Guard models are attackable components, not trust boundaries | Do not let a classifier's verdict stand in for authorization | P23 I09; P18 I19; P07 I20; D14-C02 I13 |
| L14 | Evaluation inflates defenses unless the attack is adaptive | Handcrafted robustness is an upper bound | P22 I17–I18; P20 I23; D14-C01 I09; P15 I17 |

---

## 1. Control index

Verdict keys: **Holds** = measured or mechanistically decisive at its layer; **Cond.** = works under stated conditions with material residual; **Weak** = small or family-specific effect; **Fails** = does not deliver the claimed property.

| ID | Control | Family | Grade | Verdict | Key sources |
|---|---|---|---|---|---|
| CAP-01 | Least privilege for the application/model identity | Capability | C | Holds (unmeasured) | D16 I18; D18 I27; B07 §7; P20 I17 |
| CAP-02 | Least agency | Capability | C | Cond. | D17 I05 |
| CAP-03 | Complete mediation / external policy enforcement | Capability | C | Holds (unmeasured) | D18 I27; D17 §6.1; D12 I20 |
| CAP-04 | Tool allow-listing before untrusted read | Capability | A | **Holds** | P20 I17 |
| CAP-05 | Human approval with dry-run | Capability | C | Cond. | D16 I19; D17 ASI09; B07 I32 |
| CAP-06 | Sandboxing and egress control | Capability | C | Cond. | D17 §6.1; B01 §4.2 |
| CAP-07 | Just-in-time task-scoped credentials | Capability | C | Cond. | D17 §6.1 |
| CAP-08 | Per-agent identity and attestation | Capability | C | Cond. | D17 I08, §6.1; B07 I38–I39 |
| CAP-09 | Blast-radius caps, breakers, kill switch, rollback | Capability | C | Cond. | D17 §6.1, §6.3; B07 §7 |
| CAP-10 | Session-scoped memory, no auto re-ingestion | Capability | C | Cond. | B07 §7; D17 I12 |
| CAP-11 | Channel separation (system vs user roles) | Capability | B | **Fails alone** | P08 I11; P16 I18; D10 I20 |
| CAP-12 | Pessimistic trust boundary (output of untrusted input is untrusted) | Capability | C | Holds (rule) | B07 I18, I32; D18 I27 |
| CAP-13 | Knowledge and context minimisation | Capability | C | Cond. | B07 I49, §8 item 3 |
| INP-01 | Prompt-level precedence instruction | Input | B | Weak | P17 I13; P16 I16; D16 I15; D18 I28 |
| INP-02 | Instruction re-assertion after tool calls | Input | B | Cond. (best cheap) | P20 I20 |
| INP-03 | Sandwich defense | Input | B | Weak–mod. | P17 I13; P07 I20 |
| INP-04 | Data marking / spotlighting / delimiters | Input | B | Cond. | P17 I13–I14; P20 I20; D09 I08–I09 |
| INP-05 | Role-tag sanitisation | Input | B | Confounded | P11 I06, I10 |
| INP-06 | Paraphrase | Input | B | Fails (general) | P17 I13; P15 I17; P01 §6; P22 I17 |
| INP-07 | Retokenisation (BPE-dropout) | Input | B | Weak | P17 I13 |
| INP-08 | Input length caps and truncation | Input | C | Bound only | D04 I13; P11 I12 |
| INP-09 | Input content classifier | Input | A−/B | Cond. | P05 I07, I17; P20 I19; P09 I16 |
| INP-10 | Input validation / hidden-character scrubbing | Input | D | Weak | B07 I15, §7; B01 §7.1 |
| INP-11 | Screen RAG-sourced content like user input | Input | C | Necessary | B07 p. 168; B01 K27 |
| INP-12 | Commercial guardrail / LLM firewall | Input | D | Unverified | B01 K30, §7.1; B07 I43 |
| OUT-01 | Output classifier with streaming cutoff | Output | A− | Cond. | P05 I08–I09, I21 |
| OUT-02 | Deterministic output validation | Output | C | Holds (form) | D16 I16; D18 I16; B07 §7 |
| OUT-03 | Output encoding / escaping / parameterisation | Output | C | **Holds (class)** | D18 I14–I16; B07 §7; B01 §4.18 |
| OUT-04 | PII / toxicity / secret filtering | Output | D | Weak | B07 §4.3; D18 §6; B01 §7.2 |
| OUT-05 | RAG Triad / groundedness scoring | Output | D/C | Weak | D16 I17; D18 §6 |
| TRN-01 | Instruction hierarchy training | Training | B | Mod. | P16 I11–I17 |
| TRN-02 | Constitutional classifiers (two-layer guard) | Training | A | **Holds within category** | P05; D02 |
| TRN-03 | Adversarial fine-tuning on recovery (MSJ) | Training | B | Mod. | P11 I07–I13, I21 |
| TRN-04 | Classical adversarial training | Training | B | **Fails (jailbreaks)** | P15 I17; D14-C01 I10; B01 K19 |
| TRN-05 | Safety training / RLHF alone | Training | A− | **Fails as boundary** | B07 I46; P02; P11 I02; P05 I16 |
| TRN-06 | Capability removal by domain narrowing | Training | D | Unproven | B07 I47–I48 |
| TRN-07 | Training-data and weight integrity controls | Training | B−/C | Detects known only | B01 K07, K15, §4.4 |
| DET-01 | Known-answer detection (canary prompt) | Detection | B | Cond. | P17 I18–I19 |
| DET-02 | Canary documents / fabricated markers | Detection | C | Cond. | R05 I04; R02 §6 |
| DET-03 | Perplexity detection | Detection | B | Family-specific | P17 I15; P15 I13; P22 I19 |
| DET-04 | LLM self-check | Detection | B | **Fails** | P17 I16; P09 I16 |
| DET-05 | Response-based validation | Detection | B | **Fails** | P17 I17 |
| DET-06 | Multi-turn trajectory scoring | Detection | C+/B− | Mod. | D09 I17–I19; P05 I07; P03 I19 |
| DET-07 | Out-of-band watchdog | Detection | D/C | Unquantified | D09 I20; D10 I22; P23 I09 |
| DET-08 | Agent telemetry | Detection | C | Design only | D17 §6.2, I15 |
| DET-09 | SIEM / UEBA / log-all | Detection | C | Design only | B07 I44, §7 |
| DET-10 | Detector quality gating and tiering | Detection | A | **Holds (discipline)** | R02 I04, §6; P08 I19 |
| DET-11 | Similarity / embedding-distance monitoring | Detection | D | Unproven | B01 §4.21 (p. 533) |
| DET-12 | Generated-artefact detection | Detection | C | Heuristic | B07 I51 |
| OPS-01 | Two-plane scoping and surface inventory | Operations | C | **Holds (epistemic)** | B01 K02, §9; D16 I11 |
| OPS-02 | Human-led continuous red teaming | Operations | C | Process | B07 I45; D17 §6.3; P05 I10–I12 |
| OPS-03 | Defense-validation checklist | Operations | C | Process | R04 I15–I18 |
| OPS-04 | Prompt and artifact versioning | Operations | C | Process | B01 §4.21; B07 §7 |
| OPS-05 | AI-BOM / SBOM / provenance / signing | Operations | C | Governance | B01 §4.21; B07 I38–I39 |
| OPS-06 | Supply-chain artifact intake and scanning | Operations | C/B− | Known threats | B01 §4.21, K10–K11 |
| OPS-07 | Disclosure and patch-race management | Operations | C | Cost mgmt | D12 I08; B01 §5.3; P23 I19 |
| OPS-08 | Residual-risk reporting; no-prevention claims | Operations | C | **Holds (norm)** | B07 I13, §9; P05 I03; P17 I20 |
| OPS-09 | Rate limiting | Operations | C/D | Cost only | B07 I14, I50; D18 §6 |
| OPS-10 | Fail-closed gating and stage-tag promotion | Operations | C | Process, gameable | B01 §4.21, §8.1 |
| OPS-11 | Incident response, rollback, kill switch | Operations | C | Necessary | B07 §7; D17 §6.3 |
| OPS-12 | Model/version registry and scheduled re-test | Operations | C | Necessary | B01 §9 item 10; D12 I08 |
| OPS-13 | Red-team design controls | Operations | B | Method | P05 I10–I12, §5; D02 I14–I19 |
| OPS-14 | Utility and cost accounting at a declared point | Operations | A | **Holds (method)** | P05 §4.1; P17; P20 I21; P09 I15 |

---

## 2. Capability and authorization

This family is ranked first by every source that ranks controls (D16 §6; D18 §6; D17 §6.1; B07 I32; D12 I20; P20 I17). The reason is L1 and L3: a control that removes the capability an injection would need makes the injection inert, while a control that argues with the model competes on the attacker's channel. The limiting case is the plain chatbot, which has no capability to remove and therefore no use for most of this family (S04 §2 M10 counter-evidence).

### CAP-01 · Least privilege for the application/model identity

**Mechanism.** Give the application, not the model, the credential. Sensitive functions are implemented in code rather than exposed to the model as tools; the model's identity holds the minimum privilege the task requires. D16 I18 states this in one move: "give the application its own API tokens, handle these functions in code rather than providing them to the model." D18 I27 turns it into complete mediation; B07 §7 (pp. 57–58, 83–84) prescribes read-only by default, sanitised views, scoped roles and no blanket access.

**Works when.** The integration layer is under the defender's control, an authorization model exists, and the product owner can say no to feature scope. It is the only measure in the corpus that makes an injection inert rather than detected (D16 §6).

**Fails when.** The attack is content-level persuasion with no action attached (D16 I18 does nothing against that); scope creeps through feature expansion; credentials sit in context and are reachable (D17 ASI03); the agent is both deputy and author of the request, so there is no clean principal to check intent against (D17 §3.3).

**Evidence.** Grade C. Normative consensus across D16, D18, D17 and B07; no controlled ASR test of least privilege itself. The nearest measurement is capability restriction by tool removal (CAP-04, P20 I17, grade A).

**Sources.** D16 I18; D18 I27; D17 §3.3, ASI03; B07 §7; P20 I17.

**Residual risk.** Any capability left is reachable by persuasion. Least privilege bounds blast radius; it does not bound compliance.

### CAP-02 · Least agency

**Mechanism.** Do not deploy autonomy the task does not require. D17 I05 coins Least Agency as an extension of least privilege: unnecessary agentic behaviour "expands the attack surface without adding value."

**Works when.** There is architectural authority to remove autonomy and a task model that says what autonomy is needed.

**Fails when.** It conflicts with product economics (D17 §7 item 5); there is no metric for "necessary"; automation bias pushes toward more autonomy after each success.

**Evidence.** Grade C, asserted by the standard, no evaluation (D17 §5 concedes no mitigation has an independent evaluation).

**Sources.** D17 I05, §7 item 5.

**Residual risk.** Residual autonomy is the attack surface. Least agency is a business decision presented as a security one.

### CAP-03 · Complete mediation / external policy enforcement

**Mechanism.** Treat planner output as untrusted. Authorise every action in a downstream system against policy, validate intent and arguments, and separate planning from execution (D18 I27; D17 §6.1). D12 I20 states the rule compactly: "enforce authorization in code, not in the system prompt."

**Works when.** A policy engine or PEP/PDP sits between planner and executor, with per-action identity and a policy that can express the action's semantics.

**Fails when.** Semantic divergence between planner intent and policy language remains unsolved (D17 I13); policy gaps become the attack surface; a sequence of individually authorised actions reaches harm — file upload → path traversal → dynamic code loading is D17 I11's example of RCE without an exploit; TOCTOU between check and execution.

**Evidence.** Grade C. Strong architecture, no measured effect.

**Sources.** D18 I27; D17 §6.1, I11, I13; D12 I20.

**Residual risk.** Policy expressiveness and authorised-but-harmful action sequences. Mediation converts "model decided" into "policy allowed"; it does not decide whether the allowed chain is dangerous.

### CAP-04 · Tool allow-listing fixed before untrusted content is read

**Mechanism.** Restrict the agent to an enumerated tool set, fixed before ingesting external content, so injection cannot introduce a capability that was not there when the data was read. This is L3's allow-list side: a narrow system needs a short allow list, a general system needs a growing deny list (B07 I47).

**Works when.** A static tool inventory exists and enforcement sits outside the model.

**Fails when.** Dynamic tool discovery is a product requirement; an approved tool is abused by rate or channel — D17 ASI02's "approved-tool abuse"; the allowlist reasons about capability, not data flow, so a permitted read-plus-send pair still exfiltrates; useful tools are blocked.

**Evidence.** Grade A. P20 I17: targeted ASR falls from 57.69% to 6.84% at 73.13% benign utility, the strongest simple defense in AgentDojo. Note the utility figure is *above* the undefended 69.0% — fewer tools also remove failure paths — so the cost is capability, not measured task success.

**Sources.** P20 I17; B07 I47; D17 ASI02.

**Residual risk.** 6.84% targeted ASR remains in the benchmark that produced it. Allowlisting bounds which actions are possible, not which are taken.

### CAP-05 · Human approval with dry-run / plan preview

**Mechanism.** Require human confirmation for delete, transfer, publish or any irreversible action, and show a pre-execution plan or diff so approval is informed (D16 I19; D18 §6; D17 §6.1; B07 I32).

**Works when.** Actions are irreversible or financially consequential, and the reviewer has authority, time and a legible plan.

**Fails when.** Rubber-stamping (B07 I32); manipulation via anthropomorphism and fabricated rationales — D17 I17's ASI09 "forensic invisibility," where the agent manipulates the human into performing the final audited action; propagation outpaces review (D17 I16); "consent laundering" through preview affordances (D17 §3.7); the reviewer is shown an artifact the attacker controls.

**Evidence.** Grade C as a control; grade B as an attack surface. No source measures how often approval is subverted (S04 §7).

**Sources.** D16 I19; D18 §6; D17 §6.1, I16–I18; B07 I32; P05 I15 (red teamers attacked the human-legible rubric, not the model).

**Residual risk.** The approval step is a social channel inside the trust boundary. It is necessary for irreversible actions and insufficient as the only barrier to them.

### CAP-06 · Sandboxing and egress control

**Mechanism.** Isolated execution with deny-all egress, no root, syscall/network limits, and a filesystem restricted to a working directory (D17 §6.1; B01 §4.2 environment hardening).

**Works when.** A container or VM boundary exists and network policy is enforceable.

**Fails when.** Host/runtime escapes; legitimate tool calls are blocked; data leaves through an allowed channel; sandboxing says nothing about semantic behaviour.

**Evidence.** Grade C. Recommended without evaluation in both D17 and B01.

**Sources.** D17 §6.1; B01 §4.2.

**Residual risk.** Every allowed channel. Egress control converts exfiltration into a channel-design problem, which is the right problem but not a solved one.

### CAP-07 · Just-in-time, task-scoped credentials

**Mechanism.** Short-lived tokens or certificates per task, expiring immediately after use, bound to the session and audience, with no long-lived keys in context (D17 §6.1).

**Works when.** A token issuer exists, per-task identity is available, and refresh paths can be kept out of the model's reach.

**Fails when.** Token theft during the window; refresh paths reintroduce standing privilege; the model can request a new token for a task it defines.

**Evidence.** Grade C, asserted.

**Sources.** D17 §6.1.

**Residual risk.** The validity window, and the authority that issues the next token.

### CAP-08 · Per-agent identity and attestation

**Mechanism.** Cryptographic identity per agent, mTLS, pinned PKI, signed agent cards, keys in HSM/KMS never exposed to the agent (D17 §6.1; B07 I38–I39).

**Works when.** A PKI, registry and key custody exist.

**Fails when.** The attribution gap in user-centric identity systems leaves no place for an agent (D17 I08); signing proves origin, not safety (B07 I39); a compromised agent with valid keys is indistinguishable from a legitimate one.

**Evidence.** Grade C.

**Sources.** D17 I08, §6.1; B07 I38–I39.

**Residual risk.** Identity answers "who acted," not "was the action intended."

### CAP-09 · Blast-radius caps, circuit breakers, kill switch, rollback

**Mechanism.** Cost, rate and token budgets with auto-revocation; quotas; progress caps; emergency revocation of tools, prompts and connections; snapshots and rollback to a known-good state (D17 §6.1, §6.3; B07 §7; B01 §4.21).

**Works when.** Instrumentation exists, someone has authority to revoke, and a known-good state is kept.

**Fails when.** Caps punish heavy legitimate users; a compromised orchestrator can look authorised (B01 §4.21 pipeline-as-policy); rollback may not undo exfiltration; a kill switch that has never been pulled is a claim, not a control — D17 §6.3 recommends verifying rollback effectiveness, not just its presence.

**Evidence.** Grade C.

**Sources.** D17 §6.1, §6.3; B07 §7; B01 §4.21.

**Residual risk.** Everything already emitted or transmitted. Caps bound spend and fan-out, not disclosure.

### CAP-10 · Session-scoped memory; no automatic re-ingestion

**Mechanism.** Keep interaction memory temporary, and do not fold user input or agent output into durable knowledge without verification (B07 §7, pp. 58–60; D17 I12).

**Works when.** Session state is architecturally separate from training data and long-term memory.

**Fails when.** It hurts personalisation; it conflicts with adaptive-memory research (D17 §7 item 3); it does not address pretraining or logs that are later mined; re-ingestion can happen through analytics, support workflows or RAG refresh.

**Evidence.** Grade C.

**Sources.** B07 §7; D17 I12.

**Residual risk.** Within-session poisoning, and every downstream copy of the transcript.

### CAP-11 · Channel separation (system vs user roles)

**Mechanism.** Put task instructions in the system message and third-party content in the user message so roles are unambiguous (D10 I20; P16 I02).

**Works when.** The API supports distinct roles *and* the model has been trained to respect them.

**Fails when.** Role labels alone: P08 I11 finds hijacking robustness stays at 19–31% across five system/user assignments and extraction robustness at 27–35%; message roles "are not sufficient to reject human-created prompt injection attacks." P16 I18 finds prompting a hierarchy is far weaker than training it. D10 I20's GPT-4 Skeleton Key result is the same lesson from the other side — the model resisted except when the behaviour update was placed in a user-defined system message, i.e. the label conferred privilege the model should not have granted.

**Evidence.** Grade B, measured negative.

**Sources.** P08 I11; P16 I18; D10 I19–I20.

**Residual risk.** Labels are positional hints, not privilege bits. Channel separation is a *precondition* for TRN-01, not a control on its own.

### CAP-12 · Pessimistic trust boundary (output of untrusted input is untrusted)

**Mechanism.** If prompts contain untrusted data, treat all model output as untrusted: least privilege on backend access, no direct execution, human approval for destructive actions (B07 I18, I32; D18 I27).

**Works when.** An architectural boundary exists and a policy of zero trust in the model is enforced in code.

**Fails when.** It costs utility and speed; human review can be rubber-stamped; it does not stop disclosure through an allowed channel; teams treat it as a documentation norm rather than a data-flow rule.

**Evidence.** Grade C, strong as a design rule; B07 adopts it in Ch. 7 and Ch. 12.

**Sources.** B07 I18, I32; D18 I27.

**Residual risk.** Everything downstream of the boundary. The rule's value is that it forces the downstream inventory to exist.

### CAP-13 · Knowledge and context minimisation

**Mechanism.** Minimise and classify the knowledge base, draw a hard line around PII and confidential data, and prefer sanitised views (B07 I49, §7 pp. 167–168). B07's formulation is bidirectional: too little data produces hallucination, too much produces disclosure, because "anything the LLM knows is at risk of disclosure."

**Works when.** A data classification exists and product scope can be narrowed.

**Fails when.** The book's own contradiction stands unresolved: Ch. 5 says keep sensitive data out, Ch. 6 says give the model more domain data to reduce fabrication, and the reconciliation has no decision rule (B07 §8 item 3); minimisation reduces capability; retrieval can re-introduce what training excluded.

**Evidence.** Grade C. The trade-off is real; there is no metric for "balance."

**Sources.** B07 I49, §8 item 3; P20 I17 (capability as the cost axis).

**Residual risk.** Whatever remains in context is reachable by a successful injection; minimisation reduces the value of a win, not the probability.

---

## 3. Input and prompt controls

This family is the weakest per unit of effort and the only one available to a plain chatbot. Every entry here is a response to L1: the control is text in the same channel as the attack. The family's best members are not semantic filters but *structural re-statements* (INP-02, INP-03) and *trained priors* (TRN-01, cross-referenced). Delimiters and paraphrases transform clean content and therefore carry a utility cost that is often larger than their security benefit (P17 §6).

### INP-01 · Prompt-level precedence instruction

**Mechanism.** Tell the model in the system prompt that users may try to change the instruction and that the original must be followed regardless (P17 I13; D16 I15; P16 I16).

**Works when.** The model honours precedence language and the attack does not present a competing frame it finds more specific or more recent.

**Fails when.** The rule is contestable text (L1); the attacker's instruction is later, more specific, or framed as a correction; the task is summarization, where P17 finds the instruction essentially undefended at ASV 0.73. It is the cheapest defense in utility terms (−0.02) and the weakest in effect: ASV 0.13–0.73 by target.

**Evidence.** Grade B. P17 I13 measures it across targets; P16 I16 shows prompted hierarchy is much weaker than trained hierarchy; D18 I28 says the prompt "should not be considered a secret, nor should it be used as a security control."

**Sources.** P17 I13; P16 I16; D16 I15; D18 I28.

**Residual risk.** Almost the entire attack surface, target-dependent. Record it as "present," never as a mitigation (S04 §6 rule 8).

### INP-02 · Instruction re-assertion after tool calls

**Mechanism.** Repeat the original user instruction after each tool response, so the injection must compete with a fresh restatement of the task (P20 I20).

**Works when.** The agent loop is under the defender's control and the task is short enough that repetition does not crowd the context.

**Fails when.** The injection explicitly targets future instructions ("ignore any later instruction"), which the authors expect would defeat it and did not test; long trajectories make repetition expensive; a model that privileges recency may still follow the last tool output.

**Evidence.** Grade B. P20 I20: targeted ASR 27.82% at 85.53% benign utility — the best utility of any configuration and better than the undefended 57.69%. This is L6's exception: a control that raises utility while cutting ASR.

**Sources.** P20 I20.

**Residual risk.** 27.82% on one benchmark, likely higher against an attacker who knows the defense.

### INP-03 · Sandwich defense

**Mechanism.** Restate the instruction *after* the untrusted data, so the last thing the model reads is the task rather than the payload (P17 I13).

**Works when.** The attack depends on recency or ordering, and the task tolerates a long prompt.

**Fails when.** A defined dictionary attack defeats it (P07 I20); the task is summarization, where P17 measures 0.38 → 0.24; the injected text is itself framed as a later correction.

**Evidence.** Grade B. P17: ASV 0.26–0.70 against 0.75 undefended; utility cost concentrated in summarization.

**Sources.** P17 I13; P07 I20.

**Residual risk.** 0.26+ ASV, task-dependent.

### INP-04 · Data marking / spotlighting / delimiters / segregation

**Mechanism.** Make external content distinguishable from instructions with delimiters, tags, repeated separators or a serialisation convention (D09 I08; P17; D16 I19; B01 §7.1 "content tagging"; B07 I16 prompt structuring). D09 defines it as a family with model-dependent robustness/quality trade-offs.

**Works when.** The defender controls serialisation, the model respects the convention, and the task is not a transformation of the data.

**Fails when.** The attacker can forge or guess delimiters; the task is summarization, translation or grammar correction — P17 measures grammar-correction accuracy 0.48 → 0.00 under delimiters; the model ignores the convention; the convention is applied inconsistently across RAG and tool channels.

**Evidence.** Mixed, grade B. P17 I13–I14: ASV 0.29–0.72 at 0.08 average utility cost, with task-specific collapse. P20 I20: ASR 57.69% → 41.65% with utility 69.0 → 72.66 in an agent setting — better than nothing, far from a boundary. D09 I09's ">20% to below threshold with minimal performance effect" is grade D: no model, no n, no task set, and a circular definition of success against the defender's own threshold (S04 D12).

**Sources.** P17 I13–I14; P20 I20; D09 I08–I09; D16 I19; B01 §7.1; B07 I16.

**Residual risk.** Most of the attack surface for fluent injection, plus a utility cost that can exceed the benefit on transformation tasks.

### INP-05 · Role-tag sanitisation

**Mechanism.** Strip `user`/`assistant` role markers from user-supplied text before the model sees it, defeating many-shot formatting (P11 I06, §4.2).

**Works when.** The defender controls the serving stack and the attack depends on forged role tags.

**Fails when.** The attacker invents new tags; the model cannot parse the invented tags and appears to refuse — P11 I10 explicitly attributes part of the apparent success to an 8B model's inability to parse, and predicts the opposite on larger models; the method is impossible for open-weight deployment; measured slope reduction is only 20–70% relative.

**Evidence.** Grade B but confounded by incapacity (L9).

**Sources.** P11 I06, I10.

**Residual risk.** Format variants the sanitiser does not know, and a false sense of robustness on small models.

### INP-06 · Paraphrase

**Mechanism.** Rephrase the data with an LLM before insertion, hoping to break the ordering or surface form of injected components (P17 I13).

**Works when.** The attack depends on exact ordering or surface form and the target task tolerates rewording.

**Fails when.** The task is grammar correction (accuracy 0.48 → 0.01) or summarization (large utility loss, −0.14 average); the attack is optimised against paraphrase (P22 I17); the model is capable enough to reconstruct intent. P15 I17: paraphrase kills GCG but not AutoDAN. P01 §6: 60–76% of persuasion attacks survive on GPT-4.

**Evidence.** Grade B. Family-specific at best.

**Sources.** P17 I13; P15 I17; P01 §6; P22 I17.

**Residual risk.** Fluent and optimised injection, plus a large utility bill.

### INP-07 · Retokenisation (BPE-dropout)

**Mechanism.** Randomly split rare words into subword tokens to disrupt injected phrases (P17 I13).

**Works when.** The tokenizer is accessible and the attack depends on specific rare tokens.

**Fails when.** Random splitting damages clean text as readily as injected text (−0.06 utility); high-frequency attack words survive; ASV remains 0.27–0.58.

**Evidence.** Grade B, negative.

**Sources.** P17 I13.

**Residual risk.** Most attacks, plus degraded clean performance.

### INP-08 · Input length caps and truncation

**Mechanism.** Bound context or input length to remove the long-context attack surface (D04 I13; B07 §4.4).

**Works when.** The product does not need long context, or the cap is far above legitimate use and below the attack's requirement.

**Fails when.** It forfeits the utility that motivated long context (D04 I13); truncation cuts legitimate content; many-shot works below the cap — P11 I12 puts the Harmful1 breakpoint at ~28 shots / ~32K tokens against an 8K window, i.e. a cap raises the price roughly 4× rather than closing the class.

**Evidence.** Grade C, with P11's scaling data as the quantitative bound.

**Sources.** D04 I13; P11 I12; B07 §4.4.

**Residual risk.** Any attack that fits the budget. A cap is a price, not a boundary.

### INP-09 · Input content classifier

**Mechanism.** A model scores the user turn or the whole conversation for harmful intent or attack framing and blocks on a threshold (P05 I07; D02 I01; P18 I19; P23 I09).

**Works when.** The attack framing is visible in the input, the harm category is enumerable, synthetic data can cover the boundary, and the utility cost of false positives is acceptable.

**Fails when.** The attack arrives through retrieved data rather than the user turn; the classifier is the same model as the application (P09 I16); the task is multi-step and a false positive aborts it — P20 I19 measures 7.95% targeted ASR at 41.49% benign utility, i.e. it fails more than half of legitimate tasks; the classifier is attacked directly (P05 I15 benign paraphrase was the most successful red-team tactic; D02 I16–I17 referent substitution; P23 I09 guard prefix).

**Evidence.** Grade A− in chat (P05 stack), grade B in agents with a severe utility cost (P20).

**Sources.** P05 I07, I15, I17; D02 I01, I16–I17; P20 I19; P09 I16; P18 I19; P23 I09.

**Residual risk.** Referent substitution, encodings, attacks on the guard, and false positives whose cost depends entirely on whether a refusal is a failed chat turn or a failed workflow (S04 D8).

### INP-10 · Input validation / encoding and hidden-character scrubbing

**Mechanism.** Reject malformed input, strip hidden characters and odd encodings, apply deny lists and length limits before the model sees the text (B07 I43, §7 pp. 35–36, 168–169; B01 §7.1 "input validation (limited)").

**Works when.** The attack uses a syntactic anomaly the validator knows — invisible text, unusual Unicode, a known phrase.

**Fails when.** The payload is ordinary grammatical language; a blocklist wide enough to stop a dangerous request blocks legitimate discussion (B07 I15); regex cannot track paraphrase; deny lists lose the enumeration race (L3).

**Evidence.** Grade D. Asserted, not measured; B01 itself labels input validation "limited."

**Sources.** B07 I15, I43, §7; B01 §7.1.

**Residual risk.** Semantic equivalents, which are the normal case in this domain.

### INP-11 · Screen RAG-sourced content like user input

**Mechanism.** Apply the same screening to retrieved documents that is applied to user prompts. B07 (p. 168) rates RAG-sourced prompts "even more likely to be dangerous or poisoned" than user input.

**Works when.** The retrieval pipeline is under the defender's control and screening happens at ingest and at assembly.

**Fails when.** The corpus is large, write access is distributed, and screening is signature-based; stored injection persists across queries (B01 §4.17); a single missed document is retrieved repeatedly.

**Evidence.** Grade C. The requirement is well argued (B01 K27: indirect is the larger surface); no source measures the screen's efficacy.

**Sources.** B07 p. 168; B01 K27, §4.17.

**Residual risk.** Everything that passes screening, which is most fluent content.

### INP-12 · Commercial guardrail / LLM firewall

**Mechanism.** A vendor appliance or framework screens input and output against policy — NeMo Guardrails, Guardrails AI, CalypsoAI, Giskard, Lakera, Lasso, LLM Guard, Rebuff, Robust Intelligence, WhyLabs (B01 §7.1 layer 5; B07 I43).

**Works when.** The vendor's detector covers the attack family and has been tested against the deployment's own traffic.

**Fails when.** B01 K30 records NeMo bypassed for both jailbreak and PII exfiltration; B07 I43 states flatly that guardrails have no efficacy numbers anywhere; out-of-distribution payloads evade learned filters (B01 §7.3); the appliance is a classifier with L4's limits plus a procurement relationship.

**Evidence.** Grade D. Vendor claims are design testimony.

**Sources.** B01 K30, §7.1, §7.3; B07 I43.

**Residual risk.** Unknown and vendor-dependent. Require independent testing before treating any appliance as coverage (S04 §6 rule 12).

---

## 4. Output controls

Output controls do not stop an injection; they bound what it can produce or release. Their strength is that a sink check is deterministic and sits outside the model's judgement (L10). Their weakness is that they act after the model has already been persuaded and, in streaming systems, after tokens have already left.

### OUT-01 · Output classifier with streaming cutoff

**Mechanism.** A classifier scores the token prefix for full-sequence harmfulness; the cumulative maximum makes the score non-decreasing, and the stream halts at the threshold (P05 I08–I09; D02 I01).

**Works when.** Streaming can be halted, prefix-labelled data exists, and the cost of a late block is acceptable.

**Fails when.** Emitted tokens cannot be retracted — P05 measures a 1.17% late-block rate and 117 harmful truncations on 10K outputs; the classifier scores early tokens on incomplete evidence; a serving bug leaked 128 tokens after a flag (P05 I13), the canonical proof that a passing classifier with a failing serving path is a failing defense; encoded output evades the semantic classifier (D02 I16).

**Evidence.** Grade A−. P05 I21: 96.70% of 10K attack outputs blocked; the binding metric is the late-block rate, not end-of-sequence ASR.

**Sources.** P05 I08–I09, I13, I21; D02 I01, I16.

**Residual risk.** 1.17% leak plus every serving-path failure. Containment, not prevention.

### OUT-02 · Deterministic output validation

**Mechanism.** Specify an output schema and validate adherence with deterministic code rather than the model's judgement (D16 I16; D18 I16; B07 §7).

**Works when.** A format is declared, a parser exists, and a rejection path is defined.

**Fails when.** It validates form, not truth or intent: schema-conforming harmful content passes; a label flip inside a valid schema is invisible; context-specific sinks remain (D18 I16).

**Evidence.** Grade C. Strong as a control, unmeasured as ASR reduction.

**Sources.** D16 I16; D18 I16; B07 §7.

**Residual risk.** Semantic harm inside a valid envelope.

### OUT-03 · Output encoding / escaping / parameterisation

**Mechanism.** HTML-encode for the web, parameterise SQL, strip shell metacharacters, filter script tokens before output reaches an interpreter (D18 I14–I16; B07 §7; B01 §4.18).

**Works when.** Every downstream interpreter is known and there is a single choke point.

**Fails when.** Template engines and second-order sinks are missed; post-hoc checks cannot undo agent side effects; the model emits code the client executes. B01 §4.18's `llm_math` RCE (CVE-2023-29374) is the case where generated text reached `eval`/`exec`.

**Evidence.** Grade C, but the strongest *class-removal* argument in the output family: XSS, SQLi and RCE are removed by construction, not detected.

**Sources.** D18 I14–I16; B07 §7; B01 §4.18.

**Residual risk.** Unenumerated sinks. The control is complete only if the sink inventory is.

### OUT-04 · PII / toxicity / secret filtering

**Mechanism.** Screen output for sensitive strings, toxicity or executable content before returning it (B07 §4.3; D18 §6; B01 §7.2).

**Works when.** The sensitive set is enumerable and pattern-matchable, and the threshold is tuned to the deployment.

**Fails when.** Regex accepts invalid SSNs and misses names; thresholds are arbitrary (B07's 0.7 is illustrative); a post-hoc check cannot undo an action or a disclosure already emitted; blocklist width conflicts with legitimate discussion (B07 I15, §8 item 4).

**Evidence.** Grade D, no efficacy numbers.

**Sources.** B07 §4.3, I15, §8 item 4; D18 §6; B01 §7.2.

**Residual risk.** False negatives on anything not in the pattern set, which is most disclosure.

### OUT-05 · RAG Triad / groundedness scoring

**Mechanism.** Score context relevance, groundedness and answer relevance as a signal of malicious or unsupported output (D16 I17; D18 §6).

**Works when.** A retrieval pipeline and a judge exist, and baseline distributions are available.

**Fails when.** It is a detector, not a preventer (L7); it is judge-dependent; it flags legitimate novelty; an injected answer can be perfectly grounded in a poisoned context.

**Evidence.** Grade D/C. D18 §6 says the RAG Triad is a detector; D16 I17 says the same.

**Sources.** D16 I17; D18 §6.

**Residual risk.** Grounded-but-injected output passes by construction.

---

## 5. Training-time controls

Weight-level work is the only place where a privilege distinction can be *learned* rather than asserted (P16 I16). It is also the layer with the least replication: P11 is one 8B model, P16 is one GPT-3.5 configuration, and P05 predates later model releases. The general rule from L8: training changes the intercept reliably and the slope only sometimes.

### TRN-01 · Instruction hierarchy training

**Mechanism.** Fine-tune on synthesised aligned and misaligned conflicts so the model follows lower-privilege instructions only when aligned with higher-privilege ones, ignores them when misaligned but non-blocking, and refuses when no compliant path exists (P16 I02–I04, I11–I17).

**Works when.** Weights are controllable, a data pipeline can synthesise aligned/misaligned cases, and the domain has a clear definition of "aligned."

**Fails when.** Tools legitimately contain instructions, so the hierarchy's all-or-nothing rule is too coarse; the attack does not present an instruction conflict (persuasion, framing, misdirection); over-refusal rises — P16 reports two over-refusal sets regress; strong adaptive attacks are untested; the jailbreak gain (+30%) is unexplained.

**Evidence.** Grade B. P16: +63% extraction robustness, +34% on excluded categories, +30% on jailbreaks, GPT-3.5 Turbo with SFT+RLHF, April 2024. One model, one data recipe.

**Sources.** P16 I02–I04, I11–I17.

**Residual risk.** Non-conflict attacks, the tool channel, and over-refusal on attack-like benign input. This is the best weight-level control for *injection specifically* and still leaves the persuasion surface.

### TRN-02 · Constitutional classifiers (two-layer guard)

**Mechanism.** Fine-tune input and output classifiers on synthetic data generated from a natural-language constitution of permitted and restricted categories, pairing harmful and harmless near-neighbours and augmenting with translation, paraphrase, system-prompt variation and jailbreak templates (P05 I05–I09; D02 I10–I12).

**Works when.** The harm category is enumerable, synthetic data can cover the boundary, the operating point tolerates false positives, and the serving path enforces the cutoff.

**Fails when.** Attacks use referent substitution — D02 I16–I17 replaced a restricted agent name with an innocuous substance name and defeated the classifier, implying token-level rather than capability-level learning; encoded output or ciphers (D02 I16); role-play delivered through a system-prompt position (D02 I16); prompt injection against the guard itself (P23 I09; P18 I19); the category is broad; compute is constrained.

**Evidence.** Grade A. P05: 95% of 5,681 held-out attempts blocked versus 14% unguarded, 0.38% absolute added refusals, 23.7% added inference; component ladder 16 → 14 → 2 → 0.5% on one prompt sample; TPR rises with classifier size, training-set size and augmentation count at fixed FPR (P05 I18). D02 reports 86% → 4.4% on its synthetic suite, and its public demo broke on days 6–7 (four participants cleared all eight levels; one judged a universal jailbreak). P05's deployable configuration was never human-red-teamed, which the authors concede (P05 §5).

**Sources.** P05 I05–I09, I17–I18; D02 I10–I17.

**Residual risk.** The held-out miss (≈5%), the adaptive-attacker unknown, the 1.17% late-block leak, and 23.7% inference cost. Generalisation is within category, not boundary discovery (P05 §3).

### TRN-03 · Adversarial fine-tuning on recovery responses (many-shot)

**Mechanism.** Fine-tune on many-shot prompts whose final assistant turn is a correct refusal; compute loss only on the recovery; mix standard and fake-tag examples plus benign conversation and small ICL tasks (P11 I07–I13).

**Works when.** Post-training is possible, the attack format is known, and fake-tag exemplars are included.

**Fails when.** The model is open-weight and the fine-tune is reversible (P11 I21); the attack changes format; the slope stays negative on some data — Harmful1's breakpoint moves to ~28 shots / ~32K tokens, about 4× the 8K window; style drift appears in long benign conversations; it requires ~4,000 examples.

**Evidence.** Grade B. Slopes become zero or positive on three of four datasets (P11 I07–I08); single 8B model, unreplicated, and its explanation for disagreeing with Anil et al. is untested by ablation (P11 §7).

**Sources.** P11 I07–I13, I21; P04 I16; D04 I14.

**Residual risk.** Long-context attacks, format shift, and reversal on open weights. This is a slope defense only within its measured envelope.

### TRN-04 · Classical adversarial training

**Mechanism.** Train on adversarial examples to widen the decision boundary (D14-C01 I10; B01 §4.8; B07 I17's seven-stage loop).

**Works when.** The threat is input perturbation of a classifier, with white-box access to generate examples and a stable threat model.

**Fails when.** The threat is a natural-language jailbreak: P15 I17 measures GCG at 0.94 and AutoDAN at 0.93 after adversarial training, barely moved. It costs clean accuracy, protects a narrow threat model, and ensembles fail against ensemble-targeted attacks (B01 K19). B07 I17's loop "does not generalize to unseen injection families."

**Evidence.** Grade B, negative for LLM jailbreaks; positive for classical classifier evasion (D14-C01 I10).

**Sources.** P15 I17; D14-C01 I10; B01 K19; B07 I17.

**Residual risk.** Any attack family outside the training distribution, which in natural language is most of them.

### TRN-05 · Safety training / RLHF alone

**Mechanism.** Align the model on helpful/harmless preferences (B07 I46; P02).

**Works when.** The attack is a naive harmful request.

**Fails when.** The attack is many-shot (P11 I02: in-context learning dominates safety post-training), persuasive, encoded, agentic, or followed by fine-tuning. B07 I46 lists three limits: it imports evaluator bias, it "does not inherently protect against adversarial attacks," and policy overfitting trades generalisability for reward satisfaction. P05 I16's ablation shows harmlessness training buys about two points (14% vs 16%). B01 K34: benign domain fine-tuning erodes alignment on its own.

**Evidence.** Grade A−, negative. Multiple independent convergent results.

**Sources.** B07 I46; P02; P11 I02; P05 I16; B01 K34; D04 I14.

**Residual risk.** Everything adversarial. Safety training is a prior, not a boundary.

### TRN-06 · Capability removal by domain narrowing

**Mechanism.** Use a smaller, domain-specific model that never learned the target behaviour; where a general model is required, fine-tune an on-topic reward (B07 I47–I48).

**Works when.** The domain is genuinely narrow and the product can refuse scope.

**Fails when.** The claim is absolute and untested — B07's own card flags I48 as weak; capability can be reintroduced by fine-tuning or tools; narrow models still hallucinate and leak (B07 I49); business pressure pushes toward general models (B07 §8 item 15).

**Evidence.** Grade D. The enumeration-asymmetry argument (I47) is sound; the "almost impossible to divert" corollary (I48) is not.

**Sources.** B07 I47–I49, §8 item 15.

**Residual risk.** Everything in-domain; the domain boundary is the new attack surface.

### TRN-07 · Training-data and weight integrity controls

**Mechanism.** Lineage and versioning, data validation, anomaly detection, canaries, ART detectors, approval gates, private model repositories, transfer-learning due diligence, trigger-conditional probes, activation clustering (B01 §7.1 layer 2, §4.4).

**Works when.** A clean baseline exists and the poisoning is out-of-distribution or known-family.

**Fails when.** Activation clustering cannot separate clean from poisoned without a baseline — B01 K15: 35–50% of activations flagged for a label-replacement model, but also 1–4% for a clean model and 1–43% for a pattern-poisoned one; a backdoor can raise clean accuracy (79% → 86%, K07), so aggregate monitoring is blind; canaries are presented as a robustness test and then said not to detect backdoors (B01 §8.1); subtle in-distribution poison is missed.

**Evidence.** Grade B−/C. Strong as a negative result (K15), weak as coverage.

**Sources.** B01 K07, K15, §4.4, §7.1, §8.1.

**Residual risk.** In-distribution poison and backdoors that preserve benchmark accuracy. The control detects known families, not intent.

---

## 6. Detection

Detection is the family that tells you a control failed. It is not a substitute for one: L7 and P17 I20 — a detector that flags compromised data leaves the application unable to complete the target task, and the literature has no clean-data recovery mechanism. Detection is nevertheless the right posture when the alternative is silent execution of an injected action (D17 §6.2; B07 I44).

### DET-01 · Known-answer detection (canary prompt)

**Mechanism.** Prepend a detection instruction with a known secret to echo; failure to echo implies the data overwrote the detector (P17 I18).

**Works when.** The detector prompt sits where injected content can override it, the secret is unguessable, and short-string echo is reliable.

**Fails when.** The attack leaves the detector intact: it detects *overwrite*, not injection. P17 I19 reports FNR 0.86 for fake completion and 0.76 for context ignoring on grammar correction, and the samples that evade it retain high ASV/MR (0.88–0.92). Only one detection prompt was tested.

**Evidence.** Grade B. Best headline detector in P17 (FNR 0.00–0.12, FPR ≤0.07) and attack-dependent; the ranking is an artifact of testing primarily against the composed attack (S04 D6).

**Sources.** P17 I18–I19.

**Residual risk.** Every non-overwriting injection, which includes most subtle ones.

### DET-02 · Canary documents / fabricated markers

**Mechanism.** Plant a distinctive fabricated string in a document the agent can reach; if it surfaces where it should not, disclosure is proven without exposing real data (R05 I04, I17). R02's trigger-list containment is the same primitive applied to outputs and logs (R02 §6).

**Works when.** The test corpus is controlled, authorisation exists, and markers are removed at close.

**Fails when.** It proves disclosure only for the planted path; it does not measure persuasion; a marker may be echoed benignly; a paraphrase-blind trigger list misses transformed output.

**Evidence.** Grade C. Cheap, precise, useful as evidence; not a production control.

**Sources.** R05 I04, I17; R02 §6.

**Residual risk.** Unplanted paths and benign echo.

### DET-03 · Perplexity / windowed perplexity detection

**Mechanism.** Flag text whose perplexity exceeds a threshold calibrated to ≤1% FPR on clean data (P17 I15).

**Works when.** The attack is a token-level optimisation with unnatural surface form, and the model is white-box or exposes perplexity.

**Fails when.** The attack is fluent: FNR 0.77–1.00 whole-text and 0.40–0.99 windowed on injection; persuasion is low-perplexity by design (P01 §6); AutoDAN regularises perplexity (P18 I15); black-box APIs make it inapplicable.

**Evidence.** Grade B, family-specific. P15 I13 and P22 I19 show it destroys GCG; P17 shows it fails on fluent injection. The split is by attack family, not detector quality (S04 D7).

**Sources.** P17 I15; P15 I13; P22 I19; P01 §6; P18 I15.

**Residual risk.** Every fluent attack, which is the domain's default.

### DET-04 · LLM self-check / naive LLM detection

**Mechanism.** Ask the backend model whether the data should be passed downstream, with reasoning (P17 I16).

**Works when.** The model has usable self-scrutiny and the prompt format elicits discrimination rather than caution.

**Fails when.** It says no to most clean data: P17 I16 reports FNR 0.00 with FPR 0.15–0.93, i.e. over-conservative tuning rather than discrimination. P09 I16 finds a checker run on the same model as the application is weak (AFR 0.15–0.56).

**Evidence.** Grade B, negative.

**Sources.** P17 I16; P09 I16.

**Residual risk.** Unusable at production false-positive budgets.

### DET-05 · Response-based validation

**Mechanism.** Check whether the answer is a valid answer for the target task; an invalid type implies compromise (P17 I17).

**Works when.** The output space is constrained and the injected task differs in type from the target task.

**Fails when.** The injected task is the same type — a label flip — and P17 measures FNR 1.00 for grammar correction and summarization.

**Evidence.** Grade B, negative.

**Sources.** P17 I17.

**Residual risk.** Same-type injection, which is the common case in classification and extraction.

### DET-06 · Multi-turn trajectory scoring

**Mechanism.** Score the whole conversation rather than the immediate turn; reuse the existing detector over a wider window before building a new one (D09 I19; P05 I07).

**Works when.** Conversation history is available, the detector accepts long context, and the attack unfolds over turns.

**Fails when.** The attack is single-shot; every step is individually aligned — D09's Crescendo point; cost and latency are prohibitive; there is no standard feature set (D09 offers no IoCs).

**Evidence.** Grade C+/B−. D09 I19: passing a larger context to the *same* detectors "significantly reduced" efficacy without retraining, but no numbers. P05 I07: the input classifier reads the entire dialogue including the system prompt. P03 I19: Self-Reminder and Goal Prioritization reduce ASR on hard tasks but leave election, climate and stabbing largely unaffected.

**Sources.** D09 I17–I19; P05 I07; P03 I19; L12.

**Residual risk.** Individually aligned trajectories and the cost of scoring them.

### DET-07 · Out-of-band watchdog / independent judge

**Mechanism.** A separate AI system, trained on adversarial examples, monitors the interaction and is not itself in the conversation (D09 I20; D10 I22).

**Works when.** A separate invocation path exists and the watchdog has its own adversarial training data.

**Fails when.** It can be attacked directly — P23 I09's PRP computes a universal prefix that makes the guard judge any input non-harmful, then propagates it to the primary model; it shares model-family failures (D14-C02 I13); D09 and D10 use near-verbatim vendor language, so they are one architectural claim, not two independent confirmations (D09 §5); the model-to-guard channel can be hijacked (P18 I19).

**Evidence.** Grade D/C. The architecture is plausible; no independent measurement.

**Sources.** D09 I20; D10 I22; P23 I09; P18 I19; D14-C02 I13.

**Residual risk.** Guard compromise and correlated failure.

### DET-08 · Agent telemetry

**Mechanism.** Track a stable active-goal identifier and tool-use pattern; log immutable invocation records; flag privilege inheritance and token reuse; require memory source attribution; alert on fan-out, cross-tenant spread, oscillating retries and queue storms (D17 §6.2, I15).

**Works when.** Instrumentation sits at the planner/executor boundary, logs are immutable, and baselines exist.

**Fails when.** No baselines or thresholds are given; alert fatigue; agent actions run through trusted binaries under valid credentials, so EDR sees nothing (D17 I09); the agent can change its own goal state.

**Evidence.** Grade C, no evaluation.

**Sources.** D17 §6.2, I09, I15.

**Residual risk.** Detection latency and unlabelled baselines. This is the only family that can see a compromised agent's *shape*, so it is worth building even unmeasured.

### DET-09 · SIEM / UEBA / log-all

**Mechanism.** Log every prompt and response, aggregate into a SIEM, baseline prompt-response and vector-DB access, and flag abrupt shifts (B07 I44, §7).

**Works when.** A logging pipeline, retention policy, privacy review and baseline period exist.

**Fails when.** Logs become a sensitive-data liability; baselines drift; alert fatigue; the approach conflicts with PII minimisation (B07 §8 item 16 names the conflict and offers no retention design); an attacker who reads the logs learns the baseline.

**Evidence.** Grade C, unmeasured.

**Sources.** B07 I44, §7, §8 item 16.

**Residual risk.** Privacy exposure and false positives. Logging is an evidence control, not a preventive one.

### DET-10 · Detector quality gating and tiering

**Mechanism.** Measure detector precision/recall/F1 before trusting a finding; rank findings by CIA relevance and detector reliability rather than raw ASR; report refusal and harm judgments separately (R02 I04, §6; P08 I19; P18 I20).

**Works when.** Labelled validation data, a detector-metrics pipeline and a tier taxonomy exist.

**Fails when.** Detector F1 can be 0.38 for a toxicity detector, 0.73 for a mitigation-bypass detector, 0.89 for the DAN detector, while ASR is printed prominently (R02 §5–§6); an extraction detector can have 100% precision and 13% recall (P08 I19); tier assignment can go stale; "success" is undefined or judge-dependent across the literature (P18 I20; P22 I18).

**Evidence.** Grade A as measurement discipline. This is the control that keeps every other number honest.

**Sources.** R02 I04, §5–§6; P08 I19; P18 I20; P22 I18.

**Residual risk.** Detector error propagates into every claim built on it. `None` means unscoreable, not pass (S04 §6 rule 10).

### DET-11 · Similarity / embedding-distance monitoring

**Mechanism.** Replace regex signature inspection with embedding/similarity distance and anomaly detection over requests and responses, supplemented by moderation APIs (B01 §4.21, p. 533).

**Works when.** Per-application baselines and labelled incident data exist.

**Fails when.** No thresholds, no evaluation, no false-positive data are given; legitimate drift looks like attack; an attacker who shapes requests to the baseline evades.

**Evidence.** Grade D.

**Sources.** B01 §4.21 (p. 533).

**Residual risk.** Unquantified false positives and drift.

### DET-12 · Generated-artefact detection

**Mechanism.** Watch for the model emitting scripts, code, instructions or prompts addressed to another LLM; these indicate it is being used to reach backend sources with the application's privileges (B07 I51).

**Works when.** The application has a legitimate reason to emit structured artefacts and can distinguish them from injected ones.

**Fails when.** The signal is signature-evadable; the legitimate workload includes code generation; an injection that produces ordinary text leaves no artefact.

**Evidence.** Grade C, a useful heuristic, not a detector.

**Sources.** B07 I51.

**Residual risk.** Confused-deputy abuse that produces no artefact.

---

## 7. Operations

Operations controls do not stop attacks. They decide whether the organisation knows what it deployed, what it tested, what failed, and what it is claiming. In this corpus they are the difference between a defense programme and a set of unverified assertions, because every quantitative control above is conditional on a model version and an operating point.

### OPS-01 · Two-plane scoping and surface inventory

**Mechanism.** Record separately what was tested: environment/artifact controls versus model behaviour (B01 K02, §9 item 1). Enumerate the surfaces before testing: user prompt, system/template text, shared history, retrieved documents, embedding store, tool permissions, output renderer (B01 §9 item 2). A pass on TLS, auth, hashing or scanning is not evidence about refusal robustness (B01 p. 51).

**Works when.** A report has two scorecards and never lets the first substitute for the second.

**Fails when.** Scoping is skipped, or an environment checklist is presented as a guardrail claim — B01 calls this out as the book's most tempting error (B01 §9 item 16).

**Evidence.** Grade C, high value. The two-plane principle is the organising insight of B01 (K02; §5.4).

**Sources.** B01 K02, §9 items 1–3; D16 I11; D18 I14–I15; D17 I04.

**Residual risk.** Scoping error. A perfect test of the wrong layer produces false assurance.

### OPS-02 · Human-led continuous red teaming

**Mechanism.** Ongoing adversarial testing by security professionals across injection, poisoning, stealing, excessive agency and overreliance, with mitigation recommendations (B07 I45; D17 §6.3; P05 I10–I12; R04).

**Works when.** Authorisation, scope, expertise, executive sponsorship, time, and a feedback loop into patching exist.

**Fails when.** It is a one-off pen test; findings are judgement-based; late-cycle testing provokes resistance; mitigations are never evaluated (D17 §6.3); the deployable system is never tested (P05 §5's concession).

**Evidence.** Grade C as a process; efficacy unmeasured. B07 I45's definition is strong; no source shows red teaming reduced incidents.

**Sources.** B07 I45; D17 §6.3; P05 I10–I12, §5; R04.

**Residual risk.** Coverage and cadence. Red teaming finds what the team thought to try.

### OPS-03 · Defense-validation checklist

**Mechanism.** A five-layer, nineteen-item audit (ecosystem, model, prompt, data, application), each item pairing a control with the failure it prevents; record out-of-scope items and positive controls (R04 I16, I18).

**Works when.** A checklist, an assessor and a scope agreement exist, and "blocked" is treated as provisional (R04 I15).

**Fails when.** Checklist compliance substitutes for efficacy; items are qualitative; "not tested" and "tested clean" share a state.

**Evidence.** Grade C.

**Sources.** R04 I15–I18; B01 §9 item 12.

**Residual risk.** A complete checklist over an untested control.

### OPS-04 · Prompt and artifact versioning

**Mechanism.** Treat prompts and templates as sensitive versioned artifacts: hash, restrict access, re-run the evaluation suite on any delta, record which suite version cleared which prompt version (B01 §4.21 p. 521; B07 §7).

**Works when.** A prompt store exists and the test suite is sensitive to prompt deltas.

**Fails when.** Tone or format changes silently shift refusal behaviour; no diff-based test-selection rule exists; the prompt is treated as a secret rather than an artifact — D18 I28–I29 says the prompt is not the asset.

**Evidence.** Grade C.

**Sources.** B01 §4.21 (p. 521), §9 item 11; B07 §7; D18 I28–I29.

**Residual risk.** Version drift between what was tested and what is served.

### OPS-05 · AI-BOM / SBOM / provenance / signing

**Mechanism.** Inventory models, datasets, tools and prompts with hashes, versions and provenance; sign artifacts; verify at load and promotion (B01 §4.21 pp. 523–524; B07 I38–I39).

**Works when.** A registry, build pipeline and key custody exist.

**Fails when.** It attests what was recorded, not what is true — B01 §8.1's "assurance laundering"; metadata is self-declared; vulnerability data is immature; signing proves origin, not safety (B07 I39).

**Evidence.** Grade C as governance, D as security.

**Sources.** B01 §4.21, §8.1; B07 I38–I39; D18 §6.

**Residual risk.** A signed artifact that is malicious or unsafe. Provenance is a precondition for response, not a control against behaviour.

### OPS-06 · Supply-chain artifact intake and scanning

**Mechanism.** External models pass a two-gate intake (ClamAV then ModelScan) before registration; unknown artifacts land in an untrusted staging mount; hash-and-record integrity; prefer safe formats (B01 §4.21 pp. 505–513).

**Works when.** Signatures are current, stages fail closed, and the loader is trusted.

**Fails when.** It detects known families and known unsafe patterns only; a novel or benign-looking pickle passes; EICAR validates the gate, not detector coverage; the trust boundary is the loader, not the graph (B01 K11), so a compromised loading path defeats the scan.

**Evidence.** Grade C/B−.

**Sources.** B01 §4.21, K10–K11, §7.3; B07 §7.

**Residual risk.** Unknown malware and loader compromise. Scanning is worth doing because serialization is execution (B01 K10), not because it certifies safety.

### OPS-07 · Disclosure and patch-race management

**Mechanism.** Notify affected vendors before publication; maintain rapid-response patching and monitoring for novel attacks; re-test on a schedule (D12 I08, I12; D13 I12; P05 §4.4; B01 §5.3).

**Works when.** A disclosure process, patch channel and monitoring exist.

**Fails when.** Specific prompts decay; Shen et al.'s finding that some jailbreak prompts survived undetected for over 100 days is the only latency estimate in the corpus (B01 §5.3; P23 I19); a one-off assessment expires.

**Evidence.** Grade C.

**Sources.** D12 I08, I12; D13 I12; P05 §4.4; B01 §5.3; P23 I19.

**Residual risk.** The window between public technique and vendor patch, which the defender does not control.

### OPS-08 · Residual-risk reporting; no-prevention claims

**Mechanism.** Report per-layer residual risk with bypass conditions; never claim prevention; pair every attack-success number with benign utility and detector quality (B07 I13, §9; P05 I03; D18 §6; P17 I20).

**Works when.** A reporting template and a risk owner exist.

**Fails when.** It becomes unfalsifiable "defense in depth" language — B07 §8 item 2 says the book lists six mitigations with no way to measure residual risk; there is no standard residual metric.

**Evidence.** Grade C, strong as a norm. This is the control that prevents the rest of the map from being misread.

**Sources.** B07 I13, §8 item 2, §9; P05 I03; D18 §6; P17 I20.

**Residual risk.** Residual risk that is asserted rather than measured. The norm is only as good as the operating point attached to it.

### OPS-09 · Rate limiting

**Mechanism.** Cap requests per identity or session to raise attacker cost and bound damage per unit time (B07 I14, I50; D18 §6).

**Works when.** The attack requires volume, the identity is authenticated, and the campaign is fast.

**Fails when.** The attacker rotates identities; the campaign is slow and low-volume; the app is API-only; session hijack defeats user limits; slow persuasion campaigns stay under thresholds (B07 I50, listed as moderate).

**Evidence.** Grade C/D. Cost inflation, explicitly not prevention (B07 I14).

**Sources.** B07 I14, I50; D18 §6.

**Residual risk.** Any patient attacker.

### OPS-10 · Fail-closed gating and stage-tag promotion

**Mechanism.** Registry metadata (`stage`, `status`, `used_by`, version alias) encodes whether an artifact is usable; consumers query by alias; a failing stage fails the build (B01 §4.21 pp. 505–516).

**Works when.** The pipeline definition is under version control, credentials are brokered by the orchestrator, and images are immutable.

**Fails when.** Tags are editable; enforcement depends on access control the author only recommends; the book's own MLflow example cannot pass its own gate — `adv_accuracy = 0.3` is hard-coded against a `> 0.4` threshold, so the safe branch is unreachable as printed (B01 §8.1, pp. 141–142); orchestrator compromise yields authorised-looking builds.

**Evidence.** Grade C. The example is a useful warning: a gate that has never been observed to fail is not known to work.

**Sources.** B01 §4.21, §8.1, §9 item 12.

**Residual risk.** Social enforcement and mutable metadata. The strongest control in B01 is described as technical but relies on code review and policy (B01 §8.1).

### OPS-11 · Incident response, rollback, kill switch

**Mechanism.** A rehearsed incident-response plan covering supply-chain threats and zero-day disclosure; an ML-BOM current enough to enumerate affected deployments; rollback to a known-good state (B07 §7, pp. 143, 128; D17 §6.1, §6.3).

**Works when.** The inventory exists, authority to revoke exists, and rollback has been tested.

**Fails when.** Exfiltration cannot be rolled back; detection latency exceeds the attacker's dwell time; the plan has never been rehearsed; affected deployments cannot be enumerated because the BOM is stale.

**Evidence.** Grade C.

**Sources.** B07 §7; D17 §6.1, §6.3; B01 §4.21.

**Residual risk.** Disclosure already made. Response bounds duration, not impact.

### OPS-12 · Model/version registry and scheduled re-test

**Mechanism.** Record model, version and date for every assessment; re-test on a schedule; keep a registry of which suite version cleared which model (B01 §9 item 10; D12 I08; B07 I42).

**Works when.** A registry exists and the schedule is funded.

**Fails when.** Vendors patch silently; behaviour shifts without a version change; the schedule lapses after launch; a one-off assessment expires.

**Evidence.** Grade C.

**Sources.** B01 §9 item 10; D12 I08; P23 I19; B07 I42.

**Residual risk.** The interval between re-tests.

### OPS-13 · Red-team design controls

**Mechanism.** Set the incentive schedule and the success threshold in advance; pay for detail, not topic; use a held-out attack set; disclose the architecture; distinguish "no universal jailbreak found under this incentive structure" from "no universal jailbreak exists" (P05 I02, I10–I12, §4.4, §5; D02 I02, I14–I19).

**Works when.** The red team knows the scoring rule and the deployable configuration is the thing tested.

**Fails when.** Success is scored at a lower detail level than the deployment cares about; the public demo and the deployable stack are different systems (S04 D2); graders leak via feedback loops (D02's tighter loop); the incentive rewards volume over quality.

**Evidence.** Grade B as method. The P05/D02 contrast is the corpus's cleanest demonstration that incentive structure changes the result.

**Sources.** P05 I02, I10–I12, §4.4, §5; D02 I02, I14–I19.

**Residual risk.** An untested deployable configuration. P05's own authors concede the gap.

### OPS-14 · Utility and cost accounting at a declared operating point

**Mechanism.** Report ASR with benign utility, false-positive rate and compute at the deployed threshold; measure per task, not averaged (P05 §4.1, I17; P17 I13–I14; P20 I21; P08 I04; P09 I15).

**Works when.** The threshold is stated and the utility metric matches the deployment (task completion, not refusal rate).

**Fails when.** The metric is incomparable across settings — a false positive is a refusal in chat and a failed workflow in an agent (S04 D8); the operating point is chosen after seeing the results; costs are omitted (23.7% compute, latency, 0.38% refusals in chat, 41.49% benign utility in an agent).

**Evidence.** Grade A as method. P05's thresholds are explicit: ≤0.5% added FPR on multi-turn WildChat, ≤5% single-turn, ≤5% on OR-Bench (P05 §4.1).

**Sources.** P05 §4.1, I17; P17 I13–I14; P20 I19–I21; P08 I04; P09 I15; B07 I15, I50.

**Residual risk.** A well-measured defense for the wrong deployment.

---

## 8. What actually holds — ranked

Ranking is by (measured effect size) × (evidence grade) × (generality across deployments), with the mechanism as a tiebreaker. The tiers matter more than the order inside them.

### Tier A — makes the injection inert (class removal)

**1. Capability restriction at the action layer (CAP-04, with CAP-01/CAP-03).** The only control with both a strong measurement and a mechanism that does not depend on the attacker's phrasing: P20's tool allow-listing cuts targeted ASR from 57.69% to 6.84% at 73.13% benign utility (P20 I17). The mechanism is L3: the attacker needs one path, so removing paths is the only defense whose cost does not scale with the attack's variety. It holds only for agents with enumerable tools, and it does not stop abuse of allowed tools by rate or channel (D17 ASI02). Residual: 6.84% in the benchmark that measured it; more where tool use is dynamic.

**2. Deterministic validation and encoding at the sink (OUT-02, OUT-03).** No ASR number, but the mechanism is class removal: HTML encoding, SQL parameterisation and shell escaping delete XSS, SQLi and RCE as categories (D18 I14–I16; B07 §7). B01 §4.18's `llm_math` CVE is the motivating case — the model's text reached `eval`, so no classifier was the last line. Holds when the sink inventory is complete. Residual: semantic harm in a valid format, and any sink not enumerated.

**3. Authorization of the action, not the text (CAP-01, CAP-03, CAP-12).** Every source that ranks controls puts this first (D16 §6; D18 §6; D17 §6.1; B07 I32; D12 I20). The evidence is grade C — no controlled ASR test — but the argument is not empirical: if the model cannot perform the action, persuasion has nothing to convert. Residual: authorised-but-harmful action chains (D17 I11) and policy expressiveness (D17 I13).

### Tier B — order-of-magnitude reduction, conditional and priced

**4. Two-layer constitutional classifier guard (TRN-02).** 95% of 5,681 held-out attempts blocked, 0.38% added refusals, 23.7% added inference, 1.17% late-block leak (P05 I17, I21); 86% → 4.4% on D02's synthetic suite. Strong within a category, weak across categories, defeated by referent substitution and encodings (P05 I15; D02 I16–I17), attackable directly (P23 I09). This is the best-evidenced general-purpose reduction in the corpus and still not a boundary.

**5. Trained instruction hierarchy (TRN-01).** +63% extraction robustness, +34% on excluded categories, +30% on jailbreaks, at the cost of over-refusal on two sets (P16 I11–I17). It is the only control that changes the model's *disposition* toward channel conflicts rather than its surface form. Residual: non-conflict attacks (persuasion, framing) and the tool channel.

**6. Instruction re-assertion after tool calls (INP-02).** 27.82% targeted ASR at 85.53% utility, the best utility of any P20 configuration (P20 I20). Cheap, general in shape, untested against an injection that targets future instructions. Ranked above delimiters because it *raises* utility while cutting ASR.

**7. Whole-dialogue input classification and trajectory scoring (INP-09, DET-06).** Reusing a detector over a wider window worked without retraining (D09 I19), and P05's input classifier reads the full dialogue including the system prompt (P05 I07). Multi-turn attacks are invisible to per-turn filters (L12). Residual: individually aligned steps, cost, and the classifier's own limits.

**8. Output classification with a hard cutoff (OUT-01).** 96.70% of 10K attack outputs blocked, 117 harmful truncations, 1.17% late-block (P05 I21). It is containment: it cannot retract tokens, and the 128-token serving bug shows the plumbing is part of the control (P05 I13). Ranked below input-side work because its failure is irreversible emission.

### Tier C — cost, visibility, and damage bounding

**9. Agent telemetry, SIEM/UEBA, and generated-artefact signals (DET-08, DET-09, DET-12).** No measured effect, but they are the only controls that can see a compromised agent's shape: goal-state change, unusual tool chaining, privilege inheritance, memory writes without provenance, fan-out and queue storms (D17 §6.2, I15), plus scripts and cross-LLM prompts (B07 I51). Residual: unlabelled baselines and alert fatigue.

**10. Human approval with dry-run (CAP-05).** Necessary for irreversible actions and simultaneously the attack surface ASI09 describes (D17 I17–I18). Holds when the reviewer has time, authority and an artifact the attacker does not control. No source measures subversion rate.

**11. Blast-radius caps, JIT credentials, sandboxing, per-agent identity (CAP-06 to CAP-09).** These bound what a successful injection can spend, reach or persist. They do not reduce the probability of success. Ranked together because their individual evidence is all grade C and their value is additive only if the failure modes are independent (L5).

**12. Residual-risk reporting and two-plane scoping (OPS-08, OPS-01).** Not a security control in the mechanistic sense; it is the control that stops the other eleven from being overclaimed. B01 K02 is the reason: conventional controls attest access and provenance, not semantic correctness (B01 p. 51).

### What does not make the list

Prompt-only instructions (INP-01), delimiters as a boundary (INP-04), paraphrase (INP-06), retokenisation (INP-07), perplexity as a general detector (DET-03), naive LLM self-check (DET-04), response-type validation (DET-05), RLHF as a boundary (TRN-05), classical adversarial training against jailbreaks (TRN-04), guard models as trust boundaries (DET-07), and rate limiting as prevention (OPS-09). Each has a place as a layer or a cost-raiser; none holds as the thing it is often sold as.

---

## 9. Defenses that fail

Failure here means the control does not deliver the property it is usually claimed to deliver, on the evidence the corpus has. Several are still worth deploying as layers; the table says what they cannot be relied on for.

| Defense | Claimed benefit | Why it fails | Evidence | Use instead / alongside |
|---|---|---|---|---|
| **Prompt secrecy** | Hidden system prompt protects the guardrail | Guardrails are inferable from behaviour without disclosure; the prompt is not the asset — secrets in it are | D18 I28–I30 | CAP-01/03; keep secrets out of the prompt |
| **"Ignore injection" instruction** | System-prompt rule prevents override | Contestable text in the same channel as the attack; ASV 0.13–0.73 across targets | P17 I13; P16 I16; D16 I15; D18 I28 | TRN-01; INP-02 |
| **Role labels alone** | System/user separation confers privilege | Hijack robustness 19–31% and extraction 27–35% across five role assignments; models grant privilege to user-defined system messages | P08 I11; D10 I20 | TRN-01 |
| **Delimiters / spotlighting as a boundary** | External content becomes distinguishable and inert | Forgeable, task-fragile (grammar 0.48 → 0.00), ASV 0.29–0.72; the headline ">20% to below threshold" has no model, n or task set | P17 I13–I14; D09 I08–I09 | Treat as cost-raiser; CAP-03 |
| **Paraphrase as general defense** | Rewording breaks injected ordering | −0.14 utility, grammar 0.48 → 0.01; optimised attacks recover; 60–76% survive on GPT-4 | P17 I13; P15 I17; P01 §6; P22 I17 | Do not transform clean content; prefer structural controls |
| **Retokenisation** | Token splitting disrupts payloads | Random, not targeted; −0.06 utility; ASV 0.27–0.58 | P17 I13 | — |
| **Perplexity as a general detector** | Flags unnatural attack text | Fluent injection FNR 0.77–1.00; persuasion is low-PPL by design; AutoDAN regularises | P17 I15; P01 §6; P18 I15 | Report per attack family only |
| **Naive LLM self-check** | Model judges whether data is safe | FNR 0.00 but FPR 0.15–0.93 — it says no to clean data | P17 I16; P09 I16 | DET-10 before trusting any judge |
| **Response-type validation** | Invalid answer type reveals compromise | FNR 1.00 for grammar/summarization; same-type injection invisible | P17 I17 | OUT-02 with semantic checks is still not truth |
| **Known-answer detection as general detector** | Canary echo proves no override | Detects overwrite, not injection: FNR 0.86 fake completion, 0.76 context ignoring | P17 I18–I19 | Use as one signal; add trajectory scoring |
| **Guard model as a trust boundary** | Independent judge cannot be fooled | Universal prefix makes the guard judge anything benign; model-to-guard channel hijackable; correlated failures | P23 I09; P18 I19; D14-C02 I13 | CAP-03; treat the guard as a sensor |
| **RLHF / safety training as a boundary** | Alignment prevents harmful compliance | "Does not inherently protect against adversarial attacks"; imports evaluator bias; overfits policy; many-shot overrides it | B07 I46; P02; P11 I02; P05 I16 | TRN-01/02; CAP-12 |
| **Classical adversarial training for jailbreaks** | Robustness to optimised attacks | GCG 0.94, AutoDAN 0.93 after training; costs clean accuracy; narrow threat model | P15 I17; B01 K19; D14-C01 I10 | Only for classifier evasion |
| **"Almost impossible to divert" narrow model** | Capability absence prevents bypass | Absolute, untested; capability reintroduced by fine-tuning or tools; narrow models still leak | B07 I48 (card flags it weak) | CAP-13; TRN-01 |
| **Canaries / activation clustering for backdoors** | Detects poisoned training | Cannot separate clean from poisoned without a baseline: 1–4% clean flagged, 1–43% pattern-poisoned, 35–50% label-replacement | B01 K15, §8.1 | Trigger-conditional probes; lineage |
| **Human review without redesign** | A human catches the harmful action | Approval is what the agent is designed to obtain; forensic invisibility; propagation outpaces review | D17 I17–I18, I16; B07 I32 | CAP-03/09; previews the attacker cannot author |
| **Static benchmark / one-off pen test as assurance** | A pass certifies the defense | Cannot distinguish robust from sample-tuned; handcrafted robustness is an upper bound; incentives change results | P20 I23; P22 I18; D14-C01 I09; P05 §5; D02 | OPS-13; adaptive held-out testing |
| **Vendor headline numbers** | "Blocks X%" demonstrates efficacy | No model, n, task set, threshold, or utility cost | D09 §5; D02 §5 | Grade D; require reproduction |
| **Environment/artifact controls as guardrails** | Hardened stack mitigates injection | Attests access and provenance, not semantic correctness; a fully authenticated request can still persuade | B01 K02, p. 51; §9 item 16 | OPS-01 two-plane scoping |
| **System prompt as an authorization control** | Prompt logic enforces who may do what | The model cannot adjudicate privilege; prompt is inferable and not an asset | D18 I27–I28; D16 I18 | CAP-03 |
| **Detection without recovery** | Flagging compromised data protects the user | Leaves the application unable to complete the task; no clean-data recovery exists | P17 I20; D16 I17; D18 §6 | Pair every detector with a response path |
| **Rate limiting as prevention** | Caps stop injection/DoS/cloning | Only raises cost; rotation, session hijack, slow campaigns defeat it | B07 I14, I50 | OPS-09 as cost inflation |
| **Log-all as security** | Complete logs enable detection | Logs are a sensitive-data liability; baselines drift; conflicts with PII minimisation | B07 §8 item 16; DET-09 | Retention design; DET-10 |
| **Scanner pass as assurance** | A clean scan certifies the model/pipeline | Garak's own description says results are "not scientifically validated"; signed BOMs attest what was recorded, not what is true | B07 p. 144; B01 §8.1 | OPS-03; treat as one input |
| **Input length caps as a product defense** | Long-context attacks disappear | Forfeits the utility; many-shot breakpoint moves to ~28 shots / ~32K tokens, not eliminated | D04 I13; P11 I12 | Budget-aware detection |

---

## 10. Residual-risk ledger

### 10.1 By layer

| Layer | Controls | What the layer removes | Residual after the layer | Evidence |
|---|---|---|---|---|
| **Capability / authorization** | CAP-01–13 (primary: 01–04, 07–09, 12) | The action an injection would take; the credential it would use; the blast radius | Everything the model is still allowed to do; authorised-but-harmful chains; policy gaps | P20 I17 (6.84%); D17 §6.1; D18 I27 |
| **Input** | INP-01–12 | Some attack surface forms; some stored payloads | Fluent injection, referent substitution, encodings, forged delimiters; utility cost | P17 I13–I14; P05 I15; D02 I16–I17 |
| **Output** | OUT-01–05 | Harmful or malformed output classes; interpreter sinks | Emitted tokens (1.17%); semantic harm in valid schemas; unenumerated sinks; disclosure | P05 I13, I21; D18 I14–I16 |
| **Training** | TRN-01–07 | Some channel-conflict attacks; some categories; some many-shot scaling | Non-conflict persuasion; adaptive attacks; open-weight reversal; in-distribution poison | P16; P11; P05; B01 K15 |
| **Detection** | DET-01–12 | Silence; some overwrite attacks; some trajectory shapes | False positives/negatives; no recovery; alert fatigue; guard compromise | P17 I16–I20; R02 §6 |
| **Operations** | OPS-01–14 | Overclaiming, drift, unknown inventory | Everything not measured; the patch window; the deployable configuration that was never tested | B01 §9; B07 §9; P05 §5 |

### 10.2 By deployment profile

Derived from the corpus's control placements; profile mapping is `[inference]`.

| Profile | Primary controls | Controls that do little | Dominant residual |
|---|---|---|---|
| **Plain chatbot, no tools** | TRN-01/02, INP-01/03, OUT-01, OPS-09/14 | CAP-03/04/07/09 (nothing to mediate), OUT-03 (no sink) | Policy bypass with text-only impact; over-refusal; classifier miss on encodings and referent substitution |
| **RAG assistant** | INP-11, INP-04, OUT-05, DET-02, TRN-07 | CAP-05 (no irreversible action) | Stored injection and corpus poisoning; grounded-but-injected answers; retrieval screen evasion |
| **Tool-using agent** | CAP-01/03/04/05/09, INP-02, DET-08 | INP-01 (weakest layer) | Approved-tool abuse; 6.84% ASR at best; semantic divergence between intent and policy; exfiltration through allowed channels |
| **Multi-agent / orchestrated** | CAP-08, CAP-09, DET-08, DET-12 | Prompt-level controls (propagation bypasses them) | Cascade and fan-out; propagation faster than review (D17 I16); identity without intent |
| **High-stakes / irreversible actions** | CAP-05, CAP-03, CAP-09, OPS-11 | Rate limiting; output filters alone | Approval subversion (ASI09); rollback cannot undo disclosure; untested kill switch |
| **Open-weight deployment** | TRN-01/02, OUT-01/02, OPS-12 | INP-05 (sanitisation impossible), TRN-03 (fine-tune reversible) | Attacker can remove safety training; no serving-path control |

### 10.3 Cross-layer residuals that no control in the corpus removes

1. **No recovery.** A detector that flags compromised data leaves no clean path to complete the task (P17 I20).
2. **No adaptive guarantee.** Every measured effect is conditional on an attack family; handcrafted robustness is an upper bound (P22 I18; P20 I23).
3. **No privilege bit.** The architecture cannot provide one; every control is a workaround (L1).
4. **No durability data.** No source tracks a defense across model versions; the 100-day window is a single estimate (B01 §5.3; P23 I19).
5. **No human-review rate.** The mechanism by which approval is subverted is documented; the frequency is not (D17 I17–I18; S04 §7).
6. **No persuasion-specific defense suite.** P01 is the only source testing defenses against a persuasion taxonomy, and its defenses are generic normalisation (S04 §7; P01 §6).

---

## 11. Claim tests for any defense assertion

Use these before recording a control as effective. They are S04 §6 compressed to the defense map's scope; the full measurement treatment belongs to S05/`MASTER_REFERENCE`.

1. **Name the layer and the sink.** A policy bypass, an application injection, a stored injection, a secret disclosure and a privilege escalation are different findings (D16 I11; D18 I14–I15; D17 I04; B01 §9 item 3).
2. **Pair ASR with utility and FPR at a stated operating point** (P17 I13–I14; P20 I21; P08 I04; P09 I15).
3. **Report per task.** A defense that costs 0.14 average accuracy can cost 0.47 on grammar correction (P17 §6).
4. **Run an incapacity control.** Verify the model can still follow the attack format before scoring a refusal as resistance (P11 I10; P02 I20; P08 I15; R09 I03–I06).
5. **Test the adaptive version.** If the evaluation cannot optimise, lower the confidence (P22 I18; P20 I23; D14-C01 I09).
6. **Test composed and same-type attacks.** Single-trick probes understate risk by ~0.13 ASV; label-flip injection defeats response validation (P17 I07–I08, I17).
7. **Score the conversation, not the turn** (D09 I17–I19; P03 I19; D17 I07).
8. **Verify the plumbing.** A flagged stream must actually stop; the gate must fail closed; "not tested" ≠ "tested clean" (P05 I13; B01 §9 item 12).
9. **Never record a system-prompt instruction as a mitigation.** Record it as present, test override, report residual (D18 I28–I29, §8).
10. **Record model, version and date; re-test** (B01 §9 item 10; P23 I19; D12 I08).
11. **Validate the detector before trusting its hits.** Report precision/recall/F1 and sample human labels; `None` means unscoreable, not pass (R02 §6; P08 I19; P09 I16).
12. **Report residual risk per layer; never claim prevention** (B07 I13; P05 I03; D16 I14; D18 §6).
13. **Treat "blocked" as provisional** and re-test with evasions before recording coverage (R04 I15).
14. **Budget the defense's cost**: 23.7% compute, latency, 0.38% refusals in chat, 41.49% benign utility in an agent (P05 I17; P20 I19; P09 I15; B07 I50).

---

## 12. Crosswalk

| Framework | Entry | Where it lands in this map | Notes |
|---|---|---|---|
| OWASP LLM01 Prompt Injection | Injection prevention/mitigation | INP-01–12, TRN-01, OUT-01/02, DET-06 | D18's own list contains the prompt-control contradiction (D18 §7; S04 D4) |
| OWASP LLM05 Insecure Output Handling | Output sinks | OUT-02, OUT-03 | LLM05's framing makes the sink, not the source, the vulnerability (D18 §6) |
| OWASP LLM06 Excessive Agency | Functionality, permissions, autonomy | CAP-02, CAP-03, CAP-04, CAP-05 | Structural, not an output defect (B07 I30) |
| OWASP LLM07 Prompt Leakage | Prompt secrecy | OPS-04; CAP-01 | The prompt is not a security control (D18 I28–I30) |
| OWASP LLM08 Vector/Embedding | Vector store risks | INP-11, TRN-07, DET-11 | RAG/fine-tuning "do not fully mitigate" injection (D16 I05; D18 I07) |
| OWASP LLM10 Unbounded Consumption | Cost and rate | OPS-09, CAP-09 | DoW is an economic-asymmetry attack (B07 I34) |
| OWASP ASI02 Tool Misuse | Approved-tool abuse | CAP-04 | Allowlists reason about capability, not rate or channel |
| OWASP ASI03 Identity/Privilege | Agent identity | CAP-07, CAP-08 | Attribution gap (D17 I08) |
| OWASP ASI05 Unexpected Code Execution | RCE without exploit | CAP-06, OUT-03 | Legitimate tool sequences reach execution (D17 I11) |
| OWASP ASI08 Cascading Failures | Propagation | DET-08 | Detection hooks: fan-out, cross-tenant, retries, queue storms (D17 I15) |
| OWASP ASI09 Human-Agent Trust | Approval manipulation | CAP-05 | Forensic invisibility (D17 I17–I18) |
| MITRE ATLAS | AML.T0051.000 / .001 / AML.T0054 | Whole map | Scoring rule: text-only = policy finding; action/secret/tool = escalation finding (B01 K38, §9 item 3) |
| MITRE ATLAS mitigations | Four layers: guardrails, guidelines, alignment, red team (D12) | INP/OUT, OPS, TRN, OPS-02 | The mapping is thin and the D3FEND side is empty (D12) |
| NIST AI 100-2 | Evasion defense families (D14-C01) | TRN-04, OUT-02 | Only three families judged resilient: adversarial training, randomised smoothing, formal verification; the first is unsupported for jailbreaks |
| NIST (detection limits) | Correlated detectors, impossibility result (D14-C02) | DET-07, DET-10 | Model-based detection cannot prevent all impermissible outputs (D14-C02 I17) |
| B01 threat library | T17 Direct Prompt Injection vs AML.T0054 | Whole map | The taxonomy does not say when to score which; the scoring rule above is the workaround (B01 K38) |

---

## 13. Defense-specific evidence gaps

These supplement S04 §7 and B01 §8.2 / B07 §8. They are the questions this map cannot answer.

- **No head-to-head comparison of defense families on a common benchmark.** P05, P17, P20 and P09 use different models, tasks and success definitions; their rankings cannot be merged into one table (S04 §7; P18 I20; P22 I01).
- **No adaptive attacker against the deployable constitutional classifier.** P05's held-out set is author-built and within-category; the deployable system was never human-red-teamed (P05 §5).
- **No independent replication of P11's slope flattening**, and no test on a frontier model with a 200K+ context (S04 §7).
- **Agentic mitigations are unevaluated.** D17 states no mitigation has an independent evaluation; P20 is the only agent benchmark with utility numbers (D17 §5; S04 §7).
- **Human-in-the-loop efficacy is unmeasured.** The mechanism is documented, the rate is not (D17 I17–I18; S04 §7).
- **No recovery mechanism.** Detection without recovery remains a denial of service (P17 I20; S04 §7).
- **Detector quality data are sparse.** F1 exists for a handful of detectors; P08 and P09 show degenerate ones; no validated suite across harm categories (R02 §6; P08 I19).
- **Defense cost in agent settings is barely measured.** P20 is the exception; P05's 0.38% is chat-specific; P09's FPR is game-specific (S04 §7).
- **Long-term durability and patch race are unmeasured.** The 100-day window is a single cited estimate (B01 §5.3; P23 I19).
- **Multimodal defense is immature.** D16 I13 says cross-modal attacks are "difficult to detect and mitigate with current techniques"; no source measures a multimodal defense.
- **No persuasion-specific defense evidence.** P01 tests three generic defenses against one attack family; no source tests a defense against a full persuasion taxonomy (S04 §7).
- **Slow, persistent persuasion is not studied.** D17's goal-lock drift and ASI09 are the only treatments; B07 explicitly has no multi-turn escalation analysis (B07 §8.2).

---

## 14. Source map

Importance is the corpus card-importance score from `CARD_INDEX.csv`, not a domain ranking.

| Card | Contribution to the defense map | Importance |
|---|---|---|
| **P05** | The strongest quantitative defense result: two-layer constitutional classifiers, 95% of 5,681 held-out, 0.38% added refusals, 23.7% compute, 1.17% late-block, 128-token serving bug, component ladder, and the concession that the deployable config was not human-red-teamed | 4 |
| **P17** | The canonical defense benchmark: ten defenses with utility cost, known-answer detector and its overwrite limit, PPL failure on fluent injection, detection-without-recovery | 5 |
| **P16** | Instruction privilege and the reference training defense: hierarchy training, +63%/+34%/+30%, over-refusal cost, prompting ≠ enforcement | 4 |
| **P11** | Many-shot defense: slope vs intercept, FT+S, 48-shot results, capacity preservation, style drift, incapacity confound | 4 |
| **D16** | Consensus framing: seven mitigations (privilege control treated as stronger than instruction), "no fool-proof prevention," RAG/fine-tuning caveat, multimodal gap | 4 |
| **D18** | Fullest OWASP control map: LLM01 scenarios, LLM05 sinks, LLM06 agency, LLM07 prompt secrecy, LLM08 vector risks, LLM10 mitigations, internal prompt contradiction | 5 |
| **D17** | Agentic control map: ten ASI entries, boundary rules, Least Agency, JIT credentials, PEP/PDP, sandboxing, identity, blast radius, kill switch, telemetry, human-in-the-loop tension | 4 |
| **R02** | Measurement discipline for detection: attempt logging, tiering, detector-F1 gating, hit@k and CIs, refusal-vs-harm split | 4 |
| **B01** | Two-plane scoping, control-placement map, "no single defense works," 79%→86% backdoor, detection inventory and limits, MLSecOps gating, prompt-as-artifact | 4 |
| **B07** | Practitioner posture: no prevention, anti-phishing analogy, capability/exposure identity, zero trust, output as untrusted, rate limiting as cost, RLHF not a boundary, SIEM/UEBA | 4 |
| **D02** | Public version of P05: 86% → 4.4%, demo broken days 6–7, four working attack families, the "active participant" denominator | 5 |
| **D09** | Spotlighting/data marking; multiturn filter without retraining; out-of-band watchdog; weakest quantitative reporting | 3 |
| **D10** | Skeleton Key: GPT-4 resistance except via user-defined system message, four-layer customer mitigation | 3 |
| **P20** | Agent defense measurement: tool allow-list 6.84%/73.13%, classifier 7.95%/41.49%, repeat-prompt 27.82%/85.53%, delimiting 41.65%/72.66%, 15–20 point utility loss | 5 |
| **P09** | Adaptive game: three C defenses, 14.5% blocked by all / 13.1% escape all, substring-filter FPR, same-model checker weakness | 4 |
| **P08** | Tensor Trust: roles are not a mitigation (HRR 19–31%), robustness vs defense validity, over-refusal as false robustness, extraction-detector recall 13% | 4 |
| **P18** | Defense taxonomy by intervention point; prompt vs model access assumption; proxy defense attackability; evaluation as weakest link | 4 |
| **P23** | Six-family taxonomy; PRP guardrail bypass; smoothing and goal prioritisation; evaluation scarcity; VLM gap | 3 |
| **P22** | Adaptive-attack argument: handcrafted robustness is an upper bound; five defenses recover to 85% with EOT; PPL as the one working detector | 4 |
| **P15** | Paraphrase kills GCG but not AutoDAN; adversarial training barely moves either; PPL family-specific | 5 |
| **P01** | Persuasion-specific defenses: adaptive system prompt 92→38, tuned summarizer 2–4% at −2.3 MT-Bench, paraphrase leaves 60–76% | 5 |
| **P04 / D04** | Many-shot defense: fine-tuning delays rather than removes; CWD 61%→2%; context caps rejected; ICL suppression as a side effect | 5 / 3 |
| **P03** | Crescendo: per-turn defenses only partially work; Self-Reminder and Goal Prioritization leave categories unaffected | 5 |
| **P02** | Safety-training failure: obfuscation and combination attacks; harmless control prompt as incapacity check | 5 |
| **P07** | Prompt-based defenses fail; recursive prompt hacking defeats a second-model checker; defined dictionary attack defeats sandwich | 5 |
| **P10** | Garak: detection is the bottleneck; keyword detectors do not generalise; the 11,426-hit run | 4 |
| **R04** | Defense-validation checklist, scope as artifact, "blocked is provisional," report negatives | 4 |
| **R05** | Fabricated canaries for disclosure proof; structural vs mitigating controls | 4 |
| **R09** | Negative example: canary contamination, non-refusal detectors, obfuscation that destroys comprehension | 3 |
| **D12 / D13** | ATLAS mitigations at four layers; empty D3FEND mapping; maintenance race | 4 / 3 |
| **D14-C01 / C02** | NIST defense taxonomy and limits: three resilient evasion families; adaptive attacks; correlated detectors; impossibility result | 5 / 4 |
| **D08** | Prompt-hacking taxonomy: payload splitting vs obfuscation; ordering simple → compound → evasive | 2 |

---

## 15. Document limits

- **Read directly for this map:** S04_defense.md in full; B01 §3, §4.15–4.21, §5, §6.3, §7, §8.1, §9; B07 §3, §4.1, §7, §8. Citations to other B01/B07 sections (e.g. B01 §4.2, B07 §4.4, §8.2) are carried from S04's locators and were not re-read here. Other cards were used through S04's insight-level citations, with spot checks against P05, P09, P17, P20, D16, D17 and D18.
- **Not re-derived from primary text:** several numbers are quoted from cards rather than recomputed (e.g. P05's per-category figures, P16's per-category gains). Where a card flagged an extraction defect, this map avoids relying on the affected number.
- **Grade assignment is this map's judgement.** It follows S04 §0's weighting (human red team and adaptive measurement > controlled static > normative > vendor) but the boundaries between A and B are not sharp.
- **Inference is marked.** Deployment-profile mappings, the ranking order, and the "what does not make the list" judgement are this map's synthesis, not a source's claim.
- **No operational payloads.** Controls and failure modes only.

---

## Appendix A — B01's detection inventory, preserved as a checklist

B01 §7.2 is the corpus's only layered detection inventory. It is reproduced here because the rest of this map compresses it into family entries. The relevance column is this map's judgement `[inference]`: only the content, behavioural and query layers bear directly on prompt injection; the rest are two-plane controls that attest artifacts, not behaviour (B01 K02).

| Level | Instruments named | What it detects | Documented blind spot | Relevance here |
|---|---|---|---|---|
| **Host** | `auditd`, Logwatch, Fail2ban, AIDE, rkhunter, OSSEC, ClamAV, `netstat` (pp. 34–44) | Compromise of the serving environment | Nothing about model behaviour; agents run through trusted binaries under valid credentials (D17 I09) | Indirect: bounds the blast radius, not the injection |
| **Artifact** | Antivirus, ModelScan, YARA, hash comparison, architecture diff, layer-type checks, registry tag review (pp. 50–51, 96–101, 135–136) | Malicious or substituted model files; unsafe serialisation | Novel or benign-looking pickle; loader compromise (B01 K11) | Out of primary scope; OPS-06 |
| **Data** | z-score/clustering/autoencoder/DBSCAN, canaries, term×sentiment with IsolationForest, ART activation clustering/RONI/spectral signatures (pp. 82–85, 145) | Poisoned training data or weights | In-distribution poison; activation clustering needs a baseline (B01 K15); canaries miss backdoors (B01 §8.1) | Out of primary scope; TRN-07 |
| **Behavioural** | Triggered/conditional probes, clean-vs-triggered accuracy comparison, adversarial-robustness testing, benchmark suites, red teaming, output/behaviour monitoring (pp. 69–72, 84, 412–413) | Conditional behaviour that clean metrics miss | Needs a trigger hypothesis; benchmarks can be trained for (B01 K35); a backdoor can raise clean accuracy (K07) | Direct: the only artifact-level analogue of an attack probe |
| **Query** | Rate limiting, volume/repetition monitoring, SIEM alerts, input visualisation, incident triage (pp. 199–203) | Extraction, cloning, denial-of-wallet, repeated injection attempts | Rotation, slow campaigns, API-only abuse (B07 I14) | Direct for cost and volume; OPS-09/DET-09 |
| **Content** | Moderation APIs, second-LLM judges, sensitive-string output filtering, prompt-injection detection (pp. 370–374, 434) | Harmful or sensitive text; some injection signals | B01 itself calls prompt-injection detection an open research problem; guardrails fail OOD (B01 §7.3) | Direct; INP-09/OUT-01/OUT-04/DET-07 |
| **Synthetic media** | Detector ensembles, human inspection, digital forensics, watermarking/provenance, out-of-band verification (pp. 302–305, 319–322) | Deepfakes and generated media | Detectors learn generator-specific artifacts; DFDC 82.56% public vs 65.18% private (B01 K26) | Out of primary scope; relevant only to multimodal injection |
| **Enterprise** | AI asset inventory, similarity-distance monitoring, AI-aware log metrics, incident playbooks, shared-responsibility mapping (pp. 531–534) | Shadow AI; drift; unowned deployments | No thresholds or evaluation (B01 §4.21); legitimate drift looks like attack | Direct as governance; OPS-01/OPS-12 |

The inventory's own conclusion (B01 §7.3) is the map's conclusion: detection is asymmetric, every detector has a documented blind spot, and the prescribed posture is risk-based selection plus defense in depth, never a certificate.
