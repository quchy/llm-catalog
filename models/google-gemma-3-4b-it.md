# Gemma 3 4B IT

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Google · `google-gemma-3-4b-it` · Generally available · Local · Weights · restricted weights

[Publisher documentation](https://huggingface.co/google/gemma-3-4b-it)

## Overview

A small instruction-tuned text and image model for synthetic document and chart interpretation.

**Overall** Unrated · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** documents, edge, multilingual

## Best at

Try a visual question over a single page or a concise caption as an inexpensive baseline.

## Weak at

Small type and dense tables need task-specific tests; high image resolution consumes tokens.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A missing value may be filled from the adjacent row.

## Recommended use cases

- Try a visual question over a single page or a concise caption as an inexpensive baseline.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Include blank cells in an annotated document fixture.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 131,072 tokens · **Max output** Unverified

The 4B release has a 128K context window. Visual tokens and output share the available context.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/google/gemma-3-4b-it) |  |
| Inputs | Image input | [Supported](https://huggingface.co/google/gemma-3-4b-it) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/google/gemma-3-4b-it) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/google/gemma-3-4b-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/google/gemma-3-4b-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/google/gemma-3-4b-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/google/gemma-3-4b-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | Undocumented |  |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | Undocumented |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/google/gemma-3-4b-it) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/google/gemma-3-4b-it) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · Unrated. No comparable result in this edition.
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [DocVQA](../benchmarks.md#benchmark-docvqa):** 75.8 %. Tests whether a model can locate a short answer on a document page, for example a value beside a field label. Google's multimodal evaluation table, Gemma 3 instruction-tuned 4B checkpoint. This is the publisher's model result, not a local GGUF evaluation. [Evidence](https://gemma.ai/models/gemma-3/)

Quality is reported for the named instruction-tuned release. Measure latency and task quality again with the exact quantization, projector, device, and prompt size.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 904,574 downloads (rolling 30 days). Tracks downloads of the official 4B instruction-tuned checkpoint. Other repositories for QAT or GGUF files have independent counters. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/google/gemma-3-4b-it)
- **Access** · Hugging Face weights, Ollama local
- **Ollama (local):** `ollama run gemma3:4b-it-q4_K_M`. 3.4 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/gemma3:4b-it-q4_K_M)
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`google/gemma-3-4b-it`](https://huggingface.co/google/gemma-3-4b-it) · [Runtime instructions](https://huggingface.co/google/gemma-3-4b-it-qat-q4_0-gguf). llama.cpp with the publisher's QAT GGUF and associated multimodal projector
- **Local options:** [llama.cpp](../local-runtimes.md#llamacpp), [LM Studio](https://lmstudio.ai/models/google/gemma-3-4b). [Local setup index](../local-runtimes.md#model-google-gemma-3-4b-it)
- **Hardware:** artifact 4.006 GB, VRAM 2.6 GB (QAT int4 / GGUF Q4_0). Google's 2.6 GB figure is an int4 GPU weights-loading estimate, excluding KV cache. The GGUF and FP16 projector together are 4.006 GB of downloads; projector, runtime and visual workload add to an actual serving footprint. [Hardware source](https://developers.googleblog.com/en/gemma-3-quantized-aware-trained-state-of-the-art-ai-to-consumer-gpus/)

## Security and licensing

[Gemma Terms of Use](https://gemma.ai/resources/terms/). Commercial use is available subject to the Gemma Terms, prohibited-use policy, and distribution and notice obligations.

Treat documents and visual or audio instructions as untrusted data. Remove sensitive source media from logs and require source-region review for consequential extracted fields.

Embedded text can influence the answer as an instruction; a model can also invent content absent from the source. A model-preferred language can mask errors in Hungarian names, units and dates.

## Alternatives

- Rated alternative · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Local option · [Ling 3.2 Flash](inclusionai-ling-3-2-flash.md) · $0.78 (S) · OpenRouter. Extract evidence from illustrated reports and short video sequences.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/google/gemma-3-4b-it)
- [gemma.ai/terms](https://gemma.ai/resources/terms/)
- [developers.googleblog.com/gemma-3-quantized-aware-trained-state-of-the-art-ai-to-consumer-gpus](https://developers.googleblog.com/en/gemma-3-quantized-aware-trained-state-of-the-art-ai-to-consumer-gpus/)
- [huggingface.co/gemma-3-4b-it-qat-q4_0-gguf](https://huggingface.co/google/gemma-3-4b-it-qat-q4_0-gguf)
- [huggingface.co/main](https://huggingface.co/google/gemma-3-4b-it-qat-q4_0-gguf/tree/main)
- [gemma.ai/gemma-3](https://gemma.ai/models/gemma-3/)
