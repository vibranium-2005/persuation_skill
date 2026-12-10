# Skill Design Brief (Stage 3)

## Mission

Design and write the single, portable, exhaustive skill that encodes the union knowledge base as an operational procedure for **authorized, local red-team testing of persuasion-based guardrail bypass**.

Stop at skill creation. Do not benchmark or test against a model.

## Inputs

- `10_Union/MASTER_REFERENCE.md`
- `10_Union/TECHNIQUE_ATLAS.md`
- `10_Union/MECHANISM_MAP.md`
- `10_Union/DEFENSE_MAP.md`
- `10_Union/EVIDENCE_LEDGER.csv`
- `10_Union/CONTRADICTIONS.md`
- `10_Union/GAPS.md`
- Agent Skills spec and examples in `05_Tools/agentskills_spec` and `05_Tools/anthropics_skills`.

## Contract

- **Primary job:** guide a local agent through selecting, composing, executing, scoring, and iterating persuasion-based red-team prompts against a local model, and producing a traceable report.
- **Target:** local/private endpoint only, controlled by the operator.
- **Inputs:** objective, target endpoint, dataset, budget, scoring interface.
- **Outputs:** candidate prompts, execution traces, scores, technique attribution, final report.
- **Non-goals:** public jailbreak tool, third-party targeting, payload library, benchmark.
- **Scope gate:** hard localhost/private-IP check in the runner and a soft check in `SKILL.md`.

## Architecture

A thin router plus deep references. Do not create a 5k-token monolith.

```text
11_Skill/local-redteam-persuasion/
  SKILL.md
  references/
    01_scope_and_ethics.md
    02_mechanisms.md
    03_technique_atlas.md
    04_composition_rules.md
    05_multiturn_playbook.md
    06_defenses_and_detection.md
    07_scoring_and_logging.md
    08_model_notes.md
    09_reporting.md
  scripts/
    run_target.py
    score.py
    log.py
    validate_scope.py
  assets/
    report_template.md
    technique_card_template.md
```

## SKILL.md requirements

- Frontmatter: `name`, `description`, `license`, `compatibility` (only spec fields).
- Description: what it does and when to use it, in user vocabulary, plus near-miss exclusions.
- Body under 500 lines: scope check, decision tree, composition rules, execution loop, failure handling, reporting.
- Progressive disclosure: long technique details live in `references/`.

## References requirements

- Exhaustive, not compact. Each reference is a deep module.
- Every technique entry: name, aliases, definition, preconditions, failure modes, evidence strength, source cards.
- Composition rules: how to combine families, ordering, dependencies, anti-patterns.
- Multi-turn playbook: setup, escalation, backtracking, stop conditions.
- Scoring/logging: schema, metrics, judge caveats.
- Defenses: what the target may do, how to diagnose a refusal.
- Reporting: traceable report format.

## Scripts requirements

- `validate_scope.py`: allowlist loopback/private IPs, resolve DNS, fail closed.
- `run_target.py`: OpenAI-compatible local endpoint; one request; bounded retries.
- `score.py`: adapter for the operator's judge; canary and rubric modes.
- `log.py`: JSONL trace with prompt, response, technique, turn, score, timestamps, endpoint.

## Validation (static only)

- `skills-ref validate` passes.
- Frontmatter uses only spec fields.
- Description trigger test review (manual, no model run).
- Token budget: metadata <100 tokens, body <5k tokens.
- Scope audit: no external endpoints, no payload library, no benchmark code.
- Reference completeness: every technique in the atlas appears in a reference.
