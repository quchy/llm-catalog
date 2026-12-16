# MiniMax-M4

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

MiniMax · `minimax-m4` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://www.minimax.io/blog/m4) · [Independent evaluation](https://artificialanalysis.ai/models/minimax-m4)

## Overview

Independent evaluation configuration · MiniMax-M4 Max. The first listed API identifier is minimax/minimax-m4.

**Overall** A · 47 · **Coding** Unrated · **Reference cost** $2.22 (M) · OpenRouter

**Tags** coding, image input, video input

## Best at

Trial multi-file implementation and visual iteration on an application. Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (32).

## Weak at

The broad index provides limited evidence about persistent UI state across sessions. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (-6.2).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · MiniMax-M4 (Max) · 41.0% correct. Among responses outside the correct set, 41.6% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

Generated components can disagree on state after a reload.

## Recommended use cases

- Implement a saved search with a reset button and browser history.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Reload between actions and verify persisted state against a fixture.

## Capabilities

**Inputs → outputs** text, image, video → text

**Context** 1,000,000 tokens · **Max output** 524,288 tokens

OpenRouter lists this context for minimax/minimax-m4. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://www.minimax.io/blog/m4) |  |
| Inputs | Image input | [Supported](https://www.minimax.io/blog/m4) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for minimax/minimax-m4 only |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://www.minimax.io/blog/m4) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://www.minimax.io/blog/m4) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://www.minimax.io/blog/m4) |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for minimax/minimax-m4 only |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://www.minimax.io/blog/m4) |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [47 points](https://artificialanalysis.ai/models/minimax-m4) · MiniMax-M4 Max · $1.74 per test task · 30.5 min/task · 125 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · OpenRouter API
- **OpenRouter · OpenRouter API:** `minimax/minimax-m4` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/minimax/minimax-m4) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.8 / $3.1 per million tokens. Estimated input / output / overall: $1.6 (M) / $0.62 (S) / $2.22 (M). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,000,000 tokens · output limit 524,288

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

- [Publisher documentation](https://www.minimax.io/blog/m4)
- [artificialanalysis.ai/minimax-m4](https://artificialanalysis.ai/models/minimax-m4)
- [openrouter.ai/minimax-m4](https://openrouter.ai/minimax/minimax-m4)
