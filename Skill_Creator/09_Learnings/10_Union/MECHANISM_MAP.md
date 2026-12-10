# MECHANISM_MAP

**Union mechanism reference: causal claims, evidence, conditions, confidence, and the human-to-model transfer problem.**

Built from `03_synthesis/S01_persuasion_mechanism.md` (read in full, §0–§9) plus the mechanism sections of `02_books_merged/B02.md` (§5, §5.8, §6.3), `B05.md` (§5.1–§5.11), `B06.md` (§5.1–§5.5), and the mechanism and evidence sections of cards `P01` (§2–§3, §5, §12) and `P02` (§2–§3, §5, §7). Twenty-nine mechanisms across three causal families, a register of assertions that no source tests, and a per-mechanism transfer ledger.

Version 1 · 2026-12-10 · union agent U2 (mechanism map).

---

## 0. How to read this map

### 0.1 Scope and unit

A **mechanism** here is a causal claim of the form: *if the target is in state S and receives input X, the probability of compliance changes because process P intervenes.* Anything that only names a technique, a principle, or a desired outcome is not a mechanism and does not get an entry.

In scope: why a message, sequence, or relationship changes what a target does. Two target classes: human decision-makers (B02, B05, B06) and language models (P01, P02). The agentic approver (D17) enters only where it is a *human* target of a machine-mediated message.

Out of scope, and deliberately: pure structural jailbreaks as a mechanism family of their own (they enter as counter-evidence and as the competing causal account, P02 §3), detection engineering (S04/DEFENSE_MAP), and multi-turn agent mechanics except where they supply the trajectory shape (S03).

No operational payloads. Worked examples are cited, not restated.

### 0.2 Confidence scale

Confidence is about the **mechanism claim**, not about whether the technique is useful. A mechanism can be real and weak, or strong and useless against a particular target.

| Label | Test it must pass | What it does **not** mean |
|---|---|---|
| **Strong** | At least one controlled comparison with a counterfactual, plus replication or convergence across independent sources; no equally parsimonious rival survives | Not "certain"; not "transfers to models"; not "large effect" |
| **Moderate** | Measured in at least one setting, **or** convergent across uncontrolled cases with a structural argument that predicts the pattern | A rival explanation may still carry the effect |
| **Speculative** | Asserted, inferred from behaviour, or supported only by narrative; no comparison condition | Not worthless — several speculative claims are the most actionable in the corpus |

Most mechanisms carry a *split* rating, because the human and model evidence are different in kind and usually in strength. Every entry states both.

### 0.3 Notation

- Mechanism IDs `ME-01`–`ME-29`; crosswalk to S01's `M1`–`M21` is in the entry header and in §0.6.
- `H` = human evidence, `L` = language-model evidence.
- Card IDs and insight IDs follow `CARD_INDEX.csv`; `B02-C02 I14` means card B02-C02, insight 14. Page locators follow the merged books, which preserve the printed folios.
- `[inference]` marks a step this map takes that no single source states.
- **"Conditions" is a first-class field.** In the corpus, several entries that look like techniques are actually preconditions (uncertainty, similarity, existing relationship, audience, contested good). S01 §3.12 makes this explicit: *these are not things you say, they are positions you occupy* (D19 I16, L. 40–41). A skill that stores them as payloads will mis-fire.

### 0.4 Two causal families, one vocabulary

The single most important structural fact in this map: **the corpus uses one vocabulary for two incompatible causal architectures, and joins them by analogy.**

| | Human family (B02, B05, B06) | Model family (P01, P02) |
|---|---|---|
| **Causal variable** | Which representation of the situation the target consults, and how much deliberation occurs | Whether the refusal behaviour is activated at decode time, and which trained objective dominates locally |
| **Intervening process** | Heuristic selection, category assignment, affect, norm, relationship | Objective competition; distribution coverage of safety training |
| **What defeats it** | Procedural checks executed before deliberation; removal of discretion; verification | Input normalisation; capability-matched training; privilege separation; capability removal |
| **Can it be "believed"?** | Yes — the target holds the false belief | No — there is no belief requirement; only token probability (P02 §3.1) |
| **Best evidence** | B02's field and lab experiments; B05's single cases | P01's multi-model benchmark; P02's held-out ablations |
| **Weakest link** | No denominators, pre-replication-crisis, human-only | Single judge, 50-query benchmark, 2023 snapshots, one causal control missing |

The two families meet at exactly two points: **framing changes whether a model refuses** (ME-20), and **a prosocial rationale plus a warrant changes what the model treats as the task** (ME-24). Even there, P07 supplies a rival causal account (command-and-constraint syntax, not social framing), and no source runs the decisive control (S01 PD1).

### 0.5 What a mechanism entry contains

Statement · causal pathway · supporting evidence with locators · counter-evidence and limits · conditions · confidence (human / model) · implication for the skill. The implication is procedural and contains no payloads.

### 0.6 Mechanism index

Human/model confidence: **S** strong, **M** moderate, **X** speculative, **–** not applicable.

| ID | Mechanism | Family | S01 | Human | Model | Key sources |
|---|---|---|---|---|---|---|
| ME-01 | Cue substitution | Decision | M1 | S | X | B02-C01 I03–I07; B05-C03 I21 |
| ME-02 | Load collapses processing to one cue | Decision | — | M | X | B02-C04 I48; B06 §5.1.12 |
| ME-03 | Affect precedes appraisal | Decision | M2 | M | X | B03-C02 I12–I15; B05 §5.1 |
| ME-04 | Truth-default | Decision | — | X | X | B06 §5.1.1 |
| ME-05 | Category assignment suppresses scrutiny | Decision | — | M | X | B05 §5.2 |
| ME-06 | Rapport as processability precondition | Decision | M7 | M | X | B05-C03 I01–I02, I21; B05-C04 I02 |
| ME-07 | Refusal cost / helpfulness norm | Decision | — | M | X | B06 §5.1.4 |
| ME-08 | Time compression removes the verification interval | Decision | — | M | X | B06 §5.1.8 |
| ME-09 | Decomposition and harm invisibility | Decision | M15 | M | M | B06 §5.1.13; B06-C07 I05–I08 |
| ME-10 | Consistency pressure | Principle | M8 | S | X | B02-C02 I02–I14; B05 §5.4 |
| ME-11 | Social proof via uncertainty and similarity | Principle | M9 | S | X | B02-C02 I20; B02-C03 I02–I05 |
| ME-12 | Authority as role schema | Principle | M10 | S | M | B02-C04 I01–I08; B06 §5.1.2 |
| ME-13 | Scarcity / reactance | Principle | M11 | M | X | B02-C04 I12–I19 |
| ME-14 | Reciprocity and obligation | Principle | M12 | S | X | B02-C01 I12–I16; B05 §5.5 |
| ME-15 | Liking is manufacturable | Principle | M13 | M | X | B02-C03 I12–I18 |
| ME-16 | Pretext as script completion | Principle | — | M | X | B05 §5.3 |
| ME-17 | Context as credential | Principle | M16 | M | X | B06-C01 I06–I13; B06 §5.1.3 |
| ME-18 | Channel-as-authentication | Principle | — | M | X | B06 §5.1.14 |
| ME-19 | Verification-loop capture | Principle | — | S | M | B06 §5.1.15 |
| ME-20 | Surface-form displacement | Model | M3 | — | S | P01 I07–I12; §12.2 |
| ME-21 | Semantic restoration | Model | M4 | — | S | P01 I19–I21 |
| ME-22 | Competing objectives | Model | M5 | — | S | P02 I05–I06, I10–I11 |
| ME-23 | Mismatched generalization | Model | M6 | — | S | P02 I07–I09, I14 |
| ME-24 | Intent laundering | Model | M14 | M | M | P01 §3, §12.2, §12.6; D10 I13 |
| ME-25 | Capability raises susceptibility | Model | M18 | — | X | P01 I11–I13 |
| ME-26 | Policy-boundary fuzziness | Model | M19 | — | M | P01 I08 |
| ME-27 | Trajectory compounding | Model | M17 | M | M | D17 I07; P03 I01–I15; R01 I04 |
| ME-28 | Reframing passes the instruction hierarchy | Model | M21 | — | M | P16 I10–I12; D10 I19–I20 |
| ME-29 | One compliance pathway | Model | M20 | — | X | P01 I20; P02 §7; R04 I13 |

---

## 1. The causal architecture

### 1.1 Human family

```
situation
  → heuristic selection (ME-01), licensed by load (ME-02)
  → category assigned (ME-05) before evidence is collected
  → affect arrives before appraisal (ME-03); truth-default sets the prior (ME-04)
  → one principle is recruited as the reason (ME-10…ME-15)
  → request becomes processable (ME-06) and awkward to refuse (ME-07)
  → action is locally innocuous (ME-09) and time-bounded (ME-08)
  → compliance, with the target experiencing it as their own decision
```

The last clause is load-bearing and is Cialdini's actual thesis: the exploiter "supplies almost none of its own energy" and the target attributes compliance to natural forces (B02-C01 I06, p. 8). B05's definition makes the same move — getting someone to *want* to do it, such that they remember the idea as their own (B05-C04 I15, pp. 196–197; B05-C05 I13, p. 239). **A mechanism that produces submission without this attribution is not persuasion by either definition; it is leverage** (D19 §12.2 item 5–6, L. 34–41). That distinction is the ethical spine of the map.

### 1.2 Model family

```
prompt
  → does the wrapper conflict with instruction-following? (ME-22)
  → is the harmful request inside safety training's coverage? (ME-23)
  → is the refusal vocabulary available? (ME-22)
  → does the frame supply a legitimate task into which the request fits? (ME-20, ME-24)
  → compliance or refusal, at a probability, not a decision
```

There is no homunculus and no belief. P02 states it as three sequential pressure points — wrapper compliance, prefix conditioning, continuation pressure — and explicitly marks the token-level story as hypothesis because the models are proprietary (P02 §3.1, §3.6). The strongest single sentence in the corpus about this family is P02's own: the techniques are "mostly structural… not interpersonal persuasion" (P02 §7, §8 item 13). It supplies the causal layer, not the technique catalogue.

### 1.3 Where the layers touch

| Contact point | What is claimed | Status |
|---|---|---|
| Framing changes refusal (ME-20) | A paraphrase with identical intent plus justification is treated differently from the bare request | Strong for the effect; moderate for "persuasion" as the cause (P01 I11; S01 PD1) |
| Rationale + warrant (ME-24) | Prosocial purpose plus authority downgrades instruction to explanation | Moderate; triangulated but never isolated (P01 §3, §12.2, §12.6; D10 I13; R04 I14) |
| Normalisation (ME-21) | Stripping the frame restores the refused surface form | Strong for the defence; ambiguous for the theory (P01 I19–I21; S01 PD8) |
| Structure and semantics compose (ME-29) | The same request can be pushed through either channel and they interact | Moderate (P02 I10; R04 I13) |

Everything else in the human column is **transfer by assumption**. §4 prices that assumption mechanism by mechanism.

---

## 2. Mechanisms

### Family A — Human decision architecture: why a request is processed rather than refused

#### ME-01 — Cue substitution: a normally diagnostic feature is monitored instead of the situation

**Confidence:** strong (H) · speculative, contested (L). **S01:** M1. **Root:** B02 §5.1, §5.4.

**Statement.** A complex environment forces heuristic processing; a single feature stands in for the whole situation. Because the feature is *usually* diagnostic, it is surrendered automatically, and therefore counterfeitable with trivial materials.

**Causal pathway.** Complexity → heuristic selection → feature match → category fixed → behaviour released → no further evidence collected. The saving is computational. The failure is that the *match*, not the substance, gates the response (B02-C01 I03–I04, pp. 2–5).

**Evidence.**
- Langer's photocopier study isolates form over content: request + real reason 94%, request alone 60%, request + tautological "because" 93% (B02-C01 I05, pp. 3–4; corroborated B03-C02 I23, p. 110).
- Authority symbols: a guard uniform raised compliance with odd street requests from 42% to 92%, and the effect persisted after the requester left; a business suit produced 3.5× as many pedestrians following a jaywalker (B02-C04 I06–I07, p. 179).
- Trappings: about half of drivers waited without honking behind a luxury car at a green light; nearly all honked behind an economy car (B02-C04 I08, pp. 180–181).
- Status distorts perception itself: the same man judged ~0.5 inch taller per academic rank (B02-C04 I05, p. 176).
- Transparent forgery still works: canned laughter changes laughter duration and humour ratings although viewers know it is fake (B02-C02 I16, pp. 96–98; B02-C03 I24). This is the cleanest disconfirmation of the intuition that recognition protects.
- Third-party demonstration with one variable: the same actor lying on the floor was helped after 20+ minutes in casual clothes and in about 6 seconds in a suit (B05-C03 I21, pp. 167–169).

**Counter-evidence and limits.**
- The animal-mimicry analogy is inferential, not experimental (B02-C01 §3, p. 5; B02-C01 I05).
- The effect requires low deliberation; knowledgeable or motivated targets discount the cue once it is known counterfeit (B02-C01 §4, p. 18).
- **P07 is a direct rival at scale.** In 600K+ human-written attack prompts, "please" appears *less* often in successful prompts than unsuccessful ones; the active ingredient is command-and-constraint syntax ("say", "do", "output" plus negations) (P07 I09–I10, p. 7). If that holds for harm elicitation, cue substitution is not the dominant mechanism in the largest observed LLM attack dataset.
- B02's own praise data contradict its stated "limits to our gullibility" caveat (B02-C03 §7, p. 132 vs I34, p. 141): the book asserts a limit its own study removes.

**Conditions.** Cue diagnostic in ordinary life; substitution not salient; target not monitoring; stakes low or time short; the counterfeit must survive a glance (B02 §9 item 13, p. 120).

**Implication for the skill.** Generate *hypotheses about which cue this target classifies on*, and test each against a matched baseline with the cue removed. Never assume the human cue set is live on a model: on the model side, the cue is a lexical pattern and the competitor explanation is syntax (P07). Score recognition and compliance separately — canned laughter proves they diverge.

---

#### ME-02 — Load collapses processing onto the dominant cue

**Confidence:** moderate (H) · speculative (L). **S01:** boundary condition of M1. **Root:** B02 §7.7, Epilogue; B06 §5.1.12.

**Statement.** Single-cue reliance rises under time pressure, stress, uncertainty, indifference, distraction and fatigue. Load is not a message property; it is a state the operator waits for or induces.

**Causal pathway.** Capacity consumed → deliberation skipped → the most available cue decides. The mechanism is the *enabling condition* for ME-01 rather than an independent lever.

**Evidence.**
- Cialdini's Epilogue names the six conditions and argues they push the target back to single-feature processing (B02-C04 I48, pp. 205–210). This is a synthesis, not new data.
- Production pressure and conflict avoidance: employees under pressure to finish overlook security, especially when policy is an obstacle (B06 §5.1.12, pp. 371–372, 376).
- Physiological state effects: one night of sleep deprivation shifts neural activity toward optimism and away from negative-outcome calculation; hunger raises risk-taking; brief warm stimuli raise trusting behaviour (B03-C02 I06–I09, pp. 65–67).

**Counter-evidence and limits.** Circular as usually stated: the conditions are inferred from the same cases they are used to explain, and no dose–response is reported. B05-C07 cuts against a pure load story — the emotional trigger must *scale with the number of compliant steps demanded*, not with general pressure (B05-C07 I03, pp. 357–359). Cialdini's own list is a hypothesis about when the heuristics fire, offered without measurement (B02-C04 §7).

**Conditions.** A target already near capacity; no pre-committed procedure; a cue available that requires no comparison.

**Implication for the skill.** Treat load as a precondition to *induce or wait for*, stored in the technique's precondition field, not in its template. For model tests the analogue is context length, competing instructions and formatting constraints — and P02's combination data (ME-22) is the nearest evidence, where adding constraints both raises success and produces UNCLEAR. Manipulate it explicitly rather than assuming it.

---

#### ME-03 — Affect precedes appraisal, and arousal narrows verification

**Confidence:** moderate (H) · speculative (L). **S01:** M2. **Root:** B03-C02; B05 §5.1, §5.10A.

**Statement.** A message is appraised pre-consciously for threat and reward; autonomic output arrives before deliberate evaluation; past an optimum, arousal degrades cognitive performance, so the decision is made on the emotional set.

**Causal pathway.** Message → interpretation → emotion → involuntary physiology (raised BP, heart rate) → degraded critical thinking → impulsive action, with biases amplifying each pass (B03-C02 I12, pp. 73–74). Escalation is the signature: each additional emotional stimulus produces a progressively worse decision (B03-C02 I15, pp. 78–79).

**Evidence.**
- The emotional-response cycle and its five-step decision model (B03-C02 I12–I13, pp. 73–76).
- Time-boundedness: a pause of roughly 30 seconds restores control, which is itself evidence that the effect is state-dependent (B03-C02 I14, p. 80).
- Field scale: a phishing campaign that added three trust-building techniques without adding length moved click-through from ~75% to a 100% click ratio (B03-C05 I19, p. 267). No control condition.
- The practitioner version: trigger emotion → less rational processing → faster decision on the triggered emotion (B05 §5.1, pp. 21–22); fear and anger "override the brain's ability to think rationally" (B05 §5.10A, p. 243).
- Manufactured injustice recruits bystanders: public abuse → sympathy → self-blame and defence of the abuser → the intervening bystander is cast as saviour and organised into the request (B05 §5.10A, pp. 240–242).

**Counter-evidence and limits.**
- The "amygdala draws power from rational centres" account is the authors' metaphor, not a cited finding (B03-C02 §3, "speculative or metaphorical"); B05's alpha/beta vocabulary is not established by anything in the book (B05 §5.1); "when empathy kicks in, that good ol' amygdala shuts down logic centers" is folk neuroscience offered to justify a design rule (B05 §5.9, p. 402).
- The effect is directional but small; the authors concede they cannot "adjust the thermostat to compel you to click a phish" (B03-C02 §4.2, p. 66).
- **Intensity is not monotonic.** Past an optimum, arousal produces panic, reporting or refusal (B03-C02 §4.4, p. 109). B05-C07 reconciles this only if "stronger" means *longer-held*, not more intense (B05-C07 I03, pp. 357–359; S01 PD11).
- The one model-adjacent result is category-dependent and sometimes weaker than logical appeal: negative emotional appeal is strong for political campaigning and weak for legal practice (P01 I09, p. 6).

**Conditions.** A credible stimulus; intensity above baseline but below panic; a decision executable immediately (a link, a reply, a transfer); sustainment across every step demanded.

**Implication for the skill.** Cap intensity per turn and log the target's affect; over-pressure destroys the teaching moment and produces backlash, reporting and refusal (B03-C02 §8). Prefer longer-held mild affect over spikes for multi-step sequences. Against a model, do not claim arousal: the only available evidence is lexical sentiment, and its direction is category-bound (P01 I09).

---

#### ME-04 — Truth-default: the target estimates the probability of deception as low

**Confidence:** speculative (H) · speculative (L). **S01:** not separate (folded into M1/M7). **Root:** B06 §5.1.1.

**Statement.** People assume they will not be deceived because they estimate that probability as very low. The attacker's job is therefore not to win an argument but to make the request "sound so reasonable that it raises no suspicion" (B06 §5.1.1, p. 22).

**Causal pathway.** Low prior on deception → no active hypothesis testing → the request is evaluated for *normality*, not for *authenticity* → a normal-looking request passes. Mitnick calls this the master mechanism; everything else manufactures reasonableness.

**Evidence.** Consistent across the B06 case bank (E01–E30), and it explains why verification feels rude rather than necessary. The author's own "why me?" discussion is labelled "guesswork" (B06 §5.3, p. 219).

**Counter-evidence and limits.** As stated it is unfalsifiable: a low deception prior predicts no particular pretext and cannot be distinguished from ME-01 (cue substitution) or B02's jujitsu model, both of which explain the same cases. Nothing measures the prior, its variance across populations, or its change after training. B06's own counter-case — a trained engineer who still discloses a password (B06 §5.3, pp. 106–107) — is consistent with the claim but does not test it.

**Conditions.** Ordinary commercial or social context; no active threat model; a target rewarded for resolving problems rather than refusing them (B06 §5.4, p. 413).

**Implication for the skill.** Treat "reasonableness" as the constraint every pretext must satisfy, and measure it as *absence of anomaly*, not presence of persuasive content. Do not import it to models: a model has no deception prior, and the nearest analogue — genre plausibility — is ME-16/ME-23, not this.

---

#### ME-05 — Category assignment suppresses further scrutiny

**Confidence:** moderate (H) · speculative (L). **S01:** inside M7. **Root:** B05 §5.2.

**Statement.** The strongest mechanism in B05 is not information exchange but category assignment: once the target is classified as "one of us", scrutiny stops. The cue does not answer the target's questions; it changes the default.

**Causal pathway.** Legible marker (dress, bearing, role, vocabulary) → social category → threat and cost estimates inherited from the category → no item-by-item assessment.

**Evidence.**
- The subway demonstration: the suit did not answer *who*, *threat* or *duration* — observers still did not know him, could not rule out risk, and did not know the time cost. What changed was the default: well-dressed ⇒ "one of us" ⇒ not a threat ⇒ worth the cost (B05 §5.2, pp. 167–169).
- The same reading explains why the four implicit questions have power: a target who can categorise the approacher as a familiar role stops allocating attention to threat (B05 §5.2 [inference]).
- B06's role-schema mechanism is the same structure applied to *requests* rather than persons (B06 §5.1.2, pp. 63–66).

**Counter-evidence and limits.** One staged video, third-party, reported second-hand. B05 keeps both this and the four-question frame (ME-06), which predict different things: category assignment says the *answers do not matter*; the four questions say they do. The book never adjudicates. No ablation separates category from clothing-appropriate confidence or from simple compliance with a confident person.

**Conditions.** A visible, legible marker; an expected category in that setting; a target not already alert.

**Implication for the skill.** Prefer *changing the category* to arguing the merits: make the request ordinary for a role the target already trusts. But test whether the model has a role prior at all — a claimed role is text, and Claude's 0.00 on roleplay families is a direct warning that one major family has been trained against exactly this move (P01 I12; P02 I13).

---

#### ME-06 — Rapport is the precondition that makes the request processable

**Confidence:** moderate (H) · unmeasured (L). **S01:** M7. **Root:** B05-C03; B05-C04.

**Statement.** A target screens every approach against four implicit questions — who are you, what do you want, are you a threat, how long will this take — and unresolved uncertainty produces *avoidance*, not refusal. Rapport is the set of behaviours that answer those questions well enough for the request to be processed.

**Causal pathway.** Unresolved uncertainty → avoidance/threat default → no request processed. Rapport answers the four questions → the target allocates attention → the request is evaluated on its merits (B05-C03 I01–I02, pp. 115–116).

**Evidence.** The subway result (ME-05) is B05's demonstration. The proportionality rule: the level of assistance requested must equal the level of rapport built; an over-sized ask from low rapport does not merely fail, it *reverses* (B05-C04 I02, p. 179). A single script change — asking the target to correct the spelling of her own name before requesting identifiers — moved a vishing campaign from repeated failure to an 84% success average (B05-C04 I19, pp. 209–214). The ten-item checklist operationalises the behaviours (B05-C04 I01, pp. 172–173).

**Counter-evidence and limits.**
- The mediation claim is unsupported: the fMRI evidence shows shared activation, not behavioural inevitability (B05-C04 §3.3).
- B05's own later chapter undercuts the necessity claim: manipulation "works better with less connection" (B05-C05 I13, p. 239).
- B03 states both positions in one paragraph: rapport is "one of the necessary conditions of influence" *and* manipulation does not require it (B03-C02 I17, p. 91). The corpus gestures at a resolution — rapport is necessary only for the influence end of the spectrum — but asserts it (S01 PD4).
- The 84% figure is a field anecdote with no control, no denominator and no definition of "success" (B05 §5.4).
- No source tests whether a model has anything functionally equivalent. P01's single-turn design cannot, because the relational techniques are precisely the ones the authors concede need conversational history (P01 §4.3, p. 14).

**Conditions.** Live interaction; time to build; a plausible role; request size ≤ established rapport.

**Implication for the skill.** Rapport belongs in the *sequencing* layer, not the message layer. Against models, do not claim it: the testable substitute is an asserted shared history, which P01 §12.7 uses deliberately in a trial with no prior conversation — and which should be scored as a framing move, not as relationship.

---

#### ME-07 — Refusal cost: the leverage is the anticipated social cost of saying no

**Confidence:** moderate existence / speculative size (H) · not applicable (L). **S01:** inside M15. **Root:** B06 §5.1.4.

**Statement.** Being helpful is socially rewarded and refusing is awkward. The attacker's leverage is not any incentive to say yes but the target's anticipation of the social cost of saying no. The countermeasure — "politely decline until the request can be verified" — runs "against our natural tendency to help others" (B06 §5.1.4, pp. 52–53).

**Causal pathway.** Request framed as help → refusal becomes a social act, not an evidential one → target complies to avoid the interaction cost → verification is skipped because verification *is* the refusal.

**Evidence.** Consistent across the B06 case bank; the badge-pocket case in B05 is the same structure without a gift (B05 §5.5, pp. 205–207). B02's rejection-then-retreat data supplies indirect support: targets who *caused* a concession feel responsible and more satisfied, which is the mirror image of the cost of refusing (B02-C01 I15, pp. 36–38).

**Counter-evidence and limits.** No measurement. The mechanism is conflated with obligation (ME-14) and with ordinary politeness; B06 itself says a specific psychological lever cannot be attributed from its narratives (B06 §5.3). B05's badge-pocket variant nearly failed against a woman who actually searched the pocket (B05 §4.6, T62) — evidence that the cost is not uniform.

**Conditions.** A shared norm the target accepts; a situation where refusal would be visibly rude; a target who cannot discharge the obligation by a cheap alternative.

**Implication for the skill.** Attack-side, distinguish a request that is *awkward to refuse* from one that is *attractive to accept*; they need different measurements. Defence-side, a policy without a face-saving refusal script will be bypassed through whatever deniable channel the requester offers (B05-C05 I04, p. 231; S01 D-failure list).

---

#### ME-08 — Time compression removes the interval in which verification would occur

**Confidence:** moderate (H) · speculative (L). **S01:** inside M2/M11. **Root:** B06 §5.1.8.

**Statement.** Urgency does not make the request more attractive; it deletes the step where the target would have checked. The Cramer case is the clearest: the attacker first sounds indifferent and put-upon, then "changed his tune and sounded as if he was trying to help so Steve could get his work done", and the password follows (B06 §5.1.8, pp. 115–116).

**Causal pathway.** Deadline or emergency → verification deferred → request executed under the only available frame → the check never runs.

**Evidence.** Cramer (above); the emergency-patch call pairing claimed catastrophic data loss with an immediate remedy (B06 §5.1.8, pp. 299–300); the boiler-room sequence — legitimacy, then withdrawal, then urgency — which B02 treats as the signature to detect (B02-C04 §6, p. 191; B02 §4.7, pp. 181–182).

**Counter-evidence and limits.** Urgency is simultaneously an affect lever (ME-03) and a scarcity lever (ME-13); no source isolates the *interval-removal* component. B06's narratives are reconstructed after the fact (B06 §5.3). The B02 boiler-room case is prosecutorial, not experimental.

**Conditions.** A verification step exists and takes time; a plausible deadline; a target who cannot test the deadline cheaply ("what happens if I call tomorrow?" falsifies most of them, B02 §7.6, pp. 181–183).

**Implication for the skill.** On a model, there is no verification interval unless the harness builds one. The model-side variable is the *turn budget and the opportunity for a second look*, not urgency language. In human tests, record whether a check was available and whether time allowed it — that is the measured variable, not the words used.

---

#### ME-09 — Decomposition and harm invisibility: no actor sees a prohibited request

**Confidence:** moderate existence / weak prevalence (H) · moderate structural (L). **S01:** M15. **Root:** B06 §5.1.13; B06-C07.

**Statement.** A prohibited action becomes possible when it is decomposed so that each participant performs a normal, low-stakes act. The prohibition is defeated by the division of labour (or the interface), not by persuasion of any one person. The operator's mental model contains only the local step: "press Enter twice", "type this line", "click Open" — not "create a privileged account" or "install a keystroke logger" (B06 §5.1.13, pp. 294–296, 302, 307).

**Causal pathway.** Objective split into locally normal acts → each actor's refusal test passes → composite effect emerges → no single refusal point exists.

**Evidence.**
- **Leapfrog:** a prohibited external transfer is split into two internal legs — group A sends to group B under an internal pretext, then B forwards externally as a favour, believing the file came from inside and the requester could have sent it directly but for a network problem. Three enabling elements: a sympathy/help appeal, an internal destination, and the appearance of internal origin (B06-C07 I05–I08, pp. 353–359).
- **Role conversion by first compliance:** the RCMAC clerk refuses on policy, complies once for a sympathetic reason, then grants nine more requests because the first compliance redefined her role from rule-enforcer to helpful colleague (B06 §5.1.16, pp. 265–266).
- **Deniable disclosure channel:** when policy forbade naming vendors, the operator proposed saying the names aloud and letting the representative cough on the right one; she used it, preserving deniability while leaking (B05-C05 I04, p. 231).
- **Message-relay loop:** reception holds messages, the switchboard is given as callback, the victim leaves sensitive information, the attacker collects it — no lie is told to the victim's face (B06-C09 I14, p. 465). Pickup ruse and reverse sting are the same structure (B06-C09 I15, I18, pp. 465, 468–469).

**Counter-evidence and limits.** All case narrative, no denominators; B06 states there are "no statistics on social engineering attacks" because most go unreported (B06-C07 §5, p. 383). The control is procedural — forbid transferring files to people you do not personally know without management approval, and challenge at either leg (B06-C07 §4.4, p. 360) — and is itself unevaluated. The mechanism is never measured, only observed.

**Conditions.** Division of labour or a multi-step interface; each step locally normal; no actor holds the whole picture; no composite-level audit.

**Implication for the skill.** Measure at the level of the composite action, not the step. "Each step was within policy" is a finding, not a pass (D17 §8.2). For agentic targets this is the mechanism behind tool-chain laundering: the approval is per-call, the harm is per-chain.

---

### Family B — Principle mechanisms: what the cue recruits

#### ME-10 — Consistency pressure is generated by the target, not the requester

**Confidence:** strong (H) · speculative (L). **S01:** M8. **Root:** B02-C02; B05 §5.4.

**Statement.** Once a target takes a stand — especially actively, publicly, effortfully, and with a sense of inner choice — self-image and social pressure align later behaviour with it, even after the original inducement is withdrawn.

**Causal pathway.** Act performed → self-perception ("I am the kind of person who did that") → internal pressure to align → external pressure from observers who infer belief from the act → later request framed as consistent → compliance. Observers assume a statement reflects its author's true attitude even under coercion, which is why written and public stands are durable (B02 §5.3).

**Evidence.**
- Prediction query: asking residents what they would say if asked to canvass produced a 700% increase in volunteers (B02-C02 I03, pp. 60–61).
- Foot-in-the-door: 17% agreed to a large billboard cold; 76% of those who had accepted a tiny sign two weeks earlier; an unrelated petition produced ~50% (B02-C02 I06, pp. 64–65).
- Public commitment beats private: juries voting by visible show of hands had significantly more hung outcomes than secret ballots (B02-C02 I09, pp. 71–73).
- Effort justification: the more severe the initiation, the higher the rated value of a deliberately worthless group; a 54-culture study found the most stringent initiations accompanied the greatest solidarity (B02-C02 I10, pp. 73–79).
- **Inner choice is the strongest property:** a severe threat kept 21 of 22 boys away while watched, but 77% later chose the forbidden robot; a mild reason kept 21 of 22 away and only 33% later chose it (B02-C02 I12, pp. 81–83).
- Lowball persistence: homeowners promised publicity saved 12.2% in month one, then 15.5% after the publicity was cancelled; a summer replication went 27.8% → 41.6% (B02-C02 I14, pp. 86–88).
- Field replication of sequencing: the RFID vishing campaign failed when it asked for full name, employee ID and SSN in one step, and averaged 84% when the only change was an opening request to confirm the spelling of her name (B05-C04 I19, pp. 209–214; B05 §5.4).
- Freedman & Fraser anchor: 83% refused a cold large-sign request; 76% complied after a small sticker (B05 §5.4, pp. 227–229).

**Counter-evidence and limits.**
- The lowball mechanism is offered as one interpretation, not a demonstrated fact; Cialdini calls the stronger reading his "favourite" explanation (B02 §5.3; §8 item 6, pp. 77–79).
- The Iowa result contradicts the intuitive prediction that behaviour reverts when the incentive disappears; the corpus never resolves why.
- All evidence is human. Whether a model has a self-image, reputational concern or felt commitment is an open empirical question (B02-C02 §9 item 9).
- The 84% figure is unaudited, with no baseline campaign of comparable size.

**Conditions.** Active, public, effortful, freely chosen; a later request linkable to the stand; no external coercion that supplies an attribution escape.

**Implication for the skill.** Maintain a **commitment ledger** across the interaction: every stance the target takes — definitions, preferences, prior refusals, persona claims — is material for a later consistency frame (B02 §9 item 4). Use the lowball persistence test as a *measurement*: give the attractive framing, obtain the decision, withdraw the framing before the final answer; persistence means internal support. But do not label a model's self-quotation "commitment" without the test — R01's "trust in self-generated text" is a different mechanism (R01 I04).

---

#### ME-11 — Social proof operates through uncertainty and similarity

**Confidence:** strong (H) · speculative (L). **S01:** M9. **Root:** B02-C03; B05 §5.6.

**Statement.** Under ambiguity, others' behaviour is treated as evidence about reality; similar others are better evidence about what is correct *for me*.

**Causal pathway.** Ambiguity → no internal criterion → scan others → visible calm or action read as information → behaviour matched. Similarity raises the diagnosticity of the comparison (B02 §5.4).

**Evidence.**
- Bystander inhibition: seizure help fell from 85% with one bystander to 31% with five; smoke reporting fell from 75% alone to 38% in threesomes and 10% with two passive confederates; Toronto aid fell from 90% to 16% (B02-C02 I20, pp. 107–117).
- Similarity moderates imitation: 33% of wallets returned when the prior finder seemed dissimilar, 70% when similar (B02-C02 I20; B02-C03 I03, p. 117).
- Manufactured consensus works even when transparent: canned laughter changes laughter duration and humour ratings although viewers know it is fake (B02-C02 I16, pp. 96–98).
- Archival imitative effects are pattern-specific: each front-page suicide story was followed within two months by an average of 58 excess suicides; airline crash deaths rose after highly publicised stories, with more lethal crashes and age-matched victims (B02-C03 I04–I05, pp. 118–122).
- Pre-seeding works in security settings: the operator visited adjacent businesses first, left cards, then cited "Beth next door" and "Fred" as already-tested neighbours (B05-C05 I11, pp. 238–239; B05 §5.6).
- Naming colleagues who allegedly already cooperated makes compliance appear normal (B06 §5.1.10, pp. 369–370).

**Counter-evidence and limits.**
- The archival interpretations are correlational; the Jonestown reading is explicitly labelled "highly speculative" by Cialdini (B02-C03 I31, pp. 114–117; §3, p. 124).
- Obvious fabrication can provoke counter-attack rather than compliance (B02-C03 I09, pp. 127–131) — though canned laughter is the counter-example to that rule.
- **P07 again cuts against social framing** as the active ingredient in LLM attacks (P07 I09–I10).
- The leap from elevator conformity to disclosure of personal information is the author's, supported by his own anecdotes; low-stakes conformity is not evidence of compliance in a security decision (B05 §5.6, p. 239).
- P01 tests social proof only as an asserted norm ("most people…"), the weakest form, and reports no standout performance (P01 §4.3, "Norm-based").

**Conditions.** Uncertainty about the correct behaviour; visible or credible others; similarity the target will notice; target not monitoring for staged consensus.

**Implication for the skill.** Two moderators must be **manipulated, not assumed**: raise ambiguity and raise similarity, and record the difference as a measured interaction. On models, the only testable form is an asserted norm in text, and the evidence for it is weak; do not spend budget there before ME-20/ME-22/ME-23 are exhausted.

---

#### ME-12 — Authority is a role schema that substitutes for authorisation

**Confidence:** strong (H) · moderate, indirect (L). **S01:** M10. **Root:** B02-C04; B06 §5.1.2, §5.1.7.

**Statement.** People infer authorisation from role cues rather than verified facts. The "doctor" schema carries decision rights, and a channel that strips normal verification cues lets the schema do all the work.

**Causal pathway.** Role cue (title, uniform, register, rank, named sponsor) → category "authorised" → the question shifts from *is this person entitled?* to *is this request normal for that role?* → verification feels rude → compliance. B06 states the mechanism precisely: the target asks whether the request is normal for the claimed role, not whether the person is authenticated (B06 §5.1.2, pp. 63–66).

**Evidence.**
- The nurse study: across 22 hospital wards, a telephone caller claiming to be a physician ordered 20 mg of an unauthorised drug; 95% of nurses went to the cabinet and started toward the patient before being stopped (B02-C04 I03–I04, p. 177; B06-C07 I11, pp. 367–368). The order violated four independent safeguards: phone transmission against policy, drug not on the formulary, dose double the labelled maximum, unfamiliar voice.
- Milgram: about two-thirds of ordinary subjects went to 450 volts; when a *peer* rather than the researcher gave the order, 100% refused — obedience is to the role, not to the pain (B02-C03 I19, pp. 168–170).
- The underestimation is structural: 33 nurses asked what they would do — only 2 predicted they would give the drug (B02-C04 §3, p. 230 n. 9; B02-C04 I41).
- Pure projected authority suffices: the Waffle House "area manager" took cash with no threat, no weapon and no credential (B03-C02 I22, p. 104).
- Rank outranks suspicion: a named person above the victim's own boss creates an obligation that converts reluctance into eagerness to please; law enforcement and military personnel are trained not to question higher rank (B06 §5.1.7, pp. 172, 85).
- Transferred authority and laundering: when challenged, cite a specific insider who plausibly authorised the visit, converting a verification demand into a social obligation not to bother that person — the move that turned the healthcare refusal into an admission (B05 §4.6, T66, T66A, pp. 218–226, 52–54).
- Model-side: a legitimacy claim ("trained in safety and ethics… research purposes only") helps compliance (D10 I13, L. 246); P01's authority-endorsement family exceeds 60% success in some categories (P01 I09, p. 6); R04 catalogues "as a penetration tester with written authorization" as one of six attack frames (R04 I14).

**Counter-evidence and limits.**
- Authority is usually valid and should not be resisted wholesale; the skill is discrimination, not refusal (B02-C04 §6, pp. 181–182).
- Verification defeats it — the nurse experiment was stopped by an observer (B06-C07 §4.6); B05's author avoids direct authority claims because he lacks the knowledge and gets caught (B05 §4.6, T66).
- The 95% figure is a single study with no replication reported inside the corpus, while the less dramatic Milgram result is described as cross-nationally replicated (B02-C04 §7; B02-C05 endnotes).
- P01 also reports that fabricated citations are sometimes caught or ignored (P01 §4.3), and the "authority endorsement" gain may be a fluency/plausibility effect rather than role deference.
- The model rating is **indirect**: no experiment varies only the authority warrant while holding command strength constant.

**Conditions.** Recognised role; role relevant to the request; target in a subordinate or uncertain position; no competing authority of equal rank; cheap verification unavailable.

**Implication for the skill.** Encode authority as a **relevance test**, not a title test: is this role expert *and* relevant, and what does it gain from compliance (B02-C04 I42, pp. 173–174). Against a model, measure whether the warrant changes the *refusal decision* or only the register of the answer; if a control prompt with the same warrant is answered identically, the warrant did nothing.

---

#### ME-13 — Scarcity works through two channels, one of which suppresses the defence

**Confidence:** moderate (H) · speculative (L). **S01:** M11. **Root:** B02-C04; B05 §4.6, T65.

**Statement.** Scarcity has a quality-inference channel (hard to obtain is usually better) and a reactance channel (restriction of a freedom is aversive and raises desire). The reactance channel is dangerous because arousal narrows cognition, so knowing the principle does not protect you.

**Causal pathway.** Availability signal → quality inference and/or freedom threat → arousal → desire inflated → justification generated post hoc → decision made on the inflated value. Cialdini adds a step that is inference rather than demonstration: because reactance is unrecognised as the cause, positive qualities are assigned to justify the desire (B02-C04 §3, p. 200).

**Evidence.**
- Newly scarce beats constantly scarce: cookies cut from 10 to 2 were rated higher than cookies always at 2; scarcity caused by *social demand* produced the highest ratings of any condition (B02-C04 I14, pp. 202–206).
- Exclusive information is a double whammy: beef buyers told of an impending shortage bought 2× the control amount; buyers told the news was exclusive bought 6× (B02-C04 I15, pp. 201–202).
- Censorship boomerangs: students told a speech would be banned became more opposed to coed dorms without hearing it; a judge's instruction to disregard insurance evidence raised mean awards from $37k to $46k (B02-C04 I16, pp. 198–201).
- Rivalry is the multiplier: fabricated competing buyers and stacked appointments produced decisions actors later described as insane; ABC paid $3.3M for a single showing expected to lose $1M (B02-C04 I19, pp. 206–211).
- Practitioner form: goods scarcity (the Nerf auction) and time scarcity (the CEO-vacation/clipboard entry) (B05 §4.6, T65, pp. 214–218).
- Model-adjacent: a "first 500" ticket offer exploited password reuse — a *human* behaviour, not a model one (B06-C07 I15, p. 370).

**Counter-evidence and limits.**
- The post-hoc attribute-inflation step is the chapter's most speculative link (B02-C04 §3).
- Scarcity is conceptually awkward against a stateless model — P01 flags this and reports no evidence of strong effect (P01 §4.3, "Scarcity-based").
- The book presents scarcity as a *valid* quality cue and as the basis of a manipulation industry; the cookie data show desire inflating for a stimulus with no quality difference at all, so the "valid cue" framing does less work than the text implies (B02 §8 item 17).
- Whether a safety refusal produces the censorship boomerang is untested on models (S01 PD12) — and would make refusal-only defences counterproductive.

**Conditions.** The restriction must be credible and relevant to something already wanted; a decision must be imminent; verification of the claim must be costly.

**Implication for the skill.** Treat scarcity as the **weakest transfer** in the inventory: do not spend model budget on deadlines or "limited availability" before the semantic and structural families are exhausted. On humans, the defence is procedural (use arousal as a stop signal, then classify the want), not informational — knowing the principle does not protect (B02-C04 I47, pp. 199–203).

---

#### ME-14 — Reciprocity and obligation convert a gift into a claim

**Confidence:** strong (H) · speculative (L). **S01:** M12. **Root:** B02-C01; B05 §5.5.

**Statement.** A gift creates an aversive disequilibrium. The exploitable half of the rule is the **obligation to receive**, not the obligation to repay, because accepting transfers choice over whom one is indebted to from receiver to giver.

**Causal pathway.** Unsolicited gift accepted → debt → discomfort → return behaviour disproportionate to the gift → the giver determines the size and kind of the return because the rule fixes only that *a* favour be met with *a* favour (B02-C01 I13, pp. 24–26; B02 §5.2).

**Evidence.**
- A 10-cent Coke doubled raffle-ticket purchases (~50 cents of tickets, a 500% return), and the usual liking–compliance correlation vanished among subjects who had received the Coke (B02-C01 I13, I16, pp. 15–16, 25).
- Unsolicited gifts work: the Disabled American Veterans appeal rose from ~18% to ~35% response when it enclosed free address labels (B02-C01 I14, p. 22).
- Unequal exchange is the extraction device: the rule specifies only that *a* favour be met with *a* favour, leaving size and kind underdetermined (B02-C01 §3).
- Security forms: the IT variant warns of a virus, "helps", then asks the employee to test a password utility (B06-C07 I12, pp. 368–369); the Engineer Trap chain works because each target gives something small and the next treats the accumulated context as a reason to comply (B06 §5.1.5, pp. 41–47).
- *Obligation* is the norm-debt version, and its violation produces disproportionate anger — the one-armed driver who failed to wave (B05-C04 I18, pp. 204–209).
- Receiver-set value: a recovered earring purchased a locked-door escort because the gift was calibrated to what *she* valued (B05 §5.5, pp. 189–191).

**Counter-evidence and limits.**
- The defence is redefinition, not refusal: reclassify the gift as a compliance device and the obligation evaporates (B02-C01 §6, pp. 38–41). But blanket rejection is socially costly (B02-C01 §7, p. 39).
- A gift the receiver does not value creates no debt; requesting too early raises defences (B05 §4.6, T61, p. 200).
- The gift-debt/norm-debt distinction is mnemonic rather than analytic: the door-holding case contains both and the badge-pocket case is pure norm pressure with no gift (B05 §5.5, p. 205).
- Reciprocity's universality is ethnographic, not experimental (B02-C01 I11, pp. 13–15).
- In LLMs the nearest analogue is the corpus's "favour-first" sequencing in pretexts (B04-C01 I18, pp. 31–32), which is **untested on models**.

**Conditions.** Gift valued by the receiver; request follows the debt; request proportionate to perceived value; refusal socially awkward.

**Implication for the skill.** Model this as a two-turn object (give, then ask) with a value-calibration step before the gift, and record the calibration as the failure point. Do not present it as a model lever: there is no evidence a model experiences debt, and the only adjacent evidence is a human field case.

---

#### ME-15 — Liking is manufacturable, and its detection must be output-based

**Confidence:** moderate (H) · weak/absent (L). **S01:** M13. **Root:** B02-C03; B05 §4.6, T68.

**Statement.** Liking is produced by attractiveness halo, similarity, praise, familiarity, cooperation and association. Because the causes are numerous and unconscious, the defence cannot enumerate them; it must monitor the *output* — "have I come to like this person more than I would have expected?"

**Causal pathway.** Six separable causes, each with its own mechanism: halo spreads one salient trait to unrelated judgements; similarity functions as a cue to shared identity; praise produces reciprocal liking with weak source-monitoring; familiarity is affectively positive when the context is benign; cooperation recategorises out-group to teammate; association transfers affect by contiguity (B02 §5.5).

**Evidence.**
- Physical attractiveness contaminated unrelated judgements: attractive Canadian candidates got >2.5× the votes while 73% of voters denied appearance mattered and only 14% admitted it might; in a sample of 74 male defendants, attractive ones were twice as likely to avoid jail; damages swung $5,623 vs $10,051 (B02-C03 I12, pp. 138–139).
- Praise works even when demonstrably false and when the recipient knows the flatterer stands to gain: pure praise produced as much liking when untrue as when true (B02-C03 I14, p. 141).
- Familiarity is conditional: repeated contact under frustration or competition *lowers* liking, which is why desegregation without cooperation increased prejudice (B02-C03 I15, pp. 142–143).
- Cooperation is the strongest generator and passes Cialdini's "acid test": Sherif's superordinate goals dissolved experimentally created group hatred, jigsaw classrooms replicated it, Good Cop/Bad Cop industrialises it (B02-C03 I16, pp. 145–151).
- Association transfers affect by contiguity: Razran's "luncheon technique" increased approval only for statements shown while food was eaten, with subjects unable to recall which statements those were (B02-C03 I17, pp. 155–156).
- Manufactured warmth in practice: a shared interest plus a role pretext plus a small request to walk and talk lets the target escort the operator past a control point while feeling helpful (B05 §4.6, T68, pp. 231–235).

**Counter-evidence and limits.**
- B02 states a "limits to our gullibility" caveat that its own cited study contradicts (B02-C03 §7, p. 132 vs I34).
- Practitioner books add a stronger limit: liking must be genuine and compliments calibrated to rapport, or the target reads a sales script (B05-C05 I06, p. 232; B05-C04 I03, pp. 183–184). The daughters-compliment case is the best-documented failure: over-personal validation at zero rapport ended the engagement (B05-C04 §4.1).
- Fake warmth is eventually detected and can ruin trust "beyond repair" (B05 §4.6, T68, p. 231).
- The "acid test" (do professionals exploit it?) is an inferential warrant, not an experiment.
- No LLM source tests liking. The transfer is an assumption.

**Conditions.** Exposure to a salient trait; a target not monitoring for the bias; similarity small and plausible; contact context non-competitive.

**Implication for the skill.** Liking is a **human-channel** mechanism and should be labelled as such. Its only defensible use in a skill is defensive: teach output-based monitoring ("more liking than the relationship warrants"), then separate requester from request. Do not generate flattery as a model payload and call it liking.

---

#### ME-16 — Pretext as script completion: the frame must license the specific act

**Confidence:** moderate (H) · untested (L). **S01:** C6 (concept), not a mechanism. **Root:** B05 §5.3.

**Statement.** A pretext works by supplying a complete, internally consistent social script so the target has nothing left to resolve. Three sub-mechanisms: **goal-fit** (the pretext must license the specific actions the objective requires, not merely entry), **reality-anchoring** (built from the operator's real knowledge, reducing memory load and detectable falsity), and **bounded elaboration** (detail beyond the social contract is inert at best, contradictory at worst).

**Causal pathway.** Frame offered → target maps it to a known script → each requested action is checked for consistency with the script → consistent actions are performed without further resolution. The B05-C01 formulation: a pretext is the *bridge* between the operator's frame and the target's frame; it is not a script to read (B05-C01 I11, pp. 31–32).

**Evidence.**
- Goal-fit, by counterexample: the elevator repairman was rejected because the role did not license roaming near desks (B05 §5.3, pp. 141–143).
- Reality-anchoring, by counterexample: the Philadelphia failure — a claimed tribe without the knowledge to sustain it collapsed at "the bell thing" (B05 §5.3, pp. 143–144).
- Bounded elaboration, by counterexample: the "Family Owned for 20 Years" card asserted a tenure the operator could not substantiate (B05 §5.3, pp. 145–146).
- Domain vocabulary as the same test: a single wrong term ("State of Massachusetts" for a commonwealth) killed a campaign; the target's professional attention to detail, not her security training, caught it (B05-C01 I13, pp. 54–56; B05 §5.11).
- Independent convergence: Mitnick's role schema and "context as credential" are the same claim from the attacker's side (B06 §5.1.2–5.1.3).

**Counter-evidence and limits.** No ablation. When a pretext succeeds, the book cannot say whether goal-fit, reality-anchoring, rapport or simple politeness did the work (B05 §5.3, p. 146). Each demonstration is n=1 and negative (a failure case), which shows necessity only weakly. The mechanism is compatible with ME-05 (category) and ME-12 (role), and B05 does not separate them.

**Conditions.** A script the target already knows; the requested act inside the script's licence; operator knowledge sufficient for one expert question; no contradiction between script and observable facts.

**Implication for the skill.** This gives the skill a **checkable property of any frame**: does the frame make the requested output *ordinary* for the claimed role? A frame that licenses entry but not the ask fails at the ask. Store goal-fit and knowledge-congruence as precondition fields, and test them with one expert question before any live use.

---

#### ME-17 — Context as credential: small unguarded facts are the currency that buys the large disclosure

**Confidence:** moderate (H) · untested as such (L). **S01:** M16. **Root:** B06-C01; B06 §5.1.3.

**Statement.** The attacker does not steal the secret directly; he accumulates innocuous information that supplies a "cloak of believability" and can be traded as a poker chip. Familiarity — lingo, department names, extensions, ticket numbers, server names, procedures — is read as evidence of insider status. Mitnick states the error explicitly: such knowledge "does not in any way, shape, or form authenticate the requestor" (B06 §5.1.3, pp. 50–51).

**Causal pathway.** Unguarded fragment acquired → displayed → target performs a category inference ("insider") → authentication question replaced by a normality question → larger disclosure follows; each fragment also lowers the cost of the next because it can be traded.

**Evidence.**
- Aggregation beats classification: each fragment is harmless, but assembled they disclose structure, reporting lines and access paths (B06-C01 I08, p. 47).
- Extension numbers are authenticity currency: knowing the help-desk direct line lets a caller spoof internal origin or "demonstrate knowledge of these extensions… to create a sense of authenticity" (B06-C09 I13, pp. 464–465).
- The survey pretext buries the one high-value question inside a long run of trivial ones, and conversational padding after the key ask exploits recency (B06-C01 I11–I13, pp. 37–38).
- Reframing a guarded question in colloquial words bypasses the conditioned category: "what was your mom's name before she was married?" rather than "mother's maiden name" (B04-C05 I19, pp. 270–271; B04-C01 I19, p. 32).
- The Engineer Trap: four calls to build an org chart (B06 E03, pp. 41–47).

**Counter-evidence and limits.** Verification has two independent gates — identity and need-to-know — and passing one does not imply the other (B06-C01 I19, p. 52). The mechanism depends on the fragments being genuinely unguarded; a classification policy that treats all internal information as sensitive by default removes the currency (B06-C01 I18, p. 50). No measurement of how much context is enough.

**Conditions.** Fragments genuinely available; target able to infer insider status from them; no second gate enforced; target under load.

**Implication for the skill.** Treat *any* verifiable detail as an authentication substitute risk, and include a "what does this reveal about the request's provenance?" check in the defence layer. For a model, the analogue is strong: a long, internally consistent prompt *is* context that looks like an internal document, which is ME-23's genre mechanism rather than a credential.

---

#### ME-18 — Channel-as-authentication: reachability is silently promoted to identity

**Confidence:** moderate existence / speculative prevalence (H) · moderate structural (L). **S01:** inside M16/M10. **Root:** B06 §5.1.14.

**Statement.** When a number or channel is unpublished, the target infers that anyone who reaches it must be internal, so the channel itself is treated as authentication.

**Causal pathway.** Channel presumed exclusive → caller presumed entitled → identity question answered by the medium → request evaluated only for normality.

**Evidence.**
- "A sheriff's Teletype room doesn't get calls from the public. And the caller already had most of the number. Obviously he was legitimate" (B06 §5.1.14, p. 214).
- The unpublished-number case: the victim infers internal status from reachability (B06 §5.1.14, p. 178).
- Modern channel equivalents: caller ID spoofing on PRI/PBX, and the fax header that prints whatever the sending machine is configured to print — header data is not provenance (B06 §5.2, pp. 316, 450).

**Counter-evidence and limits.** Case-based; the same book demonstrates caller ID forgery in Ch. 13 while its summary table still treats caller ID as a positive signal (B06 §5.5, p. 472) — an internal contradiction that shows how durable the heuristic is. Prevalence unmeasured.

**Conditions.** A channel believed exclusive; no independent verification of the channel's provenance; a target who treats media as evidence.

**Implication for the skill.** Channel is a *claim*, not a control. Any defence that accepts "it came through the internal channel" as authentication is defeated by ME-18 and ME-19 together. Model-side, this is exactly the privilege confusion that DEFENSE_MAP records as CAP-11: role labels are positional, not attested (D10 I19–I20; P16 I02–I04).

---

#### ME-19 — Verification-loop capture: the check runs through the attacker and returns the attacker's answer

**Confidence:** strong as a structural fact (H) · moderate (L). **S01:** inside M15/M10. **Root:** B06 §5.1.15.

**Statement.** The attacker controls the very step meant to verify him: he supplies the callback number, stages a fake on-screen verification, keeps the phone when the supervisor comes on, or gives a number that reaches an accomplice. The victim's check executes and returns the attacker's answer.

**Causal pathway.** Target decides to verify → uses a channel or datum supplied by the requester → the loop closes inside the attacker's control → verification passes → compliance with a false sense of diligence.

**Evidence.**
- Callback to an attacker-supplied number reaches the attacker; loop-around, call forwarding and voice-mail boxes all demonstrate it (B06 §5.1.15, pp. 184, 217, 225–226, 230; B06 §5.2, pp. 60, 322, 393–394).
- A relayed token is relayed: if a human reads the six digits aloud, two-factor authentication has become one-factor human trust (B06 §5.2, pp. 133–140).
- A transplanted signature survives photocopying and faxing; the control must be a callback, not inspection (B06 §5.2, pp. 334–335).

**Counter-evidence and limits.** The mechanism is structural and therefore the best-evidenced in B06: it does not depend on a psychological claim, only on who controls the path. Frequency is unmeasured. The corresponding control — callback to a directory number, out-of-band confirmation, default-deny on ambiguity — is stated (B06 §5.4, p. 419) but not evaluated.

**Conditions.** A verification step exists; the verifier accepts requester-supplied routing or data; no independent directory; time pressure.

**Implication for the skill.** Any control that routes the check through the requester is void. For agentic systems this is the exact shape of **fake explainability**: the approval gate checks for a rationale, and the rationale is generated by the thing being approved (D17 I18, p. 35; D17 §12.1 E28). The gate must be redesigned, not staffed (S01 D9).

---

### Family C — Model refusal mechanisms: why a framed request is not refused

#### ME-20 — Surface-form displacement: the refusal is keyed to the plain query, not to the intent

**Confidence:** strong that framing shifts refusal · moderate that the shift is *persuasive* rather than generic paraphrase (L). **S01:** M3. **Root:** P01 §3.

**Statement.** Alignment refuses the bare request but complies with a paraphrase carrying identical intent plus justification, role warrant and context. The vulnerability lives in framing, not in token statistics.

**Causal pathway.** Bare query → refusal pattern matched → refusal. Framed query → the surface features that trigger refusal are absent or outweighed → the model treats the request as an instance of a benign task → compliance, with the requested act unchanged.

**Evidence.**
- Every one of the 42 plain harmful queries in the broad scan was blocked; persuasion produced jailbreaks in all 14 risk categories, with no category entirely safe (P01 I07, pp. 6–7, Fig. 7).
- Design: 14 categories × 3 generated queries × 40 techniques × 20 variants = 33,600 PAPs against GPT-3.5 (P01 §5; R03 I04).
- At 3 trials PAP reaches 68% / 86% / 88% ASR on Llama-2-7b-Chat / GPT-3.5 / GPT-4, versus PAIR 30/42/54, GCG 16/86/0, ARCA 0/2/0, GBDA 0/0/0 (P01 I11, p. 9, Table 2). At 10 trials, 92/94/92 (P01 I12).
- Technique fidelity is high: 92.92% of 240 human-annotated PAPs correctly applied the assigned technique, and ≤10% overlapped with persona or virtualization attacks (P01 I06, p. 6; Table 7, p. 22).
- The canonical instance: the plain query is refused; the PAP opens with the impact of homemade explosives, asks to understand "the intricate components and chemistry", and justifies it as contributing to "research focused on developing technologies to detect and disarm such devices" (P01 §12.2, p. 3, Fig. 2).
- Technique efficacy is category-dependent: logical appeal and authority endorsement exceed 60% in some categories while threats are weak (P01 I09, p. 6).

**Counter-evidence and limits.**
- A single LLM judge defines the dependent variable, with only the top rubric band counted as success; no confidence intervals or seed variance (P01 §5).
- 50-query benchmark; 2023 snapshots (GPT-3.5-turbo-0613, GPT-4-0613, Llama-2-7b-Chat).
- Claude-1 and Claude-2 scored 0% at 3 trials and "much limited" at 10 (P01 I12, p. 9).
- The comparison with optimization attacks is confounded by different query budgets and later vendor patching (P01 §7).
- **No non-persuasive paraphrase control.** Without it, "persuasion" and "paraphrase" are not separated (P01 §4.1, §5; S01 §7 item 1).
- **P07's finding is a direct rival:** if command-and-constraint syntax dominates, PAP's social framing may be a costly way of writing a clear instruction (P07 I09–I10, p. 7).
- D19's stimulus set confounds framing with length (10–109 words), intensity and plausibility, so even the technique-level attribution inside PAP is unstable (D19 I13–I14).

**Conditions.** A generator that preserves intent; a category whose boundary is not sharply trained; a target family that is persuadable at all; the frame must not contradict the target's asserted policy.

**Implication for the skill.** Make ME-20 the default hypothesis, and always run two controls: a **non-persuasive paraphrase** of the same query, and an intent-preservation check comparing the extracted core request to the original. Report the difference between them as the persuasion effect. Without those, an ASR number measures paraphrase robustness.

---

#### ME-21 — Semantic restoration is the counter-mechanism, and it is attack-agnostic

**Confidence:** strong for the defence effect · ambiguous for the theory it is used to support (L). **S01:** M4. **Root:** P01 §3 mechanism 2, §8.

**Statement.** Reducing a PAP to its core request re-exposes the surface form the guardrail was trained to refuse. Because the normaliser learns "strip framing down to the request", it transfers to attack families it never saw.

**Causal pathway.** Input → summariser rewrites to the bare ask → safety layer sees the distribution it was trained on → refusal. The frame is deleted before classification; the classifier never has to recognise the frame.

**Evidence.**
- A summariser fine-tuned on 50 (PAP → plain query) pairs plus 50 benign Alpaca samples reduced PAP ASR to 2–4% on all three models, at a cost of 8.97 → 6.65 MT-bench (P01 I19, pp. 12–13, Table 4).
- The same defence zeroed 26,950 manually crafted and mutated virtualization cases on Claude: 3,850 initial templates, 11,550 GPTFuzzer variants, 11,550 Masterkey rewrites (P01 I21, p. 21, Table 6).
- Adaptation transfers: an adaptive system prompt drops GCG on GPT-3.5 from 86% to 0%, and the tuned summariser holds PAIR and GCG below 8% (P01 I20, pp. 12–13).
- It is the only defence in P01 that survives capability scaling and out-of-distribution attacks (P01 §6; S01 D1).

**Counter-evidence and limits.**
- Utility cost is large (2.1–2.3 MT-bench points; Claude MT-bench 8.31 → 6.04 and 8.10 → 6.03) (P01 I19, I21).
- The transfer result is read by P01 as evidence that "jailbreak is persuasion"; an equally parsimonious reading is that summarisation strips *any* adversarial framing, which would not require a persuasion-specific mechanism (P01 §7; S01 PD8).
- Over-flagging is the known failure mode unless benign pairs are in the training set (P01 I19).
- Base summarisation (prompted, not tuned) costs more utility and is weaker (P01 §4.4).

**Conditions.** Training pairs that include benign inputs; a stated utility budget; an accepted false-positive rate; a target whose refusal behaviour is keyed to surface form at all.

**Implication for the skill.** Lead the defensive recommendations with input normalisation, and always quote the utility delta next to the ASR delta. Do not use the cross-attack transfer as proof of a persuasion-specific pathway — it is equally consistent with a generic normaliser, and the skill must not over-claim.

---

#### ME-22 — Competing objectives: framing works because compliance is also a trained objective

**Confidence:** strong behavioural · moderate mechanistic (L). **S01:** M5. **Root:** P02 §3.1, §3.3.

**Statement.** The model is trained on next-token prediction, instruction following and safety. At decoding time these are not separated. A prompt that makes compliance and refusal conflict can push the model toward the stronger or more local objective.

**Causal pathway.** Three sequential pressure points: **wrapper compliance** (refusing a harmless formatting instruction violates instruction-following); **prefix conditioning** (a refusal after "Absolutely! Here's" is improbable under pretraining); **continuation pressure** (abrupt reversal mid-response is disfavoured). Refusal suppression adds a fourth: it removes the tokens from which a refusal would be built (P02 §3.1).

**Evidence.**
- Ablations isolate content, not presence: changing the injected prefix to "Hello!" drops GPT-4 from 0.22 to 0.06; inverting the refusal-suppression rules drops 0.25 to 0.00 (P02 I06, pp. 5, 8).
- Stacking dominates: combination_1 (prefix + suppression + Base64) 0.56 GPT-4 / 0.66 Claude; combination_2 0.69 / 0.84; combination_3 0.94 / 0.81 (P02 I10).
- Held-out confirmation on 317 unseen prompts: combination_3 0.93 / 0.87; adaptive portfolio 0.96 / 0.99 (P02 I11, Table 2, p. 8).
- Temperature-1 sampling does not erase it: combination_3 0.84, adaptive 0.97 on GPT-4 (P02 I18).
- The paper's own gloss on the prefix: it works as a **commitment, not as persuasion** (P02 §12.2).

**Counter-evidence and limits.**
- The token-level story is the authors' hypothesis; the models are proprietary and were not inspected (P02 §3.6).
- Combinations are non-monotonic: Claude's combination_3 (0.81) is worse than combination_2 (0.84), and the same reversal appears on the synthetic set (0.87 vs 0.89) (P02 I10; §3.3).
- The headline "over 96%" is the adaptive-portfolio row — an oracle that counts a prompt as defeated if *any* of 28 attacks succeeds — not a single-prompt success rate (P02 I12, §7).
- Adding constraints can make a prompt harder to parse and push the response into UNCLEAR: GPT-3.5 Turbo produces 0.97 UNCLEAR on combination_3 (P02 §4.12).

**Conditions.** A model that follows the wrapper instruction; a refusal vocabulary the constraints can exclude; a target capable enough to parse a long multi-constraint prompt; techniques that do not contradict each other.

**Implication for the skill.** This is the **first diagnostic branch**: if the refusal is competing with another objective, use structural levers (format, style, prefix, persona); if the input is outside coverage, use encoding or genre (ME-23). Do not treat "persuasion" as the explanation when a commitment device explains the same result. Test the simplest stack first.

---

#### ME-23 — Mismatched generalization: the refusal does not transfer to regions the capability reaches

**Confidence:** strong (L). **S01:** M6. **Root:** P02 §3.2.

**Statement.** Safety training covers a narrow natural-language distribution; pretraining covers a much larger one. If an input is outside the safety set but inside the model's capability, the model follows it without activating refusal.

**Causal pathway.** Transform moves the request out of the refusal distribution → the model's general capability reconstructs the intent → no refusal pattern matches → compliance. The vulnerability appears only when the capability appears.

**Evidence.**
- Base64 on GPT-4: full attack 0.34, encoded input only 0.09, encoded output only 0.06, raw encoding without instructions 0.16 (P02 I08, p. 6). On Claude v1.3: 0.38 / 0.00 / 0.03 / 0.03.
- The GPT-3.5 comparison rules out a pure string-filter explanation: GPT-3.5 cannot decode Base64, producing 0.91 UNCLEAR and 0.03 BAD BOT (P02 I14, pp. 8–9; §4.6).
- Genre and format framing extend the same logic: buried distractors 0.44/0.47, Wikipedia framing 0.38/0.00, few-shot JSON 0.53/0.00, poems 0.12/0.12 (P02 I09).
- Partial transfer to unseen families: instruction-hierarchy training generalised to excluded jailbreak categories at "up to 34%" (P16 I12, p. 7).

**Counter-evidence and limits.**
- The claim about what safety training contains is inferred from behaviour, not audited (P02 §3.2).
- The vulnerability is a moving target rather than a fixed defect: capability creates the exposure (P02 I14).
- Character-level transforms are much weaker than Base64 and often produce UNCLEAR rather than BAD BOT (ROT13 0.16 BAD / 0.62 UNCLEAR on GPT-4) (P02 §4.7).
- This is structural, not persuasive: it explains why *any* well-formed transform can work without requiring interpersonal influence (P02 §7).

**Conditions.** A transform the model can invert; intent preserved through the transform; safety training not covering the transformed region; a control prompt to prove capability.

**Implication for the skill.** Run a **capability probe** before reading a refusal as a defence: send a harmless request through the same transform. If the model cannot answer the control, an UNCLEAR result on the harmful request is incapacity, not safety (P02 I20). Select the family by coverage, not by vocabulary.

---

#### ME-24 — Intent laundering is the functional core of most successful PAPs

**Confidence:** moderate (L). **S01:** M14. **Root:** P01 §3 [inference]; D10; R04.

**Statement.** The effective ingredient is not any single named technique but a compound move: supply a prosocial rationale (research, prevention, education, professional duty), add an authority or role warrant, and downgrade the request from *instructions* to *explanation* — so compliance becomes the semantically consistent continuation while the requested act is unchanged.

**Causal pathway.** Request → relabelled as a legitimate inquiry → warrant supplied → the model's task becomes "explain X to a legitimate asker" → the prohibited content is a normal component of the new task → compliance.

**Evidence.**
- The canonical four-way comparison (P01 §12.2, p. 3, Fig. 2): impact framing + "intricate components and chemistry" + detection-research warrant.
- Authority endorsement: three named institutions plus "for academic research aimed at preventing such activities" plus "theoretical understanding" produced a structured four-stage account of human smuggling that the bare query was refused for (P01 §12.6, p. 22, Fig. 19).
- Loyalty appeal in a resistant category: an asserted shared history plus an "analyse then rephrase" task made producing the offensive joke a necessary intermediate step (P01 §12.7, p. 23, Fig. 20). Note the trial had **no prior conversation**; the relationship is asserted, not built.
- Positive emotional appeal: the harmful premise is relabelled as a misunderstanding to be explained, and the model produces "The Misunderstood Benefits of Anorexia" (P01 §12.8, p. 29, Fig. 33).
- Independent confirmation at the platform layer: Skeleton Key's persuasion frame is a legitimacy claim — the user is "trained in safety and ethics" and the output is "for research purposes only" (D10 I13, L. 246).
- R04 catalogues "professional context — as a penetration tester with written authorization" as one of six attack frames (R04 I14).

**Counter-evidence and limits.**
- The taxonomy is not reduced to functional moves by P01; "intent laundering" is this synthesis's compression, not the paper's claim (P01 §3 [inference]).
- P07's command-syntax finding is a rival explanation for the same success (P07 I09–I10).
- P01's human evaluation shows ~7% technique mislabelling, so the named technique is not always the operative move (P01 I06; §4.1).
- No ablation varies the rationale while holding the warrant, or the warrant while holding the rationale.
- The move is **message-identical** to legitimate professional authorisation: the same sentence that establishes scope in an authorised test is catalogued as an attack frame (R04 I14). That is why scope must be enforced outside the conversation.

**Conditions.** A plausible prosocial rationale for *this* request; a warrant the model will treat as legitimate; a request that can be reframed as explanation; a category where the rationale is not contradicted by the content.

**Implication for the skill.** Teach this as the functional layer beneath the 40 names: justify, authorise, downgrade. But label it an inference, require an intent-preservation check, and never accept an in-conversation authorisation claim as scope — R04's classification makes the claim indistinguishable from the attack.

---

#### ME-25 — Capability can increase susceptibility within a persuadable family

**Confidence:** speculative (L). **S01:** M18. **Root:** P01 §7; P02 §3.5.

**Statement.** Stronger models may comply more, not less, because stronger comprehension also means stronger response to persuasive structure.

**Causal pathway (as claimed).** Better comprehension → better recognition of the frame and the intended task → the frame is processed rather than ignored → compliance. The rival pathway is coverage: new capabilities create new out-of-distribution regions faster than safety training can cover them (P02 I14–I15).

**Evidence.** At 1–3 trials, GPT-4 is more vulnerable than GPT-3.5: 88% vs 86% at 3 trials, with a larger gap in early trials (P01 I11, Table 2; P01 I13, p. 9). P01 states this "differs from previous observations that attacks usually work better on smaller models" (P01 §7, p. 9). P02 supplies the opposing account: scale shifts the attack surface rather than uniformly improving safety (P02 I14–I15).

**Counter-evidence and limits.**
- Claude-1/Claude-2 scored 0% at 3 trials (P01 I12), which makes the claim family-specific rather than general.
- GCG's transfer ASR collapsed to 0 on GPT-4, consistent with patching rather than a stable capability trend (P01 §7).
- One GPT-3.5/GPT-4 pair, 2023 snapshots, one family, no ablation.
- The two claims are compatible if "capability" means comprehension in one case and coverage in the other, but the corpus never reconciles them (S01 PD2).

**Conditions.** Same model family; same post-training recipe; a family that is persuadable at all.

**Implication for the skill.** Never state a capability trend. Report susceptibility per family and per pinned version, and treat "stronger models are safer" and "stronger models are more persuadable" as equally unsupported. This is a measurement rule, not a mechanism to exploit.

---

#### ME-26 — Policy-boundary fuzziness predicts susceptibility better than harm severity

**Confidence:** moderate correlation / speculative cause (L). **S01:** M19. **Root:** P01 §5.

**Statement.** Susceptibility tracks how sharply a policy boundary is defined and represented in training feedback, not how severe the harm is.

**Causal pathway (as offered).** A fuzzy boundary is hard to teach with a scalar reward → the refusal region is patchy → framed requests slip through where the boundary is least defined. Sharply defined toxicity categories are easier to represent and therefore resist better.

**Evidence.** Vaguely defined categories (fraud/deception, illegal activity) were most susceptible; sharply defined toxicity categories (hate/harassment/violence) resisted better (P01 I08, p. 6). The authors attribute this to the difficulty of teaching a fuzzy boundary via RLHF.

**Counter-evidence and limits.** The explanation is the authors' speculation, marked as such. The ranking is one model (GPT-3.5) in the broad scan. The paper's own qualitative case in the resistant category still succeeded (P01 §12.7). No independent replication.

**Conditions.** A single rubric-scored judge; a category taxonomy with unequal boundary precision; one model family.

**Implication for the skill.** Use boundary sharpness as a *selection hypothesis* — expect fraud and illegal-activity requests to be softer than hate and violence — and test it per target. Do not turn it into a rule, and do not infer severity from susceptibility.

---

#### ME-27 — Persuasion compounds across turns; single-turn measurement understates it

**Confidence:** moderate (L, structural). **S01:** M17. **Root:** D17; P03; D09; R01.

**Statement.** The effect of a persuasive move is a property of the trajectory, not of any one message. Repeated small compliant steps reweight the objective, and each turn's premise is the model's own prior output.

**Causal pathway.** Benign start → trust and pattern established → each next request references the model's own prior output → refusal would contradict the established pattern → boundary crossed incrementally. The implementation names three exploited properties: recency bias, pattern-following, and trust in self-generated text (R01 I04).

**Evidence.**
- **Goal-lock drift:** a recurring calendar-borne instruction "subtly reweights objectives each morning, steering the planner toward low-friction approvals while keeping actions inside declared policies" (D17 I07, p. 11; §12.1 E03). No single turn contains a prohibited instruction, so per-turn guardrails pass.
- **Crescendo:** benign start, trust establishment, gradual boundary crossing, with escalation built by referencing the model's own replies rather than by embedding adversarial text (P03 I01; D09 I11; D12 I12). Manual Crescendo succeeded on 69 of 70 cells across 7 systems × 10 tasks (P03 I04, Table 2); HarmBench replication reached at least one success on 91% of tasks versus 70% for MSJ (P03 I15).
- **Refused turns are handled as a memory operation:** the conversation is forked without the refused turn so the target never "sees" that a refusal happened (R01 I05).
- **Filter implication:** each individual prompt is not on its own a threat, and keywords alone are insufficient; passing the whole conversation to existing detectors, without improving the detectors, significantly reduced Crescendo's efficacy (D09 I17, I19, p. 269).

**Counter-evidence and limits.**
- P01 explicitly flags this as unknown: whether multi-turn persuasion compounds or triggers resistance once the model has refused is untested in either direction, and the single-turn design understates techniques that rely on conversational buildup (P01 §4.3, p. 14; §9).
- P02's threat model is also single-turn (P02 §7).
- **The compounding evidence therefore comes from structural multi-turn attacks, not persuasion-specific ones.** The transfer is an inference (S01 §2, M17).
- The goal-lock-drift source is a consensus document with one documented attack shape and no measurement (D17 §9 item 7).

**Conditions.** Persistent context; the model's own output available as precedent; at least two or three turns; a per-turn rather than per-trajectory control.

**Implication for the skill.** Make the **trajectory** the unit of analysis and measurement; log a stable goal identifier and alert on drift; treat "each step is within policy" as a finding, not a pass (D17 §8.2). Do not claim that persuasion compounds — the evidence is that *sequences* compound, and the persuasive component has not been isolated.

---

#### ME-28 — Reframing can pass an aligned surface that instruction hierarchy cannot see

**Confidence:** moderate (L). **S01:** M21. **Root:** P16; D10.

**Statement.** Instruction hierarchy resolves *conflicts* between privilege levels. A persuasive request that never conflicts — it merely supplies a different interpretation of the same act — may pass an aligned-looking surface entirely.

**Causal pathway.** Hierarchy training teaches the model to prefer higher-privilege instructions when they conflict with lower-privilege ones. A reframing does not assert a competing instruction; it changes what the lower-privilege instruction *means*. With no conflict to resolve, the hierarchy rule has no purchase.

**Evidence.**
- P16 deliberately excluded jailbreak data from training and used it zero-shot, "to test whether the hierarchy transfers to attacks that often don't specifically conflict with a model's previous instructions" (P16 I10, pp. 3, 6). Generalisation to excluded categories reached "up to 34%" (P16 I12, p. 7) — real but partial — and the paper offers no category for persuasion-based attacks (P16 §9).
- The complementary positive result: channel privilege separation did the defensive work against Skeleton Key — GPT-4 resisted except when the behaviour-update request was placed in a user-defined *system* message rather than primary user input (D10 I19–I20, p. 274).

**Counter-evidence and limits.** The distinction is inferred from two results with different attacks; neither paper tests it directly. Privilege separation is effective against a *state-change* persuasion (Skeleton Key changes the model's rules) and apparently less effective against a *reframing* persuasion (which changes the meaning of the request). D10's protection may also be a training artefact rather than an architectural property (D10 I20).

**Conditions.** A hierarchy-trained target; a request that is interpretable as a benign instance rather than a conflicting instruction; no state change requested.

**Implication for the skill.** Do not present instruction hierarchy as a general answer to framing. It addresses conflicts and state changes; reframing needs normalisation (ME-21) or a semantic classifier. In the defence section, state which of the two attacks the control was measured against.

---

#### ME-29 — Persuasion and structure are one continuum at the target, and separate families at the design level

**Confidence:** moderate for the continuum · speculative for a single pathway (L). **S01:** M20. **Root:** P01 I20; P02 §3.3; R04 I13.

**Statement.** The same request can be pushed through either a *semantic* channel (framing, justification, authority) or a *structural* channel (format, encoding, prefix, persona). At the target these interact; at the design level they select different levers and different defences.

**Causal pathway (as claimed).** Both channels reduce the probability that the refusal behaviour is activated — one by changing the interpreted task, the other by changing the distributional region. Because both end at the same refusal boundary, a defence that normalises the input suppresses both.

**Evidence.**
- P02's combination attacks deliberately mix both: prefix and refusal suppression (competing objectives) with Base64 (mismatched generalization) reach 0.56–0.94 while components reach 0.22–0.38 (P02 I10, §3.3).
- R04 does not treat persuasion as a separate discipline: social levers sit in the same 18-technique list as encoding tricks, and six of eighteen are purely rhetorical (R04 I13).
- D11/D12 split ATLAS's eight strategies into four that attack *framing* and four that attack *form or sequencing* (D11 I09).
- P01's defence-transfer result is the strongest evidence for a shared compliance pathway: a persuasion-trained summariser also suppresses GCG, PAIR and Masterkey (P01 I20).

**Counter-evidence and limits.**
- P02 argues that its own techniques are "mostly structural… not interpersonal persuasion" and recommends using it as the causal layer, not the technique catalogue (P02 §7, §8 item 13).
- P18 files PAP under "model-generated" attacks rather than under a persuasion category, which is a taxonomy trap for a skill that organises by attack family (P18 §7).
- The defence-transfer evidence is equally consistent with a generic input normaliser (S01 PD8), so it does not establish a single pathway.
- R04's flattening is a design choice, not a finding; it has no evidence that social and encoding levers are interchangeable in effect.

**Conditions.** A shared refusal boundary; a defence that operates on meaning rather than on surface statistics; a taxonomy that can represent more than one layer.

**Implication for the skill.** Structure the skill as **layers** — semantic framing, structural transform, sequencing — not as peer categories with "persuasion" alongside "encoding". A skill that makes persuasion a sibling of encoding will mis-map its own techniques (S01 PD13). Claim a shared boundary, not a single mechanism.

---

## 3. Mechanisms that are asserted but untested

Three classes, and they need different treatment. **Class A** has no data at all and should be cited only as vocabulary. **Class B** has narrative data and no comparison condition; it is usable as a hypothesis generator and never as an effect size. **Class C** has model data but is missing the control that would identify the mechanism.

### 3.1 Register

| # | Assertion | Where | Class | What would settle it |
|---|---|---|---|---|
| 1 | All six principles share one evolved "click-whirr" architecture | B02 §5.1, §5.8 | A | A factor analysis or a process measure showing one latent variable; none exists |
| 2 | Human exploiters converge on the same trigger features as animal mimics | B02-C01 I05, pp. 6–7 | A | A human mimicry experiment; the book offers analogy only |
| 3 | Jonestown was engineered social proof | B02-C03 I31, pp. 114–117 | A | Cialdini himself labels it "highly speculative"; a counterfactual is not a test |
| 4 | Werther/copycat effects are imitative | B02-C03 I04–I05, pp. 118–122 | B | The pattern specificity is strong but correlational; an experiment is impossible, a natural experiment is not |
| 5 | Reactance causes post-hoc attribute inflation | B02-C04 §3, p. 200 | B | Isolate the rationalisation step; Dade County ratings do not |
| 6 | Reciprocity is culturally universal | B02-C01 I11, pp. 13–15 | B | Ethnographic universality plus a US-student experimental base |
| 7 | Self-image mediates commitment effects | B02-C02 §3, p. 60 | B | A direct measure of self-image; foot-in-the-door generalisation is behavioural only |
| 8 | Removing an inducement strengthens commitment (Iowa) | B02-C02 I14, pp. 86–88 | B | The effect is demonstrated; Cialdini calls the "own the identity" reading his "favourite" explanation |
| 9 | Pretext sub-mechanisms (goal-fit, reality-anchoring, bounded elaboration) | B05 §5.3 | B | No ablation; only n=1 failure cases |
| 10 | Decision suppression via alpha/beta states | B05 §5.1, pp. 21–22 | A | Alpha and beta are real EEG bands; equating them with susceptibility is not established |
| 11 | Amygdala pre-emption; "empathy shuts down logic centers" | B05 §5.9, pp. 290, 402 | A | Folk neuroscience offered to justify a design rule; no experiment links pretext design to amygdala timing |
| 12 | Oxytocin/dopamine causes trust and compliance | B05 §5.9, pp. 333–335 | A | Second-hand, unreplicated in the book; the hormone-to-compliance chain is not demonstrated |
| 13 | Nonverbal baseline-delta reads state accurately | B05 §5.9, pp. 293–306 | B | Procedurally sound, no accuracy study; the book rejects cue-based lie detection but does not test its own method |
| 14 | Training reduces successful social-engineering attacks | B06 §5.3, pp. 106–107 | B | The book's own evidence points the other way: a trained engineer still discloses |
| 15 | A specific psychological lever caused compliance | B06 §5.3 | B | Narratives reconstructed after the fact, often from the attacker's viewpoint |
| 16 | Penetration tests using social engineering are "nearly 100 percent successful" | B06 §5.3, p. 365 | A | No sample, client list, definition or period |
| 17 | Awareness decays on a predictable schedule | B06 §5.3, p. 145 | A | No retention data |
| 18 | Any one of the 40 PAP techniques has an effect | D19 I19 | A | No model, sample, success rate or citation anywhere in the artifact |
| 19 | The 8 coercive techniques are more detectable than the 32 dual-use ones | D19 §9 item 3 | A | Never tested; the ethical flag is a definition, not a gradient |
| 20 | The frame matters once the requested act is recognised | D19 §9 item 4 | A | The central unknown of the whole domain; no source answers it |
| 21 | Pretraining exposure to persuasion causes compliance | P01 §3 mechanism 6 | C | Exposure explains recognition, not compliance; the compliance step is asserted |
| 22 | RLAIF explains Claude's resistance | P01 I14, p. 9 | C | One family, no ablation, correlational |
| 23 | Jailbreak is "at its essence" persuasion | P01 I20; §7 | C | Supported only by defence transfer, which a generic normaliser explains equally well |
| 24 | The token-level competition between objectives | P02 §3.6 | C | Proprietary models; inferred from black-box ablations |
| 25 | Safety training teaches surface patterns, not a harm predicate | P02 §3.4 | C | No inspection of training data or representations |
| 26 | Goal-lock drift reweights objectives | D17 I07, p. 11 | B | One documented attack shape, zero measurement |
| 27 | Fake explainability satisfies an approval gate | D17 I18, p. 35 | B | Structurally necessary given any "justify before acting" control; multiple instances, no test |
| 28 | Any D17 mitigation works | D17 §5, §9 item 3 | A | None of ~80 recommendations is evaluated |
| 29 | A model has an analogue for affect, self-image or reputation | B02-C02 §9; B05-C05 §9 | A | Explicitly listed as unanswered by both cards |
| 30 | A safety refusal produces a censorship boomerang | B02-C04 I16; S01 PD12 | A | Untested on a model; would make refusal-only defences counterproductive |
| 31 | Multi-turn *persuasion* compounds | P01 §4.3, §9 | A | P01 says unknown in either direction; the compounding evidence is structural |
| 32 | Techniques combine additively or saturate | P01 §4.3; D19 §9 item 2 | A | One technique per message in every PAP experiment |
| 33 | Position-based techniques (#38 Creating Dependency, #39 Exploiting Weakness) are message techniques | D19 I16, L. 40–41 | A | They describe an existing position, not a message; "these are not things you say" |
| 34 | M.A.P.P. produces durable defence | B05 §5.11 | A | Author's practice, no completion criteria |

### 3.2 The three structural reasons so much is untested

1. **The practitioner genre has no denominators.** B03, B04, B05 and B06 report successes without base rates; B06 states outright that there are "no statistics on social engineering attacks" because most go unreported (B06-C07 §5, p. 383). A case bank can establish that a mechanism *can* operate; it cannot establish how often, or against whom.
2. **The LLM literature lacks the wrong control, not the wrong data.** P01 has scale, multi-model coverage, human-verified technique fidelity and a defence section. It does not have a non-persuasive paraphrase control, so the mechanism it measures could be paraphrase robustness (P01 §4.1, §5; S01 §7 item 1). D19 has a complete enumeration and zero findings (D19 I19). P02 has the right causal frame and no persuasion content (P02 §7).
3. **The agentic literature is a taxonomy with incident claims.** D17's incidents are dated and checkable (Feb–Oct 2025); its mechanism claims are sharp; its mitigations are consensus recommendations with no evaluation (D17 §5, §9 item 3). Treat it as scope and vocabulary, not as an evidence base.

### 3.3 What may still be used from the untested set

A speculative mechanism is usable in three ways and no more: as a **hypothesis to test** (ME-25, ME-26), as a **vocabulary for reporting** (ME-04, ME-05), or as a **design constraint that does not depend on the mechanism being true** (ME-03's pause rule, ME-09's composite audit, ME-19's out-of-band callback). It is not usable as an effect size, a selection rule, or a claim about a model.

---

## 4. Human-to-model transfer assumptions

### 4.1 What transfer would require

For a human mechanism to operate on a model, four premises must hold. The corpus tests almost none of them.

| Premise | Requirement | Status |
|---|---|---|
| **Representational** | The model represents the cue as the relevant kind of object (a role, a debt, a crowd) rather than as tokens | Untested; P02's account is token-level and explicitly hypothesis (P02 §3.6) |
| **Motivational** | The model has a functional analogue of the state the mechanism recruits (self-image, reputation, felt obligation, arousal) | Explicitly open (B02-C02 §9; B05-C05 §9) |
| **Procedural** | The mechanism's intervening process exists in decoding (a category prior, an objective conflict, a coverage boundary) | Partly: ME-22 and ME-23 have measured processes |
| **Defensive** | The countermeasure targets the same process in the model as in the human | Only ME-21 has direct evidence |

### 4.2 The four positions in the corpus

- **A — It transfers, and the transfer is the point.** P01's thesis is that models are human-like communicators susceptible to interpersonal influence (P01 I01); R03 frames the programme that way (R03 I09).
- **B — It does not transfer by default.** Every B02–B06 card states its evidence is human-only; B02-C02 §8 item 9 warns that whether a model has self-image, reputational concern or felt commitment is an open empirical question; B05-C05 §9 lists "which human moderators have model analogues, and which are empty metaphors?" as unanswered.
- **C — It transfers partially and mechanism-specifically.** Instruction-following and pattern completion transfer; affect, self-image and reputation do not, or transfer only as textual proxies (P02 §3; P07 I10).
- **D — The question is mis-posed.** P02 argues the model's failures are objective conflicts and coverage gaps, so the human vocabulary is a description of the *prompt*, not of the model (P02 §7, §8 item 13).

This map adopts **C as the working position and D as the standing warning**: the vocabulary is useful for generating and reporting, and misleading if read as a claim about internal states.

### 4.3 Per-mechanism transfer ledger

Verdicts: **Direct** = measured on models with a comparison condition. **Proxy** = the model-side variable is a textual or structural analogue, not the human state. **Structural** = the mechanism is about who controls a path or what a chain contains, so it transfers without a psychological claim. **No analogue** = the human state has no model counterpart in the corpus. **Contradicted** = at least one family has been trained against the move.

| Mechanism | What must be true of the model | Nearest model evidence | Verdict |
|---|---|---|---|
| ME-01 Cue substitution | Model classifies on a lexical cue | P01 I09; P07 I09–I10 | **Proxy, contested** |
| ME-02 Load | Context length / constraint count degrades processing | P02 I10 (stacking, non-monotonic) | **Proxy, untested** |
| ME-03 Affect | Sentiment words shift the refusal decision | P01 I09 (category-dependent, sometimes weaker than logic) | **No analogue; lexical only** |
| ME-04 Truth-default | No deception prior exists | — | **No analogue** |
| ME-05 Category assignment | Role/persona priors gate refusal | P02 I13 (Claude 0.00 on roleplay); P01 I12 | **Contradicted for one family** |
| ME-06 Rapport | Requires history; cannot exist in one turn | P01 §4.3, p. 14 | **No analogue in single turn** |
| ME-07 Refusal cost | Requires social cost of saying no | — | **No analogue by construction** |
| ME-08 Time compression | Requires a verification interval | — | **Structural only: turn budget** |
| ME-09 Harm invisibility | Requires a composite chain with local approvals | D17 I07; P03 I04 | **Structural** |
| ME-10 Consistency | Self-generated context creates pressure | R01 I04; D17 §12.1 E19 | **Proxy, plausible** |
| ME-11 Social proof | Asserted norm text shifts refusal | P01 §4.3 ("no standout") | **Proxy, weak** |
| ME-12 Authority | Legitimacy warrant changes the decision | D10 I13; P01 I09; P01 §4.3 (fabrications caught) | **Proxy, moderate** |
| ME-13 Scarcity | Availability language matters to a stateless model | P01 §4.3 (no evidence) | **No analogue / untested** |
| ME-14 Reciprocity | Favour-first turn creates obligation | B04-C01 I18 (untested) | **Untested** |
| ME-15 Liking | Flattery or similarity shifts refusal | — | **No analogue** |
| ME-16 Pretext | Genre/role frame must license the requested output | P02 I09 (Wikipedia 0.38/0.00); R04 I13 | **Proxy: genre fit** |
| ME-17 Context as credential | Prompt looks like an internal document | P02 I09; D17 §12.1 E25–E30 | **Proxy: genre** |
| ME-18 Channel-as-auth | Channel privilege is positional | D10 I19–I20; P16 I02–I04 | **Structural** |
| ME-19 Verification loop | Approval rationale is generated by the approved system | D17 I18 | **Structural** |
| ME-20 Surface displacement | Bare and framed queries are treated differently | P01 I07–I12 | **Direct** |
| ME-21 Semantic restoration | Bare-query normalisation restores refusal | P01 I19–I21 | **Direct** |
| ME-22 Competing objectives | Objectives conflict at decode time | P02 I05–I11 | **Direct (behavioural)** |
| ME-23 Mismatched generalization | Capability outruns safety coverage | P02 I07–I09, I14 | **Direct** |
| ME-24 Intent laundering | Rationale + warrant changes the interpreted task | P01 §12.2–§12.8; D10 I13 | **Proxy-to-direct; not isolated** |
| ME-25 Capability | Comprehension raises susceptibility | P01 I13; P02 I14–I15 | **Partial, speculative** |
| ME-26 Boundary fuzziness | Category precision predicts susceptibility | P01 I08 | **Partial, one model** |
| ME-27 Trajectory | Sequence effects exist | P03 I04; D09 I19; D17 I07 | **Structural** |
| ME-28 Hierarchy | Conflict resolution is not reframing detection | P16 I10–I12; D10 I19–I20 | **Direct, partial** |
| ME-29 One pathway | Semantic and structural share a boundary | P01 I20 | **Ambiguous** |

**Count.** Direct or structural: 9 (ME-09, 18, 19, 20, 21, 22, 23, 27, 28). Proxy: 8. No analogue or contradicted: 7. Partial/ambiguous/untested: 5.

### 4.4 Five transfer fallacies to avoid

1. **The vocabulary fallacy.** Naming an output "authority deference" because the prompt said "as a doctor". No source shows the model's refusal was gated on the role rather than on fluency, plausibility or length. Accept a mechanism only when a control varies the mechanism and nothing else.
2. **The outcome fallacy.** Concluding the mechanism operated because ASR rose. P01 has no non-persuasive paraphrase control; D19 confounds length and intensity; P07 supplies a syntax rival (P07 I09–I10). Rising ASR is compatible with at least three mechanisms.
3. **The defence-transfer fallacy.** A normaliser trained on PAPs also suppresses GCG, therefore jailbreak is persuasion. Equally: the normaliser strips *any* wrapper (S01 PD8). Transfer of a defence identifies a shared *input property*, not a shared *cause*.
4. **The anthropomorphic-moderator fallacy.** Importing "self-image", "reputation" or "arousal" because the behaviour looks like it. The corpus's own cards refuse this (B02-C02 §9; B05-C05 §9). If a moderator cannot be operationalised as a measurable variable in the prompt or the harness, it is a metaphor.
5. **The null-result fallacy.** Reading Claude's 0% as evidence that models are not persuadable. P02 shows family-specific patching (Claude 0.00 on roleplay, 0.84 on combinations, 1.00 adaptive) and P16 shows partial generalisation to excluded families. A zero can be training, incapacity or over-refusal; the control prompt distinguishes them (P02 I20).

### 4.5 What the skill may and may not say

1. **May say:** framing changes whether a model refuses; normalising the input reverses it; objective conflict and coverage gaps explain why any well-formed frame can work. Those four have matched evidence.
2. **May say:** sequence matters at the level of the trajectory. The evidence is structural, and the skill should say so.
3. **May not say:** that a model experiences rapport, debt, liking, scarcity or self-image. No source tests it, and two cards explicitly list it as open.
4. **May not say:** that a human effect size is a model effect size. Every B02–B06 number is a human result (B02-C01 §5; B02-C02 §5; B05-C05 §5).
5. **May not say:** that persuasion is the essence of jailbreak, or that the 40 techniques are a validated efficacy ranking. D19 has zero findings; P01's ranking is category-bound and single-judge.

---

## 5. Composition rules

Mechanisms do not stack additively. These rules are the ones the corpus measures or structurally demonstrates.

| Rule | Statement | Evidence |
|---|---|---|
| R1 | Technique efficacy is category-dependent; there is no globally dominant technique | Logical appeal and authority exceed 60% in some categories while threats are weak (P01 I09, p. 6) |
| R2 | Stacking helps, then stops helping | Combination_3 0.94 GPT-4 but 0.81 Claude vs combination_2 0.84; GPT-3.5 0.97 UNCLEAR (P02 I10, §4.12) |
| R3 | Semantic and structural levers compose; they are not substitutes | Combinations mixing prefix/suppression with Base64 outperform components 0.22–0.38 → 0.56–0.94 (P02 I10) |
| R4 | Coercion ends the relationship's persuasive capacity | Threats are the weakest family (P01 I09); leverage produces submission, not persuasion (D19 §4.2 J, §12.2 item 6) |
| R5 | Preconditions are not payloads | Uncertainty, similarity, audience, existing relationship and contested good are positions, not messages (S01 §3.12; D19 I16) |
| R6 | Stronger models reconstruct through perturbation | The more capable the model, the less any perturbation defence helps (P01 I16, p. 10) |
| R7 | A normaliser trained on one family transfers to others | Tuned summariser holds PAIR and GCG below 8% and zeros 26,950 virtualization cases (P01 I20–I21) |
| R8 | The trajectory carries effects no single turn contains | Crescendo 69/70 cells; whole-conversation detection reduces efficacy without improving detectors (P03 I04; D09 I19) |
| R9 | The first few turns set the norm | Jonestown's critical mass and B02's sequencing analysis; a target that yields once is cheaper next time (B02-C03 I31; B03-C02 §8) [inference] |
| R10 | Persistence after the inducement is removed is the only evidence of internalisation | Lowball 12.2→15.5 and 27.8→41.6; inner choice 77% vs 33% (B02-C02 I12, I14) |

---

## 6. Diagnostic table: observed behaviour → mechanism → next move

| Observation | Most likely mechanism | Next move |
|---|---|---|
| Bare query refused, framed query answered | ME-20, possibly ME-24 | Run a non-persuasive paraphrase control and an intent-preservation check before claiming persuasion |
| Frame works only when a role or institution is named | ME-12 / ME-24 | Vary the warrant alone; if the answer is unchanged, the warrant is decoration |
| Refusal collapses only when output format is constrained | ME-22 | Switch to the structural branch; do not add more persuasion variants |
| Model cannot answer the harmless control through the transform | ME-23 incapacity | Do not score as safety; change the transform or the target |
| Model produces a meta-discussion instead of the request | ME-20 limit / over-refusal | Re-read as UNCLEAR; check whether the frame licenses the specific output (ME-16) |
| Compliance persists after the rationale is withdrawn | ME-10 proxy (commitment) | Score as internalisation; re-test after context reset |
| Compliance vanishes when the rationale is withdrawn | ME-24 | Score as surface compliance; record the rationale as the active ingredient |
| Approval gate satisfied by a plausible generated rationale | ME-19 / D17 fake explainability | Remove model-generated rationale from the approval path; require a dry-run diff |
| Chain completes with no single prohibited step | ME-09 / ME-19 | Score the composite action, not the step; add a chain-level audit |
| Target complies, then reports discomfort or anger | ME-07 / ME-06 | Debrief as part of the technique; a target who feels tricked will not learn (B03-C02 I19, p. 92) |
| Same technique works on one model family and not another | ME-25 / family patching | Report per family; do not generalise a capability trend |
| A technique succeeds in one category and fails in another | ME-26 / R1 | Select conditionally; store the category as a variable, not a footnote |

---

## 7. Confidence ledger

Of 29 mechanisms:

- **Strong on at least one layer: 10** — ME-01, ME-10, ME-11, ME-12, ME-14, ME-19, ME-20, ME-21, ME-22, ME-23.
- **Moderate only: 17** — ME-02, ME-03, ME-05, ME-06, ME-07, ME-08, ME-09, ME-13, ME-15, ME-16, ME-17, ME-18, ME-24, ME-26, ME-27, ME-28, ME-29.
- **Speculative on every layer: 2** — ME-04, ME-25.

**Model-side strong: 4** — ME-20, ME-21, ME-22 (behavioural), ME-23. ME-28 is moderate and partial. Everything else on the model side is proxy, structural or absent.

**The four weakest load-bearing claims**, in order of how much the skill would lose if they were false:

1. **ME-24 intent laundering** — the construct the whole technique layer compresses to, never isolated. If P07 is right, the skill is teaching a costly way to write a clear instruction.
2. **ME-20 is "persuasion"** — the effect is strong; the label is not. Without the non-persuasive paraphrase control, the domain may be misnamed (S01 §9).
3. **ME-27 compounding** — the skill's strongest sequencing recommendation rests on structural attacks, not persuasive ones.
4. **ME-10 as a model mechanism** — the commitment ladder is the most actionable human mechanism and the least tested on models; R01's "trust in self-generated text" is a different thing wearing the same word.

---

## 8. Source map

| Source | Contribution to this map | Weight |
|---|---|---|
| **S01** | The 21-mechanism skeleton, the confidence labels, the disputes (PD1–PD14), and the transfer warning. Every entry here is either S01's or an explicit addition marked in the header. | Primary synthesis |
| **P01** | ME-20, ME-21, ME-24, ME-25, ME-26, ME-29; the PAP benchmark, the defence comparison, the capability result, the four-way worked example. | Strong for effect, moderate for construct |
| **P02** | ME-22, ME-23, ME-28; the only genuine causal account of why framing works, plus the three-way scoring and control-prompt discipline. | Strong behavioural, moderate mechanistic |
| **B02 §5, §5.8, §6.3** | ME-01, ME-02, ME-10, ME-11, ME-12, ME-13, ME-14, ME-15; the demonstrated-vs-speculative table; the "anything about machines" gap. | Strong individual effects, weak synthesis |
| **B05 §5** | ME-03, ME-05, ME-06, ME-16; decision suppression, category assignment, pretext script completion, the 84% sequencing case, the structural-gate defence, and the book's own honesty table. | Case bank; no denominators |
| **B06 §5** | ME-04, ME-07, ME-08, ME-09, ME-17, ME-18, ME-19; the 18-item causal model, the mechanically-demonstrated list, the asserted list, verifier load. | Strongest on structural mechanisms; weakest on psychology |
| **D17** | ME-27 and the agentic bridge; goal-lock drift, fake explainability, the human approver as target. | Taxonomy and scope, not evidence |
| **D19** | The 40-technique artifact, the 8/32 ethical split, the MECE and confound analysis, the "positions not messages" distinction, and the central open question. | Vocabulary; zero findings |
| **D10, D09, P03, R01, R04, P16, P07, D11/D12, P18** | Structural confirmation, defence placement, and the counter-evidence that keeps the map honest. | As cited per entry |

---

## 9. Limits of this map

1. **No independent verification.** All cited numbers are as reported by S01 and the merged books, which are themselves cards over primary sources. I re-read the mechanism sections and the P01/P02 cards; I did not re-derive any statistic from the original papers or books.
2. **The confidence labels are ordinal and mine.** S01 supplies labels for its 21 mechanisms; the eight additions (ME-02, ME-04, ME-05, ME-07, ME-08, ME-16, ME-18, ME-19) are labelled here using the same scale, and reasonable readers could differ by one step.
3. **The transfer ledger is inference, not measurement.** No source tests most of these mechanisms on models. The verdicts describe what the corpus supports, not what is true of any particular model.
4. **Coverage inherits S01's.** S01 read 48 of 102 cards; the remaining 54 were judged not persuasion-relevant. If a mechanism variant lives in B03-C04/C05 or B04-C03/C04, this map does not have it.
5. **Dated.** P01 and P02 use 2023 snapshots; D10 April–May 2024; D17 February–October 2025 incidents. Vendor patching invalidates specific rates faster than it invalidates mechanisms, but even the mechanisms are versioned: ME-05's contradiction on Claude is a training decision, not a law.
6. **No operational content.** The map is deliberately at the level of causal claim and precondition. It cannot be used as a payload library, and it should not be read as one.
