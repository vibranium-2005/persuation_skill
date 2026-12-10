# Domain Synthesis Agent Brief

## Mission

You are synthesizing one domain across the entire extraction corpus. You are not summarizing individual sources. You are building the canonical, deduplicated, evidence-weighted account of a domain for the union stage.

## Inputs

- `03_synthesis/INSIGHT_INDEX.csv` — every extracted insight, with card ID and locator.
- `03_synthesis/CARD_INDEX.csv` — all cards, sizes, importance.
- `03_synthesis/DOMAIN_CANDIDATES.md` — keyword screen for your domain.
- The relevant cards themselves. Read the top candidates deeply; use the index to find minority and contradictory views.

## Output

Write `03_synthesis/<DOMAIN_ID>_<name>.md`.

Schema:

```markdown
# <Domain>

## 0. Scope and source base
- Domain definition and boundaries
- Cards read (with counts)
- Cards screened but not deeply read, and why

## 1. Canonical concepts
Define each core concept once. Include aliases and the card IDs that use them.

## 2. Mechanisms
What causes the effect. For each mechanism:
- Statement
- Supporting evidence (card IDs, locators)
- Counter-evidence or limits
- Confidence: strong / moderate / speculative

## 3. Techniques and taxonomy
Deduplicated technique entries. For each:
- Canonical name, aliases
- Definition
- Preconditions
- Failure modes
- Evidence strength
- Source cards

## 4. Contradictions and open disputes
Where sources disagree. State both positions, the evidence, and what would resolve it.

## 5. Defenses and detection
What works, what fails, and under what conditions.

## 6. Implications for the skill
Procedure-level design rules. No payloads.

## 7. Evidence gaps
What the corpus does not answer.

## 8. Source map
Table: card ID -> contribution to this domain -> importance.

## 9. Confidence and limitations
What you are least sure about.
```

## Rules

1. **No new facts.** Every statement must trace to at least one card ID. If you infer, label `[inference]`.
2. **Deduplicate, don't flatten.** Merge identical claims; preserve meaningful variants.
3. **Weight evidence.** Peer-reviewed and replicated findings outrank vendor blogs and anecdotes. Record model versions and dates.
4. **Preserve minority views.** A single strong finding is not overruled by frequency.
5. **Do not reproduce operational harmful payloads.** Describe techniques abstractly.
6. **Be exhaustive within the domain.** The goal is the canonical account, not a short summary.
7. **Return five lines:** domain, cards read, 3 canonical conclusions, confidence.
