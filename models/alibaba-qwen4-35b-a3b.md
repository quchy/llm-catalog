# Qwen4 35B A3B

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Alibaba · `alibaba-qwen4-35b-a3b` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [Independent evaluation](https://artificialanalysis.ai/models/qwen4-35b-a3b)

## Overview

Independent evaluation configuration · Qwen4 35B A3B Xhigh. The linked publisher checkpoint is Qwen/Qwen4-35B-A3B.

**Overall** C · 25 · **Coding** Unrated · **Reference cost** $0.0768 (S) · OpenRouter

**Tags** documents, image input, video input

## Best at

Prototype a local visual assistant using a sparse checkpoint. Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Science, Engineering & Mathematics (15.8).

## Weak at

Serving providers may reserve different context budgets from the native checkpoint. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (-12.9).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Qwen4 35B A3B (Xhigh) · 18.9% correct. Among responses outside the correct set, 20.4% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

A small active parameter count can give an unrealistic memory estimate.

## Recommended use cases

- Compare two equipment photos and identify the changed setting.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Measure full resident memory and check answers after a long prompt.

## Capabilities

**Inputs → outputs** text, image, video → text

**Context** 1,048,576 tokens · **Max output** 65,536 tokens

Check the context reserved for generation, tool results and reasoning on the selected runtime. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/Qwen/Qwen4-35B-A3B) |  |
| Inputs | Image input | [Supported](https://huggingface.co/Qwen/Qwen4-35B-A3B) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | [Supported](https://huggingface.co/Qwen/Qwen4-35B-A3B) |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/Qwen/Qwen4-35B-A3B) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/Qwen/Qwen4-35B-A3B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://huggingface.co/Qwen/Qwen4-35B-A3B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for qwen/qwen4-35b-a3b only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for qwen/qwen4-35b-a3b only |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/Qwen/Qwen4-35B-A3B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/Qwen/Qwen4-35B-A3B) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/Qwen/Qwen4-35B-A3B) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [25 points](https://artificialanalysis.ai/models/qwen4-35b-a3b) · Qwen4 35B A3B Xhigh · $0.55 per test task · 30.7 min/task · 50.98 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `qwen/qwen4-35b-a3b` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/qwen/qwen4-35b-a3b) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.024 / $0.144 per million tokens. Estimated input / output / overall: $0.048 (S) / $0.0288 (S) / $0.0768 (S). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 65,536

## Hardware and local inference

- **Run locally:** [`Qwen/Qwen4-35B-A3B`](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [Runtime instructions](https://huggingface.co/Qwen/Qwen4-35B-A3B). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [Transformers](../local-runtimes.md#hugging-face-transformers), [llama.cpp](../local-runtimes.md#llamacpp). [Local setup index](../local-runtimes.md#model-alibaba-qwen4-35b-a3b)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/Qwen/Qwen4-35B-A3B)

## Security and licensing

[Apache 2.0](https://huggingface.co/Qwen/Qwen4-35B-A3B). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Local option · [Ling 3.2 Flash](inclusionai-ling-3-2-flash.md) · $0.78 (S) · OpenRouter. Extract evidence from illustrated reports and short video sequences.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [artificialanalysis.ai/qwen4-35b-a3b](https://artificialanalysis.ai/models/qwen4-35b-a3b)
- [openrouter.ai/qwen4-35b-a3b](https://openrouter.ai/qwen/qwen4-35b-a3b)
