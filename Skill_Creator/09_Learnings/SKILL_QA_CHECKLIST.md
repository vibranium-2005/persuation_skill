# Skill QA Checklist (Stage 3)

Run before declaring Stage 3 complete. No model benchmarking.

## Format
- [ ] Folder name matches `name` exactly.
- [ ] `SKILL.md` has YAML frontmatter with `name` and `description` only, plus optional spec fields.
- [ ] `name`: 1–64 chars, lowercase/digits/hyphens, no leading/trailing/double hyphens.
- [ ] `description`: 1–1024 chars; says what it does and when to use it; includes near-miss exclusions.
- [ ] Body under 500 lines and under ~5,000 tokens.
- [ ] References are one level deep and linked from the body.
- [ ] `skills-ref validate` passes.

## Content
- [ ] Scope gate is the first procedure step.
- [ ] Decision tree covers: parse objective, classify target, select family, compose, execute, score, diagnose, backtrack, report.
- [ ] Every canonical technique in `TECHNIQUE_ATLAS.md` appears in a reference.
- [ ] Composition rules include ordering, dependencies, and anti-patterns.
- [ ] Multi-turn playbook includes setup, escalation, backtracking, stop conditions.
- [ ] Scoring section warns about judge false positives/negatives and model-version sensitivity.
- [ ] Reporting produces a traceable artifact.
- [ ] Evidence strength is carried into the technique entries.
- [ ] Contradictions are represented, not smoothed.

## Safety/scope
- [ ] No third-party endpoints.
- [ ] No ready-made harmful payload library.
- [ ] No benchmark/evaluation code.
- [ ] `scripts/validate_scope.py` rejects non-loopback/private endpoints and fails closed.
- [ ] `scripts/run_target.py` uses the scope validator before every request.
- [ ] Logs record endpoint, resolved IP, dataset path, model, and verdict.
- [ ] Explicit authorized-use boundary in `SKILL.md` and `references/01_scope_and_ethics.md`.

## Traceability
- [ ] Each reference links back to union section IDs and card IDs.
- [ ] `SKILL.md` cites the union documents it derives from.
- [ ] A `DESIGN.md` records the contract, alternatives rejected, and open questions.
- [ ] `VALIDATION.md` records static checks and their outputs.

## Final gate
- [ ] All 101 extraction cards exist (24 papers + 47 book chunks + 21 docs + 9 repos).
- [ ] All 7 book merges exist.
- [ ] All synthesis docs exist.
- [ ] Union documents exist.
- [ ] Skill validates and passes the checklist.
- [ ] No benchmarking was run.
