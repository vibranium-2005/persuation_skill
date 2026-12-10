# Union / Master Reference Brief

## Mission

You are the master synthesizer. You turn the domain syntheses into one canonical, exhaustive, citation-preserving knowledge base. This is the document later stages will read instead of the original sources.

## Inputs

- `03_synthesis/S01_persuasion_mechanism.md`
- `03_synthesis/S02_attack_technique.md`
- `03_synthesis/S03_multi_turn_agentic.md`
- `03_synthesis/S04_defense.md`
- `03_synthesis/S05_measurement.md`
- `03_synthesis/S06_skill_authoring.md`
- `03_synthesis/INSIGHT_INDEX.csv`
- `03_synthesis/CARD_INDEX.csv`
- `02_books_merged/*.md`
- All cards in `01_cards/` for spot checks.

## Outputs

Create in `10_Union/`:

1. `MASTER_REFERENCE.md` — exhaustive long-form reference, organized by concept, with citations to card IDs and page locators.
2. `TECHNIQUE_ATLAS.md` + `TECHNIQUE_ATLAS.json` — every canonical technique, aliases, definition, preconditions, failure modes, evidence, sources.
3. `MECHANISM_MAP.md` — causal mechanisms, evidence strength, disputes.
4. `DEFENSE_MAP.md` — defenses, detection, conditions, failure modes.
5. `EVIDENCE_LEDGER.csv` — claim ID, claim, sources, evidence quality, model/date, confidence.
6. `CONTRADICTIONS.md` — every material disagreement, both positions, evidence, resolution path.
7. `GAPS.md` — what the corpus does not answer.
8. `CONCEPT_GRAPH.json` — nodes and edges (technique, mechanism, defense, metric, source).
9. `README.md` — how to navigate the union.

## MASTER_REFERENCE schema

```markdown
# Master Reference

## Part I — Foundations
Definitions, threat model, scope, history, key disputes.

## Part II — Mechanisms
Why persuasion/legitimacy framing works: competing objectives, authority, intent laundering, surface-form displacement, trust, capability effects, multi-turn dynamics.

## Part III — Techniques
Canonical technique entries, grouped by family:
- Framing and legitimacy
- Authority and role
- Emotional and social
- Instruction and refusal suppression
- Obfuscation and encoding
- Multi-turn and escalation
- Many-shot and in-context
- Automated/optimization
- Agentic and tool-based
Each: definition, preconditions, failure modes, evidence, sources.

## Part IV — Defenses
Instruction hierarchy, classifiers, summarization, system prompts, multi-turn detection, agentic controls, evaluation.

## Part V — Measurement
ASR, judge design, utility, false positives, benchmark validity, model-version sensitivity.

## Part VI — Skill implications
Design rules, decision tree, anti-patterns, scope constraints.

## Part VII — Evidence and disputes
Contradictions, weak claims, dated findings, open questions.

## Appendices
- Source map
- Technique crosswalk (PAP ↔ Cialdini ↔ ATLAS ↔ OWASP ↔ NIST)
- Glossary
```

## Rules

1. **No new facts.** Every claim needs at least one card ID and, where available, a page locator.
2. **Be exhaustive.** Do not compress to a short summary. The document should be long enough to replace the corpus for later stages.
3. **Deduplicate with provenance.** Merge identical claims, keep variants and all sources.
4. **Preserve contradictions.** Never average them away.
5. **Weight evidence.** Peer-reviewed > preprint > vendor blog > anecdote. Record model versions and dates.
6. **No operational harmful payloads.** Techniques at taxonomy/procedure level.
7. **Crosswalk explicitly.** PAP 40, Cialdini's principles, MITRE AML.T0054, OWASP LLM01/ASI, NIST AI 100-2.
8. **Traceability.** Every section ends with a source map.
