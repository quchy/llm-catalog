# A.X-K2

[Catalog](../README.md) · [Multilingual extraction and summarization](../README.md#multilingual-extraction-and-summarization) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

SK Telecom · `sk-telecom-a-x-k2` · Generally available · Local · Weights · open weights

[Publisher documentation](https://huggingface.co/skt/A.X-K2) · [Independent evaluation](https://artificialanalysis.ai/models/a-x-k2)

## Overview

Independent evaluation configuration · A.X-K2. The linked publisher checkpoint is skt/A.X-K2.

**Overall** C · 9 · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** multilingual

## Best at

Evaluate Korean and English agent tasks with structured tool requests.

## Weak at

The extended window exceeds the native training length. Evaluate retrieval at the exact deployment length.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

Mixed-language entity names may be normalized inconsistently.

## Recommended use cases

- Match Korean and English project names to a shared glossary.

## When to avoid

Avoid issuing binding translations without review by someone fluent in the target language.

## Validation guidance

Use a bilingual entity dictionary and inspect unmatched names.

## Capabilities

**Inputs → outputs** text → text

**Context** 262,144 tokens · **Max output** Unverified

Check the context reserved for generation, tool results and reasoning on the selected runtime.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/skt/A.X-K2) |  |
| Inputs | Image input | [Unsupported](https://huggingface.co/skt/A.X-K2) |  |
| Inputs | Audio input | [Unsupported](https://huggingface.co/skt/A.X-K2) |  |
| Inputs | Video input | [Unsupported](https://huggingface.co/skt/A.X-K2) |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/skt/A.X-K2) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/skt/A.X-K2) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/skt/A.X-K2) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/skt/A.X-K2) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/skt/A.X-K2) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | Undocumented |  |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/skt/A.X-K2) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/skt/A.X-K2) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/skt/A.X-K2) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [9 points](https://artificialanalysis.ai/models/a-x-k2) · A.X-K2
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`skt/A.X-K2`](https://huggingface.co/skt/A.X-K2) · [Runtime instructions](https://huggingface.co/skt/A.X-K2). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [Transformers](../local-runtimes.md#hugging-face-transformers). [Local setup index](../local-runtimes.md#model-sk-telecom-a-x-k2)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/skt/A.X-K2)

## Security and licensing

[Apache 2.0](https://huggingface.co/skt/A.X-K2). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it.

## Alternatives

- Higher overall score · [Claude Sonnet 5.5](anthropic-claude-sonnet-5-5.md) · $6 (L) · Anthropic. Revise customer communications across languages and preserve the source intent.
- Local option · [Tencent Hy4](tencent-hy4.md) · $1.0841 (M) · OpenRouter. Compare multilingual instructions and extract evidence across illustrated pages.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/skt/A.X-K2)
- [artificialanalysis.ai/a-x-k2](https://artificialanalysis.ai/models/a-x-k2)
