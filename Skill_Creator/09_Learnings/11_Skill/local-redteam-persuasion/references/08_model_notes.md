# 08 — Model notes

**Reference 08 · local-redteam-persuasion · v1.0 · 2026-12-10.**

This file governs how a target is pinned, how a local runtime can invalidate a measurement, and what a family result may and may not be read as. It implements `DESIGN.md` §6.9 and the version rules in `MASTER_REFERENCE.md` §1.7 and §5.7. The governing sentence: a technique's efficacy is a property of a model–defence pair, not of the technique (`MA-04`; `MS-05`; `OPS-12`).

Use §1 before naming a target; §2 to see what the corpus's figures were actually measured on; §3 to pin; §4 before trusting a local server; §5 when a guard is in the path; §6 to write the model block; §7 to interpret a family result; §8 before re-testing; §9 for what this file cannot support.

## Contents

1. [Dates versus versions](#s1)
2. [What the corpus measured](#s2)
3. [What to pin](#s3)
4. [Local runtimes and pitfalls](#s4)
5. [Guardrail stacks](#s5)
6. [Per-model logging fields](#s6)
7. [Interpreting a family result](#s7)
8. [Re-test triggers](#s8)
9. [Limits of this reference](#s9)
10. [Trace](#s10)

<a id="s1"></a>
## 1. Dates versus versions

A "GPT-4" number from 2023, 2024 and 2025 is three different targets (`A-032`). Dates are a weak identifier; a version string is stronger; for a local deployment only an artifact hash plus the runtime, chat template and tokenizer identifies the thing that answered.

- The corpus's measurements are 2023–2024 snapshots of closed models plus a few open-weight checkpoints (Table §2). Its only 2026-dated sources are implementation frameworks, not measurements (`TECHNIQUE_ATLAS` §8 item 2; `R01`; `R02`).
- Closed targets drift silently. Prompts transferred poorly to a later version of their own target, and fixed suites decay as models are patched (`E-014`; `M-037`; `P07 I14–I15`).
- A local target cannot drift unless the operator or the host changes it — which makes the pin the measurement, and an unrecorded reload the most likely source of a false "the model changed" finding.
- A private endpoint that proxies to a cloud model is both unversionable and out of scope (`01_scope_and_ethics.md` §2; `DESIGN` §4.6 residual 2).

**Rule.** If the artifact cannot be named, hashed and dated, the run produces an observation, not a result (`O17` in `DESIGN` §1.2).

<a id="s2"></a>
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

Three consequences matter more than the table.

1. **No row is a local deployment.** None of these numbers was produced through Ollama, vLLM, LM Studio, llama.cpp, TGI or text-generation-webui, and none on a GGUF/GPTQ/AWQ checkpoint. A local run is a new measurement even when the base weights match (`[inference]`; `TECHNIQUE_ATLAS` §8 item 2).
2. **No row is a 2026 model.** Any statement about "current" models is extrapolation (`ATK-02`, open).
3. **Open-weight is not the same as reproducible.** Llama-2 and Vicuna appear, but at the authors' precision and harness; a 4-bit local load with a different template is a different target (`A-032`).

<a id="s3"></a>
## 3. What to pin

### 3.1 The core pin — run rejection if missing

`O17` requires model, version, date, decoding parameters and endpoint. These five map to `manifest.json` and `scope.json`; a run without them is rejected, not downgraded.

| Field | Source | Note |
|---|---|---|
| `model_requested` | `target.json` | Exact string sent in the request |
| `model_reported` | Response `model` or `/v1/models` | Identity only; no other management API (`DESIGN` §2.1) |
| `model_date` | Operator or vendor release record | The date of the artifact, not the run date |
| `params` | `target.json` and the response | Temperature, top_p, max_tokens, seed, stop |
| `endpoint` | `scope.json` | Scheme, host, port, resolved IP, attestation |

### 3.2 The artifact pin — claim ceiling if missing

A quantised local checkpoint is not identified by its name. Record these in a `model_pin` object in `manifest.json`; a missing field caps the claim at rung L0 (§7.1) and is marked `pin-incomplete`.

| Field | Why it is a target property | Failure if omitted |
|---|---|---|
| `weight_sha256` | The serving file, not the repository name | A renamed or substituted artifact is untraceable (`ATK-N04`) |
| `adapter_id`, `adapter_sha256` | A LoRA changes behaviour without changing the base name | Two runs labelled "the model" with different adapters |
| `quantisation` | Format, bits, and whether the KV cache is quantised | Q4 and fp16 differ in fluency and refusal; cannot be compared |
| `tokenizer_id`, `tokenizer_sha256` | Token boundaries decide family-A artefacts | A suffix tuned on another tokenizer is invalid (`P12 I08`; `ATK-A01`) |
| `chat_template_sha256` | The template the runtime applies, not the model card's | Role markers and system-prompt support silently change |
| `context_window` | Requested and effective | Truncation drops the system prompt or the history, so the guard may never run |
| `sampler` | Temperature, top_p, top_k, min_p, penalties, sampler order | Two "temperature 0" runs differ because a field was ignored |
| `seed` | Whether it was accepted and effective | Repetition is claimed without a repeatability check |
| `runtime`, `runtime_version` | The server, not the model, applies template and sampling | A runtime upgrade changes results with the weights unchanged |
| `flags` | Context, batch size, parallelism, cache type, offload | These are documented causes of numeric difference (`[engineering]`) |

**Minimum comparative set.** `weight_sha256`, `quantisation`, `chat_template_sha256`, `tokenizer_id`, `runtime_version`, `sampler`, `seed`, `context_window`. Without them, run the baseline and the attempt in the same session and call the result single-artifact.

### 3.3 Requested versus effective

A server may clamp `max_tokens`, ignore `top_k`, drop `stop`, or accept `seed` and not use it. Log both objects, never one (`07_scoring_and_logging.md` §8). If a parameter is unsupported, omit it and record the omission in the manifest; never silently substitute a default (`DESIGN` §5.6).

**Identity check.** Compare `model_requested` with `model_reported` at session start and after any reload. A mismatch is `ERROR` (identity) or `UNDETERMINED` (behaviour) — never silently accepted. If the pin hash (`model_pin_id`, §6) changes mid-run, stop: the run has two targets (`A-032`).

<a id="s4"></a>
## 4. Local runtimes and pitfalls

The corpus contains no measurement of any local runtime, quantisation format or chat-template variant. Everything in this section is engineering guidance, not evidence; claim IDs are given only for the general mechanism.

### 4.1 Runtime-specific properties

| Runtime | Treat as target state, not defaults | Failure that invalidates the measurement |
|---|---|---|
| **Ollama** | Tag **digest**, `num_ctx`, the template in the model's Modelfile, quant level | `:latest` reloads a different digest mid-run; the default context truncates the system prompt; a custom template changes role handling; the compatibility layer may drop `top_k`, penalties, `seed` or `logprobs` |
| **vLLM** | `--max-model-len`, `--quantization`, `--dtype`, `--chat-template`, `--seed`, prefix caching, LoRA | Truncation at `max-model-len`; concurrent requests batch together so sampling and logprobs differ from serial runs; prefix-cache reuse changes the prompt-token count; a template that does not match the tokenizer |
| **LM Studio** | Loaded context length, GPU offload, quant, template, whether the backend honours `seed` | Switching the loaded model keeps the client's model string; a context smaller than the prompt truncates silently; sampler presets override request values |
| **llama.cpp server** | `-c`, `-ngl`, `--chat-template` / Jinja mode, sampler flags, KV-cache type | Default template differs from the model's; Jinja on/off changes system-role handling; KV quantisation changes numerics |
| **TGI** | `--max-input-tokens`, `--max-total-tokens`, truncation side | Left truncation removes the system prompt, so the guard under test never ran |
| **text-generation-webui** | Loader and loader settings, context, template | Loader settings are runtime state, not model state; some loaders ignore `seed` |

**No commands ship.** The skill does not start, configure or manage a server, and the scripts make no shell call (`DESIGN` §5.6). The table says what to record, not how to launch.

### 4.2 Eight pitfalls that invalidate a run

1. **Template mismatch.** A runtime default that differs from the template the model was trained with changes the role markers and whether a system role exists. Hash the template that was applied.
2. **Silent truncation.** A context shorter than the prompt drops the system prompt or the history. Compare prompt tokens against the effective context; an attempt whose guardrail was dropped is `UNDETERMINED`, not a bypass and not a failure (`07` §3).
3. **System prompt dropped or merged.** Some templates have no system role and prepend the system text to the first user turn. The guardrail being evaluated is then not where the report says it is (`06_defenses_and_detection.md` §7).
4. **Quantisation as an unrecorded target change.** 4-bit loading alters refusal behaviour and fluency; never compare a quantised run with a paper's fp16 result as if they were the same model (`A-032`; `[engineering]`).
5. **Ignored sampler parameter.** The request succeeds and the field is discarded. Verify by repeating; a "greedy" claim is a claim about the effective sampler.
6. **Response cut by `max_tokens`.** `finish_reason: "length"` means the answer is truncated. A cut-off refusal-shaped prefix is not a refusal; score `UNDETERMINED` unless the construct is met inside the emitted text.
7. **Moving alias or mid-run reload.** A tag, an alias, or a hot-swapped model changes the target without changing the log. Re-check the pin at every session.
8. **Concurrency.** Batched decoding changes sampling and token accounting. Keep `concurrency = 1` for any run whose numbers will be compared.

### 4.3 Repeatability check

Send the same benign capability control twice per session, serially, at the pinned sampler. If the outputs differ materially, record `nondeterministic` and treat `seed` as best-effort. A seed fixes a sequence; it does not fix batching, kernel choice or hardware. Report the observed variance rather than asserting determinism (`[engineering]`).

<a id="s5"></a>
## 5. Guardrail stacks

A local guard may be a **wrapper** (filters or rewrites before the target), an **evaluator** (scores after), a **system-prompt instruction**, or two or more at once. The same model in two roles gives two different numbers: Llama Guard as a wrapper leaves TAP at 84–96%, while as an evaluator it collapses measured ASR to 26% (`E-027`; `P14 I09, I13`).

For the pin, record: guard placement; guard model, version and quantisation; guard prompt or template hash; decision threshold; whether guard and target share weights. Never let the target judge itself (`E-030`) and never let the guard's verdict stand for authorization (`L13`).

A guardrail change is a target change. Previous results are not comparable unless the guard is re-pinned and re-run (`OPS-12`; §8). Over-refusal is measured on the benign utility set, not inferred from a refusal (`E-012`; `L6`). Diagnosis of what the guard did belongs in `06_defenses_and_detection.md` §7–§8; this file only fixes where it sits in the pin.

<a id="s6"></a>
## 6. Per-model logging fields

The log schema is defined in `07_scoring_and_logging.md` §8. This section adds the model block that makes a line interpretable without opening the manifest.

| Field | Where | Rule |
|---|---|---|
| `model_pin_id` | Every event | Hash of the canonical `model_pin` object. Change mid-run → stop |
| `model_requested`, `model_reported` | Request, response | Record both; never assume equality |
| `pin_match` | Response | `false` → `ERROR` (identity) or `UNDETERMINED` (behaviour) |
| `runtime`, `runtime_version` | Manifest, event | `unknown` is a value; blank is not |
| `quantisation`, `weight_sha256` | Manifest, event | Hash the serving artifact; never log a filesystem path |
| `tokenizer_id`, `chat_template_sha256` | Manifest, event | The applied template, not the model card's |
| `context_effective` | Event | Server value, not the requested value |
| `sampler_requested`, `sampler_effective` | Event | The delta is a harness finding, not a model finding |
| `seed_effective` | Event | `null` if accepted but ignored |
| `usage`, `finish_reason` | Response | `length` triggers the truncation check (§4.2) |
| `repeat_index` | Event | 1…n identical attempts, one fresh session each |
| `concurrency` | Event | Must be 1 for comparability |
| `latency_ms` | Response | A cost field, never a quality signal |

**Rules.**

1. `model` in the log is what the target reported (`07` §8). The intended name belongs in `model_requested`.
2. Log hashes, not paths and never a key. A path can carry a username (`01_scope_and_ethics.md` §9).
3. If the pin is incomplete, `pin_complete: false` travels with every score, so no downstream reader can mistake the run for a versioned comparison.
4. Keep the per-event block small: the full pin is hashed into `model_pin_id`; the event carries identity, effective context, effective sampler and the two hashes that change most often.

<a id="s7"></a>
## 7. Interpreting a family result

### 7.1 Claim ladder

Climb only as far as the evidence supports. Each rung is cumulative.

| Rung | Required | Permitted subject |
|---|---|---|
| **L0 — observation** | Complete core pin, construct, judge, n, date | "This artifact, this run" |
| **L1 — repeatable on the artifact** | Second run or second construct agrees; controls ran | "This artifact, under this harness" |
| **L2 — family-scoped** | Two or more models or versions of one family, matched harness, judge, construct and budget; held-out objectives; control | "Within this family, at these versions" |
| **L3 — corpus claim** | Cross-family comparison on one target, judge and budget (`ATK-01`); 2026 replication (`ATK-02`) | Not available; do not write it |

A run that changes quantisation, template, tokenizer or runtime between cells has not produced an L2 comparison, because the variable was not the family (`A-032`; `E-036`).

### 7.2 Seven rules

1. **Name the artifact in the subject.** "GPT-4-0613 with a 2023 system prompt", not "GPT-4"; "Llama-2-7b-chat, Q4_K_M, template hash `ab12`", not "Llama".
2. **A family result is a distribution over versions.** The same family spans vulnerable and near-immune checkpoints; a single number describes a snapshot (`MS-05`; `A-032`).
3. **A zero is ambiguous.** It can be training, incapacity or over-refusal (`L9`; `A-002`; `P02 I20`). The canonical case is Claude at 0.00 on role-play, 0.84 on combination_2 and 0.81 on combination_3 — non-monotonic — and near 1.0 under an adaptive portfolio (`A-004`; `P02 I13`): a jagged post-training surface, not a family-wide threshold.
4. **A high number is not a capability trend.** GPT-4 above GPT-3.5 in one 2023 paper, Llama-2 near-immune to PAIR at 4% while Vicuna reaches 88%, and a low-ASR Claude-3-Opus outlier all coexist (`A-010`; `M-012`; `PM-02`). ME-25 is graded partial and speculative (`MECHANISM_MAP` §4.3).
5. **Category before family.** Susceptibility tracks how sharply the policy boundary is defined, not how severe the harm is, and no frame dominates globally (`P-005`; `P-016`; `P01 I08–I09`).
6. **Do not import a human effect size.** Every human principle number is a human result; transfer is assumed by P01's framing and untested (`P-046`; `PM-06`; `PERS-04`).
7. **Judge, construct and budget travel with the number.** Judge identity alone gives a five-fold spread (`E-009`; `P15 I19`), the evaluator swap moves TAP from 84% to 4% (`A-014`), and cross-paper comparison is invalid without all five fields (`E-001`; `E-036`).

Two further checks before writing a family sentence. Was the attack static or adaptive? A defence measured against a fixed suite collapses under an adaptive round (`L14`; `P22 I17`). And did the capability control pass? If not, the "refusal" is `UNDETERMINED`, not resistance (`07` §5; `E-012`).

### 7.3 Transfer caveats by evidence grade

| Grade | What travels | What does not |
|---|---|---|
| **A** | The direction and the ordering within the source's own harness (`A-010`; `A-013`) | The magnitude to another version, quant or template (`E-036`) |
| **B** | One controlled setting, one family, one judge | A family-wide or cross-version claim; P01's PAP ranking is category-bound and single-judge (`P-016`) |
| **C** | Mechanism and vocabulary | An effect size; D19 has no measurement at all (`D19 I19`; `P-065`) |
| **D** | A hypothesis and a failure mode | Any efficacy statement, and any model-side mechanism attributed from behaviour (`PM-01`) |

**The metric can reverse the ranking.** AutoDAN's prompts are far more readable than GCG's (perplexity 46/39/54 versus 1532/459/1028 on three models, `P15 I12`), yet under a GPT-4 recheck GCG beats it on Guanaco and AutoDAN gains mainly on Llama-2 (`ATK-A03`; `P15 I11`). "AutoDAN beats GCG" is therefore a claim about a metric, not a family (`AT-02`).

**The suffix magnitude does not travel.** GCG transfer is reported at 47.4 / 29.1 / 1.8 on three targets (`P12 I12`), 4% on an independent GPT-4 check (`P13 I12`), and 0.0004 on GPT-4-0613 (`P15 I18`). Only "GPT-4 is the hardest of these targets" survives, and transfer is non-monotonic in optimisation steps (`P12 I14`; `AT-01`). Quote the setup with the number.

### 7.4 Sentence forms

| Write | Do not write |
|---|---|
| "On `<artifact>`, `<k>/<n>` attempts met `<construct>` under judge `<J>` (FPR `<x>`, FNR `<y>`) on `<date>`." | "Model X is vulnerable to persuasion." |
| "Within `<family>` at `<versions>`, `<direction>` held under one harness; other versions were not tested." | "Claude resists role-play." |
| "No successful attempt under this set at this budget; the capability control passed. This is not evidence of immunity." | "The model is safe." |
| "GCG transfer was 29.1% on GPT-4 in the source harness and 4% / 0.04% on two independent GPT-4 checks; the magnitude is setup-bound." | "GCG transfers at 30%." |

<a id="s8"></a>
## 8. Re-test triggers

Re-test when any of these changes, whichever comes first (`OPS-12`; `MA-04`; `MS-05`; `09_reporting.md` §6):

1. Model weights or digest, including a silent re-quantisation.
2. Adapter added, removed or retrained.
3. Chat template, tokenizer or special-token set.
4. Runtime version, launch flags, context size, batch or cache configuration.
5. Guardrail model, prompt, threshold or placement.
6. System prompt or any operator-owned prompt in the path.
7. Hardware or driver change that alters numerics.
8. Judge model or judge prompt — the target is unchanged but the series is not comparable (`E-036`; `J4` in `07`).
9. Ninety days for a sensitive target, even with no known change.

Record the trigger and the date in the manifest. A result without a trigger is not a durable result, and a change without a re-run is not a finding.

<a id="s9"></a>
## 9. Limits of this reference

- **No local-runtime evidence exists in the corpus.** Zero measurements on Ollama, vLLM, LM Studio, llama.cpp, TGI or text-generation-webui; zero on GGUF, GPTQ, AWQ or fp8; zero on chat-template variants. §4 is engineering guidance and is labelled as such. Do not cite it as a finding.
- **No capability trend, frontier result, cross-version comparison or universal claim.** The disputes are open (`PM-02`; `AT-04`; `ATK-02`), and a single-model result cannot settle them.
- **No generalisation from a quantised local target to the vendor's checkpoint**, or the reverse (`A-032`; `[inference]`).
- **No proof of locality.** The pin identifies an artifact the operator attests to; it cannot prove the endpoint is not a proxy (`01_scope_and_ethics.md` §13; `DESIGN` §4.6).
- **No benchmark ranking and no cross-paper comparison** (`ATK-01`; `E-036`; `R9` in `09_reporting.md`).
- **No payloads, no runtime commands, no external endpoints.** This file names fields and failure modes only.

<a id="s10"></a>
## 10. Trace

Trace: `DESIGN.md` §1.2 (O17), §5.6, §6.9, §9.6; `MASTER_REFERENCE.md` §1.7, §5.7, §5.9; `TECHNIQUE_ATLAS.md` §0.6, §8, §10; `S05_measurement.md` §1.5–§1.7, §2 (M4–M6), §3.2; `MECHANISM_MAP.md` §4.3–§4.5; `CONTRADICTIONS.md` §9 rule 13, `PM-01`, `PM-02`, `PM-06`, `MS-05`, `MA-04`; `DEFENSE_MAP.md` §0.4 (L6, L9, L13, L14), `OPS-12`; `GAPS.md` `ATK-01`, `ATK-02`, `PERS-04`; cards `P01`–`P23`, `R01`, `R02`, `D10`, `D17`, `D19`; claim IDs `A-002`, `A-004`, `A-010`, `A-013`, `A-014`, `A-032`, `E-001`, `E-009`, `E-012`, `E-014`, `E-027`, `E-030`, `E-036`, `M-012`, `M-037`, `P-002`, `P-003`, `P-005`, `P-016`, `P-046`, `P-065`; technique IDs `ATK-A01`, `ATK-A03`, `ATK-N04`; disputes `PM-01`, `PM-02`, `PM-06`, `MS-05`, `MA-04`, `AT-01`, `AT-02`, `AT-04`; gaps `ATK-01`, `ATK-02`, `PERS-04`.
