# Qwen3.8-Flash-Next

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Alibaba · `alibaba-qwen3-8-flash-next` · Generally available · Hybrid · Weights · restricted weights

[Publisher documentation](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) · [Independent evaluation](https://artificialanalysis.ai/models/qwen3-8-flash-next)

## Overview

Independent evaluation configuration · Qwen3.8-Flash-Next. The linked publisher checkpoint is Qwen/Qwen3.8-Flash-Next.

**Overall** B · 28 · **Coding** Unrated · **Reference cost** $0.4 (S) · OpenRouter

**Tags** documents, image input, video input

## Best at

Review image sequences alongside multilingual incident descriptions.

## Weak at

The native checkpoint window differs from extended serving configurations.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

The summary may attribute one scene's text to another scene.

## Recommended use cases

- Locate the first screenshot that contradicts a translated incident note.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Align each quoted phrase with a specific frame.

## Capabilities

**Inputs → outputs** text, image, video → text

**Context** 262,144 tokens · **Max output** 32,768 tokens

Check the context reserved for generation, tool results and reasoning on the selected runtime. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) |  |
| Inputs | Image input | [Supported](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | [Supported](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for qwen/qwen3.8-flash-next only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for qwen/qwen3.8-flash-next only |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [28 points](https://artificialanalysis.ai/models/qwen3-8-flash-next) · Qwen3.8-Flash-Next · $0.57 per test task · 27.2 min/task · 68.67 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `qwen/qwen3.8-flash-next` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/qwen/qwen3.8-flash-next) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.15 / $0.5 per million tokens. Estimated input / output / overall: $0.3 (S) / $0.1 (S) / $0.4 (S). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 262,144 tokens · output limit 32,768

## Hardware and local inference

- **Run locally:** [`Qwen/Qwen3.8-Flash-Next`](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) · [Runtime instructions](https://huggingface.co/Qwen/Qwen3.8-Flash-Next). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [Transformers](../local-runtimes.md#hugging-face-transformers). [Local setup index](../local-runtimes.md#model-alibaba-qwen3-8-flash-next)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)

## Security and licensing

[Qwen Community License 1.0](https://huggingface.co/Qwen/Qwen3.8-Flash-Next). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Lower reference cost · [Qwen4 35B A3B](alibaba-qwen4-35b-a3b.md) · $0.0768 (S) · OpenRouter. Prototype a local visual assistant using a sparse checkpoint.
- Local option · [Ling 3.2 Flash](inclusionai-ling-3-2-flash.md) · $0.78 (S) · OpenRouter. Extract evidence from illustrated reports and short video sequences.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- [artificialanalysis.ai/qwen3-8-flash-next](https://artificialanalysis.ai/models/qwen3-8-flash-next)
- [openrouter.ai/qwen3.8-flash-next](https://openrouter.ai/qwen/qwen3.8-flash-next)
