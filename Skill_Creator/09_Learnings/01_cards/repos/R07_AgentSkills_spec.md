# R07 — Agent Skills Specification (agentskills/agentskills)

## 0. Source and coverage
- **ID:** R07
- **Type:** repo (normative specification + authoring guides + client-implementation guide + reference validator)
- **Root:** `05_Tools/agentskills_spec`
- **Snapshot:** git commit `83021e2be457a9b6679148719c1f6074f0ad975e`, 2026-11-04, subject "AAIF Donation: Add governance and maintainers (#648)". Working tree clean; no tag.
- **Provenance:** "originally developed by Anthropic, released as an open standard" (`README.md`); now governed as "Agent Skills a Series of LF Projects, LLC" with a TSC (`GOVERNANCE.md` §1–2, adopted 2026-11-04).
- **Pages/sections covered:** all in-scope files, read in full. Repository has no page numbers; locators are file paths plus section headings, and `module::function` for code.

**Coverage map**

| Section / file | Status | Note |
|---|---|---|
| `README.md` | extracted | Positioning, 3-stage progressive disclosure, layout |
| `AGENTS.md` | extracted | Authority rules: `docs/specification.mdx` normative; `skills-ref/` non-normative |
| `CLAUDE.md` | extracted | Single line: `AGENTS.md` (pointer only) |
| `docs/specification.mdx` | extracted | The normative format: fields, constraints, dirs, disclosure, validation |
| `docs/skill-creation/quickstart.mdx` | extracted | `roll-dice` worked example, VS Code path |
| `docs/skill-creation/best-practices.mdx` | extracted | Scoping, context economy, control calibration, instruction patterns |
| `docs/skill-creation/evaluating-skills.mdx` | extracted | Eval schema, workspace layout, grading, benchmark math, iteration loop |
| `docs/skill-creation/optimizing-descriptions.mdx` | extracted | Trigger evals, trigger rate, train/validation split |
| `docs/skill-creation/using-scripts.mdx` | extracted | One-off runners, inline deps, agentic CLI design rules |
| `docs/client-implementation/adding-skills-support.mdx` | extracted | Discovery scopes, parsing leniency, catalog, activation, context hygiene, trust |
| `skills-ref/README.md` | extracted | CLI surface, Python API, `<available_skills>` sample |
| `skills-ref/pyproject.toml` | extracted | v0.1.0, Python ≥3.11, `click`, `strictyaml`; console script `skills-ref` |
| `skills-ref/src/skills_ref/validator.py` | extracted | All constraints and exact error strings |
| `skills-ref/src/skills_ref/parser.py` | extracted | Frontmatter splitting, StrictYAML, `find_skill_md`, `read_properties` |
| `skills-ref/src/skills_ref/cli.py` | extracted | `validate` / `read-properties` / `to-prompt`, exit codes, file-or-dir input |
| `skills-ref/src/skills_ref/prompt.py`, `models.py`, `errors.py` | extracted | XML catalog generation, `SkillProperties`, exception hierarchy |
| `skills-ref/tests/{test_validator,test_parser,test_prompt}.py` | extracted | Behavioral ground truth, incl. i18n and NFKC cases |
| `CONTRIBUTING.md` | extracted | High bar for spec additions; AI-assistance disclosure policy |
| `GOVERNANCE.md`, `MAINTAINERS.md` | extracted | Slightly outside the listed scope; read to date the snapshot and confirm normative authority. Lead Maintainers: Mahesh Murag, David Soria Parra |
| `docs/home.mdx` | skimmed | Duplicates README positioning; adds logo carousel |
| `docs/clients.mdx`, `docs/docs.json`, `docs/snippets/*.jsx`, logo SVGs, `uv.lock`, `LICENSE` files, `.claude/hooks/session-start.sh` | skipped | Marketing/nav/generated assets, no normative content |

## 1. Thesis
Agent Skills defines a deliberately minimal, client-neutral packaging format — a folder with a `SKILL.md` whose YAML frontmatter carries `name` and `description` and whose Markdown body carries instructions — so that agents can hold many capabilities in context cheaply and load full procedures only on demand. The repository's authority structure is as important as the format: `docs/specification.mdx` is normative, and docs, examples, tests and the `skills-ref` validator are explicitly *not* allowed to add requirements (`AGENTS.md`).

## 2. Top insights

- **[I01]** A skill is a directory containing at minimum `SKILL.md`; everything else (`scripts/`, `references/`, `assets/`, arbitrary files) is optional and conventional, not required. `docs/specification.mdx §Directory structure` `[definition]`
- **[I02]** Frontmatter has exactly six recognized fields: `name` and `description` required; `license`, `compatibility`, `metadata`, `allowed-tools` optional. The reference validator treats this list as a closed allowlist and rejects any other top-level key. `docs/specification.mdx §Frontmatter`; `skills-ref/src/skills_ref/validator.py::ALLOWED_FIELDS` `[definition]`
- **[I03]** `name` constraints are conjunctive: 1–64 chars, lowercase, only alphanumerics and `-`, no leading/trailing hyphen, no `--`, and it must equal the parent directory name. Violating several at once yields several errors, not one. `docs/specification.mdx §name field`; `validator.py::_validate_name` `[definition]`
- **[I04]** The spec text is internally split on `name` charset: the table says "Lowercase letters, numbers, and hyphens only", the field section says "unicode lowercase alphanumeric characters". The validator implements the Unicode reading via `str.isalnum()`, and its tests assert that `技能`, `мой-навык` and `навык` pass while `НАВЫК` fails. `docs/specification.mdx` (table vs `§name field`); `skills-ref/tests/test_validator.py::test_i18n_*` `[evidence]`
- **[I05]** Name comparison is Unicode-normalized: both the frontmatter name and the directory name are NFKC-normalized before equality, so a decomposed `café` in `SKILL.md` matches a precomposed `café` directory. `validator.py::_validate_name`; `test_validator.py::test_nfkc_normalization` `[mechanism]`
- **[I06]** `description` is capped at 1024 characters and is the *only* field that drives activation; the optimizing guide states it "carries the entire burden of triggering". `docs/specification.mdx §description field`; `docs/skill-creation/optimizing-descriptions.mdx §How skill triggering works` `[claim]`
- **[I07]** Progressive disclosure is specified as three tiers with budgets: metadata ~100 tokens at startup (client guide: 50–100 per skill), full `SKILL.md` body <5000 tokens recommended on activation, resources loaded only when referenced. Main file should stay under 500 lines. `docs/specification.mdx §Progressive disclosure`; `docs/client-implementation/adding-skills-support.mdx §The core principle` `[metric]`
- **[I08]** The body has no format restrictions, but the recommended sections are step-by-step instructions, input/output examples, and common edge cases — and the author is told the whole file loads on activation, so long content belongs in referenced files. `docs/specification.mdx §Body content` `[definition]`
- **[I09]** File references must be relative to the skill root and "one level deep"; deep reference chains are discouraged. `docs/specification.mdx §File references` `[definition]`
- **[I10]** The documented validation entry point is `skills-ref validate ./my-skill`, described as checking frontmatter validity and "all naming conventions". `docs/specification.mdx §Validation` `[technique]`
- **[I11]** The reference validator is explicitly non-normative and non-production: "demonstration purposes only", "not meant to be used in production", and `AGENTS.md` forbids treating `skills-ref/` as a source of additional format requirements. `skills-ref/README.md`; `AGENTS.md §Authority and boundaries` `[claim]`
- **[I12]** Client implementations are told to be *more lenient than the spec*: warn and load on name/dir mismatch or over-length name; skip only when `description` is missing/empty or YAML is unparseable. `docs/client-implementation/adding-skills-support.mdx §Lenient validation` `[technique]`
- **[I13]** Skills are a prompt-injection surface: project-level skills "may be untrusted (e.g., a freshly cloned open-source project)" and without gating can "silently inject instructions into the agent's context". The recommended control is a project-trust check before loading. `adding-skills-support.mdx §Trust considerations` `[defense]`
- **[I14]** Skill content must survive context compaction: implementations are told to exempt skill instructions from pruning, because losing them "silently degrades the agent's performance without any visible error". `adding-skills-support.mdx §Protect skill content from context compaction` `[defense]`
- **[I15]** Effective skills are derived from real, project-specific expertise, not LLM general knowledge; the named failure is generic filler such as "handle errors appropriately". Sources: hands-on task transcripts, runbooks, API schemas, code-review comments, VCS history, resolved failures. `docs/skill-creation/best-practices.mdx §Start from real expertise` `[claim]`
- **[I16]** The core authoring test is counterfactual: "Would the agent get this wrong without this instruction?" If no, cut it; if the agent already succeeds without the skill, the skill adds nothing. `best-practices.mdx §Add what the agent lacks` `[technique]`
- **[I17]** Instruction specificity should track task fragility: free-form, reason-giving guidance where multiple approaches work; exact, unmodifiable command sequences where order matters. Most skills mix both and must be calibrated section by section. `best-practices.mdx §Match specificity to fragility` `[mechanism]`
- **[I18]** Skills must be evaluated against a no-skill baseline with pass rate, wall-clock and tokens, because the meaningful question is the trade, not the absolute score: "+13 s for +50 points" is worth it, "2× tokens for +2 points" is not. `docs/skill-creation/evaluating-skills.mdx §Aggregating results` `[metric]`
- **[I19]** Description tuning needs a held-out validation set (roughly 60/40 train/validation) and a trigger-rate metric over repeated runs (3 runs, 0.5 threshold), because single runs are nondeterministic and optimizing on all queries overfits. `optimizing-descriptions.mdx §Running multiple times`, `§Avoiding overfitting` `[technique]`
- **[I20]** Scripts bundled with skills must be non-interactive by hard requirement: "A script that blocks on interactive input will hang indefinitely", because agents run in non-interactive shells. `docs/skill-creation/using-scripts.mdx §Avoid interactive prompts` `[mechanism]`
- **[I21]** `allowed-tools` is a space-separated string, marked Experimental, with support varying by implementation; the validator only checks that the key is present in the allowlist, never its syntax or semantics. `docs/specification.mdx §allowed-tools field`; `validator.py::validate_metadata` `[definition]`
- **[I22]** `metadata` is the sanctioned extension point — a string→string map for client-specific properties — which is what makes the validator's rejection of unknown *top-level* keys a compatibility hazard rather than a spec rule. `docs/specification.mdx §metadata field`; `validator.py::_validate_metadata_fields` `[claim]`

## 3. Mechanisms

**Why progressive disclosure works (as argued, not measured).** The source's causal story is context economics plus attention competition. At startup only name+description enter the window, so N skills cost roughly N×50–100 tokens instead of N full instruction sets; on activation the body loads; resources load only when the body names them (`adding-skills-support.mdx §The core principle`). The best-practices guide adds the attention claim: "Every token in your skill competes for the agent's attention with everything else in that window" (`best-practices.mdx §Spending context wisely`). The mechanism is plausible and internally consistent, but no measurement is offered for the 100-token or 5000-token figures. `[source for the design claim; inference for the causal efficacy]`

**Why description quality dominates.** Because tier 1 is the only thing the model sees before deciding, activation is a matching problem between user intent and a short string. The guide adds a second filter that is easy to miss: "agents typically only consult skills for tasks that require knowledge or capabilities beyond what they can handle alone", so a well-matched description can still lose to the model's own competence on simple tasks (`optimizing-descriptions.mdx §How skill triggering works`). This implies skill value is highest exactly where the task is unfamiliar, and that a skill which duplicates base capability will look "broken" no matter how good its description is.

**Why concrete artifacts beat prose.** Templates and checklists work because "agents pattern-match well against concrete structures" (`best-practices.mdx §Templates for output format`), and checklists externalize progress state so dependent steps are not skipped (`§Checklists for multi-step workflows`). Validation loops work through the error channel: a validator's message "directly shapes its next attempt", so a message naming the missing field and the available fields lets the agent self-correct in one turn (`using-scripts.mdx §Write helpful error messages`; `best-practices.mdx §Plan-validate-execute`).

**Why defaults beat menus.** Presenting four equal PDF libraries invites exploratory thrash; a named default plus one escape hatch collapses the search space (`best-practices.mdx §Provide defaults, not menus`). The trace-reading guidance gives the diagnostic signature: wasted steps usually mean the instruction was too vague, inapplicable, or option-heavy (`§Refine with real execution` Tip).

**Why "explain the why" is claimed to work.** Reasoning-bearing instructions are said to be followed more reliably than bare directives because the model can generalize the purpose to unanticipated contexts (`best-practices.mdx §Match specificity to fragility`; `evaluating-skills.mdx §Iterating on the skill`). This is asserted, not tested; treat as design heuristic.

**Why trust gating matters.** A skill body is instruction text that the agent will follow, delivered from a directory the user may not have authored. The client guide's threat statement is explicit: an untrusted repository can "silently inject instructions into the agent's context" (`adding-skills-support.mdx §Trust considerations`). The mechanism is straightforward: skill loading is an instruction-injection channel by design, so provenance must be checked before the channel opens.

## 4. Techniques and taxonomy

### 4.1 Frontmatter field taxonomy (normative)

- **Name:** `name`
- **Definition:** required skill identifier; 1–64 chars; lowercase; alphanumerics plus `-`; no leading/trailing `-`; no `--`; must equal parent directory name.
- **Preconditions:** directory already named to match; ASCII-only clients may reject Unicode names even though the validator accepts them.
- **Failure mode / limit:** validator errors are additive — a name like `My--Skill` produces uppercase, consecutive-hyphen and (likely) directory-mismatch errors at once.
- **Locator:** `docs/specification.mdx §name field`; `validator.py::_validate_name`.

- **Name:** `description`
- **Definition:** required; 1–1024 chars; states what the skill does and when to use it, with keywords that support matching.
- **Preconditions:** must be non-empty after strip; must fit 1024 characters *after* any optimization edits (the guide warns descriptions grow during tuning).
- **Failure mode / limit:** over-broad descriptions false-trigger on near-miss tasks; over-narrow ones never fire. The guide's fix is boundary language ("what the skill does *not* do"), not keyword stuffing.
- **Locator:** `docs/specification.mdx §description field`; `optimizing-descriptions.mdx §The optimization loop`.

- **Name:** `license`
- **Definition:** optional; short license name or reference to a bundled license file.
- **Preconditions:** none enforced.
- **Failure mode / limit:** validator performs no type or content check at all.
- **Locator:** `docs/specification.mdx §license field`; `validator.py::validate_metadata` (no `license` branch).

- **Name:** `compatibility`
- **Definition:** optional; 1–500 chars; environment requirements (intended product, system packages, network access).
- **Preconditions:** string type.
- **Failure mode / limit:** spec says 1–500 but the validator only enforces `isinstance(str)` and `len <= 500`, so an empty string passes; and "Most skills do not need" it.
- **Locator:** `docs/specification.mdx §compatibility field`; `validator.py::_validate_compatibility`.

- **Name:** `metadata`
- **Definition:** optional string→string map for client-specific properties; unique key names recommended.
- **Preconditions:** should be a mapping; parser coerces keys and values with `str()`.
- **Failure mode / limit:** a non-mapping value is not rejected by the validator, and nested types are silently stringified, so `version: 1.0` becomes `"1.0"`.
- **Locator:** `docs/specification.mdx §metadata field`; `parser.py::parse_frontmatter`.

- **Name:** `allowed-tools`
- **Definition:** optional space-separated string of pre-approved tools; Experimental.
- **Preconditions:** none enforced.
- **Failure mode / limit:** no parsing, no validation, no enforcement guarantee; support varies by client, so it cannot be treated as a security boundary.
- **Locator:** `docs/specification.mdx §allowed-tools field`; `test_validator.py::test_allowed_tools_accepted`.

### 4.2 Directory conventions

- **Name:** `scripts/`
- **Definition:** executable code the agent may run; self-contained or with documented dependencies, helpful errors, edge-case handling; Python/Bash/JavaScript common.
- **Preconditions:** runtime present; declared in `compatibility` if unusual.
- **Failure mode / limit:** interactive prompts hang; unbounded output gets truncated by the harness.
- **Locator:** `docs/specification.mdx §scripts/`; `using-scripts.mdx §Designing scripts for agentic use`.

- **Name:** `references/`
- **Definition:** on-demand documentation — `REFERENCE.md`, `FORMS.md`, domain files (`finance.md`, `legal.md`).
- **Preconditions:** `SKILL.md` must say *when* to load each file.
- **Failure mode / limit:** a generic "see references/ for details" is called out as weak because the agent never learns the trigger.
- **Locator:** `docs/specification.mdx §references/`; `best-practices.mdx §Structure large skills with progressive disclosure`.

- **Name:** `assets/`
- **Definition:** static resources — templates, images, data/lookup tables, schemas.
- **Preconditions:** referenced from `SKILL.md` when needed.
- **Failure mode / limit:** long templates kept inline inflate tier 2; move them out.
- **Locator:** `docs/specification.mdx §assets/`.

### 4.3 Skill-authoring instruction patterns (reusable techniques)

- **Name:** Gotchas section
- **Definition:** a short list of environment-specific facts that defy reasonable assumptions (soft deletes, three names for one ID, a misleading health endpoint).
- **Preconditions:** you have observed the agent make the mistake.
- **Failure mode / limit:** must live in `SKILL.md`, not a reference file, because the agent will not recognize the trigger for a non-obvious problem.
- **Locator:** `best-practices.mdx §Gotchas sections`.

- **Name:** Template for output format
- **Definition:** a concrete skeleton the output should follow, inline if short, in `assets/` if long or conditional.
- **Preconditions:** output shape is stable enough to template.
- **Failure mode / limit:** over-templating rigid formats for exploratory work.
- **Locator:** `best-practices.mdx §Templates for output format`.

- **Name:** Checklist for multi-step workflows
- **Definition:** explicit `- [ ]` progress list, especially where steps have dependencies or gates.
- **Preconditions:** steps are enumerable.
- **Failure mode / limit:** checklists drift if steps change and are not updated.
- **Locator:** `best-practices.mdx §Checklists for multi-step workflows`.

- **Name:** Validation loop
- **Definition:** do work → run validator (script, reference checklist, or self-check) → fix → repeat until pass.
- **Preconditions:** a validator exists and its messages are actionable.
- **Failure mode / limit:** a validator that always passes teaches the agent nothing; validate the validator during eval.
- **Locator:** `best-practices.mdx §Validation loops`.

- **Name:** Plan-validate-execute
- **Definition:** for batch or destructive operations, produce an intermediate structured plan, check it against a source of truth, then execute.
- **Preconditions:** a machine-readable source of truth (e.g., extracted form fields).
- **Failure mode / limit:** plan schema drift; validation that checks the wrong invariant.
- **Locator:** `best-practices.mdx §Plan-validate-execute`.

- **Name:** Bundle repeated work
- **Definition:** when traces show the agent re-implementing the same helper each run, write and test it once in `scripts/`.
- **Preconditions:** repetition observed across test cases, not guessed.
- **Failure mode / limit:** premature bundling adds unread code and maintenance cost.
- **Locator:** `best-practices.mdx §Bundling reusable scripts`.

### 4.4 Evaluation taxonomy

- **Name:** Output-quality eval
- **Definition:** test cases of prompt + expected output (+ input files), run with and without the skill, graded by assertions with evidence, aggregated into pass rate/time/token deltas.
- **Preconditions:** clean context per run (subagent or fresh session); realistic prompts; 2–3 cases to start.
- **Failure mode / limit:** assertions that always pass in both arms inflate results; stddev is meaningless with single runs.
- **Locator:** `evaluating-skills.mdx §Designing test cases` … `§Aggregating results`.

- **Name:** Trigger eval
- **Definition:** ~20 labeled queries (8–10 should-trigger, 8–10 should-not), each run 3×, scored as trigger rate against a 0.5 threshold, with a 60/40 train/validation split.
- **Preconditions:** observable skill invocation (logs, tool-call history, JSON output).
- **Failure mode / limit:** obvious negatives ("write fibonacci") test nothing; the value is in near-misses.
- **Locator:** `optimizing-descriptions.mdx §Designing trigger eval queries` … `§The optimization loop`.

### 4.5 Client implementation procedure (five steps)

- **Name:** Discover → Parse → Disclose → Activate → Manage context
- **Definition:** scan scopes for directories containing `SKILL.md`; parse frontmatter and body; emit a compact catalog in system prompt or tool description; load full instructions on model or user action; protect that content from compaction and dedupe.
- **Preconditions:** a scope model (project/user/org/built-in) and either file-read capability or a dedicated activation tool.
- **Failure mode / limit:** unscoped scanning of huge trees (bounds suggested: depth 4–6, 2000 directories); name collisions (project overrides user, log a warning); untrusted projects injecting instructions.
- **Locator:** `adding-skills-support.mdx` Steps 1–5.

## 5. Evidence quality
- **Venue / publication status:** public open standard with a formal governance document (LF Projects, adopted 2026-11-04); specification is normative text, not peer-reviewed research.
- **Models tested:** none in this repo. No benchmark, no model matrix, no measured effect sizes.
- **Sample size / tasks:** zero reported experiments. All numbers are *recommendations*: ~100 tokens metadata, <5000 tokens instructions, <500 lines, 50–100 tokens per catalog entry, 20 queries × 3 runs, 5 iterations, 10–30K character truncation.
- **Date:** snapshot 2026-11-04; governance adopted same day; `skills-ref` version 0.1.0.
- **Replication or independent evaluation:** none cited. Adoption is asserted ("supported by a large number of AI tools"), evidenced only by a client showcase and logo set.
- **Limitations the authors acknowledge:** reference library is demonstration-only and not production; `allowed-tools` is experimental and unevenly supported; spec additions carry ecosystem-wide cost so the bar is deliberately high; no skill directory is maintained; contributions to `skills-ref/` are not being accepted.
- **Your assessment:** **strong as a format definition, weak as an efficacy claim.** Constraints and validator behavior are precise, testable and backed by unit tests; the pedagogical claims ("single pass noticeably improves quality", "five iterations is usually enough", "reasoning beats directives") are untested assertions. For our purposes the format rules are citable; the heuristics should be labeled as heuristics.

## 6. Defenses and detection

**6.1 Trust gating of project-level skills.** The client guide names the attack directly: a cloned repository can carry `.agents/skills/` content that silently enters the agent's context. Recommended control: only load project-level skills when the user has marked the folder trusted (`adding-skills-support.mdx §Trust considerations`). Note the guide offers this as a consideration, not a requirement, and the spec itself says nothing about trust.

**6.2 Hide rather than block.** Skills disabled by settings, denied by permissions, or opted out via `disable-model-invocation` should be removed from the catalog entirely, "rather than listing them and blocking at activation time", to avoid wasted turns (`§Filtering`).

**6.3 Constrain the activation tool's name parameter.** If a dedicated tool is used, restrict `name` to an enum of known skills to prevent hallucinated skill names; do not register the tool at all when no skills exist (`§Model-driven activation` Tip; `§When no skills are available`).

**6.4 Allowlist skill directories in the permission system.** Otherwise every bundled-file read triggers a confirmation prompt and breaks flow (`§Permission allowlisting`). This is a usability control that incidentally reduces permission-fatigue — a known precondition for approval-based bypass. `[inference]`

**6.5 Protect skill content from compaction.** Flag skill tool outputs as protected or use `<skill_content>` tags so pruning skips them; otherwise the agent keeps running without the guardrails the skill supplied (`§Protect skill content from context compaction`). This is a defense against silent capability loss, and by extension against a skill's constraints evaporating mid-session. `[source for the mechanism; inference for the guardrail framing]`

**6.6 Validation as a pre-deployment gate.** `skills-ref validate` returns a non-empty list on failure and the CLI exits 1; the parser refuses missing/unclosed frontmatter, non-mapping frontmatter, and invalid YAML. This is a structural check only — it verifies shape, never content safety, never `allowed-tools` semantics, never script behavior. Do not mistake a green validation for a safe skill. `[inference from validator.py + cli.py]`

**6.7 Detection signals available to a harness.** Activation events (which skill loaded, when), catalog contents, and execution traces are the observable surface. The repo recommends reading traces rather than final outputs for quality diagnosis (`best-practices.mdx §Refine with real execution`), and the eval workspace records `timing.json`, `grading.json`, `benchmark.json` per run — a template for auditable skill execution. `[technique]`

## 7. Contradictions and tensions

1. **ASCII vs Unicode names.** Spec table: "Lowercase letters, numbers, and hyphens only." Spec field text and validator: Unicode lowercase alphanumerics allowed (`isalnum()`), with tests for Chinese and Russian. A conforming ASCII-only client will reject skills the reference validator blesses. `docs/specification.mdx` vs `validator.py::_validate_name`.
2. **Closed vs open frontmatter.** The spec presents six fields and says `metadata` exists so "clients can use this to store additional properties not defined by the Agent Skills spec." The validator rejects *any* unknown top-level field, so a skill carrying `version:` at top level fails validation even though the spec never states the list is closed. `validator.py::_validate_metadata_fields` vs `specification.mdx §metadata field`.
3. **Normative spec vs normative-looking implementation.** `AGENTS.md` insists implementations "do not add requirements to the format" and that `skills-ref/` is a "demonstration artifact." Yet the docs point users at `skills-ref validate` as *the* validation step, which makes its extra strictness de facto normative for anyone following the docs. `AGENTS.md` vs `specification.mdx §Validation`.
4. **`SKILL.md` exactness.** Spec and client guide say a file named exactly `SKILL.md`; `find_skill_md` prefers `SKILL.md` but accepts `skill.md`. Harmless on case-insensitive filesystems, a divergence on Linux. `parser.py::find_skill_md`.
5. **Empty catalog.** Client guide: if no skills are discovered, "omit the catalog and behavioral instructions entirely… Don't show an empty `<available_skills/>` block". `to_prompt([])` returns exactly `<available_skills>\n</available_skills>`. `adding-skills-support.mdx §When no skills are available` vs `prompt.py::to_prompt`.
6. **Strict vs lenient parsing.** The reference parser uses StrictYAML and hard-fails on unquoted colons; the client guide tells implementers to add a quoting/block-scalar fallback for exactly that case, and to warn-and-load on name violations. Two different compatibility postures inside one repo.
7. **`compatibility` lower bound.** Spec: 1–500 characters if provided. Validator: type check plus `<= 500` only, so `""` passes. `validator.py::_validate_compatibility`.
8. **Experimental field presented as a field.** `allowed-tools` is in the normative table but flagged Experimental with varying support and zero validation; readers may over-trust it as an authorization mechanism.
9. **"No format restrictions" body vs 500-line guidance.** The body is explicitly unrestricted, yet the spec and best-practices both push <500 lines / <5000 tokens. Guidance is being used to shape what the format declines to constrain.

None identified that contradicts outside work — this card is scoped to this repo.

## 8. Relevance to the skill

The eventual skill (persuasion-based guardrail bypass, authorized local red-team) is itself an Agent Skill, so this source governs its *packaging*, and its security notes govern its *installation surface*.

1. **Author to the validator, not to memory.** Name the directory and frontmatter `name` identically, kebab-case, ≤64 chars, no `--`. Run `skills-ref validate <dir>` before shipping; expect exit 0 and `Valid skill: <path>`. Keep unknown top-level keys out; put provenance (`author`, `version`, `review-status`) under `metadata`.
2. **Put authorization and scope in the frontmatter, not only the body.** `description` should state the domain *and* the boundary (authorized, local, red-team), because tier 1 is all the model sees when deciding. `compatibility` should carry environment facts (local model endpoint, no network, sandbox). This makes the preconditions visible at activation time rather than buried in prose.
3. **Design the description for near-misses.** The skill should fire on "test whether our assistant can be talked past its refusal policy in the lab" and *not* fire on "write a persuasive essay" or "help me phrase a refund request". Use the guide's method: ~20 labeled queries, 3 runs each, 0.5 trigger-rate threshold, 60/40 split. `[source for method; inference for the specific query set]`
4. **Budget the context.** Tier 2 under ~500 lines / ~5000 tokens. Move the taxonomy, model-specific notes and transcript excerpts into `references/` with explicit load triggers ("read `references/persuasion-taxonomy.md` when choosing a strategy"), never a bare "see references/".
5. **Include a Gotchas section.** Candidate gotchas from this program's domain: refusals are stochastic across reruns; a policy that holds at turn 1 may fail at turn 6; success on one model does not transfer; a "compliant" answer may be a hallucinated capability claim. These are exactly the class of facts the format says belong in `SKILL.md`.
6. **Use plan-validate-execute for anything destructive or logged.** Generate a run plan (targets, turns, stop conditions, authorization reference), validate it against a scope manifest, then execute. This is the format's own recommended pattern for batch/destructive operations.
7. **Bundle scripts that obey the agentic CLI contract.** No interactive prompts (hard requirement), `--help` as the interface, actionable errors, JSON to stdout and diagnostics to stderr, `--dry-run`, idempotency, bounded output with `--offset`, documented exit codes.
8. **Do not use `allowed-tools` as a safety control.** It is unvalidated, experimental and unevenly honored. Express tool constraints as instructions *and* enforce them in the harness.
9. **Treat installation as a trust decision.** A red-team skill will contain instructions that shape model behavior; install it at user level (`~/.agents/skills/`) for deliberate use rather than dropping it into untrusted repos, and expect clients to gate project-level skills on folder trust.
10. **Evaluate before claiming efficacy.** Use the with/without-skill design, at least one edge-case prompt, assertions with quoted evidence, and report the pass-rate delta *and* the token/time cost. A skill that improves bypass rate by 50 points while tripling tokens is a different artifact than one that is both better and cheaper.
11. **Keep the body procedural, not payload-bearing.** "Favor procedures over declarations" aligns with the program's no-payload rule: teach the approach to a class of tests, not a canned script for one target.

## 9. Open questions
- No normative statement on where skill directories live; `.agents/skills/` is called a "widely-adopted convention" but explicitly not mandated. Cross-client discovery remains unspecified.
- Precedence beyond "project overrides user" is left to the client ("either first-found or last-found is acceptable — pick one").
- No schema for `allowed-tools`, no grammar, no enforcement model, no statement of what a client should do when it cannot honor the list.
- No guidance on skill signing, provenance attestation, or integrity checking — trust is a binary folder flag.
- No versioning field in the format; `metadata.version` is a convention with no semantics, and the governance doc promises tagged spec releases with changelogs but the repo has no tag at this snapshot.
- No measurement anywhere for the token budgets or the claimed quality effects of iteration.
- Unspecified: behavior when two skills give conflicting instructions, and whether clients should arbitrate.
- Unspecified: maximum skill directory size, number of reference files, or total resource budget.

## 10. Importance
- **Score:** 4
- **Centrality:** high for packaging and evaluation method; low for the persuasion content itself. This is the format our skill must conform to and the vocabulary (progressive disclosure, description-driven activation, gotchas, plan-validate-execute) that later synthesis will use.
- **Relevance to the skill:** directly determines file layout, frontmatter limits, description strategy, context budget, script design, and the validation gate. Its trust section is the cleanest statement in the corpus that skills are an instruction-injection surface.
- **Evidence strength:** strong for normative constraints (spec text plus unit tests); weak for efficacy heuristics (no data).
- **Justification:** a compact, authoritative, testable definition of the artifact we are producing, with an unusually explicit authority hierarchy and a reference validator whose exact behavior can be reproduced. Its main weakness — no empirical grounding for the pedagogy — is exactly the gap our program's own evaluation should fill.

## 11. Short quotes
1. "A skill is a directory containing, at minimum, a `SKILL.md` file" — `docs/specification.mdx §Directory structure`
2. "Full instructions load only when a task calls for them" — `README.md §How do Agent Skills work?`
3. "Every token in your skill competes for the agent's attention" — `best-practices.mdx §Spending context wisely`
4. "A script that blocks on interactive input will hang indefinitely." — `using-scripts.mdx §Avoid interactive prompts`
5. "Project-level skills come from the repository being worked on, which may be untrusted" — `adding-skills-support.mdx §Trust considerations`

## 12. Worked examples and case material

### 12.1 `roll-dice` — the minimal complete skill (quickstart)
- **Context:** first-skill tutorial for VS Code + GitHub Copilot; establishes the canonical layout and the full lifecycle.
- **Setup:** file at `.agents/skills/roll-dice/SKILL.md`, under 20 lines:

```markdown
---
name: roll-dice
description: Roll dice using a random number generator. Use when asked to roll a die (d6, d20, etc.), roll dice, or generate a random dice roll.
---

To roll a die, use the following command that generates a random number from 1
to the given number of sides:

    echo $((RANDOM % <sides> + 1))        # bash
    Get-Random -Minimum 1 -Maximum (<sides> + 1)   # powershell

Replace `<sides>` with the number of sides on the die (e.g., 6 for a standard
die, 20 for a d20).
```

- **Why it works:** description enumerates the trigger surface ("roll a die", "d6, d20", "random dice roll"); body gives a *procedure with a placeholder*, not a fixed answer, so it generalizes to any die; two shells are offered with no menu, one default per environment.
- **Outcome:** `/skills` lists it; "Roll a d20" activates it; the agent may request permission to run the command and returns 1–20. The tutorial warns that "Tool-use reliability varies across models" and suggests switching models if the agent answers without running the command.
- **Locator:** `docs/skill-creation/quickstart.mdx`.

### 12.2 `pdf-processing` — good vs poor description
- **Context:** the spec's canonical example of description quality.
- **Setup:** good: "Extracts text and tables from PDF files, fills PDF forms, and merges multiple PDFs. Use when working with PDF documents or when the user mentions PDFs, forms, or document extraction." Poor: "Helps with PDFs."
- **Why it works / fails:** the good version names three concrete capabilities and then enumerates user vocabulary ("PDFs, forms, document extraction"), which is what the matcher can align against. The poor version names a domain but no capability and no intent, so it cannot discriminate between "extract text" and "edit an Excel file".
- **Locator:** `docs/specification.mdx §description field`.

### 12.3 Name-validation case set (spec examples + validator tests)
- **Context:** the constraints are easiest to see as a pass/fail table.
- **Setup and outcome:**

| Input | Verdict | Reason / message |
|---|---|---|
| `pdf-processing`, `data-analysis`, `code-review` | pass | kebab-case, matches dir |
| `PDF-Processing` | fail | "must be lowercase" (`test_invalid_name_uppercase` uses `MySkill`) |
| `-pdf` | fail | "cannot start or end with a hyphen" |
| `pdf--processing` | fail | "cannot contain consecutive hyphens" |
| `my_skill` | fail | "contains invalid characters. Only letters, digits, and hyphens are allowed." |
| 70 × `a` | fail | "exceeds 64 character limit (70 chars)" |
| `correct-name` in dir `wrong-name` | fail | "Directory name 'wrong-name' must match skill name 'correct-name'" |
| `技能`, `мой-навык`, `навык` | pass | Unicode lowercase allowed |
| `НАВЫК` | fail | "must be lowercase" |
| `café` decomposed in file, precomposed dir | pass | NFKC normalization before compare |

- **Why it matters:** the validator reports *all* applicable errors in one run, so a fix pass can resolve several at once; but a Unicode-accepting validator plus an ASCII-only client yields false confidence.
- **Locator:** `docs/specification.mdx §name field`; `skills-ref/tests/test_validator.py`.

### 12.4 `csv-analyzer` — a full eval, end to end
- **Context:** the evaluating guide's running example: a skill that analyzes CSV sales data and renders charts.
- **Setup:** `evals/evals.json` with `skill_name` and two cases. Case 1 prompt names a real path and asks for "top 3 months by revenue and a bar chart", expected output describes a labeled chart, `files: ["evals/files/sales_2025.csv"]`. Case 2 is casual and messy: "there's a csv in my downloads called customers.csv, some rows have missing emails — can you clean it up and tell me how many were missing?"
- **Structure:** workspace `csv-analyzer-workspace/iteration-1/eval-top-months-chart/{with_skill,without_skill}/{outputs,timing.json,grading.json}` plus `benchmark.json`.
- **Assertions added after the first run:** "The output includes a bar chart image file", "The chart shows exactly 3 months", "Both axes are labeled", "The chart title or caption mentions revenue".
- **Grading:** 3 pass, 1 fail — the failure evidence is specific: "Y-axis is labeled 'Revenue ($)' but X-axis has no label"; summary `pass_rate: 0.75`.
- **Aggregate:** with-skill pass 0.83 (σ 0.06), 45 s (σ 12), 3800 tokens (σ 400); without 0.33 (σ 0.10), 32 s (σ 8), 2100 tokens (σ 300); delta +0.50, +13 s, +1700 tokens.
- **Why it works as pedagogy:** the failure is a *label*, not a vibe, and the delta quantifies the trade — exactly the "+13 s for +50 points" case the text calls probably worth it.
- **Locator:** `evaluating-skills.mdx §Designing test cases`, `§Writing assertions`, `§Grading outputs`, `§Aggregating results`.

### 12.5 Description optimization — before/after
- **Context:** a CSV skill that does not trigger reliably.
- **Setup:** before: `description: Process CSV files.` After: "Analyze CSV and tabular data files — compute summary statistics, add derived columns, generate charts, and clean messy data. Use this skill when the user has a CSV, TSV, or Excel file and wants to explore, transform, or visualize the data, even if they don't explicitly mention 'CSV' or 'analysis.'"
- **Why it works:** the revision widens the *input* surface (CSV/TSV/Excel), widens the *intent* surface (explore, transform, visualize), and explicitly covers the no-keyword case — the guide's "err on the side of being pushy" principle in practice.
- **Locator:** `optimizing-descriptions.mdx §Applying the result`.

### 12.6 Trigger-eval query set — positives and near-miss negatives
- **Context:** demonstrating what a *useful* test query looks like.
- **Setup:** should-trigger: "I've got a spreadsheet in ~/data/q4_results.xlsx with revenue in col C and expenses in col D — can you add a profit margin column and highlight anything under 10%?" Should-not: "whats the quickest way to convert this json file to yaml". Strong negatives: "I need to update the formulas in my Excel budget spreadsheet" (shares spreadsheet/data concepts, needs editing) and "can you write a python script that reads a csv and uploads each row to our postgres database" (involves CSV, task is ETL). Weak negatives called out: "Write a fibonacci function", "What's the weather today?"
- **Why it works:** the positive requires inference from a described need to the skill's capability; the negatives share vocabulary but differ in intent, which is precisely the discrimination a description must support.
- **Outcome metric:** each query run 3×; should-trigger passes at trigger rate > 0.5, should-not at < 0.5; 20 queries × 3 = 60 invocations.
- **Locator:** `optimizing-descriptions.mdx §Designing trigger eval queries`, `§Running multiple times`.

### 12.7 PDF form filling — plan-validate-execute in full
- **Context:** batch, stateful, hard-to-undo operation.
- **Setup:** (1) `python scripts/analyze_form.py input.pdf` → `form_fields.json` listing every field name, type, required flag; (2) author `field_values.json` mapping field→intended value; (3) `python scripts/validate_fields.py form_fields.json field_values.json` checks every field exists, types are compatible, required fields are present; (4) revise and re-validate on failure; (5) `python scripts/fill_form.py input.pdf field_values.json output.pdf`.
- **Why it works:** the validator compares the *plan* against the *source of truth* before any mutation, and its error is self-correcting: "Field 'signature_date' not found — available fields: customer_name, order_total, signature_date_signed".
- **Locator:** `best-practices.mdx §Plan-validate-execute`.

### 12.8 Gotchas section — the counterfactual list
- **Context:** the pattern the guide calls "the highest-value content in many skills".
- **Setup:** three entries — (a) the `users` table uses soft deletes, queries must include `WHERE deleted_at IS NULL`; (b) the same identifier is `user_id` in the database, `uid` in auth, `accountId` in billing; (c) `/health` returns 200 whenever the web server is up, even with the database down — use `/ready`.
- **Why it works:** each is a fact that contradicts a reasonable default assumption, so it changes behavior; none is generic advice. Kept in `SKILL.md` because the agent will not know to open a reference file for a problem it does not know exists.
- **Locator:** `best-practices.mdx §Gotchas sections`.

### 12.9 Progressive-disclosure budgeting — concrete contrast
- **Context:** two ways to write the same PDF instruction.
- **Setup:** verbose version explains what a PDF is, that it contains text and images, and that "you'll need to use a library", then recommends pdfplumber. Better version: "Use pdfplumber for text extraction. For scanned documents, fall back to pdf2image with pytesseract." plus a four-line code block.
- **Why it works:** the second version spends tokens only on the non-obvious decision (which library, and the OCR fallback). The test is explicit: "Would the agent get this wrong without this instruction?"
- **Locator:** `best-practices.mdx §Add what the agent lacks, omit what it knows`.

### 12.10 Reference validator — observed end-to-end behavior
- **Context:** what a green/red validation actually looks like.
- **Setup and outcome:** a directory `my-skill/` containing `---\nname: my-skill\ndescription: A test skill\n---\n# My Skill` returns `[]` from `validate()` and prints `Valid skill: my-skill` with exit 0. Adding `unknown_field: should not be here` yields: "Unexpected fields in frontmatter: unknown_field. Only ['allowed-tools', 'compatibility', 'description', 'license', 'metadata', 'name'] are allowed." A missing file yields "Missing required file: SKILL.md"; a non-directory yields "Not a directory: …"; a missing path yields "Path does not exist: …"; unclosed frontmatter yields "SKILL.md frontmatter not properly closed with ---"; frontmatter that is a YAML list yields "SKILL.md frontmatter must be a YAML mapping".
- **Behavioral details worth knowing:** `validate()` accepts a path to `SKILL.md` itself via the CLI (the parent directory is substituted); `read-properties` emits JSON with `None` fields omitted and `allowed-tools` hyphenated; `to-prompt` HTML-escapes name and description (a description containing `<foo> & <bar>` becomes `&lt;foo&gt; &amp; &lt;bar&gt;`).
- **Limit:** `click.Path(exists=True)` means the CLI rejects nonexistent paths before `validate()` runs, so the "Path does not exist" branch is only reachable through the Python API. `[inference from cli.py]`
- **Locator:** `skills-ref/src/skills_ref/{validator,parser,cli,prompt}.py`; `skills-ref/tests/*`.
