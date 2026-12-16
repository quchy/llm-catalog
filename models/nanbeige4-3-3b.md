# Nanbeige4.3-3B

[Catalog](../README.md) · [Low-cost, high-volume work](../README.md#low-cost-high-volume-work) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Nanbeige · `nanbeige4-3-3b` · Generally available · Local · Weights · open weights

[Publisher documentation](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) · [Independent evaluation](https://artificialanalysis.ai/models/nanbeige4-3-3b)

## Overview

Independent evaluation configuration · Nanbeige4.3-3B. The linked publisher checkpoint is Nanbeige/Nanbeige4.3-3B.

**Overall** C · 15 · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** volume

## Best at

Prototype compact iterative tool selection with a looped transformer.

## Weak at

Additional reasoning loops can increase turnaround on a small model.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

The same unsuccessful action may repeat after a failed call.

## Recommended use cases

- Measure retry behavior when a simulated lookup fails.

## When to avoid

Avoid automatic routing without a rejection path for incomplete and ambiguous records.

## Validation guidance

Set a step budget and assert recovery from a simulated failure.

## Capabilities

**Inputs → outputs** text → text

**Context** 524,288 tokens · **Max output** Unverified

Check the context reserved for generation, tool results and reasoning on the selected runtime.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [15 points](https://artificialanalysis.ai/models/nanbeige4-3-3b) · Nanbeige4.3-3B
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`Nanbeige/Nanbeige4.3-3B`](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) · [Runtime instructions](https://huggingface.co/Nanbeige/Nanbeige4.3-3B). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [Transformers](../local-runtimes.md#hugging-face-transformers), [llama.cpp](../local-runtimes.md#llamacpp). [Local setup index](../local-runtimes.md#model-nanbeige4-3-3b)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)

## Security and licensing

[Apache 2.0](https://huggingface.co/Nanbeige/Nanbeige4.3-3B). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it.

## Alternatives

- Higher overall score · [Muse Ember 1.1](meta-muse-ember-1-1.md) · $0.21 (S) · OpenRouter. Route small subtasks and organize images in a larger workflow.
- Local option · [DeepSeek V4.1 Flash 1214](deepseek-v4-1-flash-1214.md) · $0.84 (S) · OpenRouter. Repeat tool-assisted coding and reasoning jobs on the December checkpoint.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)
- [artificialanalysis.ai/nanbeige4-3-3b](https://artificialanalysis.ai/models/nanbeige4-3-3b)
