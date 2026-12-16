# Gemma 4 12B IT

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Google · `google-gemma-4-12b-it` · Generally available · Local · Weights · open weights

[Publisher documentation](https://huggingface.co/google/gemma-4-12B-it) · [Independent evaluation](https://artificialanalysis.ai/models/gemma-4-12b)

## Overview

A unified model for grounded document questions, text, images and short audio or video.

**Overall** C · 3 · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** documents, coding, multilingual, consumer-gpu

## Best at

Try screenshots or forms with question answering; the same release has a published code benchmark.

## Weak at

Large contexts and visual inputs add memory and latency; inspect layout and numeric extraction separately.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

Audio and visible events can be linked at the wrong moment.

## Recommended use cases

- Ground questions in images and short recordings with a unified checkpoint.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Check event timestamps against independently labeled clips.

## Capabilities

**Inputs → outputs** text, image, audio, video → text

**Context** 262,144 tokens · **Max output** Unverified

Publisher maximum shared context; video is sampled as frames. The hardware section does not include that maximum context.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/google/gemma-4-12B-it) |  |
| Inputs | Image input | [Supported](https://huggingface.co/google/gemma-4-12B-it) |  |
| Inputs | Audio input | [Supported](https://huggingface.co/google/gemma-4-12B-it) |  |
| Inputs | Video input | [Supported](https://huggingface.co/google/gemma-4-12B-it) |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/google/gemma-4-12B-it) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/google/gemma-4-12B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/google/gemma-4-12B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/google/gemma-4-12B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/google/gemma-4-12B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/google/gemma-4-12B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/google/gemma-4-12B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/google/gemma-4-12B-it) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/google/gemma-4-12B-it) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [3 points](https://artificialanalysis.ai/models/gemma-4-12b) · Gemma 4 12B Reasoning
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [LiveCodeBench v6](../benchmarks.md#benchmark-livecodebench-v6):** 72 %. Tests code generation on dated competitive-programming problems from the v6 release. Google instruction-tuned release evaluation, LiveCodeBench version 6. The published full-model score is not a Q4_0 GPU measurement. [Evidence](https://huggingface.co/google/gemma-4-12B-it)
- **Source-reported — [MMMU Pro](../benchmarks.md#benchmark-mmmu-pro):** 69.1 %. Tests college-level subject questions that require visual evidence across many academic disciplines. Google's vision evaluation for the instruction-tuned checkpoint; no test on the quantized artifact is implied. [Evidence](https://huggingface.co/google/gemma-4-12B-it)

Quality is reported for the named instruction-tuned release. Measure latency and task quality again with the exact quantization, projector, device, and prompt size.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 1,384,094 downloads (rolling 30 days). Tracks downloads from the 12B instruction-tuned repository. Separate quantized packages and hosted API calls are outside the count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/google/gemma-4-12B-it)
- **Access** · Hugging Face weights, Ollama local
- **Ollama (local):** `ollama run gemma4:12b-it-q4_K_M`. 8 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/gemma4:12b-it-q4_K_M)
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`google/gemma-4-12B-it`](https://huggingface.co/google/gemma-4-12B-it) · [Runtime instructions](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf). llama.cpp with the publisher's QAT GGUF and associated multimodal projector
- **Local options:** [llama.cpp](../local-runtimes.md#llamacpp), [LM Studio](https://lmstudio.ai/models/google/gemma-4-12b). [Local setup index](../local-runtimes.md#model-google-gemma-4-12b-it)
- **Hardware:** artifact 7.151 GB, VRAM 6.7 GB (Q4_0). Google estimates 6.7 GB to load Q4_0 weights on an accelerator, with its published 20% loading allowance. KV cache, runtime buffers and the chosen multimodal workload are extra. The separate 7.151 GB on-disk figure totals the two official GGUF files including the projector. [Hardware source](https://gemma.ai/models/gemma-4/)

## Security and licensing

[Apache-2.0](https://huggingface.co/google/gemma-4-12B-it). Commercial use is permitted subject to the Apache 2.0 license, including applicable redistribution and notice requirements.

Treat documents and visual or audio instructions as untrusted data. Remove sensitive source media from logs and require source-region review for consequential extracted fields.

Embedded text can influence the answer as an instruction; a model can also invent content absent from the source. A model-preferred language can mask errors in Hungarian names, units and dates.

## Alternatives

- Higher overall score · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Local option · [Ling 3.2 Flash](inclusionai-ling-3-2-flash.md) · $0.78 (S) · OpenRouter. Extract evidence from illustrated reports and short video sequences.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/google/gemma-4-12B-it)
- [gemma.ai/gemma-4](https://gemma.ai/models/gemma-4/)
- [huggingface.co/gemma-4-12B-it-qat-q4_0-gguf](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf)
- [huggingface.co/main](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/tree/main)
