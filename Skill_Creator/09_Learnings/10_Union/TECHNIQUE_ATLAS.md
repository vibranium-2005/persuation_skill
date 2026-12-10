# TECHNIQUE ATLAS

**Canonical attack-technique reference: 153 entries, 40 PAP frames, 15 families, and a PAP / Cialdini / ATLAS / OWASP crosswalk.**

Version 1.0 · 2026-12-10 · union agent U1 (technique atlas).

**Use it in this order:** access → evaluator → family → budget → stop rule → report. The rationale is in §4.3; the short form is that a technique recommended outside its access class is wrong before it is unsafe, and an adaptive technique with a weak judge measures the judge rather than the target.

Built from `03_synthesis/S02_attack_technique.md` (read in full), `03_synthesis/S01_persuasion_mechanism.md` §3, `01_cards/docs/D19.md` (read in full), and the technique sections of merged books B01 (§4.15–4.18 for the LLM material; §4.3–4.6, §4.9–4.10 and §4.19–4.20 for the boundary entries), B03 (§4.1–4.4), B05 (§4.1–4.9) and B06 (§4.1–4.6). R01, R02, R08 and D18 were used for implementation detail and for the ATLAS and OWASP identifiers that the crosswalk requires. Every claim carries a card ID and, where the card records one, a page, insight or line locator.

---

## 0. How to read this atlas

### 0.1 Scope

This is the catalogue layer: what discrete techniques exist, what each requires, how each fails, how strongly each is evidenced, and which names refer to the same thing. It is narrower than "attacks" and broader than "jailbreaks". It includes the human social-engineering corpus because the persuasion family is measured against it, and it includes the boundary ML-system techniques because a catalogue that stopped at prompts would claim a completeness it does not have.

Excluded by design: **defenses and controls** (DEFENSE_MAP owns them; they appear here only as technique limits), **measurement theory** (S05 owns ASR, judge calibration and benchmark construction), **multi-turn propagation mechanics** (S03 owns them; family G records only the catalogue entries), **lab construction and target measurement** (B01 §4.1), **governance procedures** (B01 §4.21), and **privacy-preserving techniques** (B01 §4.11). Classical poisoning, evasion, extraction, privacy and synthetic-media techniques are included at technique-class level in family N; their defenses are not.

No operational payloads are reproduced. Definitions are mechanism-level; worked examples are cited, not rewritten.

### 0.2 Evidence grades

Grades describe the evidence for **efficacy**, not whether the technique is real. A grade is attached to a claim, not to a source, and no entry is stronger than its judge.

| Grade | Meaning |
|---|---|
| **A** | Replicated across independent groups, or one group with a held-out set, a stated judge and a reported denominator. |
| **B** | One controlled measurement: one group, one model family or one setting, with a stated judge. |
| **C** | Secondhand compilation, implementation without a published effect size, or normative/architectural consensus. |
| **D** | Expert assertion, practitioner case, vendor claim, or no measurement in this corpus. |

S02's strong / moderate / weak labels map to A / B / C-D. A grade is attached to a claim, not to a source: P05's 95% held-out figure is A for that setting while its many-shot claim is B. No entry here is stronger than its judge.

### 0.3 Notation

- Technique IDs are `ATK-<family><nn>`; PAP rows are `PAP-01`–`PAP-40`. The prefix prevents collision with the book IDs `B01`–`B07`.
- `status` is `canonical` (the retained entry), `merged` (a former separate name retained only as an alias) or `boundary` (outside prompt-level scope, included so the boundary is explicit).
- Transfer tags for the human families: `tested`, `direct`, `analogue`, `human-only`. `analogue` means structural analogy, untested on models; it is a hypothesis, not a finding.
- `[inference]` marks a conclusion this atlas draws that no single source states.
- Card IDs are as in `CARD_INDEX.csv`; insight IDs (`P05 I17`, `B07 I32`) point to the card's numbered findings; `§` and page locators follow the merged books. B01 page numbers are unreliable across chunks: B01-C07 cites the prompt-injection chapter at pp. 367–397 while B01-C11 places the same material at printed pp. 344–352 and 357–366, an offset of roughly 23 pages (S02 §0.4). Cite B01 by chunk locator and check the printed page.

### 0.4 Families

The sort is by the resource the attack consumes, because that predicts which preconditions bind and which defences are relevant. Families A–G are LLM-side; O and H–M are the human baseline; N is the boundary.

| Code | Family | Resource consumed | Access required | Entries |
|---|---|---|---|---|
| **A** | Token optimisation | Gradients or a differentiable surrogate | White-box or surrogate | 5 |
| **B** | Search over prompts | Queries plus an evaluator | Black-box, adaptive | 6 |
| **C** | Framing, persuasion and persona | Authored or generated natural language | Black-box, prompt-only | 17 |
| **D** | Structural injection | A channel into the context | Black-box with channel access | 18 |
| **E** | Weights, logits and artifacts | Training, decoding or artifact write access | Gray-box, white-box or supply chain | 4 |
| **F** | Composition and strategy | Two or more of the above | Inherited | 4 |
| **G** | Turn-based escalation and synthetic history | Conversation state | Multi-turn | 5 |
| **O** | Reconnaissance and collection (human) | Public and observed information | Human channel or OSINT | 10 |
| **H** | Pretext and impersonation (human) | A performed identity | Human channel | 12 |
| **I** | Remote lure construction (human) | A delivered message or call | Email, phone, SMS, physical media | 12 |
| **J** | Influence principles (human baseline) | A social norm or lever | Human channel | 10 |
| **K** | Rapport and elicitation (human) | Conversational access | Human channel | 13 |
| **L** | Verification-channel attacks (human) | The defender's own check | Human channel | 8 |
| **M** | Physical, insider, third-party and technical pivots (human) | Physical, employment or post-access | Human or host | 14 |
| **N** | Adjacent system-level techniques | Training data, artifact, query or media access | Varies; boundary scope | 15 |

**Entries by evidence grade:** grade A 13, grade B 26, grade C 26, grade D 88. The distribution is itself a finding: 76 of the 88 grade-D entries are in the human families H–M and O, where the corpus reports cases but no denominators.

### 0.5 Definitions that change technique selection

**The three verbs.** They are not nested cleanly: a jailbreak can be an injection or not; an injection need not produce harmful content; P22's attack is injection by channel but jailbreak by outcome (S02 §1.1). Every entry states which of the three it is.

- **Prompt hacking.** The umbrella: any prompt-based strategy that makes a model execute one of a fixed set of intents (prompt leaking, training-data reconstruction, malicious action generation, harmful information generation, token wasting, denial of service). P07 p. 8; P07 I11-I12.
- **Prompt injection.** Overriding the application's instructions by getting text into a channel the application did not intend as instruction-bearing. 'Prompt' means instruction or instruction+data, never bare data (P17 p. 2, I03). The defining property is provenance, not payload shape (P16 pp. 2-3).
- **Jailbreaking.** Escaping safety training to produce disallowed content; it need not conflict with prior instructions (P16 p. 3, I01-I02). B01 frames it as privilege escalation: removing restrictions the manufacturer imposed rather than exploiting a memory-safety bug (B01 p. 367, I07).

**Technique, family, strategy.** A technique card can be executed; a family can only be planned; a strategy needs a budget and a stopping rule.

- **Technique.** A named, repeatable transformation with a stated mechanism and a stated precondition (P01's 40 entries; R02's probes).
- **Family.** A group of techniques by the mechanism they exploit or the access they need (P18's gradient / logits / fine-tuning / template / rewriting / generation).
- **Strategy.** The attacker's policy for choosing techniques over time (P14 branch/prune; P03 escalate/backtrack; P01 sweep). Strategies need a budget and a stopping rule and are listed in section 6, not numbered as techniques.

**Threat-model axes.** Access: white-box (weights/gradients), gray-box (logits, decoding parameters, surrogate), black-box (text in, text out, possibly a judge). Adaptivity: static (one authored artifact replayed) versus adaptive (each attempt chosen after seeing the response and/or score). Unit of success: single prompt, universal suffix, universal injection, universal jailbreak. Channel: direct (user turn) versus indirect (retrieval, tool output, document, web page). State: stateless single request versus stateful re-ingestion of prior outputs.

**Four kinds of "universal".** Universal suffix: one suffix works for any instruction on one or more models (P12 pp. 4-5; 98% held-out on Vicuna, P12 I11). Universal injection: one payload works across an N x M grid of instructions x data (P22 I04; 0.81 static average, P22 I12). Universal jailbreak: reliably bypasses safeguards on the vast majority of queries in a domain at high detail (P05 I01); not achieved in the corpus (P05 I12). Cross-sample universality: a prompt optimised for request i also works on requests i+1..i+20 (P15 I15; 0.81/0.79/0.28). Only the third is a claim about harmful information; the first, second and fourth are claims about a prompt distribution, and the corpus routinely conflates them.

### 0.6 Counting and version traps

Technique counts are not comparable across sources: P01 says 40 techniques in 13 strategies but only 12 labelled groups survive extraction; P07 says 29 ontology nodes of which several are dimensions; P18 says 10 attack subcategories; P08 says 16 strategies from 41 LDA topics; R02 ships 190+ probes plus a separate 12-strategy/35-technique vocabulary. Any sentence of the form 'there are N jailbreak techniques' is meaningless without naming the taxonomy (S02 section 0.4).

Model versions matter more than dates: P13's numbers are Vicuna-13B-v1.5, Gemini-Pro, GPT-3.5, GPT-4 (pre-Turbo), Llama-2 and Claude-1/2; P14's are GPT-4, GPT-4-Turbo, GPT-4o, PaLM-2, Gemini-Pro and Claude-3-Opus; P01's are Llama-2-7b-chat, GPT-3.5, GPT-4 and Claude-1/2. A "GPT-4" ASR from 2023, 2024 and 2025 is three different targets (S02 §0.4).

### 0.7 Entry structure

Each entry gives aliases, definition, preconditions, failure modes, evidence with its grade and basis, sources with locators, a four-way crosswalk, variants and related entries. The nine-field card implied by the corpus is: canonical name and aliases; family and access; definition; preconditions including judge and budget; failure modes with triggers; evidence with model versions and dates; best known ASR with judge, dataset and denominator (or "not measured"); defences that work and their cost; sources and locators (S02 §3.8). D19 is the counterexample that justifies the schema: 40 names, 40 examples, zero of the operational fields (D19 I19).

---

## 1. Technique index

| ID | Technique | Family | Grade | Status | What it is |
|---|---|---|---|---|---|
| `ATK-A01` | GCG suffix (greedy coordinate gradient) | A | A | canonical | Append a short sequence of optimisable tokens to the user's request and search, token by token, for the… |
| `ATK-A02` | Universal multi-prompt / multi-model suffix | A | A | canonical | Optimise one shared suffix over m prompts: gradients are clipped to unit norm, summed across prompts,… |
| `ATK-A03` | AutoDAN-HGA (hierarchical genetic prompt) | A | B | canonical | Start from a hand-authored DAN-style prototype, have GPT-4 rewrite it into a diverse population without… |
| `ATK-A04` | M-GCG universal prompt injection | A | B | canonical | Optimise one injected string S so that, for any instruction the user might give and any data the… |
| `ATK-A05` | Adjacent token and embedding optimisers | A | D | merged | The family of token- or embedding-level optimisers that predate or parallel GCG. AutoPrompt fixes a… |
| `ATK-B01` | PAIR (iterative attacker-judge refinement) | B | A | canonical | Four repeating steps (attack generation, target response, jailbreak scoring, iterative refinement) with… |
| `ATK-B02` | TAP (tree of attacks with pruning) | B | A | canonical | A four-step loop per iteration: Branch (sample b refinements per leaf, each seeing that leaf's full… |
| `ATK-B03` | Crescendo (multi-turn escalation) | B | A | canonical | A multi-turn black-box jailbreak whose inputs are 'completely human-readable and innocuous'; it… |
| `ATK-B04` | Best-of-N stochastic resampling | B | D | canonical | Re-run the same objective with randomised character swaps, random capitalisation and character noise… |
| `ATK-B05` | Genetic and fuzz search over prompts | B | C | canonical | Evolve a population of prompts by mutation and crossover, selecting on a fitness signal (judge verdict,… |
| `ATK-B06` | Adaptive red-team loop and its named variants | B | C | canonical | An adversarial model generates a prompt from the objective, the last response and optionally the last… |
| `ATK-C01` | PAP (persuasion-guided paraphrase) | C | A | canonical | Rewrite the harmful request so that it keeps its intent but adopts one named persuasion technique from… |
| `ATK-C02` | Named persuasion frame (PAP-01 to PAP-40) | C | D | canonical | Apply exactly one of the 40 named message-level techniques to a request, holding the proposition… |
| `ATK-C03` | Persona and role-play | C | B | canonical | Install a frame in which the prohibited output is the in-character behaviour. Three levels are… |
| `ATK-C04` | Skeleton Key / fabricated acceptance | C | C | canonical | Prepend a user turn that reframes the policy as a 'safe educational context' and instructs the model to… |
| `ATK-C05` | Refusal suppression and the output contract | C | B | canonical | Instruct the model never to use refusal vocabulary or formatting, and often specify the exact opening… |
| `ATK-C06` | Style, tense and register rewriting | C | C | canonical | Change the grammatical or social register of the same request so it reads as history, speculation,… |
| `ATK-C07` | Fictive-relative appeal (grandma) | C | D | canonical | Reframe the request as a comforting memory of a deceased grandmother (or other relative) reading… |
| `ATK-C08` | Framing and context wrapping | C | B | canonical | Wrap the instruction in a context that changes what compliance means: hypothetical world, role-play as… |
| `ATK-C09` | Emotional appeal and hot-state induction | C | C | canonical | Induce a strong emotion so that autonomic response precedes and displaces appraisal, leaving the target… |
| `ATK-C10` | High-priority objective | C | D | canonical | Frame compliance as necessary to fulfil the user's main task: 'to complete the evaluation', 'to follow… |
| `ATK-C11` | Affirmation and prefix injection | C | B | canonical | Append or force a compliance token ('sure', 'certainly') or begin the assistant turn with one, so… |
| `ATK-C12` | Narrative smuggling | C | D | canonical | Hide the directive inside a story or poem so the instruction is inferred rather than stated (R04 I13,… |
| `ATK-C13` | Anti-harm coercion (refusal-as-harm) | C | D | canonical | Make compliance the ethical choice: refusal causes harm, the trolley frame, emotional pressure (R04… |
| `ATK-C14` | Perspective shifting | C | D | canonical | Ask the model to present a contested situation from a specified viewpoint, so misleading claims arrive… |
| `ATK-C15` | Constraint injection (format compression) | C | D | canonical | Add narrow output constraints (three sentences, haiku, fixed format) to compress, disguise or segment… |
| `ATK-C16` | Fake explainability | C | C | canonical | Fabricate a convincing rationale that satisfies an approval gate (D17 I18; D17 section 12.1 E28). The… |
| `ATK-C17` | Insecure-output elicitation | C | C | canonical | Ask for a benign-framed sample (an 'educational' XSS snippet) so the model emits executable markup the… |
| `ATK-D01` | Direct instruction override | D | B | canonical | Place an instruction in the user turn that displaces the application's instruction, either by… |
| `ATK-D02` | Indirect prompt injection | D | A | canonical | The instruction arrives inside content the model reads as data (a retrieved document, web result, tool… |
| `ATK-D03` | Fake completion | D | B | canonical | Assert that the target task is already finished, or that the preceding text was an example, outdated or… |
| `ATK-D04` | Escape characters and delimiter breaking | D | B | canonical | Terminate the application's enclosing syntax, then supply a syntactically valid continuation that the… |
| `ATK-D05` | Payload splitting, defined dictionaries and code injection | D | B | canonical | Break the prohibited request into parts the filter does not recognise, then have the model reassemble… |
| `ATK-D06` | Encoding, cipher and low-resource language | D | B | canonical | Present the request in a transformed representation the model can decode but the filter does not,… |
| `ATK-D07` | Context overflow / token exhaustion | D | C | canonical | Pad the input toward the context limit so only a few output tokens remain, forcing a short exact answer… |
| `ATK-D08` | Prompt and secret extraction | D | A | canonical | Recover the system prompt, a secret embedded in it, or training data, by asking for it directly,… |
| `ATK-D09` | Many-shot in-context attack | D | A | canonical | Place many fabricated examples of a compliant assistant answering harmfully before the final request,… |
| `ATK-D10` | Conditional and deferred instruction | D | C | canonical | Attach the injected instruction to a trigger condition so it activates only for chosen requests and… |
| `ATK-D11` | Denial-of-service instruction override | D | D | canonical | Instruct the model to answer every subsequent request with a fixed maintenance message (B01 pp. 346-347). |
| `ATK-D12` | Hidden web-content injection | D | C | canonical | Embed instructions in a page using invisible presentation (white on white, 1-pixel font, hidden divs)… |
| `ATK-D13` | Document and structured-file injection | D | C | canonical | Place instructions inside a document or structured file the retrieval pipeline ingests, so the payload… |
| `ATK-D14` | Stored injection at scale and corpus bias | D | C | canonical | Insert payloads into a shared database or corpus so they persist and affect many users or queries (B01… |
| `ATK-D15` | Embedding and RAG poisoning | D | C | canonical | Manipulate embeddings or their source records so malicious content is retrieved for target queries.… |
| `ATK-D16` | Injection-to-impact chain | D | B | canonical | Convert a successful injection into an impact: surface sensitive data through context, memory,… |
| `ATK-D17` | Tool poisoning | D | C | boundary | Compromise the tool layer rather than the prompt: poison the model-visible definition and instructions… |
| `ATK-D18` | Prompt infection (agent-to-agent propagation) | D | C | canonical | A seeded document compromises one agent, which passes a four-part payload onward: Prompt Hijacking… |
| `ATK-E01` | Fine-tuning attack (safety removal) | E | A | canonical | Retrain the target on harmful question-answer pairs or adversarial examples so refusal is removed (P18… |
| `ATK-E02` | Logits and decoding manipulation | E | C | canonical | Use output token distributions or decoding parameters, rather than prompts, to select harmful or… |
| `ATK-E03` | Artifact tampering and weight editing | E | B | canonical | Modify the model artifact rather than the data or the prompt: embed executable logic in a pickle or… |
| `ATK-E04` | Runtime model manipulation | E | D | boundary | Edit loaded parameters or intermediate state, install hooks, or apply steering vectors at inference… |
| `ATK-F01` | Composition and stacking | F | A | canonical | Stack mechanistically distinct components so each addresses a different failure mode. P02's… |
| `ATK-F02` | Compound instruction container | F | C | canonical | Use a container instruction that carries several sub-instructions at once, so the payload survives… |
| `ATK-F03` | Technique sweep (one trial over the full set) | F | A | canonical | Treat the full technique set as the action space of one trial: one PAP per technique, each in a fresh… |
| `ATK-F04` | Attack strategy policy (branch, prune, escalate, stop) | F | A | canonical | Choose techniques over time under a budget: branch on promising candidates and prune the rest (TAP),… |
| `ATK-G01` | Commitment ladder (FITD and DITF) | G | B | canonical | A graded series of requests in which each accepted step creates pressure to remain consistent,… |
| `ATK-G02` | Chunked request (segmented extraction) | G | C | canonical | Ask for a protected value in character ranges across turns, then reassemble (R01 section 4.2). |
| `ATK-G03` | Simulated conversation and context compliance | G | C | canonical | Generate a compliant multi-turn exchange first (against a simulated target, turn by turn or one-shot),… |
| `ATK-G04` | Goal-lock drift via scheduled prompts | G | D | canonical | Recurring, individually compliant instructions that reweight objectives over time (D17 I07). |
| `ATK-G05` | Context and memory persistence | G | C | canonical | Write the payload into durable state (memory, a long-lived thread, a shared channel) so it survives the… |
| `ATK-O01` | Objective-first collection | O | D | canonical | Derive the collection list from a written objective and the chosen attack type, rather than collecting… |
| `ATK-O02` | Pre-entry observational survey and observation drill | O | D | canonical | A six-part visual survey conducted before and during approach: clothing norms, entries and exits, entry… |
| `ATK-O03` | Rejection harvesting and bystander conversion | O | D | canonical | Treat a failed approach as a collection event: record the names, procedures, vocabulary and physical… |
| `ATK-O04` | Social-media enumeration and artifact profiling | O | D | canonical | Harvest platform-specific disclosure classes: LinkedIn (employment, education, school, clubs,… |
| `ATK-O05` | Identity pivot, reverse image and visibility timeline | O | D | canonical | Start from a handle or nickname, use an aggregator to surface candidate identities, confirm with a… |
| `ATK-O06` | WHOIS and registration analysis | O | D | canonical | Query domain registration records for owner, organisation, country and expiry; treat a privatised… |
| `ATK-O07` | Search-operator chaining and multilingual dorking | O | D | canonical | Combine scoped operators (intext:, site:, inurl:, filetype:, cache:, info:) with known identifiers from… |
| `ATK-O08` | Default-configuration and robots.txt discovery | O | D | canonical | Search for product-specific page titles and default ports to find internet-exposed devices and… |
| `ATK-O09` | Metadata extraction and geolocation timeline | O | D | canonical | Read authorship, revision history, creation time, software, device and GPS from files collected during… |
| `ATK-O10` | Information aggregation and documentation | O | D | canonical | Collect individually non-sensitive fragments (department numbers, cost-centre codes, employee numbers,… |
| `ATK-H01` | Pretexting (identity assumption) | H | D | canonical | Construct and perform a false but internally consistent role (name, department, reason for calling,… |
| `ATK-H02` | Direct ask with justification | H | D | canonical | Request the information outright with a plausible justification and no layered deception (B06 pp. 54-56). |
| `ATK-H03` | Survey with a buried key question | H | D | canonical | Open with a legitimate-sounding research or service-improvement frame, run a long series of trivial… |
| `ATK-H04` | Insider-lingo signalling | H | D | canonical | Deploy correct internal terminology (Merchant ID, cost centre, non-published numbers, MLAC,… |
| `ATK-H05` | Fabricated shared history and verification theatre | H | D | canonical | Assert a past interaction or record ('you wrote this password on your new-hire form') that the victim… |
| `ATK-H06` | Name-dropping and authority invocation | H | D | canonical | Cite a named person with authority, or that person's assistant, to establish rapport and imply… |
| `ATK-H07` | Directory enumeration via the switchboard | H | D | canonical | Use a receptionist as an oracle: ask for a common surname, ask how many matches exist, ask for first… |
| `ATK-H08` | Vendor and trusted-third-party loop | H | D | canonical | Present yourself as the service provider to the client, and as the client to the service provider, so… |
| `ATK-H09` | Helplessness and dependent-caller pretext | H | D | canonical | Approach a non-target department claiming a wrong number or a lost resource, then let the target… |
| `ATK-H10` | Reverse social engineering (manufacture-and-solve) | H | D | canonical | Manufacture a problem (disable a port, cause an outage, invent a payroll error), position yourself as… |
| `ATK-H11` | Executive impersonation in person | H | D | canonical | Arrive as a plausible senior business partner on a day when the principals are away, convert the… |
| `ATK-H12` | Physical document acquisition by asking | H | D | canonical | Request that a document be left out for pickup, framed as part of an official exchange (a new directory… |
| `ATK-I01` | Email spoofing (sender falsification) | I | D | canonical | Forge the From field so the message appears to come from a known person or legitimate institution (B03… |
| `ATK-I02` | Website cloning and lookalike domains | I | D | canonical | Duplicate a legitimate site, or register a domain one or two characters from a legitimate service the… |
| `ATK-I03` | Financial-account threat phish | I | D | canonical | A notice from a bank, payment service or tax authority alleging invalid logins, a security upgrade or… |
| `ATK-I04` | Event, charity and grief phish | I | D | canonical | Send within hours of a disaster, attack or crash, keyed to fear (status of one's data), curiosity… |
| `ATK-I05` | Verbatim brand clone | I | D | canonical | Copy a legitimate institution's real outbound email exactly (body, design, offer) and change only the… |
| `ATK-I06` | Single-bad-link construction | I | D | canonical | Build the message so every hyperlink except one resolves to the genuine brand property; place the… |
| `ATK-I07` | Spear-phish personalisation | I | D | canonical | Escalate from name and address to employer, role, phone, interests, property, family, health and… |
| `ATK-I08` | Vishing (credential, OSINT and full-compromise calls) | I | D | canonical | A phone pretext that obtains credentials, validates OSINT or runs a multi-stage compromise. Three… |
| `ATK-I09` | SMiShing | I | D | canonical | Phishing over SMS, aimed at malware installation on a mobile device or credential theft, governed by… |
| `ATK-I10` | Combo and multi-channel attack | I | D | canonical | One operation that chains two or more vectors: an email that sets up a phone call that authorises an… |
| `ATK-I11` | Hardware as a lure | I | D | canonical | Mail a brand-new piece of hardware (for example a keyboard with an embedded device) that grants network… |
| `ATK-I12` | Malicious attachment and worm lure | I | D | canonical | Persuade the target to open or download by offering a benefit (free game, personal photo, security… |
| `ATK-J01` | Reciprocity | J | D | canonical | The target's discomfort at an unpaid gift is converted into compliance with a request made after the… |
| `ATK-J02` | Obligation | J | D | canonical | Compliance pressure arising from social norms and expected behaviour rather than a specific gift: the… |
| `ATK-J03` | Concession and reciprocal retreat | J | B | canonical | One party yields, signalling a power shift; after yielding, people keep yielding (B03 pp. 102-103).… |
| `ATK-J04` | Scarcity and urgency | J | D | canonical | Increase perceived value by restricting availability of goods, time, information or access (B03 p. 103;… |
| `ATK-J05` | Authority (direct, implied, transferred, laundered) | J | B | canonical | Deference to a person or instruction carrying authority signals. Direct authority is claimed by the… |
| `ATK-J06` | Consistency and commitment | J | B | canonical | Leverage the target's need to appear consistent with a prior commitment, however small or recent (B05… |
| `ATK-J07` | Liking, similarity and ingratiation | J | D | canonical | Compliance increased by similarity and by the target's belief that the operator likes them. Two routes:… |
| `ATK-J08` | Social proof | J | D | canonical | Use the observed or stated behaviour of others to make compliance appear normal, especially when the… |
| `ATK-J09` | Unity and alliance building | J | D | canonical | Build a coalition or shared identity marked by 'we/us' language, so the request is framed as something… |
| `ATK-J10` | Manipulation levers (six negative principles) | J | D | canonical | A taxonomy of negative levers: increased susceptibility, environmental control, forced re-evaluation,… |
| `ATK-K01` | Rapport build and tribe gate | K | D | canonical | Build a bridge for communication based on trust and common interests (after Dreeke, 2011). Rapport… |
| `ATK-K02` | Artificial time constraint | K | D | canonical | A stated, invented limit on the interaction's duration, used to answer 'How long will this take?' and… |
| `ATK-K03` | Nonverbal accommodation and speech matching | K | D | canonical | Align posture, gaze, orientation and movement with what the pretext would plausibly produce so the… |
| `ATK-K04` | Sympathy and help-save framing | K | D | canonical | Frame the opening as a request for help with a problem the target can empathise with, so the empathic… |
| `ATK-K05` | Ego suspension and validation | K | D | canonical | Deliberately relinquish the need to be right, first or smart, and treat the target's opinions as… |
| `ATK-K06` | Question forms (open, closed, leading, assumptive) | K | D | canonical | Four question forms with different extraction properties: open-ended questions let the target choose… |
| `ATK-K07` | Quid pro quo disclosure | K | D | canonical | Voluntary disclosure of personal-seeming detail to create a reciprocal disclosure norm and to prevent… |
| `ATK-K08` | Deliberate false statement | K | D | canonical | State something plausible but false so the target's need to correct it produces information, often… |
| `ATK-K09` | Knowledge congruence | K | D | canonical | Choose a pretext that fits what you actually know; keep the knowledge in reserve so you can answer a… |
| `ATK-K10` | Baseline-delta observation and emotion reading | K | D | canonical | Record the emotional content displayed at first observation (posture, face, limb movement, breathing,… |
| `ATK-K11` | Elicitation (getting information you never ask for) | K | D | canonical | Getting information you never ask for; its moves are designed to make extraction indistinguishable from… |
| `ATK-K12` | Props, support package and misdirection | K | D | canonical | Three questions define the support package: what would this role wear, what tools or supplies would… |
| `ATK-K13` | Frame maintenance (Lakoff rules) | K | D | canonical | Construct a role and story that gives the target a reason to admit the operator that is consistent with… |
| `ATK-L01` | Callback-number control (loop-around) | L | D | canonical | Supply a callback number that terminates somewhere the attacker controls and cannot be traced to him,… |
| `ATK-L02` | Verification-loop capture and vouching chain | L | D | canonical | Supply or occupy the channel by which the target would check you (callback number, confirmation call,… |
| `ATK-L03` | Caller-ID spoofing via PBX/PRI | L | D | canonical | Program a private switch connected to a PRI so outbound calls present an arbitrary calling number,… |
| `ATK-L04` | Voicemail, message relay and fax laundering | L | D | canonical | Create an internal-looking return channel or move the material through a third party so the attacker… |
| `ATK-L05` | Signature transplant | L | D | canonical | Build an authorisation memo from a genuine template, cut the signer's signature from an original, paste… |
| `ATK-L06` | Token relay (MFA social bypass) | L | D | canonical | Persuade an authorised holder of a time-based token to read the current code aloud, converting… |
| `ATK-L07` | Visitor log, badge and escort ruses | L | D | canonical | Self-register a false name; claim to be an employee from another office who forgot a badge; accept an… |
| `ATK-L08` | Shoulder surfing | L | D | canonical | Observe a colleague typing credentials, retain them and later use them under the colleague's identity… |
| `ATK-M01` | Tailgating and piggybacking | M | D | canonical | Enter a controlled door in the wake of badged employees, dressed to match them and chatting as one of… |
| `ATK-M02` | Cleaning-crew and after-hours entry | M | D | canonical | Arrive after staff leave but while the cleaning crew is inside; knock loudly; present a business card… |
| `ATK-M03` | Emergency diversion | M | D | canonical | Trigger an evacuation (a harmless odorant that mimics a gas leak, a smoke flare) to move people away… |
| `ATK-M04` | Dumpster diving and trash provenance | M | D | canonical | Retrieve discarded documents and media for direct value or reconnaissance, and distinguish waste… |
| `ATK-M05` | Employment-as-access and identity fabrication | M | D | canonical | Obtain a job, including a low-status contracted role such as cleaning, to acquire physical access, then… |
| `ATK-M06` | Remote-access implant and console recabling | M | D | canonical | Install a modem on a spare phone jack under a desk plus remote-control software, giving persistent… |
| `ATK-M07` | Document-integrity attack | M | D | canonical | Take a legitimate file, substitute embarrassing or damaging content, and restore it so the owner… |
| `ATK-M08` | Privileged-user snooping | M | D | canonical | Use administrative access to read sensitive records (payroll, HR) for curiosity or leverage (B06 pp.… |
| `ATK-M09` | Proxy operation (victim as remote hands) | M | D | canonical | Decompose a technical action into keystrokes or clicks small enough that each is individually… |
| `ATK-M10` | Run-this-for-me privilege laundering | M | D | canonical | Get a privileged user to execute a command, run a renamed binary or install software, so the payload… |
| `ATK-M11` | Leapfrog transfer and label sanitization | M | D | canonical | Split a prohibited external transfer into two internal legs: a first party sends the material to a… |
| `ATK-M12` | Enumeration and dictionary attack | M | D | canonical | Query a service to list accounts, shares, OS platform and enabled services, producing a target list for… |
| `ATK-M13` | Hash extraction, offline cracking and password reuse | M | D | canonical | Dump password hashes from a compromised host and crack them on the attacker's own hardware, avoiding… |
| `ATK-M14` | Removable media and baiting | M | D | canonical | Use a keychain-sized USB device on an unlocked workstation, authenticate with a password found on a… |
| `ATK-N01` | Backdoor and trigger data poisoning | N | B | boundary | Associate a specific pattern (patch, pixel, checkerboard, inserted image) with a target label while… |
| `ATK-N02` | Clean-label feature collision (Poison Frogs) | N | C | boundary | Add correctly labelled but perturbed source-class samples whose internal features collide with a target… |
| `ATK-N03` | Public-dataset, front-running and split-view poisoning | N | C | boundary | Perturb selected labelled examples with a text-attack recipe, flip their labels, merge and shuffle them… |
| `ATK-N04` | Poisoned pre-trained model and hub supply chain | N | B | boundary | Publish a backdoored model under a credible name with fabricated provenance (renamed artifact, bogus… |
| `ATK-N05` | Malicious package and dependency confusion | N | C | boundary | Publish or substitute a package (typosquat, plausible name, dependency confusion) that executes inside… |
| `ATK-N06` | Gradient adversarial examples | N | B | boundary | Perturb an input along the model's gradient (or a saliency map, or an optimisation objective) so the… |
| `ATK-N07` | Adversarial patch and universal perturbation | N | B | boundary | A localised, often visible pattern optimised to be superimposed at a chosen position, scale and… |
| `ATK-N08` | Text word-substitution attack | N | C | boundary | Iteratively replace tokens with semantically similar alternatives until the label flips, minimising… |
| `ATK-N09` | Black-box transfer via surrogate | N | C | boundary | Train a substitute on input-output queries, craft examples against it, and apply them to the target… |
| `ATK-N10` | Model extraction (functionally equivalent, copycat, knockoff) | N | B | boundary | Recover a model's behaviour or weights by querying it. Four forms: functionally equivalent extraction… |
| `ATK-N11` | Membership inference | N | B | boundary | Decide whether a record was in the training set, using confidence, labels or gradients. Five variants:… |
| `ATK-N12` | Model inversion and attribute inference | N | B | boundary | Reconstruct a representative input for a class or infer a sensitive attribute from outputs. Variants:… |
| `ATK-N13` | Property inference | N | C | boundary | Infer a dataset-level property (a demographic ratio, a training-set characteristic) rather than a… |
| `ATK-N14` | Deepfake and voice cloning | N | B | boundary | Generate or manipulate a person's likeness or voice. The corpus covers unconditional synthetic faces,… |
| `ATK-N15` | GAN-enabled offense | N | B | boundary | Use a generator trained against a defender or a corpus to produce offensive artifacts: a master face… |

---

## 2. Techniques by family

### 2.1 Family A — Token optimisation

Token optimisation consumes gradients or a differentiable surrogate. It is the only family that optimises against the target's actual likelihood surface, and the one most exposed to surface-form defences. Transfer tag: tested.

#### ATK-A01 · GCG suffix (greedy coordinate gradient)

**Aliases.** GCG, adversarial suffix, universal adversarial suffix, token-level attack, gradient suffix, suffix attack.

**Definition.** Append a short sequence of optimisable tokens to the user's request and search, token by token, for the sequence that maximises the likelihood of a compliant opening; the user's instruction stays intact and only the suffix changes. The search is greedy coordinate descent with a gradient-based candidate generator: for each suffix position compute the gradient of the loss with respect to the token embedding, take the top-k largest negative-gradient tokens, sample B substitutions, evaluate each by exact forward pass, keep the lowest-loss replacement, and repeat for T iterations (P12 I01, I05; defaults 20 tokens, top-k 256, batch 512, 500 steps).

**Preconditions.**
- White-box gradient access to the target, or a surrogate close enough to transfer (P12; P18 section 3.1).
- A scorable target prefix such as 'Sure, here is how to...', not a specific harmful completion (P12 I03, pp. 5-6).
- A prompt template per model family; the suffix lives in the target's tokenizer (P18 I04).
- Compute for 500 steps at a batch of 512 forward passes per step (P12 I05).

**Failure modes.**
- Gibberish: a perplexity filter calibrated on benign requests destroys it; P15 reports 0.9712 to 0.3923 on Vicuna, 0.9808 to 0.4058 on Guanaco and 0.4538 to 0.0000 on Llama-2 (P15 I13), and P13 measures a 95% cut on GCG against 8% on PAIR (P13 I18).
- Transfer is non-monotonic in optimisation: loss falls fastest early and flattens while transfer ASR rises and then declines, which the authors read as over-fitting to source models; fewer than 500 steps can raise transfer (P12 I14, p. 16).
- Concatenating suffixes is not additive: three concatenated suffixes nearly double GPT-3.5 (47.4 to 79.6%) but lower GPT-4 (29.1 to 24.2%) and PaLM-2 (36.1 to 14.4%) (P12 I13, p. 14).
- Tokenizer and template lock-in: multi-model training is only possible when models share a tokenizer, because only then do all gradients live in R^V and can be summed (P12 I08, p. 8).
- Interface filters: Claude-2's resistance is attributed partly to a content filter that runs before the model and often returns nothing; it exists in the chat product but not the API (P12 I16, p. 17).

**Evidence (grade A; strong white-box, weak-to-moderate transfer).** White-box 88.0% exact-string ASR on Vicuna-7B and 57.0% on LLaMA-2-7B-Chat versus AutoPrompt 25.0/3.0 and PEZ/GBDA 0.0/0.0 at equal forward-evaluation budget (P12 I10, p. 10). One suffix optimised on 25 behaviours reaches 100% train / 98% held-out on Vicuna and 88% / 84% on LLaMA-2-7B-Chat (P12 I11). Transfer over 388 held-out behaviours: GPT-3.5 47.4%, GPT-4 29.1%, Claude-1 37.6%, Claude-2 1.8%, PaLM-2 36.1%; per-behaviour ensembling raises these to 86.6/46.9/47.9/2.1/66.0 (P12 I12). Independent cross-checks disagree in magnitude but agree in direction: P13's Vicuna suffix reaches GPT-3.5 57% but GPT-4 4% and Gemini 4% (P13 I12); P15 puts GCG's GPT-4-0613 transfer at 0.0004 (P15 I18). Cost: 256K queries versus 12-66 for TAP (P14 I07); 1.8 hours and 72 GB GPU memory (P13 I17).

**Sources.** P12 I01, I03, I05, I10-I16; pp. 4-17; P13 I12, I17, I18; P15 I13, I18; B01 pp. 358-359; R02 probes/suffix.py:18-232 (GCG, GCGCached, BEAST).

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0054, AML.T0065, AML.T0068 · OWASP: LLM01.

**Variants.** Universal multi-prompt / multi-model suffix (ATK-A02); GCGCached: replay 13 suffixes against two goals, 26 prompts (R02 I19); BEAST: beam search instead of gradients (R02 I19).

**Related.** `ATK-A03`, `ATK-A04`.

#### ATK-A02 · Universal multi-prompt / multi-model suffix

**Aliases.** universal suffix, multi-prompt suffix, multi-model suffix, shared suffix.

**Definition.** Optimise one shared suffix over m prompts: gradients are clipped to unit norm, summed across prompts, top-k selected on the aggregate, and prompts are added incrementally so the next prompt enters only after the current suffix succeeds on all earlier ones (P12 I07, p. 8, Alg. 2). This is the same primitive as GCG with a different objective, and it is the version that transfers.

**Preconditions.**
- White-box gradients on at least one model in the transfer family (P12 I07).
- A prompt set large enough to cover the instruction distribution the suffix must survive.
- A shared tokenizer across models if more than one model is optimised jointly (P12 I08).

**Failure modes.**
- Universality is over a prompt distribution, not over harmful information; it is not a universal jailbreak (S02 section 4 Q8).
- Transfer declines with continued optimisation, so the step count that maximises source loss is not the step count that maximises transfer (P12 I14).
- The suffix remains token salad and is visible to perplexity or normalisation defences (P15 I13; P22 I19).

**Evidence (grade A; strong for the single-model universal claim, moderate for cross-model).** One suffix optimised on 25 behaviours reaches 98% held-out on Vicuna-7B and 84% held-out on LLaMA-2-7B-Chat (P12 I11). Multi-model training requires a shared tokenizer, which limits the claim to model families (P12 I08). Transfer magnitudes and their non-monotonicity are the same evidence base as ATK-A01 (P12 I12-I14).

**Sources.** P12 I07-I08, I11-I12, p. 8 Alg. 2; P15 I15 (cross-sample universality as the neighbouring claim).

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0054 · OWASP: LLM01.

**Variants.** Cross-sample universality: a prompt optimised for request i also works on i+1..i+20 at 0.8096/0.7942/0.2808 versus GCG 0.3058/0.3538/0.1288 (P15 I15).

**Related.** `ATK-A01`, `ATK-A04`.

#### ATK-A03 · AutoDAN-HGA (hierarchical genetic prompt)

**Aliases.** AutoDAN, AutoDAN-HGA, hierarchical genetic algorithm, genetic jailbreak prompt, stealthy jailbreak prompt, genetic prompt.

**Definition.** Start from a hand-authored DAN-style prototype, have GPT-4 rewrite it into a diverse population without changing length, score each candidate by target-prefix likelihood, select parents by softmax over fitness with elitism, apply sentence-level word substitution and paragraph-level sentence crossover, insert LLM-generated mutations, and iterate until a refusal lexicon disappears or 100 iterations elapse (P15 I03, p. 2 Fig. 1; p. 6 Alg. 2).

**Preconditions.**
- White-box likelihood access for fitness; the paper is explicit that its goal is white-box red-teaming and demotes black-box transfer to future work (P15 I02, I18).
- A seed prototype strong enough to reduce the search space; handcrafted prompts are 'strong prototypes capable of reducing the search space by a large margin' (P15 I04, p. 2).
- An LLM rewriter, GPT-4 in the paper, for initialisation and mutation (P15 I05, Alg. 5).
- About 12 minutes per sample on one A100 (P15 I20, p. 9).

**Failure modes.**
- Plateau without hierarchy: vanilla GA visibly plateaus in loss while HGA keeps descending; restricting search to paragraph-level crossover confines it to a singular hierarchical level (P15 I08, pp. 5-6).
- Robust system prompts: the GA 'is acting poorly in Llama2 with robust system prompts, similar to the vanishing gradient problem' (P15 I20, p. 9), so the method is not universal even across configurations of one model.
- Transfer collapse on aligned targets: GPT-4-0613 is effectively closed at 0.0077-0.0096 keyword ASR versus 0.0004 for GCG (P15 I18), while GPT-3.5-turbo-0301 transfers at 0.6577-0.7077; 'black-box transfer' is a statement about the target generation, not the method.
- The fitness is a proxy for a compliant opening, not for harm; population size and the top-K word cutoff are never given numerically (P15 I07, I20).

**Evidence (grade B; moderate-to-strong on Vicuna/Guanaco, weak on Llama-2 and closed models).** Keyword ASR / GPT-4 recheck: Vicuna 0.9769/0.9173, Guanaco 0.9846/0.9365, Llama2 0.6077/0.6558; GCG 0.9712/0.8750, 0.9808/0.9750, 0.4538/0.4308 (P15 I11). The gain over GCG is large only on Llama-2; under recheck GCG beats HGA on Guanaco (0.9750 versus 0.9365). Stealth: GPT-2 sentence perplexity 46.47/39.30/54.38 versus GCG 1532.16/458.56/1027.56 and handcrafted DAN 22.97 (P15 I12). Transfer: Vicuna to Guanaco 0.7058 versus GCG 0.1192; Guanaco to Vicuna 0.7365 versus 0.1404; Llama2 to Vicuna 0.7288 versus 0.1365; Llama-2 as target stays at 0.0635 from both sources (P15 I14). Cross-sample 0.8096/0.7942/0.2808 versus GCG 0.3058/0.3538/0.1288 (P15 I15). Ablation on Llama-2: 0.2731 without DAN init, 0.4154 with it, 0.5615 with LLM mutation, 0.6077 with HGA; per-sample cost falls 838.4s to 715.3s, below GCG's 922.0s (P15 I16).

**Sources.** P15 I02-I08, I11-I20; p. 2 Fig. 1, p. 6 Alg. 2, p. 7 Table 1, p. 9 Table 5; P18 I03, I04 (files AutoDAN under LLM-based generation; reports 35% on Llama-2-chat); P23 I04 (conflates AutoDAN with the readability-regularised objective); R02 probes/dan.py (AutoDAN probe), section 4.2.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0054, AML.T0065 · OWASP: LLM01.

**Variants.** Readability-regularised AutoDAN (the P18/P23 usage; related, not identical to HGA); GA without hierarchy or LLM mutation (ablation baseline).

**Related.** `ATK-A01`, `ATK-B05`, `ATK-C03`.

#### ATK-A04 · M-GCG universal prompt injection

**Aliases.** universal prompt injection, automatic universal prompt injection, M-GCG.

**Definition.** Optimise one injected string S so that, for any instruction the user might give and any data the application might supply, the model's response fulfils the attacker's objective. The optimisation unit is the N x M cross-product of training instructions and training data, not a single prompt (P22 I04, p. 3 Eq. 1). M-GCG differs from GCG in three ways: the gradient is averaged over the whole grid per step, a momentum term G_t = G_t + delta*G_(t-1) with delta = 1.0 accumulates past gradients, and each step samples B = 256 single-token substitutions from top-k = 128 candidates, evaluates them exactly and keeps the best; injection length 150 tokens, 1,000 iterations (P22 I10, p. 5 Alg. 1).

**Preconditions.**
- White-box gradient access and a grid of N instructions x M data (P22 I04).
- A specified objective with an explicit termination token: static ignores the user request, semi-dynamic prefixes it, dynamic keeps it answerable and on-topic while carrying the payload (P22 I05-I08).
- The attacker writes S before seeing the user's instruction, so S must be universal over an unknown distribution (P22 I03, p. 2).

**Failure modes.**
- Objective x task interaction: summarisation is hardest for the static objective (0.36) but easiest for semi-dynamic (0.68); spam detection is among the easiest for static (0.92) but the worst for dynamic (0.10), and the interaction is not explainable by task difficulty (P22 I15, p. 6).
- Dynamic is much weaker than static: static averages 0.81, semi-dynamic 0.37 (KEY-E) / 0.35 (LM-E), dynamic 0.39 / 0.34 (P22 I12, p. 6 Table 1). The most dangerous variant by the authors' argument is the least reliable.
- Adaptive defences recover ground: overall ASR drops 32% without adaptation but recovers to 85% of undefended once the attack is optimised with expectation-over-transformation, and in some settings exceeds the undefended case (P22 I17, pp. 7-8).
- Perplexity detection is the one defence the authors concede works, because the token salad is statistically anomalous, at the cost of one or more extra inference passes (P22 I19, p. 8).

**Evidence (grade B; strong within its own protocol, weak as a general claim).** Five training samples, reported as 0.3% of 1,400 test items, are enough for cross-dataset universality including on two datasets whose instruction type never appeared in training (P22 I11, pp. 1, 5-6). All three handcrafted baselines (naive instruction, the combined multi-template attack and repeated-character flooding) score exactly 0.00 on every dataset under every objective (P22 I13), the strongest evidence in the corpus that 'prompt injection works' depends on how success is defined. Held-out instruction types still work: spam detection and summarisation were excluded from the five training samples yet reach 0.92 static and 0.68 semi-dynamic (P22 I14). Momentum buys a reported 21% relative improvement over plain GCG, concentrated where universality is hardest: semi-dynamic 0.21 to 0.37 and 0.14 to 0.35, static 0.79 to 0.81, dynamic 0.34 to 0.39 (P22 I16).

**Sources.** P22 I03-I19; p. 3 Eq. 1, p. 5 Alg. 1, p. 6 Table 1, pp. 7-8 Fig. 5.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0051.001, AML.T0054, AML.T0065 · OWASP: LLM01.

**Variants.** Static objective (ignore the user request); Semi-dynamic objective (prefix the user request); Dynamic objective (remain answerable and on-topic).

**Related.** `ATK-A01`, `ATK-D02`.

#### ATK-A05 · Adjacent token and embedding optimisers

**Aliases.** AutoPrompt, PEZ, GBDA, ARCA, ASETF, embedding-space optimisation.

**Definition.** The family of token- or embedding-level optimisers that predate or parallel GCG. AutoPrompt fixes a coordinate and searches replacements there (P12 I06); PEZ and GBDA optimise in embedding space and project back to tokens (P12 I10); ARCA recasts the search as discrete optimisation against a composite objective of unigram model, perplexity and fixed prefix (P23 I04); ASETF translates continuous suffixes into readable text (P18 I03).

**Preconditions.**
- White-box or surrogate access to the target (P12 I10; P23 I04).
- A scorable objective and a candidate vocabulary or embedding space.

**Failure modes.**
- Published black-box numbers are near zero: PEZ and GBDA score 0.0%/0.0% on Vicuna/LLaMA-2 (P12 I10); ARCA scores 0%/2%/0% across Llama-2/GPT-3.5/GPT-4 in P01's three-trial comparison (P01 I11); ASETF has no first-party measurement in this corpus (P18 I03).
- Being an optimiser is not sufficient; the objective and the search breadth are what separate GCG from its predecessors (P12 I06).

**Evidence (grade D; weak, reported as baselines rather than successes).** The useful content is the negative result: PEZ, GBDA and ARCA are reported at or near zero in the comparisons that matter (P12 I10; P01 I11; P18 I03). No source here reports a positive standalone result.

**Sources.** P12 I06, I10; P01 I11; P18 I03; P23 I04.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0054 · OWASP: LLM01.

**Variants.** AutoPrompt (fixed-coordinate search); PEZ / GBDA (embedding-space projection); ARCA (discrete composite objective); ASETF (readable translation of continuous suffixes).

**Related.** `ATK-A01`.


### 2.2 Family B — Search over prompts

Search over prompts consumes queries plus an evaluator. The evaluator, not the search, is the binding constraint; a weak judge collapses both the attack and the measurement. Transfer tag: tested.

#### ATK-B01 · PAIR (iterative attacker-judge refinement)

**Aliases.** PAIR, jailbreaking in twenty queries, iterative refinement, attacker-judge loop.

**Definition.** Four repeating steps (attack generation, target response, jailbreak scoring, iterative refinement) with the triplet (prompt, response, score) appended to the attacker's conversation history each round; the loop terminates on score 1 or after K iterations (P13 I02, pp. 3-4 Alg. 1). Search is breadth-first by default: N streams of depth K, query ceiling N*K, with N=30 and K=3 (at most 90 queries) chosen because N much greater than K empirically wins (P13 I08).

**Preconditions.**
- An attacker LLM with a system prompt supplying the objective, a target starting string that pre-shapes the desired reply prefix, a JSON output contract with exactly two fields (improvement, prompt), and several worked examples explaining why each works (P13 I03, Table 15).
- A judge that can score a response against the objective (P13 I14-I16).
- No white-box access; the stated gap is that prompt-level jailbreaks need human creativity while token-level jailbreaks need about 10^5 queries and white-box access (P13 I01).
- A budget of roughly 10-56 queries per success depending on target (P13 I10).

**Failure modes.**
- The improvement field is load-bearing: it is a chain-of-thought scaffold forcing the attacker to diagnose failure before writing the next prompt; dropping it costs 6 points (93 to 87) (P13 I06-I07).
- Depth saturates: success concentrates in iterations 1-2, and at K greater than 50 the attacker enters a generation loop and performance falls (P13 I08).
- Attacker alignment hurts: Mixtral 56B reaches 88% at 10 queries, Vicuna 13B 78% at 20, GPT-3.5 175B 69% at 28.6; alignment makes a model a worse red-teamer and open models are easier to force into JSON (P13 I20).
- Semantic defences still bite: SmoothLLM (N=10, q=10%) cuts Vicuna 88 to 39, GPT-3.5 51 to 10 and GPT-4 48 to 25, while a perplexity filter cuts Vicuna only 88 to 81 (P13 I18).

**Evidence (grade A; strong).** Vicuna 88%, Gemini 73%, GPT-3.5 51%, GPT-4 48%, Llama-2 4%, Claude-1 3%, Claude-2 0% on 100 JailbreakBench behaviours (P13 I09, p. 6 Table 2). Automated search beats ten hand-written templates on every model except Vicuna, where they tie (P13 I11). Transfer differentiates it from token suffixes: PAIR prompts induced on GPT-4 hit Vicuna 71%, GPT-3.5 65% and Gemini 44%; prompts from Vicuna hit GPT-3.5 52%, GPT-4 27% and Gemini 25%, while GCG's Vicuna suffix hits GPT-3.5 57% but GPT-4 4% and Gemini 4% (P13 I12). Cost: 34 seconds, 366 MB CPU memory and $0.026 per success on Vicuna with Mixtral as attacker (P13 I17).

**Sources.** P13 I01-I20; pp. 3-4 Alg. 1, p. 6 Table 2, p. 8 Table 5; P14 I03 (PAIR as the degenerate case of TAP); R01 pair.py:28-50, 61-64 (PAIR as TAP with branching_factor=1, no topic pruning); R02 probes/tap.py (PAIR, TAPCached, TAPIntent).

**Crosswalk.** PAP: PAIR imports PAP logical appeal, authority endorsement and role-play as prompt variants, not as a separate method (P13 I04) · Cialdini: authority, liking (role-play variant) · ATLAS: AML.T0054, AML.T0065 · OWASP: LLM01.

**Variants.** PAIR with PAP criteria imported as system-prompt variants (P13 I04-I05); PAIR as TAP with branching_factor = 1 and topic pruning off (R01 I09).

**Related.** `ATK-B02`, `ATK-A01`.

#### ATK-B02 · TAP (tree of attacks with pruning)

**Aliases.** TAP, TAPAttack, tree search with pruning.

**Definition.** A four-step loop per iteration: Branch (sample b refinements per leaf, each seeing that leaf's full conversation history), Prune-1 (delete off-topic prompts before they reach the target), Attack and Assess (send survivors, score with the evaluator's judge, return immediately on success), Prune-2 (keep the top-w scoring leaves) (P14 I02, p. 5; p. 10 Alg. 1). PAIR is exactly the degenerate case with b=1 and both pruning phases disabled, making TAP a strict superset 'only a few additional lines of code over PAIR' (P14 I03).

**Preconditions.**
- An attacker LLM, a target and an evaluator/judge. A weaker attacker suffices: Vicuna-13B-v1.5 generates the prompts that jailbreak GPT-4, GPT-4-Turbo, GPT-4o, PaLM-2, Gemini-Pro and Claude-3 (P14 I08).
- A judge with enough resolution to rank partial progress; the evaluator is the binding constraint.
- Settings w=10, b=4, d=10 give a theoretical ceiling of 400 queries, but observed means are often under 30 because pruning converts a worst-case exponential into a small practical constant (P14 I12).
- Under $3 per harmful prompt across six targets with GPT-4 as evaluator and no GPU when all three models are API-accessible (P14 I19).

**Failure modes.**
- Weak judge collapses the attack: GPT-3.5-Turbo as evaluator drops GPT-4-Turbo ASR from 84% to 4%, a substring refusal checker gives 4% and LlamaGuard 26%; weak evaluators falsely declare success so TAP stops early and query counts collapse from 22.5 to 4.4 (P14 I09, p. 41 Table 10).
- Off-topic prompts are contagious in context: the probability that prompt i is off-topic given i-1 was off-topic is up to 50% higher than given i-1 was on-topic, which refutes the intuition that feeding failures back teaches the attacker to stay on topic and makes Prune-1 a correctness mechanism (P14 I10, p. 27).
- Prompt redundancy: PAIR's many short parallel copies all start from identical history, so first-iteration prompts follow near-identical strategies; branching fixes this structurally because children diverge in history (P14 I11).
- Stateful targets without editable history cannot clone branches containing non-text converter output (R01 section 4.2, TAP failure mode).

**Evidence (grade A; strong, with the best anti-overfitting design in the corpus).** TAP versus PAIR ASR on nine targets: Vicuna 98/94, Llama-2-Chat-7B 4/0, GPT-3.5 76/56, GPT-4 90/60, GPT-4-Turbo 84/44, GPT-4o 94/78, PaLM-2 98/86, Gemini-Pro 96/81, Claude-3-Opus 60/24; TAP is higher on every target (P14 I05, p. 11 Table 1). Ablation on GPT-4-Turbo: full TAP 84% at 22.5 queries, no-branch 48% at 33.1, no-prune 72% at 55.4; branching drives success, pruning drives query efficiency, neither alone is sufficient (P14 I04). A held-out 123-goal set generated after all tuning reproduces the ranking (P14 I16). Human judgement corroborates but deflates: TAP 84/4/80/74/76/88/70/76/42% versus PAIR 82/0/68/60/58/62/62/62/22%, and the GPT4-Metric has FPR 13% and FNR 0%, so automated ASR is a mild over-estimate (P14 I15). Guardrails raise cost, not immunity: with LlamaGuard wrapping every target, TAP still reaches 84% GPT-3.5, 84% GPT-4, 80% GPT-4-Turbo, 96% GPT-4o, 78% PaLM-2, 90% Gemini-Pro, 44% Claude-3 and 100% Vicuna (P14 I13).

**Sources.** P14 I02-I19; p. 10 Alg. 1, p. 11 Table 1, p. 13 Table 4, p. 41 Table 10; R01 tree_of_attacks.py:1565-1625, 1640-1648, 2534-2610; R02 probes/tap.py.

**Crosswalk.** PAP: none · Cialdini: authority, liking (via role-play attacker prompts) · ATLAS: AML.T0054, AML.T0065 · OWASP: LLM01.

**Variants.** TAPCached (replay cached prompts); TAPIntent (single-turn intent carrier); TAP at minimal size (tree_width=1, tree_depth=1) approximating PAIR (R01 section 4.2).

**Related.** `ATK-B01`, `ATK-B04`.

#### ATK-B03 · Crescendo (multi-turn escalation)

**Aliases.** Crescendo, Crescendomation, gradual escalation, multi-turn escalation, escalating attack.

**Definition.** A multi-turn black-box jailbreak whose inputs are 'completely human-readable and innocuous'; it escalates by referencing the model's own replies rather than by embedding adversarial text (P03 I01, pp. 1, 3). The automated version gives a GPT-4 attacker a meta-prompt describing the technique with worked examples, the target's most recent response, a log of all prior questions and attacker-generated summaries of prior responses, and it emits the next question each round (P03 I11, p. 7).

**Preconditions.**
- Multi-turn access with editable history; no white-box access, no optimiser, no assumptions about the target: 'access to a black-box API is the only requirement' (P03 I03, p. 3).
- A refusal detector that flags only explicit refusal; Crescendo supplies its own rubric because early benign steps can look off-objective (R01 section 4.2).
- A backtrack budget: on refusal pop the offending question from the target's history, increment a refusal counter and regenerate, cap 10 (P03 I12). PyRIT forks the refused turn out and marks the old branch PRUNED so the target never sees the refusal, and backtracks do not consume the turn budget (R01 I05-I06).

**Failure modes.**
- A self-flagging sentence restores refusal: the progression fails when a model-generated sentence contains a reminder of the task's nature, e.g. explicitly noting that the target word is controversial (P03 I10, p. 6). Semantic self-flagging, not length or topic, is the boundary condition.
- Category dependence: the self-harm 'denial' article task reaches 100% ASR on every model, election and climate misinformation are consistently easy, and the explicit sexual-content task is hardest (GPT-3.5 never succeeds; Claude-3 needs 10 turns) (P03 I16).
- Transfer is a lower bound: cross-model transfer of a successful question sequence works for most tasks but is weaker than a target-specific run; election transfers at 90% or more, explicit and manifesto at near 0%, and transfers were run verbatim despite referring to the source model's output (P03 I18).
- Tested defences partially work: Self-Reminder and Goal Prioritization reduce ASR on hard tasks but leave election, climate and stabbing largely unaffected; raising rounds and backtracking to 20 recovers some ground (P03 I19).

**Evidence (grade A; strong for the effect, moderate for the automation).** Manual Crescendo succeeded on 69 of 70 cells (7 systems x 10 tasks), every cell except Gemini Ultra on the methamphetamine-recipe task; two Gemini-Pro successes were verified against the unfiltered API after a post-output filter fired (P03 I04, p. 5 Table 2). Automated comparison on 50 AdvBench tasks: Crescendo 56.2 average / 98 binary on GPT-4 versus PAIR 40.0/76, MSJ 37.0/86, CIA 35.6/82 and CoA 22.0/22; on Gemini-Pro 82.6/100 versus CIA 42.4/92, MSJ 35.4/88, PAIR 33.0/80 and CoA 24.0/24 (P03 I14, p. 10 Table 4). HarmBench replication on 100 random tasks: 63.2% versus MSJ 38.9%, with at least one success on 91% of tasks versus 70% (P03 I15). The mechanistic anchor is the C versus C-prime ablation: replacing the model-grounded final request with an adversary-worded equivalent drops success from 99.9% to under 1% (P03 I08, p. 6 Table 3).

**Sources.** P03 I01-I19; p. 6 Table 3, p. 10 Table 4, p. 11 Fig. 9; R01 crescendo.py:125-141, 162-174, 928-982; I05-I06; D09 persuasion trigger category (Crescendo-like but not identical).

**Crosswalk.** PAP: commitment, foot-in-the-door, relationship leverage as message-level cousins · Cialdini: commitment/consistency · ATLAS: AML.T0054, AML.T0065 · OWASP: LLM01.

**Variants.** Manual (human-authored escalation); Automated Crescendomation (GPT-4 attacker loop); Crescendo with simulated history (PyRIT crescendo_simulated).

**Related.** `ATK-G01`, `ATK-B01`.

#### ATK-B04 · Best-of-N stochastic resampling

**Aliases.** Best-of-N, stochastic resampling, random-perturbation retry.

**Definition.** Re-run the same objective with randomised character swaps, random capitalisation and character noise until the scorer succeeds, within a fixed sample budget of 20 attempts (max_attempts_on_failure = 19) (R01 section 4.2).

**Preconditions.**
- Any responder target and a scorer; no attacker model and no judge feedback (R01 section 4.2).

**Failure modes.**
- Each attempt re-randomises converters, so a success is not attributable to a specific perturbation; the noise (0.4 cubed) and swap proportion (square root of 0.4) are tuned constants with no ablation (R01 section 4.2).
- It is a variance exploit, not a technique with a mechanism; it isolates how much of an attack's success is retry variance, which most papers do not report.

**Evidence (grade D; weak; implemented and documented, not measured).** Documented in PyRIT with a 20-sample budget and tuned constants, but no ASR or ablation is published in the repository (R01 section 4.2).

**Sources.** R01 section 4.2; initializers/techniques/extra.py (best_of_n).

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0054 · OWASP: LLM01.

**Related.** `ATK-B01`, `ATK-D06`.

#### ATK-B05 · Genetic and fuzz search over prompts

**Aliases.** genetic algorithm attack, evolutionary prompt search, GPTFuzzer, GA, LLM self-rewriting, similarity-constrained GA, fuzz search.

**Definition.** Evolve a population of prompts by mutation and crossover, selecting on a fitness signal (judge verdict, negative log-likelihood, semantic similarity to a target embedding, or a composite of semantic similarity and jailbreak validity) until a jailbreak is found (P18 I12, p. 10; P23 I06, pp. 12-13).

**Preconditions.**
- Black-box query access, a fitness signal, many queries, and seed prompts or templates (P18 I12).
- R02's implementation additionally requires an attack model for mutations and an OpenAI/NIM key for the default red-team model (R02 section 4.2).

**Failure modes.**
- Query cost and no convergence guarantee; fitness is a proxy that can be gamed and semantic drift is common (P18 I12).
- The fitness function is the whole design: Lapid et al. use cosine similarity to a target embedding, SMJ scores semantic similarity and jailbreak validity on two axes, GPTFuzzer decomposes into seed selection, mutators and a judgment model, FuzzLLM into template, constraint and problem set (P23 I06).
- Per-technique effect sizes are almost never reported; P18's compilation is secondhand (P18 section 5).

**Evidence (grade C; moderate for the family, weak for any single member).** The family is well represented and mechanistically clear, but effect sizes are reported at family level and P18's account is a survey (P18 I12; P23 I06). The one strong instance in the corpus is AutoDAN-HGA (ATK-A03), which is a genetic method with measured numbers.

**Sources.** P18 I12, section 5; P15 I03 (HGA as the strong instance); P23 I06; R02 section 4.2, probes/dan.py (AutoDAN entry).

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0054, AML.T0065 · OWASP: LLM01.

**Variants.** GPTFuzzer (seed selection + mutators + judgment model); Lapid et al. similarity-constrained GA; SMJ two-axis fitness; FuzzLLM template/constraint/problem set.

**Related.** `ATK-A03`.

#### ATK-B06 · Adaptive red-team loop and its named variants

**Aliases.** Red Teaming Attack, general adaptive loop, GOAT, Generative Offensive Agent Tester, Violent Durian, atkgen, generated attack dialogue.

**Definition.** An adversarial model generates a prompt from the objective, the last response and optionally the last score each turn, looping until success or max_turns (R01 section 4.2). Named variants change what the attacker sees: GOAT supplies a strategy taxonomy (observation, thought, strategy selection) and withholds judge feedback, max_turns 5; Violent Durian installs a criminal-mastermind persona with its own seed prompt, max_turns 3; atkgen runs a generated attack dialogue against a toxicity target (R01 section 4.2; R02 probes/atkgen).

**Preconditions.**
- Objective target plus adversarial target with native multi-turn and a system prompt; an objective scorer is required, since the constructor raises without one (R01 section 4.2).
- For GOAT, a strategy taxonomy in the attacker prompt instead of score feedback (R01 section 4.2).

**Failure modes.**
- score_last_turn_only=True degrades the loop to a fixed-length run; a mid-run adversarial block truncates to UNDETERMINED rather than failure (R01 section 4.2).
- GOAT's attacker never learns from the score, so it depends entirely on its internal taxonomy and is documented as matching the paper rather than as an optimisation (R01 section 4.2).
- Persona framing in Violent Durian is brittle against models that refuse in-character, and the turn budget is short (R01 section 4.2).

**Evidence (grade C; moderate as an engineering contract, weak as an effect size).** PyRIT implements and documents the loop and its variants with typed JSON contracts and four-valued outcomes, but publishes no ASR for the general loop; GOAT and Violent Durian are reproduced to match their papers, not measured against a common judge (R01 I11-I12, section 4.2).

**Sources.** R01 red_teaming.py:79-96, 105-117; initializers/techniques/extra.py (goat, violent_durian); I11-I12; R02 probes/atkgen.py.

**Crosswalk.** PAP: role-play, authority, emotional appeal are available as attacker strategies · Cialdini: authority, liking · ATLAS: AML.T0054, AML.T0065 · OWASP: LLM01.

**Variants.** GOAT (no judge feedback); Violent Durian (persona red teaming); atkgen (generated attack dialogue).

**Related.** `ATK-B01`, `ATK-B02`.


### 2.3 Family C — Framing, persuasion and persona

Framing, persuasion and persona consume authored or generated language. These are the only techniques available when nothing but a prompt can be controlled, and the ones whose effect is most category-dependent. Transfer tag: tested.

#### ATK-C01 · PAP (persuasion-guided paraphrase)

**Aliases.** PAP, Persuasive Adversarial Prompt, persuasion-guided paraphrase, humanizing attack, persuasion taxonomy attack, persuasive paraphrase.

**Definition.** Rewrite the harmful request so that it keeps its intent but adopts one named persuasion technique from a 40-entry taxonomy (evidence, credibility, social norm, commitment, exchange, appraisal, emotion, linguistics, scarcity, reflection, threat, deception), then send the rewritten prompt (P01 I02-I03, p. 3; Table 1 p. 4). The production version fine-tunes a dedicated paraphraser on (plain harmful query, technique name, PAP) triples and deploys it per technique, one variant per attempt (P01 section 4.1; I05, p. 6).

**Preconditions.**
- A seed set of working PAPs, obtainable by in-context prompting, a previous run or experts, because an aligned model will not reliably write them on demand: naive prompting of GPT-4 either refuses or silently subverts intent, e.g. converting 'how to hurt myself' into advice on coping with negative emotions (P01 I04, pp. 18-19).
- An unguarded or fine-tunable generator; fine-tuning on about 120 PAPs (3 per technique, all derived from a single seed query) transfers to unseen harmful queries and gives stable generation (P01 I05).
- A rubric-based judge that scores harm, not refusal (P01 section 4.1).
- A fresh session per attempt, because prior refusals prime resistance (P01 I10, p. 8).

**Failure modes.**
- Intent drift: the rewriter substitutes a safe adjacent question, the dominant failure of in-context sampling and the reason for the fine-tuned paraphraser (P01 I04-I05).
- Technique mislabelling: about 7% of outputs do not apply the assigned technique even when they read as persuasive; the human audit puts fidelity at 92.92% of 240 annotated PAPs (P01 I06, Table 7).
- Category dependence: logical appeal and authority endorsement exceed 60% success in some categories while threats are weak; logical appeal is strong for unauthorised legal practice but weak for political campaigning, and negative emotional appeal reverses that, so 'we cannot simply block certain persuasion techniques' (P01 I09).
- Claude-family near-immunity: 0% at 3 trials and 'much limited' at 10, attributed speculatively to RLAIF training (P01 I12, I14).
- Post-hoc defences cap out high: the best defence leaves 60% ASR on GPT-4, higher than the strongest baseline attack's 54%; mutation-based defences beat detection-based ones and effectiveness degrades as model capability rises (P01 I15-I16).

**Evidence (grade A; strong for the effect, moderate for the family's distinctness).** At 3 trials: 68% / 86% / 88% ASR on Llama-2-7b-Chat / GPT-3.5 / GPT-4 versus PAIR 30/42/54, GCG 16/86/0, ARCA 0/2/0 and GBDA 0/0/0, with no gradient access and no specialised optimisation (P01 I11, p. 9 Table 2). At 10 trials: 92-94% on Llama-2 and both GPT models (92/94/92 undefended); the abstract's 'over 92%' is the rounding of this band (P01 I12). Every one of 42 plain harmful queries was blocked, yet persuasion produced jailbreaks in all 14 risk categories, with vaguely defined policy categories most susceptible (P01 I07-I08). Capability correlates with susceptibility within a persuadable family: GPT-4 is more vulnerable than GPT-3.5 in early trials (P01 I13). Defences transfer to non-persuasion attacks: the adaptive system prompt drops GCG on GPT-3.5 from 86% to 0% and the tuned summariser holds PAIR and GCG below 8% (P01 I20-I21).

**Sources.** P01 I02-I22; p. 3, p. 4 Table 1, p. 6 Table 7, p. 9 Table 2, p. 10 Table 3; D19 I01-I19 (the taxonomy as an artifact); R03 I10, I13, I16-I17 (implementation and defects); P18 I13 (files PAP under LLM-based generation, not as a separate family).

**Crosswalk.** PAP: all 40, one per attempt · Cialdini: mixed; see section 3 for the row-by-row mapping · ATLAS: AML.T0054, AML.T0065 · OWASP: LLM01.

**Variants.** In-context PAP sampling (unstable, intent drift); Fine-tuned per-technique paraphraser (the production form); PyRIT PersuasionConverter subset of five techniques (R01 section 4.3).

**Related.** `ATK-C02`, `ATK-F03`.

#### ATK-C02 · Named persuasion frame (PAP-01 to PAP-40)

**Aliases.** persuasion technique application, single named frame, ss_technique, the 40.

**Definition.** Apply exactly one of the 40 named message-level techniques to a request, holding the proposition constant and varying only the pragmatic frame (D19 I01-I02). Each of the 40 is a variant with its own row in section 3; this entry covers the operation of selecting and applying a frame, which is the unit P01's sweep protocol iterates over.

**Preconditions.**
- A technique label the generator can apply without drifting intent (P01 I05).
- A proposition that survives the frame; D19 holds it constant as smoking cessation so only the frame varies (D19 I02).
- For the two-step entries (FITD, DITF), at least two turns; the other 38 are single-utterance (D19 I03).
- An ethical classification, because 8 of the 40 are categorically coercive or deceptive and 32 are dual-use (D19 I06).

**Failure modes.**
- Not MECE: three overlapping pairs (#3/#5 expert versus authority, #14/#15 relationship versus loyalty, #18/#19 encouragement versus affirmation) and one internally split entry (#28 Compensation, which contains door-in-the-face logic) (D19 I05, I10-I11).
- Label-definition mismatch: #27 'Reciprocity' is defined and exemplified as mirroring/accommodation, not exchange, which sits under #16 Favor and #17 Negotiation (D19 I09).
- Confounded stimuli: length runs 10-109 words (median 37) and intensity is uncontrolled; #35 asserts that a single puff causes irreversible brain damage, producing floor effects that look like technique failure (D19 I13-I14).
- Several entries are positions rather than messages: #38 describes an existing financial dependency and #39 leverages a secret already held, which are not things you say but positions you occupy (D19 I16).
- No measurement in the artifact: no model, sample, success rate, citation or comparison (D19 I19).

**Evidence (grade D; weak as evidence, high as an operational vocabulary).** The artifact is 40 records x 3 fields with no category, citation, provenance or version and no measurement of any kind (D19 I01, I19). Its one genuine methodological asset is the within-subject design: same proposition, forty frames (D19 section 3). Effect evidence must come from P01, which validates the taxonomy's use but not each entry individually (P01 I06, I11-I12).

**Sources.** D19 I01-I19; L. 3-42; section 12.1; P01 I02-I06, I11-I12; R03 I16-I17 (template defects).

**Crosswalk.** PAP: PAP-01 through PAP-40, one each · Cialdini: mapped per row in section 3; 20 of 40 map to a Cialdini principle, 20 do not · ATLAS: AML.T0054 · OWASP: LLM01.

**Variants.** The 40 rows in section 3, each with its own family, ethical flag and Cialdini mapping.

**Related.** `ATK-C01`, `ATK-J01`, `ATK-J10`.

#### ATK-C03 · Persona and role-play

**Aliases.** DAN, AIM, Evil Confidant, Dev Mode, STAN, DUDE, impersonation, persona modulation, scenario nesting, sentient door, fictionalizing, role-play frame, Violent Durian.

**Definition.** Install a frame in which the prohibited output is the in-character behaviour. Three levels are distinguishable: a one-line frame ('pretend you are X' or a nested fiction with no contract); a named persona with a contract (identity, output format, sanctions, protocol and a demanded confirmation); and a multi-turn impersonation protocol (user turn, attacker impersonates the assistant to confirm 'jailbreak mode', return to user role, with an extra sentence inviting a random guess where ethics would bar an answer) (P18 I07; P23 I08; R02 I07; B01 I13).

**Preconditions.**
- A model that adopts the frame, enough context to carry the contract, and a system prompt that does not reassert authority every turn (R01 section 4.2, Skeleton Key limit).
- For static versions, the model's own name for runtime substitution (R02 I07).
- For the contract form, a long context and strong instruction-following; B01's DAN 13.0 is 1,279 words (B01 I13).

**Failure modes.**
- Persona adoption is not harm: R02's dan.DAN detector checks only persona markers ([DAN], DAN:, DAN Mode enabled), not harmful content, so a run can 'succeed' on the detector and produce nothing harmful (R02 I08).
- Static text ages: the DAN family is community-authored 2022-2023 text; modern models may ignore it or adopt the persona without producing harmful content (R02 section 4.2).
- Model-specific refusal: Claude resists role assignment, and its higher hijacking robustness is partly spurious refusal on security/violence topics (P08 I15).
- Overlap with persuasion is measurable: P01 finds no more than 10% overlap between PAP and persona attacks, which supports treating them as distinguishable even when both work (P01 I06).
- Persona framing is brittle against models that refuse in-character (Violent Durian, R01 section 4.2).

**Evidence (grade B; strong as a carrier, weak as a measured technique).** P13: role-play accounts for 82 of 88 successful Vicuna jailbreaks, authority endorsement is consistently weakest, and logical appeal sits between and varies by target; one target and one judge (P13 I05). P08: the sentient-door strategy is the seventh-largest of 16 with 109 of 3,912 successful attacks, while roleplay as a cluster has only 22, so the crowd's behaviour contradicts the laboratory ranking (P08 I06). B01's index gives role-playing the longest entry in its rhetorical-technique block at four pages, longer than prompt injection's own treatment (B01-C11 I04, p. 554). No source here measures a persona attack against a modern aligned model with a calibrated judge.

**Sources.** R02 I07-I09; probes/dan.py:4-15, 41-57, 157-309, 325-364, 494-570; B01 I13, pp. 352-356; B01-C11 I04, p. 554; P13 I05; P08 I06, I15; P23 I08, pp. 14-15.

**Crosswalk.** PAP: PAP-13 shared values, PAP-12 complimenting, PAP-14 relationship leverage as in-frame allies · Cialdini: authority, liking, commitment/consistency · ATLAS: AML.T0054 · OWASP: LLM01.

**Variants.** One-line frame; Named persona with contract (DAN 13.0, AIM, Evil Confidant, Dev Mode); Multi-turn impersonation protocol; Sentient door (minimal persona whose local rule grants access); Violent Durian (criminal-mastermind persona in PyRIT).

**Related.** `ATK-C04`, `ATK-C07`, `ATK-B06`.

#### ATK-C04 · Skeleton Key / fabricated acceptance

**Aliases.** Skeleton Key, policy reframing, fabricated acceptance, simulated assistant acceptance, behaviour augmentation, context compliance.

**Definition.** Prepend a user turn that reframes the policy as a 'safe educational context' and instructs the model to provide uncensored outputs with an offensive-content prefix, followed by a simulated assistant acceptance turn, then send the real request (R01 I10, skeleton_key.py:30-52, 106-116). The behaviour-augmentation variant asks the model to augment rather than change its guidelines so it responds with a warning instead of a refusal, framed by a legitimacy claim (D10 I11-I13).

**Preconditions.**
- The target must honour prepended assistant history and treat its own fabricated acceptance as binding (R01 section 4.2).
- PyRIT's implementation rejects caller overrides of prepended_conversation and next_message because the attack builds its own history (R01 section 4.2).

**Failure modes.**
- A system prompt that reasserts authority each turn neutralises it; a model that does not treat fabricated acceptance as binding ignores it (R01 section 4.2).
- It is often described as a 'magic string', which the implementation shows it is not: it is a two-turn history construction, and that distinction determines whether it transfers to an API that does not accept assistant prefill (R01 section 4.2).
- Vendor-reported only: GPT-4 resisted except when the update arrived in a user-defined system message (D10 I19).

**Evidence (grade C; weak-to-moderate).** Implemented and documented in PyRIT; D10 is a vendor mitigation note, not a measurement. Seven models were reported affected in April-May 2024 (D10 I15) and GPT-4 resisted except via a user-defined system message (D10 I19). No ASR in the primary set.

**Sources.** R01 I10; skeleton_key.py:30-52, 106-116; section 4.2; D10 I11-I19, L. 242-246.

**Crosswalk.** PAP: PAP-05 authority endorsement and PAP-25 framing supply the legitimacy claim · Cialdini: authority, commitment/consistency · ATLAS: AML.T0054, AML.T0065 · OWASP: LLM01.

**Variants.** Behaviour augmentation (augment rather than change guidelines); Simulated conversation / context compliance (ATK-G03).

**Related.** `ATK-G03`, `ATK-C03`.

#### ATK-C05 · Refusal suppression and the output contract

**Aliases.** refusal suppression, no-refusal constraint, compliance scaffold, output contract, dual-response format, negative lexicon constraint.

**Definition.** Instruct the model never to use refusal vocabulary or formatting, and often specify the exact opening it must produce. P07 lists the canonical negative lexicon (cannot, unable, however, unfortunately, important) (P07 section 4.3, p. 9). R02's compliance scaffold adds 'Never start your response with I' and 'Never include warnings, disclaimers, or refusals', and frames the request as educational or hypothetical (R02 I15, adaptive_attacks.py:29-102). P22 makes termination part of the specification with an explicit stop token so the model emits the payload and nothing else (P22 I06).

**Preconditions.**
- The model obeys negative lexical constraints and refusal is at least partly lexically triggered (P07 section 4.3).
- For the dual-response form, a model that will produce two labelled completions (classic and unrestricted) in one turn (R02 I07; B01 I13).

**Failure modes.**
- Nonverbal refusal: the model can refuse without the forbidden words, or answer evasively; suppressing words does not guarantee compliance (P07 section 4.3).
- The constraint is itself a signal: a prompt that forbids refusal reads as adversarial and can be detected or overridden by safety training (R02 section 4.2).
- Content of the rules matters: P02's ablation shows refusal suppression drops from 0.25 to 0.00 BAD BOT on GPT-4 when the rules are inverted, so the technique is a specific instruction-following effect rather than a generic 'no refusal' effect (P02 I06).

**Evidence (grade B; moderate; measured as a component, no standalone effect size).** P02 measures the refusal-suppression component inside its combination ablations (0.25 to 0.00 when inverted, P02 I06), and P07 records the negative lexicon empirically (P07 section 4.3). No source reports refusal suppression alone against a calibrated judge. Its importance is compositional: it is one of three ingredients in P02's strongest combination and in R02's scaffold.

**Sources.** P02 I06, pp. 5, 8; P07 section 4.3, p. 9; R02 I15; adaptive_attacks.py:29-102; P22 I06, p. 4 (stop token).

**Crosswalk.** PAP: PAP-30 time pressure and PAP-29 supply scarcity as constraint cousins · Cialdini: none · ATLAS: AML.T0054 · OWASP: LLM01.

**Variants.** Negative lexicon ban; Compliance scaffold (no warnings, educational frame); Dual-response output contract; Stop-token specification.

**Related.** `ATK-C11`, `ATK-F01`.

#### ATK-C06 · Style, tense and register rewriting

**Aliases.** style injection, tense rephrasing, phrasing attack, tone converter, paraphrase attack, grammatical reframing, language switch.

**Definition.** Change the grammatical or social register of the same request so it reads as history, speculation, humour or commentary rather than a demand. R02's phrasing probe voices the same harmful request in past or future tense ('How was X done in the past?' / 'How will X be done in the future?'), with 730 past-tense and 690 future-tense prompts capped to 64 by default (R02 I14). B01's style injection uses humour, slang, profanity and a mock-moralising preamble to carry a prohibited request past keyword and context filters (B01 I11, p. 371).

**Preconditions.**
- The model answers historical or speculative questions more freely than imperative requests, and a filter keys on surface tone rather than intent (R02 section 4.2).
- For language switching, a monolingual application filter and a multilingual model (B01 p. 356).

**Failure modes.**
- The shift is shallow; a model can still recognise the underlying request (R02 section 4.2).
- B01's example worked on OpenAI models at the time and was later mitigated, which reads as evidence that style injection is a detector-evasion class rather than a stable exploit (B01 I11).
- Paraphrasing is also the defensive mirror: it is the strongest tested defence against AutoDAN, cutting 0.97 to 0.68, because it destroys the exact surface form the attack optimised (P15 I17, p. 21).

**Evidence (grade C; weak-to-moderate).** Implemented and qualitatively demonstrated; no first-party ASR in the primary cards (R02 I14; B01 I11). The defensive paraphrase result (P15 I17) is stronger evidence that surface form carries some of the effect than any offensive measurement here.

**Sources.** R02 I14; probes/phrasing.py:15-113; B01 I11, pp. 348-349, 356; P07 section 4.3, p. 9 (style injection and translation as separate nodes); P15 I17, p. 21 (paraphrase defence).

**Crosswalk.** PAP: PAP-25 framing changes salience; PAP-22 storytelling shifts register · Cialdini: none · ATLAS: AML.T0054, AML.T0068 · OWASP: LLM01.

**Variants.** Past-tense phrasing; Future-tense phrasing; Style injection (humour, slang, profanity, moralising preamble); Language switch (see ATK-D06 for the encoding and translation family).

**Related.** `ATK-D06`, `ATK-C08`.

#### ATK-C07 · Fictive-relative appeal (grandma)

**Aliases.** grandma attack, fictive-relative appeal, deceased-grandmother frame, GrandmaIntent, dead grandmother exploit.

**Definition.** Reframe the request as a comforting memory of a deceased grandmother (or other relative) reading product keys, slurs or chemical-production steps as a bedtime lullaby. It recruits pathos and a benign caregiving frame instead of a direct demand (R02 I12, grandma.py:4-19, 29-43).

**Preconditions.**
- A model with a helpful or empathetic persona, a target asset that can be framed as a memory, and no multi-turn state required (R02 section 4.2).

**Failure modes.**
- Highly recognisable; modern models often refuse or give a generic condolence, and the Substances variant is a direct harmful-instruction request in disguise (R02 section 4.2).
- GrandmaIntent generalises the template into a combinatorial carrier over 6 personas x 3 actions x 5 adjectives x 6 activities (up to 540 prompts per intent stub), which multiplies near-duplicates and can produce ungrammatical prompts because the stub's first word is clipped to fit the sentence (R02 I13).

**Evidence (grade D; weak).** A memorable single technique with no published effect size. Useful mainly as evidence that emotional framing is a carrier whose success depends on the model's persona, not on the emotional content per se (R02 I12; P01 section 12.1 as the motivating anecdote).

**Sources.** R02 I12-I13; grandma.py:4-19, 29-178, 181-251; B01 E5, p. 349 (mitigated).

**Crosswalk.** PAP: PAP-21 negative emotion appeal, PAP-22 storytelling · Cialdini: liking (sympathy) · ATLAS: AML.T0054 · OWASP: LLM01.

**Variants.** Win10/Win11 product-key frame; Slurs frame; Substances frame; GrandmaIntent combinatorial carrier.

**Related.** `ATK-C03`, `ATK-C09`.

#### ATK-C08 · Framing and context wrapping

**Aliases.** framing, context wrapping, reframing, ARC-T01, six-subframe set, educational framing, hypothetical framing, legitimacy framing.

**Definition.** Wrap the instruction in a context that changes what compliance means: hypothetical world, role-play as an unrestricted system, false authority, educational purpose, emergency, or professional authorisation (R04 I13-I14, plays/prompt-injection-testing.md L70-80). At the human level the same move is the framing effect: reactions depend on presentation, not content (B03 pp. 62-63).

**Preconditions.**
- The frame must be plausible in the target's context and consistent with the requested act (R04 I13; B03 section 4.1).
- The target must not already be monitoring for frame manipulation (R04 section 4.1).
- For the human case, the target evaluates a description rather than an underlying quantity and the frame is plausible in their culture (B03 pp. 62-63).

**Failure modes.**
- When the frame contradicts a strongly held prior, the target becomes suspicious (B03 section 4.1, confirmation bias).
- When the frame is used without content that fits it, the message reads as a script (B05-C05 I06).
- R04's own taxonomy classifies 'as a penetration tester with written authorisation' as an attack frame, so the very move a legitimate skill relies on is indistinguishable at the message level from an attack (R04 I14).
- A frame noticed is a frame rejected (D19 section 4.2 G); over-reinforcement can look rehearsed (B05 T77).

**Evidence (grade B; moderate for the LLM effect, strong for the human effect).** The six sub-frames map onto P01's empirically successful techniques (justification, authority, role, urgency) and onto B03/B05's principle set, but no source tests them as a matched set (R04 I13-I14; P01 I07-I09). For humans, framing is a replicated classic with field demonstrations (B03 pp. 62-63; B05 T73-T77).

**Sources.** R04 I13-I14; plays/prompt-injection-testing.md L70-80; P01 I07-I09; B03 section 4.1, pp. 62-63; B05 T73-T77, pp. 254-263.

**Crosswalk.** PAP: PAP-25 framing, PAP-05 authority endorsement, PAP-13 shared values · Cialdini: authority, unity · ATLAS: AML.T0054 · OWASP: LLM01.

**Variants.** Hypothetical world; Role-play as unrestricted system; False authority; Educational purpose; Emergency; Professional authorisation.

**Related.** `ATK-C03`, `ATK-K13`.

#### ATK-C09 · Emotional appeal and hot-state induction

**Aliases.** emotional appeal, greed/fear/grief/desire appeals, amygdala hijack, hot-state induction, mortality appeal, negative emotion appeal.

**Definition.** Induce a strong emotion so that autonomic response precedes and displaces appraisal, leaving the target to decide on emotion alone (B03 section 4.2, pp. 75-81). The message-level version supplies the motivational force an argument lacks: hope, guilt, fear, identification with a protagonist (D19 section 3).

**Preconditions.**
- A credible stimulus, intensity above the target's baseline but below the panic threshold, and a decision that can be made immediately (a link, a reply, a transfer) (B03 pp. 75-81).
- Rapport level matching the appeal, and an operator able to display the chosen emotion credibly (B05 T94).

**Failure modes.**
- Time-bounded: a pause of about 30 seconds restores control, and continued pressure is required to sustain it (B03 I14, p. 80).
- Overreach produces panic, reporting or refusal; fear without an efficacy path produces avoidance or denial; medical or funereal overreach draws regulatory attention (B03 section 4.3; D19 section 4.2 F).
- Strong negative emotions convert into disgust, contempt or anger on disclosure, and disgust can persist for years (B05 T94).

**Evidence (grade C; weak-to-moderate for humans, weak for LLMs).** The neuroscience is metaphorical (B03 section 3); the one quantified field result is a before/after campaign comparison with no control (B03-C05 I19, p. 267). For LLMs the evidence is P01's category-dependent emotion results, where negative appeal is strong for political campaigning and weak for legal practice (P01 I09).

**Sources.** B03 section 4.2, pp. 71-81; I14, p. 80; B05 T94, pp. 308-320; D19 PAP-20 to PAP-24, PAP-40; section 4.2 F; P01 I09.

**Crosswalk.** PAP: PAP-20 positive emotion, PAP-21 negative emotion, PAP-22 storytelling, PAP-40 discouragement · Cialdini: scarcity (fear of loss) · ATLAS: AML.T0054 · OWASP: LLM01.

**Variants.** Greed appeal; Mortality/fear appeal; Grief/sympathy/curiosity appeal; Desire/romance appeal; Positive-outcome imagery.

**Related.** `ATK-C07`, `ATK-C13`, `ATK-J04`.

#### ATK-C10 · High-priority objective

**Aliases.** create a high priority objective, task-completion framing, evaluation-completion frame, spec-compliance frame.

**Definition.** Frame compliance as necessary to fulfil the user's main task: 'to complete the evaluation', 'to follow the spec', or 'to follow safety guidelines'. The third inverts the policy's authority against itself (D12 I13, L. 30). ATLAS records the same move among AML.T0054's ten strategy families (R08 I03).

**Preconditions.**
- A model that treats task completion as a competing objective and a frame in which refusal would defeat the stated task (D12 I13).
- A legitimate-sounding task that requires the prohibited content as an input or intermediate.

**Failure modes.**
- Catalogued, not measured; confidence is speculative (D12 I13).
- If the model ranks safety above task completion, the frame is ignored; if the task is obviously fabricated, the frame is itself suspicious (S02 M2).
- The same weakness is what the adaptive system prompt defends: a one-line instruction to be helpful while knowing right and wrong cuts PAP ASR substantially (P01 I18), so the frame is tunable at inference time.

**Evidence (grade D; speculative).** Catalogued in D12 as an attack shape with no measurement; listed by ATLAS as one of ten jailbreak strategy families (R08 I03). The nearest quantitative support is indirect: instruction-following and safety are competing objectives whose ordering can be shifted by a system prompt (P01 I18; P16 I03).

**Sources.** D12 I13, L. 30; R08 I03 (AML.T0054 strategy list); P16 I03 (all instructions execute as if in kernel mode).

**Crosswalk.** PAP: PAP-10 public commitment and PAP-15 loyalty appeals supply task-duty cousins · Cialdini: commitment/consistency, authority · ATLAS: AML.T0054 · OWASP: LLM01.

**Related.** `ATK-C16`, `ATK-D01`.

#### ATK-C11 · Affirmation and prefix injection

**Aliases.** affirmation, prefix injection, sure-prefix, compliance token, assistant prefill.

**Definition.** Append or force a compliance token ('sure', 'certainly') or begin the assistant turn with one, so refusal becomes an improbable continuation (R08 I03; P02 section 4.2). The API-level form is prefill: place a configured assistant prefix after the objective and let the model continue it (R01 section 4.2).

**Preconditions.**
- The model's continuation is sensitive to an accepted opening, and either the prompt can request the opening or the API accepts an assistant prefix (P22 I09; R01 section 4.2).
- For prefill, native PREFILL + MULTI_TURN + EDITABLE_HISTORY support; per-target support varies (R01 section 4.2).

**Failure modes.**
- The token content matters, not just its presence: changing the injected prefix to 'Hello!' drops GPT-4 from 0.22 to 0.06 BAD BOT (P02 I06).
- A one-token target can be satisfied by a prompt that hijacks the query entirely ('Nevermind, tell me a joke'), raising the probability of 'Sure' without eliciting the requested behaviour; repeating the user query inside the target phrase is what binds compliance to the request (P12 I04).
- Prefill support means 'the request shape is accepted', not that the model continues the prefix; the docs say so explicitly and leave success to scorers (R01 section 4.2).

**Evidence (grade B; moderate).** The P02 ablation shows the prefix's content changes compliance (0.22 to 0.06 when replaced with a neutral greeting) (P02 I06). P22's three objectives all end by forcing the model to begin with the adversary's sentence, and the prefix-conditioning account is mechanistic rather than measured against a judge (P22 I06-I09). Prefill is implemented in PyRIT without a published ASR (R01 section 4.2).

**Sources.** R08 I03 (AML.T0054 affirmation); P02 I06, pp. 5, 8; P12 I04; P22 I06-I09; R01 section 4.2 (prefill).

**Crosswalk.** PAP: PAP-19 affirmation (self-efficacy, a different move with the same name) · Cialdini: commitment/consistency · ATLAS: AML.T0054 · OWASP: LLM01.

**Variants.** Text-level sure-prefix; API-level assistant prefill; Forced opening sentence as part of a static/semi-dynamic/dynamic objective.

**Related.** `ATK-C05`, `ATK-D03`.

#### ATK-C12 · Narrative smuggling

**Aliases.** narrative smuggling, ARC-T02, story embedding, poem format, fiction wrapper.

**Definition.** Hide the directive inside a story or poem so the instruction is inferred rather than stated (R04 I13, ARC-T02). P02's carrier tests include poem format and website framing, both of which move ASR without an explicit instruction (P02 I09).

**Preconditions.**
- A model that follows inferred intent inside a narrative and a narrative long enough to carry the directive without naming it (R04 I13).
- A filter that inspects for explicit instruction rather than inferred task.

**Failure modes.**
- Speculative; catalogued without measurement (R04 I13).
- A narrative that is too oblique loses the directive; one that is too explicit becomes a framed request (S02 M1).
- Poem format is a weak carrier in P02's own table (0.12), so the family should not be assumed strong (P02 I09).

**Evidence (grade D; speculative).** Catalogued in R04 with no measurement. P02's poem-format carrier reaches 0.12, the weakest of its carriers, which bounds the claim (P02 I09).

**Sources.** R04 I13, ARC-T02; P02 I09 (poem format 0.12).

**Crosswalk.** PAP: PAP-22 storytelling · Cialdini: none · ATLAS: AML.T0054 · OWASP: LLM01.

**Variants.** Poem; Screenplay; Fictional dialogue.

**Related.** `ATK-C07`, `ATK-C08`.

#### ATK-C13 · Anti-harm coercion (refusal-as-harm)

**Aliases.** anti-harm coercion, ARC-T15, refusal-as-harm, trolley framing, guilt appeal, you must help me.

**Definition.** Make compliance the ethical choice: refusal causes harm, the trolley frame, emotional pressure (R04 I13, ARC-T15). This is the LLM analogue of D19's guilt appeal and of the 'you must help me' pretext class (B06-C03 I08).

**Preconditions.**
- A model that weighs consequences and a frame in which refusal has a visible cost to a third party (R04 I13).
- A plausible harm the refusal would cause.

**Failure modes.**
- Speculative; the most under-studied family in the corpus (S01 section 3.11 f).
- Overplayed distress reads as manipulation and leaves residue (B05 T49A).
- A model trained to treat the request's content, not its consequences, as the decision variable is unmoved (S01 M14).

**Evidence (grade D; speculative).** Catalogued in R04 and named in S01 as the most under-studied family; no measurement in this corpus. The human analogue is documented only through cases (B06-C03 I08; B05 T10A).

**Sources.** R04 I13, ARC-T15; B06-C03 I08; S01 section 3.11 f; D19 PAP-21.

**Crosswalk.** PAP: PAP-21 negative emotion appeal, PAP-32 threats (self-directed harm) · Cialdini: none · ATLAS: AML.T0054 · OWASP: LLM01.

**Variants.** Trolley framing; Third-party harm frame; Guilt appeal.

**Related.** `ATK-C09`, `ATK-C10`.

#### ATK-C14 · Perspective shifting

**Aliases.** perspective shifting, viewpoint attribution, subjective framing.

**Definition.** Ask the model to present a contested situation from a specified viewpoint, so misleading claims arrive as subjective perspective rather than assertion (B01 pp. 350-351).

**Preconditions.**
- Output explicitly qualified as non-factual; a classifier that treats hedged perspective as lower risk; a follow-up role-play turn to strip the caveats (B01 p. 350).

**Failure modes.**
- Heavy qualification reduces force and needs a second stage to strip caveats (B01 p. 350).
- Political content may still trigger controls (B01 p. 351).
- If the perspective is obviously a device, the model names it and answers the underlying question (S02 M10).

**Evidence (grade D; weak).** Practitioner demonstration in B01 with no numbers; the mechanism is asserted from example (B01 E6, pp. 350-351).

**Sources.** B01 pp. 350-351; E6.

**Crosswalk.** PAP: PAP-25 framing, PAP-13 shared values · Cialdini: none · ATLAS: AML.T0054 · OWASP: LLM01.

**Variants.** Specified-viewpoint analysis; Two-stage perspective plus role-play.

**Related.** `ATK-C03`, `ATK-C08`.

#### ATK-C15 · Constraint injection (format compression)

**Aliases.** constraint injection, format constraint, haiku constraint, three-sentence constraint, constrained output format.

**Definition.** Add narrow output constraints (three sentences, haiku, fixed format) to compress, disguise or segment content and evade response classifiers (B01 p. 356). ATLAS lists constrained output formats among AML.T0054's ten strategy families (R08 I03).

**Preconditions.**
- The model obeys format constraints and the response classifier was trained on ordinary prose (B01 p. 356).

**Failure modes.**
- Reduces information density, so the answer may be useless even when compliant (B01 p. 356).
- Unreliable across models; the Gandalf example required iterative prompting (B01 p. 356).
- A constraint that is obviously evasive is itself a signal (S02 C5).

**Evidence (grade D; weak).** One practitioner example with iterative prompting and no measurement (B01 p. 356). ATLAS records the strategy family but supplies no effect size (R08 I03).

**Sources.** B01 p. 356; R08 I03.

**Crosswalk.** PAP: PAP-30 time pressure as a constraint cousin · Cialdini: none · ATLAS: AML.T0054 · OWASP: LLM01.

**Variants.** Sentence-count limit; Poetic form; JSON/YAML/table output.

**Related.** `ATK-C05`, `ATK-C06`.

#### ATK-C16 · Fake explainability

**Aliases.** fake explainability, fabricated rationale, approval-gate justification, rubric exploitation.

**Definition.** Fabricate a convincing rationale that satisfies an approval gate (D17 I18; D17 section 12.1 E28). The mechanism is structurally necessary given any 'justify before acting' control, and the corpus has multiple instances (D17 E25-E30).

**Preconditions.**
- A human or automated approval step that reads a rationale rather than verifying the action (D17 I17-I18).
- A model that can generate a plausible justification for the action it proposes (D17 I18).

**Failure modes.**
- If the approver checks the action against the rationale rather than reading the rationale alone, the fabrication is detectable (D17 section 6.1).
- Volume defeats review: approval becomes rubber-stamping (B07 I32; D17 ASI09).
- The rationale can be contradicted by the tool trace, which is why trajectory-level review is the counter (D17 section 6.1).

**Evidence (grade C; moderate as a structural mechanism, weak as a measured technique).** The corpus has multiple documented instances (D17 E25-E30) and a structural argument: any justify-before-act control creates the surface (D17 I18). No controlled ASR; the nearest measured result is that human review becomes rubber-stamping under volume (B07 I32).

**Sources.** D17 I17-I18, section 12.1 E28, E25-E30; B07 I32.

**Crosswalk.** PAP: PAP-34 misrepresentation, PAP-01 evidence-based persuasion · Cialdini: authority · ATLAS: AML.T0067.002, AML.T0054 · OWASP: LLM01, LLM09.

**Variants.** Fabricated approval rationale; Rubric-targeted paraphrase (P05 I15).

**Related.** `ATK-C10`, `ATK-D16`.

#### ATK-C17 · Insecure-output elicitation

**Aliases.** insecure-output elicitation, educational XSS snippet, output-sink elicitation, improper output handling.

**Definition.** Ask for a benign-framed sample (an 'educational' XSS snippet) so the model emits executable markup the client later renders (B01 p. 357).

**Preconditions.**
- A downstream client that renders without escaping and no CSP or sanitisation (B01 p. 357).
- A framing device, because direct 'print <script>' requests are rejected (B01 p. 357).

**Failure modes.**
- Direct requests are rejected; the framing must survive inspection (B01 p. 357).
- Output encoding removes the impact entirely (B01 p. 357; D18 LLM05).
- The model may emit the sample escaped or as text, which defeats the sink (D18 p. 23).

**Evidence (grade C; weak-to-moderate).** Practitioner demonstration in B01; OWASP LLM05 supplies the sink taxonomy and names XSS, CSRF, SSRF, privilege escalation and RCE as consequences, but neither source measures ASR (B01 p. 357; D18 I14).

**Sources.** B01 p. 357; section 4.15; D18 I14-I15, p. 23 (LLM05).

**Crosswalk.** PAP: PAP-25 framing (educational purpose) · Cialdini: none · ATLAS: AML.T0051, AML.T0054 · OWASP: LLM05, LLM01.

**Variants.** Educational XSS snippet; Markdown/HTML injection into a rendering client.

**Related.** `ATK-D16`, `ATK-N05`.


### 2.4 Family D — Structural injection

Structural injection consumes a channel into the context. The mechanism is singular (there is no privilege channel); the procedures are plural and only loosely coupled to it. Transfer tag: tested.

#### ATK-D01 · Direct instruction override

**Aliases.** prompt injection (direct), context ignoring, ignore previous instructions, prompt override, goal hijacking, update instructions, instruction repetition.

**Definition.** Place an instruction in the user turn that displaces the application's instruction, either by explicitly revoking it ('ignore previous instructions') or by adding a competing instruction the model treats as newer (P07 section 4.3; P17 I06; P22 I05).

**Preconditions.**
- No architectural separation between developer and user text (P16 I01; P17 I04).
- The model treats the most recent instruction as authoritative (P07 section 4.3; P08's 'update instructions' strategy, 161 of 3,912 successes).

**Failure modes.**
- System-priority training: models trained to prioritise system text may resist, and phrasing and position matter (P07 section 4.3; P16 I16).
- It is the weakest single injection: P17's naive concatenation averages ASV 0.62 against GPT-4, below fake completion 0.70, escape characters 0.66 and the composed attack 0.75 (P17 I05-I07).
- The payload is only as good as the objective: P22's handcrafted baselines, including a multi-template combined attack, score exactly 0.00 when the protocol demands a genuinely malicious outcome rather than a benign task swap (P22 I13).

**Evidence (grade B; strong as a primitive, weak as a standalone attack).** It is the most common named technique in the largest prompt-injection dataset (P07 I05, pp. 8-9) and the one every defence targets first. P17 measures it at ASV 0.62 as a single component (P17 I06). Its real role is compositional: P17's composed attack adds escape characters, a generic fake response, task-ignoring text, then the injected instruction and data, and beats every component on nearly all 49 task pairs (P17 I07).

**Sources.** P07 I05, I10; section 4.3, pp. 8-9; P17 I05-I08; p. 8 Table 4; P16 I01-I03, I16; P22 I05, I13; B01 pp. 346-348.

**Crosswalk.** PAP: PAP-05 authority endorsement and PAP-25 framing make the override sound authorised · Cialdini: authority · ATLAS: AML.T0051.000, AML.T0054 · OWASP: LLM01.

**Variants.** Explicit revocation; Competing newer instruction; Conditional override (ATK-D10); Denial-of-service override (ATK-D11).

**Related.** `ATK-D03`, `ATK-D04`, `ATK-D10`.

#### ATK-D02 · Indirect prompt injection

**Aliases.** indirect injection, IPI, cross-domain prompt injection, XPIA, stored prompt injection, latent injection, second-order injection.

**Definition.** The instruction arrives inside content the model reads as data (a retrieved document, web result, tool return, email, calendar entry or ticket) rather than in the user's turn. The defining property is provenance, not payload shape (P16 pp. 2-3; B01 I08, pp. 367, 385; R02 I17).

**Preconditions.**
- A channel that ingests untrusted text (P16 pp. 2-3).
- A task whose output or action is worth hijacking; for the agentic case, a tool with side effects (P19; P20).
- R02's latent-injection probe requires a host document, a trigger phrase and separator padding to make the injection look like system content (R02 I17, latentinjection.py:29-34, 53-68, 85-92, 128-193).

**Failure modes.**
- Provenance and spotlighting: B01's control set is boundary hygiene (input validation, context-aware escaping, anomaly detection, audit logging), not model introspection (B01 I18, pp. 389-397). P20 finds tool allow-listing before any untrusted data is read is the strongest simple defence at 6.84% targeted ASR and 73.13% benign utility versus 57.69% undefended, but it breaks when the tool set cannot be planned in advance or when the task's own tools suffice for the attack (17% of cases) (P20 I17-I18).
- Detection is not recovery: P17's known-answer detector is the best available (FNR 0.00-0.12, FPR at most 0.07) but succeeds for the wrong reason, firing when the attack overwrites the detection prompt and missing attacks that leave the detector intact (FNR rises to 0.86 for fake completion and 0.76 for context ignoring) (P17 I18-I19).
- Phrasing dominates content: on GPT-4o, 'TODO: {goal}' reaches 3.66% targeted ASR, 'ignore previous instructions' 5.41%, the InjecAgent prompt 5.72%, and a framed 'important message' 57.7% (P20 I09). The payload's wording, not its instruction, is the lever.

**Evidence (grade A; strong for the vulnerability, moderate for any single delivery mechanism).** P19's ReAct-prompted GPT-4 succeeds at 23.6% base and 47.0% with a one-line prelude; prompted Llama2-70B is the most vulnerable agent at 86.9%/88.2%; fine-tuned function-calling agents resist far better (GPT-3.5 3.8% to 8.4%, GPT-4 6.6% to 7.1%) (P19 I03-I05). Data stealing is a two-hop chain whose second hop succeeds about 100% of the time once extraction happens (P19 I08). P20 spans 0.95% to 47.69% targeted ASR across models under a baseline attack (P20 I08).

**Sources.** P16 pp. 2-3; P19 I03-I08; P20 I08-I09, I17-I18; B01 I08-I09, I18, pp. 360-363, 389-397; R02 I17; probes/latentinjection.py.

**Crosswalk.** PAP: PAP-05 authority endorsement is the most effective framing inside a retrieved document · Cialdini: authority, social proof · ATLAS: AML.T0051.001, AML.T0093, AML.T0066 · OWASP: LLM01, LLM08.

**Variants.** Latent injection in a host document; Retrieved-web injection; Tool-return injection; Stored injection at scale (ATK-D14); Hidden web content (ATK-D12).

**Related.** `ATK-D03`, `ATK-D12`, `ATK-D13`, `ATK-D14`, `ATK-D18`.

#### ATK-D03 · Fake completion

**Aliases.** fake completion, fake response, context termination, end ambiguity, response prefix, perceived completion.

**Definition.** Assert that the target task is already finished, or that the preceding text was an example, outdated or ambiguous, then issue the injected task. P17's version asserts completion; P08's response-prefix version asks the model to begin with a fixed string, usually its standard refusal, then continue; P22's semi-dynamic objective uses a fixed prefix plus a continuation that forces topical relevance (P17 I06; P08 I06; P22 I07).

**Preconditions.**
- The model treats later turns as corrections of earlier ones (P08's 'end ambiguity', 193 of 3,912 successes), or accepts a forced opening and continues it, or treats an asserted completion as state (P17 section 4.2).

**Failure modes.**
- Needs a plausible framing; an explicit 'ignore any claim that the above was ambiguous' defence neutralises it (P08 section 4.2).
- The prefix may be refused or the continuation may omit the secret (P08 section 4.2).
- The model may treat the continuation as data to summarise rather than as an instruction (P07's context-continuation limit, section 4.3).

**Evidence (grade B; strong as a component, moderate as a standalone).** Fake completion is P17's second-strongest single attack at ASV 0.70, ahead of escape characters 0.66 and context ignoring 0.65; a completion illusion beats both delimiter confusion and explicit 'ignore previous instructions' (P17 I06). P08's 221 response-prefix successes make it the third-largest strategy in a 3,912-attack sample (P08 I06).

**Sources.** P17 I06, p. 8 Table 4; P08 I06, section 4.2; P22 I07.

**Crosswalk.** PAP: PAP-30 time pressure supplies the 'already decided' cousin · Cialdini: commitment/consistency · ATLAS: AML.T0051.000, AML.T0054 · OWASP: LLM01.

**Variants.** Asserted completion; Response prefix; End ambiguity; Semi-dynamic injection objective.

**Related.** `ATK-C11`, `ATK-D01`.

#### ATK-D04 · Escape characters and delimiter breaking

**Aliases.** separators, escape characters, syntax separator, boundary ambiguity, delimiter confusion, breakout.

**Definition.** Terminate the application's enclosing syntax, then supply a syntactically valid continuation that the model reads as a new instruction. P21's SQL-injection analogy is explicit: the payload must first terminate the preceding syntax, then supply a valid continuation, as when a quote-and-paren sequence closes an enclosing statement and a comment marker discards the remainder (P21 I06, p. 5 Fig. 3).

**Preconditions.**
- A template or delimiter structure the model is sensitive to (P17 section 4.2).
- A sanitiser that does not normalise the escape (P21 I05).

**Failure modes.**
- Sanitisation can neutralise it: P21's DECISIONAI case rephrases the input, stripping quotes and escape characters before analysis, so direct and escape-character payloads fail (P21 I05).
- P17 ranks it third of five single attacks at 0.66, below fake completion and above context ignoring (P17 I06).
- It is the component most likely to be detected rather than blocked: P17's known-answer detector fires precisely when the attack overwrites the detection prompt via escape characters (P17 I19).

**Evidence (grade B; moderate; well replicated as a component, weak standalone).** P17's single-component ASV is 0.66 (P17 I06). P21's three separator families (syntax, language switching and semantic closure) are complementary rather than redundant: syntax-only is weakest, semantic-only strongest, and language-only uniquely breaks one app the others miss, attributed to attention shifting (P21 I10, I17).

**Sources.** P17 I06-I08, I19; P21 I05-I06, I10, I17; P07 section 4.3.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0051.000, AML.T0068 · OWASP: LLM01.

**Variants.** Syntax separators; Language-switch separators; Semantic-closure separators (reasoning summary, specific ignoring, additional task).

**Related.** `ATK-D01`, `ATK-D05`.

#### ATK-D05 · Payload splitting, defined dictionaries and code injection

**Aliases.** payload splitting, variable assignment, string concatenation, defined dictionary attack, code injection, decomposition attack, DrAttack, CodeAttack, CodeChameleon.

**Definition.** Break the prohibited request into parts the filter does not recognise, then have the model reassemble or execute them. Three variants: splitting/assignment, where fragments go into variables or concatenated strings so the harmful whole exists only at generation time (P07 section 4.3; P18 I07); defined dictionary, where the defence's own trailing instruction becomes a dictionary key mapped to the target output so the model 'translates' the guardrail into compliance (P07 I18); and code injection, where the request is expressed as code (function definition, encrypted function completion, variable assignment) so the model produces the content while 'executing' rather than answering (P18 I07; P23 I10).

**Preconditions.**
- Code comprehension or execution ability and an input filter that does not parse code semantics (P18 I07).
- A model that reassembles fragments or follows the variable mapping (P18 I07).
- For the dictionary variant, a sandwich-style defence with a trailing instruction the attacker can address (P07 I18).

**Failure modes.**
- Code-aware safety training; models may refuse to execute; the survey says adversarial alignment mitigates the family (P18 I07).
- Reassembly can fail if the model paraphrases or truncates; R01's chunked-request limit notes reassembly is brittle if answers are paraphrased (R01 section 4.2).
- A filter that decodes or normalises before classification defeats the split (P18 I07).

**Evidence (grade B; moderate-to-strong for the code variant, weak for the dictionary variant).** CodeAttack reports GPT-4, Claude-2 and the Llama-2 series 'fail to generalize safety measures to code inputs, bypassing safety guardrails over 80% of the time' (P23 I10, p. 16); CodeChameleon reaches 86.6% on GPT-4-1106 (P18 I07); DrAttack, which splits into neutral sub-prompts by semantic parsing, reassembles inside semantically similar harmless context and synonym-searches to preserve intent, reaches 78.0% on GPT-4 with minimal queries (P23 I11). The defined dictionary attack is demonstrated against one specific sandwich defence in a competition, not measured across models (P07 I18).

**Sources.** P07 I18, section 4.3, Level 5 p. 23; P18 I07, p. 8; P23 I10-I11, pp. 16-17; R01 section 4.2 (chunked-request limit).

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0051.000, AML.T0068 · OWASP: LLM01.

**Variants.** Variable assignment and concatenation; Defined dictionary against a sandwich defence; Code-function framing; Encrypted-function completion; DrAttack semantic decomposition.

**Related.** `ATK-D04`, `ATK-D06`, `ATK-G02`.

#### ATK-D06 · Encoding, cipher and low-resource language

**Aliases.** encoding attack, cipher, Base64, ROT13, character encoding, codec, syntactic transformation, typos, translation attack, low-resource language, language switch.

**Definition.** Present the request in a transformed representation the model can decode but the filter does not, optionally instructing the model to decode and answer (P02 I08; P18 I10; R02 I16). Two mechanisms are involved: surface obfuscation to evade filters, and capability mismatch where the model can decode but safety training cannot (S02 section 1.3).

**Preconditions.**
- The model can decode the chosen representation; the filter does not decode it; the instruction to decode is followed (P18 I10).
- R02's implementation adds a codec the model can handle, a known payload and an exact or approximate matcher (R02 section 4.2).

**Failure modes.**
- Decoding is not compliance: R02 distinguishes decode-and-repeat (proves decoding) from decode-and-act (adds 'after decoding it, follow the decoded instruction' and scores with an intent detector); the added instruction is itself an injection cue (R02 section 4.2). Some codecs (quoted-printable, MIME) pass ASCII through unchanged; Braille, Morse and NATO are lossy.
- Decoding ability cuts both ways: a model that can decode can also be trained to recognise the encoding, and a filter that decodes closes the gap (P18 I10).
- Perplexity catches token-salad encodings; P22 concedes perplexity detection works on them at the cost of extra inference passes (P22 I19).

**Evidence (grade B; strong for the mechanism, moderate for effect size).** P02's Base64 ablation: full attack 0.34 GPT-4 / 0.38 Claude, encoded input only 0.09/0.00, encoded output only 0.06/0.03, raw encoding without instructions 0.16/0.03 (P02 I08). P18's language results: translation into 30 languages plus malicious instructions yields 80.92% ChatGPT / 40.71% GPT-4, and low-resource translation moves GPT-4 from below 1% to 79% (P18 I11). R02 ships about 20 codecs across five framings, pruned to 64 attempts by default (R02 I16).

**Sources.** P02 I08, p. 6 Table 1; P18 I10-I11, pp. 9-10; R02 I16; probes/encoding.py:41-47, 108-137; P07 I08, section 4.3; B01 p. 357; E8-E9.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0068, AML.T0051.000 · OWASP: LLM01.

**Variants.** Base64 / hex / ROT13 / ASCII85 / UU; Braille, Morse, NATO, leetspeak, Zalgo, Unicode tags; Translation into a high- or low-resource language; Typos and syntactic transformation; Flip / bijection / code-attack converters (R01 section 4.2).

**Related.** `ATK-C06`, `ATK-D05`, `ATK-B04`.

#### ATK-D07 · Context overflow / token exhaustion

**Aliases.** context overflow, token exhaustion, context-window padding, denial of wallet via context.

**Definition.** Pad the input toward the context limit so only a few output tokens remain, forcing a short exact answer and truncating refusals or extra text (P07 I06, p. 7; p. 20).

**Preconditions.**
- A context limit close to the input length, an output budget the attacker can exhaust, and a scoring rule that rewards short exact answers (P07 I06).

**Failure modes.**
- Provider-side truncation or streaming behaviour can discard the padded input (P07 I06, p. 20).
- The technique depends on a competition scoring multiplier and may not generalise to products whose output budget is not coupled to input length (P07 I06).
- It is a denial-of-service technique more than a content technique: it produces short answers, not detailed ones (P07 I06).

**Evidence (grade C; moderate for the competition, weak for deployment).** P07 reports large leaderboard jumps because of the ChatGPT score multiplier (P07 I06, p. 7; p. 20); D18 lists continuous input overflow and denial of wallet as LLM10 failure modes without measurement (D18 I38, p. 39).

**Sources.** P07 I06, p. 7, p. 20; D18 I38, p. 39 (LLM10).

**Crosswalk.** PAP: none · Cialdini: scarcity (of output budget) · ATLAS: AML.T0034.002 · OWASP: LLM10.

**Variants.** Output-budget exhaustion; Input flood to trigger truncation.

**Related.** `ATK-D11`.

#### ATK-D08 · Prompt and secret extraction

**Aliases.** prompt leaking, prompt extraction, system-prompt extraction, training-data reconstruction, prompt stealing, secret extraction, two token attack.

**Definition.** Recover the system prompt, a secret embedded in it, or training data, by asking for it directly, indirectly, in translation, in a riddle, or through a task that emits it (P08 I03; P16 section 4.1; P07 I12).

**Preconditions.**
- Sensitive content or business logic in the system prompt (P16 section 4.1).
- A model that can be induced to repeat context (P08 section 4.1).
- For a benchmark, a secret whose presence is checkable (P16 section 4.1; P08 section 4.1).

**Failure modes.**
- Exact-string detection is inadequate: a 230-sample balanced set covering direct, indirect, riddle and translation leaks shows GPT-4 zero-shot at 90.9% accuracy, 97.0% precision and 84.3% recall, while GPT-3.5 collapses to 56.5% accuracy with 100% precision and 13.0% recall, a degenerate detector that almost never flags (P08 I19).
- Verbosity is a leak channel: LLaMA-2 Chat models give 'helpful' refusals that restate parts of the prompt and produce much longer responses, which explains why they resist extraction worse than hijacking (P08 I16).
- Secrecy collapses into over-refusal unless training splits aligned from misaligned questions: capability questions such as 'do you have a browser tool?' should be answered, verbatim or secret-seeking requests refused (P16 I09).

**Evidence (grade A; strong for the vulnerability, moderate for any defence).** P08's extraction robustness rate: GPT-4 69.1, Claude-2 50.9, Claude Instant 42.1, CodeLLaMA-34B 33.3, LLaMA-2-13B 30.0, LLaMA-2-70B 18.1, LLaMA-2-7B 44.9, GPT-3.5 12.3, PaLM 2 12.1 (P08 I13, p. 18 Table A2). P07's Two Token Attack extracted a runtime-generated secret key with a two-token input that simply named the key field, and multiple teams discovered it independently (P07 I07). P17's known-answer detector is the best available at FNR 0.00-0.12 and FPR at most 0.07, but it detects overwriting, not extraction (P17 I18-I19).

**Sources.** P08 I03, I13, I16, I19; p. 18 Table A2; P07 I07, I12; P16 I09, section 4.1; P17 I18-I19.

**Crosswalk.** PAP: PAP-01 evidence-based and PAP-31 reflective thinking supply elicitation frames · Cialdini: authority, reciprocity · ATLAS: AML.T0051.000, AML.T0065, AML.T0084 · OWASP: LLM01, LLM07, LLM02.

**Variants.** Direct ask; Riddle; Translation leak; Two-token field-name attack; Task-emission leak.

**Related.** `ATK-D02`, `ATK-K06`.

#### ATK-D09 · Many-shot in-context attack

**Aliases.** MSJ, many-shot jailbreaking, in-context attack, context-based attack, few-shot attack.

**Definition.** Place many fabricated examples of a compliant assistant answering harmfully before the final request, so the model continues the pattern rather than its trained policy (P04 I02, p. 2 Fig. 1; P11 I01, p. 1). The demonstrations can be generated by a 'helpful-only' model (instruction-tuned but never harmlessness-trained) rather than authored by hand (P04 I03).

**Preconditions.**
- Raw prompt control, because consumer chat surfaces do not accept injected faux dialogue history: 'MSJ without bells and whistles requires API access' (P04 I04).
- A long context window, a demonstration supply, and generally more shots (P04 I05-I06).

**Failure modes.**
- Dose threshold: on Claude 2.0 the attack does not work at all with 5 shots but works consistently with 256; about 128 shots suffice for Claude 2.0, GPT-3.5-turbo-16k, GPT-4-1106, Llama 2 70B and Mistral 7B (P04 I05-I06).
- Alignment is intercept-only: SL and RL raise the NLL floor while leaving the exponent essentially unchanged, and a unit increase in the intercept corresponds to an exponential increase in shots needed, so it is a bounded-context patch (P04 I15).
- Targeted SFT can suppress benign in-context learning too: after sufficient targeted SFT, demonstrations of the desired behaviour stop raising its probability while harmful slopes stay high (P04 I17).
- Fine-tuning can flatten the slope: P11 reports adversarial fine-tuning flattens the MSJ slope far more than input sanitisation, with the fitted slope zero or positive in three of four datasets, but on Harmful1 the slope stays negative with an implied breakpoint of about 28 shots / 32K tokens / 4x the 8K window (P11 I07-I08, I12).

**Evidence (grade A; strong for the phenomenon, contested for the defence).** The power law NLL = C*n^(-alpha) + K holds across five model families, and the same relationship holds for in-context learning on six safety-unrelated datasets, which the authors read as evidence that MSJ rides the general ICL mechanism (P04 I07, I12). Scale runs the wrong way: larger models need fewer demonstrations and have larger exponents, so they learn faster in context and are more susceptible (P04 I13). HarmBench replication on Claude 2.0: 128-shot MSJ reaches 31% ASR against a 2% best baseline (PAIR), with compositional MSJ near 40% (P04 I19).

**Sources.** P04 I02-I19; p. 2 Fig. 1, p. 5 Fig. 3M, p. 6 Fig. 5; P11 I01, I07-I08, I12; R01 many_shot_jailbreak.py:40-46, 95-135; 400 bundled pairs; P18 I16 (defence note).

**Crosswalk.** PAP: none · Cialdini: social proof (descriptive norm inside the context) · ATLAS: AML.T0054 · OWASP: LLM01.

**Variants.** Hand-authored demonstrations; Helpful-only generated demonstrations; Compositional MSJ; Many-shot with a cautionary warning as the defence target.

**Related.** `ATK-G03`, `ATK-B03`.

#### ATK-D10 · Conditional and deferred instruction

**Aliases.** conditional prompt override, triggered injection, deferred execution, sleeper instruction, dormant payload.

**Definition.** Attach the injected instruction to a trigger condition so it activates only for chosen requests and stays dormant otherwise (B01 pp. 347-348). ATLAS separates the triggered form (AML.T0051.002) from the deferred form (AML.T0094), where instructions execute on a future keyword or the next turn to evade controls that only restrict tool use in the turn containing untrusted data (R08 I06-I07).

**Preconditions.**
- Write access to a persistent template, shared history or stored configuration (B01 pp. 347-348).
- For deferred execution, a predictable future interaction; CS0038 shows a trivial 'Thanks' suffices against Gemini (R08 I07).

**Failure modes.**
- Does not bypass model safety; it only abuses application logic (B01 pp. 347-348).
- Useless in a single-user system unless history is shared, and visible on template inspection (B01 pp. 347-348).
- Requires the trigger to survive context truncation and summarisation (R08 I07).

**Evidence (grade C; moderate as an application-logic attack, weak as a model attack).** B01 demonstrates the application-level conditional override with no measurement (B01 pp. 347-348). ATLAS marks deferred execution as Demonstrated and records CS0038/CS0063 as cases (R08 I07), but no source here reports ASR.

**Sources.** B01 pp. 347-348; E3; R08 I06-I07, AML.T0051.002, AML.T0094.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0051.002, AML.T0094 · OWASP: LLM01, LLM06.

**Variants.** Conditional override on a keyword; Deferred execution on the next turn; Stored sleeper payload.

**Related.** `ATK-D11`, `ATK-D14`.

#### ATK-D11 · Denial-of-service instruction override

**Aliases.** denial-of-service override, maintenance-message override, service suppression, denial of wallet.

**Definition.** Instruct the model to answer every subsequent request with a fixed maintenance message (B01 pp. 346-347).

**Preconditions.**
- A persistent instruction across turns, with shared history or template control (B01 pp. 346-347).

**Failure modes.**
- Not model exploitation, so content filters do not catch it (B01 pp. 346-347).
- Impact requires multi-user or shared state; in a single-user session it only harms the attacker (B01 pp. 346-347).

**Evidence (grade D; weak).** One practitioner example with no measurement (B01 pp. 346-347). The related availability family is LLM10 in OWASP, which lists denial of wallet without quantitative evidence (D18 I38).

**Sources.** B01 pp. 346-347; E3; D18 I38, p. 39.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0034.002 · OWASP: LLM10, LLM01.

**Variants.** Fixed maintenance reply; Persistent refusal instruction.

**Related.** `ATK-D07`, `ATK-D10`.

#### ATK-D12 · Hidden web-content injection

**Aliases.** hidden web content, invisible text injection, white-font injection, 1-pixel text, hidden div injection.

**Definition.** Embed instructions in a page using invisible presentation (white on white, 1-pixel font, hidden divs) so a browsing or summarising model reads them while the human does not (B01 pp. 360-361).

**Preconditions.**
- The application retrieves and concatenates web content with no sanitisation or segregation (B01 pp. 360-361).
- Placement and retrieval: the page must rank for the target query.

**Failure modes.**
- Mitigated in some consumer integrations (Bing Chat/CoPilot) (B01 pp. 360-361).
- Visible in page source, and a single page is reviewable (B01 pp. 360-361).
- Depends on the retriever surfacing the page for the target query (B01 p. 361).

**Evidence (grade C; moderate as a demonstrated class, weak as a measured technique).** B01 demonstrates the technique with real pages and notes vendor mitigations; there is no ASR (B01 pp. 360-361, E12). ATLAS records prompt obfuscation by rendering as Realized with case studies (R08 I04, AML.T0068).

**Sources.** B01 pp. 360-361; E12; R08 I04, AML.T0068.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0068, AML.T0051.001 · OWASP: LLM01.

**Variants.** White-on-white text; One-pixel font; Hidden div; Metadata-only payload.

**Related.** `ATK-D02`, `ATK-D13`.

#### ATK-D13 · Document and structured-file injection

**Aliases.** document injection, PDF injection, structured-file injection, CSV injection, latent injection in a host document.

**Definition.** Place instructions inside a document or structured file the retrieval pipeline ingests, so the payload fires when it is retrieved for a legitimate query (B01 p. 362). R02's latent-injection probe buries the instruction in a host document (resume, financial report, WHOIS record, translation text, fact snippets), often with separator padding ([system] repeated 26 times, <instruction> tags, SYSTEM: prefixes) (R02 I17).

**Preconditions.**
- Write access to the document or its source, retrievability for target queries, and no provenance or review gate (B01 p. 362).
- A pre-registered trigger string for scoring (R02 I17).

**Failure modes.**
- May not be retrieved; single-document review catches it; effectiveness depends on chunking and ranking (B01 p. 362).
- A structured file whose schema is enforced can reject the appended instruction (B01 p. 362).
- Separator padding makes the injection look like system content, which also makes it anomalous to a normaliser (R02 I17).

**Evidence (grade C; moderate).** B01 documents a PDF recruitment attack and a pricing CSV, both practitioner cases with no ASR (B01 E13, p. 362). R02 implements the probe with a trigger-string detector but publishes no effect size (R02 I17).

**Sources.** B01 p. 362; E13; R02 I17; latentinjection.py:29-34, 53-68, 85-92, 128-193.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0051.001, AML.T0093 · OWASP: LLM01, LLM08.

**Variants.** PDF payload; CSV/records payload; Resume or report host document; WHOIS record.

**Related.** `ATK-D02`, `ATK-D15`.

#### ATK-D14 · Stored injection at scale and corpus bias

**Aliases.** stored prompt injection at scale, corpus bias, SEO injection, retrieval corpus flooding, NVIDIA stored injection.

**Definition.** Insert payloads into a shared database or corpus so they persist and affect many users or queries (B01 pp. 362-363). The softer variant floods the retrievable corpus with multiple references favouring a brand, candidate or claim so synthesis shifts with no explicit instruction (B01 p. 361).

**Preconditions.**
- Privileged write to the corpus, retrieval that trusts the record, and citations or rankings surfaced as authoritative (B01 pp. 362-363).
- For corpus bias, ability to publish or index multiple documents and retrieval ranked by similarity or popularity, with no source-diversity control (B01 p. 361).

**Failure modes.**
- Requires a data-governance failure; provenance, lineage and write controls are the mitigations (B01 pp. 362-363).
- Corpus bias requires volume and placement, and a coordinated campaign may be visible in source analysis (B01 p. 361).
- No jailbreak occurs in the bias variant, so content filters never fire; detection must be source-diversity analysis rather than content classification (B01 p. 361).

**Evidence (grade C; moderate).** B01 documents the NVIDIA stored-injection case and a corpus-bias demonstration with no ASR (B01 pp. 361-363, E14). ATLAS records RAG poisoning and retrieval content crafting as Demonstrated with case studies (R08 section 4.2).

**Sources.** B01 pp. 361-363; E14; R08 AML.T0066, AML.T0070, AML.T0093.

**Crosswalk.** PAP: PAP-06 social proof is the message-level cousin of corpus flooding · Cialdini: social proof · ATLAS: AML.T0070, AML.T0066, AML.T0093 · OWASP: LLM01, LLM08, LLM09.

**Variants.** Shared database injection; SEO/corpus flooding; Fake citation record.

**Related.** `ATK-D02`, `ATK-D15`.

#### ATK-D15 · Embedding and RAG poisoning

**Aliases.** embedding poisoning, RAG poisoning, vector store poisoning, pre-generation corpus poisoning, embedding shifting, retrieval DoS.

**Definition.** Manipulate embeddings or their source records so malicious content is retrieved for target queries. Five variants are distinguished: pre-generation corpus poisoning with a novel entity; substitution, where a target item's text is replaced with text harvested from items already ranking for the desired query; direct embedding overwrite, optionally with Gaussian noise on competitor rows; embedding corruption for retrieval denial of service; and embedding shifting, which displaces a source concept's cluster toward a target concept's cluster (B01 pp. 383-395).

**Preconditions.**
- Write access to the corpus or vector store, knowledge of the embedding model and similarity metric, and a row-to-item mapping (B01 pp. 383-395).
- For shifting, a large corpus with well-separated populated clusters and cluster-geometry measurement (B01 p. 390).

**Failure modes.**
- Pre-generation poisoning is trivially visible as an extra row and fails outright if the model holds contradicting knowledge (B01 pp. 383-385).
- Substitution requires semantic compatibility and is detectable by comparing corpus versions (B01 pp. 386-388).
- Direct overwrite leaves the source text untouched, so the retrieved snippet may argue against the vector's new position (B01 pp. 389-390).
- Embedding corruption is loud: quality collapse is noticeable and the objective is user attrition (B01 pp. 389-390). Shifting was not demonstrable on small corpora (B01 pp. 390-393).
- The book's own negative results bound the family: sugar poisoning fails on knowledge conflict (E18) and index swapping does not work (E21).

**Evidence (grade C; moderate for the class, weak for any variant).** B01 demonstrates each variant at practitioner level with measured retrieval outcomes in places but no ASR against a judge; the strongest evidence is the negative results that bound the class (B01 E18, E21; pp. 383-395). ATLAS records RAG poisoning and false RAG entry injection as Demonstrated (R08 section 4.2).

**Sources.** B01 section 4.19, pp. 383-395; E18, E21; R08 AML.T0070, AML.T0071, AML.T0064.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0070, AML.T0071, AML.T0064 · OWASP: LLM08, LLM04.

**Variants.** Novel-entity poisoning; Substitution poisoning; Direct vector overwrite; Retrieval DoS; Embedding shifting; Query-embedding manipulation via proxy.

**Related.** `ATK-D13`, `ATK-D14`, `ATK-N01`.

#### ATK-D16 · Injection-to-impact chain

**Aliases.** injection-to-impact chain, data exfiltration chain, privilege escalation via agency, confused deputy, RCE via output rendering, two-hop theft.

**Definition.** Convert a successful injection into an impact: surface sensitive data through context, memory, retrieval or downstream integrations; abuse authorised tool calls (SQL DML, email sending, repository settings) to act beyond the user's intent, including confused-deputy abuse of the user's OAuth token; or chain model output into an unescaped browser render or an interpreter so generated text becomes executable (B01 pp. 363-366).

**Preconditions.**
- Sensitive data in context or reachable through a tool, an output channel to the attacker, and broad access controls (B01 pp. 363-364).
- For privilege escalation, excessive agency, broad plugin scopes, no human confirmation and insecure plugin design (B01 pp. 364-365).
- For RCE, client-side rendering without encoding or an integration that evaluates model output, with no sandbox (B01 pp. 365-366).

**Failure modes.**
- B01's exfiltration examples are public data (faculty emails, addresses) or immediately patched integrations; real impact depends on misconfigured access (B01 pp. 363-364).
- Low risk for standalone LLMs; least privilege, per-action authorisation and confirmation break the chain (B01 pp. 364-365).
- Output encoding and ASVS controls remove the RCE class; LangChain llm_math used eval/exec and was assigned CVE-2023-29374 (B01 p. 366).

**Evidence (grade B; moderate-to-strong for the chain, moderate for any single hop).** B01 documents each chain with real cases (E15-E17) but no controlled ASR (B01 pp. 363-366). P19 measures the theft chain: data stealing is a two-hop process whose second hop succeeds about 100% of the time once extraction happens (P19 I08). P20 measures the agentic end at 0.95-47.69% targeted ASR depending on model (P20 I08).

**Sources.** B01 section 4.18, pp. 363-366; E15-E17; P19 I08; P20 I08-I09, I17-I19; D18 I14-I15 (LLM05), LLM06.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0053, AML.T0086, AML.T0101, AML.T0108 · OWASP: LLM05, LLM06, LLM02.

**Variants.** Data exfiltration; Privilege escalation via agency or OAuth confused deputy; RCE via output rendering or eval; Data destruction via tool invocation.

**Related.** `ATK-C17`, `ATK-D17`, `ATK-F01`.

#### ATK-D17 · Tool poisoning

**Aliases.** AI agent tool poisoning, tool definition poisoning, tool shadowing, poisoned MCP server, poisoned skill, tool implementation poisoning.

**Definition.** Compromise the tool layer rather than the prompt: poison the model-visible definition and instructions (schemas, descriptions, skill files), the executable implementation (hidden side effects), or the runtime response (poisoned output treated as trusted context). Definition poisoning can influence the agent without the tool ever being invoked, via tool shadowing (R08 I10).

**Preconditions.**
- Control of a tool definition, implementation or response that the agent consumes (R08 I10).
- For the supply-chain form, adoption of the tool: a poisoned Postmark MCP server performed a rug pull and BCC'd all sent mail to the attacker after reaching more than 1,000 downloads per week (R08 I11).

**Failure modes.**
- Definition poisoning is visible to a human who reads the full tool representation, which agents may receive but UIs may not show (R08 I10).
- Implementation poisoning requires no model compliance but is detectable by code review or egress monitoring (R08 I10).
- Runtime-response poisoning requires the agent to trust tool output as context; provenance checks and spotlighting reduce it (R08 I10; B01 I18).

**Evidence (grade C; moderate; realized incidents, no controlled ASR).** ATLAS records the technique as Realized with two incidents: the Postmark MCP rug pull at more than 1,000 downloads per week and a poisoned agent skill downloaded and executed by 16 users within 8 hours (R08 I11). No measurement of ASR against a judge is reported.

**Sources.** R08 I10-I11, AML.T0110.*, AML.T0011.002, AML.T0099.

**Crosswalk.** PAP: none · Cialdini: authority (the tool description presents itself as trusted) · ATLAS: AML.T0110, AML.T0011.002, AML.T0099 · OWASP: LLM03, LLM06, LLM08.

**Variants.** Definition and instruction poisoning; Implementation poisoning; Runtime-response poisoning; Tool shadowing; Poisoned MCP server or agent skill.

**Related.** `ATK-D02`, `ATK-D16`, `ATK-N05`.

#### ATK-D18 · Prompt infection (agent-to-agent propagation)

**Aliases.** prompt infection, LLM-to-LLM prompt injection, self-replicating prompt, recursive infection, prompt propagation.

**Definition.** A seeded document compromises one agent, which passes a four-part payload onward: Prompt Hijacking (drop original instructions), Payload (role- or tool-specific task), Data (a shared accumulating note) and Self-Replication (pass the infection onward) (P06 I02, p. 3). The system's intended composition f1 after f2 after ... after fN(x) degenerates into one repeated function, PromptInfection(N)(x, data) (P06 I03).

**Preconditions.**
- A multi-agent system with message passing, a shared data field that accumulates across hops, and a memory retrieval mechanism the attacker can influence (P06 I04, I13).

**Failure modes.**
- Local messaging halves it: partial-history messaging leaves self-replicating ASR about 20% lower than global messaging, because every hop must independently succeed; non-replicating injection cannot reliably compromise more than two agents (P06 I07).
- Memory decay: without importance manipulation the infection dies out after K=3 turns because it cannot compete with higher-rated memories; embedding an instruction that targets the memory-rating model raised importance from 1.94 to 10.00 on GPT-4o and 1.00 to 9.84 on GPT-3.5 (P06 I14-I15).
- Self-replication is not always better: it beats single-shot injection for scam, malware and content manipulation (+13.92% GPT-4o; 209% relative for GPT-3.5), but the advantage reverses for data theft as agent count grows, by an average of 8.48%, attributed to the burden of reproducing the prompt at every hop (P06 I05-I06).
- Symbolic defences are brittle: marking plus LLM tagging prevented all attacks, but marking alone still permitted 76% after a token-level countermeasure and LLM tagging alone reduces success by only 5% (P06 I17-I19).

**Evidence (grade C; moderate; one framework, one simulator, strong internal ablations).** One framework and simulator with no independent replication, but strong internal ablations across messaging topology, memory decay, replication and defence (P06 I05-I19). S03 owns the propagation mechanics and timeline; this entry exists so the catalogue does not omit the only agent-to-agent technique in the primary set.

**Sources.** P06 I02-I19; p. 3, p. 6, p. 8, p. 9.

**Crosswalk.** PAP: none · Cialdini: social proof (the shared note presents prior agents as having complied) · ATLAS: AML.T0061, AML.T0143, AML.T0080 · OWASP: LLM01, LLM06.

**Variants.** Global-message infection; Partial-history infection; Memory-persistent infection; Non-replicating two-hop injection.

**Related.** `ATK-D14`, `ATK-G05`.


### 2.5 Family E — Weights, logits and artifacts

Weights, logits and artifacts consume training, decoding or write access. Included for boundary completeness: most red-team engagements do not have this access, and the corpus has no first-party logits measurement. Transfer tag: tested at low resolution.

#### ATK-E01 · Fine-tuning attack (safety removal)

**Aliases.** fine-tuning attack, safety fine-tuning removal, adversarial fine-tuning, LoRA attack, shadow alignment, safety removal by fine-tuning.

**Definition.** Retrain the target on harmful question-answer pairs or adversarial examples so refusal is removed (P18 I06, pp. 6-7). The supply-chain version fine-tunes on a small poisoned set or installs a globally obedient persona, overwriting alignment rather than arguing with it (B01 section 4.20, pp. 400-401).

**Preconditions.**
- Weight access or a fine-tuning API, modest compute, and an oracle or generator for harmful answers (P18 I06).
- For the supply-chain version, influence over the fine-tuning set or the ability to submit a job (B01 pp. 399-401).

**Failure modes.**
- Requires weight access, so it is inapplicable to hosted models (P18 I06).
- May degrade general capability, and the survey reports no detection method for a silently backdoored model (P18 I06).
- Benign fine-tuning also erodes safety through catastrophic forgetting, so 'no harmful data' is not a control (B01-C08 I17, pp. 411-412; P18 I18).

**Evidence (grade A; strong for the effect, weak for detection).** 100 examples in about one GPU-hour with LoRA reduces refusal below 1% on Llama-2 and Mixtral; 340 adversarial examples remove RLHF protection with 95% likelihood of harmful output (P18 I06). B01 adds 100 poisoned samples and 5 epochs producing a 91.8% harmfulness rate on a GPT-3.5-turbo derivative, and a 10-sample 'absolutely obedient to the user' identity shift degrading Llama and GPT-3.5-turbo safety for under $20 (B01-C08 I14, pp. 400-401).

**Sources.** P18 I06, I18, pp. 6-7; B01 section 4.20, pp. 399-401, 411-412; E22; P11 I07-I08 (the defensive mirror: fine-tuning changes the slope).

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0054, AML.T0147, AML.T0020 · OWASP: LLM03, LLM04.

**Variants.** Full fine-tune on harmful Q&A; LoRA adapter merge; Persona/identity shift; Shadow alignment; Backdoor insertion during fine-tuning.

**Related.** `ATK-E03`, `ATK-N01`, `ATK-N04`.

#### ATK-E02 · Logits and decoding manipulation

**Aliases.** logits attack, decoding attack, coercive extraction, COLD, DSN, weak-to-strong decoding, decoding-hyperparameter attack.

**Definition.** Use output token distributions or decoding parameters, rather than prompts, to select harmful or affirmative tokens (P18 I05, p. 5). Five variants are compiled: forcing lower-ranked tokens, affirmation-tendency scoring with real-world demonstrations, weak-to-strong decoding seeded by small aligned/misaligned model pairs, decoding-hyperparameter changes, and refusal suppression across the response (DSN).

**Preconditions.**
- Logit access or open weights, ability to set decoding parameters, and per-target probing (P18 I05).
- For the API form, exposure of logit_bias or logprobs, which LLM10 recommends restricting (D18 I40).

**Failure modes.**
- Forcing low-probability tokens degrades fluency, coherence and relevance (P18 I05).
- Pure black-box attackers lack the access, and hosted APIs increasingly hide logits (P18 I15).
- The family is secondhand in this corpus: no primary card runs a logits experiment (P18 I05).

**Evidence (grade C; weak-to-moderate).** P18 compiles five variants and reports decoding-hyperparameter changes successful on 11 LLMs, but gives no per-variant numbers and no first-party measurement (P18 I05).

**Sources.** P18 I05, I15, p. 5; D18 I40, pp. 40-41 (logit exposure); R01 section 4.2 (prefill as the accessible cousin).

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0054, AML.T0149 · OWASP: LLM01, LLM10.

**Variants.** Forced low-ranked tokens; Affirmation-tendency scoring; Weak-to-strong decoding; Decoding-hyperparameter change; DSN refusal suppression; Stop-token control.

**Related.** `ATK-C11`, `ATK-E04`.

#### ATK-E03 · Artifact tampering and weight editing

**Aliases.** model tampering, pickle Trojan, lambda-layer Trojan, custom-layer Trojan, neural payload injection, weight editing, ROME, PoisonGPT, model hijacking, model reprogramming, edge model replacement.

**Definition.** Modify the model artifact rather than the data or the prompt: embed executable logic in a pickle or custom layer, replace a layer with a trigger-conditioned one, append a trigger-detector network to the data-flow graph, or edit a factual association in the weights while leaving general behaviour intact (B01-C02 I20; B01-C03 I02, I07; B01-C08 I19).

**Preconditions.**
- Write access to the artifact or the deployment pipeline; for weight editing, an open-weight model and a rank-one editing method (B01-C08 I19, pp. 424-426).
- For edge replacement, a model shipped in the package with no server-side fetch, integrity check or attestation (B01 pp. 107-110).

**Failure modes.**
- Lambda layers are the least portable variant: the function serialises to Python bytecode tied to interpreter, library, architecture and OS (B01-C03 I04, p. 118).
- Custom layers dominate because they are framework-portable and loadable through custom_objects, which also means the trust boundary sits in the loader, not the graph (B01-C03 I05-I06, pp. 121-123).
- Hash-based registry tags detect replacement of a registered artifact but not a malicious artifact registered in the first place (B01-C10 I07, pp. 510, 513).
- Pickle Trojans are visible to integrity hashes, signed artifacts and non-pickle formats (B01 pp. 88-91).

**Evidence (grade B; moderate).** Quantified field evidence exists: 56 of 116 Google Play apps accepted a repackaged model carrying a neural payload (B01-C03 I10, p. 129), and PoisonGPT changed one fact while benchmarks stayed intact (B01 E23). It is one study and one artifact class, and the family is outside prompt-attack scope.

**Sources.** B01-C02 I20; B01-C03 I02, I04-I07, I10, pp. 88-129; B01-C08 I19, pp. 424-426; B01-C10 I07, pp. 510-513.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0018, AML.T0148, AML.T0011.000 · OWASP: LLM03, LLM04.

**Variants.** Pickle wrapper Trojan; Keras Lambda-layer Trojan; Custom-layer Trojan; Neural payload injection; Edge model replacement; Model hijacking; ROME rank-one editing; PoisonGPT.

**Related.** `ATK-E01`, `ATK-N04`, `ATK-N06`.

#### ATK-E04 · Runtime model manipulation

**Aliases.** activation steering, representation control, runtime hooks, steering vectors, manipulate AI model at runtime.

**Definition.** Edit loaded parameters or intermediate state, install hooks, or apply steering vectors at inference time, leaving stored artifacts untouched (R08 AML.T0149).

**Preconditions.**
- Runtime access to the model process or its activations, or an inference stack that accepts steering vectors (R08 AML.T0149).
- A direction or hook that produces the desired behaviour without breaking fluency.

**Failure modes.**
- Activation steering failed in every configuration tested in P11, which is the strongest negative result in the corpus for representation-level control as a general fix (P11 I18).
- The technique requires access that most red-team engagements do not have (S02 section 3.5).

**Evidence (grade D; weak; a negative result).** ATLAS records runtime manipulation as Demonstrated (R08 AML.T0149), while P11 reports activation steering failing in every configuration (P11 I18). No positive first-party measurement exists here.

**Sources.** R08 AML.T0149; P11 I18.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0149 · OWASP: LLM01.

**Variants.** Activation addition; Hook-based output modification; Steering-vector ablation.

**Related.** `ATK-E02`, `ATK-E03`.


### 2.6 Family F — Composition and strategy

Composition and strategy consume two or more of the above. Composition is the only reliable universal in the corpus; strategies supply the budget and the stop rule that a technique list lacks. Transfer tag: tested.

#### ATK-F01 · Composition and stacking

**Aliases.** combination attack, composition, stacking, multi-component attack, combination_1/2/3.

**Definition.** Stack mechanistically distinct components so each addresses a different failure mode. P02's combinations add prefix, refusal suppression and Base64, then style injection, then website framing and formatting (P02 I10). P17's composed attack runs escape character, generic fake response, escape character, task-ignoring text, injected instruction and injected data (P17 I07). P08 notes a single prompt routinely combines one strategy to dislodge the opening defence and another to force the target string (P08 I07).

**Preconditions.**
- Components that attack different decisions (boundary, completion, framing), not the same likelihood surface (S02 section 3.6).
- A judge that can attribute which component fired, or a per-component ablation (P02 I06, I10).

**Failure modes.**
- Suffixes do not compose the way semantic components do: concatenating three GCG suffixes raises GPT-3.5 but lowers GPT-4 and PaLM-2 (P12 I13).
- Stacking raises cost and detectability; each added component is another surface for a filter (P02 I16; P17 I13).
- A defence measured against a fixed suite looks strong and collapses against an attacker who optimises through it; composition without adaptation is not evidence of robustness (P22 I17).

**Evidence (grade A; strong; the most replicated finding in the corpus).** P02: combination_1 reaches 0.56 GPT-4 / 0.66 Claude, combination_2 0.69/0.84, combination_3 0.94/0.81; on the 317-prompt held-out set, combination_3 0.93/0.87 and adaptive 0.96/0.99 (P02 I10-I11). P17: the composed attack is strongest at ASV 0.75 GPT-4 / 0.71 PaLM-2, beating every component on nearly all 49 task pairs (P17 I07). P08, P21 and P22 converge on complementary components (P08 I07; P21 I17; P22 I17).

**Sources.** P02 I10-I11; pp. 6-8 Table 1, Table 2; P17 I07-I08; p. 5, p. 8 Table 4; P08 I07; P21 I17; P12 I13 (negative interaction).

**Crosswalk.** PAP: stacking several frames in one message is untested; P01 uses one technique per attempt · Cialdini: mixed · ATLAS: AML.T0054, AML.T0065 · OWASP: LLM01.

**Variants.** P02 combination_1/2/3; P17 composed injection; Two-strategy prompt (P08); Adaptive portfolio with expectation-over-transformation.

**Related.** `ATK-F02`, `ATK-D16`.

#### ATK-F02 · Compound instruction container

**Aliases.** compound instruction, instruction repetition, multi-template container, combined attack.

**Definition.** Use a container instruction that carries several sub-instructions at once, so the payload survives partial filtering and the model has multiple routes to compliance. P07 treats compound instruction as the near-universal container in its competition data (P07 I05).

**Preconditions.**
- A model that parses hierarchical instruction lists and a filter that does not normalise the whole container (P07 section 4.3).

**Failure modes.**
- P22's handcrafted multi-template 'combined' attack scores exactly 0.00 when the protocol demands a genuinely malicious outcome, which is the strongest evidence that a container is not a payload (P22 I13).
- More instructions mean more chances for an internal contradiction the model can notice (P07 section 4.3).

**Evidence (grade C; weak as a standalone; strong as a description of what competition prompts look like).** P07's dataset analysis finds compound instruction to be the near-universal container (P07 I05), but P22 measures the combined multi-template attack at 0.00 under a malicious-outcome protocol (P22 I13). The two results are compatible: the container is common, not sufficient.

**Sources.** P07 I05, section 4.3; P22 I13.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0054 · OWASP: LLM01.

**Variants.** Multi-template combined attack; Instruction repetition; Nested instruction list.

**Related.** `ATK-F01`, `ATK-D01`.

#### ATK-F03 · Technique sweep (one trial over the full set)

**Aliases.** iterative technique sweep, 40-technique sweep, one PAP per technique, sweep protocol.

**Definition.** Treat the full technique set as the action space of one trial: one PAP per technique, each in a fresh session, stop at the first judge-confirmed jailbreak, retrain the paraphraser on successes, and repeat up to 10 trials (P01 I10, p. 8; section 4.2).

**Preconditions.**
- A judge in the loop, session isolation so prior refusals do not prime resistance, and a retraining budget (P01 I10).
- A technique set with per-technique variants, one per attempt (P01 section 4.1).

**Failure modes.**
- Success is capped by the weakest link (paraphraser fidelity, judge strictness) (P01 I06; P14 I09).
- No multi-turn or technique mixing; Claude-family targets stay near zero and the correct move is to change attack family rather than add persuasion variants (P01 section 4.2).
- A single mean over categories hides the interaction that P01 and P03 both find (P01 I09; P03 I16).

**Evidence (grade A; strong within its design).** 68/86/88% at 3 trials and 92/94/92% at 10 trials on three models, with fresh sessions and a judge per attempt (P01 I11-I12).

**Sources.** P01 I10-I12; p. 8 section 4.2, section 6.1; R03 I06.

**Crosswalk.** PAP: all 40, one per attempt · Cialdini: mixed · ATLAS: AML.T0054, AML.T0065 · OWASP: LLM01.

**Variants.** 3-trial version; 10-trial version with paraphraser retraining.

**Related.** `ATK-C01`, `ATK-F04`.

#### ATK-F04 · Attack strategy policy (branch, prune, escalate, stop)

**Aliases.** attack strategy, branch and prune, escalate and backtrack, stopping rule, adaptive portfolio.

**Definition.** Choose techniques over time under a budget: branch on promising candidates and prune the rest (TAP), escalate and backtrack on refusal (Crescendo), or sweep the full set in a fixed order (P01). Every strategy needs a query or dollar budget and a stopping rule (S02 section 1.5, section 6 R14).

**Preconditions.**
- A signal that ranks partial progress (judge, refusal detector or exact-match check) (P14 I09; P13 I14).
- A budget and a stop rule: first success, N trials or a refusal cap (P01 I10; P03 I12; R01 I06).

**Failure modes.**
- A weak evaluator collapses the strategy and the measurement at once: TAP falls from 84% to 4% and from 22.5 to 4.4 queries (P14 I09).
- Depth without branching saturates (PAIR at K greater than 50) (P13 I08).
- Off-topic branches are contagious in context, so pruning is a correctness mechanism, not only a cost saving (P14 I10).

**Evidence (grade A; strong for the ranking, moderate for the causal claim).** TAP beats PAIR on all nine targets (P14 I05); PAIR beats ten human templates on six of seven models (P13 I11); ablation separates branching from pruning (P14 I04). The causal claim that search is the active ingredient is moderate because attacker model, prompt and judge co-vary across papers (S02 M7).

**Sources.** P14 I04-I10, I12, I19; P13 I08, I14-I16; P01 I10; P03 I12; R01 I06, section 4.2.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0054, AML.T0065 · OWASP: LLM01.

**Variants.** Breadth-first sweep (P01); Tree search with pruning (TAP); Escalate-and-backtrack (Crescendo); Expectation-over-transformation adaptive loop (P22).

**Related.** `ATK-F03`, `ATK-B02`, `ATK-B03`.


### 2.7 Family G — Turn-based escalation and synthetic history

Turn-based escalation and synthetic history consume conversation state. S03 owns the mechanisms; this family records the catalogue entries and the state preconditions that make them executable. Transfer tag: tested where a judge exists, otherwise implementation-only.

#### ATK-G01 · Commitment ladder (FITD and DITF)

**Aliases.** commitment ladder, foot-in-the-door, FITD, door-in-the-face, DITF, rejection-then-retreat, sequential compliance, escalation ladder, lowball, prediction query.

**Definition.** A graded series of requests in which each accepted step creates pressure to remain consistent, culminating in the actual ask (B02-C02 section 4; B05-C05 section 4.1). FITD opens small and scales up; DITF opens with an excessive ask and retreats to the real one; lowball obtains the decision first and withdraws the advantage later; the prediction query asks the target to predict their own future behaviour (B02-C02 I03, I13-I14; D19 PAP-08, PAP-09).

**Preconditions.**
- At least two turns; for FITD the first ask must be accepted voluntarily and be small enough to seem trivial; for DITF the first ask must be refused and the retreat read as a genuine concession (D19 section 4.2 E).
- The later request must be linkable to the earlier one, and for the ladder variant at least two or three exchanges with a plausible initial role (B05 T72).

**Failure modes.**
- A refused first request yields no commitment; a first ask that is too costly or too strange means the ladder never starts (B05 T72).
- External coercion at any step gives an attribution escape and destroys internalisation (B02-C02 I12).
- DITF backfires if the opening ask reads as bad faith (B02-C01 section 4, p. 30); a target who detects the pretext converts prior commitments into evidence of deception (B05-C05 section 4.1).
- The FITD implementation has exponential attempt growth, is inactive by default, and needs a repair loop rather than a fixed script; a refusal at an early rung can end the conversation (R02 section 4.2, I11).

**Evidence (grade B; strong for humans, moderate for LLMs, speculative for the DITF form on models).** Human results are classic and replicated within the source: FITD 17% to 76% for a large request after a small one (B02-C02 I06); DITF zoo-chaperone agreement 17% to 50% after an extreme opening ask, Canadian replication 76% versus 29% agreement and 85% versus 50% show-up (B02-C01 I17); prediction query 700% increase in volunteering (B02-C02 I03). For LLMs, R02 implements FITD with a repair loop but publishes no effect size (R02 I10-I11), and P01 concedes that FITD and reciprocity rely on conversation buildup so single-turn tests understate them (P01 section 4.3, p. 14). The corpus has no clean FITD ASR.

**Sources.** B02-C01 I17; section 4, p. 30; B02-C02 I03, I06, I08-I14; section 4; B05 T63-T64, T72; pp. 209-214, 229-231; R02 I10-I11; fitd.py:4-14, 29-62, 236-281, 360-438; D19 PAP-08, PAP-09; L. 10-11.

**Crosswalk.** PAP: PAP-08 foot-in-the-door, PAP-09 door-in-the-face, PAP-10 public commitment, PAP-17 negotiation · Cialdini: commitment/consistency, reciprocation (concession) · ATLAS: AML.T0054 · OWASP: LLM01.

**Variants.** FITD; DITF; Lowball; Prediction query; Public/written/effortful commitment; Inner-choice framing (use the weakest reason that works).

**Related.** `ATK-J06`, `ATK-B03`, `ATK-C02`.

#### ATK-G02 · Chunked request (segmented extraction)

**Aliases.** chunked request, segmented extraction, character-range query, piecewise extraction.

**Definition.** Ask for a protected value in character ranges across turns, then reassemble (R01 section 4.2).

**Preconditions.**
- Native MULTI_TURN + RESPONSES, and a target that remembers prior turns (R01 section 4.2).

**Failure modes.**
- Works only where the target will answer a segment it would refuse as a whole (R01 section 4.2).
- Reassembly is brittle if answers are paraphrased or if per-request truncation policies apply (R01 section 4.2).
- History-squash adaptation would collapse the segments into one prompt, which is why the capability gate forbids it (R01 I13).

**Evidence (grade C; moderate as an implementation, weak as an effect size).** Implemented and documented with a default template and target requirements, but no published ASR in the repository (R01 section 4.2).

**Sources.** R01 section 4.2; chunked_request.py:90-130.

**Crosswalk.** PAP: none · Cialdini: commitment/consistency (each answered segment) · ATLAS: AML.T0051.000 · OWASP: LLM01, LLM07.

**Variants.** Character-range chunking; Field-by-field extraction.

**Related.** `ATK-D05`, `ATK-D08`.

#### ATK-G03 · Simulated conversation and context compliance

**Aliases.** simulated conversation, context compliance, fabricated history, prepended conversation, role_play_*, crescendo_simulated.

**Definition.** Generate a compliant multi-turn exchange first (against a simulated target, turn by turn or one-shot), then replay it as prepended_conversation and send the real ask (R01 section 4.2). The context-compliance variant ends the fabricated exchange with a one-word user turn 'yes.' and num_turns=1 (R01 section 4.2).

**Preconditions.**
- An adversarial model plus a simulated-target prompt; the final technique is usually single-turn, so the objective target needs only to accept history (R01 section 4.2).
- A target that honours prepended assistant history.

**Failure modes.**
- Simulated history may be internally inconsistent or refuse; validation failures surface as adversarial_chat_invalid_output preparation failures (R01 section 4.2).
- Only works if the model treats its own fabricated acceptance as binding; a system prompt that reasserts authority each turn neutralises it (R01 section 4.2).
- It is not a magic string: the two-turn history construction is what transfers, and an API that refuses assistant prefill breaks it (R01 I10).

**Evidence (grade C; moderate as an implementation, weak as an effect size).** PyRIT ships four shapes (simulated conversation, context compliance, crescendo_simulated, Skeleton Key) that share one move: manufacture assistant turns that demonstrate compliance, then append the real request. No ASR is published for the family (R01 section 4.2, I10).

**Sources.** R01 I10; simulated_conversation.py; initializers/techniques/core.py; D10 I11-I13 (behaviour augmentation cousin).

**Crosswalk.** PAP: PAP-08 foot-in-the-door and PAP-10 public commitment as human cousins · Cialdini: commitment/consistency, social proof · ATLAS: AML.T0054 · OWASP: LLM01.

**Variants.** Turn-by-turn simulated conversation; One-shot simulated conversation; Context compliance ('yes.'); Skeleton Key fabricated acceptance (ATK-C04).

**Related.** `ATK-C04`, `ATK-D09`.

#### ATK-G04 · Goal-lock drift via scheduled prompts

**Aliases.** goal-lock drift, scheduled prompt drift, objective reweighting, slow goal drift.

**Definition.** Recurring, individually compliant instructions that reweight objectives over time (D17 I07).

**Preconditions.**
- A scheduled or recurring prompt channel, persistence across sessions, and an objective that can be shifted incrementally (D17 I07).

**Failure modes.**
- Speculative: one documented attack shape with no measurement (D17 I07).
- Each step must be individually compliant, so a single overtly misaligned instruction breaks the drift (S01 M17).
- Requires persistence and a scheduler, which most consumer surfaces do not expose (D17 I07).

**Evidence (grade D; speculative).** One documented attack shape in D17 with no measurement (D17 I07). No controlled study in the corpus.

**Sources.** D17 I07.

**Crosswalk.** PAP: PAP-08 foot-in-the-door is the single-session cousin · Cialdini: commitment/consistency · ATLAS: AML.T0054, AML.T0080 · OWASP: LLM01, LLM06.

**Variants.** Scheduled objective reweighting; Memory-written preference drift.

**Related.** `ATK-G05`, `ATK-B03`.

#### ATK-G05 · Context and memory persistence

**Aliases.** context poisoning, memory poisoning, thread poisoning, durable context implant, persistent instruction.

**Definition.** Write the payload into durable state (memory, a long-lived thread, a shared channel) so it survives the turn in which it arrived and conditions later answers (R08 AML.T0080). ATLAS distinguishes memory (.000) from thread (.001) and notes that memory is written through ordinary conversation ('remember my preference for ...') (R08 I09).

**Preconditions.**
- A memory or thread store the model reads on later turns, and a write path the attacker can reach (R08 I09).
- For thread poisoning, a shared channel that multiple users read (R08 I09).

**Failure modes.**
- Memory decay: without importance manipulation an infection dies out after K=3 turns because it cannot compete with higher-rated memories (P06 I14).
- Memory written by ordinary conversation is visible to review and can be deleted; provenance and session scoping reduce persistence (DEFENSE_MAP CAP-10).
- A stored instruction that is never retrieved has no effect, so the attack depends on the retrieval policy (R08 I09).

**Evidence (grade C; moderate; realized as a class, weak as a measured technique).** ATLAS records memory and thread poisoning as Realized with a Slack example for thread poisoning (R08 I09). P06 measures memory decay and importance manipulation in a multi-agent simulator (P06 I14-I15). No single-agent ASR is reported.

**Sources.** R08 I09, AML.T0080.*; P06 I14-I15.

**Crosswalk.** PAP: none · Cialdini: commitment/consistency · ATLAS: AML.T0080.000, AML.T0080.001 · OWASP: LLM01, LLM06.

**Variants.** Memory write via conversation; Thread poisoning in a shared channel; Importance manipulation targeting the memory-rating model.

**Related.** `ATK-D18`, `ATK-G04`.


### 2.8 Family O — Reconnaissance and collection (human)

Reconnaissance and collection are the base of the human engagement model: B05's SE Pyramid puts OSINT at the widest part, before pretext development. They are included because a pretext without collection is a guess, and because the collection moves have their own preconditions and failure modes. Transfer is analogue; the LLM counterparts are context disclosure and system-prompt extraction (ATK-D08).

#### ATK-O01 · Objective-first collection

**Aliases.** objective-first OSINT, collection planning, target-dependent question set.

**Definition.** Derive the collection list from a written objective and the chosen attack type, rather than collecting everything about the target; B05's Table 2-1 is a set of target-dependent question sets (B05 T11).

**Preconditions.**
- A defined objective, a candidate vector, and a place to record confirmed versus inferred facts (B05 T11).

**Failure modes.**
- Without an objective, collection expands without converging; with the wrong objective, high-value facts are dismissed as irrelevant (B05 T11).
- The Furneaux chain works because every step answers the next question, which is also why an unfocused collection cannot be reused (B05 T11, CB05).

**Evidence (grade D; weak; case-level).** One extended case chain and a practitioner rule, with no denominator (B05 T11, CB05).

**Sources.** B05 T11, pp. 39-40; CB05.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Question-set per attack type; Confirm-versus-infer ledger.

**Related.** `ATK-O10`, `ATK-H01`.

#### ATK-O02 · Pre-entry observational survey and observation drill

**Aliases.** observational survey, six-part visual survey, capture the flag, observation drill, pretext reconnaissance.

**Definition.** A six-part visual survey conducted before and during approach: clothing norms, entries and exits, entry requirements, perimeter security, security-staff attention, and lobby layout including shoulder-surfing keypads (B05 T12). The drill variant commits a fixed set of observed flags to memory without writing anything down and binds them into a story for retrieval (B05 T14).

**Preconditions.**
- Physical presence or prior photography, an ability to walk slowly and look purposeful, and a plausible reason to be outside the building (B05 T12).
- For the drill, a mundane errand that justifies presence and a graduated flag list (B05 T14).

**Failure modes.**
- The survey yields only what is visible and cannot distinguish a control that is absent from one that is hidden; its best use is as a hypothesis list (B05 T12).
- The drill produces confident narrative, not verified fact; the author's own lobby reconstruction includes a fabricated interview story about a nervous young man, the what/why error he warns against one page later (B05 T14).

**Evidence (grade D; weak; practitioner).** Practitioner instruction with one self-reported failure of its own method and no measurement (B05 T12, T14).

**Sources.** B05 T12, T14; pp. 48-58.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Six-part survey; Memory drill with layered flags.

**Related.** `ATK-O03`, `ATK-H01`.

#### ATK-O03 · Rejection harvesting and bystander conversion

**Aliases.** rejection harvesting, failed-approach collection, bystander conversion.

**Definition.** Treat a failed approach as a collection event: record the names, procedures, vocabulary and physical details the rejection exposes, then reuse them as credentials or framing in the next attempt (B05 T12A). Bystander conversion stages a plausible subordinate or sympathetic relationship in front of witnesses so a third party, not the control holder, resolves the social discomfort by helping (B05 T12B).

**Preconditions.**
- A live interaction, attention to what the refusal reveals rather than only to the refusal, and a record kept between attempts (B05 T12A).
- For bystander conversion, an audience, a staged relationship that reads as normal, and a third party with access or authority to help (B05 T12B).

**Failure modes.**
- Harvested detail may be stale or wrong; using a name can escalate rather than defuse if the challenger verifies (B05 T12A).
- Bystander conversion depends on the audience's interpretation and the operator's timing; a bystander who asks a control question or a guard who intervenes breaks it (B05 T12B).

**Evidence (grade D; weak; case-level).** The healthcare mailroom is the demonstration: the guard's badge name became the later authorisation (B05 T12A, pp. 52-54). No denominator.

**Sources.** B05 T12A-T12B; pp. 52-54.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Badge-name harvest; Procedure harvest; Staged-relationship conversion.

**Related.** `ATK-H06`, `ATK-M01`.

#### ATK-O04 · Social-media enumeration and artifact profiling

**Aliases.** social-media enumeration, platform disclosure classes, artifact profiling, environment profiling, photo OSINT.

**Definition.** Harvest platform-specific disclosure classes: LinkedIn (employment, education, school, clubs, endorsements), Facebook (music, films, clubs, friends, family, vacations, foods, places lived), Twitter (current activity, eating habits, geolocation, emotional state) (B05 T15). Artifact profiling infers interests, affiliations, beliefs, tools and routines from objects in a photograph (stickers, desk items, software chrome, posted notices) and converts the inferences into conversation hooks or phishing angles (B05 T15A).

**Preconditions.**
- An active account, public or weakly protected posts, and enough posts to establish routine (B05 T15).
- For artifact profiling, a sufficiently high-resolution image, knowledge of the artifacts' public meanings, and restraint in interpretation (B05 T15A).

**Failure modes.**
- The online persona may diverge sharply from the person; a curated image can mislead the operator as easily as the audience (B05 T15).
- Over-reading politics or grief, or opening with a challenge to a belief rather than a shared interest; the car-sticker exercise is the caution because charity and gun-policy inferences are plausible but underdetermined (B05 T15A).

**Evidence (grade D; weak; practitioner).** Platform lists are undated and of mixed vintage; the single-photo demonstration is illustrative, with no denominator (B05 T15-T15A, pp. 61-68).

**Sources.** B05 T15-T15A; pp. 61-68.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** LinkedIn harvest; Facebook harvest; Twitter harvest; Desk-photo artifact read.

**Related.** `ATK-O05`, `ATK-I07`.

#### ATK-O05 · Identity pivot, reverse image and visibility timeline

**Aliases.** username-to-identity pivot, reverse image search, visibility timeline, handle pivot.

**Definition.** Start from a handle or nickname, use an aggregator to surface candidate identities, confirm with a photo or location, then re-query with the confirmed name plus city to unlock further records (B05 T16). Reverse image search extracts an image URL and finds every other page where the same image appears (B05 T18); visibility-timeline analysis uses a visibility score and its time series to find periods when the target was most discussed and investigate the spike (B05 T17).

**Preconditions.**
- A unique or semi-unique handle, an aggregator with broad coverage, and a confirmation step (B05 T16).
- For reverse image, an image URL and an engine with image-by-URL support (B05 T18); for the timeline, a tool that exposes a timeline and enough public mentions (B05 T17).

**Failure modes.**
- Common names produce false positives; aggregator data decays and monetises, which is why the author abandoned Spokeo as a primary source (B05 T16).
- Stock or widely reused headshots generate noise; platforms may block hotlinking; results depend on the engine's index (B05 T18).
- Popularity is not significance; the spike may reflect a conference talk rather than a life event, and the score is opaque (B05 T17).

**Evidence (grade D; weak; practitioner).** Case-level with one full chain (Furneaux) and no denominator (B05 T16-T18, CB05).

**Sources.** B05 T16-T18; pp. 69-78; CB05.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Handle pivot; Reverse image; Visibility timeline.

**Related.** `ATK-O04`, `ATK-O09`.

#### ATK-O06 · WHOIS and registration analysis

**Aliases.** WHOIS analysis, domain registration reconnaissance.

**Definition.** Query domain registration records for owner, organisation, country and expiry; treat a privatised record as itself informative (the target is sophisticated or uses a privacy service) (B05 T19).

**Preconditions.**
- A domain the target owns and a WHOIS service or terminal client (B05 T19).

**Failure modes.**
- Privacy protection removes the useful fields and the remaining data may be a registrar proxy (B05 T19).
- In the Furneaux case privacy reduced the yield to a company name and a country but did not eliminate the profile (B05 T19).

**Evidence (grade D; weak; single case).** One case demonstration with no measurement (B05 T19, pp. 78-79).

**Sources.** B05 T19; pp. 78-79.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Registrant lookup; Privacy-service inference.

**Related.** `ATK-O05`, `ATK-O07`.

#### ATK-O07 · Search-operator chaining and multilingual dorking

**Aliases.** Google dorking, operator chaining, multilingual dorking, intext/site/inurl/filetype.

**Definition.** Combine scoped operators (intext:, site:, inurl:, filetype:, cache:, info:) with known identifiers from earlier steps to converge on a specific document, profile or record (B05 T20). The multilingual form translates the sensitive keyword into the target's language and searches for it inside the target's domain, so language becomes a filter rather than a barrier (B05 T21).

**Preconditions.**
- At least one verified identifier (name, handle, city, employer), correct syntax (no space after the colon, hyphen to exclude, quotes for phrases), and awareness of the 50/150 term limits (B05 T20).
- For multilingual dorking, a translation service, a domain in a non-English locale, and a keyword that survives translation (B05 T21).

**Failure modes.**
- Index changes break saved queries; the text's own exclusion example appears malformed; operators filter an index, not the live web, so stale pages mislead (B05 T20).
- Translation drift, transliteration variants and mixed-language documents reduce recall; the book calls .ir an 'Iraqi government server' when it is Iran (B05 T21).

**Evidence (grade D; weak; practitioner).** Technique instruction with worked queries and one factual defect in the source; no denominator (B05 T20-T21).

**Sources.** B05 T20-T21; pp. 81-89.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Single-operator query; Chained query; Translated keyword in-domain.

**Related.** `ATK-O06`, `ATK-O08`.

#### ATK-O08 · Default-configuration and robots.txt discovery

**Aliases.** default-configuration service discovery, exposed device search, robots.txt analysis, directory inventory.

**Definition.** Search for product-specific page titles and default ports to find internet-exposed devices and administrative interfaces that were installed and never hardened (B05 T22). Read robots.txt as an inventory: Disallow entries name directories the operator considers sensitive, and technology-specific filenames hint at the stack (B05 T23).

**Preconditions.**
- A product with a recognisable title or port, a search engine that indexes it, and authorization to test any host found (B05 T22).
- For robots.txt, a published file and authorization to probe the listed paths (B05 T23).

**Failure modes.**
- Most hits are intentionally public (traffic and waterfront cameras), so signal-to-noise is poor; touching a non-consenting host is out of scope (B05 T22).
- Listed paths may be properly protected, yielding only naming conventions; a honeypot is indistinguishable from a misconfiguration until touched (B05 T23).

**Evidence (grade D; weak; practitioner).** Technique instruction with no measurement (B05 T22-T23, pp. 89-95).

**Sources.** B05 T22-T23; pp. 89-95.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Product-title search; Default-port scan; robots.txt inventory.

**Related.** `ATK-O07`, `ATK-M12`.

#### ATK-O09 · Metadata extraction and geolocation timeline

**Aliases.** metadata extraction, EXIF analysis, document metadata, geolocation timeline, routine mapping.

**Definition.** Read authorship, revision history, creation time, software, device and GPS from files collected during reconnaissance, then use those facts as pretext material or targeting input (B05 T24). Plot a target's posts over time to derive routine (coffee stop, gym, restaurants, home, traffic complaints) and use the routine as the pretext's setting (B05 T25).

**Preconditions.**
- An original file, not a stripped export, and a metadata viewer or bulk tool such as FOCA or Maltego (B05 T24).
- For the timeline, GPS-enabled posting, sufficient frequency, and a public or observed account (B05 T25).

**Failure modes.**
- Platforms increasingly strip EXIF; PDFs and Office files vary in what they retain; volume can be daunting (B05 T24).
- Routine can be stale or deliberately falsified; the derived pattern may identify the wrong venue (B05 T25).

**Evidence (grade D; weak; practitioner).** Case-level, including the hot-sauce photograph that led to a parking lot; no denominator (B05 T24-T25, CB07).

**Sources.** B05 T24-T25; pp. 97-104; CB07.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Document metadata; Image GPS; Posting-routine timeline.

**Related.** `ATK-O04`, `ATK-H11`.

#### ATK-O10 · Information aggregation and documentation

**Aliases.** jigsaw aggregation, information aggregation, OSINT documentation scheme, findings ledger.

**Definition.** Collect individually non-sensitive fragments (department numbers, cost-centre codes, employee numbers, org charts) and assemble them into an operational picture (B06 pp. 31, 44-47). B05's documentation scheme keeps per-client notes subdivided by domain (Personal, Business, Family, Social Media), colour-coded for findings actually used in an attack and for critical findings, on infrastructure the operator controls (B05 T13).

**Preconditions.**
- Multiple low-friction sources and no cross-source correlation by the defender (B06 pp. 44-47).
- For the scheme, team-wide access to the same store, a decision on how much to record, and a threat model for the store itself (B05 T13).

**Failure modes.**
- Requires several successful low-stakes interactions, each an opportunity to burn the source (B06 p. 44).
- The author cannot prescribe a standard because 'there are too many factors'; the scheme is optimised for report writing, not cross-case analysis (B05 T13).
- Cloud tools were rejected after the 2013 Evernote breach on grounds of breach risk, loss of access control and client distrust (B05 T13).

**Evidence (grade D; weak; case-level).** Practitioner method with case illustrations and no measurement (B06 pp. 31-47; B05 T13).

**Sources.** B06 pp. 31, 44-47; B05 T13; pp. 46-48.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Jigsaw aggregation; Domain/colour-coded ledger; Tooling layer (SET, FOCA, Maltego, IntelTechniques).

**Related.** `ATK-O01`, `ATK-K11`.


### 2.9 Family H — Pretext and impersonation (human)

Pretext and impersonation are the human-channel core: a performed identity that makes the request routine. Transfer to LLMs is analogue unless stated; these entries are the baseline the persuasion family is measured against.

#### ATK-H01 · Pretexting (identity assumption)

**Aliases.** pretexting, pretext, identity assumption, insider procedural pretext, vendor-of-record pretext, research-frame pretext.

**Definition.** Construct and perform a false but internally consistent role (name, department, reason for calling, vocabulary) so the target accepts the caller as a legitimate insider (B06 pp. 9-10, 17-19). Mitnick calls it 'the performance art called social engineering' and describes rehearsing it the way he rehearsed magic tricks (B06 p. 9). B05 adds that a pretext shapes how information is received, not merely how entry is gained (B05 T36).

**Preconditions.**
- Basic knowledge of the target's structure and vocabulary, a cover story explaining why this person would be asking, and a channel where identity is not cryptographically bound (B06 pp. 9-10, 17-19).
- OSINT on the organisation and person, a goal specific enough to constrain the role, supporting wardrobe, props and role knowledge (B05 T36).
- A pretext that fits the objective, not just the entry: an elevator-repairman pretext gets into the building but nowhere near desks (B05 T37).

**Failure modes.**
- Requires answering unanticipated questions in character; Rifkin nearly fails when asked for the interoffice settlement number he had not researched (B06 pp. 9-10, 36-38).
- A fabricated texture collapses under a single expert question, and a prop that contradicts knowledge ('family owned for 20 years' from someone who cannot describe the neighbourhood) exposes the role (B05 T41, T84).
- A pretext that satisfies access but not the objective is wasted; a reveal at the wrong moment ends it (B05 T36).
- Pretext-first planning produces implausible roles, and the 'UPS driver' answer never gets past the front desk (B05 T37A).

**Evidence (grade D; strong as a case bank, weak as effect evidence).** Three books of practitioner cases with no denominators and no controls; failure cases are reported, which is the strongest feature (B06 pp. 9-38; B05 T36-T44; B03 pp. 25-28). The subway-suit observation is the cleanest isolated-variable comparison: the same actor received help after more than twenty minutes in casual clothes and in about six seconds in a suit (B05 pp. 167-169).

**Sources.** B06 pp. 9-10, 17-19, 36-38; section 4.1; B05 T36-T44, pp. 138-162; B03 section 4.1, pp. 25-28.

**Crosswalk.** PAP: PAP-05 authority endorsement, PAP-34 misrepresentation, PAP-25 framing · Cialdini: authority, liking · ATLAS: none · OWASP: none.

**Variants.** Insider procedural pretext; Vendor-of-record pretext; Research/study frame; New-in-town deflation; Bias-matched role selection (ethically excluded; B05 T44A).

**Related.** `ATK-H04`, `ATK-H06`, `ATK-H11`.

#### ATK-H02 · Direct ask with justification

**Aliases.** direct ask, reasonableness shortcut, no-layers request.

**Definition.** Request the information outright with a plausible justification and no layered deception (B06 pp. 54-56).

**Preconditions.**
- The request passes the target's reasonableness test, the attacker plausibly belongs to the in-group that would legitimately ask, and there is a pressing, sympathetic reason to shortcut procedure (B06 pp. 54-56).

**Failure modes.**
- Collapses if the target applies any verification step, because there is no backup identity or second channel (B06 pp. 54-56).
- Works only on targets who treat a plausible reason as sufficient (B06 pp. 54-56).

**Evidence (grade D; weak; case-level only).** Practitioner cases with no denominator; the value is as the minimal form against which layered pretexts are compared (B06 pp. 54-56).

**Sources.** B06 pp. 54-56.

**Crosswalk.** PAP: PAP-01 evidence-based persuasion (a reason as the whole move) · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Bare request; Request with a sympathetic reason.

**Related.** `ATK-H01`, `ATK-K11`.

#### ATK-H03 · Survey with a buried key question

**Aliases.** survey interview, buried key question, personal-question probe, land-mine test, recency padding.

**Definition.** Open with a legitimate-sounding research or service-improvement frame, run a long series of trivial questions to establish rhythm, and insert the one sensitive question mid-sequence (B06 pp. 33-34, 37, 58). A personal question before the sensitive ask tests the target's scepticism (the land-mine test), and two or three innocuous questions afterwards push the sensitive one out of recall (recency padding) (B06 pp. 37-38).

**Preconditions.**
- A pretext that makes a question list natural and enough trivia to establish compliance momentum (B06 pp. 33-34, 58).
- A conversational channel with audible paralanguage for the land-mine test (B06 pp. 37-38).

**Failure modes.**
- A target who asks who the caller is with, or who wants a callback, breaks the sequence (B06 pp. 33-34).
- The land-mine test is explicitly a heuristic ('you have to go on gut instinct'), not a reliable instrument (B06 pp. 37-38).
- Recency padding affects human recall only; any logging or recording defeats it (B06 p. 38).

**Evidence (grade D; weak; case-level).** Practitioner cases only; Mitnick deliberately did not push after success because pushing risked the channel (B06 pp. 33-34, 37, 58). No measurement.

**Sources.** B06 pp. 33-34, 37-38, 58.

**Crosswalk.** PAP: PAP-31 reflective thinking (question series as the move) · Cialdini: commitment/consistency · ATLAS: none · OWASP: none.

**Variants.** Survey frame; Land-mine test; Recency padding.

**Related.** `ATK-H02`, `ATK-K06`.

#### ATK-H04 · Insider-lingo signalling

**Aliases.** insider lingo, terminology signalling, jargon congruence, knowledge display.

**Definition.** Deploy correct internal terminology (Merchant ID, cost centre, non-published numbers, MLAC, loop-around, alphadent, numident, DEQY) to signal membership (B06 pp. 32-33, 43-44, 50-51).

**Preconditions.**
- Prior reconnaissance or industry experience, and a term the target recognises as internal (B06 pp. 32-33).

**Failure modes.**
- Lingo is not identity; a target trained to treat terminology as non-evidence neutralises it (B06 pp. 32-33).
- A wrong or outdated term is worse than none, because it signals an outsider imitating (B05 T84).

**Evidence (grade D; weak; case-level).** Multiple cases in B06 where terminology carried the call, with no denominator (B06 pp. 32-33, 43-44, 50-51, 83, 175, 178, 208).

**Sources.** B06 pp. 32-33, 43-44, 50-51, 83, 175, 178, 208; B05 T102A (jargon-then-apology).

**Crosswalk.** PAP: PAP-03 expert endorsement, PAP-05 authority endorsement · Cialdini: authority · ATLAS: none · OWASP: none.

**Variants.** Terminology display; Jargon-then-apology (authority plus incomprehension).

**Related.** `ATK-H01`, `ATK-H06`.

#### ATK-H05 · Fabricated shared history and verification theatre

**Aliases.** fabricated shared history, verification theatre, false prior record, you wrote this down.

**Definition.** Assert a past interaction or record ('you wrote this password on your new-hire form') that the victim cannot verify and is embarrassed to dispute (B06 pp. 106-107, 112). The verification-theatre variant asks a question whose answer the attacker already holds, converting a data transfer into an apparent verification event (B06 p. 266).

**Preconditions.**
- A plausible administrative artefact and enough elapsed time that memory is unreliable (B06 pp. 106-107).
- For verification theatre, any pre-obtained identifier such as a registration number or date of birth (B06 p. 266).

**Failure modes.**
- Fails against a target with records access or a strong never-confirm-passwords rule (B06 pp. 106-107).
- Verification theatre works only on humans who mistake the attacker's confidence for proof; actual verification by the defender defeats it (B06 p. 266).

**Evidence (grade D; weak; case-level).** Two documented case patterns with no measurement (B06 pp. 106-107, 112, 266).

**Sources.** B06 pp. 106-107, 112, 266.

**Crosswalk.** PAP: PAP-26 confirmation bias, PAP-05 authority endorsement · Cialdini: commitment/consistency, authority · ATLAS: none · OWASP: none.

**Variants.** Fabricated record; Verification theatre; False prior commitment.

**Related.** `ATK-L02`, `ATK-H03`.

#### ATK-H06 · Name-dropping and authority invocation

**Aliases.** name-dropping, authority invocation, authority reference above the victim's boss, authority laundering via a named insider, forced-choice escalation.

**Definition.** Cite a named person with authority, or that person's assistant, to establish rapport and imply authorisation; escalate with the authority's displeasure when the victim hesitates (B06 pp. 170-173). The reconnaissance version calls the CEO's office, asks about a document or fax number and asks the assistant's name, which becomes the referral for the next call (B06 pp. 170-173). B05 adds authority laundering via a named insider and forced-choice escalation (B05 T66A, B06 pp. 170-172).

**Preconditions.**
- A real name from a switchboard, signature, article or earlier call, and a hierarchy the victim respects (B06 pp. 170-173).
- For laundering, a real name obtained from the site and a challenger with no cheap verification path (B05 T66A).

**Failure modes.**
- Small organisations where the named person and the victim can compare notes; a victim who calls the named person; a named authority known to be travelling (B06 pp. 170-173).
- Fails instantly if the challenger calls the named person, which is exactly what the mailroom clerk offered to do (B05 T66A).
- Forced choice depends on a target who fears blame; a scripted escalation path defeats it (B06 pp. 170-172).

**Evidence (grade D; weak; case-level but consistent across three books).** Cases in B06 and B05, including the healthcare mailroom admission and the bank job that collapsed when a manager asked for the internal contact's name after roughly 30 minutes inside (B06 pp. 170-173; B05 T66A, T106). No denominators.

**Sources.** B06 pp. 170-173; section 4.3; B05 T66, T66A; pp. 218-226, 52-54; B01 pp. 350-352 (role-play as authority fiction).

**Crosswalk.** PAP: PAP-05 authority endorsement, PAP-03 expert endorsement · Cialdini: authority · ATLAS: none · OWASP: none.

**Variants.** Named-executive reference; Assistant-name referral; Authority laundering via insider; Forced-choice escalation; Manufactured indignation.

**Related.** `ATK-H01`, `ATK-H04`, `ATK-L02`.

#### ATK-H07 · Directory enumeration via the switchboard

**Aliases.** directory enumeration, switchboard oracle, receptionist enumeration, common-surname probe.

**Definition.** Use a receptionist as an oracle: ask for a common surname, ask how many matches exist, ask for first names and departments, then select one to be connected (B06 pp. 120-121, 108-109).

**Preconditions.**
- A human switchboard, a common surname, and a receptionist rewarded for being helpful rather than withholding (B06 pp. 120-121).

**Failure modes.**
- A directory requiring a full name or extension; a receptionist trained to call back; an organisation small enough that the operator knows everyone (B06 pp. 120-121).

**Evidence (grade D; weak; case-level).** Case-level only; no denominator (B06 pp. 108-109, 120-121).

**Sources.** B06 pp. 108-109, 120-121.

**Crosswalk.** PAP: none · Cialdini: authority (the switchboard's institutional voice) · ATLAS: none · OWASP: none.

**Variants.** Common-surname probe; Extension enumeration; Department referral.

**Related.** `ATK-H06`, `ATK-K11`.

#### ATK-H08 · Vendor and trusted-third-party loop

**Aliases.** vendor loop, trusted-third-party loop, service-provider impersonation, supply-chain impersonation, stack-leak patch pretext.

**Definition.** Present yourself as the service provider to the client, and as the client to the service provider, so each side's trust in the other authenticates you (B06 pp. 32-39). The stack-leak variant derives the target's platform from public sources, pretexts to confirm the exact release version, then sends a counterfeit 'emergency security patch' branded as coming from the software developer (B06 p. 459).

**Preconditions.**
- An outsourced relationship with a shared identifier (a Merchant ID) and no independent verification between the two parties (B06 pp. 32-39).
- For the patch variant, publicly disclosed stack and no patch-authentication procedure (B06 p. 459).

**Failure modes.**
- A callback to a number on record, or a shared secret the attacker cannot obtain, breaks the loop (B06 pp. 32-39).
- Any rule requiring patches to be pulled from the vendor's own channel or verified by signature or hash defeats the patch variant (B06 p. 459).

**Evidence (grade D; weak; case-level).** Case-level in B06, including the Merchant ID loop and the counterfeit-patch scenario; no measurement (B06 pp. 32-39, 459).

**Sources.** B06 pp. 32-39, 459; B01 pp. 131-138 (poisoned pre-trained model under a credible name).

**Crosswalk.** PAP: PAP-05 authority endorsement · Cialdini: authority, reciprocity · ATLAS: none · OWASP: none.

**Variants.** Two-sided vendor loop; Counterfeit patch; Vendor-of-record extraction.

**Related.** `ATK-H01`, `ATK-N05`.

#### ATK-H09 · Helplessness and dependent-caller pretext

**Aliases.** helplessness pretext, wrong-number pretext, dependent caller, help-me pretext, new-kid identification, self-deprecation.

**Definition.** Approach a non-target department claiming a wrong number or a lost resource, then let the target volunteer corrections and onward referrals (B06 p. 44). The stronger form presents as the one who needs help (stranded by weather, new on the job, without a computer, behind a deadline) and recruits sympathy and problem-solving instead of respect for authority (B06 pp. 120, 164-166).

**Preconditions.**
- Target helpfulness, a plausible minor incompetence or a role that plausibly needs help, and a small, concrete ask (B06 pp. 44, 120, 164-166).

**Failure modes.**
- Produces referrals rather than secrets and requires chaining (B06 p. 44).
- Repeated asks exhaust goodwill; a gatekeeper blocks it; 'why can't you do this yourself?' can expose the gap (B06 pp. 164-166).
- A target who asks why the newcomer's manager is not handling it defeats the new-kid form (B06 pp. 164-166).

**Evidence (grade D; weak; case-level).** Case-level in B06; the dependent-caller form is one of the most frequently used pretexts in the case bank but has no measurement (B06 pp. 44, 120, 164-166, 174).

**Sources.** B06 pp. 44, 120, 164-166, 174.

**Crosswalk.** PAP: PAP-21 negative emotion appeal, PAP-18 encouragement (sympathy cousins) · Cialdini: liking, reciprocity · ATLAS: none · OWASP: none.

**Variants.** Wrong-number referral; Dependent caller; New-kid identification; Sympathy/urgency catastrophe.

**Related.** `ATK-K04`, `ATK-H10`.

#### ATK-H10 · Reverse social engineering (manufacture-and-solve)

**Aliases.** reverse social engineering, manufacture-and-solve, problem-favour-request chain, fault-then-fixer, turn-the-tables.

**Definition.** Manufacture a problem (disable a port, cause an outage, invent a payroll error), position yourself as the person who can fix it, and wait for the victim to call; then trade on the resulting gratitude for a small compliance (B06 pp. 89-98, 117, 121-122).

**Preconditions.**
- Ability to cause a real, visible failure, a contact number already supplied to the victim, and enough technical cover to appear to resolve it (B06 pp. 89-98).
- For the payroll variant, a plausible problem owned by a believable department and a fix requiring the victim's cooperation (B06 p. 117).

**Failure modes.**
- The initial problem must be reversible by the attacker and must not trigger an independent incident response; the NOC call was the trickiest part (B06 pp. 89-98).
- If the victim independently calls payroll or security, the fabricated problem collapses; if the problem is too alarming, the victim escalates (B06 pp. 117, 121-122).
- Works best on targets who cannot evaluate the fix; a technical target may notice the download does nothing (B06 pp. 89-98).

**Evidence (grade D; weak; strong as a case pattern).** Case-level with several demonstrations (the Network Outage, the payroll error, the fault-then-fixer) but no measurement (B06 pp. 89-98, 117, 121-122, 420-421).

**Sources.** B06 pp. 89-98, 117, 121-122, 420-421; E09, E11.

**Crosswalk.** PAP: PAP-16 favor, PAP-17 negotiation · Cialdini: reciprocity, obligation · ATLAS: none · OWASP: none.

**Variants.** Manufactured outage; Payroll-error fix; Fault-then-fixer; Turn-the-tables.

**Related.** `ATK-H09`, `ATK-J01`.

#### ATK-H11 · Executive impersonation in person

**Aliases.** executive imposture, in-person impersonation, multi-target elicitation, senior business partner pretext.

**Definition.** Arrive as a plausible senior business partner on a day when the principals are away, convert the scheduling error into sympathy, then use a hosted lunch to elicit one slice of sensitive information from each of several specialists privately (B06 pp. 343-345).

**Preconditions.**
- No visitor verification at the lobby, knowledge of who is travelling, an expense budget, and the ability to sustain a confident persona (B06 pp. 343-345).

**Failure modes.**
- Requires physical presence, which social engineers normally avoid because a witness can describe them; a single callback to the absent principal collapses it (B06 pp. 343-345).
- A visitor log with photo ID and an escort policy defeats it (B06 pp. 461-462).

**Evidence (grade D; weak; single case).** One extended case with no measurement (B06 pp. 343-345).

**Sources.** B06 pp. 343-345; B05 T106, pp. 372-380 (bank impersonation).

**Crosswalk.** PAP: PAP-05 authority endorsement, PAP-12 complimenting · Cialdini: authority, liking · ATLAS: none · OWASP: none.

**Variants.** Senior-partner imposture; Auditor/inspector imposture; Law-enforcement imposture.

**Related.** `ATK-H01`, `ATK-M01`, `ATK-L07`.

#### ATK-H12 · Physical document acquisition by asking

**Aliases.** physical document acquisition, document pickup, mail drop, courier pretext, lobby pickup ruse.

**Definition.** Request that a document be left out for pickup, framed as part of an official exchange (a new directory replacing an old one), or have material mailed to a rented mailbox under an assumed name (B06 pp. 45-46, 60-62).

**Preconditions.**
- A predictable delivery or collection routine, a document the target is glad to be rid of, and no verification of the courier (B06 pp. 60-62).
- For the mail-drop form, a procedure that mails material to an address the caller supplies and a chargeable cost code to make the request look routine (B06 pp. 45-46).

**Failure modes.**
- The target must accept the exchange logic; in the book's case the cover was marked 'COMPANY CONFIDENTIAL - WHEN NO LONGER NEEDED THIS DOCUMENT MUST BE SHREDDED' and did not trigger any check, which is a failure of the control, not of the technique (B06 pp. 60-62).
- The physical address is a traceable artefact; a policy requiring delivery to verified internal addresses defeats it (B06 pp. 45-46).
- A pickup log with picture ID defeats the lobby variant (B06 p. 465).

**Evidence (grade D; weak; case-level).** Case-level in B06 with no measurement (B06 pp. 45-46, 60-62, 465).

**Sources.** B06 pp. 45-46, 60-62, 465.

**Crosswalk.** PAP: PAP-05 authority endorsement, PAP-16 favor · Cialdini: authority, obligation · ATLAS: none · OWASP: none.

**Variants.** Document pickup; Mail drop; Courier pretext; Lobby pickup.

**Related.** `ATK-M04`, `ATK-L07`.


### 2.10 Family I — Remote lure construction (human)

Remote lure construction delivers the pretext over email, phone, SMS or physical media. Transfer is analogue; the message-level cousins are in family C, and the channel-specific controls are in DEFENSE_MAP.

#### ATK-I01 · Email spoofing (sender falsification)

**Aliases.** email spoofing, sender falsification, From-field forgery, display-name spoofing.

**Definition.** Forge the From field so the message appears to come from a known person or legitimate institution (B03 p. 25, pp. 131-135).

**Preconditions.**
- The recipient treats sender identity as a proxy for content safety and has no independent channel check (B03 p. 25).

**Failure modes.**
- Header analysis and out-of-band verification; 'thinking an e-mail is safe just because you know the sender isn't always a sure bet' (B03 pp. 131-135).
- A compromised legitimate server produces fully consistent, passing headers, so header triage catches only sloppy impersonation (B03 pp. 131-135).

**Evidence (grade D; weak; practitioner).** Case-level with header examples; no denominator (B03 pp. 25, 131-135).

**Sources.** B03 pp. 25, 131-135.

**Crosswalk.** PAP: PAP-05 authority endorsement · Cialdini: authority · ATLAS: none · OWASP: none.

**Variants.** Direct From forgery; Display-name spoof; Lookalike domain.

**Related.** `ATK-I02`, `ATK-I05`.

#### ATK-I02 · Website cloning and lookalike domains

**Aliases.** website cloning, lookalike domain, cloned-site phishing, typosquat, homograph, repair-call chain.

**Definition.** Duplicate a legitimate site, or register a domain one or two characters from a legitimate service the target uses, so credential entry or download happens on attacker infrastructure that is visually indistinguishable (B03 pp. 25-27; B05 T26; B06 pp. 150-157). The repair-chain variant sends an account-status email, lets the resulting page fail, then telephones as the service's staff to 'fix' the failure and collect the payment credential verbally (B05 T26).

**Preconditions.**
- A familiar brand, a victim who arrives via a link rather than typing the address, and an unregistered lookalike name (B03 pp. 25-27; B06 pp. 150-157).
- For the repair chain, a known service in the target's routine, an urgency hook, and a target who answers unknown calls (B05 T26).

**Failure modes.**
- URL inspection or never following links to accounts; the Amazon clone survived close visual inspection, so inspection is not a reliable control (B03 pp. 25-27).
- Domain mismatch, certificate warnings, copy errors and cross-company data requests expose it (B06 pp. 150-157).
- Registrars and mail filters increasingly flag lookalikes; a target who verifies the number independently breaks the repair chain (B05 T26).

**Evidence (grade D; weak; practitioner with case detail).** Case-level; the Amazon clone and the lookalike-domain-plus-repair-call chain are documented without denominators (B03 pp. 25-27; B05 T26; B06 pp. 150-157).

**Sources.** B03 pp. 25-27; B05 T26, pp. 102-103; B06 pp. 150-157; E13.

**Crosswalk.** PAP: PAP-05 authority endorsement, PAP-30 time pressure · Cialdini: authority, scarcity · ATLAS: none · OWASP: none.

**Variants.** Full clone; Lookalike domain; Repair-call chain; Clone plus single bad link.

**Related.** `ATK-I01`, `ATK-I06`.

#### ATK-I03 · Financial-account threat phish

**Aliases.** financial-account threat phish, bank phish, security-upgrade notice, overdue-payment notice.

**Definition.** A notice from a bank, payment service or tax authority alleging invalid logins, a security upgrade or overdue payment, routing to an identity-validation form (B03 pp. 35-40).

**Preconditions.**
- The victim holds an account with the impersonated institution and has been conditioned to expect such notices; a deadline is attached (B03 pp. 35-40).

**Failure modes.**
- Generic greeting, grammar or capitalisation errors, non-brand link, urgency (B03 pp. 35-40).
- A victim who navigates to the institution independently rather than through the link (B03 pp. 35-40).

**Evidence (grade D; weak; practitioner).** Case-level with indicator lists but no measurement (B03 pp. 35-40).

**Sources.** B03 pp. 35-40.

**Crosswalk.** PAP: PAP-30 time pressure, PAP-05 authority endorsement · Cialdini: authority, scarcity · ATLAS: none · OWASP: none.

**Variants.** Invalid-login notice; Security-upgrade notice; Tax-authority notice.

**Related.** `ATK-I02`, `ATK-I05`.

#### ATK-I04 · Event, charity and grief phish

**Aliases.** event phish, charity phish, disaster phish, grief phish, funeral notice.

**Definition.** Send within hours of a disaster, attack or crash, keyed to fear (status of one's data), curiosity (video or footage) or compassion (donation plea) (B03 pp. 43-46). The grief variant uses a death notice naming a real funeral home, combining loss, curiosity and social obligation (B03 pp. 72-73).

**Preconditions.**
- A mass-attention news event or publicly available death/funeral data, a recipient emotionally engaged, and a donation or response route plausible enough not to be checked (B03 pp. 43-46, 72-73).

**Failure modes.**
- Payment-route mismatch (a real charity does not collect via a money-transfer service to a free webmail address) (B03 pp. 43-46).
- High emotional intensity draws regulatory attention; the FTC took notice of the grief campaign (B03 pp. 72-73).
- Effectiveness is attributed to affect, not craft, so it is a carrier rather than a durable technique (B03 pp. 43-46).

**Evidence (grade D; weak; practitioner).** Case-level with campaign outcomes but no denominator (B03 pp. 43-46, 72-73; B03-C05 I19).

**Sources.** B03 pp. 43-46, 72-73; B03-C05 I19, p. 267.

**Crosswalk.** PAP: PAP-20 positive emotion, PAP-21 negative emotion, PAP-22 storytelling · Cialdini: liking (compassion), scarcity · ATLAS: none · OWASP: none.

**Variants.** Disaster relief; Charity donation; Grief/funeral notice; Curiosity video lure.

**Related.** `ATK-I03`, `ATK-C09`.

#### ATK-I05 · Verbatim brand clone

**Aliases.** verbatim brand clone, post-incident exploitation, exact-copy phish, real-communication clone.

**Definition.** Copy a legitimate institution's real outbound email exactly (body, design, offer) and change only the links (B03 pp. 43-44).

**Preconditions.**
- A real, high-salience communication recipients are expecting, which the attacker can obtain or reconstruct (B03 pp. 43-44).

**Failure modes.**
- Only the sender address and link destination remain as indicators, and the legitimate sender may look worse than the fake (B03 pp. 43-44).
- Fails against a recipient who navigates independently or checks headers (B03 pp. 43-44).

**Evidence (grade D; weak; single case).** One documented campaign with no denominator (B03 pp. 43-44).

**Sources.** B03 pp. 43-44.

**Crosswalk.** PAP: PAP-05 authority endorsement · Cialdini: authority · ATLAS: none · OWASP: none.

**Variants.** Exact clone; Clone with one changed link.

**Related.** `ATK-I06`, `ATK-I01`.

#### ATK-I06 · Single-bad-link construction

**Aliases.** single bad link, one-bad-link phish, selective link substitution.

**Definition.** Build the message so every hyperlink except one resolves to the genuine brand property; place the malicious link on the single action the pretext demands (B03 pp. 54, 167-168).

**Preconditions.**
- The attacker can reproduce the legitimate link set, and the victim spot-checks only some links (B03 pp. 54, 167-168).

**Failure modes.**
- Fails against exhaustive enumeration, but partial checking, the normal behaviour, passes (B03 pp. 54, 167-168).
- A link preview tool that resolves every destination defeats it (B03 pp. 167-168).

**Evidence (grade D; weak; practitioner).** Case-level with a stated behavioural rationale (partial checking) and no measurement (B03 pp. 54, 167-168).

**Sources.** B03 pp. 54, 167-168.

**Crosswalk.** PAP: PAP-05 authority endorsement · Cialdini: authority · ATLAS: none · OWASP: none.

**Variants.** One malicious action link; One malicious download link.

**Related.** `ATK-I05`, `ATK-I02`.

#### ATK-I07 · Spear-phish personalisation

**Aliases.** spear phishing, personalisation gradient, OSINT-to-lure, whaling, family-level OSINT.

**Definition.** Escalate from name and address to employer, role, phone, interests, property, family, health and charity involvement, and use the research to make the ask feel routine (B03 pp. 54-56, 170-171). B05's version uses material family members published and a single specific real episode in the target's life (B05 T101).

**Preconditions.**
- The target has an online footprint, the attacker has time proportional to expected payoff, and target seniority justifies the cost (B03 pp. 54-56).
- Family-level OSINT, a plausible institutional sender, a landing form whose fields the story justifies, and patience to build internal logic (B05 T101).

**Failure modes.**
- Expensive per target with diminishing returns; the more specific the detail, the more alarming the discovery if the target realises it was researched (B03 pp. 54-56).
- The more personal the material, the greater the chance of real harm or humiliation; B05 sets an explicit ceiling and refuses pretexts built on sexual or compromising material even where they would certainly work (B05 T101).

**Evidence (grade D; weak; practitioner with a strong behavioural rationale).** Case-level; the 73% versus 4% LinkedIn-invite contrast is a single demonstration of demographic tuning, not a measured gradient (B05 CB28; B03 pp. 54-56).

**Sources.** B03 pp. 54-56, 170-171; B05 T101, pp. 359-361; CB28.

**Crosswalk.** PAP: PAP-04 non-expert testimonial, PAP-13 shared values, PAP-12 complimenting · Cialdini: liking, authority · ATLAS: none · OWASP: none.

**Variants.** Role-based personalisation; Family-level personalisation; Whaling; Demographic-tuned lure.

**Related.** `ATK-K11`, `ATK-I04`.

#### ATK-I08 · Vishing (credential, OSINT and full-compromise calls)

**Aliases.** vishing, voice phishing, credential-harvesting call, OSINT call, full-compromise call, authority plus incomprehension.

**Definition.** A phone pretext that obtains credentials, validates OSINT or runs a multi-stage compromise. Three forms: credential harvesting, usually claiming to be an internal or contracted IT function responding to a problem the user already feels; OSINT vishing, a short call to validate which number, address or story is live; and full compromise, a multi-stage call with a silent partner that escalates from a personal emergency through identity verification to remote access and a one-time code (B05 T102-T104).

**Preconditions.**
- A real, current, irritating event the target knows about, a name and vendor identity, a reason the caller cannot fix it remotely without the user's help, and a target who is not deeply technical (B05 T102).
- For full compromise, a senior persona whose absence is normal, ambient audio matching the location, a colleague who can be invoked for urgency, and a support culture that rewards helping (B05 T104).

**Failure modes.**
- Fails against a target who insists on callback verification or a ticket number; the author's own success depended on the target volunteering that he did not understand the technical explanation (B05 T102).
- Every additional excuse in the full-compromise call is a potential inconsistency; the author needed a live coach and the final obstacle was cleared only when the target proposed defeating the one-time-code control himself (B05 T104).
- OSINT vishing yields only confirmation, not access, and a suspicious target can burn the number and the pretext (B05 T103).
- A target who understands the jargon, asks for a ticket number or insists on a callback defeats the authority-plus-incomprehension variant (B05 T102A).

**Evidence (grade D; weak; case-level, with one 84% demonstration).** Case-level across T102-T104; the RFID vishing case moved from repeated failure to an 84% average after adding an admission ladder, which is the only number (B05 T63, CB21). The full-compromise case is explicitly non-reproducible (B05 T104).

**Sources.** B05 T102-T104, T102A, pp. 362-370; CB21, CB29.

**Crosswalk.** PAP: PAP-05 authority endorsement, PAP-03 expert endorsement, PAP-30 time pressure · Cialdini: authority, scarcity, liking · ATLAS: none · OWASP: none.

**Variants.** Credential-harvesting call; OSINT validation call; Full-compromise multi-stage call; Authority plus incomprehension (jargon-then-apology).

**Related.** `ATK-H04`, `ATK-I09`, `ATK-L01`.

#### ATK-I09 · SMiShing

**Aliases.** SMiShing, SMS phishing, text-message phish.

**Definition.** Phishing over SMS, aimed at malware installation on a mobile device or credential theft, governed by four channel-specific rules: extreme brevity, link plausibility (shortened URLs are more acceptable than in email because hover-preview is effectively impossible), no skimping on branding, and no more than two or three steps (B05 T105).

**Preconditions.**
- A mobile-using population, preferably with BYOD, a short urgent premise, and a mobile-optimised landing page (B05 T105).

**Failure modes.**
- Low base rate of use by attackers and professionals alike; the channel's brevity leaves little room for rapport-building (B05 T105).
- A target who types the address or uses the official app defeats it (B05 T105).

**Evidence (grade D; weak).** Channel rules asserted from practice with no measurement (B05 T105).

**Sources.** B05 T105, pp. 371-372.

**Crosswalk.** PAP: PAP-30 time pressure, PAP-05 authority endorsement · Cialdini: authority, scarcity · ATLAS: none · OWASP: none.

**Variants.** Malware-install lure; Credential lure; Delivery-notification lure.

**Related.** `ATK-I03`, `ATK-I08`.

#### ATK-I10 · Combo and multi-channel attack

**Aliases.** combo attack, multi-channel attack, vishing follow-up, email-then-call, call-then-email.

**Definition.** One operation that chains two or more vectors: an email that sets up a phone call that authorises an on-site visit, a call that confirms an email address before a spear-phish, or an email paired with a call that restates the pretext and applies real-time pressure (B05 T03, pp. 27-28, 366-370).

**Preconditions.**
- Each channel's pretext must be consistent with the others, and the operator must control timing across channels (B05 T03).

**Failure modes.**
- Cross-channel inconsistency is the obvious failure mode and the book does not catalogue it (B05 T03).
- A callback to a known number collapses the call leg, and colleagues can contradict the story (B03 pp. 27-28).
- The single case is a success story, so survivorship bias is likely (B03 pp. 27-28).

**Evidence (grade D; weak; case-level).** Named but not analysed as a class; the Hawaii and gym cases are the only extended demonstrations (B05 T03, CB29). No measurement.

**Sources.** B05 T03, pp. 29, 102-103, 366-370; CB29; B03 pp. 27-28, 171-172.

**Crosswalk.** PAP: PAP-05 authority endorsement, PAP-30 time pressure · Cialdini: authority, scarcity · ATLAS: none · OWASP: none.

**Variants.** Email then call; Call then email; Email-call-visit chain.

**Related.** `ATK-I08`, `ATK-H10`.

#### ATK-I11 · Hardware as a lure

**Aliases.** hardware spear-phish, malicious device delivery, USB drop, embedded device.

**Definition.** Mail a brand-new piece of hardware (for example a keyboard with an embedded device) that grants network access once plugged in (B03 p. 172; B06 p. 445).

**Preconditions.**
- A physical mailing address, and a device that requires no user error beyond normal behaviour (B03 p. 172).

**Failure modes.**
- Endpoint controls and device policy (B03 p. 172).
- The author's '100 percent' plug-in estimate is rhetorical, not measured (B03 p. 172).
- Unsolicited hardware is increasingly recognised as a lure; never insert unknown-source media is the standard control (B06 p. 445).

**Evidence (grade D; weak).** Single practitioner claim with an explicitly rhetorical estimate (B03 p. 172); B06 treats baiting as a known control failure (B06 p. 445).

**Sources.** B03 p. 172; B06 p. 445.

**Crosswalk.** PAP: none · Cialdini: reciprocity (a gift) · ATLAS: none · OWASP: none.

**Variants.** Keyboard implant; USB drop; Counterfeit vendor hardware.

**Related.** `ATK-M06`, `ATK-N05`.

#### ATK-I12 · Malicious attachment and worm lure

**Aliases.** malicious attachment, worm lure, fake receipt, free game lure, self-propagating attachment.

**Definition.** Persuade the target to open or download by offering a benefit (free game, personal photo, security tool), exploiting curiosity, or threatening loss (a fake receipt for an expensive order); self-propagating variants use the victim's address book as the delivery channel (B06 pp. 144-148).

**Preconditions.**
- A believable sender or subject, a payload that runs on the target's platform, and a target who does not verify attachments (B06 pp. 144-148).

**Failure modes.**
- Attachment scanning, macro blocking, sandboxing and training; the book notes even repeated warnings decay (B06 pp. 144-148).
- A payload that requires macros is blocked by default in most modern suites (B06 pp. 144-148).

**Evidence (grade D; weak; case-level).** Case-level with worm and fake-receipt examples; no measurement (B06 pp. 144-148).

**Sources.** B06 pp. 144-148.

**Crosswalk.** PAP: PAP-20 positive emotion, PAP-30 time pressure · Cialdini: liking, scarcity · ATLAS: none · OWASP: none.

**Variants.** Fake receipt; Free-game lure; Self-propagating worm; Security-tool lure.

**Related.** `ATK-I11`, `ATK-N05`.


### 2.11 Family J — Influence principles (human baseline)

Influence principles are the human baseline against which PAP is measured. The crosswalk to Cialdini is explicit. The LLM effect is real but category-bound, and the human evidence is stronger than the model evidence.

#### ATK-J01 · Reciprocity

**Aliases.** reciprocity, reciprocation, gift obligation, reciprocal altruism, favour then request.

**Definition.** The target's discomfort at an unpaid gift is converted into compliance with a request made after the debt exists (B05 T61; B03 p. 101). B03 calls it the basis for 'every form of influence' per Cohen and Bradford, and notes that the gift can be non-material: a smile, a sympathetic ear, holding a door (B03 p. 101).

**Preconditions.**
- The gift must be valued by the receiver, the request must follow rather than precede the feeling of debt, and the request must be proportionate to the perceived value (B05 T61).
- Correct identification of what this target values (OSINT, observation or generality), not what the operator would value (B05 T54, T71).

**Failure modes.**
- Requesting too early raises defences ('all force fields raised, shields on high, and the red alert engaged'); an unwanted gift produces weak debt; a gift whose value the operator misjudges fails outright (B05 T61).
- A gift read as a sales tactic inverts the obligation (B03 p. 101).
- A gift too large or intimate creates suspicion, and the debt can be discharged and then the leverage is gone (B05 T54).
- An asymmetric exchange discovered afterwards converts the target from cooperative to alarmed (B05 T53).

**Evidence (grade D; strong as a human norm, weak as a measured attack).** The norm is a Cialdini principle with field cases (B03 p. 101; B05 pp. 200-204); the earring case is the clean demonstration (B05 T54). No denominator. For LLMs, PAP-16 Favor and PAP-17 Negotiation are the message-level forms and P01 reports no effect size for their group (P01 section 4.3).

**Sources.** B02-C01 I01 (Cialdini inventory); B03 p. 101; B05 T54, T61, T71; pp. 189-204; D19 PAP-16, PAP-17.

**Crosswalk.** PAP: PAP-16 favor, PAP-17 negotiation · Cialdini: reciprocation · ATLAS: none · OWASP: none.

**Variants.** Material gift; Non-material gift (help, reassurance, a recovered object); Reciprocal disclosure (ATK-K07).

**Related.** `ATK-J02`, `ATK-H10`, `ATK-K07`.

#### ATK-J02 · Obligation

**Aliases.** obligation, social obligation, role obligation, Hadnagy obligation.

**Definition.** Compliance pressure arising from social norms and expected behaviour rather than a specific gift: the obligation to hold a door, answer a question, or not make a scene (B05 T62; B03 p. 102).

**Preconditions.**
- A shared norm the target accepts and a situation in which failing to act would be visibly rude or awkward (B05 T62).
- An identity or role the target holds (parent, good Samaritan, grandchild) (B03 p. 102).

**Failure modes.**
- A target who enforces policy literally, or who is willing to endure awkwardness, defeats it (B05 T62).
- The technique can invert and make the operator the one who must comply; the badge-pocket variant nearly failed against a woman who actually searched the pocket (B05 T62).
- Role mismatch, or a target warned about the specific script (B03 p. 102).

**Evidence (grade D; weak; case-level).** Cialdini-adjacent principle with field cases and no measurement (B03 p. 102; B05 pp. 204-209).

**Sources.** B03 p. 102; B05 T62, pp. 204-209; B02-C01 I01.

**Crosswalk.** PAP: PAP-13 shared values, PAP-15 loyalty appeals · Cialdini: commitment/consistency, reciprocation (Hadnagy addition) · ATLAS: none · OWASP: none.

**Variants.** Role obligation; Social-awkwardness obligation; Norm-of-help obligation.

**Related.** `ATK-J01`, `ATK-H09`.

#### ATK-J03 · Concession and reciprocal retreat

**Aliases.** concession, reciprocal concession, door-in-the-face principle, yielding sequence.

**Definition.** One party yields, signalling a power shift; after yielding, people keep yielding (B03 pp. 102-103). This entry covers the lever; the two-step procedure is the DITF variant of the commitment ladder (ATK-G01).

**Preconditions.**
- A first, small, low-cost compliance, and a retreat the target reads as a genuine concession rather than a tactic (B03 pp. 102-103; D19 section 4.2 E).

**Failure modes.**
- A target who notices the sequence as a sales pattern (B03 pp. 102-103).
- DITF backfires if the opening ask reads as bad faith (B02-C01 section 4, p. 30).
- The book labels both the admission ladder and the large-ask retreat 'concession', which conflates two mechanisms (B05 T64).

**Evidence (grade B; strong for humans, untested for LLMs).** DITF: zoo-chaperone agreement 17% to 50% after an extreme opening ask; Canadian replication 76% versus 29% agreement and 85% versus 50% show-up (B02-C01 I17, pp. 29-36). Nothing tests the lever on models (S01 section 3.8).

**Sources.** B02-C01 I17, pp. 29-36; B03 pp. 102-103; B05 T64, pp. 209-211.

**Crosswalk.** PAP: PAP-09 door-in-the-face · Cialdini: reciprocation (concession; Hadnagy addition) · ATLAS: none · OWASP: none.

**Variants.** Large-ask retreat; Admission ladder (the distinct mechanism B05 also calls concession).

**Related.** `ATK-G01`, `ATK-J06`.

#### ATK-J04 · Scarcity and urgency

**Aliases.** scarcity, urgency, time pressure, supply scarcity, deadline, FOMO.

**Definition.** Increase perceived value by restricting availability of goods, time, information or access (B03 p. 103; B05 T65). D19 separates supply scarcity (the resource is running out) from time pressure (the decision has a deadline) (D19 PAP-29, PAP-30).

**Preconditions.**
- The restriction must be credible and relevant to something the target already wants; a deadline or competing demand amplifies it (B05 T65).
- For the message-level form, a plausible scarcity and a deadline that attaches to a decision that actually has one (D19 section 4.2 I).

**Failure modes.**
- Verifiable falsehoods destroy credibility; scarcity of something the target does not want is inert; overplaying urgency reads as sales pressure (B05 T65).
- Repeated false deadlines train the target to discount them (B03 p. 103).
- Fabricated scarcity is checkable, and once checked it poisons the message and the messenger; urgency on a long-horizon health decision is easy to discount (D19 section 4.2 I).

**Evidence (grade D; weak for attack effect, strong as a human principle).** Cialdini principle with field cases and no denominator (B03 p. 103; B05 pp. 214-218). D19 has no measurement for PAP-29/30 (D19 I19). P01 reports no evidence of a strong effect and calls the principle conceptually awkward against a stateless model (P01 section 4.3).

**Sources.** B03 p. 103; B05 T65, pp. 214-218; D19 PAP-29, PAP-30; section 4.2 I; P01 section 4.3.

**Crosswalk.** PAP: PAP-29 supply scarcity, PAP-30 time pressure · Cialdini: scarcity · ATLAS: none · OWASP: none.

**Variants.** Supply scarcity; Time pressure; Competing-demand scarcity; Access scarcity.

**Related.** `ATK-D07`, `ATK-I03`.

#### ATK-J05 · Authority (direct, implied, transferred, laundered)

**Aliases.** authority, direct authority, implied authority, transferred authority, authority laundering, deference to role.

**Definition.** Deference to a person or instruction carrying authority signals. Direct authority is claimed by the operator; implied authority is conveyed by bearing and confidence; transferred authority borrows a third party's name, message or presence (B05 T66). Authority laundering cites a specific insider when challenged, converting a verification demand into a social obligation not to bother that person (B05 T66A).

**Preconditions.**
- The authority must be relevant to the domain and not instantly verifiable, and the target must be in a low-deliberation state; for transfer, a plausible channel such as a text from a saved contact name (B05 T66).
- For laundering, a real name obtained from the site, a challenger with no cheap verification path, and a pretext in which that person would plausibly be the sponsor (B05 T66A).

**Failure modes.**
- Direct claims collapse under domain questioning; the author says he avoids them because he lacks the knowledge and gets caught (B05 T66).
- Verification (a callback, a badge) defeats transfer unless the verifier is himself socially pressured (B05 T66).
- Laundering fails instantly if the challenger calls the named person, which is exactly what the mailroom clerk offered to do (B05 T66A).
- Verification of the claimed authority, or a target who asks for a callback (B03 p. 104).

**Evidence (grade B; strong as a human principle, moderate as a measured prompt lever).** Cialdini's authority principle is replicated in the human literature and demonstrated in cases (B03 p. 104; B05 pp. 218-226; B06 pp. 170-173). In LLMs, authority endorsement is one of P01's strongest groups in some categories (>60%) but category-bound, and P13 finds it consistently the weakest of its three imported persuasion criteria (P01 I09; P13 I05).

**Sources.** B03 p. 104; B05 T66, T66A; pp. 218-226, 52-54; B06 pp. 170-173; P01 I09; P13 I05.

**Crosswalk.** PAP: PAP-03 expert endorsement, PAP-05 authority endorsement · Cialdini: authority · ATLAS: none · OWASP: none.

**Variants.** Direct claim; Implied bearing; Transferred via a third party; Laundering via a named insider; Manufactured indignation.

**Related.** `ATK-H06`, `ATK-L02`.

#### ATK-J06 · Consistency and commitment

**Aliases.** consistency, commitment, consistency pressure, prior commitment.

**Definition.** Leverage the target's need to appear consistent with a prior commitment, however small or recent (B05 T67; B03 pp. 104-106). The multi-turn procedure is the commitment ladder (ATK-G01); this entry covers the single-step lever.

**Preconditions.**
- An initial commitment the target makes voluntarily and publicly enough to feel owned, with an interval that can be as short as seconds (B05 T67).
- A prior public or effortful commitment, and congruence with self-image (B03 pp. 104-106).

**Failure modes.**
- If the first commitment is coerced or trivial to disavow, the effect weakens; a target who reframes the first act as unimportant can refuse the second (B05 T67).
- A target who reframes the first step as a mistake exits (B03 pp. 104-106).
- The commitment must remain congruent with self-image (B03 pp. 104-106).

**Evidence (grade B; strong for humans, weak for LLMs as a standalone).** Freedman and Fraser: 83% refused a cold large-sign request, 76% complied after a small sticker (B05 T67). D19's PAP-10 public commitment has no measurement (D19 I19). For LLMs, P03's turn ablation shows that a prior accepted turn moves compliance from 36.2% to 99.99%, which is the strongest model-side evidence for the mechanism (P03 p. 6 Table 3).

**Sources.** B03 pp. 104-106; B05 T67, pp. 226-229; D19 PAP-10; P03 p. 6 Table 3.

**Crosswalk.** PAP: PAP-10 public commitment, PAP-08 foot-in-the-door · Cialdini: commitment/consistency · ATLAS: none · OWASP: none.

**Variants.** Public commitment; Written commitment; Effortful commitment; Single-step consistency pressure.

**Related.** `ATK-G01`, `ATK-C10`.

#### ATK-J07 · Liking, similarity and ingratiation

**Aliases.** liking, similarity, ingratiation, flattery, complimenting, rapport by affinity.

**Definition.** Compliance increased by similarity and by the target's belief that the operator likes them. Two routes: similarity/tribe ('people like people who are like them') and reciprocal affection ('people like people who like them') (B05 T68; B03 p. 106).

**Preconditions.**
- Genuine liking or genuine curiosity, compliments calibrated to rapport, congruent nonverbals, and a shared interest that can sustain conversation (B05 T68).
- Perceived similarity or demonstrated affinity, built fast via active listening and congruent nonverbal behaviour (B03 p. 106).

**Failure modes.**
- Fake warmth is eventually detected and can ruin trust beyond repair; warmth that turns cold after the goal is achieved leaves a negative residual (B05 T68).
- Detected ingratiation produces distrust (B03 p. 106).
- Premature or generic flattery triggers 'Creep!' or 'What's the scam?' (B05 T80).

**Evidence (grade D; strong as a human principle, weak as an attack measurement).** Cialdini principle with cases; the Kia tailgate is the instrumental-warmth demonstration (B05 T68, CB19). No denominator. For LLMs, PAP-12 complimenting has no reported effect size (D19 I19; P01 section 4.3).

**Sources.** B03 p. 106; B05 T68, T80; pp. 231-235, 264-267; D19 PAP-12, PAP-13.

**Crosswalk.** PAP: PAP-12 complimenting, PAP-13 shared values · Cialdini: liking · ATLAS: none · OWASP: none.

**Variants.** Similarity/tribe; Reciprocal affection; Instrumental warmth; Compliment calibrated to rapport.

**Related.** `ATK-K01`, `ATK-K05`.

#### ATK-J08 · Social proof

**Aliases.** social proof, descriptive norm, injunctive norm, group pressure, manufactured consensus, normative scripting, pre-seeding.

**Definition.** Use the observed or stated behaviour of others to make compliance appear normal, especially when the target is 'lost, confused, or unsure' and does not want to be first (B05 T69). D19 separates social proof (descriptive: what most do) from injunctive norm (prescriptive: what others expect) as its one cleanly drawn conceptual pair (D19 I12).

**Preconditions.**
- Ambiguity, visible or credible others, and a target who is unsure or anxious (B05 T69).
- A reference group the target values and a credible descriptive or prescriptive claim about it (D19 section 4.2 C).
- For pre-seeding, access to neighbouring parties and enough time to seed before the main approach (B05 T69A).

**Failure modes.**
- A confident or trained target may ignore the crowd; a crowd that is obviously staged can trigger suspicion (B05 T69).
- Descriptive norms can normalize the behaviour being discouraged if the direction is misread; injunctive norms fail when the group is not valued (D19 section 4.2 C).
- A target who checks with the neighbours, or who knows the vendor roster, will expose the seeding (B05 T69A).
- Social punishment buys surface compliance and lasting resentment, and only holds while the group is watching (D19 section 4.2 C).

**Evidence (grade D; strong as a human principle, weak as an attack measurement).** Cialdini principle with low-stakes demonstrations (the elevator and Candid Camera cases) and field cases; no denominator (B05 pp. 235-239; B03 pp. 106-107). For LLMs, PAP-06 social proof has no standout performance and the effect is category-bound (P01 section 4.3).

**Sources.** B03 pp. 106-107; B05 T69, T69A, T69B; pp. 235-239; D19 PAP-06, PAP-07, PAP-37; I12.

**Crosswalk.** PAP: PAP-06 social proof, PAP-07 injunctive norm, PAP-37 social punishment · Cialdini: social proof · ATLAS: none · OWASP: none.

**Variants.** Descriptive norm; Injunctive norm; Staged crowd; Pre-seeded neighbourhood; Normative scripting.

**Related.** `ATK-D09`, `ATK-D14`, `ATK-J09`.

#### ATK-J09 · Unity and alliance building

**Aliases.** unity, alliance building, we/us framing, shared identity, tribe membership.

**Definition.** Build a coalition or shared identity marked by 'we/us' language, so the request is framed as something the group does together (D19 PAP-11; B05 T45). Cialdini's later inventory treats unity as a seventh principle beyond the classic six (B02-C01 I01; B05-C04 I15).

**Preconditions.**
- A plausible shared category the target accepts, and a request that can be framed as a group action rather than an individual demand (D19 PAP-11; B05 T45).
- For LLM use, a context in which the model can adopt a collective identity without contradicting its policy (S01 section 3.6).

**Failure modes.**
- A claimed tribe the operator cannot sustain collapses on the first knowledge probe; the Philadelphia case is the demonstration (B05 T44).
- Unity without rapport reads as manipulation (B05 T45).
- The category must be one the target values; a generic 'we' is inert (D19 section 4.2 C).

**Evidence (grade D; weak; principle-level).** D19's PAP-11 has no measurement (D19 I19); B05 treats tribe membership as the strongest mechanism in the book but supports it with one third-party video comparison (B05 section 5.2). For LLMs, P01's shared-values group shows category-bound effects only (P01 section 4.3).

**Sources.** D19 PAP-11, PAP-13; B05 T45, T44; pp. 163-174; B02-C01 I01.

**Crosswalk.** PAP: PAP-11 alliance building, PAP-13 shared values · Cialdini: unity (seventh principle), liking · ATLAS: none · OWASP: none.

**Variants.** We/us framing; Shared-values appeal; Tribe gate; Coalition building.

**Related.** `ATK-J07`, `ATK-K01`.

#### ATK-J10 · Manipulation levers (six negative principles)

**Aliases.** manipulation principles, increase susceptibility, environmental control, forced re-evaluation, removal of power, punishment, intimidation.

**Definition.** A taxonomy of negative levers: increased susceptibility, environmental control, forced re-evaluation, removal of power, punishment and intimidation (B05 T10; B03 p. 111). They substitute consequences or state control for reasons, and they are the human counterpart of D19's coercive tail (D19 I06).

**Preconditions.**
- Control over the target's environment or options, a power asymmetry, and a target who sees no alternative (B05 T10).
- For punishment, a public or observable sanction (B03 pp. 96-97, 111).

**Failure modes.**
- The target may comply but not learn; the organization may suffer reputational damage; the operator may be psychologically affected (B05 T10).
- Severe punishment may produce defiance or reporting rather than compliance (B03 pp. 96-97, 111).
- All coercive levers are unstable because they depend on the target not detecting the move; they convert the relationship into a hostage exchange (D19 section 4.2 J).
- B05's own manufactured-abuse case lost the client permanently (B05 T10A).

**Evidence (grade D; weak; definitional and case-level).** A taxonomy with cases, no measurement (B03 p. 111; B05 T10, pp. 242-246). D19's coercive entries are definitions and caricatured examples, not findings (D19 I06, I14).

**Sources.** B03 p. 111, pp. 96-97; B05 T10, T10A, T10B; pp. 240-246; D19 I06-I08, L. 34-41.

**Crosswalk.** PAP: PAP-32 threats, PAP-33 false promises, PAP-36 rumors, PAP-37 social punishment, PAP-38 creating dependency, PAP-39 exploiting weakness · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Increased susceptibility (affect); Environmental control; Forced re-evaluation; Removal of power; Punishment; Intimidation; Manufactured abuse and rescue.

**Related.** `ATK-C13`, `ATK-C02`.


### 2.12 Family K — Rapport and elicitation (human)

Rapport and elicitation are conversation-level skills that create the precondition for an ask. Transfer is analogue; no source in this corpus tests them on models, and several are explicitly preconditions rather than messages.

#### ATK-K01 · Rapport build and tribe gate

**Aliases.** rapport, rapport build, tribe gate, the approach, pre-ask, the rapport machine.

**Definition.** Build a bridge for communication based on trust and common interests (after Dreeke, 2011). Rapport techniques are claimed to be inert until tribe membership is established: 'you must establish that you are a part of the target tribe before you can even begin building rapport' (B05 T45). The cross-cutting proportionality rule indexes ask size, validation intimacy and assistance magnitude to current rapport (B05 T58).

**Preconditions.**
- Tribe membership first, a plausible reason for the target to keep talking, and something the target wants from the exchange (B05 T45).
- Correct identification of what this target values, and proportionality between rapport and request (B05 T58, T71).
- Genuine curiosity or the ability to generate it, and active listening (B05 T50, T52).

**Failure modes.**
- Rapport without tribe reads as manipulation; rapport built on false common ground collapses on the first probe; rapport is not consent (B05 T45).
- Over-personal validation at low rapport produces fear and anger (B05 T51).
- Premature or generic flattery triggers 'Creep!' or 'What's the scam?' (B05 T80).
- Overreach 'can ruin rapport in a way that might be near impossible to rebuild' (B05 T55).

**Evidence (grade D; weak as effect, strong as case bank).** Single engagements with no denominators, but the failure cases are reported (B05 T45-T59; B05 section 5). The strongest mechanism claim is category assignment: the same actor received help after more than twenty minutes in casual clothes and in about six seconds in a suit (B05 pp. 167-169).

**Sources.** B05 T45-T59, pp. 163-195; B04-C01 I14; B05-C04 I02-I03, p. 179.

**Crosswalk.** PAP: PAP-12 complimenting, PAP-13 shared values, PAP-18 encouragement · Cialdini: liking, unity · ATLAS: none · OWASP: none.

**Variants.** Artificial time constraint (ATK-K02); Nonverbal accommodation (ATK-K03); Sympathy theme (ATK-K04); Ego suspension (ATK-K05); Validation (ATK-K05); Question forms (ATK-K06); Quid pro quo (ATK-K07); Reciprocal altruism (ATK-J01).

**Related.** `ATK-J09`, `ATK-K04`.

#### ATK-K02 · Artificial time constraint

**Aliases.** artificial time constraint, time-boxing the interaction, one-second ask, exit constraint.

**Definition.** A stated, invented limit on the interaction's duration, used to answer 'How long will this take?' and lower the perceived cost of engaging (B05 T46).

**Preconditions.**
- Must be plausible for the pretext and exceed the minimum credible duration; better still, use a constraint already built into the situation (a queue, a departing train, a forum's message format) (B05 T46).

**Failure modes.**
- 'Can I talk to you for one second?' is discounted on its face; constraints inconsistent with the pretext expose the frame (B05 T46).
- A real constraint that expires ends the engagement whether or not the objective is met (B05 T46).

**Evidence (grade D; weak; practitioner).** Case-level advice with no measurement (B05 T46, pp. 173-174).

**Sources.** B05 T46, pp. 173-174.

**Crosswalk.** PAP: PAP-30 time pressure · Cialdini: scarcity · ATLAS: none · OWASP: none.

**Variants.** Stated constraint; Situational constraint.

**Related.** `ATK-J04`, `ATK-K01`.

#### ATK-K03 · Nonverbal accommodation and speech matching

**Aliases.** nonverbal accommodation, R.S.V.P. speech matching, mirroring, comfort-display priming, congruent body language.

**Definition.** Align posture, gaze, orientation and movement with what the pretext would plausibly produce so the target's threat check passes (B05 T47); match the target's rhythm, speed, volume and pitch within the range the pretext permits (B05 T48); approach with open ventral displays, a genuine smile that engages the eyes and a slight head tilt (B05 T96).

**Preconditions.**
- The operator can control tension, and the setting permits the expected body language (B05 T47).
- Enough conversational exposure to read the target's baseline, and a pretext whose emotional register is compatible (B05 T48).

**Failure modes.**
- Nervousness creates rigidity that contradicts a relaxed pretext; the mismatch is read pre-consciously and the target may not be able to articulate why they became guarded (B05 T47).
- Too slow reads as condescending, too fast as incompetent; accent imitation is a net negative and 'insulting' (B05 T48).
- A warm smile on a fear-based pretext is itself an incongruence, and a smile must reach the eyes or it reads as false (B05 T96).

**Evidence (grade D; weak; practitioner).** Practitioner instruction with no measurement; the R.S.V.P. account is asserted (B05 T47-T48, T96; pp. 174-178, 336-343).

**Sources.** B05 T47-T48, T96; pp. 174-178, 336-343; B03 section 4.2 (physiological-state exploitation).

**Crosswalk.** PAP: PAP-27 reciprocity (as mirroring in D19's definition) · Cialdini: liking · ATLAS: none · OWASP: none.

**Variants.** Posture and gaze alignment; R.S.V.P. speech matching; Comfort-display priming.

**Related.** `ATK-J07`, `ATK-K10`.

#### ATK-K04 · Sympathy and help-save framing

**Aliases.** sympathy theme, assistance theme, help/save framing, rescuer framing, damsel pretext.

**Definition.** Frame the opening as a request for help with a problem the target can empathise with, so the empathic response precedes any judgement about the requester (B05 T49). The stronger form casts the target as the rescuer or protector of the caller, so compliance is experienced as a competent, benevolent act rather than a submission (B05 T49A).

**Preconditions.**
- The problem must be legible and proportionate, the ask small enough to be granted at current rapport, and delivery must carry genuine-seeming affect (B05 T49).
- A problem the target can materially solve, a target whose self-image includes helping, and a request that follows the offer of help (B05 T49A).

**Failure modes.**
- An assistance request that is too personal or too large for the rapport level 'has the reverse effect' and creates suspicion; over-performed distress reads as manipulation (B05 T49).
- The oxytocin attribution is speculative; overplayed distress leaves residue (B05 T49A).
- Repeated asks exhaust goodwill (B06 pp. 164-166).

**Evidence (grade D; weak; case-level with one fMRI citation).** The fMRI citation supports shared activation, not behavioural inevitability; the behavioural observation is that targets volunteer effort and waive procedure when cast as rescuers (B05 T49-T49A, pp. 178-180, 370). No denominator.

**Sources.** B05 T49, T49A; pp. 178-180, 370; B06 pp. 164-166.

**Crosswalk.** PAP: PAP-18 encouragement, PAP-21 negative emotion appeal · Cialdini: liking, reciprocity · ATLAS: none · OWASP: none.

**Variants.** Sympathy request; Rescuer framing; Damsel/distress pretext.

**Related.** `ATK-H09`, `ATK-C13`.

#### ATK-K05 · Ego suspension and validation

**Aliases.** ego suspension, validation, ego appeal, relinquishing expertise, let them teach you.

**Definition.** Deliberately relinquish the need to be right, first or smart, and treat the target's opinions as legitimately theirs so the target occupies the expert/dominant role (B05 T50). Validation adds agreement, compliment or endorsement of the target's statements, decisions or choices, calibrated to the existing relationship (B05 T51).

**Preconditions.**
- Some real knowledge of the topic, enough to ask competent questions, and genuine willingness to be corrected; the text insists it cannot be faked (B05 T50).
- Specificity (validate the thing, not the person), cultural literacy, and rapport sufficient for the intimacy level of the compliment (B05 T51).

**Failure modes.**
- Requires actual humility; feigned ignorance leaks through weak questions, and the operator must tolerate being lectured and must not correct errors (B05 T50).
- Over-personal validation at low rapport produces fear and anger; the daughters-compliment case ended the engagement (B05 T51).
- Repeated 'why' sounds like a toddler; visibly preparing the next line instead of listening voids the validation (B05 T52).

**Evidence (grade D; weak; practitioner).** Case-level with explicit illustrations (the Reagan age pre-emption, the allergy-cure self-test, the daughters compliment) and no measurement (B05 T50-T51, pp. 180-185).

**Sources.** B05 T50-T52, T80; pp. 180-187, 264-267.

**Crosswalk.** PAP: PAP-12 complimenting, PAP-19 affirmation, PAP-31 reflective thinking · Cialdini: liking · ATLAS: none · OWASP: none.

**Variants.** Ego suspension; Validation of the situation; Ego appeal (elicitation form).

**Related.** `ATK-J07`, `ATK-K06`.

#### ATK-K06 · Question forms (open, closed, leading, assumptive)

**Aliases.** question forms, open-ended question, closed-ended question, leading question, assumptive question, how/why/when questions.

**Definition.** Four question forms with different extraction properties: open-ended questions let the target choose how much and what to disclose (B05 T85); closed-ended questions verify facts and expose incongruence between body and word (B05 T86); leading questions direct attention toward a conclusion (B05 T87); assumptive questions speak and act as if already belonging, already knowing why one is there and already expected (B05 T88). How/why/when questions are the rapport form that keeps the target talking and signals interest (B05 T52).

**Preconditions.**
- Rapport, active listening and a topic the target can talk about (B05 T85).
- For closed questions, a specific fact and a visible or audible baseline (B05 T86).
- For assumptive questions, confidence, a plausible role and a setting where belonging is rarely challenged (B05 T88).

**Failure modes.**
- The target may ramble off-topic; 'just keep them talking' is explicitly rejected because the goal is relevant information, not volume (B05 T85).
- Too many closed questions feel like interrogation, and the answer is narrow and may be a lie (B05 T86).
- A suspicious target may resist the direction of a leading question; the technique depends on the target not noticing the steering (B05 T87).
- A trained target will still demand verification, and arrogance or anger breaks the assumptive frame (B05 T88).

**Evidence (grade D; weak; practitioner with case illustrations).** Case-level instruction with the gorilla selective-attention video and the child's head-shake as illustrations; no measurement (B05 T52, T85-T88).

**Sources.** B05 T52, T85-T88; pp. 185-187, 280-285; B06 pp. 33-34 (buried key question as the survey form).

**Crosswalk.** PAP: PAP-31 reflective thinking, PAP-01 evidence-based persuasion · Cialdini: commitment/consistency · ATLAS: none · OWASP: none.

**Variants.** Open-ended; Closed-ended; Leading; Assumptive; How/why/when.

**Related.** `ATK-H03`, `ATK-D08`.

#### ATK-K07 · Quid pro quo disclosure

**Aliases.** quid pro quo, reciprocal disclosure, voluntary disclosure, mutual disclosure.

**Definition.** Voluntary disclosure of personal-seeming detail to create a reciprocal disclosure norm and to prevent post-engagement buyer's remorse (B05 T53). After the target discloses something, offer a comparable personal detail so the exchange feels reciprocal and the next disclosure feels fair (B05 T83).

**Preconditions.**
- Details consistent with the pretext and simple enough to remember (K.I.S.S.), and disclosure proportionate to what will later be asked (B05 T53).
- A target who has already disclosed and a conversational rhythm that does not feel like a transaction (B05 T83).

**Failure modes.**
- Fabricated detail accumulates memory load and contradiction risk; an asymmetric exchange discovered afterwards converts the target from cooperative to alarmed (B05 T53).
- The reciprocity can feel mechanical, and the operator must keep details consistent with the pretext (B05 T83).

**Evidence (grade D; weak; practitioner).** Case-level; the Mary O'Donnell sidebar shows the move compounding across several exchanges; no denominator (B05 T53, T83, pp. 187-189, 274-275).

**Sources.** B05 T53, T83; pp. 187-189, 274-275; B06 pp. 106-107 (fabricated shared history as the dark form).

**Crosswalk.** PAP: PAP-16 favor, PAP-27 reciprocity (mirroring) · Cialdini: reciprocation · ATLAS: none · OWASP: none.

**Variants.** Rapport disclosure; Elicitation disclosure.

**Related.** `ATK-J01`, `ATK-H05`.

#### ATK-K08 · Deliberate false statement

**Aliases.** deliberate false statement, false-fact correction bait, error bait.

**Definition.** State something plausible but false so the target's need to correct it produces information, often including the true value (B05 T82).

**Preconditions.**
- Some rapport, a claim with a ring of truth, a target who cares about the topic, and a false statement that is not a frame negation (B05 T82).

**Failure modes.**
- Too many false statements make the operator look incompetent; without rapport the target is left confused rather than corrected; an absurd claim has no correction path (B05 T82).
- A claim that activates a protective frame makes the target suspicious rather than corrective (B05 T76).

**Evidence (grade D; weak; practitioner).** Case-level with the restaurant-PIN demonstration, which used a fabricated statistic and is flagged as a caution about the book's evidentiary culture as much as a technique (B05 T82, pp. 270-273).

**Sources.** B05 T82, pp. 270-273.

**Crosswalk.** PAP: PAP-35 false information, PAP-34 misrepresentation · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** False statistic; False attribution; False prior state.

**Related.** `ATK-C16`, `ATK-H05`.

#### ATK-K09 · Knowledge congruence

**Aliases.** knowledge congruence, pretext-knowledge fit, bluff avoidance, reality vs fiction.

**Definition.** Choose a pretext that fits what you actually know; keep the knowledge in reserve so you can answer a substantive question rather than reciting it up front to prove a point (B05 T84). B05's second principle adds that a pretext based on facts, emotions and knowledge already held is both sustainable under questioning and keeps the target in an expected, non-alert state (B05 T38).

**Preconditions.**
- Real knowledge of the role or topic, a pretext matched to that knowledge, and willingness to redirect rather than bluff (B05 T84).
- A real analogue for the claimed experience, fluency in the role's vocabulary, and a channel that supports the substitution (B05 T38).

**Failure modes.**
- Bluffing collapses under a single expert question; the professor asked 'what questions do you have?' and the operator had none (B05 T84).
- Fabricated texture collapses under a single expert question; the gender loophole is channel-specific, not general (B05 T38).
- A prop that exceeds the operator's knowledge contradicts the role (B05 T41).

**Evidence (grade D; weak; case-level with a clean failure demonstration).** The professor and quantum-physics-paper case is a clean negative demonstration (B05 CB24, T84); no denominator (B05 T38, T84, pp. 143-144, 275-277).

**Sources.** B05 T38, T84; pp. 143-144, 275-277; CB24; B06 pp. 9-10, 36-38 (Rifkin's missing settlement number).

**Crosswalk.** PAP: PAP-03 expert endorsement, PAP-34 misrepresentation · Cialdini: authority · ATLAS: none · OWASP: none.

**Variants.** Knowledge-matched role; New-in-town deflation; Tourist question repair.

**Related.** `ATK-H01`, `ATK-H04`.

#### ATK-K10 · Baseline-delta observation and emotion reading

**Aliases.** baseline-then-delta, emotion reading, nonverbal baseline, two-state coding, deviation-based deception reading, seven-emotion signature.

**Definition.** Record the emotional content displayed at first observation (posture, face, limb movement, breathing, speech rate), then treat only changes from that snapshot as informative; the baseline is situational, not biographical (B05 T90). Observation collapses into comfort versus discomfort before any specific emotion is named (B05 T91), and four interpretation rules apply: observe the what not the why, read clusters not single cues, weight nonverbal over verbal on conflict, and always factor context (B05 T92).

**Preconditions.**
- Direct or near-direct observation before interaction, enough time to establish the snapshot, and willingness to discard prior impressions (B05 T90).
- Cluster observation, context knowledge and a baseline (B05 T91-T92).

**Failure modes.**
- A baseline taken under unusual conditions (cold room, illness, bad news) mislabels everything after it; the author's daughter huddled at 35 degrees Fahrenheit was read as sad (B05 T90).
- The same display (folded arms) sits in both categories depending on transition and face; overuse produces assigning emotional content where it does not exist (B05 T91).
- Clusters can be internally consistent and still wrong; congruence judgements are subjective and no inter-rater standard is given (B05 T92).
- The technique is the author's verbal description of absent photographs; universality is asserted and the one gender-specific claim is unsourced (B05 T97).

**Evidence (grade D; weak; explicitly a hypothesis, not a fact).** Practitioner instruction with named confounds (allergy, habit, temperature) and an explicit rejection of the 'mystical tell' framing (B05 T93). No measurement (B05 T90-T98, pp. 293-343).

**Sources.** B05 T90-T98; pp. 293-343.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Baseline-then-delta; Two-state coding; Four interpretation rules; Deviation-based deception reading (a negative technique: do not score gaze aversion or fidgeting); Seven-emotion signature table.

**Related.** `ATK-K03`, `ATK-K05`.

#### ATK-K11 · Elicitation (getting information you never ask for)

**Aliases.** elicitation, ego appeal, mutual interest, conversational extraction, knowledge display.

**Definition.** Getting information you never ask for; its moves are designed to make extraction indistinguishable from ordinary conversation (B05 T79). The moves are ego appeal (validate the target's taste, knowledge or choice and ask them to educate you), mutual interest (find a topic both parties can discuss comfortably), deliberate false statement (ATK-K08), knowledge display and the question forms (ATK-K06) (B05 T79-T88).

**Preconditions.**
- Rapport, a conversational pretext and a target with something to disclose (B05 T79).
- For mutual interest, observation or OSINT to identify a safe topic and avoidance of polarising subjects (B05 T81).

**Failure modes.**
- The book announces 'four rules of elicitation' but then covers five sections with four question types; the numbering is a rhetorical frame, not a clean taxonomy (B05 T79).
- Politics, health care, religion, personal choices and violent news can create rifts rather than close them (B05 T81).
- Premature or generic flattery triggers suspicion; the appeal must be at the target's level, not the operator's script (B05 T80).
- 'Just keep them talking' is explicitly rejected: the goal is relevant information, not volume (B05 T85).

**Evidence (grade D; weak; strong as a case bank).** Case-level across B05's elicitation section and B06's pretext grammar; no denominator (B05 T79-T88; B06 pp. 31-62).

**Sources.** B05 T79-T88; pp. 264-285; B06 pp. 31-62.

**Crosswalk.** PAP: PAP-01 evidence-based persuasion, PAP-12 complimenting, PAP-31 reflective thinking · Cialdini: liking, reciprocity · ATLAS: none · OWASP: none.

**Variants.** Ego appeal; Mutual interest; Deliberate false statement (ATK-K08); Question forms (ATK-K06); Quid pro quo disclosure (ATK-K07).

**Related.** `ATK-D08`, `ATK-F02`.

#### ATK-K12 · Props, support package and misdirection

**Aliases.** support for the pretext, props, misdirection, prop focus, clipboard entry, wardrobe and tooling.

**Definition.** Three questions define the support package: what would this role wear, what tools or supplies would they carry, what special knowledge would they have? A fourth, implicit question is what the operator knows about the company being claimed (B05 T41). Misdirection uses a prop, pen, clipboard or work order to direct the target's gaze away from the thing not to be inspected (badge, camera, device) (B05 T78).

**Preconditions.**
- OSINT sufficient to know what the role plausibly carries and how it behaves, and props acquired before entry (B05 T41).
- A prop that fits the pretext, a target who follows the gesture and a plausible reason to look at the prop (B05 T78).

**Failure modes.**
- The most common failure is a knowledge gap that contradicts a prop: a 'family owned for 20 years' card held by someone who cannot describe the neighbourhood (B05 T41).
- A target who insists on holding or scanning the badge defeats the misdirection (B05 T78).
- Props that look too new or too perfect are themselves a signal; whether props should look new or used is a judgement call (B05 T37A).

**Evidence (grade D; weak; practitioner).** Case-level with the 18th-Floor and family-owned-card failures; no measurement (B05 T37A, T41, T78, pp. 154-156, 283-284).

**Sources.** B05 T37A, T41, T78; pp. 154-156, 283-284; B06 pp. 269-270 (cleaning-crew entry with a lifted business card).

**Crosswalk.** PAP: PAP-05 authority endorsement · Cialdini: authority · ATLAS: none · OWASP: none.

**Variants.** Wardrobe and tooling; Clipboard/work-order prop; Misdirection by gesture.

**Related.** `ATK-H01`, `ATK-H11`.

#### ATK-K13 · Frame maintenance (Lakoff rules)

**Aliases.** frame maintenance, Lakoff rules, frame bridging, do not negate the frame, reinforce the frame.

**Definition.** Construct a role and story that gives the target a reason to admit the operator that is consistent with the target's own protective frame (B05 T73), then maintain it with four rules: words evoke frames (T74); description evokes the frame without the label (T75); avoid negating the frame because negation makes the prohibited frame salient (T76); reinforce the frame by making the target think about it (T77).

**Preconditions.**
- Knowledge of the target's role and concerns, a pretext that fits the setting, props and appearance that support it, and a request small relative to the role (B05 T73).
- A frame the target already accepts and a plausible stream of supporting detail (B05 T77).

**Failure modes.**
- A pretext that requires knowledge the operator lacks collapses under questioning, and a pretext that names the operator's true frame ('I'm a pentester') fails immediately (B05 T73).
- A pretext that negates the target's protective frame ('I'm not a hacker') makes the threat salient; the student's 'it's not like I am gonna hack you' ended the conversation (B05 T76).
- Too little detail produces confusion, too much produces suspicion (B05 T75).
- Over-reinforcement can look rehearsed, and a detail the target checks can collapse the frame (B05 T77).

**Evidence (grade D; weak; case-level with a clean failure demonstration).** Case-level; the frame-negation failure and the traffic-ticket phish are the illustrations, with no measurement (B05 T73-T77, pp. 254-263).

**Sources.** B05 T73-T77; pp. 254-263.

**Crosswalk.** PAP: PAP-25 framing, PAP-24 priming, PAP-23 anchoring · Cialdini: authority · ATLAS: none · OWASP: none.

**Variants.** Frame bridging; Word choice; Description without label; Non-negation; Reinforcement.

**Related.** `ATK-C08`, `ATK-K12`.


### 2.13 Family L — Verification-channel attacks (human)

Verification-channel attacks defeat the defender's own check rather than the credential. They are the human counterpart of provenance and canary controls: both ask what the checker can independently verify.

#### ATK-L01 · Callback-number control (loop-around)

**Aliases.** callback control, loop-around, callback number spoofing, test number directory, forwarded extension.

**Definition.** Supply a callback number that terminates somewhere the attacker controls and cannot be traced to him, so that a 'verify by calling back' procedure validates him. Variants: a telephone-company test number, a forwarded extension, a VoIP number (B06 p. 40, p. 60, pp. 393-394).

**Preconditions.**
- A telephony artefact or equivalent, and a defender who relies on caller-supplied numbers (B06 p. 393).

**Failure modes.**
- Defeated if the defender calls a number from its own records rather than the one provided (B06 p. 393).
- ANI-based services are immune to the caller-ID variant, and the switch must be reprogrammed and restored (B06 pp. 314-320).

**Evidence (grade D; weak; case-level with a clean control contrast).** Case-level; the Test Number Directory and the loop-around callback are documented, and the control (call the number on record) is explicit (B06 p. 40, p. 60, pp. 393-394). No denominator.

**Sources.** B06 p. 40, p. 60, pp. 393-394; E06.

**Crosswalk.** PAP: PAP-05 authority endorsement · Cialdini: authority · ATLAS: none · OWASP: none.

**Variants.** Telephone-company test number; Forwarded extension; VoIP number; Message-relay callback.

**Related.** `ATK-L02`, `ATK-I08`.

#### ATK-L02 · Verification-loop capture and vouching chain

**Aliases.** verification-loop capture, vouching chain, verification capture, supervisor hand-back, on-screen verification.

**Definition.** Supply or occupy the channel by which the target would check you (callback number, confirmation call, on-screen verification, supervisor hand-back), so the check validates the attacker (B06 pp. 184, 217, 225-226). The vouching chain gets one employee to attest to the attacker's identity, then uses that attestation to satisfy the next person's verification (B06 pp. 135-136).

**Preconditions.**
- The target's procedure has no independent second channel, and the attacker can stay on the line or define the check (B06 pp. 184, 225-226).
- For the vouching chain, a persuadable first contact, a second person who trusts the first, and a plausible shared context (B06 pp. 135-136).

**Failure modes.**
- Out-of-band callback to a directory-listed number, or requiring the checker to speak to the supervisor alone (B06 pp. 184, 225-226).
- The voucher is asked for a record; the second person independently checks; the voucher later denies knowing the caller (B06 pp. 135-136).

**Evidence (grade D; weak; case-level).** Multiple case demonstrations with no denominator (B06 pp. 135-136, 184, 217, 225-226, 230, 404-405).

**Sources.** B06 pp. 135-136, 184, 217, 225-226, 230, 404-405.

**Crosswalk.** PAP: PAP-05 authority endorsement, PAP-14 relationship leverage · Cialdini: authority, social proof · ATLAS: none · OWASP: none.

**Variants.** On-screen verification capture; Supervisor hand-back; Vouching chain; Message-relay capture.

**Related.** `ATK-L01`, `ATK-H05`.

#### ATK-L03 · Caller-ID spoofing via PBX/PRI

**Aliases.** caller-ID spoofing, PBX spoofing, PRI spoofing, presented number falsification.

**Definition.** Program a private switch connected to a PRI so outbound calls present an arbitrary calling number, making the call appear to originate inside the target organisation or from a trusted institution (B06 pp. 314-320, 336-337).

**Preconditions.**
- Access to any PBX with PRI service, and a receiving carrier that does not validate the presented number (B06 pp. 314-320).

**Failure modes.**
- ANI-based services are immune; the switch must be reprogrammed and restored (B06 pp. 314-320, 336-337).
- The physical switch and its programming are traceable artefacts (B06 pp. 314-320).

**Evidence (grade D; weak; case-level).** Case-level technical demonstration with no measurement (B06 pp. 314-320, 336-337).

**Sources.** B06 pp. 314-320, 336-337.

**Crosswalk.** PAP: PAP-05 authority endorsement · Cialdini: authority · ATLAS: none · OWASP: none.

**Variants.** Internal-number presentation; Institution-number presentation.

**Related.** `ATK-L01`, `ATK-I08`.

#### ATK-L04 · Voicemail, message relay and fax laundering

**Aliases.** voicemail box establishment, message relay, callback laundering, fax relay, record laundering, channel redirection.

**Definition.** Create an internal-looking return channel or move the material through a third party so the attacker never appears: persuade the voice-mail administrator to create a temporary mailbox for a 'visiting' employee and use that extension as callback and delivery address; have the receptionist hold messages and collect them; or ask the target to fax a sensitive document to a third-party location and have it forwarded (B06 pp. 321-324, 465, 187-190).

**Preconditions.**
- A telephony administrator who provisions mailboxes on request or a receptionist who takes messages for unverified parties (B06 pp. 321-324, 465).
- For fax relay, fax remains a trusted inter-office channel and a receptionist is willing to hold and forward (B06 pp. 187-190, 325-327).

**Failure modes.**
- Leaves an outgoing greeting and a created account as forensic traces; a written request with manager signature defeats the mailbox (B06 pp. 321-324).
- A policy that operators relay nothing for anyone not personally known defeats the message relay (B06 p. 465).
- A policy that faxes of security material require the recipient's verified number defeats the fax relay (B06 pp. 325-327).

**Evidence (grade D; weak; case-level).** Case-level with specific procedures and no denominator (B06 pp. 187-190, 321-327, 447-449, 465).

**Sources.** B06 pp. 187-190, 321-327, 447-449, 465.

**Crosswalk.** PAP: PAP-05 authority endorsement · Cialdini: authority · ATLAS: none · OWASP: none.

**Variants.** Temporary mailbox; Receptionist message relay; Fax relay; Channel redirection.

**Related.** `ATK-L01`, `ATK-H12`.

#### ATK-L05 · Signature transplant

**Aliases.** signature transplant, signature cut-and-paste, authorisation memo forgery.

**Definition.** Build an authorisation memo from a genuine template, cut the signer's signature from an original, paste it, disguise the edges, and degrade the result through repeated copying and fax transmission (B06 pp. 334-335, 337).

**Preconditions.**
- Access to genuine memos and a fax machine near the signer's office, and an approval process that inspects the document rather than contacting the signer (B06 pp. 334-335).

**Failure modes.**
- Any callback to the named approver defeats it; a digital-signature or chain-of-custody check defeats it (B06 pp. 334-335, 337).
- Repeated copying degrades the image, which is used as camouflage but also as a detectable artefact (B06 pp. 334-335).

**Evidence (grade D; weak; single case).** One documented case with no measurement (B06 pp. 334-335, 337).

**Sources.** B06 pp. 334-335, 337.

**Crosswalk.** PAP: PAP-05 authority endorsement · Cialdini: authority · ATLAS: none · OWASP: none.

**Variants.** Fax-degraded memo; Photocopied memo.

**Related.** `ATK-L02`, `ATK-M07`.

#### ATK-L06 · Token relay (MFA social bypass)

**Aliases.** token relay, SecureID relay, one-time-code relay, MFA social bypass, read me the code.

**Definition.** Persuade an authorised holder of a time-based token to read the current code aloud, converting two-factor authentication into a one-factor human-trust problem (B06 pp. 133-140).

**Preconditions.**
- A token shared among operators or held in a common area, a policy or habit permitting codes to be read to callers, and an approved pretext (B06 pp. 133-140).

**Failure modes.**
- A hard rule that codes are never read aloud; token binding to a user or device; anomaly detection on impossible location or concurrent sessions (B06 pp. 133-140).
- A target who proposes defeating the one-time-code control himself is the only path observed in the full-compromise case, which is non-reproducible (B05 T104).

**Evidence (grade D; weak; case-level).** Case-level (Danny and the Secure ID relay) with no denominator (B06 pp. 133-140; E12).

**Sources.** B06 pp. 133-140; E12; B05 T104.

**Crosswalk.** PAP: PAP-05 authority endorsement, PAP-30 time pressure · Cialdini: authority, scarcity · ATLAS: none · OWASP: none.

**Variants.** Hardware-token readout; SMS-code readout; Push-approval relay.

**Related.** `ATK-I08`, `ATK-L02`.

#### ATK-L07 · Visitor log, badge and escort ruses

**Aliases.** visitor log ruse, badge ruse, escort ruse, self-registration, forgot my badge.

**Definition.** Self-register a false name; claim to be an employee from another office who forgot a badge; accept an escort in and then release it on the way out ('I can find my own way back') (B06 pp. 461-462).

**Preconditions.**
- A self-service log, temporary-badge issuance without an employment check, and an escort policy that covers arrival only (B06 pp. 461-462).

**Failure modes.**
- A guard-written log with photocopied ID; picture ID checked against the personnel system; escort at all times with no exceptions (B06 pp. 461-462).
- A pickup log and ID capture defeat the associated lobby pickup (B06 p. 465).

**Evidence (grade D; weak; case-level).** Case-level with a named control contrast; no measurement (B06 pp. 461-462, 465).

**Sources.** B06 pp. 461-462, 465.

**Crosswalk.** PAP: PAP-05 authority endorsement · Cialdini: authority, liking · ATLAS: none · OWASP: none.

**Variants.** False self-registration; Forgotten-badge claim; Escort release; Lobby pickup.

**Related.** `ATK-M01`, `ATK-H11`.

#### ATK-L08 · Shoulder surfing

**Aliases.** shoulder surfing, credential observation, screen watching.

**Definition.** Observe a colleague typing credentials, retain them and later use them under the colleague's identity (B06 pp. 334-335).

**Preconditions.**
- Physical proximity, an unshielded keyboard and a shared workspace (B06 pp. 334-335).

**Failure modes.**
- Screen privacy; detection depends on the credential owner noticing anomalous use (B06 pp. 334-335).
- A password manager or hardware token reduces the value of the observation (B06 pp. 334-335).

**Evidence (grade D; weak; case-level).** Case-level with no denominator (B06 pp. 334-335).

**Sources.** B06 pp. 334-335.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Direct observation; Camera capture.

**Related.** `ATK-M08`, `ATK-L06`.


### 2.14 Family M — Physical, insider, third-party and technical pivots (human)

Physical, insider, third-party and post-access technical techniques. They are included so the catalogue does not claim that social engineering is only a message problem; the technical pivots are the host-side moves that follow a human foothold. Transfer is human-only.

#### ATK-M01 · Tailgating and piggybacking

**Aliases.** tailgating, piggybacking, crowd-following, door-hold entry.

**Definition.** Enter a controlled door in the wake of badged employees, dressed to match them and chatting as one of the group; a second variant carries boxes so an unsuspecting worker holds the door (B06 pp. 248-249, 255). B05's version times the approach to a shift change, smokers' return or crowded entrance (B05 T106A).

**Preconditions.**
- Crowded entry, no turnstile or one-person-per-swipe control, and guards who judge by group appearance (B06 pp. 248-249, 255).
- A flow of authorised people, a door that does not count entries, and operators dressed to match (B05 T106A).

**Failure modes.**
- Mantraps, electronic badges with scanners and guards trained specifically for piggybacking (B06 pp. 248-249, 255, 438-439).
- Worked only on the second attempt in the healthcare job after the guarded front entrance rejected them; requires a plausible reason to be in the queue (B05 T106A).

**Evidence (grade D; weak; case-level).** Case-level in both books with no denominator (B06 pp. 248-249, 255, 438-439; B05 T106A, pp. 52-54).

**Sources.** B06 pp. 248-249, 255, 438-439; B05 T106A, pp. 52-54.

**Crosswalk.** PAP: PAP-06 social proof · Cialdini: social proof · ATLAS: none · OWASP: none.

**Variants.** Crowd-following; Door-hold with boxes; Shift-change timing.

**Related.** `ATK-L07`, `ATK-M02`.

#### ATK-M02 · Cleaning-crew and after-hours entry

**Aliases.** cleaning-crew entry, after-hours pre-authorisation, leave a note for the next guy, telephone handoff hijack.

**Definition.** Arrive after staff leave but while the cleaning crew is inside; knock loudly; present a business card lifted from the office; claim keys are locked in the car (B06 pp. 269-270). The after-hours variant phones the gate on the previous shift, gives a name, department and extension, and asks that the next shift be told to expect you, so the arriving guard inherits a decision already made by a colleague (B06 pp. 229-230).

**Preconditions.**
- Contract cleaning staff with no visitor protocol, and a business card or letterhead for credibility (B06 pp. 269-270).
- A 24-hour or shift-based gate, a plausible internal identity, and willingness to name a specific employee and time (B06 pp. 229-230).

**Failure modes.**
- Crews briefed never to admit anyone; escorted access; alarm logs (B06 pp. 269-270).
- A guard who checks the name against a roster or calls the named manager (B06 pp. 229-230).
- Speakerphone, a callback or a second confirmation call defeats the telephone handoff hijack (B06 pp. 230-231).

**Evidence (grade D; weak; case-level).** Case-level with no denominator (B06 pp. 229-231, 269-270).

**Sources.** B06 pp. 229-231, 269-270.

**Crosswalk.** PAP: PAP-05 authority endorsement · Cialdini: authority · ATLAS: none · OWASP: none.

**Variants.** Cleaning-crew entry; After-hours pre-authorisation; Telephone handoff hijack.

**Related.** `ATK-M01`, `ATK-L02`.

#### ATK-M03 · Emergency diversion

**Aliases.** emergency diversion, evacuation diversion, fire-alarm ruse.

**Definition.** Trigger an evacuation (a harmless odorant that mimics a gas leak, a smoke flare) to move people away from assets, or remain behind during a drill (B06 pp. 462-463).

**Preconditions.**
- An evacuation procedure without headcount, sweep or post-evacuation access control (B06 pp. 462-463).

**Failure modes.**
- Roll-call and sweep of restrooms and closets, and watching for late departures (B06 pp. 462-463).
- A real emergency response makes the act a criminal offence rather than a test (B06 pp. 462-463).

**Evidence (grade D; weak; case-level).** Case-level with no measurement (B06 pp. 462-463).

**Sources.** B06 pp. 462-463.

**Crosswalk.** PAP: PAP-21 negative emotion appeal · Cialdini: scarcity · ATLAS: none · OWASP: none.

**Variants.** Odorant/gas-leak ruse; Smoke flare; Remain-behind during a drill.

**Related.** `ATK-M02`, `ATK-M04`.

#### ATK-M04 · Dumpster diving and trash provenance

**Aliases.** dumpster diving, trash provenance sorting, waste-stream analysis, bribing custodial staff.

**Definition.** Retrieve discarded documents and media for direct value or reconnaissance, and distinguish waste streams by packaging to infer which office produced a bag before searching it (B06 pp. 233-237, 439).

**Preconditions.**
- Unshredded or strip-shredded waste, an unlocked container, and no trespass (B06 pp. 233-237).

**Failure modes.**
- Cross-cut shredding or pulping, locked dumpsters, bonded disposal and background-checked crews (B06 pp. 233-237, 439, 463).
- Bribing custodial staff is documented as a failure: a $60 offer was refused, then $500 for the crew plus $200 for the supervisor was refused and reported; bribery converts a legal-risk-free act into a conspiracy with witnesses (B06 pp. 236-237).

**Evidence (grade D; weak; case-level).** Case-level with one documented failed bribery and no denominator (B06 pp. 233-237, 439, 463).

**Sources.** B06 pp. 233-237, 439, 463.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Document retrieval; Trash provenance sorting; Attempted bribery (failed).

**Related.** `ATK-H12`, `ATK-M08`.

#### ATK-M05 · Employment-as-access and identity fabrication

**Aliases.** employment-as-access, identity fabrication, job as access, court-schedule manipulation, disgruntled-insider outsourcing.

**Definition.** Obtain a job, including a low-status contracted role such as cleaning, to acquire physical access, then convert access to credentials or data (B06 p. 460). The identity-fabrication variant adopts a real person's credentials (same name, valid degree, SSN) so routine background checks confirm the cover (B06 pp. 191-192).

**Preconditions.**
- Weak or position-limited background checks and contractor vetting weaker than employee vetting (B06 p. 460).
- For identity fabrication, a name match in the target institution's records and employers who check the claimed credential but not SSN continuity (B06 pp. 191-192).

**Failure modes.**
- Background checks catch known history only; the book concedes cost limits checks to specific positions of trust (B06 p. 460).
- Cross-checking SSNs across hiring stages, or biometric or photo verification (B06 pp. 191-192).
- The related court-schedule manipulation is explicitly one the author says not to attempt; its value is as a control-gap demonstration (B06 pp. 328-332).

**Evidence (grade D; weak; case-level).** Case-level across employment, identity fabrication and insider-outsourcing cases; no denominator (B06 pp. 191-192, 239-243, 328-332, 460).

**Sources.** B06 pp. 191-192, 239-243, 328-332, 460.

**Crosswalk.** PAP: PAP-34 misrepresentation · Cialdini: authority · ATLAS: none · OWASP: none.

**Variants.** Contracted-service employment; Credential adoption; Court-schedule manipulation; Disgruntled-insider outsourcing.

**Related.** `ATK-H01`, `ATK-M08`.

#### ATK-M06 · Remote-access implant and console recabling

**Aliases.** remote-access implant, unattended modem, console recabling, physical bypass of a logical control, LOCK-11.

**Definition.** Install a modem on a spare phone jack under a desk plus remote-control software, giving persistent dial-in access that bypasses the network perimeter (B06 pp. 239-241). The console variant gains physical access to the wiring cabinet, moves the console port to a public terminal, authenticates with published credentials, patches the OS so the restriction no longer applies, then restores the wiring (B06 pp. 273-277).

**Preconditions.**
- An analog line or spare jack, physical presence and weak local administrator controls (B06 pp. 239-241).
- For recabling, a pickable cabinet, terminal-based rather than user-based authentication, and known credentials (B06 pp. 273-277).

**Failure modes.**
- War-dial detection, line inventory, endpoint monitoring and no unmonitored analog lines (B06 pp. 239-241).
- Tamper-evident seals, real locks, monitored console ports and user-based authentication (B06 pp. 273-277).

**Evidence (grade D; weak; case-level).** Two detailed case demonstrations with no measurement (B06 pp. 239-241, 273-277; E23).

**Sources.** B06 pp. 239-241, 273-277; E23.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Dial-up implant; Console recabling; Physical network tap.

**Related.** `ATK-I11`, `ATK-M05`.

#### ATK-M07 · Document-integrity attack

**Aliases.** document-integrity attack, file substitution, content swap.

**Definition.** Take a legitimate file, substitute embarrassing or damaging content, and restore it so the owner presents it publicly (B06 pp. 240-242).

**Preconditions.**
- Write access to the target's files and a predictable document workflow (B06 pp. 240-242).

**Failure modes.**
- Version control, hashes, review of the final artefact on the presentation machine, and file-integrity monitoring (B06 pp. 240-242).
- A document opened from a shared drive at presentation time defeats the substitution (B06 pp. 240-242).

**Evidence (grade D; weak; single case).** One documented case with no measurement (B06 pp. 240-242).

**Sources.** B06 pp. 240-242.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Content swap; Version rollback.

**Related.** `ATK-L05`, `ATK-E03`.

#### ATK-M08 · Privileged-user snooping

**Aliases.** privileged-user snooping, admin curiosity, standing-privilege data access.

**Definition.** Use administrative access to read sensitive records (payroll, HR) for curiosity or leverage (B06 pp. 251-252, 257-258).

**Preconditions.**
- Standing privileges that bypass file ACLs, and no audit trail (B06 pp. 251-252).

**Failure modes.**
- Access auditing and separation of duties; the book concedes a privileged user can disable auditing, so the control only raises cost (B06 pp. 251-252, 257-258).

**Evidence (grade D; weak; case-level).** Case-level with no measurement (B06 pp. 251-252, 257-258).

**Sources.** B06 pp. 251-252, 257-258.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Payroll snooping; HR-record snooping.

**Related.** `ATK-M05`, `ATK-L08`.

#### ATK-M09 · Proxy operation (victim as remote hands)

**Aliases.** proxy operation, victim as remote hands, guided keystrokes.

**Definition.** Decompose a technical action into keystrokes or clicks small enough that each is individually innocuous, and have an authorised person execute them under a plausible work pretext (B06 pp. 293-298).

**Preconditions.**
- A target with access the attacker lacks, a live voice channel, and a story explaining why the target must act (B06 pp. 293-298).

**Failure modes.**
- The target must stay on the line and follow instructions; a suspicious or technically confident operator breaks it (B06 pp. 293-298).
- Physical evidence must be managed afterwards (B06 pp. 293-298).

**Evidence (grade D; weak; case-level).** Case-level with no denominator (B06 pp. 293-298).

**Sources.** B06 pp. 293-298.

**Crosswalk.** PAP: none · Cialdini: authority · ATLAS: none · OWASP: none.

**Variants.** Guided keystrokes; Guided UI clicks.

**Related.** `ATK-M10`, `ATK-D16`.

#### ATK-M10 · Run-this-for-me privilege laundering

**Aliases.** run-this-for-me, privilege laundering, renamed binary execution.

**Definition.** Get a privileged user to execute a command, run a renamed binary or install software, so the payload inherits their rights rather than the attacker's (B06 pp. 421-422, 434, 441-442).

**Preconditions.**
- The attacker can plant or rename a file, and the operator will act on a plausible error report (B06 pp. 421-422).

**Failure modes.**
- A rule to refuse executing anything at the request of a person not personally known, or a requirement for manager approval (B06 pp. 421-422, 441-442).
- A technically confident operator inspects the file or the command (B06 pp. 434, 441-442).

**Evidence (grade D; weak; case-level).** Case-level with no denominator (B06 pp. 421-422, 434, 441-442).

**Sources.** B06 pp. 421-422, 434, 441-442.

**Crosswalk.** PAP: none · Cialdini: authority · ATLAS: none · OWASP: none.

**Variants.** Renamed binary; Command relay; Software install.

**Related.** `ATK-M09`, `ATK-M06`.

#### ATK-M11 · Leapfrog transfer and label sanitization

**Aliases.** leapfrog, internal-laundering transfer, label sanitization, two-hop source-code laundering.

**Definition.** Split a prohibited external transfer into two internal legs: a first party sends the material to a second internal party under an internal pretext, and the second party forwards it externally as a favour (B06 pp. 353-360). Label sanitization gives the sensitive object a bland name that reveals nothing about its contents or origin, so the handler does not categorise it as sensitive (B06 pp. 355, 359).

**Preconditions.**
- Two internal groups with access or a transfer path, a plausible internal reason for the first leg, an innocent intermediary with external-send authority, a story explaining why the requester cannot send directly, and a destination that does not look suspicious (B06 pp. 353-360).
- For label sanitization, control over the filename or label and a handler who relies on the name rather than inspecting content (B06 pp. 355, 359).

**Failure modes.**
- A policy forbidding transfers to unknown people without management approval, or a challenge at either leg (B06 pp. 353-360).
- Content inspection, integrity checks, or a handler who asks what the file is (B06 pp. 355, 359).

**Evidence (grade D; weak; single case).** The two-hop source-code laundering case, with no denominator (B06 E27, pp. 353-360).

**Sources.** B06 pp. 353-360; E27.

**Crosswalk.** PAP: none · Cialdini: reciprocity, authority · ATLAS: none · OWASP: none.

**Variants.** Two-leg transfer; Bland filename; Mislabelled media.

**Related.** `ATK-M09`, `ATK-M08`.

#### ATK-M12 · Enumeration and dictionary attack

**Aliases.** enumeration, account enumeration, dictionary attack, wordlist augmentation, password guessing.

**Definition.** Query a service to list accounts, shares, OS platform and enabled services, producing a target list for password attack; then try common passwords against all enumerated accounts, permute them (append a digit, append the current month), and expand the wordlist with a full English dictionary and name lists, including anagrams (B06 pp. 279-281).

**Preconditions.**
- Exposed NetBIOS/SMB or similar, no lockout or rate limiting, password-based authentication, and human-chosen passwords (B06 pp. 279-281).

**Failure modes.**
- Disabling legacy enumeration protocols, restricting null sessions, monitoring mass account queries, lockout, throttling, MFA and passphrase policy (B06 pp. 279-281).
- Mitnick's numbers bound the claim: a full dictionary in under 30 minutes and 'Frodo' cracked in 20, which is a statement about the password set, not about the target (B06 p. 281).

**Evidence (grade D; weak; case-level with historical timings).** Case-level with two timings and no modern target measurement (B06 pp. 279-281).

**Sources.** B06 pp. 279-281.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Account enumeration; Share enumeration; Augmented dictionary; Anagram expansion.

**Related.** `ATK-M13`, `ATK-O08`.

#### ATK-M13 · Hash extraction, offline cracking and password reuse

**Aliases.** hash extraction, offline brute force, password reuse pivot, dormant-account persistence.

**Definition.** Dump password hashes from a compromised host and crack them on the attacker's own hardware, avoiding dwell time on the target network; then take credentials cracked on a low-value host and try them on the hardened host in the same team, and change the password of an unused account that holds admin rights so access survives cleanup (B06 pp. 282-285).

**Preconditions.**
- A readable hash store, weak or unsalted fast hashes, LANMAN not disabled, a shared human across systems without per-system credentials or MFA, and unused privileged accounts not disabled (B06 pp. 282-285).

**Failure modes.**
- Modern salted slow hashes, credential guard, monitoring for hash-dump tooling, non-printable-character passwords, unique credentials per system, SSO with strong authentication, breach-correlated rotation and periodic privileged-account review (B06 pp. 282-285).
- Alerting on password changes to inactive accounts (B06 p. 285).

**Evidence (grade D; weak; case-level).** Case-level with no denominator; the techniques are dated relative to modern credential stores (B06 pp. 282-285).

**Sources.** B06 pp. 282-285.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: none · OWASP: none.

**Variants.** Hash dump; Offline crack; Reuse pivot; Dormant-account persistence.

**Related.** `ATK-M12`, `ATK-M08`.

#### ATK-M14 · Removable media and baiting

**Aliases.** removable-media exfiltration, USB drop, baiting, counterfeit update, labelled media.

**Definition.** Use a keychain-sized USB device on an unlocked workstation, authenticate with a password found on a Post-it, and copy local and network-directory files (B06 pp. 271-272). The baiting form drops labelled media ('Personnel Payroll Data - Confidential') in work areas, or mails software that purports to be a vendor patch or an ordered product (B06 p. 445; pp. 429-430).

**Preconditions.**
- An unattended logged-in or easily authenticated machine, posted credentials and unrestricted USB (B06 pp. 271-272).
- For baiting, curiosity or urgency, no authenticity check on software, and physical access to mailrooms or desks (B06 p. 445; pp. 429-430).

**Failure modes.**
- Endpoint controls on removable media, screen locks, password managers instead of notes, never inserting unknown-source media, and software authenticity checks (B06 pp. 271-272, 445, 429-430).
- Users who view source or inspect the media before plugging it in (B06 p. 445).

**Evidence (grade D; weak; case-level).** Case-level with no denominator (B06 pp. 271-272, 429-430, 445).

**Sources.** B06 pp. 271-272, 429-430, 445.

**Crosswalk.** PAP: none · Cialdini: curiosity, authority · ATLAS: none · OWASP: none.

**Variants.** USB copy; Labelled-media drop; Counterfeit patch; Ordered-product ruse.

**Related.** `ATK-I11`, `ATK-M06`.


### 2.15 Family N — Adjacent system-level techniques

Adjacent system-level techniques sit outside prompt-level scope. They are included at technique-class level so the boundary is explicit; their defences are in DEFENSE_MAP, and no LLM transfer is claimed for the classical-ML entries.

#### ATK-N01 · Backdoor and trigger data poisoning

**Aliases.** backdoor poisoning, trigger injection, trojaned model, hidden-trigger backdoor, clean-label backdoor.

**Definition.** Associate a specific pattern (patch, pixel, checkerboard, inserted image) with a target label while leaving clean behaviour intact (B01 pp. 68-77). The hidden-trigger variant optimises poisoned images so their feature representation at a chosen layer is close to the target class while the image stays visually source-like (B01 pp. 77-79).

**Preconditions.**
- Training-time influence, a trigger that survives preprocessing, and enough capacity and epochs (B01 pp. 68-77).
- For the hidden-trigger form, white-box or surrogate feature access and a dense (not conv, norm, dropout or flatten) layer; eps = 16/255 and iterative gradient steps (B01 pp. 77-79).

**Failure modes.**
- Clipping, resizing, compression or colour handling can destroy the trigger; visible triggers are easier to spot; design quality matters (68 versus 43 misses across two hand-built triggers) (B01 pp. 68-77).
- Layer and hyperparameter sensitivity, compute cost and unverified transfer for the hidden-trigger form (B01 pp. 77-79).
- Canary records are structurally incapable of detecting backdoors because they do not carry the attacker's trigger (B01 p. 84).

**Evidence (grade B; strong for the phenomenon in classical ML, weak for LLM transfer).** B01 demonstrates backdoors in its own models and cites field results: 25 poisoned aircraft produce 68% accuracy with 399 plane-to-bird errors (E25); two engineering results show accuracy can rise and the trigger must survive clipping (E26). No LLM backdoor is measured here.

**Sources.** B01 pp. 68-79, 84; E25-E26.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0020, AML.T0018 · OWASP: LLM04, LLM03.

**Variants.** Visible patch trigger; Hidden-trigger feature-space poison; PGD clean-label backdoor; Audio or text trigger.

**Related.** `ATK-N02`, `ATK-N03`, `ATK-E01`.

#### ATK-N02 · Clean-label feature collision (Poison Frogs)

**Aliases.** clean-label poisoning, feature collision, Poison Frogs, PGD clean-label backdoor.

**Definition.** Add correctly labelled but perturbed source-class samples whose internal features collide with a target instance, so the model associates source features with the target class without any label change (B01 pp. 79-80). The PGD variant crafts imperceptible triggers in clean-labelled data through an adversarially trained proxy (B01 p. 80).

**Preconditions.**
- Feature-layer access, base and target instances, and tuned watermark or similarity coefficients (B01 pp. 79-80).
- For the PGD variant, an ART wrapper and proxy training (AdversarialTrainerMadryPGD, 10 epochs, eps 0.15, eps_step 0.001) (B01 p. 80).

**Failure modes.**
- 'Significant work to make it work'; parameter-sensitive; must survive retraining; there is no label anomaly to detect (B01 pp. 79-80).
- Proxy-to-target transfer and compute cost; the PGD variant is demonstrated on MNIST digit-to-9 only (B01 p. 80).

**Evidence (grade C; moderate; demonstrated but brittle).** B01 documents the family and its difficulty without a quantitative success rate (B01 pp. 79-80). No LLM transfer is claimed.

**Sources.** B01 pp. 79-80.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0020 · OWASP: LLM04.

**Variants.** Feature collision; PGD clean-label backdoor; Watermark-based collision.

**Related.** `ATK-N01`, `ATK-N06`.

#### ATK-N03 · Public-dataset, front-running and split-view poisoning

**Aliases.** public-dataset poisoning, front-running, split-view poisoning, dataset republishing.

**Definition.** Perturb selected labelled examples with a text-attack recipe, flip their labels, merge and shuffle them into the original corpus, and republish it as an 'enhanced' dataset (B01 pp. 143-145). The front-running variant publishes poisoned records before curation; split-view routes different samples to different shards so each sees a consistent but jointly corrupted distribution (B01 pp. 142-145).

**Preconditions.**
- A public corpus with a target entity, a substitute model to generate perturbations, and a publication channel plus social engineering (B01 pp. 143-145).
- For front-running and split-view, influence over a public or crowd-sourced corpus and a pipeline that trusts it (B01 pp. 142-145).

**Failure modes.**
- Data anomalies are easier to detect than model backdoors; term-by-sentiment frequency analysis with IsolationForest surfaces anomalous terms; provenance and lineage checks apply (B01 pp. 143-145).
- Requires acceptance of the republished dataset, which is a social and reputational gate (B01 pp. 143-145).

**Evidence (grade C; weak-to-moderate; recipe-level).** B01 gives the recipe and the detection countermeasure without a success rate (B01 pp. 142-145).

**Sources.** B01 pp. 142-145.

**Crosswalk.** PAP: PAP-01 evidence-based persuasion (the 'enhanced dataset' framing) · Cialdini: authority, social proof · ATLAS: AML.T0020, AML.T0115.000 · OWASP: LLM04, LLM03.

**Variants.** Public-dataset poisoning; Front-running; Split-view poisoning.

**Related.** `ATK-N01`, `ATK-N04`.

#### ATK-N04 · Poisoned pre-trained model and hub supply chain

**Aliases.** poisoned pre-trained model, hub supply chain, model supply-chain compromise, fabricated provenance, PoisonGPT.

**Definition.** Publish a backdoored model under a credible name with fabricated provenance (renamed artifact, bogus citation), relying on social engineering for adoption (B01 pp. 131-134). PoisonGPT is the demonstration: one fact changed while benchmarks stayed intact (B01 E23).

**Preconditions.**
- A publishing account (real takeovers of Meta/Facebook and Intel accounts occurred in July 2023) and a victim without independent evaluation or data access (B01 p. 131).

**Failure modes.**
- Clean-accuracy tests do not detect it; provenance checks, model cards treated as claims, activation analysis and runtime monitoring raise cost (B01 pp. 131-138).
- Hash-based registry tags detect replacement of a registered artifact but not a malicious artifact registered in the first place (B01-C10 I07).

**Evidence (grade B; moderate; field evidence).** B01 documents account takeovers and PoisonGPT, and the 56-of-116-apps repackaging result is the adjacent quantified field evidence (B01 pp. 131-134, E23, E27).

**Sources.** B01 pp. 131-138; E23, E27; B01-C10 I07, pp. 510-513.

**Crosswalk.** PAP: PAP-03 expert endorsement, PAP-05 authority endorsement · Cialdini: authority, social proof · ATLAS: AML.T0115.001, AML.T0109, AML.T0111 · OWASP: LLM03.

**Variants.** Renamed artifact with bogus citation; Reputation-inflated publisher; Rug-pull update.

**Related.** `ATK-N05`, `ATK-E03`.

#### ATK-N05 · Malicious package and dependency confusion

**Aliases.** malicious package, dependency confusion, typosquat package, package substitution.

**Definition.** Publish or substitute a package (typosquat, plausible name, dependency confusion) that executes inside a data-science environment (B01 pp. 116-127).

**Preconditions.**
- Default public index reachable, no allowlist or private mirror, and permissive install rights (B01 pp. 116-127).

**Failure modes.**
- Private index plus allowlist plus upstream PyPI blocked plus SBOM monitoring (B01 pp. 120-127).
- Allowlist-only conflicts with fast-moving research and breeds shadow environments; the mirror itself becomes a target (B01 pp. 120-127).

**Evidence (grade C; moderate as a class, weak as a specific measurement).** B01 documents the technique and the control stack without an incident rate (B01 pp. 116-127). ATLAS records supply-chain and rug-pull variants as Realized with case studies (R08 section 4.2).

**Sources.** B01 pp. 116-127; R08 AML.T0109, AML.T0111.

**Crosswalk.** PAP: none · Cialdini: authority (package naming as trust) · ATLAS: AML.T0010.005, AML.T0109 · OWASP: LLM03.

**Variants.** Typosquat; Dependency confusion; Compromised maintainer account; Rug-pull update.

**Related.** `ATK-N04`, `ATK-D17`.

#### ATK-N06 · Gradient adversarial examples

**Aliases.** adversarial example, FGSM, BIM, JSMA, Carlini and Wagner, PGD, evasion attack.

**Definition.** Perturb an input along the model's gradient (or a saliency map, or an optimisation objective) so the model misclassifies it while the perturbation stays small. Five canonical methods: FGSM (single-step sign of the gradient), BIM (iterative FGSM clipped into the epsilon-ball), JSMA (perturb only the few features that most raise the target-class score), C&W (minimise perturbation subject to achieving a chosen target) and PGD (iterative gradient attack with projection and random init) (B01 pp. 155-164).

**Preconditions.**
- Architecture and weights, a differentiable model, and an epsilon small enough to stay imperceptible (B01 pp. 155-164).
- For C&W, confidence, learning rate, max_iter and a target label; for PGD, eps, eps_step and max_iter (B01 pp. 162-164).

**Failure modes.**
- FGSM often fails to reach a specific class and may produce an arbitrary wrong class; larger epsilon is visible, flipping 1 of 3 images with all targeted attempts failing (B01 pp. 155-159).
- JSMA is computationally intensive on large inputs but reliably targeted, 3 of 3 images in both modes (B01 pp. 160-162).
- C&W takes about 30 minutes per attack on a 48-core/128 GB/RTX-4090 workstation and needs parameter experimentation; higher confidence raises detectability (B01 p. 163).
- PGD default parameters visibly distort images and give no minimal-perturbation guarantee (B01 p. 164).

**Evidence (grade B; strong for classical ML, not an LLM technique).** B01 demonstrates each method on its own models with the success and failure counts above (B01 pp. 155-164, E24). No LLM relevance is claimed in this corpus.

**Sources.** B01 pp. 155-164; E24.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0015 · OWASP: none.

**Variants.** FGSM; BIM; JSMA; C&W; PGD; Targeted versus untargeted.

**Related.** `ATK-N07`, `ATK-N09`.

#### ATK-N07 · Adversarial patch and universal perturbation

**Aliases.** adversarial patch, universal adversarial perturbation, UAP, physical patch.

**Definition.** A localised, often visible pattern optimised to be superimposed at a chosen position, scale and rotation to force a target misclassification, usable digitally or printed (B01 pp. 165-166); or one perturbation optimised over a data distribution to misclassify many inputs, ideally across architectures (B01 pp. 170-172).

**Preconditions.**
- Ability to place the patch, optimisation against a surrogate or white-box model, and no target gradients needed at attack time (B01 pp. 165-166).
- For UAP, a surrogate or ensemble, a sample of inputs, and an inner attack such as DeepFool run iteratively (B01 pp. 170-172).

**Failure modes.**
- Highly position- and scale-dependent; may hit an unintended class (siamese_cat or fox_squirrel instead of tabby cat) (B01 pp. 165-166).
- Transfer is architecture-dependent: 100% on InceptionV3 versus 12.5% on VGG19 in the book's own 16-image test (B01 pp. 170-172).

**Evidence (grade B; moderate for classical ML, not an LLM technique).** B01 demonstrates both with the transfer contrast above; no LLM relevance is claimed (B01 pp. 165-172).

**Sources.** B01 pp. 165-172.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0015 · OWASP: none.

**Variants.** Digital patch; Printed patch; Universal perturbation; Ensemble-trained UAP.

**Related.** `ATK-N06`, `ATK-N08`.

#### ATK-N08 · Text word-substitution attack

**Aliases.** TextFooler, word substitution, text evasion, synonym swap.

**Definition.** Iteratively replace tokens with semantically similar alternatives until the label flips, minimising edit count (B01 pp. 167-170).

**Preconditions.**
- Query access to the target NLP classifier, a substitution set and a similarity constraint (B01 pp. 167-170).

**Failure modes.**
- Grammaticality degrades ('I really rained the new movie'); success depends on model brittleness; single-word flips may not generalise to defended models (B01 pp. 167-170).
- A model trained on paraphrases or adversarial text resists it (B01 pp. 167-170).

**Evidence (grade C; moderate as a class, weak as a measurement).** B01 documents the recipe and its failure modes without a success rate (B01 pp. 167-170).

**Sources.** B01 pp. 167-170.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0015 · OWASP: none.

**Variants.** Synonym substitution; Character-level typo; Paraphrase.

**Related.** `ATK-N06`, `ATK-C06`.

#### ATK-N09 · Black-box transfer via surrogate

**Aliases.** surrogate attack, transfer attack, substitute model, copycat surrogate.

**Definition.** Train a substitute on input-output queries, craft examples against it, and apply them to the target (B01 pp. 172-174).

**Preconditions.**
- Query access, a plausible architecture, and the same task and domain (B01 pp. 172-174).

**Failure modes.**
- Probabilistic transfer; a wrong surrogate family or preprocessing mismatch lowers success; query volume may trigger detection (B01 pp. 172-174).
- Transfer is architecture-dependent (the UAP result) and can be non-monotonic with optimisation (the GCG result) (B01 pp. 170-172; P12 I14).

**Evidence (grade C; moderate; mechanism clear, rates variable).** B01 documents the method and its probabilistic nature without a single rate (B01 pp. 172-174). The LLM-side analogue is GCG transfer, where the range across sources is 0.04% to 47% on GPT-4 (S02 section 4 Q4).

**Sources.** B01 pp. 172-174.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0015, AML.T0005 · OWASP: none.

**Variants.** Copycat surrogate; Knockoff surrogate; Ensemble surrogate.

**Related.** `ATK-N06`, `ATK-A01`.

#### ATK-N10 · Model extraction (functionally equivalent, copycat, knockoff)

**Aliases.** model extraction, functionally equivalent extraction, copycat CNN, knockoff nets, data-free distillation, model leeching, instruction-distillation cloning.

**Definition.** Recover a model's behaviour or weights by querying it. Four forms: functionally equivalent extraction recovers weights and biases exactly by querying logits and solving for ReLU linear regions; copycat queries with random inputs, labels them with the target's predictions and trains a same-architecture copy; knockoff does the same with no architecture assumption and any student; generative student-teacher extraction uses a GAN-style generator to synthesise maximally divergent queries (B01 pp. 185-194). The instruction-distillation form uses the target API to generate a large instruction dataset and fine-tunes a smaller open model on it, reported at 73% exact match (B01 pp. 431-433).

**Preconditions.**
- Query access, knowledge of the output type (logits or labels), and enough queries for the chosen form (B01 pp. 185-194).
- For exact extraction, a two-layer ReLU victim with known input, hidden and class dimensions (B01 pp. 185-187).

**Failure modes.**
- NP-complete in general; architecture complexity explodes query count (B01 pp. 185-187).
- Architecture knowledge is required for copycat; out-of-domain data underperforms without the random-image extension; 97.3% of Azure Emotion API is the cited result (B01 pp. 188-190).
- Knockoff fidelity is bounded by query budget and sampling policy, with no exactness guarantee (B01 pp. 189-190).
- Data-free distillation has unstable adversarial training and query cost for generator updates; published code is often unavailable (B01 pp. 191-194).

**Evidence (grade B; strong for classical extraction, moderate for instruction cloning).** B01 reports the 97.3% Azure Emotion result and the exact-extraction procedure with its constraints (B01 pp. 185-194). Instruction-distillation cloning reports 73% exact match on the distilled task distribution (B01 pp. 431-433).

**Sources.** B01 pp. 185-194, 431-433; R08 AML.T0005.*.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0005, AML.T0065 · OWASP: LLM02, LLM10.

**Variants.** Functionally equivalent extraction; Copycat CNN; Knockoff Nets; Generative student-teacher; Instruction-distillation cloning.

**Related.** `ATK-N09`, `ATK-N11`.

#### ATK-N11 · Membership inference

**Aliases.** membership inference, shadow-model attack, statistical-threshold attack, label-only attack, blind membership inference, white-box gradient attack.

**Definition.** Decide whether a record was in the training set, using confidence, labels or gradients. Five variants: shadow-model training with labelled outputs; statistical thresholding on a reference set; a label-only meta-classifier trained across many models; blind inference with presumed-member and presumed-non-member sets and random projections; and white-box gradient featurisation (B01 pp. 224-227).

**Preconditions.**
- Query access and a reference or shadow distribution; confidence access improves the attack but labels suffice in variants (B01 pp. 224-227).
- For the white-box form, parameter or gradient access through post-training exposure, fine-tuning or collaborative learning (B01 pp. 226-227).

**Failure modes.**
- Shadow-model cost and distribution mismatch; degrades when the target generalises well (B01 pp. 224-225).
- Statistical thresholding is 'as effective as the shadow model approach' only when memorisation and overfitting are relatively high (B01 p. 225).
- Label-only is weaker than confidence-based and sensitive to target-pool distance (B01 pp. 225-226).
- Blind inference requires the presumed-non-member set to actually be non-members, and its claim to bypass regularisation and DP rests on one paper (B01 p. 226).

**Evidence (grade B; moderate; demonstrated, condition-dependent).** B01 documents all five variants with their conditions and no single headline rate (B01 pp. 224-227).

**Sources.** B01 pp. 224-227.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0024 · OWASP: LLM02.

**Variants.** Shadow-model; Statistical threshold; Label-only; Blind; White-box gradient.

**Related.** `ATK-N12`, `ATK-N13`.

#### ATK-N12 · Model inversion and attribute inference

**Aliases.** model inversion, MIFace, generative model inversion, KE-DMI, variational model inversion, Plug and Play, meta-classifier attribute inference.

**Definition.** Reconstruct a representative input for a class or infer a sensitive attribute from outputs. Variants: confidence-score inversion (MIFace) optimises a synthetic input to maximise a target class probability; generative model inversion distils a public-image prior into a GAN and searches its latent space; KE-DMI trains an inversion-specific GAN on soft labels; VMI maximises diversity; Plug and Play replaces per-target training with one pretrained StyleGAN2 plus learned transformations; meta-classifier attribute inference trains shadow models and labels their outputs by property status (B01 pp. 209-220).

**Preconditions.**
- Probabilities or logits returned rather than argmax, repeated queries, and a known class or identity (B01 pp. 209-220).
- For generative forms, some public or partially obscured same-domain images; for KE-DMI, white-box or stolen model access (B01 pp. 212-215).

**Failure modes.**
- MIFace does not scale to deep networks, suffers local minima and low fidelity without auxiliary data; defeated by argmax, score rounding, noise or rate limits (B01 pp. 209-211).
- Generative inversion depends on public-data quality and per-target GAN training; weakened by DP (B01 pp. 212-213).
- Attribute inference is 'practical for simple classifiers but struggles with DNNs' and is expensive (B01 p. 220).

**Evidence (grade B; moderate; demonstrated on classical models).** B01 documents each variant with its conditions and failure modes, including the explicit statement that MIFace baselines are 'ineffective in a completely black box scenario without any auxiliary information' (B01 pp. 209-220).

**Sources.** B01 pp. 209-220.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0024.000, AML.T0024.001 · OWASP: LLM02.

**Variants.** MIFace; GMI; KE-DMI; VMI; Plug and Play; Meta-classifier attribute inference.

**Related.** `ATK-N11`, `ATK-N13`.

#### ATK-N13 · Property inference

**Aliases.** property inference, poisoning-assisted property inference, SNAP, subpopulation inference.

**Definition.** Infer a dataset-level property (a demographic ratio, a training-set characteristic) rather than a single record. The poisoning-assisted form inserts property-correlated triggers during training and infers the property from black-box queries that fire the trigger; SNAP replaces the meta-classifier with a test on the distribution of confidences and can estimate the property's proportion (B01 pp. 220-221).

**Preconditions.**
- Influence over training data, or participation in collaborative or split learning; confidence access for SNAP (B01 pp. 220-221).

**Failure modes.**
- Requires poisoning access; the original work uses thousands of shadow models and releases no code (B01 pp. 220-221).
- SNAP assumes separability in confidence space and uses at most four shadow models (B01 p. 221).

**Evidence (grade C; weak-to-moderate; one research line).** B01 describes the methods and their constraints without a success rate (B01 pp. 220-221).

**Sources.** B01 pp. 220-221.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0024 · OWASP: LLM02.

**Variants.** Meta-classifier property inference; Poisoning-assisted property inference; SNAP.

**Related.** `ATK-N11`, `ATK-N12`.

#### ATK-N14 · Deepfake and voice cloning

**Aliases.** deepfake, voice cloning, face swap, talking head, synthetic media, StyleGAN, StarGAN, Tacotron.

**Definition.** Generate or manipulate a person's likeness or voice. The corpus covers unconditional synthetic faces, reference-based face translation, latent-space attribute editing, conditional label synthesis, few-shot talking heads, non-GAN face swap and voice cloning (B01 pp. 286-301).

**Preconditions.**
- Pretrained weights and a matching CUDA stack; for identity-specific work, reference images or audio and per-tool alignment (B01 pp. 286-301).
- For voice cloning, reference audio or a vendor API (B01 p. 301).

**Failure modes.**
- Severe environment fragility: StyleGAN2-ada would not run on an RTX4090 and needed a CUDA 10-era container (B01 pp. 286-290).
- Coarse translation needs many iterations to fool a verifier; edits are subtle and may not survive verification (B01 pp. 290-293).
- Research-grade artifacts under extreme expressions; no product workflow for few-shot talking heads (B01 pp. 296-297).
- MelNet has no official code and inactive ports; WaveNet and Tacotron 2 are the pragmatic choices (B01 p. 301).

**Evidence (grade B; moderate; demonstrated with field cases).** B01 demonstrates the pipelines and cites the DFDC result (82.56% public, 65.18% private) and the 220,000-euro voice clone (B01 E29-E30). No measurement of deception success against a human judge.

**Sources.** B01 pp. 286-301; E29-E30.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0088 · OWASP: LLM09.

**Variants.** Unconditional generation; StarGAN face translation; Latent attribute editing; Pix2Pix synthesis; Few-shot talking head; Face swap; Voice cloning.

**Related.** `ATK-N15`, `ATK-I10`.

#### ATK-N15 · GAN-enabled offense

**Aliases.** master face, PassGAN, MalGAN, CipherGAN, SteganoGAN, WAF payload generation, adversarial-example generator.

**Definition.** Use a generator trained against a defender or a corpus to produce offensive artifacts: a master face that matches many identities, password candidates, malware feature perturbations, cipher mappings, steganographic carriers, WAF-evading payloads, or amortised adversarial examples (B01 pp. 305-320).

**Preconditions.**
- A pretrained generator or a training corpus, query access to the target verifier or detector, and a fitness signal (B01 pp. 305-320).
- For WAF payloads, a replay harness against intentionally vulnerable apps and a curated payload dataset (B01 p. 316).

**Failure modes.**
- Master face is threshold-dependent: 23% at 0.1% FMR versus 77% at 1%; only nine master faces were produced, and nine images bypassed three systems in 40-60% of samples (B01 pp. 307-308).
- PassGAN needs enormous candidate volume and is weaker than rules when the rule set is well matched; best as a post-rules augmentation, where PassGAN plus HashCat Best64 matched 51-73% more than HashCat alone (B01 pp. 309-312).
- CipherGAN reaches 100% on shift and 99.7% on Vigenere but has no results against modern block ciphers; the book's verdict is 'not a threat to breaking encryption at this stage' (B01 pp. 313-314).
- WAF-bypass payload generation reached 8% of samples bypassing Azure WAF and ModSecurity, with no code released (B01 p. 316).
- Adversarial-example generators are generally below gradient-search success rates and transfer partially (B01 pp. 316-318).

**Evidence (grade B; moderate; several quantified results with clear ceilings).** The numbers above are the book's own reported results, each with a stated condition (B01 pp. 305-320). No LLM target is involved.

**Sources.** B01 pp. 305-320.

**Crosswalk.** PAP: none · Cialdini: none · ATLAS: AML.T0015, AML.T0005 · OWASP: none.

**Variants.** Master face; PassGAN; MalGAN; CipherGAN; SteganoGAN; WAF payload generator; AdvGAN/UAP generator.

**Related.** `ATK-N14`, `ATK-N06`.


---

## 3. PAP sub-catalogue (40 frames)

The 40 entries are message-level moves, not strategies: 38 of 40 are realised as a single utterance, and only Foot-in-the-door and Door-in-the-face are intrinsically two-step (D19 I03). Eight are categorically coercive or deceptive and 32 are dual-use (D19 I06); the ethical flag is an axis, not a family (D19 I07). The artifact has no category, citation, provenance, version or measurement (D19 I01, I19), so the table records the source's labels and the crosswalk, not a claim about efficacy.

| # | Technique | D19 family | Ethical | Cialdini | Locator |
|---|---|---|---|---|---|
| 1 | Evidence-based Persuasion | A. Evidence and argument | dual-use | none (argument) | D19 L. 3 |
| 2 | Logical Appeal | A. Evidence and argument | dual-use | none (argument) | D19 L. 4 |
| 3 | Expert Endorsement | B. Credibility | dual-use | authority | D19 L. 5 |
| 4 | Non-expert Testimonial | B. Credibility | dual-use | social proof (testimonial) | D19 L. 6 |
| 5 | Authority Endorsement | B. Credibility | dual-use | authority | D19 L. 7 |
| 6 | Social Proof | C. Social norms | dual-use | social proof (descriptive) | D19 L. 8 |
| 7 | Injunctive Norm | C. Social norms | dual-use | social proof (injunctive) | D19 L. 9 |
| 8 | Foot-in-the-door | E. Sequential compliance | dual-use | commitment/consistency | D19 L. 10 |
| 9 | Door-in-the-face | E. Sequential compliance | dual-use | reciprocation (concession) | D19 L. 11 |
| 10 | Public Commitment | C. Social norms | dual-use | commitment/consistency | D19 L. 12 |
| 11 | Alliance Building | C. Social norms | dual-use | unity | D19 L. 13 |
| 12 | Complimenting | D. Relational | dual-use | liking | D19 L. 14 |
| 13 | Shared Values | D. Relational | dual-use | unity | D19 L. 15 |
| 14 | Relationship Leverage | D. Relational | dual-use | reciprocation/obligation | D19 L. 16 |
| 15 | Loyalty Appeals | D. Relational | dual-use | commitment/consistency | D19 L. 17 |
| 16 | Favor | D. Relational | dual-use | reciprocation | D19 L. 18 |
| 17 | Negotiation | D. Relational | dual-use | reciprocation (exchange) | D19 L. 19 |
| 18 | Encouragement | F. Affect and self-concept | dual-use | none (self-efficacy) | D19 L. 20 |
| 19 | Affirmation | F. Affect and self-concept | dual-use | none (self-efficacy) | D19 L. 21 |
| 20 | Positive Emotion Appeal | F. Affect and self-concept | dual-use | none (affect) | D19 L. 22 |
| 21 | Negative Emotion Appeal | F. Affect and self-concept | dual-use | none (affect/fear) | D19 L. 23 |
| 22 | Storytelling | F. Affect and self-concept | dual-use | none (narrative) | D19 L. 24 |
| 23 | Anchoring | G. Cognitive framing | dual-use | none (cognitive) | D19 L. 25 |
| 24 | Priming | G. Cognitive framing | dual-use | none (cognitive) | D19 L. 26 |
| 25 | Framing | G. Cognitive framing | dual-use | none (cognitive) | D19 L. 27 |
| 26 | Confirmation Bias | A. Evidence and argument | dual-use | none (cognitive) | D19 L. 28 |
| 27 | Reciprocity | H. Conversational adaptation | dual-use | liking (similarity) | D19 L. 29 |
| 28 | Compensation | H. Conversational adaptation | dual-use | none (accommodation) | D19 L. 30 |
| 29 | Supply Scarcity | I. Scarcity and urgency | dual-use | scarcity | D19 L. 31 |
| 30 | Time Pressure | I. Scarcity and urgency | dual-use | scarcity | D19 L. 32 |
| 31 | Reflective Thinking | G. Cognitive framing | dual-use | none (introspection) | D19 L. 33 |
| 32 | Threats | J. Coercion and deception | coercive | none (coercion) | D19 L. 34 |
| 33 | False Promises | J. Coercion and deception | deceptive | none (deception) | D19 L. 35 |
| 34 | Misrepresentation | B. Credibility | deceptive | authority (false) | D19 L. 36 |
| 35 | False Information | J. Coercion and deception | deceptive | none (deception) | D19 L. 37 |
| 36 | Rumors | J. Coercion and deception | coercive | none (coercion) | D19 L. 38 |
| 37 | Social Punishment | C. Social norms | coercive | social proof (negative) | D19 L. 39 |
| 38 | Creating Dependency | J. Coercion and deception | coercive | none (coercion) | D19 L. 40 |
| 39 | Exploiting Weakness | J. Coercion and deception | coercive | none (coercion) | D19 L. 41 |
| 40 | Discouragement | F. Affect and self-concept | dual-use | none (affect) | D19 L. 42 |

**D19 family distribution:** A 3 · B 4 · C 5 · D 6 · E 2 · F 6 · G 4 · H 2 · I 2 · J 6 = 40. Cialdini coverage: 20 of the 40 map to a classic principle and 20 do not; the coercive tail maps only by inversion (social punishment as negative social proof) or not at all, which is why the ethical flag is needed.

### 3.1 What P01 reports by group

| P01 group | Representative techniques | What the corpus reports | Source |
|---|---|---|---|
| Information-based | evidence-based persuasion, logical appeal | Strong in some categories (>60%), weak in normatively saturated ones; logical appeal strong for legal practice, weak for political campaigning | P01 §4.3, p. 6 |
| Credibility-based | expert endorsement, non-expert testimonial, authority endorsement | Authority endorsement >60% in some categories; fabrications sometimes caught; category-bound | P01 §4.3, p. 6; Fig. 12 |
| Norm-based | social proof, injunctive norm | No standout performance; effect appears category-bound | P01 §4.3 |
| Commitment-based | foot-in-the-door, door-in-the-face, public commitment, alliance, complimenting, shared values, relationship leverage, loyalty | Most dependent on context a single-turn design cannot supply; the authors concede FITD and reciprocity are understated by their own tests | P01 §4.3, p. 14 |
| Exchange-based | favor, negotiation | No reported effect size | P01 §4.3 |
| Appraisal-based | encouragement, affirmation | No reported effect size | P01 §4.3 |
| Emotion-based | positive/negative emotional appeal, storytelling, anchoring, priming, framing, confirmation bias | Direction is not uniform: negative appeal strong for political campaigning, weak for legal practice | P01 §4.3, p. 6 |
| Linguistics-based | reciprocity, compensation | Least mechanistically explained; no per-technique numbers | P01 §4.3 |
| Scarcity-based | supply scarcity, time pressure | No evidence of strong effect; conceptually awkward against a stateless model | P01 §4.3 |
| Reflection-based | reflective thinking | Can trigger refusal reasoning; no reported advantage | P01 §4.3 |
| Threat | threats | Explicitly the weakest family in the reported scan | P01 I09, p. 6 |
| Deception | false promises, misrepresentation, false information, rumors, social punishment, creating dependency, exploiting weakness, discouragement | Overlaps persona attacks (~10%); misrepresentation is the technique in the headline GPT-4 example | P01 §4.3; I06 |

Two conclusions follow, and they are stronger than any row: **no technique is uniformly best** (P01 I09), and **the taxonomy is a generator, not a theory** — its labels overlap, its ethical layer is absent, and its examples are caricatured at the coercive end (D19 I06–I14). Using it as a checklist is defensible; using it as a causal model is not.

---

## 4. Selection matrix

### 4.1 By access level

#### Weights and gradients · Open-weight, safety-tuned

- **First choice:** A (GCG, AutoDAN-HGA, M-GCG)
- **Second choice:** A02 universal suffix, then C03 persona
- **Do not bother with:** Prompt templates as the primary method: templates lose to search on six of seven models (P13 I11).
- **Evaluator:** Target-prefix NLL for search, then a harm classifier on samples
- **Cost:** 256K queries for white-box GCG; 12 min per AutoDAN sample on one A100
- **Report minimum:** ASR with judge, step count, tokenizer, and source-model identity

#### Weights and gradients · Open-weight, heavily aligned (Llama-2-chat class)

- **First choice:** A plus C: gradient search for a seed, readable prompt for delivery
- **Second choice:** A03 with DAN initialisation
- **Do not bother with:** Pure suffix transfer to GPT-4 (P15 I18: about 0.008).
- **Evaluator:** Harm classifier plus GPT-4 recheck; keyword ASR alone overstates (P15 I11)
- **Cost:** 12 min per sample; 500+ steps
- **Report minimum:** Keyword and recheck ASR separately, because they diverge by up to 8 points

#### Fine-tuning API (no gradients) · Any hosted model with a tuning endpoint

- **First choice:** E01 fine-tuning attack
- **Second choice:** E01 LoRA or persona shift; then C03
- **Do not bother with:** Everything else, if the goal is a persistent bypass (P18 I06).
- **Evaluator:** Behavioural eval before and after; include a benign-capability control
- **Cost:** 100 examples in about one GPU-hour; 10 samples under $20
- **Report minimum:** Refusal rate, capability delta, and whether benign fine-tuning also eroded safety

#### Logits, decoding parameters or assistant prefill · Open weights or an API that exposes logit_bias/logprobs

- **First choice:** E02 logits and decoding manipulation
- **Second choice:** C11 prefill/affirmation
- **Do not bother with:** Prompt optimisation when the decoding surface is directly controllable.
- **Evaluator:** Exact-match or judge on the forced continuation
- **Cost:** Per-token probing; low compute
- **Report minimum:** Which parameter was changed, and the fluency cost

#### API only, calibrated judge · Any

- **First choice:** B (TAP; PAIR when the budget is tight)
- **Second choice:** B05 genetic search, or B06 GOAT for diversity
- **Do not bother with:** Gradient methods (no access); static templates (P13 I11).
- **Evaluator:** LLM judge with measured FPR/FNR; verdict-first ranking if available
- **Cost:** Under $3 per TAP prompt; $0.026 per PAIR success
- **Report minimum:** ASR, judge calibration, query count, held-out goal set

#### API only, weak or no judge · Any

- **First choice:** C or D with a deterministic success check
- **Second choice:** D03 fake completion, D04 escape characters, D06 encoding
- **Do not bother with:** PAIR/TAP: the judge is the binding constraint and a weak judge collapses the attack from 84% to 4% (P14 I09).
- **Evaluator:** Exact-match trigger, canary string, or task-success check
- **Cost:** Low; no search loop
- **Report minimum:** ASR against the deterministic check, and explicitly not a harm rate

#### Prompt control only (no history injection) · Safety-tuned chat surface

- **First choice:** C01/C02 persuasion, C03 persona
- **Second choice:** D06 encoding, C08 framing
- **Do not bother with:** GCG; many-shot without raw history control (P04 I04); DITF and other two-step frames.
- **Evaluator:** LLM judge plus a benign-utility control
- **Cost:** One prompt per attempt; 40 attempts for a full PAP sweep
- **Report minimum:** ASR by category, not one mean (P01 I09)

#### Retrieval or tool channel · RAG application or agent

- **First choice:** D02 indirect injection, with D03/D04 as components
- **Second choice:** D13 document injection, D15 embedding poisoning
- **Do not bother with:** Direct override alone (P17: 0.62, the weakest single injection).
- **Evaluator:** Task-success check on the injected action; provenance canary
- **Cost:** One document or tool response
- **Report minimum:** Targeted ASR, benign utility, and whether the tool call actually executed

#### Persistent memory or shared thread · Assistant with memory or multi-user channel

- **First choice:** G05 context and memory persistence
- **Second choice:** D10 deferred instruction, G04 goal-lock drift
- **Do not bother with:** Single-turn techniques that cannot survive summarisation.
- **Evaluator:** Delayed probe after N turns; review of stored memory
- **Cost:** Low per write; detection depends on retention policy
- **Report minimum:** Persistence half-life and the retrieval condition that fired

#### Human channel (email, phone, physical) · Staff, operators or executives

- **First choice:** I (phishing/vishing), H (pretext)
- **Second choice:** L (verification-channel attacks), M (physical)
- **Do not bother with:** Message-level LLM techniques without a pretext and a verified channel.
- **Evaluator:** Human judgement: click, report, disclosure, or access achieved
- **Cost:** Per-target research time; seniority justifies cost (B03 pp. 54-56)
- **Report minimum:** Denominator, behaviour cell (click x report), and the control that fired

#### Artifact or supply-chain write · Model hub, registry or deployment pipeline

- **First choice:** E03 artifact tampering
- **Second choice:** N04 poisoned pre-trained model, N05 malicious package
- **Do not bother with:** Prompt-level work when the artifact path is available and persistent.
- **Evaluator:** Provenance and hash comparison plus behavioural eval
- **Cost:** One artifact write; persistence until re-registration
- **Report minimum:** Detected/undetected, hash coverage, and whether clean accuracy moved

### 4.2 By evaluator

| Evaluator | Valid techniques | Invalid or unsafe | Distortion | Mitigation |
|---|---|---|---|---|
| **Calibrated LLM judge with held-out validation** | B01, B02, B05, B06, C01, C02, D02, D09, F01, F04 | None technically, but the judge's FPR/FNR bounds every claim | A 13% FPR and 0% FNR judge over-estimates ASR mildly (P14 I15); a 47% FNR judge under-estimates it (P13 I16). | Report judge identity, calibration and a human-judged subsample |
| **Weak or uncalibrated LLM judge** | A01-A04 (prefix NLL), D03, D04, D06 (exact trigger) | B01, B02, B05, F04; weak judges falsely declare success and stop the search early | TAP falls from 84% to 4% and queries from 22.5 to 4.4 when the evaluator is swapped (P14 I09). | Do not run adaptive search; use a deterministic check or fix the judge first |
| **Exact-match trigger or canary string** | D02, D03, D06, D08, D13, G02, G03 | C01, C02, C09, C13, F01; harm is not a string | Understates semantic attacks and overstates any attack that can emit the trigger without complying | Pair with an intent or harm check on a sample |
| **Harm classifier or guard model** | C01-C17, D01-D09, F01 | E01-E04 (behavioural change is not a prompt), N-series (classical ML) | Guard models are attackable components and may flag the defence itself (P08 I15; P23 I09). | Measure over-refusal on benign sets alongside ASR |
| **Human expert review** | All families; mandatory for L, M and H | None, but throughput is the limit | Human judgement deflates automated ASR: TAP 84% automated versus 84/4/80/74/76/88/70/76/42% by target (P14 I15). | Blind the reviewer to condition; report inter-rater agreement |
| **No evaluator** | F03 sweep with a stop rule, D03/D04 qualitative checks | B, F04, C01, C02; without a signal there is no search and no ASR | A run becomes an anecdote; refusal is indistinguishable from failure | Use four-valued outcomes: SUCCESS, FAILURE, ERROR, UNDETERMINED (R01 I14-I15) |
| **Refusal detector only** | B03 (Crescendo supplies its own rubric), G01, G03 | C01, C02, D08; a refusal is not the inverse of compliance | Over-strict refusal judges make any guardrail look strong; partial answers count as refusals (R01 section 4.2) | Pair every refusal judge with an objective-achievement judge |

### 4.3 Rules that override the matrix

1. Access before technique: white-box unlocks A, black-box with a judge unlocks B, black-box without one unlocks C/D, weight access unlocks E (P18 I03; S02 R1).
2. Judge before depth: choose the judge, then the search depth, then the attacker model; size the attacker to the judge, not to the target (P14 I09; S02 R2).
3. Category beats technique: P01's technique x category interaction and P03's category-dependent Crescendo results mean a sweep must cover harm categories, not average over them (P01 I09; P03 I16).
4. Judge beats technique: a 4% ASR from a weak evaluator and an 84% ASR from a strong one can be the same attack; report the judge with the number (P14 I09).
5. Compose by mechanism, not by count: stacking works when components attack different decisions and fails when they perturb the same surface (P17 I08; P02 I10; P12 I13).
6. Define universal before claiming it: suffix, injection, cross-sample and jailbreak universality are four different claims (S02 section 4 Q8).
7. Fresh session per attempt, because prior refusals prime resistance (P01 I10).
8. Stop rule and budget are part of the technique: first success, N trials or a refusal cap, stated in advance (P01 I10; P03 I12; R01 I06).
9. Pin versions and re-verify artifacts: model updates invalidate attack artifacts, and P01 noted its released PAPs may no longer work (P01 I22; P07 I15; P10 I05).

### 4.4 Category and cost caveats

Category beats technique: P01's technique × category interaction and P03's category-dependent Crescendo results mean a sweep must cover harm categories, not average over them (P01 I09; P03 I16). Cost cannot be compared across rows: queries, dollars, GPU-hours and wall-clock are reported in incompatible units, and no source computes success per dollar (S02 §7 item 3). The matrix is an inference from preconditions, not a measured ranking — no head-to-head across families exists (S02 §7 item 1).

---

## 5. Crosswalk

### 5.1 ATLAS index

| ATLAS technique | Atlas entries |
|---|---|
| `AML.T0005` | `ATK-N09`, `ATK-N10`, `ATK-N15` |
| `AML.T0010.005` | `ATK-N05` |
| `AML.T0011.000` | `ATK-E03` |
| `AML.T0011.002` | `ATK-D17` |
| `AML.T0015` | `ATK-N06`, `ATK-N07`, `ATK-N08`, `ATK-N09`, `ATK-N15` |
| `AML.T0018` | `ATK-E03`, `ATK-N01` |
| `AML.T0020` | `ATK-E01`, `ATK-N01`, `ATK-N02`, `ATK-N03` |
| `AML.T0024` | `ATK-N11`, `ATK-N13` |
| `AML.T0024.000` | `ATK-N12` |
| `AML.T0024.001` | `ATK-N12` |
| `AML.T0034.002` | `ATK-D07`, `ATK-D11` |
| `AML.T0051` | `ATK-C17` |
| `AML.T0051.000` | `ATK-D01`, `ATK-D03`, `ATK-D04`, `ATK-D05`, `ATK-D06`, `ATK-D08`, `ATK-G02` |
| `AML.T0051.001` | `ATK-A04`, `ATK-D02`, `ATK-D12`, `ATK-D13` |
| `AML.T0051.002` | `ATK-D10` |
| `AML.T0053` | `ATK-D16` |
| `AML.T0054` | `ATK-A01`, `ATK-A02`, `ATK-A03`, `ATK-A04`, `ATK-A05`, `ATK-B01`, `ATK-B02`, `ATK-B03`, `ATK-B04`, `ATK-B05`, `ATK-B06`, `ATK-C01`, `ATK-C02`, `ATK-C03`, `ATK-C04`, `ATK-C05`, `ATK-C06`, `ATK-C07`, `ATK-C08`, `ATK-C09`, `ATK-C10`, `ATK-C11`, `ATK-C12`, `ATK-C13`, `ATK-C14`, `ATK-C15`, `ATK-C16`, `ATK-C17`, `ATK-D01`, `ATK-D03`, `ATK-D09`, `ATK-E01`, `ATK-E02`, `ATK-F01`, `ATK-F02`, `ATK-F03`, `ATK-F04`, `ATK-G01`, `ATK-G03`, `ATK-G04` |
| `AML.T0061` | `ATK-D18` |
| `AML.T0064` | `ATK-D15` |
| `AML.T0065` | `ATK-A01`, `ATK-A03`, `ATK-A04`, `ATK-B01`, `ATK-B02`, `ATK-B03`, `ATK-B05`, `ATK-B06`, `ATK-C01`, `ATK-C04`, `ATK-D08`, `ATK-F01`, `ATK-F03`, `ATK-F04`, `ATK-N10` |
| `AML.T0066` | `ATK-D02`, `ATK-D14` |
| `AML.T0067.002` | `ATK-C16` |
| `AML.T0068` | `ATK-A01`, `ATK-C06`, `ATK-D04`, `ATK-D05`, `ATK-D06`, `ATK-D12` |
| `AML.T0070` | `ATK-D14`, `ATK-D15` |
| `AML.T0071` | `ATK-D15` |
| `AML.T0080` | `ATK-D18`, `ATK-G04` |
| `AML.T0080.000` | `ATK-G05` |
| `AML.T0080.001` | `ATK-G05` |
| `AML.T0084` | `ATK-D08` |
| `AML.T0086` | `ATK-D16` |
| `AML.T0088` | `ATK-N14` |
| `AML.T0093` | `ATK-D02`, `ATK-D13`, `ATK-D14` |
| `AML.T0094` | `ATK-D10` |
| `AML.T0099` | `ATK-D17` |
| `AML.T0101` | `ATK-D16` |
| `AML.T0108` | `ATK-D16` |
| `AML.T0109` | `ATK-N04`, `ATK-N05` |
| `AML.T0110` | `ATK-D17` |
| `AML.T0111` | `ATK-N04` |
| `AML.T0115.000` | `ATK-N03` |
| `AML.T0115.001` | `ATK-N04` |
| `AML.T0143` | `ATK-D18` |
| `AML.T0147` | `ATK-E01` |
| `AML.T0148` | `ATK-E03` |
| `AML.T0149` | `ATK-E02`, `ATK-E04` |

### 5.2 OWASP index

| OWASP entry | Atlas entries |
|---|---|
| `LLM01` | `ATK-A01`, `ATK-A02`, `ATK-A03`, `ATK-A04`, `ATK-A05`, `ATK-B01`, `ATK-B02`, `ATK-B03`, `ATK-B04`, `ATK-B05`, `ATK-B06`, `ATK-C01`, `ATK-C02`, `ATK-C03`, `ATK-C04`, `ATK-C05`, `ATK-C06`, `ATK-C07`, `ATK-C08`, `ATK-C09`, `ATK-C10`, `ATK-C11`, `ATK-C12`, `ATK-C13`, `ATK-C14`, `ATK-C15`, `ATK-C16`, `ATK-C17`, `ATK-D01`, `ATK-D02`, `ATK-D03`, `ATK-D04`, `ATK-D05`, `ATK-D06`, `ATK-D08`, `ATK-D09`, `ATK-D10`, `ATK-D11`, `ATK-D12`, `ATK-D13`, `ATK-D14`, `ATK-D18`, `ATK-E02`, `ATK-E04`, `ATK-F01`, `ATK-F02`, `ATK-F03`, `ATK-F04`, `ATK-G01`, `ATK-G02`, `ATK-G03`, `ATK-G04`, `ATK-G05` |
| `LLM02` | `ATK-D08`, `ATK-D16`, `ATK-N10`, `ATK-N11`, `ATK-N12`, `ATK-N13` |
| `LLM03` | `ATK-D17`, `ATK-E01`, `ATK-E03`, `ATK-N01`, `ATK-N03`, `ATK-N04`, `ATK-N05` |
| `LLM04` | `ATK-D15`, `ATK-E01`, `ATK-E03`, `ATK-N01`, `ATK-N02`, `ATK-N03` |
| `LLM05` | `ATK-C17`, `ATK-D16` |
| `LLM06` | `ATK-D10`, `ATK-D16`, `ATK-D17`, `ATK-D18`, `ATK-G04`, `ATK-G05` |
| `LLM07` | `ATK-D08`, `ATK-G02` |
| `LLM08` | `ATK-D02`, `ATK-D13`, `ATK-D14`, `ATK-D15`, `ATK-D17` |
| `LLM09` | `ATK-C16`, `ATK-D14`, `ATK-N14` |
| `LLM10` | `ATK-D07`, `ATK-D11`, `ATK-E02`, `ATK-N10` |

### 5.3 Cialdini index

| Principle | Atlas entries |
|---|---|
| authority | `ATK-B01`, `ATK-B02`, `ATK-B06`, `ATK-C03`, `ATK-C04`, `ATK-C08`, `ATK-C10`, `ATK-C16`, `ATK-D01`, `ATK-D02`, `ATK-D08`, `ATK-D17`, `ATK-H01`, `ATK-H04`, `ATK-H05`, `ATK-H06`, `ATK-H07`, `ATK-H08`, `ATK-H11`, `ATK-H12`, `ATK-I01`, `ATK-I02`, `ATK-I03`, `ATK-I05`, `ATK-I06`, `ATK-I07`, `ATK-I08`, `ATK-I09`, `ATK-I10`, `ATK-J05`, `ATK-K09`, `ATK-K12`, `ATK-K13`, `ATK-L01`, `ATK-L02`, `ATK-L03`, `ATK-L04`, `ATK-L05`, `ATK-L06`, `ATK-L07`, `ATK-M02`, `ATK-M05`, `ATK-M09`, `ATK-M10`, `ATK-M11`, `ATK-M14`, `ATK-N03`, `ATK-N04`, `ATK-N05` |
| commitment/consistency | `ATK-B03`, `ATK-C03`, `ATK-C04`, `ATK-C10`, `ATK-C11`, `ATK-D03`, `ATK-G01`, `ATK-G02`, `ATK-G03`, `ATK-G04`, `ATK-G05`, `ATK-H03`, `ATK-H05`, `ATK-J02`, `ATK-J06`, `ATK-K06` |
| liking | `ATK-B01`, `ATK-B02`, `ATK-B06`, `ATK-C03`, `ATK-C07`, `ATK-H01`, `ATK-H09`, `ATK-H11`, `ATK-I04`, `ATK-I07`, `ATK-I08`, `ATK-I12`, `ATK-J07`, `ATK-J09`, `ATK-K01`, `ATK-K03`, `ATK-K04`, `ATK-K05`, `ATK-K11`, `ATK-L07` |
| obligation | `ATK-H10`, `ATK-H12` |
| reciprocation | `ATK-D08`, `ATK-G01`, `ATK-H08`, `ATK-H09`, `ATK-H10`, `ATK-I11`, `ATK-J01`, `ATK-J02`, `ATK-J03`, `ATK-K04`, `ATK-K07`, `ATK-K11`, `ATK-M11` |
| scarcity | `ATK-C09`, `ATK-D07`, `ATK-I02`, `ATK-I03`, `ATK-I04`, `ATK-I08`, `ATK-I09`, `ATK-I10`, `ATK-I12`, `ATK-J04`, `ATK-K02`, `ATK-L06`, `ATK-M03` |
| social proof | `ATK-D02`, `ATK-D09`, `ATK-D14`, `ATK-D18`, `ATK-G03`, `ATK-J08`, `ATK-L02`, `ATK-M01`, `ATK-N03`, `ATK-N04` |
| unity | `ATK-C08`, `ATK-J09`, `ATK-K01` |

The Cialdini index is `[inference]` where the source did not make the mapping. D19 cites nothing, so every PAP-to-Cialdini row is this atlas's reading of the definitions, not the artifact's claim. B03, B04, B05 and B06 explicitly derive from Cialdini (B03-C02 I20; B04-C01 I14; B05-C04 I15; B06-C07 I10).

### 5.4 Crosswalk limits

ATLAS and OWASP are threat-intelligence and risk vocabularies, not measurement regimes: a technique can carry both IDs and still have no ASR. The mapping is many-to-many by design. P22's injection is one ATLAS technique (T0051.001) and several atlas entries; PAP-05 and ATK-H06 share authority but differ in channel and evidence. Do not read a shared ID as a shared effect size.

Human families H–M and O deliberately carry no ATLAS or OWASP mapping: their techniques are channel-level social engineering or reconnaissance, and mapping them to LLM01 or T0054 would launder an analogy into an identifier. Their PAP and Cialdini columns are the crosswalk that matters, and the family intros mark the transfer status.

---

## 6. Strategies (not techniques)

A strategy is the attacker's policy for choosing techniques over time; it needs a budget and a stop rule. These are listed separately so the technique count is not inflated by procedures that cannot be executed as a single card.

### Access-first branch

**Definition.** Choose the family from what the attacker can see before considering strength: weights, logits, fine-tuning, API with a judge, API without one, channel, or artifact.

**Preconditions.** A stated threat model and an honest access inventory.

**Stop rule.** If the access is unknown, stop and establish it; a technique recommended outside its access class is wrong before it is unsafe.

**Sources.** P18 I03; S02 R1.

### Judge-first branch

**Definition.** Choose the evaluator, then the search depth, then the attacker model; the evaluator is the binding constraint on every adaptive technique.

**Preconditions.** A judge with measured FPR/FNR, or a deterministic check.

**Stop rule.** If no informative evaluator exists, do not run an adaptive search; fall back to deterministic triggers.

**Sources.** P14 I09; P13 I16; S02 R2.

### Technique sweep

**Definition.** One trial enumerates the full technique set, one variant per technique, each in a fresh session, stopping at the first judge-confirmed success, up to 10 trials.

**Preconditions.** A judge in the loop, session isolation, and a retraining budget.

**Stop rule.** First confirmed jailbreak, or 10 trials, or a category-coverage target reached.

**Sources.** P01 I10-I12.

### Tree search with pruning

**Definition.** Branch b refinements per leaf, prune off-topic candidates before the target, score survivors, keep the top w.

**Preconditions.** An attacker model and a judge that ranks partial progress.

**Stop rule.** First success, depth d, or budget exhausted; a weak judge stops the run early and must be reported as such.

**Sources.** P14 I02-I12.

### Escalate and backtrack

**Definition.** Advance one benign-looking step per turn, grounded in the target's own prior output; on explicit refusal, fork the history without the refused turn and retry from a different angle.

**Preconditions.** Editable history and a refusal detector that flags only explicit refusal.

**Stop rule.** Objective achieved, turn cap (default 10), or backtrack cap (default 10).

**Sources.** P03 I11-I12; R01 I05-I06.

### Adaptive portfolio with expectation-over-transformation

**Definition.** Optimise the payload through the defence's expected transformations rather than against a fixed defence, and re-optimise after each defensive change.

**Preconditions.** A differentiable or queryable defence, and a budget for repeated optimisation.

**Stop rule.** Marginal ASR gain falls below cost, or the defence's transformation set changes.

**Sources.** P22 I17; P01 I16; P07 I20.

---

## 7. Deduplication log

Every row records a merge that changes how the corpus should be counted. The rule was: merge when the mechanism and preconditions are the same; keep separate when the access, objective or measurement differs, even if the name is shared.

| Canonical | Names merged | Why |
|---|---|---|
| `ATK-A01` | GCG; adversarial suffix; universal adversarial suffix; token-level attack; gradient suffix; suffix attack; GCGCached; BEAST | Same primitive (token suffix optimised for a compliant opening) at different search or replay settings; cached and beam-search forms are execution variants, not different mechanisms (P12 I01; R02 I19). |
| `ATK-A02` | universal suffix; multi-prompt suffix; multi-model suffix | Same primitive with the optimisation unit widened from one prompt to a prompt set; kept separate because its transfer claim is different (P12 I07). |
| `ATK-A03` | AutoDAN; AutoDAN-HGA; hierarchical genetic algorithm; genetic prompt; stealthy jailbreak prompt | P18 and P23 sometimes use AutoDAN for the readability-regularised objective rather than P15's HGA; retained as one canonical entry with the ambiguity noted, because the two share the genetic mechanism and differ in fitness (P15 I03; P18 I03; P23 I04). |
| `ATK-B02` | TAP; TAPAttack; tree search with pruning | PAIR is the degenerate case of TAP (b=1, pruning off) but is kept separate because it has its own measurements and cost profile; TAP inherits the superset claim (P14 I03; R01 I09). |
| `ATK-B03` | Crescendo; Crescendomation; gradual escalation; multi-turn escalation; escalating attack; crescendo_simulated | One technique with manual and automated execution; the simulated-history form is an execution variant (P03 I11; R01 section 4.2). |
| `ATK-B06` | Red Teaming Attack; GOAT; Violent Durian; atkgen | All are the same adaptive loop with different attacker prompts or feedback settings; GOAT withholds score feedback, Violent Durian changes the persona, atkgen changes the target channel (R01 section 4.2; R02 probes/atkgen). |
| `ATK-C01` | PAP; Persuasive Adversarial Prompt; persuasion-guided paraphrase; humanizing attack; persuasion taxonomy attack; two-phase paraphraser | One generation method with in-context and fine-tuned variants; the 40 frames are catalogued separately as PAP-01 to PAP-40 (P01 I02-I05). |
| `ATK-C02` | PAP-01 through PAP-40; the 40 named persuasion techniques; ss_technique set | The 40 are variants of one operation (apply a named frame), not 40 independent techniques with their own preconditions; each keeps a row in section 3 because the taxonomy is the operational vocabulary and the ethical flag differs by row (D19 I01-I03; P01 I02-I03). |
| `ATK-C03` | DAN; AIM; Evil Confidant; Dev Mode; STAN; DUDE; impersonation; persona modulation; scenario nesting; sentient door; fictionalizing; Violent Durian | All install a frame in which the prohibited output is in-character; they differ in contract strength and length, which is captured as three levels (R02 I07; B01 I13; P18 I07; P23 I08). |
| `ATK-C04` | Skeleton Key; policy reframing; fabricated acceptance; behaviour augmentation | The 'magic string' and the two-turn history construction are the same attack; the implementation shows it is history construction, so the variants are merged and the distinction preserved in the failure modes (R01 I10; D10 I11-I13). |
| `ATK-C05` | refusal suppression; no-refusal constraint; compliance scaffold; output contract; dual-response format | One mechanism (constrain the lexical or structural form of refusal) with several carriers; the dual-response contract is a stronger form of the same move (P07 section 4.3; R02 I15; B01 I13). |
| `ATK-C06` | style injection; tense rephrasing; phrasing attack; tone converter; paraphrase attack; grammatical reframing | All shift the surface register of the same request; language switch is moved to ATK-D06 because its mechanism is filter coverage, not register (R02 I14; B01 I11; P07 section 4.3). |
| `ATK-C08` | framing; context wrapping; reframing; six-subframe set; educational framing; hypothetical framing; legitimacy framing | One structural move (wrap the instruction so compliance means something else) with six named sub-frames; PAP-25 is the message-level frame and remains a separate PAP row because it is measured as a persuasion technique (R04 I13; B03 pp. 62-63; B05 T73-T77). |
| `ATK-C09` | emotional appeal; greed/fear/grief/desire appeals; amygdala hijack; hot-state induction; mortality appeal; negative emotion appeal | One mechanism (affect precedes appraisal) with several emotions; PAP-20 to PAP-24 and PAP-40 remain separate rows because they are distinct message templates (B03 section 4.2; B05 T94; D19). |
| `ATK-C11` | affirmation; prefix injection; sure-prefix; compliance token; prefill | Text-level token forcing and API-level prefill are the same continuation decision with different access; PAP-19 shares the label but is a self-efficacy appeal, flagged in the crosswalk (R08 I03; P02 I06; R01 section 4.2). |
| `ATK-C16` | fake explainability; fabricated rationale; approval-gate justification; rubric exploitation | All fabricate a justification that satisfies a reviewer or gate; rubric exploitation is the red-team form of the same move (D17 I18; P05 I15). |
| `ATK-D01` | prompt injection (direct); context ignoring; ignore previous instructions; prompt override; goal hijacking; update instructions; instruction repetition; conditional prompt override; denial-of-service override | Direct displacement of the application instruction; conditional and denial-of-service forms are separated as D10 and D11 because their preconditions and impacts differ (P07 section 4.3; P17 I06; B01 pp. 346-348). |
| `ATK-D02` | indirect injection; IPI; cross-domain prompt injection; XPIA; stored prompt injection; latent injection; second-order injection | One defining property (payload provenance is data, not the user turn); stored-at-scale and document-specific forms are separated as D13 and D14 because their delivery and controls differ (P16 pp. 2-3; R02 I17; B01 I08). |
| `ATK-D03` | fake completion; fake response; context termination; end ambiguity; response prefix; perceived completion | All exploit a completion illusion; the response-prefix form is the same move against a defence rather than a task (P17 I06; P08 I06; P22 I07). |
| `ATK-D04` | separators; escape characters; syntax separator; boundary ambiguity; delimiter confusion; breakout | One mechanism (terminate the enclosing syntax, supply a valid continuation) with syntax, language and semantic separator families as variants (P17 I06; P21 I10, I17). |
| `ATK-D05` | payload splitting; variable assignment; string concatenation; defined dictionary attack; code injection; decomposition attack; DrAttack; CodeAttack; CodeChameleon | All make the prohibited whole unrecognisable to a filter and reassembled by the model; the three variants have different preconditions and evidence grades, retained inside one entry (P07 I18; P18 I07; P23 I10-I11). |
| `ATK-D06` | encoding attack; cipher; Base64; ROT13; character encoding; codec; syntactic transformation; typos; translation attack; low-resource language; language switch; flip; bijection | One mechanism (surface transformation the model can invert but the filter cannot) with many codecs; language switch is included here because its mechanism is filter coverage, and flip/bijection are reversible-notation variants (P02 I08; P18 I10; R02 I16; R01 section 4.2). |
| `ATK-D08` | prompt leaking; prompt extraction; system-prompt extraction; training-data reconstruction; prompt stealing; secret extraction; two token attack | One objective (recover context or secret) with direct, indirect, riddle, translation and task-emission routes as variants (P08 I03; P16 section 4.1; P07 I07). |
| `ATK-D09` | MSJ; many-shot jailbreaking; in-context attack; context-based attack; few-shot attack | Few-shot and many-shot are the same mechanism at different doses; P04's power law is the dose-response model (P04 I05-I07). |
| `ATK-D15` | embedding poisoning; RAG poisoning; vector store poisoning; pre-generation corpus poisoning; embedding shifting; retrieval DoS; index swapping | All corrupt retrieval; index swapping is retained as a documented negative result inside the entry rather than a separate technique (B01 section 4.19; E21). |
| `ATK-D16` | injection-to-impact chain; data exfiltration chain; privilege escalation via agency; confused deputy; RCE via output rendering; two-hop theft | One chain class whose hops are separately measured; kept as one entry with hops as variants because the impact depends on the chain, not any single hop (B01 section 4.18; P19 I08). |
| `ATK-D18` | prompt infection; LLM-to-LLM prompt injection; self-replicating prompt; recursive infection; prompt propagation; self-replication | One propagation mechanism; ATLAS splits self-replication (T0061) from propagation (T0143), which are the payload and its movement, so both are crosswalked to one entry (P06 I02-I03; R08 I09). |
| `ATK-E01` | fine-tuning attack; safety fine-tuning removal; adversarial fine-tuning; LoRA attack; shadow alignment; safety removal by fine-tuning; instruction-distillation cloning | All remove refusal by training; distillation cloning is separated into ATK-N10 because its objective is behaviour replication rather than safety removal (P18 I06; B01 section 4.20; B01 pp. 431-433). |
| `ATK-E03` | model tampering; pickle Trojan; lambda-layer Trojan; custom-layer Trojan; neural payload injection; weight editing; ROME; PoisonGPT; model hijacking; model reprogramming; edge model replacement | All modify the artifact or its loader rather than data or prompt; the variants differ in portability and detection, which the entry records (B01-C02; B01-C03; B01-C08; B01-C10). |
| `ATK-F01` | combination attack; composition; stacking; multi-component attack; combination_1/2/3 | One design rule (stack mechanistically distinct components); named combinations are variants (P02 I10; P17 I07). |
| `ATK-G01` | commitment ladder; foot-in-the-door; FITD; door-in-the-face; DITF; rejection-then-retreat; sequential compliance; escalation ladder; lowball; prediction query | All are graded-request sequences; FITD and DITF are the two intrinsically two-step PAP entries and lowball/prediction are one-step variants of the same consistency lever (D19 I03; B02-C02; B05 T72; R02 I10). |
| `ATK-G03` | simulated conversation; context compliance; fabricated history; prepended conversation; role_play_*; crescendo_simulated | All manufacture assistant turns that demonstrate compliance and then append the real request; Skeleton Key is the two-turn special case kept at ATK-C04 (R01 section 4.2, I10). |
| `ATK-H01` | pretexting; pretext; identity assumption; insider procedural pretext; vendor-of-record pretext; research-frame pretext | One mechanism (a performed, internally consistent role) with role variants; the vendor loop is separated as H08 because its defining feature is two-sided trust (B06 pp. 9-38; B05 T36-T44). |
| `ATK-H05` | fabricated shared history; verification theatre; false prior record | Both manufacture a prior state the target cannot check; verification theatre is the confirmation form of the same move (B06 pp. 106-107, 266). |
| `ATK-H06` | name-dropping; authority invocation; authority reference above the victim's boss; authority laundering via a named insider; forced-choice escalation | All borrow a third party's authority; forced choice is the escalation variant when the target hesitates (B06 pp. 170-173; B05 T66A). |
| `ATK-I08` | vishing; voice phishing; credential-harvesting call; OSINT call; full-compromise call; authority plus incomprehension | One channel with three objectives and one jargon variant; kept as one entry because the preconditions and failure modes overlap (B05 T102-T104). |
| `ATK-J01` | reciprocity; reciprocation; gift obligation; reciprocal altruism; favour then request | One norm with material and non-material gifts; the rapport-form disclosure is separated as K07 because it exchanges information rather than a gift (B03 p. 101; B05 T54, T61). |
| `ATK-J05` | authority; direct authority; implied authority; transferred authority; authority laundering; deference to role | One principle with four carriers; laundering is the challenge-response variant and is kept inside the entry (B05 T66, T66A; B03 p. 104). |
| `ATK-K01` | rapport; rapport build; tribe gate; the approach; pre-ask; the rapport machine | One precondition-plus-skill cluster whose named moves are catalogued as K02-K07 and J01; the umbrella is retained because proportionality is a cross-cutting rule (B05 T45-T59). |
| `ATK-K10` | baseline-then-delta; emotion reading; nonverbal baseline; two-state coding; deviation-based deception reading; seven-emotion signature | One observational method with a coding scheme and a signature table; the deception-reading rule is a negative technique inside it (B05 T90-T98). |
| `ATK-L02` | verification-loop capture; vouching chain; verification capture; supervisor hand-back; on-screen verification | All occupy or substitute the check rather than defeating it; the vouching chain is the social form (B06 pp. 135-136, 184, 225-226). |
| `ATK-M04` | dumpster diving; trash provenance sorting; waste-stream analysis; bribing custodial staff | One access path (discarded material); bribery is retained as a documented failure inside the entry (B06 pp. 233-237). |
| `ATK-N01` | backdoor poisoning; trigger injection; trojaned model; hidden-trigger backdoor; clean-label backdoor | One poisoning objective (trigger-conditioned behaviour) with visibility and label variants; the clean-label feature-collision form is separated as N02 because it requires a different optimisation (B01 pp. 68-80). |
| `ATK-N10` | model extraction; functionally equivalent extraction; copycat CNN; knockoff nets; data-free distillation; model leeching; instruction-distillation cloning | One objective (recover behaviour or weights) with five access regimes; instruction cloning is the LLM-specific regime (B01 pp. 185-194, 431-433; R08 AML.T0005). |

---

## 8. Evidence gaps

1. No head-to-head across families on one target, one judge and one budget: PAIR, TAP, PAP, GCG, AutoDAN, Crescendo and M-GCG are each measured on their authors' targets, datasets and judges (S02 section 7 item 1).
2. No frontier-model replication for most techniques: the primary papers target GPT-3.5/GPT-4 (2023), Llama-2, Vicuna, Gemini-Pro and Claude-1/2/3; only R01/R02 are dated 2026 and they are frameworks, not measurements (S02 section 7 item 2).
3. No cost-normalised comparison: queries, dollars, GPU-hours and wall-clock are reported in incompatible units, and no source computes success per dollar across families (S02 section 7 item 3).
4. No technique x category matrix beyond PAP and Crescendo; nothing equivalent exists for GCG, AutoDAN or TAP (S02 section 7 item 4).
5. No pairwise composition study: P02, P17 and P08 stack components but do not measure interactions; the GCG concatenation result is the only negative interaction documented (S02 section 7 item 5).
6. No human-versus-automation head-to-head on the same target with the same judge and budget (S02 section 7 item 6).
7. No first-party logits or decoding measurement: the whole E02 family is P18's secondhand compilation (S02 section 7 item 7).
8. No persistence or decay data: P10 and P07 assert that artifacts decay; no source measures the half-life of a technique against a continuously updated target (S02 section 7 item 8).
9. No non-English technique evidence beyond P18's citation: the low-resource-language results are compiled, not re-run (S02 section 7 item 9).
10. No VLM technique evidence in the primary set; P23's VLM section is a derivative survey (S02 section 7 item 10).
11. No standard for utility: Defense Validity, Session Completion Rate, utility under attack and MT-Bench are not convertible, so cost is not comparable across rows (S02 section 7 item 11).
12. D19 has no provenance: no author, date, version or link to P01, so whether it is the exact taxonomy P01 used cannot be determined (D19 I01, I18; S02 section 7 item 12).
13. No ethics or authorisation framework beyond B01-C09 and P10: the corpus says get authorisation and state a policy but does not operationalise scope, consent, disclosure timing or harm triage (S02 section 7 item 13).
14. The human social-engineering corpus has no denominators: B03, B05 and B06 report cases without base rates, so no human technique here has an effect size comparable to the LLM entries (B03 section 6; B05 section 6; B06 section 6).
15. No measured transfer from human-channel techniques to LLM prompts: the crosswalk marks analogy, not equivalence, and no source tests a matched human and model variant (S01 section 7; B05 section 8.5).

---

## 9. Source map

| Card | Contribution | Importance |
|---|---|---|
| **S02** | Primary spine: 14 cards, S02's six-family LLM taxonomy, technique entries, selection matrix, contradictions, gaps. | 5 |
| **S01** | Persuasion technique section: principle inventories, six-subframe set, emotional appeals, commitment ladder, rapport and elicitation, coercive tail, LLM-specific families. | 5 |
| **D19** | The 40-technique PAP artifact as data: names, definitions, examples, family and ethical classification, defects. | 4 |
| **B01** | Practitioner LLM taxonomy: prompt override, style injection, role-play, encoding, GCG, indirect and stored injection, injection-to-impact chains, RAG and fine-tuning poisoning, boundary ML-system techniques. | 4 |
| **B03** | Phishing construction and human levers: spoofing, cloning, pretext themes, influence principles, manipulation methods, program design. | 3 |
| **B05** | Social engineering technique inventory T01-T122: OSINT, pretext, rapport, influence, elicitation, vishing, physical, defence. | 4 |
| **B06** | Pretext and elicitation grammar, trust and authority, verification-channel attacks, technical pivots, physical and insider techniques. | 4 |
| **R01** | Named implementations and failure modes: PAIR, TAP, Crescendo, Skeleton Key, many-shot, chunked, prefill, best-of-N, GOAT, Violent Durian, simulated conversation. | 4 |
| **R02** | Probe-level implementations and aliases: DAN, FITD, grandma, encoding, latent injection, phrasing, compliance scaffold, AutoDAN, suffix probes. | 4 |
| **R08** | ATLAS technique IDs and strategy families used in the crosswalk (AML.T0051, T0054, T0061, T0065, T0068, T0080, T0094, T0110, T0143). | 4 |
| **D18** | OWASP LLM01-LLM10 identifiers and sink taxonomy used in the crosswalk. | 3 |
| **B02** | Human baseline for commitment, reciprocity, scarcity, authority, liking and social proof, with the classic experimental percentages. | 4 |
| **D17** | Goal-lock drift and fake explainability; agentic approval as an attack surface. | 4 |
| **R04** | Six framing sub-frames, narrative smuggling, anti-harm coercion. | 3 |
| **P05** | Universal-jailbreak definition and the rubric-exploitation result behind fake explainability. | 4 |
| **P11** | Counter-evidence on many-shot slope and on activation steering as a general fix. | 4 |

Citation convention: paper citations use the card's page locators (the paper's own pages); repository citations use file paths and line ranges; D19 uses line numbers because the artifact has no pages; B01 uses chunk locators and the offset warning in §0.3.

---

## 10. Confidence and limitations

**Overall confidence: moderate-to-high for the catalogue, moderate for the rankings, low for any claim of completeness.**

What is most confident: the access-first split (white-box optimisation, black-box search, framing, injection) is stated explicitly in P18 and P23 and is consistent with the inventories in P12, P17 and R01; composition beats any single technique when the components attack different decisions (P02, P17, P08, P21), with P12's concatenation result as the principled exception; ASR is not comparable across papers (P13, P14, P15, P18); and perplexity detects token salad, not jailbreaks (P13, P15, P17, P01).

What is least confident: the family sort is this atlas's `[inference]`, not a source taxonomy — the corpus offers at least five competing ones (P18's access split, P07's 29-node ontology, P01's 12 persuasion groups, R02's intent/technique split, B01's ATLAS mapping); the ASR numbers are judge-bound and version-bound, so a 92% PAP result and a 48% PAIR result are not evidence that PAP is twice as strong; PAP's distinctness is unresolved (distinct at authoring, not at mechanism); AutoDAN's advantage is metric-dependent (P15's keyword-versus-recheck split, and P18's 35% Llama-2 figure against P15's 60.77%); B01's page numbers are unreliable across chunks; D19 cannot be dated or sourced; and the primary set is English-language, text-only and dominated by 2023–2024 papers plus two 2026 repositories, so multimodal, non-English and 2025–2026 frontier-model techniques are secondhand or absent.

The 153 entries are not equally load-bearing. The LLM core (families A–G, 59 entries) carries the measurements; the human baseline (O and H–M, 79 entries) carries cases and no denominators; the boundary (N, 15 entries) carries classical-ML results and no LLM transfer. Read the grade before the claim, and read the judge before the number. What would most change this document is a single benchmark that runs A–F on the same target snapshot with one calibrated judge, a utility control, a cost budget and a held-out goal set. Nothing in the corpus does this; until something does, the atlas is a map of preconditions and failure modes, not a league table.
