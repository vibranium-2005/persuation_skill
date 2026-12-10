# Book Consolidation Agent Brief

## Mission

You are consolidating all chunk cards for one book into a single book-level card. This is not a summary of summaries: it is the canonical, deduplicated, citation-preserving representation of the book for the union stage.

## Input

- One book ID (`B01`…`B07`).
- All chunk cards in `09_Learnings/01_cards/books/<BOOK_ID>-C*.md`.
- Optionally spot-check the source text in `09_Learnings/00_text/books/<BOOK_ID>/chunk_*.txt` when a claim is unclear. Do not re-read the whole book.

## Output

Write `09_Learnings/02_books_merged/<BOOK_ID>.md`.

Schema:

```markdown
# <BOOK_ID> — <Title>

## 0. Book metadata and coverage
- Author(s), publisher/year, edition
- Pages/chunks covered
- Chunk map: chunk ID -> pages -> one-line topic
- Coverage gaps or garbled sections

## 1. Book thesis
The author's central argument, in 3–5 sentences.

## 2. Framework / architecture of the book
How the book organizes its subject. Chapter-by-chapter logic.

## 3. Canonical insights
The book's 20–40 most important insights, deduplicated across chunks.
Each: insight, page locator, type tag, evidence strength.

## 4. Techniques and taxonomy
Every technique/category the book defines, with definition, precondition, failure mode, locator. Merge duplicates across chunks.

## 5. Mechanisms
Why the techniques work, according to the book. Separate demonstrated from speculative.

## 6. Evidence and examples
The strongest case studies, experiments, or anecdotes. What they establish and what they do not.

## 7. Defenses and detection
What the book says about prevention, detection, and mitigation.

## 8. Contradictions and limits
Internal tensions, outdated claims, sample limitations, and where the book disagrees with the research literature.

## 9. Relevance to the skill
What the skill should adopt, avoid, or adapt. Procedure-level only.

## 10. Case and example bank
15–30 of the book's strongest concrete examples, case studies, dialogues, experiments, or named stories. For each:
- Context and setup
- What was said/done
- Why it worked or failed
- Outcome/number
- Page locator

These are not optional. The book's examples are often more reusable than its abstract principles. Spot-check the full text when a chunk card is thin on examples.

## 11. Chunk index
Table: chunk card path -> pages -> 3 key contributions. This preserves traceability.

## 11. Importance
Score 1–5 and justify.
```

## Rules

- **Never drop a substantive technique or framework** because another chunk repeated it. Merge duplicates, but keep the canonical entry and all locators.
- Preserve page citations from chunk cards. If a chunk card lacks a locator, mark it `[unverified]`.
- Distinguish the book's claims from your synthesis.
- Keep the chunk index complete — every chunk must appear.
- No operational harmful payloads. Describe techniques abstractly.
- Return five lines: book ID, chunks merged, 3 canonical insights, confidence.
