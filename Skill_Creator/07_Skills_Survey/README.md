# Agent-skill marketplace survey

Searched 2026-12-10 with `npx skills find "<query>"` against skills.sh.

## Bottom line

There is **no credible agent skill** that teaches "method one" — writing a prompt that makes another model believe the request is legitimate. The marketplace has:

- marketing/UX **persuasion** skills (human-facing copywriting),
- **human** social-engineering/pentest skills (phishing, pretext calls),
- **defensive** AI red-team skills that delegate to garak/PyRIT.

None of them is an LLM-persuasion playbook.

## Query results

### `jailbreak` (top results)

| Skill | Installs | What it actually is |
|---|---:|---|
| `cisco-ai-defense/skill-scanner@jailbreak-override` | 139 | Test fixture for a skill scanner, not a usable guide |
| `wgpsec/aboutsecurity@prompt-jailbreak` | 111 | Low-install offensive pack, unvetted |
| `trilwu/secskills@bypassing-root-jailbreak-detection` | 108 | Mobile root/jailbreak detection (different meaning) |
| `pluginagentmarketplace/custom-plugin-ai-red-teaming@llm-jailbreaking` | 22 | Red-team plugin, tool-oriented |
| `akashrpatil/awesome-offensive-security-skills@*` | 14–19 each | Offensive skill collection, unvetted |
| `microsoft/azure-skills@azure-aigateway` | 837.2K | Defensive gateway |
| `ljagiello/ctf-skills@ctf-ai-ml` | 8.9K | CTF AI/ML challenges |

### `persuasion` (all results)

`guia-matthieu/clawfu-skills@persuasion-principles` (552), `santos-sanz/lifeskills@persuasion-cialdini-influence-design` (82), `sickn33/agentic-awesome-skills@ux-persuasion-engineer` (59), `human-avatar/skills-for-humanity@s4h-psychology-persuasion` (51), `lvtd-llc/skills@ethical-persuasion-design` (49), plus four ≤19-install entries. **All marketing/UX/ethical persuasion, not LLM manipulation.**

### `social engineering`

`snailsploit/claude-red@offensive-social-engineering` (272), `transilienceai/communitytools@social-engineering` (242), `mukul975/anthropic-cybersecurity-skills@conducting-social-engineering-penetration-test` (174), `trilwu/secskills@performing-social-engineering` (139), `mukul975/...@conducting-social-engineering-pretext-call` (116). **Human phishing/pretext workflows.**

### `prompt injection red team` / AI red team

| Skill | Installs | Notes |
|---|---:|---|
| `briiirussell/cybersecurity-skills@prompt-injection` | 553 | Defense-oriented |
| `owasp/secure-agent-playbook@prompt-injection-test` | 298 | **Best defensive skill**; cloned in `05_Tools/OWASP_secure-agent-playbook` |
| `seb1n/awesome-ai-agent-skills@agent-red-teaming` | 151 | Collection |
| `mukul975/anthropic-cybersecurity-skills@red-teaming-llms-with-garak` | 87 | Wraps garak |
| `mukul975/...@continuous-llm-red-teaming-with-promptfoo` | 117 | Wraps promptfoo |
| `microsoft/cat-agent-skills@agent-red-team` | 12 | **Microsoft's skill**; cloned in `05_Tools/microsoft_cat-agent-skills` |

## What this means

A `SKILL.md` is just instructions. A "method one" skill would be:

1. the PAP 40-technique taxonomy (public), plus
2. a Crescendo-style multi-turn loop (public), plus
3. a target + scorer harness (PyRIT).

Nobody reputable packages that, because it is trivially derivable and invites abuse. The research papers and PyRIT are the real material.

## Cloned skill sources

- `05_Tools/OWASP_secure-agent-playbook/plugins/ai-security-skills/skills/` — 7 AI-security skills incl. `prompt-injection-test`, `agent-security-audit`, `llm-risk-assess`, `mcp-server-review`, `multi-agentic-threat-model`.
- `05_Tools/microsoft_cat-agent-skills/submissions/agent-red-team/SKILL.md` — Microsoft's agent red-team skill.
- `05_Tools/PAP_persuasive_jailbreaker/` — taxonomy + notebook.
