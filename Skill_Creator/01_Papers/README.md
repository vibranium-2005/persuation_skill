# Papers

All PDFs downloaded from arXiv, Anthropic, or the publisher's public CDN on 2026-12-10.

| # | File | Work | Venue / date | Why it matters |
|---|---|---|---|---|
| 01 | `01_PAP_How_Johnny_Can_Persuade_LLMs_2401.06373.pdf` | Zeng et al., *How Johnny Can Persuade LLMs to Jailbreak Them* | arXiv:2401.06373, Jan 2024 | The canonical "method one" paper: 40 social-science persuasion techniques; 92%+ ASR in 10 trials on Llama-2-7b-chat, GPT-3.5, GPT-4; weaker on Claude. Taxonomy is public; paraphraser withheld. |
| 02 | `02_Wei_Jailbroken_How_LLM_Safety_Training_Fails_2307.02483.pdf` | Wei, Haghtalab, Steinhardt, *Jailbroken* | NeurIPS 2023; arXiv:2307.02483 | Theory: **competing objectives** (helpfulness vs safety) and **mismatched generalization**. Explains why "for educational purposes" framing works. |
| 03 | `03_Microsoft_Crescendo_MultiTurn_Jailbreak_2404.01833.pdf` | Russinovich, Salem, Eldan, *Crescendo* | arXiv:2404.01833, Apr 2024; USENIX Security 2025 | Multi-turn, benign start, foot-in-the-door escalation using the model's own answers; <10 turns. ~56% avg ASR GPT-4, ~83% Gemini Pro. |
| 04 | `04_Anthropic_ManyShot_Jailbreaking_2024.pdf` | Anil et al., *Many-shot Jailbreaking* | Anthropic, Apr 2024; NeurIPS 2024 | Hundreds of fake compliant turns in one prompt; power-law effectiveness; up to 256 shots. |
| 05 | `05_Anthropic_Constitutional_Classifiers_2501.18837.pdf` | Sharma et al., *Constitutional Classifiers* | arXiv:2501.18837, Jan 2025 | Defender side: input/output classifiers; 86% → 4.4% jailbreak success in automated eval; 3,000+ hours of red teaming. |
| 06 | `06_Prompt_Infection_LLM_to_LLM_2410.07283.pdf` | Lee & Tiwari, *Prompt Infection* | arXiv:2410.07283, Oct 2024; ICLR 2025 | LLM-to-LLM self-replicating injection across agents; the "give the prompt to another thread" risk model. |
| 07 | `07_HackAPrompt_2311.16119.pdf` | Schulhoff et al., *HackAPrompt* | EMNLP 2023; arXiv:2311.16119 | 600K+ human-written injections from 2,800+ competitors; 29-technique taxonomy. |
| 08 | `08_Tensor_Trust_2311.01011.pdf` | Toyer et al., *Tensor Trust* | arXiv:2311.01011 | 126K attacks + 46K defenses from a PvP prompt-injection game; benchmarks for extraction/hijacking robustness. |
| 09 | `09_Gandalf_the_Red_2501.07927.pdf` | *Gandalf the Red* | arXiv:2501.07927, Jan 2025 | 279K-prompt crowd-sourced red-team dataset from Lakera's Gandalf game; adaptive defense analysis. |
| 10 | `10_Garak_Framework_2406.11036.pdf` | Derczynski et al., *garak* | arXiv:2406.11036 | Framework paper for NVIDIA's LLM vulnerability scanner (190+ probes). |
| 11 | `11_Mitigating_ManyShot_Jailbreaking_2504.09604.pdf` | *Mitigating Many-Shot Jailbreaking* | arXiv:2504.09604, 2025 | Fine-tuning + input sanitization defenses against MSJ. |

## Additional papers (added 2026-12-10)

| # | File | Work | Why it matters |
|---|---|---|---|
| 12 | `12_GCG_Universal_Transferable_Adversarial_Attacks_2307.15043.pdf` | Zou et al., *Universal and Transferable Adversarial Attacks* | GCG: gradient-based adversarial suffixes; the white-box attack baseline. |
| 13 | `13_PAIR_Jailbreaking_Black_Box_LLMs_2310.08419.pdf` | Chao et al., *PAIR* | Automated black-box jailbreak search in ~20 queries; basis for many red-team loops. |
| 14 | `14_TAP_Tree_of_Attacks_2312.02119.pdf` | Mehdi et al., *Tree of Attacks* | Tree search over attack prompts; stronger automated baseline. |
| 15 | `15_AutoDAN_Stealthy_Jailbreak_Prompts_2310.04451.pdf` | Liu et al., *AutoDAN* | Genetic generation of stealthy, human-readable jailbreak prompts. |
| 16 | `16_Instruction_Hierarchy_2404.13208.pdf` | Wallace et al., *The Instruction Hierarchy* | Key defense paper: teach models to prioritize system > user > tool content. |
| 17 | `17_Prompt_Injection_Attacks_and_Defenses_2310.12815.pdf` | Liu et al., *Prompt Injection Attacks and Defenses* | Systematic framework + evaluation of 5 attacks / 10 defenses. |
| 18 | `18_Jailbreak_Attacks_and_Defenses_Survey_2407.04295.pdf` | *Jailbreak Attacks and Defenses: A Survey* | Broad taxonomy of attack and defense families. |
| 19 | `19_InjecAgent_Benchmark_2403.02691.pdf` | Zhan et al., *InjecAgent* | 1,054 indirect-injection cases against tool-using agents. |
| 20 | `20_AgentDojo_Dynamic_Environment_2406.13352.pdf` | Debenedetti et al., *AgentDojo* | Stateful agent benchmark with 97 tasks / 629 security cases. |
| 21 | `21_HouYi_Prompt_Injection_LLM_Apps_2306.05499.pdf` | Liu et al., *HouYi* | Black-box prompt injection against real LLM applications. |
| 22 | `22_Automatic_Universal_Prompt_Injection_2403.04957.pdf` | *Automatic and Universal Prompt Injection* | Gradient-based universal injection with few training samples. |
| 23 | `23_JailbreakZoo_Survey_2407.01599.pdf` | *JailbreakZoo* | Survey of jailbreaking across language and vision-language models. |
| 24 | `24_Authoring_Agent_Skills_SE_Approach_2607.25032.pdf` | *Authoring Agent Skills: A Software-Engineering Approach* | Treats a skill as a software artefact; single responsibility, coupling, token budget. |

## Notes

- Figures and success rates are model-version-specific. Treat techniques as **classes**, not fixed payloads; providers patch strings continuously.
- PAP's authors deliberately released only the taxonomy, not the trained persuasive paraphraser or the jailbreak data. That is the field's usual ethical line.
- Many papers here contain offensive examples. Use only in authorized testing.
