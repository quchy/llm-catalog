# Tencent Hy4

[Catalog](../README.md) · [Multilingual extraction and summarization](../README.md#multilingual-extraction-and-summarization) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Tencent · `tencent-hy4` · Generally available · Hybrid · Weights · restricted weights

[Publisher documentation](https://huggingface.co/tencent/Hy4) · [Independent evaluation](https://artificialanalysis.ai/models/tencent-hy4)

## Overview

Independent evaluation configuration · Tencent Hy4. The linked publisher checkpoint is tencent/Hy4.

**Overall** B · 35 · **Coding** Unrated · **Reference cost** $1.0841 (M) · OpenRouter

**Tags** multilingual, image input

## Best at

Compare multilingual instructions and extract evidence across illustrated pages. Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (42.2).

## Weak at

A custom checkpoint license adds a review step for redistributed deployments. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Law (-19.8).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Tencent Hy4 · 50.0% correct. Among responses outside the correct set, 89.1% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

Translated captions can attach a number to the wrong product.

## Recommended use cases

- Extract multilingual item labels from illustrated manuals.

## When to avoid

Avoid issuing binding translations without review by someone fluent in the target language.

## Validation guidance

Verify SKU and unit pairs against the original language.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 1,048,576 tokens · **Max output** 65,536 tokens

Check the context reserved for generation, tool results and reasoning on the selected runtime. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/tencent/Hy4) |  |
| Inputs | Image input | [Supported](https://huggingface.co/tencent/Hy4) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/tencent/Hy4) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/tencent/Hy4) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/tencent/Hy4) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/tencent/Hy4) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/tencent/Hy4) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for tencent/hy4 only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for tencent/hy4 only |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/tencent/Hy4) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/tencent/Hy4) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/tencent/Hy4) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [35 points](https://artificialanalysis.ai/models/tencent-hy4) · Tencent Hy4 · $1.03 per test task · 13.6 min/task · 58.97 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `tencent/hy4` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/tencent/hy4) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.417 / $1.2505 per million tokens. Estimated input / output / overall: $0.834 (S) / $0.2501 (S) / $1.0841 (M). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 65,536

## Hardware and local inference

- **Run locally:** [`tencent/Hy4`](https://huggingface.co/tencent/Hy4) · [Runtime instructions](https://huggingface.co/tencent/Hy4). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [Transformers](../local-runtimes.md#hugging-face-transformers). [Local setup index](../local-runtimes.md#model-tencent-hy4)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/tencent/Hy4)

## Security and licensing

[Tencent Hy License](https://huggingface.co/tencent/Hy4). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Claude Sonnet 5.5](anthropic-claude-sonnet-5-5.md) · $6 (L) · Anthropic. Revise customer communications across languages and preserve the source intent.
- Lower reference cost · [Mi:dm K 3.0 Pro](kt-midm-k-3-0-pro.md) · $0.56 (S) · OpenRouter. Trial Korean text processing with controlled bilingual examples.
- Local option · [Mistral Large 4](mistral-large-4.md) · $1.82 (M) · Mistral AI. Reconcile multilingual reports with tables and structured tool outputs.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/tencent/Hy4)
- [artificialanalysis.ai/tencent-hy4](https://artificialanalysis.ai/models/tencent-hy4)
- [openrouter.ai/hy4](https://openrouter.ai/tencent/hy4)
