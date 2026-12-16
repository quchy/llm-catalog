# GPT-6 Luna

[Catalog](../README.md) · [Low-cost, high-volume work](../README.md#low-cost-high-volume-work) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

OpenAI · `openai-gpt-6-luna` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://developers.openai.com/api/docs/models/gpt-6-luna) · [Independent evaluation](https://artificialanalysis.ai/models/gpt-6-luna)

## Overview

Low-cost candidate for classifying incoming requests or extracting short structured records at high volume.

**Overall** B · 28 · **Coding** B · 26 · **Reference cost** $0.3 (S) · OpenAI

**Tags** routing, automation, structured output

## Best at

Low per-token charges make a labeled replay set practical for measuring routing accuracy across rare classes. The largest component score with Codex was SWE-Atlas-QnA-AA (38). Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (22.7).

## Weak at

A strong software-engineering result does not establish reliable extraction from the portfolio's own messy inputs. The smallest component score was Terminal-Bench 4.1 (15). The tasks use different grading rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (-34.2).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · GPT-6 Luna (Max) · 39.6% correct. Among responses outside the correct set, 79.3% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

Rare classes can disappear in a high aggregate accuracy figure.

## Recommended use cases

- Batch short routing decisions and structured record extraction.

## When to avoid

Avoid automatic routing without a rejection path for incomplete and ambiguous records.

## Validation guidance

Inspect recall for each class and preserve an unknown option.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 1,050,000 tokens · **Max output** 128,000 tokens

1,050,000 total tokens with up to 128,000 output tokens. Large requests can cross a separate pricing threshold.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://developers.openai.com/api/docs/models/gpt-6-luna) |  |
| Inputs | Image input | [Supported](https://developers.openai.com/api/docs/models/gpt-6-luna) |  |
| Inputs | Audio input | [Unsupported](https://developers.openai.com/api/docs/models/gpt-6-luna) | Native API modalities |
| Inputs | Video input | [Unsupported](https://developers.openai.com/api/docs/models/gpt-6-luna) | Native API modalities |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://developers.openai.com/api/docs/models/gpt-6-luna) |  |
| Outputs | Image output | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6-luna) | Responses API |
| Outputs | Audio output | [Unsupported](https://developers.openai.com/api/docs/models/gpt-6-luna) | Native model output |
| Outputs | Video output | [Unsupported](https://developers.openai.com/api/docs/models/gpt-6-luna) | Native API modalities |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://developers.openai.com/api/docs/models/gpt-6-luna) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | Undocumented |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://developers.openai.com/api/docs/models/gpt-6-luna) |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://developers.openai.com/api/docs/models/gpt-6-luna) |  |
| API features | Streaming | [Supported](https://developers.openai.com/api/docs/models/gpt-6-luna) |  |
| API features | Batch processing | [Supported](https://developers.openai.com/api/docs/models/gpt-6-luna) |  |
| Tools | Web search | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6-luna) | Responses API |
| Tools | File search | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6-luna) | Responses API |
| Tools | Code execution | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6-luna) | Responses API |
| Tools | Computer use | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6-luna) | Responses API |
| Tools | Agentic workflows | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6-luna) | Responses API |
| Tools | MCP | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6-luna) | Responses API |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | [Unsupported](https://developers.openai.com/api/docs/models/gpt-6-luna) |  |
| Customization and access | Context caching | [Supported](https://developers.openai.com/api/docs/models/gpt-6-luna) |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [28 points](https://artificialanalysis.ai/models/gpt-6-luna) · GPT-6 Luna Max · $0.20 per test task · 8.3 min/task · 65.07 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [26 points](https://artificialanalysis.ai/agents/coding-agents) · Codex · GPT-6 Luna (Max) · $0.19 per test task · 23.5 min/task · FrontierCode-AA 2.0 24 · Terminal-Bench 4.1 15 · SWE-Atlas-QnA-AA 38

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [DeepSWE 1.1](../benchmarks.md#benchmark-deepswe-1-1):** 66.6 %. Tests whether an agent can complete long, multi-step engineering changes in an existing repository. OpenAI evaluated Luna at max reasoning effort on long-horizon software-engineering tasks. This is a task-completion benchmark. [Evidence](https://openai.com/index/introducing-gpt-6-sol-and-luna/)
- **Source-reported — Fast service tier advertised speedup:** 2.5 × upper bound. General OpenAI Fast tier maximum versus Standard. The provider gives this service-wide ceiling without a model-specific throughput measurement. [Evidence](https://developers.openai.com/api/docs/guides/fast-mode)

A maximum-effort benchmark is a poor proxy for a short classification request. Measure class-level accuracy and end-to-end p95 in the target service.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 8,399,208,425,234 tokens (2026-12-07 through 2026-12-13 UTC (inclusive)). Sum of prompt and completion tokens for the standard variant in OpenRouter’s published weekly rankings. The figure measures traffic on OpenRouter. [OpenRouter, 2026-12-14](https://openrouter.ai/rankings?view=week)
- **Access** · OpenAI API, OpenRouter API
- **OpenAI · OpenAI API:** `gpt-6-luna` (versioned). Listed for direct API access. Account limits, region and features depend on the provider contract. [Model](https://developers.openai.com/api/docs/models/gpt-6-luna) · [Quickstart](https://developers.openai.com/api/docs/quickstart). Input / output $0.1 / $0.5 per million tokens. Estimated input / output / overall: $0.2 (S) / $0.1 (S) / $0.3 (S). Standard processing, uncached text input and generated text output. Requests exceeding 272,000 input tokens are priced at twice the input rate and 1.5 times the output rate across the entire request. Cached inputs and alternative service tiers have separate prices. [Pricing, 2026-12-14](https://developers.openai.com/api/docs/models/gpt-6-luna)
- **OpenRouter · OpenRouter API:** `openai/gpt-6-luna` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,050,000 tokens. [Model](https://openrouter.ai/openai/gpt-6-luna) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.1 / $0.5 per million tokens. Estimated input / output / overall: $0.2 (S) / $0.1 (S) / $0.3 (S). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
  - Route context 1,050,000 tokens

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[OpenAI Services Agreement](https://openai.com/policies/services-agreement/). Commercial API use under the applicable OpenAI business agreement and usage policies.

Validate structured responses against an allowlist and route uncertain or high-impact decisions to review. OpenAI documents endpoint-specific abuse-monitoring retention and application state. Verify project retention settings and endpoint eligibility before sending customer content.

Small error rates can generate many incorrect actions at volume. An unsupported class can receive a plausible in-vocabulary label.

## Alternatives

- Higher overall score · [Muse Ember 1.1](meta-muse-ember-1-1.md) · $0.21 (S) · OpenRouter. Route small subtasks and organize images in a larger workflow.
- Lower reference cost · [Solar Mini 4.5](upstage-solar-mini-4-5.md) · $0.084 (S) · OpenRouter. Route short English requests to a bounded set of tools.
- Local option · [DeepSeek V4.1 Flash 1214](deepseek-v4-1-flash-1214.md) · $0.84 (S) · OpenRouter. Repeat tool-assisted coding and reasoning jobs on the December checkpoint.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://developers.openai.com/api/docs/models/gpt-6-luna)
- [openai.com/introducing-gpt-6-sol-and-luna](https://openai.com/index/introducing-gpt-6-sol-and-luna/)
- [developers.openai.com/pricing](https://developers.openai.com/api/docs/pricing)
- [developers.openai.com/changelog](https://developers.openai.com/api/docs/changelog)
- [openai.com/services-agreement](https://openai.com/policies/services-agreement/)
- [openai.com/usage-policies](https://openai.com/policies/usage-policies/)
- [developers.openai.com/your-data](https://developers.openai.com/api/docs/guides/your-data)
- [developers.openai.com/fast-mode](https://developers.openai.com/api/docs/guides/fast-mode)
