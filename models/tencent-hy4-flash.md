# Tencent Hy4 Flash

[Catalog](../README.md) · [Low-cost, high-volume work](../README.md#low-cost-high-volume-work) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Tencent · `tencent-hy4-flash` · Generally available · Hybrid · Weights · restricted weights

[Publisher documentation](https://huggingface.co/tencent/Hy4-flash) · [Independent evaluation](https://artificialanalysis.ai/models/tencent-hy4-flash)

## Overview

Independent evaluation configuration · Tencent Hy4 Flash. The linked publisher checkpoint is tencent/Hy4-flash.

**Overall** C · 24 · **Coding** Unrated · **Reference cost** $0.1962 (S) · OpenRouter

**Tags** volume, image input

## Best at

Extract repetitive fields from mixed-language visual requests.

## Weak at

Review the Hy license before distributing packaged versions.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

Visually similar characters may alter the identity of a record.

## Recommended use cases

- Extract identifiers from bilingual shipping confirmations.

## When to avoid

Avoid automatic routing without a rejection path for incomplete and ambiguous records.

## Validation guidance

Validate identifiers with a checksum or reference list.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 1,048,576 tokens · **Max output** 65,536 tokens

Check the context reserved for generation, tool results and reasoning on the selected runtime. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/tencent/Hy4-flash) |  |
| Inputs | Image input | [Supported](https://huggingface.co/tencent/Hy4-flash) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/tencent/Hy4-flash) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/tencent/Hy4-flash) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/tencent/Hy4-flash) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/tencent/Hy4-flash) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/tencent/Hy4-flash) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for tencent/hy4-flash only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for tencent/hy4-flash only |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | Undocumented |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/tencent/Hy4-flash) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/tencent/Hy4-flash) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [24 points](https://artificialanalysis.ai/models/tencent-hy4-flash) · Tencent Hy4 Flash · $0.06 per test task · 5.4 min/task · 32.29 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `tencent/hy4-flash` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/tencent/hy4-flash) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.07 / $0.281 per million tokens. Estimated input / output / overall: $0.14 (S) / $0.0562 (S) / $0.1962 (S). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 65,536

## Hardware and local inference

- **Run locally:** [`tencent/Hy4-flash`](https://huggingface.co/tencent/Hy4-flash) · [Runtime instructions](https://huggingface.co/tencent/Hy4-flash). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [Transformers](../local-runtimes.md#hugging-face-transformers). [Local setup index](../local-runtimes.md#model-tencent-hy4-flash)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/tencent/Hy4-flash)

## Security and licensing

[Tencent Hy License](https://huggingface.co/tencent/Hy4-flash). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Muse Ember 1.1](meta-muse-ember-1-1.md) · $0.21 (S) · OpenRouter. Route small subtasks and organize images in a larger workflow.
- Lower reference cost · [Solar Mini 4.5](upstage-solar-mini-4-5.md) · $0.084 (S) · OpenRouter. Route short English requests to a bounded set of tools.
- Local option · [DeepSeek V4.1 Flash 1214](deepseek-v4-1-flash-1214.md) · $0.84 (S) · OpenRouter. Repeat tool-assisted coding and reasoning jobs on the December checkpoint.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/tencent/Hy4-flash)
- [artificialanalysis.ai/tencent-hy4-flash](https://artificialanalysis.ai/models/tencent-hy4-flash)
- [openrouter.ai/hy4-flash](https://openrouter.ai/tencent/hy4-flash)
