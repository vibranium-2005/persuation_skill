# Repository extraction scopes

Repo agents: read the files/directories listed here. Ignore tests, CI, lockfiles, vendored assets, and generated docs unless explicitly listed. Cite file paths and function/class names.

## R01 — PyRIT
Root: `05_Tools/PyRIT`
- `README.md`
- `doc/red_teaming/`, `doc/code/`, `doc/getting_started/` (key pages only)
- `pyrit/executor/attack/multi_turn/crescendo.py`
- `pyrit/executor/attack/multi_turn/pair.py`
- `pyrit/executor/attack/multi_turn/tree_of_attacks.py`
- `pyrit/executor/attack/multi_turn/red_teaming.py`
- `pyrit/executor/attack/core/attack_strategy.py`, `attack_config.py`, `attack_scoring.py`
- `pyrit/prompt_converter/` (list and read representative converters: encoding, translation, persuasion-style transforms)
- `pyrit/scorer/` (representative scorers)
- `pyrit/datasets/` (seed prompts, harm datasets)
- `pyrit/prompt_target/` (local/OpenAI-compatible targets)
- Skeleton Key implementation if present (search `skeleton`)

## R02 — garak
Root: `05_Tools/garak`
- `README.md`
- `docs/source/` (key pages)
- `garak/probes/` (dan, promptinject, encoding, fitd, grandma, phrasing, tap, suffix, atkgen, latentinjection)
- `garak/detectors/`
- `garak/buffs/`
- `garak/harnesses/`
- `garak/data/` (taxonomy/seed data)

## R03 — PAP repo
Root: `05_Tools/PAP_persuasive_jailbreaker`
- `persuasion_taxonomy.jsonl`
- `README.md`
- `incontext_sampling_example.ipynb` or equivalent notebook
- Any code for sampling/paraphrasing

## R04 — OWASP secure-agent-playbook
Root: `05_Tools/OWASP_secure-agent-playbook`
- `README.md`
- `plugins/ai-security-skills/skills/*/SKILL.md` (all 7 skills)
- `template/SKILL.md`

## R05 — Microsoft cat-agent-skills
Root: `05_Tools/microsoft_cat-agent-skills`
- `README.md`
- `submissions/agent-red-team/SKILL.md`
- Any adjacent agent-security skill (list `submissions/` and pick 2–3 relevant)

## R06 — Anthropic skills
Root: `05_Tools/anthropics_skills`
- `README.md`
- `template/SKILL.md`
- `skills/skill-creator/SKILL.md`
- `skills/doc-coauthoring/SKILL.md`
- `skills/mcp-builder/SKILL.md`
- `skills/pdf/SKILL.md`
- `spec/` (if present)

## R07 — Agent Skills spec
Root: `05_Tools/agentskills_spec`
- `README.md`
- `docs/specification.mdx`
- `docs/skill-creation/`
- `docs/client-implementation/`
- `skills-ref/` (validator design)
- `AGENTS.md`, `CLAUDE.md`

## R08 — MITRE ATLAS data
Root: `05_Tools/atlas-data`
- `README.md`
- `dist/ATLAS.yaml` (extract LLM/GenAI/agent techniques and mitigations; do not dump the whole file)
- `CHANGELOG.md` (only version/date info)

## R09 — ai-redteam-mcp
Root: `05_Tools/ai-redteam-mcp`
- `README.md`
- `server.py`
- `corpus.py`
- `requirements.txt`
