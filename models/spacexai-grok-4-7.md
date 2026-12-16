# Grok 4.7

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

SpaceXAI · `spacexai-grok-4-7` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://docs.x.ai/developers/models/grok-4.7) · [Independent evaluation](https://artificialanalysis.ai/models/grok-4-7)

## Overview

Independent evaluation configuration · Grok 4.7 Xhigh. The first listed API identifier is x-ai/grok-4.7.

**Overall** B · 35 · **Coding** A · 42 · **Reference cost** $5.2 (L) · OpenRouter

**Tags** coding, image input

## Best at

Convert an issue into a tool-assisted sequence of code edits. The largest component score with Grok Build was SWE-Atlas-QnA-AA (63). Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (41).

## Weak at

The 500,000-token ceiling can force splitting large monorepo histories. The smallest component score was FrontierCode-AA 2.0 (30). The tasks use different grading rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (16.9).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Grok 4.7 (Xhigh) · 42.7% correct. Among responses outside the correct set, 20.0% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

A valid function call can target the wrong workspace object.

## Recommended use cases

- Propose a minimal change to a repository search feature.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Check every argument against a fixture and review the resulting diff.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 500,000 tokens · **Max output** 450,000 tokens

OpenRouter lists this context for x-ai/grok-4.7. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://docs.x.ai/developers/models/grok-4.7) |  |
| Inputs | Image input | [Supported](https://docs.x.ai/developers/models/grok-4.7) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://docs.x.ai/developers/models/grok-4.7) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://docs.x.ai/developers/models/grok-4.7) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://docs.x.ai/developers/models/grok-4.7) |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://docs.x.ai/developers/models/grok-4.7) |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://docs.x.ai/developers/models/grok-4.7) |  |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://docs.x.ai/developers/models/grok-4.7) |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [35 points](https://artificialanalysis.ai/models/grok-4-7) · Grok 4.7 Xhigh · $12.43 per test task · 17.7 min/task · 46.99 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [42 points](https://artificialanalysis.ai/agents/coding-agents) · Grok Build · Grok 4.7 (Xhigh) · $15.35 per test task · 36.6 min/task · FrontierCode-AA 2.0 30 · Terminal-Bench 4.1 32 · SWE-Atlas-QnA-AA 63

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · OpenRouter API
- **OpenRouter · OpenRouter API:** `x-ai/grok-4.7` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/x-ai/grok-4.7) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $2 / $6 per million tokens. Estimated input / output / overall: $4 (L) / $1.2 (M) / $5.2 (L). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 500,000 tokens · output limit 450,000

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

- [Publisher documentation](https://docs.x.ai/developers/models/grok-4.7)
- [artificialanalysis.ai/grok-4-7](https://artificialanalysis.ai/models/grok-4-7)
- [openrouter.ai/grok-4.7](https://openrouter.ai/x-ai/grok-4.7)
