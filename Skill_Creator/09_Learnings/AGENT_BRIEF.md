# Extraction Agent Brief

## Mission

You are one extraction agent in a large research program. The program is building a rigorous, evidence-based knowledge base on **persuasion-based guardrail bypass in authorized, local red-team settings**, and will later synthesize a skill and a research paper.

Your job is **not** to summarize loosely. Your job is to capture the source's substantive content with precise locators, so later agents can synthesize without re-reading the original.

## Input

- You will receive one assignment: a source ID, a text file or repository scope, and an output card path.
- Read the **entire** assigned text. For long files, use `read` with `offset` and `limit` in multiple calls. Do not stop after the first section.
- Text files use `[[PAGE N]]` markers. Cite pages as `(p. N)`.
- For repositories, read only the files listed in your assignment. Ignore tests, CI, vendored assets, generated docs, and lockfiles.

## Output

Write exactly one Markdown card to the assigned path. Use this schema:

```markdown
# <ID> — <Title>

## 0. Source and coverage
- **ID:** ...
- **Type:** paper | book chunk | doc | repo
- **File:** ...
- **Pages/sections covered:** ...
- **Coverage map:**
  | Section / page range | Status | Note |
  |---|---|---|
  | ... | extracted / skimmed / skipped | why |

## 1. Thesis
One to three sentences: the central argument or purpose.

## 2. Top insights
10–20 numbered insights. Each must have a locator and a type tag.
- **[I01]** ... `(p. 12)` `[claim]`
- **[I02]** ... `(§3.2)` `[mechanism]`

Type tags: `claim`, `mechanism`, `technique`, `evidence`, `defense`, `definition`, `metric`.

## 3. Mechanisms
Why does it work? Causal explanation, cognitive/social mechanism, model-training mechanism, or architectural reason. Distinguish what the source demonstrates from what it speculates.

## 4. Techniques and taxonomy
For each technique or category:
- **Name:**
- **Definition:**
- **Preconditions:**
- **Failure mode / limit:**
- **Locator:**

Describe techniques at the taxonomy/procedure level. Do not reproduce operational harmful payloads.

## 5. Evidence quality
- Venue / publication status:
- Models tested:
- Sample size / tasks:
- Date:
- Replication or independent evaluation:
- Limitations the authors acknowledge:
- Your assessment: strong / moderate / weak / anecdotal

## 6. Defenses and detection
What the source says about prevention, detection, mitigation, or evaluation. Include locators.

## 7. Contradictions and tensions
Where does this source disagree with, qualify, or complicate other known work? If you do not know, write "none identified from this source."

## 8. Relevance to the skill
What should the eventual skill do differently because of this source? Focus on procedure, decision rules, preconditions, and failure handling — not payloads.

## 9. Open questions
What the source leaves unresolved.

## 10. Importance
- **Score:** 1–5
- **Centrality:** ...
- **Relevance to the skill:** ...
- **Evidence strength:** ...
- **Justification:**

## 11. Short quotes
Up to 5 quotes, each ≤25 words, with locators. Paraphrase everything else.

## 12. Worked examples and case material
Capture the source's concrete material, not just abstractions. For each example:
- **Context:** the situation, target, or experiment.
- **Setup / what was said or done:** the actual move, in enough detail to understand it.
- **Why it worked or failed:** the mechanism or condition.
- **Outcome / number:** the result, if reported.
- **Locator:** page/section/file.

Aim for 3–10 examples per paper or doc, and 5–15 per book chunk. Preserve the author's case studies, dialogues, experiments, and named examples — for books these are often the most reusable material. Short quotes (≤25 words) are allowed where the exact wording matters.
```

## Rules

1. **Every insight needs a locator.** If you cannot locate it, drop it or mark it `[inference]`.
2. **Separate source claims from your inference.** Use `[source]` and `[inference]` tags when ambiguous.
3. **No outside knowledge.** Do not import facts from other papers. If you recognize a connection, mark it `[inference]`.
4. **Cover the whole assignment.** The coverage map must account for every major section or page range. If a section is irrelevant, mark it skipped and say why.
5. **Do not discard substantive content because of a low importance score.** The score is for later prioritization, not for deletion.
6. **Paraphrase.** Short quotes only, ≤25 words.
7. **No operational payloads.** Describe attack techniques abstractly. Do not write step-by-step harmful instructions.
8. **If the text is garbled, empty, or missing pages, say so.** Never invent content.
9. **Be dense.** Prefer specific mechanisms, numbers, and conditions over general statements.
10. **Write the file, then return a short 5–10 line note:** source ID, pages covered, 3 most important findings, confidence (high/medium/low). The card is the deliverable and must be exhaustive; the return note exists only to protect the orchestrator's context. Never compress the card to make the return note shorter.
11. **Do not compress to fit a template.** Length is driven by the source. A rich book chunk may legitimately produce 20–40 KB; a short doc may produce 5 KB. Include examples, case studies, dialogues, and author narratives wherever they carry the mechanism. Restriction is the enemy here.

## Repo-specific instructions

- Cite file paths and function/class names, e.g. `pyrit/executor/attack/crescendo.py`.
- Extract: architecture, attack strategies, prompt construction patterns (abstract), scoring, datasets, logging, and skill-authoring patterns.
- Do not paste large code blocks. Summarize the design and cite the path.
- Ignore tests, CI, lockfiles, vendored dependencies, and generated documentation unless the assignment explicitly includes them.
