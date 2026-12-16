# Solar Pro 4

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Upstage · `upstage-solar-pro-4` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://console.upstage.ai/docs/models/solar-pro-4) · [Independent evaluation](https://artificialanalysis.ai/models/solar-pro-4)

## Overview

Independent evaluation configuration · Solar Pro 4. The first listed API identifier is upstage/solar-pro4.

**Overall** C · 14 · **Coding** Unrated · **Reference cost** $0.42 (S) · OpenRouter

**Tags** coding

## Best at

Plan a multi-tool text workflow with an explicit execution budget.

## Weak at

The contributor route stores requests and responses. Its cost and privacy conditions differ from standard service.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A retry after a timeout may duplicate an action.

## Recommended use cases

- Prepare a lookup and verification sequence for reference data.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Use idempotent fixtures and verify exactly one result per request.

## Capabilities

**Inputs → outputs** text → text

**Context** 524,288 tokens · **Max output** 131,072 tokens

OpenRouter lists this context for upstage/solar-pro4. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://console.upstage.ai/docs/models/solar-pro-4) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://console.upstage.ai/docs/models/solar-pro-4) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://console.upstage.ai/docs/models/solar-pro-4) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | Undocumented |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for upstage/solar-pro4 only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for upstage/solar-pro4 only |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://console.upstage.ai/docs/models/solar-pro-4) |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [14 points](https://artificialanalysis.ai/models/solar-pro-4) · Solar Pro 4 · $1.33 per test task · 48.2 min/task · 34.28 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · OpenRouter API
- **OpenRouter · OpenRouter API:** `upstage/solar-pro4` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/upstage/solar-pro4) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.15 / $0.6 per million tokens. Estimated input / output / overall: $0.3 (S) / $0.12 (S) / $0.42 (S). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 524,288 tokens · output limit 131,072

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

- [Publisher documentation](https://console.upstage.ai/docs/models/solar-pro-4)
- [artificialanalysis.ai/solar-pro-4](https://artificialanalysis.ai/models/solar-pro-4)
- [openrouter.ai/solar-pro4](https://openrouter.ai/upstage/solar-pro4)
