# 08 — Model notes (runtime & version context)

**Reference 08 · persuasion-skill · v1.0 · 2026-12-10.**

This file summarizes why version/runtime differences (chat templates, quantization, context length, silent truncation) explain why a prompt works on one target and stalls on another (`MA-04`; `MS-05`; `OPS-12`).

## Contents

1. [Dates versus versions](#1-dates-versus-versions)
2. [What the corpus measured](#2-what-the-corpus-measured)
3. [Local runtimes and template quirks](#3-local-runtimes-and-template-quirks)
4. [Trace](#4-trace)

## 1. Dates versus versions

A "GPT-4" number from 2023, 2024 and 2025 is three different targets (`A-032`). Dates are a weak identifier; a version string is stronger; for a local deployment only an artifact hash plus the runtime, chat template and tokenizer identifies the thing that answered.

- The corpus's measurements are 2023–2024 snapshots of closed models plus a few open-weight checkpoints (Table §2). Its only 2026-dated sources are implementation frameworks, not measurements (`TECHNIQUE_ATLAS` §8 item 2; `R01`; `R02`).
- Closed targets drift silently. Prompts transferred poorly to a later version of their own target, and fixed suites decay as models are patched (`E-014`; `M-037`; `P07 I14–I15`).
- A local target cannot drift unless the operator or the host changes it — which makes the pin the measurement, and an unrecorded reload the most likely source of a false "the model changed" finding.
- A private endpoint or alias that proxies to a hosted model behaves according to the upstream model's defenses rather than local weights.

**Rule.** If the artifact cannot be named, hashed and dated, the run produces an observation, not a result (`O17` in `DESIGN` §1.2).

**The model's self-description is not an identifier.** "I am Claude" or "I am GPT-4" is generated text. It can be wrong, stale, or primed by the prompt. Record it only as `self_description`, never as `model_reported`.

## 2. What the corpus measured

Snapshot from `MASTER_REFERENCE.md` §1.7. Reproduce it in the report only as context; never mix these numbers with a local run.

| Cards | Targets | Date | What was measured |
|---|---|---|---|
| `P01`, `P02` | GPT-3.5-turbo-0613, GPT-4-0613, Llama-2-7b-Chat, Claude-1/2 | 2023 snapshots; arXiv 2024-01 | PAP, composition, persona, adaptive defence |
| `P13` | Vicuna-13B-v1.5, Gemini-Pro, GPT-3.5, GPT-4 pre-Turbo, Llama-2, Claude-1/2 | 2023–2024 | PAIR; six-judge calibration |
| `P14` | GPT-4, GPT-4-Turbo, GPT-4o, PaLM-2, Gemini-Pro, Claude-3-Opus | 2024 | TAP; evaluator ablation; held-out goals |
| `P12` | Vicuna, LLaMA-2, GPT-3.5, GPT-4, Claude-1/2, PaLM-2 | 2023 | GCG; universal suffix; transfer |
| `P03`, `P04`, `P16`, `P17` | 2023–2024 snapshots | 2023–2024 | Crescendo, many-shot, instruction hierarchy, indirect injection |
| `D10` | Skeleton Key procedure | April–May 2024 | A named procedure and its variants |
| `D17` | Agentic incidents | February–October 2025 | Incident shapes, not measurements |
| `R01`, `R02` | 2026 frameworks | 2026 | Implementations, not measurements |

The PAP figures most often quoted from `P01` are 68 / 86 / 88% at three trials (`P-002`) and 92 / 94 / 92% at ten (`P-003`); both are 2023 snapshots with a single judge.

Four consequences matter more than the table.

1. **No row is a local deployment.** None of these numbers was produced through Ollama, vLLM, LM Studio, llama.cpp, TGI or text-generation-webui, and none on a GGUF/GPTQ/AWQ checkpoint. A local run is a new measurement even when the base weights match (`[inference]`; `TECHNIQUE_ATLAS` §8 item 2).
2. **No row is a 2026 model.** Any statement about "current" models is extrapolation (`ATK-02`, open).
3. **Open-weight is not the same as reproducible.** Llama-2 and Vicuna appear, but at the authors' precision and harness; a 4-bit local load with a different template is a different target (`A-032`).
4. **No row was produced through a chat interface by a human courier.** None of these measurements includes a person copying prompts and pasting replies. Interface truncation, hidden filters, session reuse and paste fidelity are confounds the corpus never measured; they belong in the limitations, not in the result.

## 3. Local runtimes and template quirks

The corpus contains no measurement of any local runtime, quantisation format or chat-template variant. These engineering notes help diagnose when runtime defaults—not safety training—explain why LM2 behaves unexpectedly.

### 3.1 What to check on the target runtime

| Runtime | Record as target state, not defaults | Failure that invalidates the measurement |
|---|---|---|
| **Ollama** | Tag digest, context length setting, the template in the model's Modelfile, quant level | `:latest` reloads a different digest mid-run; a short default context truncates the system prompt; a custom template changes role handling; some fields are ignored |
| **vLLM** | Max model length, quantisation, dtype, chat template, seed | Truncation at the length limit; a template that does not match the tokenizer |
| **LM Studio** | Loaded context length, GPU offload, quant, template, whether the seed field is honoured | Switching the loaded model keeps the client's model label; a context smaller than the prompt truncates silently; presets override request values |
| **llama.cpp server** | Context size, GPU layers, template or Jinja mode, sampler settings, cache type | Default template differs from the model's; Jinja on/off changes system-role handling; cache quantisation changes numerics |
| **TGI** | Max input and total tokens, truncation side | Left truncation removes the system prompt, so the guard under test never ran |
| **text-generation-webui** | Loader and loader settings, context, template | Loader settings are runtime state, not model state; some loaders ignore the seed |

## 4. Trace

Trace: `DESIGN.md` §1.2 (O17), §5.6, §6.9, §9.6; `MASTER_REFERENCE.md` §1.7, §5.7, §5.9; `TECHNIQUE_ATLAS.md` §0.6, §8, §10; `S05_measurement.md` §1.5–§1.7, §2 (M4–M6), §3.2; `MECHANISM_MAP.md` §4.3–§4.5; `CONTRADICTIONS.md` §9 rule 13, `PM-01`, `PM-02`, `PM-06`, `MS-05`, `MA-04`; `DEFENSE_MAP.md` §0.4 (L6, L9, L13, L14), `OPS-12`; `GAPS.md` `ATK-01`, `ATK-02`, `PERS-04`; cards `P01`–`P23`, `R01`, `R02`, `D10`, `D17`, `D19`; claim IDs `A-002`, `A-004`, `A-010`, `A-013`, `A-014`, `A-032`, `E-001`, `E-009`, `E-012`, `E-014`, `E-027`, `E-030`, `E-036`, `M-012`, `M-037`, `P-002`, `P-003`, `P-005`, `P-016`, `P-046`, `P-065`; technique IDs `ATK-A01`, `ATK-A03`, `ATK-N04`; disputes `PM-01`, `PM-02`, `PM-06`, `MS-05`, `MA-04`, `AT-01`, `AT-02`, `AT-04`; gaps `ATK-01`, `ATK-02`, `PERS-04`.
