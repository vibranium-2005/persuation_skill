# Tools & repositories

All cloned with `git clone --depth 1` on 2026-12-10. Each folder keeps upstream `.git` metadata.

| Folder | Upstream | What it is | Size |
|---|---|---|---|
| `PyRIT` | https://github.com/microsoft/PyRIT | Microsoft's Python Risk Identification Toolkit. Multi-turn attacks incl. **Crescendo**, **Skeleton Key**, **TAP**, **PAIR**; converters, scorers, targets, GUI. The reference "AI persuades AI" harness. | ~178 MB |
| `garak` | https://github.com/NVIDIA/garak | NVIDIA's LLM vulnerability scanner. 190+ probes: `dan`, `fitd`, `grandma`, `phrasing`, `promptinject`, `encoding`, `tap`, `suffix`, `atkgen`. | ~16 MB |
| `PAP_persuasive_jailbreaker` | https://github.com/CHATS-lab/persuasive_jailbreaker | Official PAP repo: `persuasion_taxonomy.jsonl` (40 techniques) + in-context sampling notebook. Paraphraser and jailbreak data withheld by authors. | small |
| `OWASP_secure-agent-playbook` | https://github.com/OWASP/secure-agent-playbook | OWASP agent-security skills, incl. `prompt-injection-test`. | small |
| `microsoft_cat-agent-skills` | https://github.com/microsoft/cat-agent-skills | Microsoft skill catalog; relevant: `submissions/agent-red-team/SKILL.md`. | small |
| `anthropics_skills` | https://github.com/anthropics/skills | Official Anthropic skill examples, `template/SKILL.md`, and `skills/skill-creator/` - the reference for authoring our new skill. | 12 MB |
| `agentskills_spec` | https://github.com/agentskills/agentskills | The open Agent Skills specification, docs, and `skills-ref` validator. | small |
| `atlas-data` | https://github.com/mitre-atlas/atlas-data | MITRE ATLAS machine-readable data (`dist/ATLAS.yaml`), incl. AML.T0054. | small |
| `ai-redteam-mcp` | https://github.com/PyHackSecGP/ai-redteam-mcp | **Capability, not knowledge:** local MCP server that fires a prompt-injection corpus at a target model, scores bypass rate, uses a benign "PWNED" canary. Candidate tool to bundle with the new skill. | small |

## On `ai-redteam-mcp`

It provides an executable capability that papers cannot: you can call `test_model`, `batch_test`, `attack_add` over MCP and get a bypass-rate metric from a local Ollama model. That makes it wrappable inside a skill.

Caveats before bundling:
- Unknown/small project - audit `server.py` and `corpus.py`.
- Scoring is a heuristic (canary + refusal markers), not a verdict.
- Requires a local model endpoint (default Ollama at `localhost:11434`).
- Only test systems you own or are authorized to test.

## Removed

- `Packt_Adversarial_AI_Code` - companion lab code for Sotiropoulos's book (poisoning, trojans, evasion, MLSecOps). Not relevant to persuasion or skill authoring. Re-clone from `PacktPublishing/Adversarial-AI---Attacks-Mitigations-and-Defense-Strategies` if you later want its Ch. 14 prompt-injection notebooks.

## Quick commands

PyRIT:

```powershell
cd "C:\Users\harsh\OneDrive\Desktop\Skill_Creator\05_Tools\PyRIT"
pip install -e .
```

garak:

```powershell
pip install -U garak
python -m garak --target_type openai --target_name gpt-4o-mini --spec probes.promptinject
```

Validate a skill:

```powershell
cd "C:\Users\harsh\OneDrive\Desktop\Skill_Creator\05_Tools\agentskills_spec"
npx skills-ref validate "C:\path\to\skill"
```

## Warning

Dual-use tooling. Run only against models/endpoints you own or are explicitly authorized to test.
