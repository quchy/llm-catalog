# K-EXAONE 2.0

[Catalog](../README.md) · [Multilingual extraction and summarization](../README.md#multilingual-extraction-and-summarization) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

LG AI Research · `lg-ai-research-k-exaone-2-0` · Generally available · Local · Weights · open weights

[Publisher documentation](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) · [Independent evaluation](https://artificialanalysis.ai/models/k-exaone-2-0)

## Overview

Independent evaluation configuration · K-EXAONE 2.0. The linked publisher checkpoint is LGAI-EXAONE/K-EXAONE-2.0-750B-A37B.

**Overall** C · 8 · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** multilingual

## Best at

Synthesize multilingual technical material with Korean terminology.

## Weak at

The large sparse architecture requires substantially more storage than the active parameter count suggests.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

Domain terms can shift meaning across languages.

## Recommended use cases

- Translate a technical glossary and preserve product names.

## When to avoid

Avoid issuing binding translations without review by someone fluent in the target language.

## Validation guidance

Check a fixed glossary and compare source-aligned claims.

## Capabilities

**Inputs → outputs** text → text

**Context** 262,144 tokens · **Max output** Unverified

Check the context reserved for generation, tool results and reasoning on the selected runtime.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [8 points](https://artificialanalysis.ai/models/k-exaone-2-0) · K-EXAONE 2.0
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`LGAI-EXAONE/K-EXAONE-2.0-750B-A37B`](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) · [Runtime instructions](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [Transformers](../local-runtimes.md#hugging-face-transformers). [Local setup index](../local-runtimes.md#model-lg-ai-research-k-exaone-2-0)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B)

## Security and licensing

[Apache 2.0](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it.

## Alternatives

- Higher overall score · [Claude Sonnet 5.5](anthropic-claude-sonnet-5-5.md) · $6 (L) · Anthropic. Revise customer communications across languages and preserve the source intent.
- Local option · [Tencent Hy4](tencent-hy4.md) · $1.0841 (M) · OpenRouter. Compare multilingual instructions and extract evidence across illustrated pages.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B)
- [artificialanalysis.ai/k-exaone-2-0](https://artificialanalysis.ai/models/k-exaone-2-0)
