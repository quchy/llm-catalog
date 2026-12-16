# GLM-5.4

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Z AI · `z-ai-glm-5-4` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://docs.z.ai/guides/llm/glm-5.4) · [Independent evaluation](https://artificialanalysis.ai/models/glm-5-4)

## Overview

Independent evaluation configuration · GLM-5.4 Max. The first listed API identifier is z-ai/glm-5.4.

**Overall** B · 42 · **Coding** Unrated · **Reference cost** $3.68 (L) · OpenRouter

**Tags** coding, image input, video input

## Best at

Write and run code to transform a complex data request into an artifact. Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Science, Engineering & Mathematics (27.8).

## Weak at

The general index gives little evidence of correctness for your particular data schema. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (3.8).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · GLM-5.4 (Max) · 26.0% correct. Among responses outside the correct set, 11.9% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

A plausible program may group by the wrong key or silently drop rows.

## Recommended use cases

- Produce a weekly reconciliation script for two source ledgers.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Balance row counts and verify duplicate and null keys.

## Capabilities

**Inputs → outputs** text, image, video → text

**Context** 1,048,576 tokens · **Max output** 943,718 tokens

OpenRouter lists this context for z-ai/glm-5.4. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://docs.z.ai/guides/llm/glm-5.4) |  |
| Inputs | Image input | [Supported](https://docs.z.ai/guides/llm/glm-5.4) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | [Supported](https://docs.z.ai/guides/llm/glm-5.4) |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://docs.z.ai/guides/llm/glm-5.4) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://docs.z.ai/guides/llm/glm-5.4) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://docs.z.ai/guides/llm/glm-5.4) |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for z-ai/glm-5.4 only |
| API features | JSON mode | [Supported](https://docs.z.ai/guides/capabilities/struct-output) |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for z-ai/glm-5.4 only |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://docs.z.ai/guides/llm/glm-5.4) |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [42 points](https://artificialanalysis.ai/models/glm-5-4) · GLM-5.4 Max · $5.08 per test task · 13.3 min/task · 42.48 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · OpenRouter API
- **OpenRouter · OpenRouter API:** `z-ai/glm-5.4` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/z-ai/glm-5.4) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $1.4 / $4.4 per million tokens. Estimated input / output / overall: $2.8 (M) / $0.88 (S) / $3.68 (L). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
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

- [Publisher documentation](https://docs.z.ai/guides/llm/glm-5.4)
- [artificialanalysis.ai/glm-5-4](https://artificialanalysis.ai/models/glm-5-4)
- [openrouter.ai/glm-5.4](https://openrouter.ai/z-ai/glm-5.4)
