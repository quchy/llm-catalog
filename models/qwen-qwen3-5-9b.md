# Qwen3.5 9B

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Qwen (Alibaba Cloud) · `qwen-qwen3-5-9b` · Generally available · Local · Weights · open weights

[Publisher documentation](https://huggingface.co/Qwen/Qwen3.5-9B)

## Overview

A native vision-language checkpoint for questions over images, video and text, including document layouts.

**Overall** Unrated · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** documents, multilingual, vision

## Best at

Evaluate extraction from screenshots or scanned pages using the card's image-processing examples.

## Weak at

Model context does not guarantee legibility. Resizing, visual-token limits and reading order can change field values.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

Merged table cells can shift dates between columns.

## Recommended use cases

- Evaluate extraction from screenshots or scanned pages using the card's image-processing examples.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Require row and column coordinates and validate the date range.

## Capabilities

**Inputs → outputs** text, image, video → text

**Context** 262,144 tokens · **Max output** Unverified

Native limit is 262,144 tokens. The publisher describes a separately configured YaRN extension to 1,010,000; runtime memory and quality can change.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/Qwen/Qwen3.5-9B) |  |
| Inputs | Image input | [Supported](https://huggingface.co/Qwen/Qwen3.5-9B) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | [Supported](https://huggingface.co/Qwen/Qwen3.5-9B) |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/Qwen/Qwen3.5-9B) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/Qwen/Qwen3.5-9B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/Qwen/Qwen3.5-9B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/Qwen/Qwen3.5-9B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/Qwen/Qwen3.5-9B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/Qwen/Qwen3.5-9B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/Qwen/Qwen3.5-9B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/Qwen/Qwen3.5-9B) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/Qwen/Qwen3.5-9B) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · Unrated. No comparable result in this edition.
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [MMMU-Pro](../benchmarks.md#benchmark-mmmu-pro):** 70.1 %. Tests college-level subject questions that require visual evidence across many academic disciplines. Qwen3.5-9B column in the publisher vision-language evaluation table. Score reflects that model's evaluation setup. [Evidence](https://huggingface.co/Qwen/Qwen3.5-9B)
- **Source-reported — [MMLongBench-Doc](../benchmarks.md#benchmark-mmlongbench-doc):** 57.7 score. Tests whether a model can answer questions from text, charts, tables, or layouts in long PDFs, sometimes using evidence from multiple pages. Publisher visual-document evaluation for the named 9B checkpoint; compare within this table only. [Evidence](https://huggingface.co/Qwen/Qwen3.5-9B)

Time-to-first-token depends on image resolution, frame sampling and text context. No exact local speed profile was verified.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 4,420,610 downloads (rolling 30 days). Tracks this multimodal checkpoint's downloads. Text and visual workloads share the same repository counter. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/Qwen/Qwen3.5-9B)
- **Access** · Hugging Face weights, Ollama local
- **Ollama (local):** `ollama run qwen3.5:9b`. 7.6 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/qwen3.5:9b)
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`Qwen/Qwen3.5-9B`](https://huggingface.co/Qwen/Qwen3.5-9B) · [Runtime instructions](https://huggingface.co/Qwen/Qwen3.5-9B). Transformers or SGLang with the release's multimodal processor
- **Local options:** [Transformers](../local-runtimes.md#hugging-face-transformers), [SGLang](../local-runtimes.md#sglang), [LM Studio](https://lmstudio.ai/models/qwen/qwen3.5-9b). [Local setup index](../local-runtimes.md#model-qwen-qwen3-5-9b)
- **Hardware:** artifact 19.306 GB (BF16). The four publisher safetensors shards total 19.306 GB on disk. Working memory with visual inputs and KV cache was not verified for a named GPU and context. [Hardware source](https://huggingface.co/Qwen/Qwen3.5-9B/tree/main)

## Security and licensing

[Apache-2.0](https://huggingface.co/Qwen/Qwen3.5-9B). Commercial use is permitted subject to the Apache 2.0 license, including applicable redistribution and notice requirements.

Use explicit validation for extracted numerical fields and retain source locations for review. Treat visual content and OCR text as untrusted input.

Table cells or dates can be swapped despite fluent surrounding text. Scanned instructions can distract the model from the extraction task.

## Alternatives

- Rated alternative · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Local option · [Ling 3.2 Flash](inclusionai-ling-3-2-flash.md) · $0.78 (S) · OpenRouter. Extract evidence from illustrated reports and short video sequences.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/Qwen/Qwen3.5-9B)
- [huggingface.co/main](https://huggingface.co/Qwen/Qwen3.5-9B/tree/main)
- [huggingface.co/config.json](https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/config.json)
