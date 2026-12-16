# Gemma 4 26B A4B IT

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Google · `google-gemma-4-26b-a4b-it` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/google/gemma-4-26B-A4B-it) · [Independent evaluation](https://artificialanalysis.ai/models/gemma-4-26b-a4b)

## Overview

Independent evaluation configuration · Gemma 4 26B A4B Reasoning. The linked publisher checkpoint is google/gemma-4-26B-A4B-it.

**Overall** C · 4 · **Coding** Unrated · **Reference cost** $0.234 (S) · OpenRouter

**Tags** documents, image input, video input

## Best at

Evaluate local image reasoning on a sparse multimodal checkpoint.

## Weak at

A sparse 26B model still needs the full checkpoint available during inference.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

The model can confuse objects across similar frames.

## Recommended use cases

- Identify a changed object between two inspection frames.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Test paired frames with one changed object and verify its position.

## Capabilities

**Inputs → outputs** text, image, video → text

**Context** 262,144 tokens · **Max output** 235,929 tokens

Check the context reserved for generation, tool results and reasoning on the selected runtime. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/google/gemma-4-26B-A4B-it) |  |
| Inputs | Image input | [Supported](https://huggingface.co/google/gemma-4-26B-A4B-it) |  |
| Inputs | Audio input | [Unsupported](https://huggingface.co/google/gemma-4-26B-A4B-it) | Gemma 4 family audio support applies to E2B, E4B and 12B. |
| Inputs | Video input | [Supported](https://huggingface.co/google/gemma-4-26B-A4B-it) |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/google/gemma-4-26B-A4B-it) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/google/gemma-4-26B-A4B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/google/gemma-4-26B-A4B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/google/gemma-4-26B-A4B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/google/gemma-4-26B-A4B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for google/gemma-4-26b-a4b-it only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/google/gemma-4-26B-A4B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/google/gemma-4-26B-A4B-it) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/google/gemma-4-26B-A4B-it) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/google/gemma-4-26B-A4B-it) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [4 points](https://artificialanalysis.ai/models/gemma-4-26b-a4b) · Gemma 4 26B A4B Reasoning · $0.15 per test task · 15.4 min/task · 21.43 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `google/gemma-4-26b-a4b-it` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/google/gemma-4-26b-a4b-it) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.09 / $0.27 per million tokens. Estimated input / output / overall: $0.18 (S) / $0.054 (S) / $0.234 (S). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 262,144 tokens · output limit 235,929

## Hardware and local inference

- **Run locally:** [`google/gemma-4-26B-A4B-it`](https://huggingface.co/google/gemma-4-26B-A4B-it) · [Runtime instructions](https://huggingface.co/google/gemma-4-26B-A4B-it). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [Transformers](../local-runtimes.md#hugging-face-transformers), [llama.cpp](../local-runtimes.md#llamacpp). [Local setup index](../local-runtimes.md#model-google-gemma-4-26b-a4b-it)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/google/gemma-4-26B-A4B-it)

## Security and licensing

[Apache 2.0](https://huggingface.co/google/gemma-4-26B-A4B-it). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Lower reference cost · [Qwen4 35B A3B](alibaba-qwen4-35b-a3b.md) · $0.0768 (S) · OpenRouter. Prototype a local visual assistant using a sparse checkpoint.
- Local option · [Ling 3.2 Flash](inclusionai-ling-3-2-flash.md) · $0.78 (S) · OpenRouter. Extract evidence from illustrated reports and short video sequences.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/google/gemma-4-26B-A4B-it)
- [artificialanalysis.ai/gemma-4-26b-a4b](https://artificialanalysis.ai/models/gemma-4-26b-a4b)
- [openrouter.ai/gemma-4-26b-a4b-it](https://openrouter.ai/google/gemma-4-26b-a4b-it)
