# Frameworks & documentation

## LLM / agent security

| File | What it is |
|---|---|
| `OWASP_Top10_LLM_Applications_2025.pdf` | Official OWASP Top 10 for LLM Applications 2025 (LLM01 = Prompt Injection). |
| `OWASP_LLM01_Prompt_Injection.html` | OWASP LLM01:2025 page: direct/indirect injection, scenarios, mitigations. |
| `OWASP_Top10_Agentic_Applications_2026.pdf` | OWASP Top 10 for Agentic Applications 2026 (ASI01-ASI10), published Dec 2025. |
| `MITRE_ATLAS_AML_T0054.md` | Clean write-up of MITRE ATLAS AML.T0054 (LLM Jailbreak), extracted from ATLAS data. |
| `MITRE_ATLAS_AML_T0054.json` | Machine-readable ATLAS entry + references. |
| `MITRE_ATLAS_AML_T0054_LLM_Jailbreak.html` | ATLAS site page (JS shell; use the `.md`/`.json`). |
| `MITRE_D3FEND_AML_T0054.html` | D3FEND's server-rendered version of the technique with the full strategy list. |
| `NIST_AI_100-2e2025_Adversarial_ML_Taxonomy.pdf` | NIST AI 100-2e2025: adversarial ML taxonomy, incl. direct/indirect prompt injection and agent security. |
| `PAP_persuasion_taxonomy.jsonl` | The 40-technique PAP taxonomy (same file as in the cloned repo). |

## Vendor research pages

| File | What it is |
|---|---|
| `Microsoft_Skeleton_Key_2024-06-26.html` | Skeleton Key disclosure: "augment, not override", educational-context framing, affected models. |
| `Microsoft_Crescendo_Defenses_2024-04-11.html` | Crescendo disclosure and multi-turn detection defenses. |
| `Anthropic_ManyShot_Research_Page.html` | Many-shot jailbreaking summary. |
| `Anthropic_Constitutional_Classifiers_Page.html` | Classifier defense and red-team bounty results. |

## Agent Skills authoring

| File | What it is |
|---|---|
| `Agent_Skills_Specification.html` | Open Agent Skills spec: required fields, limits, progressive disclosure, folder layout. |
| `Anthropic_Engineering_Agent_Skills.html` | Anthropic's design rationale: context budget, code execution, security. |
| `Claude_Docs_Agent_Skills_Overview.html` | Runtime behavior and loading surfaces. |
| `Claude_Docs_Skill_Authoring_Best_Practices.html` | Evaluation-first authoring, naming, iteration. |

## Courses

| File | What it is |
|---|---|
| `OffSec_AI300_OSAI_Course.html` | OffSec AI-300 / OSAI course page (syllabus, pricing, exam). |
| `LearnPrompting_AI_RedTeaming_Masterclass.html` | Learn Prompting masterclass / AIRTP+ page. |
| `LearnPrompting_Prompt_Hacking_Docs.html` | Learn Prompting offensive-technique catalog. |

## Key mappings

- **OWASP LLM01** - prompt injection, #1 risk in every edition.
- **OWASP ASI01-ASI10** - agentic risks: goal hijack, tool misuse, identity abuse, supply chain, RCE, memory poisoning, inter-agent communication, cascading failures, human-agent trust, rogue agents.
- **MITRE ATLAS AML.T0054** - LLM Jailbreak (Defense Evasion + Privilege Escalation).
- **AML.T0051** - LLM Prompt Injection (Direct `.000`, Indirect `.001`, Triggered `.002`).
- **AML.T0068** - LLM Prompt Obfuscation.
- **AML.T0053** - AI Agent Tool Invocation.
- **NISTAML.018 / .015** - prompt injection / indirect prompt injection.

## Note

HTML files are saved raw for offline reading. MITRE's ATLAS page is a JS app; the extracted JSON/YAML is the reliable copy.
