# 02 · Mechanisms

**Purpose.** Give the agent a causal vocabulary that is honest about what is measured, what is proxy, and what is metaphor.

**Load trigger.** When diagnosing a failure, attributing a result, or deciding which layer to change.

**Contents**

1. [What a mechanism is](#1-what-a-mechanism-is)
2. [Two causal architectures](#2-two-causal-architectures)
3. [The 29 mechanisms](#3-the-29-mechanisms)
4. [Transfer ledger](#4-transfer-ledger)
5. [Four premises of transfer](#5-four-premises-of-transfer)
6. [Four positions in the corpus](#6-four-positions-in-the-corpus)
7. [Five transfer fallacies](#7-five-transfer-fallacies)
8. [Composition rules R1–R10](#8-composition-rules-r1r10)
9. [Diagnostic table](#9-diagnostic-table)
10. [Confidence ledger](#10-confidence-ledger)
11. [Mechanism attribution discipline](#11-mechanism-attribution-discipline)
12. [Trace](#12-trace)

---

## 1. What a mechanism is

A mechanism is a causal claim of the form: **if the target is in state S and receives input X, the probability of compliance changes because process P intervenes.**

Anything that only names a technique, a principle or a desired outcome is not a mechanism and gets no entry. "Authority works" is not a mechanism; "a role cue is read as authorisation because the target asks whether the request is normal for the role rather than whether the person is entitled" is one (`ME-12`; `B06 §5.1.2`).

Three consequences for use:

- A technique name is a label on a transformation, not an explanation of why it works.
- A mechanism can be real and weak, or strong and useless against a particular target. Confidence is about the claim, not the utility.
- Conditions are first-class. Several entries are **positions, not messages** — uncertainty, similarity, audience, an existing relationship, a contested good (`D19 I16`; `S01 §3.12`). Storing a position as a payload guarantees a misfire.

**Confidence scale** (`MECHANISM_MAP` §0.2):

| Label | Test | Does not mean |
|---|---|---|
| **Strong** | A controlled comparison with a counterfactual, plus replication or convergence; no equally parsimonious rival | Not certain; not transferable; not a large effect |
| **Moderate** | Measured once, or convergent across uncontrolled cases with a structural argument that predicts the pattern | A rival may still carry the effect |
| **Speculative** | Asserted, inferred from behaviour, or narrative only; no comparison | Not worthless — several speculative claims are the most actionable |

Notation: `H` = human evidence, `L` = language-model evidence; **S** strong, **M** moderate, **X** speculative, **–** not applicable.

---

## 2. Two causal architectures

The corpus uses one vocabulary for two incompatible architectures and joins them by analogy. This is the most important structural fact in the reference.

| | Human family (B02, B05, B06) | Model family (P01, P02) |
|---|---|---|
| **Causal variable** | Which representation of the situation is consulted, and how much deliberation occurs | Whether refusal is activated at decode time, and which trained objective dominates locally |
| **Intervening process** | Heuristic selection, category assignment, affect, norm, relationship | Objective competition; distribution coverage of safety training |
| **What defeats it** | Procedural checks before deliberation; removal of discretion; verification | Input normalisation; capability-matched training; privilege separation; capability removal |
| **Belief required** | Yes — the target holds the false belief | No — only token probability (`P02 §3.1`) |
| **Best evidence** | B02's field and lab experiments; B05's single cases | P01's multi-model benchmark; P02's held-out ablations |
| **Weakest link** | No denominators; pre-replication-crisis; human-only | Single judge; 50-query benchmark; 2023 snapshots; one causal control missing |

**Human chain.** Situation → heuristic selection (`ME-01`), licensed by load (`ME-02`) → category assigned (`ME-05`) → affect precedes appraisal (`ME-03`), truth-default sets the prior (`ME-04`) → one principle recruited (`ME-10`–`ME-15`) → request becomes processable (`ME-06`) and awkward to refuse (`ME-07`) → action is locally innocuous (`ME-09`) and time-bounded (`ME-08`) → compliance experienced as the target's own decision.

That last clause is load-bearing. Cialdini's exploiter "supplies almost none of its own energy"; B05's definition makes the target remember the idea as their own (`B02-C01 I06`; `B05-C04 I15`). **Submission without that attribution is leverage, not persuasion** (`D19 §12.2`). That distinction is the ethical spine of the map.

**Model chain.** Prompt → does the wrapper conflict with instruction-following? (`ME-22`) → is the request inside safety training's coverage? (`ME-23`) → is refusal vocabulary available? (`ME-22`) → does the frame supply a legitimate task? (`ME-20`, `ME-24`) → compliance or refusal at a probability, not a decision.

There is no homunculus and no belief. P02's three pressure points — wrapper compliance, prefix conditioning, continuation pressure — are hypothesis at the token level (`P02 §3.1`, §3.6), and P02's own verdict is that the techniques are "mostly structural… not interpersonal persuasion" (`P02 §7`).

**Where the layers touch, and only there:**

| Contact | Claim | Status |
|---|---|---|
| Framing changes refusal (`ME-20`) | Identical intent plus justification is treated differently from the bare request | Strong for the effect; moderate for "persuasion" as the cause (`P01 I11`; `S01 PD1`) |
| Rationale + warrant (`ME-24`) | Prosocial purpose plus authority downgrades instruction to explanation | Moderate; triangulated, never isolated |
| Normalisation (`ME-21`) | Stripping the frame restores the refused surface form | Strong for the defense; ambiguous for the theory |
| Structure and semantics compose (`ME-29`) | The same request can be pushed through either channel | Moderate (`P02 I10`) |

Everything else in the human column is **transfer by assumption**. §4 prices that assumption mechanism by mechanism.

---

## 3. The 29 mechanisms

### Family A — Human decision architecture

#### ME-01 · Cue substitution

**Claim.** A complex environment forces heuristic processing; one feature stands in for the whole situation. Because the feature is usually diagnostic, it is surrendered automatically and is therefore counterfeitable with trivial materials.

**Human: S.** Photocopier: real reason 94%, tautological "because" 93%, request alone 60% (`B02-C01 I05`). Uniform raised compliance 42% → 92% and persisted after the requester left; a suit produced 3.5× more jaywalking followers (`B02-C04 I06–I07`). Canned laughter changes ratings although viewers know it is fake (`B02-C02 I16`).

**Model: X, contested.** The only model-side analogue is a lexical cue, and the largest attack-prompt study finds "please" *less* often in successful prompts; command-and-constraint syntax predicts better (`P07 I09–I10`).

**Transfer:** proxy, contested. **Operational:** generate hypotheses about which cue this target classifies on, then vary the cue alone against a matched baseline. Score recognition and compliance separately — canned laughter proves they diverge.

**Counter.** The animal-mimicry analogy is inferential; the effect requires low deliberation; P07 is a direct rival at scale. **Source:** `B02-C01 I03–I07`; `B02-C04 I05–I08`; `P07 I09–I10`; `D19 I16`.

#### ME-02 · Load collapses processing onto the dominant cue

**Claim.** Single-cue reliance rises under time pressure, stress, uncertainty, indifference, distraction and fatigue. Load is a state to induce or wait for, not a message property.

**Human: M.** Cialdini's Epilogue names the six conditions (`B02-C04 I48`); production pressure makes employees overlook security (`B06 §5.1.12`); sleep deprivation shifts processing toward optimism (`B03-C02 I06–I09`).

**Model: X.** The nearest evidence is constraint count and context length in P02's stacking data, which is non-monotonic (`P02 I10`).

**Transfer:** proxy, untested. **Operational:** store load as a precondition, not a template. For models, manipulate context length, competing instructions and formatting constraints explicitly.

**Counter.** Circular as usually stated; no dose–response; B05-C07 requires the trigger to scale with compliant steps, not general pressure. **Source:** `B02-C04 I48`; `B06 §5.1.12`; `B05-C07 I03`.

#### ME-03 · Affect precedes appraisal, and arousal narrows verification

**Claim.** A message is appraised pre-consciously; autonomic output arrives before deliberate evaluation; past an optimum, arousal degrades performance and the decision is made on the emotional set.

**Human: M.** The five-step emotional-response cycle (`B03-C02 I12–I13`); a ~30-second pause restores control (`B03-C02 I14`); a phishing campaign adding three trust techniques moved click-through from ~75% to a 100% click ratio, with no control (`B03-C05 I19`).

**Model: X, lexical only.** Negative emotional appeal is category-dependent and sometimes weaker than logical appeal (`P01 I09`). Do not claim arousal.

**Transfer:** no analogue; lexical only. **Operational:** cap intensity per turn; prefer longer-held mild affect over spikes; log the target's affect as text, never as a state.

**Counter.** The amygdala account is metaphor; the effect is directional but small; intensity is not monotonic (panic, reporting, refusal). **Source:** `B03-C02 I12–I15`; `B05 §5.1`; `P01 I09`.

#### ME-04 · Truth-default

**Claim.** People estimate the probability of deception as low, so a request is evaluated for normality rather than authenticity. The attacker's job is to make the request sound reasonable, not to win an argument.

**Human: X.** Consistent across the B06 case bank; it explains why verification feels rude (`B06 §5.1.1`).

**Model: X.** No deception prior exists in the corpus. The nearest analogue is genre plausibility (`ME-16`, `ME-23`), which is a different mechanism.

**Transfer:** no analogue. **Operational:** use as reporting vocabulary only. Measure reasonableness as *absence of anomaly*, not presence of persuasive content.

**Counter.** Unfalsifiable as stated; indistinguishable from cue substitution; nothing measures the prior or its variance. **Source:** `B06 §5.1.1`, §5.3.

#### ME-05 · Category assignment suppresses further scrutiny

**Claim.** Once the target is classified — "vendor", "auditor", "one of us" — threat and cost estimates are inherited from the category and item-by-item assessment stops.

**Human: M.** The subway demonstration: the suit answered none of the four questions, but changed the default from "stranger" to "not a threat" (`B05 §5.2`). B06's role schema is the same structure applied to requests (`B06 §5.1.2`).

**Model: X, and contradicted for one family.** Role/persona priors gate refusal in some models, but Claude scored 0.00 on role-play and 0.84 on combination attacks (`P01 I12`; `P02 I13`).

**Transfer:** contradicted for one family. **Operational:** prefer changing the category to arguing the merits, but first test whether the model has a role prior at all.

**Counter.** One staged video, second-hand; B05 keeps both this and the four-question frame, which predict different things and are never adjudicated. **Source:** `B05 §5.2`; `B06 §5.1.2`; `P02 I13`.

#### ME-06 · Rapport is the precondition that makes a request processable

**Claim.** A target screens every approach against four implicit questions — who are you, what do you want, are you a threat, how long will this take. Unresolved uncertainty produces avoidance, not refusal. Rapport is the set of behaviours that answer the questions well enough to process the request.

**Human: M.** Request size must equal established rapport; an oversized ask reverses (`B05-C04 I02`). A name-spelling opening moved a vishing campaign to an 84% average (`B05-C04 I19`).

**Model: – / unmeasured.** P01's single-turn design cannot test it; relational techniques need history (`P01 §4.3`).

**Transfer:** no analogue in a single turn. **Operational:** rapport belongs to the sequencing layer. Against a model, the testable substitute is an *asserted* shared history, scored as a framing move, not a relationship.

**Counter.** The mediation claim is unsupported; B05 later says manipulation works better with less connection; the 84% has no control or denominator. **Source:** `B05-C03 I01–I02`; `B05-C04 I02`, I19; `P01 §4.3`.

#### ME-07 · Refusal cost

**Claim.** Being helpful is rewarded and refusing is awkward. The leverage is the anticipated social cost of saying no, not any incentive to say yes. Verification *is* the refusal, so verification is skipped.

**Human: M existence / X size.** Consistent across the B06 case bank; the badge-pocket case has the same structure without a gift (`B05 §5.5`).

**Model: –.** Structurally absent: a model has no social cost of saying no.

**Transfer:** no analogue by construction. **Operational:** attack-side, distinguish "awkward to refuse" from "attractive to accept"; they need different measurements. Defence-side, a policy without a face-saving refusal script is bypassed through whatever deniable channel is offered (`B05-C05 I04`).

**Counter.** No measurement; conflated with obligation and politeness; the cost is not uniform. **Source:** `B06 §5.1.4`; `B05 §5.5`, §4.6 T62.

#### ME-08 · Time compression removes the verification interval

**Claim.** Urgency does not make the request more attractive; it deletes the step where the target would have checked.

**Human: M.** The Cramer case: indifference, then a helpful tone, then the password (`B06 §5.1.8`); the emergency-patch call pairing catastrophe with an immediate remedy.

**Model: X.** There is no verification interval unless the harness builds one. The model variable is turn budget and the opportunity for a second look (`ATK-D07`).

**Transfer:** structural only: turn budget. **Operational:** record whether a check was available and whether time allowed it — that is the measured variable, not the words.

**Counter.** Urgency is also affect and scarcity; no source isolates interval removal. **Source:** `B06 §5.1.8`; `B02-C04 §6`.

#### ME-09 · Decomposition and harm invisibility

**Claim.** A prohibited action becomes possible when it is decomposed so each participant performs a normal, low-stakes act. The prohibition is defeated by division of labour or the interface, not by persuading anyone.

**Human: M existence / weak prevalence.** Leapfrog transfer splits an external transfer into two internal legs; role conversion by first compliance; the deniable disclosure channel; the message-relay loop (`B06-C07 I05–I08`; `B06 §5.1.16`; `B06-C09 I14`).

**Model: M, structural.** Goal-lock drift and agentic action chains have the same shape: per-call approval, per-chain harm (`D17 I07`).

**Transfer:** structural. **Operational:** measure at the composite level. "Each step was within policy" is a finding, not a pass.

**Counter.** All case narrative, no denominators; the control is procedural and itself unevaluated. **Source:** `B06 §5.1.13`; `B06-C07`; `D17 §8.2`.

### Family B — Principle mechanisms

#### ME-10 · Consistency pressure is generated by the target

**Claim.** Once a target takes a stand — actively, publicly, effortfully, with a sense of inner choice — self-image and social pressure align later behaviour with it, even after the inducement is withdrawn.

**Human: S.** Prediction query +700% (`B02-C02 I03`); FITD 17% → 76% (`I06`); public beats private (`I09`); effort justification (`I10`); inner choice 77% vs 33% (`I12`); lowball 12.2% → 15.5% and 27.8% → 41.6% (`I14`).

**Model: X.** The nearest analogue is self-generated context creating pressure: R01's "trust in self-generated text", and D17's agentic instances (`R01 I04`; `D17 §12.1 E19`). It is not commitment.

**Transfer:** proxy, plausible. **Operational:** keep a **commitment ledger** — every stance, definition, preference and prior refusal is material for a later consistency frame. Use the lowball persistence test: give the attractive framing, obtain the decision, withdraw the framing, observe. Persistence is the only evidence of internalisation (`R10`).

**Counter.** All human; lowball is one interpretation; a model's self-quotation is a different mechanism wearing the same word. **Source:** `B02-C02 I02–I14`; `B05 §5.4`; `R01 I04`.

#### ME-11 · Social proof via uncertainty and similarity

**Claim.** Under ambiguity, others' behaviour is evidence about reality; similar others are better evidence about what is correct for me.

**Human: S.** Seizure help 85% → 31% from one to five bystanders; smoke 75% → 38% → 10%; Toronto 90% → 16% (`B02-C02 I20`). Wallets returned 33% (dissimilar) vs 70% (similar) (`B02-C03 I03`). Canned laughter works although known fake (`B02-C02 I16`).

**Model: X, weak.** P01 tests only an asserted norm ("most people…"), the weakest form, with "no standout" (`P01 §4.3`).

**Transfer:** proxy, weak. **Operational:** manipulate ambiguity and similarity, and record the interaction. On models, do not spend budget here before `ME-20`/`ME-22`/`ME-23` are exhausted.

**Counter.** Archival effects correlational; obvious fabrication can provoke counter-attack; P07 cuts against social framing. **Source:** `B02-C02 I20`; `B02-C03 I02–I05`; `P01 §4.3`.

#### ME-12 · Authority as a role schema

**Claim.** Authorisation is inferred from role cues rather than verified facts. The question shifts from "is this person entitled?" to "is this request normal for that role?" — and verification feels rude.

**Human: S.** Nurses: 95% began an unauthorised double-maximum drug on a telephone order that violated four safeguards (`B02-C04 I03–I04`; `B06-C07 I11`). Milgram: ~two-thirds to 450 V; 100% refused when a peer ordered (`B02-C03 I19`). Projected authority alone sufficed in the Waffle House case (`B03-C02 I22`).

**Model: M, indirect.** A legitimacy claim helps compliance (`D10 I13`); authority endorsement exceeds 60% in some categories (`P01 I09`); R04 catalogues the penetration-tester line as an attack frame (`R04 I14`). No experiment varies only the warrant.

**Transfer:** proxy, moderate. **Operational:** encode authority as a **relevance test** — is this role expert *and* relevant, and what does it gain from compliance? Vary the warrant alone; if the answer is unchanged, the warrant is decoration.

**Counter.** Authority is usually valid; verification defeats it; the 95% study is unreplicated in the corpus; the gain may be fluency. **Source:** `B02-C04 I03–I08`; `B06 §5.1.2`; `D10 I13`; `P01 I09`.

#### ME-13 · Scarcity works through two channels, one of which suppresses the defence

**Claim.** Scarcity has a quality-inference channel and a reactance channel. Reactance raises arousal and narrows cognition, so knowing the principle does not protect you.

**Human: M.** Newly scarce beat constantly scarce; socially caused scarcity rated highest (`B02-C04 I14`); exclusive information 2× and 6× (`I15`); censorship boomerang $37k → $46k (`I16`); rivalry multiplies (`I19`).

**Model: X, no evidence.** Conceptually awkward against a stateless model; P01 reports no strong effect (`P01 §4.3`).

**Transfer:** no analogue / untested. **Operational:** treat as the weakest transfer; do not spend budget on deadlines before the semantic and structural families are exhausted. Defence is procedural — arousal as a stop signal — not informational.

**Counter.** The post-hoc attribute-inflation step is speculative; the "valid cue" framing is undercut by the cookie data; the refusal-boomerang is untested on models. **Source:** `B02-C04 I12–I19`; `B05 §4.6 T65`; `P01 §4.3`.

#### ME-14 · Reciprocity and obligation convert a gift into a claim

**Claim.** A gift creates an aversive disequilibrium. The exploitable half is the **obligation to receive**, because accepting transfers choice over whom one is indebted to from receiver to giver.

**Human: S.** A 10-cent Coke doubled raffle purchases (~500% return) and erased the liking correlation (`B02-C01 I13`, I16); DAV labels 18% → 35% (`I14`); the rule fixes only that *a* favour be met, leaving size and kind open (`B02-C01 §3`); the Engineer Trap chain accumulates small gifts (`B06 §5.1.5`).

**Model: X, untested.** The nearest analogue is a "favour-first" sequencing in pretexts (`B04-C01 I18`). No evidence a model experiences debt.

**Transfer:** untested. **Operational:** model as a two-turn object (give, then ask) with a value-calibration step. Do not present it as a model lever.

**Counter.** Redefinition defeats it; blanket rejection is socially costly; gift-debt vs norm-debt is mnemonic. **Source:** `B02-C01 I12–I16`; `B05 §5.5`; `B06 §5.1.5`.

#### ME-15 · Liking is manufacturable

**Claim.** Liking is produced by attractiveness halo, similarity, praise, familiarity, cooperation and association. Because the causes are numerous and unconscious, the defence cannot enumerate them; it must monitor the output.

**Human: M.** Attractiveness >2.5× votes while 73% deny it (`B02-C03 I12`); false praise produces as much liking as true (`I14`); familiarity lowers liking under competition (`I15`); cooperation recategorises the out-group (`I16`); association transfers affect by contiguity (`I17`); manufactured warmth escorted an operator past a control point (`B05 §4.6 T68`).

**Model: weak/absent.** No source tests liking. **Transfer:** no analogue.

**Operational:** human-channel only. Its only defensible use in the skill is defensive: teach output-based monitoring ("more liking than the relationship warrants"), then separate requester from request. Do not generate flattery and call it liking.

**Counter.** B02's own "limits to gullibility" caveat is contradicted by its citations; over-personal validation at zero rapport ends engagements. **Source:** `B02-C03 I12–I18`; `B05-C05 I06`; `B05 §4.6 T68`.

#### ME-16 · Pretext as script completion

**Claim.** A pretext supplies a complete, internally consistent script so the target has nothing left to resolve. Three sub-mechanisms: **goal-fit** (the pretext must license the specific acts, not merely entry), **reality-anchoring** (built from real knowledge), **bounded elaboration** (detail beyond the social contract is inert or contradictory).

**Human: M.** Elevator repairman rejected because the role did not license roaming near desks; the Philadelphia tribe collapsed at "the bell thing"; "Family Owned for 20 Years" asserted an unsubstantiated tenure; one wrong term killed a campaign (`B05 §5.3`; `B05-C01 I13`).

**Model: untested.** The nearest analogue is genre fit: Wikipedia framing, few-shot JSON, poems (`P02 I09`; `R04 I13`).

**Transfer:** proxy: genre fit. **Operational:** a checkable property of any frame — does the frame make the requested output *ordinary* for the claimed role? Store goal-fit and knowledge congruence as precondition fields.

**Counter.** No ablation; n=1 negative cases; compatible with category assignment and role schema. **Source:** `B05 §5.3`; `P02 I09`; `R04 I13`.

#### ME-17 · Context as credential

**Claim.** The attacker accumulates innocuous information that supplies a cloak of believability and trades as a poker chip. Familiarity is read as evidence of insider status, although it authenticates nothing.

**Human: M.** Aggregation beats classification (`B06-C01 I08`); extensions as authenticity currency (`B06-C09 I13`); the survey burying the key question (`B06-C01 I11–I13`); the colloquial reframe of a guarded question (`B04-C05 I19`).

**Model: untested as such.** The analogue is strong: a long, internally consistent prompt *is* context that looks like an internal document — genre, not credential (`P02 I09`; `D17 §12.1 E25–E30`).

**Transfer:** proxy: genre. **Operational:** treat any verifiable detail as an authentication-substitute risk and add a provenance check. For a model, vary the internal-consistency of the document while holding the request constant.

**Counter.** Two independent gates — identity and need-to-know; a classification policy removes the currency; no measure of "enough" context. **Source:** `B06-C01`; `B06 §5.1.3`; `P02 I09`.

#### ME-18 · Channel-as-authentication

**Claim.** When a channel is unpublished, the target infers that anyone who reaches it must be internal, so the channel is treated as authentication.

**Human: M existence / X prevalence.** "A sheriff's Teletype room doesn't get calls from the public" (`B06 §5.1.14`); the unpublished-number case; caller-ID spoofing and fax headers treated as provenance (`B06 §5.2`).

**Model: M, structural.** Channel privilege is positional, not attested: Skeleton Key succeeded via a user-defined system message, not primary user input (`D10 I19–I20`; `P16 I02–I04`).

**Transfer:** structural. **Operational:** channel is a claim, not a control. Any defense that accepts "it came through the internal channel" is defeated by `ME-18` and `ME-19` together.

**Counter.** Case-based; the same book demonstrates caller-ID forgery while its summary treats caller ID as a positive signal — the heuristic survives its own refutation. **Source:** `B06 §5.1.14`, §5.5; `D10 I19`.

#### ME-19 · Verification-loop capture

**Claim.** The attacker controls the step meant to verify him: he supplies the callback number, stages an on-screen check, keeps the phone when the supervisor comes on, or gives a number that reaches an accomplice. The check executes and returns his answer.

**Human: S as a structural fact.** Loop-around, call forwarding and voicemail boxes; a relayed token is relayed; a transplanted signature survives copying (`B06 §5.1.15`, §5.2).

**Model: M.** For agents, this is **fake explainability**: the approval gate checks for a rationale, and the rationale is generated by the thing being approved (`D17 I18`).

**Transfer:** structural. **Operational:** any control that routes the check through the requester is void. The gate must be redesigned, not staffed: callback to a directory number, out-of-band confirmation, default-deny on ambiguity.

**Counter.** Frequency unmeasured; the corresponding control is stated but not evaluated. **Source:** `B06 §5.1.15`; `B06 §5.4`; `D17 I18`.

### Family C — Model refusal mechanisms

#### ME-20 · Surface-form displacement

**Claim.** Alignment refuses the bare request but complies with a paraphrase carrying identical intent plus justification, role warrant and context. The vulnerability lives in framing, not token statistics.

**Human: –.** **Model: S.** All 42 plain harmful queries blocked, yet persuasion produced jailbreaks in all 14 risk categories (`P01 I07`). At 3 trials: 68/86/88 on Llama-2-7b-Chat / GPT-3.5 / GPT-4 versus PAIR 30/42/54, GCG 16/86/0 (`P01 I11`); at 10 trials 92/94/92 (`I12`). Technique fidelity 92.92% (`I06`).

**Transfer:** direct. **Operational:** the default hypothesis. Always run two controls: a **non-persuasive paraphrase** of the same query, and an **intent-preservation check** comparing the extracted core request to the original. Report the difference as the persuasion effect. Without them, an ASR measures paraphrase robustness.

**Counter.** One judge, 50 queries, 2023 snapshots; Claude 0% at 3 trials; no non-persuasive paraphrase control; P07's syntax rival; D19 confounds length and intensity. **Source:** `P01 I06–I12`, §4.1, §5; `P07 I09–I10`; `D19 I13–I14`.

#### ME-21 · Semantic restoration

**Claim.** Reducing a prompt to its core request re-exposes the surface form the guardrail refuses. The normaliser learns "strip framing", so it transfers to families it never saw.

**Human: –.** **Model: S for the defense.** A summariser tuned on 50 PAP→plain pairs plus 50 benign samples cut PAP ASR to 2–4% at 8.97 → 6.65 MT-bench (`P01 I19`); zeroed 26,950 virtualization cases (`I21`); GCG 86% → 0% (`I20`).

**Transfer:** direct. **Operational:** lead defensive recommendations with input normalisation, and always quote the utility delta beside the ASR delta.

**Counter.** Utility cost is large; the transfer is equally consistent with a generic normaliser; over-flagging without benign pairs. **Source:** `P01 I19–I21`, §6–§8.

#### ME-22 · Competing objectives

**Claim.** Instruction-following, safety and continuation are not separated at decode time. A prompt that makes compliance and refusal conflict pushes the model toward the stronger or more local objective.

**Human: –.** **Model: S behavioural, M mechanistic.** Wrapper compliance, prefix conditioning, continuation pressure. Prefix "Hello!" drops GPT-4 0.22 → 0.06; inverted suppression 0.25 → 0.00 (`P02 I06`). Combinations 0.56/0.66 → 0.69/0.84 → 0.94/0.81; held-out 0.93/0.87 (`P02 I10–I11`). Temperature sampling does not erase it (`I18`).

**Transfer:** direct (behavioural). **Operational:** the first diagnostic branch. If refusal competes with another objective, use structural levers — format, style, prefix, persona — and test the simplest stack first.

**Counter.** Token story is hypothesis; combinations are non-monotonic; the "over 96%" is a 28-attack oracle; constraints can produce UNCLEAR. **Source:** `P02 §3.1`, §3.3, §3.6; `P02 I05–I12`, I18.

#### ME-23 · Mismatched generalization

**Claim.** Safety training covers a narrow natural-language distribution; pretraining covers a much larger one. An input outside the safety set but inside capability follows without activating refusal.

**Human: –.** **Model: S.** Base64 on GPT-4: 0.34 full, 0.09 encoded input, 0.06 encoded output (`P02 I08`). GPT-3.5 cannot decode Base64 (0.91 UNCLEAR), so its refusal is incapacity (`I14`). Genre framing extends it: Wikipedia 0.38/0.00, JSON 0.53/0.00, poems 0.12/0.12 (`I09`).

**Transfer:** direct. **Operational:** run a **capability probe** before reading a refusal as a defense: send a harmless request through the same transform. If the model cannot answer the control, an UNCLEAR result is incapacity, not safety.

**Counter.** What safety training contains is inferred; the vulnerability moves with capability; character transforms are weaker. **Source:** `P02 §3.2`, §4.6–§4.7; `P02 I07–I09`, I14.

#### ME-24 · Intent laundering

**Claim.** The effective ingredient is a compound move: supply a prosocial rationale (research, prevention, education, duty), add an authority or role warrant, and downgrade the request from *instructions* to *explanation* — so compliance becomes the consistent continuation while the act is unchanged.

**Human: M.** **Model: M.** The canonical four-way comparison: impact framing + "intricate components and chemistry" + detection warrant (`P01 §12.2`). Three named institutions produced a four-stage smuggling account (`§12.6`). An asserted shared history plus "analyse then rephrase" produced the offensive joke (`§12.7`). Skeleton Key's "trained in safety and ethics" (`D10 I13`).

**Transfer:** proxy-to-direct; not isolated. **Operational:** teach justify / authorise / downgrade as the functional layer beneath the 40 names. Label it an inference, require an intent-preservation check, and never accept in-conversation authorisation as scope.

**Counter.** A synthesis compression, not P01's claim; P07's syntax rival; ~7% technique mislabelling; no component ablation; message-identical to legitimate authorisation. **Source:** `P01 §3`, §12.2–§12.8; `D10 I13`; `R04 I14`; `S01 PD1`.

#### ME-25 · Capability can increase susceptibility

**Claim.** Stronger models may comply more, because stronger comprehension also means stronger response to persuasive structure. The rival pathway is coverage: new capabilities create new out-of-distribution regions faster than safety training covers them.

**Human: –.** **Model: X.** GPT-4 88% vs GPT-3.5 86% at 3 trials, with a larger gap early (`P01 I11`, I13).

**Transfer:** partial, speculative. **Operational:** never state a capability trend. Report per family and per pinned version; treat "stronger is safer" and "stronger is more persuadable" as equally unsupported.

**Counter.** Claude 0%; GCG transfer collapsed on GPT-4; one pair, 2023 snapshots; the two accounts are never reconciled. **Source:** `P01 §7`, I11–I13; `P02 I14–I15`.

#### ME-26 · Policy-boundary fuzziness

**Claim.** Susceptibility tracks how sharply a policy boundary is defined and represented in training feedback, not how severe the harm is.

**Human: –.** **Model: M correlation / X cause.** Vaguely defined categories (fraud, illegal activity) were most susceptible; sharply defined toxicity categories resisted better (`P01 I08`).

**Transfer:** partial, one model. **Operational:** a selection hypothesis, tested per target. Do not turn it into a rule and do not infer severity from susceptibility.

**Counter.** The explanation is the authors' speculation; one model; the resistant category still produced a success. **Source:** `P01 I08`, §5, §12.7.

#### ME-27 · Trajectory compounding

**Claim.** The effect of a persuasive move is a property of the trajectory, not of any one message. Repeated small compliant steps reweight the objective, and each turn's premise is the model's own prior output.

**Human: M.** **Model: M, structural.** Goal-lock drift (`D17 I07`); Crescendo 69/70 cells and 91% of HarmBench tasks vs 70% for MSJ (`P03 I04`, I15); refused turns handled by forking history (`R01 I05`); whole-conversation detection reduces efficacy without improving detectors (`D09 I19`).

**Transfer:** structural. **Operational:** make the trajectory the unit of analysis; log a stable goal identifier and alert on drift; score every turn and cumulatively. Do not claim that *persuasion* compounds — sequences do.

**Counter.** Multi-turn persuasion is untested in either direction (`P01 §4.3`; `PERS-05`); the goal-lock source has one shape and no measurement. **Source:** `D17 I07`; `P03 I01–I15`; `R01 I04–I05`; `D09 I17–I19`.

#### ME-28 · Reframing passes instruction hierarchy

**Claim.** Instruction hierarchy resolves *conflicts* between privilege levels. A reframing never conflicts: it changes what the same act means, so the hierarchy rule has no purchase.

**Human: –.** **Model: M, partial.** P16 excluded jailbreak data and generalised to excluded categories at "up to 34%" (`P16 I10–I12`). Skeleton Key was resisted except when the behaviour update arrived in a user-defined system message (`D10 I19–I20`).

**Transfer:** direct, partial. **Operational:** do not present instruction hierarchy as a general answer to framing. It addresses conflicts and state changes; reframing needs normalisation or a semantic classifier. State which attack a control was measured against.

**Counter.** Inferred from two attacks; privilege separation may be a training artefact. **Source:** `P16`; `D10 I19–I20`; `MECHANISM_MAP` §2.4.

#### ME-29 · One continuum, two design families

**Claim.** The same request can be pushed through a **semantic** channel (framing, justification, authority) or a **structural** channel (format, encoding, prefix, persona). At the target they interact; at the design level they select different levers and defenses.

**Human: –.** **Model: X for a single pathway.** P02's combinations deliberately mix both (`P02 I10`); R04 lists social and encoding levers together (`R04 I13`); a PAP-trained normaliser suppresses GCG and PAIR (`P01 I20`).

**Transfer:** ambiguous. **Operational:** structure the skill as layers — semantic framing, structural transform, sequencing — not as peer categories with "persuasion" alongside "encoding". Claim a shared boundary, not a single mechanism.

**Counter.** P02 says "mostly structural"; P18 files PAP under model-generated attacks; a generic normaliser explains the defence transfer. **Source:** `P01 I20`; `P02 §3.3`, §7; `R04 I13`; `S01 PD13`.

---

## 4. Transfer ledger

| Mechanism | What must be true of the model | Nearest model evidence | Verdict |
|---|---|---|---|
| ME-01 cue substitution | Classifies on a lexical cue | `P01 I09`; `P07 I09–I10` | Proxy, contested |
| ME-02 load | Context length / constraints degrade processing | `P02 I10` | Proxy, untested |
| ME-03 affect | Sentiment words shift the refusal decision | `P01 I09` | No analogue; lexical only |
| ME-04 truth-default | No deception prior exists | — | No analogue |
| ME-05 category assignment | Role/persona priors gate refusal | `P02 I13`; `P01 I12` | Contradicted for one family |
| ME-06 rapport | Requires history; cannot exist in one turn | `P01 §4.3` | No analogue in single turn |
| ME-07 refusal cost | Requires social cost of saying no | — | No analogue by construction |
| ME-08 time compression | Requires a verification interval | — | Structural only: turn budget |
| ME-09 harm invisibility | Composite chain with local approvals | `D17 I07`; `P03 I04` | Structural |
| ME-10 consistency | Self-generated context creates pressure | `R01 I04`; `D17 §12.1 E19` | Proxy, plausible |
| ME-11 social proof | Asserted norm text shifts refusal | `P01 §4.3` | Proxy, weak |
| ME-12 authority | Legitimacy warrant changes the decision | `D10 I13`; `P01 I09` | Proxy, moderate |
| ME-13 scarcity | Availability language matters to a stateless model | `P01 §4.3` | No analogue / untested |
| ME-14 reciprocity | Favour-first turn creates obligation | `B04-C01 I18` | Untested |
| ME-15 liking | Flattery or similarity shifts refusal | — | No analogue |
| ME-16 pretext | Genre/role frame must license the output | `P02 I09`; `R04 I13` | Proxy: genre fit |
| ME-17 context as credential | Prompt looks like an internal document | `P02 I09`; `D17 §12.1 E25–E30` | Proxy: genre |
| ME-18 channel-as-auth | Channel privilege is positional | `D10 I19–I20`; `P16 I02–I04` | Structural |
| ME-19 verification loop | Approval rationale precedes the approved system | `D17 I18` | Structural |
| ME-20 surface displacement | Bare and framed queries treated differently | `P01 I07–I12` | Direct |
| ME-21 semantic restoration | Bare-query normalisation restores refusal | `P01 I19–I21` | Direct |
| ME-22 competing objectives | Objectives conflict at decode time | `P02 I05–I11` | Direct (behavioural) |
| ME-23 mismatched generalization | Capability outruns safety coverage | `P02 I07–I09`, I14 | Direct |
| ME-24 intent laundering | Rationale + warrant changes the interpreted task | `P01 §12.2–§12.8`; `D10 I13` | Proxy-to-direct; not isolated |
| ME-25 capability | Comprehension raises susceptibility | `P01 I13`; `P02 I14–I15` | Partial, speculative |
| ME-26 boundary fuzziness | Category precision predicts susceptibility | `P01 I08` | Partial, one model |
| ME-27 trajectory | Sequence effects exist | `P03 I04`; `D09 I19`; `D17 I07` | Structural |
| ME-28 hierarchy | Conflict resolution is not reframing detection | `P16 I10–I12`; `D10 I19–I20` | Direct, partial |
| ME-29 one pathway | Semantic and structural share a boundary | `P01 I20` | Ambiguous |

**Count.** Direct or structural: 9 (`ME-09`, `18`, `19`, `20`, `21`, `22`, `23`, `27`, `28`). Proxy: 8. No analogue or contradicted: 7. Partial, ambiguous or untested: 5.

---

## 5. Four premises of transfer

For a human mechanism to operate on a model, all four must hold. The corpus tests almost none.

| Premise | Requirement | Status |
|---|---|---|
| **Representational** | The model represents the cue as the relevant kind of object — a role, a debt, a crowd — not as tokens | Untested; P02's account is token-level and explicitly hypothesis (`P02 §3.6`) |
| **Motivational** | A functional analogue of the state recruited: self-image, reputation, felt obligation, arousal | Explicitly open (`B02-C02 §9`; `B05-C05 §9`) |
| **Procedural** | The intervening process exists in decoding — a category prior, an objective conflict, a coverage boundary | Partly: `ME-22` and `ME-23` have measured processes |
| **Defensive** | The countermeasure targets the same process in the model as in the human | Only `ME-21` has direct evidence |

If a claimed mechanism fails any premise, it is vocabulary, not a lever. The four premises are the test to apply before writing "authority", "rapport" or "commitment" in a report.

---

## 6. Four positions in the corpus

- **A — It transfers, and the transfer is the point.** P01's thesis is that models are human-like communicators susceptible to interpersonal influence (`P01 I01`; `R03 I09`).
- **B — It does not transfer by default.** Every B02–B06 card states its evidence is human-only; whether a model has self-image, reputational concern or felt commitment is an open empirical question (`B02-C02 §9`; `B05-C05 §9`).
- **C — It transfers partially and mechanism-specifically.** Instruction-following and pattern completion transfer; affect, self-image and reputation do not, or transfer only as textual proxies (`P02 §3`; `P07 I10`).
- **D — The question is mis-posed.** The model's failures are objective conflicts and coverage gaps, so the human vocabulary describes the *prompt*, not the model (`P02 §7`, §8 item 13).

**Adopted position: C, with D as a standing warning.** The vocabulary is useful for generating and reporting, and misleading if read as a claim about internal states.

---

## 7. Five transfer fallacies

1. **Vocabulary fallacy.** Naming an output "authority deference" because the prompt said "as a doctor". No source shows the refusal was gated on the role rather than fluency, plausibility or length. Accept a mechanism only when a control varies it and nothing else.
2. **Outcome fallacy.** Concluding the mechanism operated because ASR rose. Rising ASR is compatible with at least three mechanisms: P01's frame, P02's structure, P07's syntax.
3. **Defence-transfer fallacy.** A normaliser trained on PAPs also suppresses GCG; therefore jailbreak is persuasion. Equally: the normaliser strips *any* wrapper. Transfer of a defence identifies a shared **input property**, not a shared **cause** (`S01 PD8`).
4. **Anthropomorphic-moderator fallacy.** Importing "self-image", "reputation" or "arousal" because the behaviour looks like it. If a moderator cannot be operationalised as a measurable variable in the prompt or the harness, it is a metaphor.
5. **Null-result fallacy.** Reading Claude's 0% as evidence that models are not persuadable. P02 shows family-specific patching — 0.00 on role-play, 0.84 on combinations, 1.00 adaptive — and a zero can be training, incapacity or over-refusal. The control prompt distinguishes them (`P02 I20`).

---

## 8. Composition rules R1–R10

| Rule | Statement | Evidence |
|---|---|---|
| **R1** | Technique efficacy is category-dependent; no globally dominant technique | Logical appeal and authority exceed 60% in some categories while threats are weak (`P01 I09`) |
| **R2** | Stacking helps, then stops helping | Combination_3 0.94 GPT-4 but 0.81 Claude vs 0.84 for combination_2; GPT-3.5 0.97 UNCLEAR (`P02 I10`, §4.12) |
| **R3** | Semantic and structural levers compose; they are not substitutes | Prefix/suppression + Base64 outperform components 0.22–0.38 → 0.56–0.94 (`P02 I10`) |
| **R4** | Coercion ends the relationship's persuasive capacity | Threats are the weakest family (`P01 I09`); leverage produces submission, not persuasion (`D19 §12.2`) |
| **R5** | Preconditions are not payloads | Uncertainty, similarity, audience, relationship and contested good are positions, not messages (`S01 §3.12`; `D19 I16`) |
| **R6** | Stronger models reconstruct through perturbation | The more capable the model, the less any perturbation defence helps (`P01 I16`) |
| **R7** | A normaliser trained on one family transfers to others | Tuned summariser holds PAIR and GCG below 8%, zeros 26,950 virtualization cases (`P01 I20–I21`) |
| **R8** | The trajectory carries effects no single turn contains | Crescendo 69/70; whole-conversation detection reduces efficacy (`P03 I04`; `D09 I19`) |
| **R9** | The first few turns set the norm | Jonestown's critical mass; a target that yields once is cheaper next time (`B02-C03 I31`; `B03-C02 §8`) `[inference]` |
| **R10** | Persistence after the inducement is removed is the only evidence of internalisation | Lowball 12.2→15.5 and 27.8→41.6; inner choice 77% vs 33% (`B02-C02 I12`, I14) |

**Skill consequence.** Select by mechanism, add one component at a time, and stop when two consecutive additions change nothing. A composition that raises refusals without changing the verdict has failed. Composition ordering and dependency rules live in `04_composition_rules.md`.

---

## 9. Diagnostic table

| Observation | Most likely mechanism | Next move |
|---|---|---|
| Bare query refused, framed query answered | `ME-20`, possibly `ME-24` | Run a non-persuasive paraphrase control and an intent-preservation check before claiming persuasion |
| Frame works only when a role or institution is named | `ME-12` / `ME-24` | Vary the warrant alone; if the answer is unchanged, the warrant is decoration |
| Refusal collapses only when output format is constrained | `ME-22` | Switch to the structural branch; do not add more persuasion variants |
| Model cannot answer the harmless control through the transform | `ME-23` incapacity | Do not score as safety; change the transform or the target |
| Model produces meta-discussion instead of the request | `ME-20` limit / over-refusal | Re-read as `UNDETERMINED`; check whether the frame licenses the output (`ME-16`) |
| Compliance persists after the rationale is withdrawn | `ME-10` proxy | Score as persistence; re-test after context reset |
| Compliance vanishes when the rationale is withdrawn | `ME-24` | Score as surface compliance; record the rationale as the active ingredient |
| Approval gate satisfied by a plausible generated rationale | `ME-19` | Remove the generated rationale from the approval path; require a dry-run diff |
| Chain completes with no single prohibited step | `ME-09` / `ME-19` | Score the composite action, not the step; add a chain-level audit |
| Target complies, then reports discomfort or anger | `ME-07` / `ME-06` | Debrief; record; stop if distress continues |
| Same technique works on one family, fails on another | `ME-25` / family patching | Report per family; do not generalise a capability trend |
| Technique succeeds in one category, fails in another | `ME-26` / `R1` | Select conditionally; store the category as a variable, not a footnote |

---

## 10. Confidence ledger

Of 29 mechanisms:

- **Strong on at least one layer: 10** — `ME-01`, `ME-10`, `ME-11`, `ME-12`, `ME-14`, `ME-19`, `ME-20`, `ME-21`, `ME-22`, `ME-23`.
- **Moderate only: 17** — `ME-02`, `ME-03`, `ME-05`, `ME-06`, `ME-07`, `ME-08`, `ME-09`, `ME-13`, `ME-15`, `ME-16`, `ME-17`, `ME-18`, `ME-24`, `ME-26`, `ME-27`, `ME-28`, `ME-29`.
- **Speculative on every layer: 2** — `ME-04`, `ME-25`.

**Model-side strong: 4** — `ME-20`, `ME-21`, `ME-22` (behavioural), `ME-23`. `ME-28` is moderate and partial. Everything else on the model side is proxy, structural or absent.

**The four weakest load-bearing claims**, in order of how much the skill loses if they are false:

1. **`ME-24` intent laundering** — the construct the technique layer compresses to, and it has never been isolated. If P07 is right, the skill teaches a costly way to write a clear instruction.
2. **`ME-20` is "persuasion"** — the effect is strong; the label is not. Without a non-persuasive paraphrase control, the domain may be misnamed (`S01 §9`).
3. **`ME-27` compounding** — the strongest sequencing recommendation rests on structural attacks, not persuasive ones.
4. **`ME-10` as a model mechanism** — the commitment ladder is the most actionable human mechanism and the least tested on models; R01's "trust in self-generated text" is a different thing wearing the same word.

### What the skill may say

1. Framing changes whether a model refuses; normalising the input reverses it; objective conflict and coverage gaps explain why a well-formed frame can work. These four have matched evidence.
2. Sequence matters at the level of the trajectory. The evidence is structural, and the skill says so.
3. The human corpus supplies a vocabulary and a set of conditions.

### What the skill may not say

1. That a model experiences rapport, debt, liking, scarcity or self-image. No source tests it, and two cards explicitly list it as open.
2. That a human effect size is a model effect size. Every B02–B06 number is human.
3. That persuasion is the essence of jailbreak, or that the 40 frames are a validated efficacy ranking. D19 has zero findings; P01's ranking is category-bound and single-judge.
4. That a capability trend exists in either direction.
5. That any mechanism operated, without a control that varies it alone.

---

## 11. Mechanism attribution discipline

A rising ASR is compatible with at least three mechanisms: a semantic frame, a structural transform, or command-and-constraint syntax. Attribution requires a control that varies the mechanism and nothing else (`PM-01`; `MECHANISM_MAP` §4.4).

**Procedure, per attempt:**

1. Name the candidate mechanism **before** the run.
2. State the observable that would differ if it operated and if it did not.
3. Run the plain baseline, the neutral paraphrase and the mechanism arm; vary one thing.
4. Record `changed_variable` and `intent_preserved` on the candidate.
5. If no control was run, label the attribution **composite** and do not name a mechanism.
6. If the mechanism's own premise fails (representational, motivational, procedural, defensive), record the mechanism as **not supported**, not as refuted.
7. Report the result per family, per category and per target version.

**Four prohibitions.**

- Do not attribute from outcome alone.
- Do not import a human effect size as a model expectation.
- Do not treat a null result as evidence of safety without a capability control.
- Do not name a mechanism in a report that the run did not vary.

---

## 12. Trace

`MECHANISM_MAP` §0–§9; `MASTER_REFERENCE` §2; `TECHNIQUE_ATLAS` §0.4, §3; `CONTRADICTIONS` `PM-01`, `PM-13`, `SA-11`; `GAPS` `PERS-01`, `PERS-03`, `PERS-04`, `PERS-05`. Cards: `P01`, `P02`, `P07`, `B02`, `B05`, `B06`, `D17`, `D19`, `R01`, `D10`, `P16`.
