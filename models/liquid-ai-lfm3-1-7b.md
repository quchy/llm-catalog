# LFM3-1.7B

[Catalog](../README.md) · [Low-cost, high-volume work](../README.md#low-cost-high-volume-work) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Liquid AI · `liquid-ai-lfm3-1-7b` · Generally available · Local · Weights · restricted weights

[Publisher documentation](https://huggingface.co/LiquidAI/LFM3-1.7B) · [Independent evaluation](https://artificialanalysis.ai/models/lfm3-1-7b)

## Overview

Independent evaluation configuration · LFM3-1.7B. The linked publisher checkpoint is LiquidAI/LFM3-1.7B.

**Overall** C · 6 · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** volume

## Best at

Run narrow on-device routing and tool selection tasks.

## Weak at

Broad knowledge recall is a poor fit for a small specialized on-device deployment.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A short prompt can omit the distinguishing detail between two tools.

## Recommended use cases

- Route offline requests to one of three local functions.

## When to avoid

Avoid automatic routing without a rejection path for incomplete and ambiguous records.

## Validation guidance

Include close alternatives and test explicit no-action cases.

## Capabilities

**Inputs → outputs** text → text

**Context** 262,144 tokens · **Max output** Unverified

Check the context reserved for generation, tool results and reasoning on the selected runtime.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/LiquidAI/LFM3-1.7B) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/LiquidAI/LFM3-1.7B) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/LiquidAI/LFM3-1.7B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/LiquidAI/LFM3-1.7B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/LiquidAI/LFM3-1.7B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/LiquidAI/LFM3-1.7B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/LiquidAI/LFM3-1.7B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/LiquidAI/LFM3-1.7B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/LiquidAI/LFM3-1.7B) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/LiquidAI/LFM3-1.7B) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [6 points](https://artificialanalysis.ai/models/lfm3-1-7b) · LFM3-1.7B · $0.17 per test task · 5.5 min/task · 10.34 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`LiquidAI/LFM3-1.7B`](https://huggingface.co/LiquidAI/LFM3-1.7B) · [Runtime instructions](https://huggingface.co/LiquidAI/LFM3-1.7B). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [Transformers](../local-runtimes.md#hugging-face-transformers), [llama.cpp](../local-runtimes.md#llamacpp). [Local setup index](../local-runtimes.md#model-liquid-ai-lfm3-1-7b)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/LiquidAI/LFM3-1.7B)

## Security and licensing

[lfm 1.0](https://huggingface.co/LiquidAI/LFM3-1.7B). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it.

## Alternatives

- Higher overall score · [Muse Ember 1.1](meta-muse-ember-1-1.md) · $0.21 (S) · OpenRouter. Route small subtasks and organize images in a larger workflow.
- Local option · [DeepSeek V4.1 Flash 1214](deepseek-v4-1-flash-1214.md) · $0.84 (S) · OpenRouter. Repeat tool-assisted coding and reasoning jobs on the December checkpoint.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/LiquidAI/LFM3-1.7B)
- [artificialanalysis.ai/lfm3-1-7b](https://artificialanalysis.ai/models/lfm3-1-7b)
