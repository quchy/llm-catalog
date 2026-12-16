# Inkling 2 Mini

[Catalog](../README.md) · [Low-cost, high-volume work](../README.md#low-cost-high-volume-work) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Thinking Machines · `thinking-machines-inkling-2-mini` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/thinkingmachines/Inkling-2-Mini) · [Independent evaluation](https://artificialanalysis.ai/models/inkling-2-mini)

## Overview

Independent evaluation configuration · Inkling 2 Mini. The linked publisher checkpoint is thinkingmachines/Inkling-2-Mini.

**Overall** C · 20 · **Coding** Unrated · **Reference cost** $0.21 (S) · OpenRouter

**Tags** volume, image input

## Best at

Triage short image and text pairs with a smaller general model.

## Weak at

A single image may omit the prior state needed to interpret an icon.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A tiny change in a status icon may go unnoticed.

## Recommended use cases

- Route screenshots with different connection indicators.

## When to avoid

Avoid automatic routing without a rejection path for incomplete and ambiguous records.

## Validation guidance

Compare paired images that differ in exactly one icon.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 1,048,576 tokens · **Max output** 943,718 tokens

OpenRouter lists this context for thinkingmachines/inkling-2-mini. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Mini) |  |
| Inputs | Image input | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Mini) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Mini) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for thinkingmachines/inkling-2-mini only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for thinkingmachines/inkling-2-mini only |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [20 points](https://artificialanalysis.ai/models/inkling-2-mini) · Inkling 2 Mini · $0.59 per test task · 20.8 min/task · 47.52 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `thinkingmachines/inkling-2-mini` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/thinkingmachines/inkling-2-mini) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.075 / $0.3 per million tokens. Estimated input / output / overall: $0.15 (S) / $0.06 (S) / $0.21 (S). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 943,718

## Hardware and local inference

- **Run locally:** [`thinkingmachines/Inkling-2-Mini`](https://huggingface.co/thinkingmachines/Inkling-2-Mini) · [Runtime instructions](https://huggingface.co/thinkingmachines/Inkling-2-Mini). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [llama.cpp](../local-runtimes.md#llamacpp). [Local setup index](../local-runtimes.md#model-thinking-machines-inkling-2-mini)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/thinkingmachines/Inkling-2-Mini)

## Security and licensing

[Apache 2.0](https://huggingface.co/thinkingmachines/Inkling-2-Mini). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Muse Ember 1.1](meta-muse-ember-1-1.md) · $0.21 (S) · OpenRouter. Route small subtasks and organize images in a larger workflow.
- Lower reference cost · [Solar Mini 4.5](upstage-solar-mini-4-5.md) · $0.084 (S) · OpenRouter. Route short English requests to a bounded set of tools.
- Local option · [DeepSeek V4.1 Flash 1214](deepseek-v4-1-flash-1214.md) · $0.84 (S) · OpenRouter. Repeat tool-assisted coding and reasoning jobs on the December checkpoint.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [artificialanalysis.ai/inkling-2-mini](https://artificialanalysis.ai/models/inkling-2-mini)
- [openrouter.ai/inkling-2-mini](https://openrouter.ai/thinkingmachines/inkling-2-mini)
