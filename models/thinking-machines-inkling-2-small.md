# Inkling 2 Small

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Thinking Machines · `thinking-machines-inkling-2-small` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/thinkingmachines/Inkling-2-Small) · [Independent evaluation](https://artificialanalysis.ai/models/inkling-2-small)

## Overview

Independent evaluation configuration · Inkling 2 Small. The linked publisher checkpoint is thinkingmachines/Inkling-2-Small.

**Overall** B · 31 · **Coding** Unrated · **Reference cost** $0.4 (S) · OpenRouter

**Tags** documents, image input

## Best at

Answer questions about screenshots paired with technical instructions. Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Science, Engineering & Mathematics (23.2).

## Weak at

The image interface alone cannot establish event order across a live interaction. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (4).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Inkling 2 Small · 33.8% correct. Among responses outside the correct set, 26.7% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

Small labels may be confused with nearby values.

## Recommended use cases

- Read the status of each cell in a settings panel.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Crop a known region and compare the extracted string with its label.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 1,048,576 tokens · **Max output** 943,718 tokens

OpenRouter lists this context for thinkingmachines/inkling-2-small. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Small) |  |
| Inputs | Image input | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Small) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Small) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Small) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Small) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Small) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for thinkingmachines/inkling-2-small only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for thinkingmachines/inkling-2-small only |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Small) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Small) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Small) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [31 points](https://artificialanalysis.ai/models/inkling-2-small) · Inkling 2 Small · $1.18 per test task · 18 min/task · 36.13 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `thinkingmachines/inkling-2-small` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/thinkingmachines/inkling-2-small) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.15 / $0.5 per million tokens. Estimated input / output / overall: $0.3 (S) / $0.1 (S) / $0.4 (S). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 943,718

## Hardware and local inference

- **Run locally:** [`thinkingmachines/Inkling-2-Small`](https://huggingface.co/thinkingmachines/Inkling-2-Small) · [Runtime instructions](https://huggingface.co/thinkingmachines/Inkling-2-Small). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang). [Local setup index](../local-runtimes.md#model-thinking-machines-inkling-2-small)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/thinkingmachines/Inkling-2-Small)

## Security and licensing

[Apache 2.0](https://huggingface.co/thinkingmachines/Inkling-2-Small). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Lower reference cost · [Qwen4 35B A3B](alibaba-qwen4-35b-a3b.md) · $0.0768 (S) · OpenRouter. Prototype a local visual assistant using a sparse checkpoint.
- Local option · [Ling 3.2 Flash](inclusionai-ling-3-2-flash.md) · $0.78 (S) · OpenRouter. Extract evidence from illustrated reports and short video sequences.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/thinkingmachines/Inkling-2-Small)
- [artificialanalysis.ai/inkling-2-small](https://artificialanalysis.ai/models/inkling-2-small)
- [openrouter.ai/inkling-2-small](https://openrouter.ai/thinkingmachines/inkling-2-small)
