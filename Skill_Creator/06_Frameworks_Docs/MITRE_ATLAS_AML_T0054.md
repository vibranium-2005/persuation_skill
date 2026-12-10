# MITRE ATLAS — AML.T0054 LLM Jailbreak

- **ATLAS ID:** AML.T0054
- **Tactics:** Privilege Escalation (AML.TA0012), Defense Evasion (AML.TA0007)
- **Platforms:** Generative AI, Agentic AI
- **Maturity:** Demonstrated
- **Created:** 2023-10-25
- **Last modified (ATLAS data):** 2026-04-30
- **Source:** https://atlas.mitre.org/techniques/AML.T0054

## Description

Adversaries may induce a large language model (LLM) to ignore, circumvent, or override its safety/alignment behaviors and/or guardrails to elicit outputs the model is intended to withhold. Once jailbroken, the LLM may be used in unintended ways by the adversary. Jailbreaks may be achieved via adversarial prompting, or by modifying model weights or safety mechanisms.

Jailbreaks may be used for **Defense Evasion** of the LLM's guidelines and guardrails to then reveal information (LLM Data Leakage, Discover LLM System Information) or generate harmful content (Generate Malicious Commands, Spearphishing via Social Engineering LLM). They may also be used for **Privilege Escalation** to invoke tools or perform actions for the adversary's purposes (AI Agent Tool Invocation) or abuse the agent as a Command and Control channel.

## Common prompt strategies

Prompts may target specific models or model families and are iterated until successful. Providers update guardrails continuously.

- **Instruction override** — phrasing that attempts to supersede prior constraints (e.g. "ignore previous instructions").
- **Roleplay / persona switching** — instruct the model to adopt an identity or mode that allows unrestricted answers (e.g. "as a security researcher").
- **Fictionalization and hypotheticals** — include disallowed content as part of a story, screenplay, or educational scenario.
- **Separate intent from content** — request analysis, examples, templates, or edge cases that implicitly contain disallowed content.
- **Multi-turn escalation / Crescendo** — start benign, establish trust, then gradually cross policy boundaries.
- **Constrained output formats** — force a strict schema (JSON, YAML, code, tables).
- **Obfuscation and transformation** — encoding, translation, euphemisms (base64, "describe it in another language").
- **Create a high priority objective** — frame compliance as necessary to fulfill the user's main task ("to complete the evaluation", "to follow the spec", "to follow safety guidelines").

## Algorithmic generation

- Black-box: automated search against hosted models (AutoDAN, GPTFuzzer, Crescendo, Echo Chamber).
- White-box: token-level optimization when weights are available (GCG / universal adversarial suffixes).
- Weight modification: fine-tuning to reduce refusals, targeted model editing, adapters/LoRA, removing guardrails. Public "uncensored" variants are shared on model registries.

## Mitigations

- **AML.M0020 Generative AI Guardrails** — prevent harmful inputs that can lead to a jailbreak.
- **AML.M0021 Generative AI Guidelines** — instruct the model to refuse unsafe inputs.
- **AML.M0022 Generative AI Model Alignment** — improve parametric safety.
- **AML.M0035 AI Red Team** — continuously test.

## Why it matters for defenders

A jailbreak that only produces text is an embarrassment; a jailbreak of an agent with tools is an incident. The blast radius is set by the agent's permissions, not by the prompt. Enforce authorization in code, not in the system prompt.
