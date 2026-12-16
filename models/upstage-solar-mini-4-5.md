# Solar Mini 4.5

[Catalog](../README.md) · [Low-cost, high-volume work](../README.md#low-cost-high-volume-work) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Upstage · `upstage-solar-mini-4-5` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://console.upstage.ai/docs/models/solar-mini-4-5) · [Independent evaluation](https://artificialanalysis.ai/models/solar-mini-4-5)

## Overview

Independent evaluation configuration · Solar Mini 4.5. The first listed API identifier is upstage/solar-mini-4-5.

**Overall** C · 24 · **Coding** Unrated · **Reference cost** $0.084 (S) · OpenRouter

**Tags** volume

## Best at

Route short English requests to a bounded set of tools. Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Science, Engineering & Mathematics (15.5).

## Weak at

The English text interface is a weak fit for image-dependent decisions. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (-9.3).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Solar Mini 4.5 · 20.9% correct. Among responses outside the correct set, 20.1% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

Closely related intents may trigger different actions.

## Recommended use cases

- Select a tool for each incoming text request and reject ambiguous cases.

## When to avoid

Avoid automatic routing without a rejection path for incomplete and ambiguous records.

## Validation guidance

Include ambiguous requests with an expected abstention.

## Capabilities

**Inputs → outputs** text → text

**Context** 524,288 tokens · **Max output** 131,072 tokens

OpenRouter lists this context for upstage/solar-mini-4-5. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://console.upstage.ai/docs/models/solar-mini-4-5) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://console.upstage.ai/docs/models/solar-mini-4-5) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://console.upstage.ai/docs/models/solar-mini-4-5) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | Undocumented |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for upstage/solar-mini-4-5 only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for upstage/solar-mini-4-5 only |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://console.upstage.ai/docs/models/solar-mini-4-5) |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [24 points](https://artificialanalysis.ai/models/solar-mini-4-5) · Solar Mini 4.5 · $1.02 per test task · 12.7 min/task · 22.39 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · OpenRouter API
- **OpenRouter · OpenRouter API:** `upstage/solar-mini-4-5` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/upstage/solar-mini-4-5) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.03 / $0.12 per million tokens. Estimated input / output / overall: $0.06 (S) / $0.024 (S) / $0.084 (S). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 524,288 tokens · output limit 131,072

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[Service terms vary by provider](https://openrouter.ai/terms). Check commercial use, retention and region with the serving provider.

Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Muse Ember 1.1](meta-muse-ember-1-1.md) · $0.21 (S) · OpenRouter. Route small subtasks and organize images in a larger workflow.
- Local option · [DeepSeek V4.1 Flash 1214](deepseek-v4-1-flash-1214.md) · $0.84 (S) · OpenRouter. Repeat tool-assisted coding and reasoning jobs on the December checkpoint.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://console.upstage.ai/docs/models/solar-mini-4-5)
- [artificialanalysis.ai/solar-mini-4-5](https://artificialanalysis.ai/models/solar-mini-4-5)
- [openrouter.ai/solar-mini-4-5](https://openrouter.ai/upstage/solar-mini-4-5)
