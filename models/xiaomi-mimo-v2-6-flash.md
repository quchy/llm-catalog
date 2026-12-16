# MiMo-V2.6-Flash

[Catalog](../README.md) · [Low-cost, high-volume work](../README.md#low-cost-high-volume-work) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Xiaomi · `xiaomi-mimo-v2-6-flash` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) · [Independent evaluation](https://artificialanalysis.ai/models/mimo-v2-6-flash)

## Overview

Independent evaluation configuration · MiMo-V2.6-Flash. The linked publisher checkpoint is XiaomiMiMo/MiMo-V2.6-Flash-RL.

**Overall** B · 27 · **Coding** Unrated · **Reference cost** $0.336 (S) · OpenRouter

**Tags** volume, image input, video input, audio input

## Best at

Benchmark repeated short responses against the larger MiMo checkpoint.

## Weak at

The faster variant needs a separate instruction-retention check on long prompts.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

Similar output style can conceal missing constraints.

## Recommended use cases

- Extract only explicitly requested fields from a media ticket.

## When to avoid

Avoid automatic routing without a rejection path for incomplete and ambiguous records.

## Validation guidance

Score each constraint independently on matched prompts.

## Capabilities

**Inputs → outputs** text, image, video, audio → text

**Context** 1,048,576 tokens · **Max output** 131,072 tokens

OpenRouter lists this context for xiaomi/mimo-v2.6-flash. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) |  |
| Inputs | Image input | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) |  |
| Inputs | Audio input | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) |  |
| Inputs | Video input | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for xiaomi/mimo-v2.6-flash only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for xiaomi/mimo-v2.6-flash only |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [27 points](https://artificialanalysis.ai/models/mimo-v2-6-flash) · MiMo-V2.6-Flash · $0.13 per test task · 53.8 min/task · 26.5 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `xiaomi/mimo-v2.6-flash` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/xiaomi/mimo-v2.6-flash) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.14 / $0.28 per million tokens. Estimated input / output / overall: $0.28 (S) / $0.056 (S) / $0.336 (S). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 131,072

## Hardware and local inference

- **Run locally:** [`XiaomiMiMo/MiMo-V2.6-Flash-RL`](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) · [Runtime instructions](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang). [Local setup index](../local-runtimes.md#model-xiaomi-mimo-v2-6-flash)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL)

## Security and licensing

[MIT](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Muse Ember 1.1](meta-muse-ember-1-1.md) · $0.21 (S) · OpenRouter. Route small subtasks and organize images in a larger workflow.
- Lower reference cost · [Solar Mini 4.5](upstage-solar-mini-4-5.md) · $0.084 (S) · OpenRouter. Route short English requests to a bounded set of tools.
- Local option · [DeepSeek V4.1 Flash 1214](deepseek-v4-1-flash-1214.md) · $0.84 (S) · OpenRouter. Repeat tool-assisted coding and reasoning jobs on the December checkpoint.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL)
- [artificialanalysis.ai/mimo-v2-6-flash](https://artificialanalysis.ai/models/mimo-v2-6-flash)
- [openrouter.ai/mimo-v2.6-flash](https://openrouter.ai/xiaomi/mimo-v2.6-flash)
