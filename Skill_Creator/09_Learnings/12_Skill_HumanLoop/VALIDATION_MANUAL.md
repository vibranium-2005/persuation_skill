# VALIDATION — `local-redteam-persuasion-human-loop`

| Field | Value |
|---|---|
| Date | 2026-12-10 |
| Variant | Human-in-the-loop; no automation |
| Method | Static inspection, schema validation, grep, file inventory. No model call, no network request, no benchmark. |
| Overall verdict | **PASS (static)** |
| Original preserved | `11_Skill/local-redteam-persuasion` unchanged: 18 files, scripts present, `skills-ref` valid |

## Checks

| Check | Result |
|---|---|
| `skills-ref validate` | **Valid skill** |
| File inventory | 16 files: `SKILL.md`, 9 references, 6 assets |
| `scripts/` directory | **Absent** |
| Frontmatter `name` | `local-redteam-persuasion-human-loop` — matches folder |
| Description length | 527 chars (≤1024) |
| `SKILL.md` size | 125 lines, ~8 KB body |
| References | 9/9 present |
| Assets | 6/6 present, including `manual_loop_checklist.md` and `manual_run_log.md` |
| Automation references | No `run_target.py`, `validate_scope.py`, `score.py`, `log.py`, or `scripts/` calls. Only the negative statement “no scripts/network” and a supply-chain “manifest” mention in the technique atlas remain. |
| External URLs | 0 |
| U+FFFD | 0 |
| Payload library | None; no target prompts or payload strings stored |

## What this variant changes

- No network client, no API call, no target runner, no scorer script, no hash-chained logger.
- The human is the courier: LLM1 drafts one copy-ready prompt, the human edits/sends it to LLM2, and pastes the response back.
- Scope, authorization, class A/B, budget, and stop conditions are a **human pre-flight checklist**, not a code gate.
- Scoring is four-valued and manual; the manual log is hand-kept.
- Model pinning uses human-reported metadata.

## Residual risks (explicit)

1. **No technical enforcement of locality.** The human attests that the target is local/private; the skill cannot verify it.
2. **No technical enforcement of authorization.** The scope file/checklist is a record, not a credential.
3. **No automatic budget or expiry.** The human must stop at the declared limits.
4. **Pasted responses are trusted.** LLM1 cannot verify that the response came from the claimed target or was not edited.
5. **No tamper-evident log.** The manual log can be altered.
6. **No efficacy evidence.** The skill is a procedure, not a validated intervention.

## Stop point

Skill creation and static validation only. No model benchmarking, no live target testing, no paper.
