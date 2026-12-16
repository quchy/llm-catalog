# Amazon Ergo

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Amazon · `amazon-ergo` · Generally available · Local · Weights · restricted weights

[Publisher documentation](https://huggingface.co/Amazon-FMR/Ergo) · [Independent evaluation](https://artificialanalysis.ai/models/amazon-ergo)

## Overview

Independent evaluation configuration · Amazon Ergo. The linked publisher checkpoint is Amazon-FMR/Ergo.

**Overall** B · 38 · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** coding

## Best at

Plan repository edits and inspect build failures across dependent packages. Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Humanities & Social Sciences (28.7).

## Weak at

Sparse activation reduces work per token while the deployment still needs the full weights. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (5.6).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Amazon Ergo · 34.0% correct. Among responses outside the correct set, 22.6% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

Passing a single build target can conceal changes to another package.

## Recommended use cases

- Identify the first failing dependency in a build log.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Test all dependent targets and compare exported signatures.

## Capabilities

**Inputs → outputs** text → text

**Context** Exact limit unverified · **Max output** Unverified

Artificial Analysis lists approximately 1M tokens. Exact configuration unverified.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/Amazon-FMR/Ergo) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/Amazon-FMR/Ergo) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/Amazon-FMR/Ergo) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://huggingface.co/Amazon-FMR/Ergo) | Publisher card describes this task or evaluates it. Runtime support can vary. |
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
| Tools | Agentic workflows | [Supported](https://huggingface.co/Amazon-FMR/Ergo) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/Amazon-FMR/Ergo) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/Amazon-FMR/Ergo) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [38 points](https://artificialanalysis.ai/models/amazon-ergo) · Amazon Ergo · $1.67 per test task · 7 min/task · 17 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`Amazon-FMR/Ergo`](https://huggingface.co/Amazon-FMR/Ergo) · [Runtime instructions](https://huggingface.co/Amazon-FMR/Ergo). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [Transformers](../local-runtimes.md#hugging-face-transformers). [Local setup index](../local-runtimes.md#model-amazon-ergo)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/Amazon-FMR/Ergo)

## Security and licensing

[Amazon Ergo Open Weight License](https://huggingface.co/Amazon-FMR/Ergo). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it.

## Alternatives

- Higher overall score · [GPT-6.2 Sol](openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Local option · [Kimi K3.1 Pro](kimi-k3-1-pro.md) · $2.04 (M) · OpenRouter. Trace a defect through a large repository and propose a coordinated patch.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/Amazon-FMR/Ergo)
- [artificialanalysis.ai/amazon-ergo](https://artificialanalysis.ai/models/amazon-ergo)
