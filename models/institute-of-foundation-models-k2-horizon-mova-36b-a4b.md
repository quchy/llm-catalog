# K2 Horizon MoVA 36B A4B

[Catalog](../README.md) · [Reasoning and research](../README.md#reasoning-and-research) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Institute of Foundation Models · `institute-of-foundation-models-k2-horizon-mova-36b-a4b` · Generally available · Local · Weights · open weights

[Publisher documentation](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) · [Independent evaluation](https://artificialanalysis.ai/models/k2-horizon-mova-36b-a4b)

## Overview

Independent evaluation configuration · K2 Horizon MoVA 36B A4B. The linked publisher checkpoint is IFM/K2-Horizon-MoVA-36B-A4B.

**Overall** C · 14 · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** reasoning

## Best at

Compare sparse and dense inference on the same long reasoning problem.

## Weak at

An active parameter count of 4B understates the storage needed for all experts.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A shortcut may ignore a constraint outside the immediately relevant paragraph.

## Recommended use cases

- Check a long list of constraints against a proposed schedule.

## When to avoid

Avoid unsourced conclusions when the reasoning cannot be reproduced independently.

## Validation guidance

Insert an exception far from the question and verify its effect.

## Capabilities

**Inputs → outputs** text → text

**Context** 524,288 tokens · **Max output** Unverified

Check the context reserved for generation, tool results and reasoning on the selected runtime.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | Undocumented |  |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [14 points](https://artificialanalysis.ai/models/k2-horizon-mova-36b-a4b) · K2 Horizon MoVA 36B A4B
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`IFM/K2-Horizon-MoVA-36B-A4B`](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) · [Runtime instructions](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [Transformers](../local-runtimes.md#hugging-face-transformers). [Local setup index](../local-runtimes.md#model-institute-of-foundation-models-k2-horizon-mova-36b-a4b)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B)

## Security and licensing

[Apache 2.0](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it.

## Alternatives

- Higher overall score · [Claude Fable 5.2](anthropic-claude-fable-5-2.md) · $24 (XXL) · Anthropic. Reconcile conflicting engineering evidence across a long investigation.
- Local option · [DeepSeek V4 Pro (0813)](deepseek-v4-pro-0813.md) · $3.432 (L) · DeepSeek. Reason about long text specifications and code-heavy decisions.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B)
- [artificialanalysis.ai/k2-horizon-mova-36b-a4b](https://artificialanalysis.ai/models/k2-horizon-mova-36b-a4b)
