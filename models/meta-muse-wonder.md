# Muse Wonder

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Meta · `meta-muse-wonder` · Preview · Cloud · Weights · proprietary

[Publisher documentation](https://dev.meta.ai/docs/muse-wonder) · [Independent evaluation](https://artificialanalysis.ai/models/muse-wonder)

## Overview

Independent evaluation configuration · Muse Wonder Max. The first listed API identifier is meta/muse-wonder.

**Overall** B · 44 · **Coding** A · 44 · **Reference cost** $12 (XL) · OpenRouter

**Tags** coding, image input, audio input, video input, PDF input, tool use

## Best at

Coordinate work across several packages and review delegated changes. The largest component score with Muse Code was SWE-Atlas-QnA-AA (62). Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (37.8).

## Weak at

Preview behavior and tool availability can change between runs. The smallest component score was FrontierCode-AA 2.0 (24). The tasks use different grading rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Law (11.1).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Muse Wonder (Max) · 38.0% correct. Among responses outside the correct set, 20.9% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

Independent subtasks can implement incompatible interfaces.

## Recommended use cases

- Coordinate a schema change between a client and its backend.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Run a contract test between each pair of changed packages.

## Capabilities

**Inputs → outputs** text, image, audio, video, PDF → text

**Context** 1,048,576 tokens · **Max output** 943,718 tokens

Check the context reserved for generation, tool results and reasoning on the selected runtime. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://dev.meta.ai/docs/muse-wonder) |  |
| Inputs | Image input | [Supported](https://dev.meta.ai/docs/muse-wonder) |  |
| Inputs | Audio input | [Supported](https://dev.meta.ai/docs/muse-wonder) |  |
| Inputs | Video input | [Supported](https://dev.meta.ai/docs/muse-wonder) |  |
| Inputs | Document input | [Supported](https://dev.meta.ai/docs/muse-wonder) |  |
| Outputs | Text output | [Supported](https://dev.meta.ai/docs/muse-wonder) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://dev.meta.ai/docs/muse-wonder) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://dev.meta.ai/docs/muse-wonder) |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://dev.meta.ai/docs/muse-wonder) |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://dev.meta.ai/docs/muse-wonder) |  |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | [Tool-based](https://dev.meta.ai/docs/muse-wonder) |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | [Tool-based](https://dev.meta.ai/docs/muse-wonder) |  |
| Tools | Agentic workflows | [Supported](https://dev.meta.ai/docs/muse-wonder) |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | [Tool-based](https://dev.meta.ai/docs/muse-wonder) |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [44 points](https://artificialanalysis.ai/models/muse-wonder) · Muse Wonder Max · $6.95 per test task · 12.3 min/task · 21.35 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [44 points](https://artificialanalysis.ai/agents/coding-agents) · Muse Code · Muse Wonder (Max) · $7.59 per test task · 27.2 min/task · FrontierCode-AA 2.0 24 · Terminal-Bench 4.1 47 · SWE-Atlas-QnA-AA 62

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · OpenRouter API
- **OpenRouter · OpenRouter API:** `meta/muse-wonder` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/meta/muse-wonder) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $4 / $20 per million tokens. Estimated input / output / overall: $8 (L) / $4 (L) / $12 (XL). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 943,718

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[Service terms vary by provider](https://openrouter.ai/terms). Check commercial use, retention and region with the serving provider.

Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [GPT-6.2 Sol](openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Lower reference cost · [GLM-5.3-Flash](z-ai-glm-5-3-flash.md) · $0.196 (S) · OpenRouter. Draft small implementation changes from an interface screenshot.
- Local option · [Kimi K3.1 Pro](kimi-k3-1-pro.md) · $2.04 (M) · OpenRouter. Trace a defect through a large repository and propose a coordinated patch.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://dev.meta.ai/docs/muse-wonder)
- [artificialanalysis.ai/muse-wonder](https://artificialanalysis.ai/models/muse-wonder)
- [openrouter.ai/muse-wonder](https://openrouter.ai/meta/muse-wonder)
