# Muse Ember 1.1

[Catalog](../README.md) · [Low-cost, high-volume work](../README.md#low-cost-high-volume-work) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Meta · `meta-muse-ember-1-1` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://dev.meta.ai/docs/muse-ember) · [Independent evaluation](https://artificialanalysis.ai/models/muse-ember-1-1)

## Overview

Independent evaluation configuration · Muse Ember 1.1 Max. The first listed API identifier is meta/muse-ember-1.1.

**Overall** B · 41 · **Coding** A · 46 · **Reference cost** $0.21 (S) · OpenRouter

**Tags** volume, image input, audio input, video input, PDF input, tool use

## Best at

Route small subtasks and organize images in a larger workflow. The largest component score with Muse Code was SWE-Atlas-QnA-AA (61). Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Science, Engineering & Mathematics (20.3).

## Weak at

Repeated small tasks are a better fit than independently directing an open-ended investigation. The smallest component score was FrontierCode-AA 2.0 (28). The tasks use different grading rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Law (-7.1).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Muse Ember 1.1 (Max) · 25.0% correct. Among responses outside the correct set, 24.2% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

An early routing error can send an item to an unsuitable downstream agent.

## Recommended use cases

- Sort a queue of product images into quality review categories.

## When to avoid

Avoid automatic routing without a rejection path for incomplete and ambiguous records.

## Validation guidance

Measure per-class recall and send uncertain items for review.

## Capabilities

**Inputs → outputs** text, image, audio, video, PDF → text

**Context** 1,048,576 tokens · **Max output** 524,288 tokens

Check the context reserved for generation, tool results and reasoning on the selected runtime.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://dev.meta.ai/docs/muse-ember) |  |
| Inputs | Image input | [Supported](https://dev.meta.ai/docs/muse-ember) |  |
| Inputs | Audio input | [Supported](https://dev.meta.ai/docs/muse-ember) |  |
| Inputs | Video input | [Supported](https://dev.meta.ai/docs/muse-ember) |  |
| Inputs | Document input | [Supported](https://dev.meta.ai/docs/muse-ember) |  |
| Outputs | Text output | [Supported](https://dev.meta.ai/docs/muse-ember) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://dev.meta.ai/docs/muse-ember) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | Undocumented |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://dev.meta.ai/docs/muse-ember) |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://dev.meta.ai/docs/muse-ember) |  |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://dev.meta.ai/docs/muse-ember) |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [41 points](https://artificialanalysis.ai/models/muse-ember-1-1) · Muse Ember 1.1 Max · $0.08 per test task · 10.1 min/task · 22.65 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [46 points](https://artificialanalysis.ai/agents/coding-agents) · Muse Code · Muse Ember 1.1 (Max) · $0.08 per test task · 20.3 min/task · FrontierCode-AA 2.0 28 · Terminal-Bench 4.1 49 · SWE-Atlas-QnA-AA 61

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · OpenRouter API
- **OpenRouter · OpenRouter API:** `meta/muse-ember-1.1` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/meta/muse-ember-1.1) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.07 / $0.35 per million tokens. Estimated input / output / overall: $0.14 (S) / $0.07 (S) / $0.21 (S). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 943,718

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[Service terms vary by provider](https://openrouter.ai/terms). Check commercial use, retention and region with the serving provider.

Check upstream retention and region before transmitting private inputs.

## Alternatives

- Lower reference cost · [Solar Mini 4.5](upstage-solar-mini-4-5.md) · $0.084 (S) · OpenRouter. Route short English requests to a bounded set of tools.
- Local option · [DeepSeek V4.1 Flash 1214](deepseek-v4-1-flash-1214.md) · $0.84 (S) · OpenRouter. Repeat tool-assisted coding and reasoning jobs on the December checkpoint.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://dev.meta.ai/docs/muse-ember)
- [artificialanalysis.ai/muse-ember-1-1](https://artificialanalysis.ai/models/muse-ember-1-1)
- [openrouter.ai/muse-ember-1.1](https://openrouter.ai/meta/muse-ember-1.1)
