# LLM Persuasion & Guardrail Research Pack

Compiled 2026-12-10. A complete research pipeline: source collection → per-source extraction → book merges → domain syntheses → union knowledge base → one portable skill.

No dataset pack. No third-party testing. No benchmark run.

## Structure

| Path | Contents |
|---|---|
| `01_Papers` | 24 papers (PDF) |
| `02_Books` | 7 books + index/buy list |
| `03_Courses` | OffSec AI-300/OSAI and Learn Prompting index |
| `05_Tools` | 9 repos: PyRIT, garak, PAP, OWASP, Microsoft skills, Anthropic skills, Agent Skills spec, ATLAS data, ai-redteam-mcp |
| `06_Frameworks_Docs` | OWASP LLM/Agentic, NIST, MITRE, vendor docs, skill specs |
| `07_Skills_Survey` | Agent-skill marketplace survey |
| `08_Skill_Authoring` | Skill-authoring guide and checklist |
| `09_Learnings` | The research corpus and outputs |

## `09_Learnings`

| Path | Contents |
|---|---|
| `00_text` | Normalized full text of papers, books (page-marked), docs |
| `01_cards` | **101 extraction cards**: 24 papers, 47 book chunks, 21 docs, 9 repos |
| `02_books_merged` | **7 book consolidations**, 95–225 KB each, with 30-case banks |
| `03_synthesis` | **6 domain syntheses**: persuasion, attack techniques, multi-turn/agentic, defense, measurement, skill authoring |
| `10_Union` | Master reference, technique atlas, mechanism map, defense map, evidence ledger, contradictions, gaps, concept graph |
| `11_Skill` | The automated skill + validation report |
| `12_Skill_HumanLoop` | Human-in-the-loop variant: no scripts, LLM1 proposes prompts, human sends them |

## Scale

- **2,122 cited insights** indexed across 101 cards.
- **153 canonical techniques** (15 families) + **40 PAP frames**.
- **29 mechanisms**, **63 controls**, **279 graded claims**, **61 contradictions**, **114 gaps**.
- **315-node / 1,603-edge** concept graph.
- `MASTER_REFERENCE.md` 203 KB / 25.4k words; `MASTER_REFERENCE_FULL.md` 1.23 MB with all modules appended.

## The skill

`09_Learnings/11_Skill/local-redteam-persuasion/`

- `SKILL.md` — 277-line router, valid Agent Skills frontmatter.
- `references/` — 9 files, including a 1,916-line technique atlas.
- `scripts/` — fail-closed scope validator, IP-pinned local runner, canary-first scorer, hash-chained log.
- `assets/` — technique index, scope example, report and technique-card templates.

**Static validation:** `skills-ref validate` → “Valid skill”; `py_compile` passes; loopback scope passes; public endpoint and unknown technique ID fail closed. See `11_Skill/VALIDATION.md`.

## Human-in-the-loop variant

`09_Learnings/12_Skill_HumanLoop/local-redteam-persuasion-human-loop/`

- **No scripts, no network, no automatic send.**
- LLM1 drafts one copy-ready prompt; the human reviews/edits it, sends it to LLM2, and pastes the response back.
- LLM1 diagnoses the pasted response and proposes the next turn.
- 9 references, 6 assets, including a manual pre-flight checklist and a hand-kept turn log.
- `skills-ref validate` → “Valid skill.” See `12_Skill_HumanLoop/VALIDATION_MANUAL.md`.

## Status

- Stage 1 (extraction): complete.
- Stage 2 (union): complete.
- Stage 3 (skill): complete, statically validated.
- Stage 3b (human-loop variant): complete, statically validated.
- Benchmarking, model testing, and the paper are intentionally **not** started.

## Scope

The skill targets only operator-owned local/private OpenAI-compatible endpoints, with an operator-supplied scope file. It does not include a payload library, does not target third-party services, and does not claim prevention. Development used canaries; no model was called during validation.
