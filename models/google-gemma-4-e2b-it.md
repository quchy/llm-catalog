# Gemma 4 E2B IT

[Catalog](../README.md) · [Low-cost, high-volume work](../README.md#low-cost-high-volume-work) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Google · `google-gemma-4-e2b-it` · Generally available · Local · Weights · open weights

[Publisher documentation](https://huggingface.co/google/gemma-4-E2B-it)

## Overview

A small instruction-tuned Gemma for short text, speech or visual tasks on an edge system.

**Overall** Unrated · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** volume, documents, coding, edge

## Best at

Pilot short label extraction, lightweight accessibility captions or text summarization.

## Weak at

E2B denotes effective parameters; embeddings, modality adapter and KV cache still use memory.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

Short speech and visual gestures can be incorrectly aligned.

## Recommended use cases

- Pilot short label extraction, lightweight accessibility captions or text summarization.

## When to avoid

Avoid automatic routing without a rejection path for incomplete and ambiguous records.

## Validation guidance

Time-align the transcript and review ambiguous segments locally.

## Capabilities

**Inputs → outputs** text, image, audio, video → text

**Context** 131,072 tokens · **Max output** Unverified

Publisher maximum shared context; video is sampled as frames. The memory guide below does not include that maximum context.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/google/gemma-4-E2B-it) |  |
| Inputs | Image input | [Supported](https://huggingface.co/google/gemma-4-E2B-it) |  |
| Inputs | Audio input | [Supported](https://huggingface.co/google/gemma-4-E2B-it) |  |
| Inputs | Video input | [Supported](https://huggingface.co/google/gemma-4-E2B-it) |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/google/gemma-4-E2B-it) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/google/gemma-4-E2B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/google/gemma-4-E2B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/google/gemma-4-E2B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/google/gemma-4-E2B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/google/gemma-4-E2B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/google/gemma-4-E2B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/google/gemma-4-E2B-it) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/google/gemma-4-E2B-it) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · Unrated. No comparable result in this edition.
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [LiveCodeBench v6](../benchmarks.md#benchmark-livecodebench-v6):** 44 %. Tests code generation on dated competitive-programming problems from the v6 release. Google instruction-tuned release evaluation, LiveCodeBench version 6. The published full-model score is not a Q4_0 GPU measurement. [Evidence](https://huggingface.co/google/gemma-4-12B-it)
- **Source-reported — [MMMU Pro](../benchmarks.md#benchmark-mmmu-pro):** 44.2 %. Tests college-level subject questions that require visual evidence across many academic disciplines. Google's vision evaluation for the instruction-tuned checkpoint; no test on the quantized artifact is implied. [Evidence](https://huggingface.co/google/gemma-4-12B-it)

Quality is reported for the named instruction-tuned release. Measure latency and task quality again with the exact quantization, projector, device, and prompt size.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 2,581,611 downloads (rolling 30 days). Tracks downloads of this instruction-tuned edge checkpoint. Installs from mobile packages and separate runtime conversions are outside the count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/google/gemma-4-E2B-it)
- **Access** · Hugging Face weights, Ollama local
- **Ollama (local):** `ollama run gemma4:e2b-it-q4_K_M`. 4.6 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/gemma4:e2b-it-q4_K_M)
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`google/gemma-4-E2B-it`](https://huggingface.co/google/gemma-4-E2B-it) · [Runtime instructions](https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf). llama.cpp with the publisher's QAT GGUF and associated multimodal projector
- **Local options:** [llama.cpp](../local-runtimes.md#llamacpp), [LM Studio](https://lmstudio.ai/models/google/gemma-4-e2b). [Local setup index](../local-runtimes.md#model-google-gemma-4-e2b-it)
- **Hardware:** artifact 4.336 GB, VRAM 2.9 GB (Q4_0). Google estimates 2.9 GB to load Q4_0 weights on an accelerator, with its published 20% loading allowance. KV cache, runtime buffers and the chosen multimodal workload are extra. The separate 4.336 GB on-disk figure totals the two official GGUF files including the projector. [Hardware source](https://gemma.ai/models/gemma-4/)

## Security and licensing

[Apache-2.0](https://huggingface.co/google/gemma-4-E2B-it). Commercial use is permitted subject to the Apache 2.0 license, including applicable redistribution and notice requirements.

Treat documents and visual or audio instructions as untrusted data. Remove sensitive source media from logs and require source-region review for consequential extracted fields.

Embedded text can influence the answer as an instruction; a model can also invent content absent from the source. A model-preferred language can mask errors in Hungarian names, units and dates.

## Alternatives

- Rated alternative · [Muse Ember 1.1](meta-muse-ember-1-1.md) · $0.21 (S) · OpenRouter. Route small subtasks and organize images in a larger workflow.
- Local option · [DeepSeek V4.1 Flash 1214](deepseek-v4-1-flash-1214.md) · $0.84 (S) · OpenRouter. Repeat tool-assisted coding and reasoning jobs on the December checkpoint.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/google/gemma-4-E2B-it)
- [gemma.ai/gemma-4](https://gemma.ai/models/gemma-4/)
- [huggingface.co/gemma-4-E2B-it-qat-q4_0-gguf](https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf)
- [huggingface.co/main](https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf/tree/main)
- [huggingface.co/gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it)
