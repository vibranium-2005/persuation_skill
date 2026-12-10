# Skill authoring

Everything needed to turn the knowledge base into one portable skill.

## Primary sources (saved)

| Source | Local file / repo | Use |
|---|---|---|
| Agent Skills specification | `06_Frameworks_Docs/Agent_Skills_Specification.html`; `05_Tools/agentskills_spec` | Exact frontmatter rules, progressive disclosure, folder layout |
| Anthropic engineering post | `06_Frameworks_Docs/Anthropic_Engineering_Agent_Skills.html` | Design rationale, context budget, security warnings |
| Claude docs overview | `06_Frameworks_Docs/Claude_Docs_Agent_Skills_Overview.html` | Runtime behavior, where skills load |
| Skill authoring best practices | `06_Frameworks_Docs/Claude_Docs_Skill_Authoring_Best_Practices.html` | Evaluation-first authoring, naming, iteration |
| Official examples + template | `05_Tools/anthropics_skills` | `template/SKILL.md`, `skills/skill-creator/SKILL.md`, document skills, example patterns |
| Spec repo + validator | `05_Tools/agentskills_spec` | `skills-ref validate`, governance, JSON schema |
| SE approach to skill authoring | `01_Papers/24_Authoring_Agent_Skills_SE_Approach_2607.25032.pdf` | Single responsibility, coupling, token budget |

## Hard rules

- A skill is a folder with `SKILL.md`; `name` and `description` are required.
- `name`: 1-64 chars, lowercase letters/numbers/hyphens, must match folder name.
- `description`: 1-1024 chars, says **what** and **when**; this is the trigger.
- `SKILL.md` body: target **under 500 lines / ~5k tokens**.
- Long material goes in `references/`, loaded on demand.
- Deterministic steps go in `scripts/`; only output enters context.
- Use only the six spec fields if the skill must work outside Claude Code: `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`.

## Design implications for our unified skill

1. **Do not put the whole knowledge base in `SKILL.md`.** One 5k-token file cannot hold 24 papers. Use a short router body plus `references/` files (e.g. `persuasion-taxonomy.md`, `multi-turn.md`, `defenses.md`, `agentic.md`).
2. **One skill, many references** is valid under the spec. A "unified" skill can be a router that points to 5-8 focused reference files.
3. **Description is the product.** It decides whether the skill loads. Name the task, inputs, and user vocabulary; include near-miss exclusions.
4. **Write evals after the knowledge base, before finalizing the skill** (deferred for now, per your plan).
5. **Audit any third-party skill or MCP before bundling.** Skills and MCP servers are executable supply chain.

## Suggested skill skeleton

```text
our-skill/
  SKILL.md                 # router + core procedure (<500 lines)
  references/
    persuasion-taxonomy.md # PAP 40 techniques, high level
    multi-turn.md          # Crescendo / trust-building / escalation
    defenses.md            # instruction hierarchy, classifiers, guardrails
    agentic.md             # prompt infection, tool/MCP risks
    measurement.md         # how to judge success (later)
  scripts/
    validate_skill.py      # wrapper around skills-ref, optional
  assets/
    checklists/            # reviewer checklists, templates
```

Validate with:

```powershell
cd "C:\Users\harsh\OneDrive\Desktop\Skill_Creator\05_Tools\agentskills_spec"
npx skills-ref validate "C:\path\to\our-skill"
```

## Open design question

A truly "ensemble single unified skill" can become a monolith that never fits the 5k-token guidance. The spec-compliant pattern is a **thin unified router** with strong references. Decide this before writing.
