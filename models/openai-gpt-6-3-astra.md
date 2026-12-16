# GPT-6.3 Astra

[Catalog](../README.md) · [Reasoning and research](../README.md#reasoning-and-research) · [Tiers](../tiers.md) · [Top 5](../top-5.md#analysis-openai-gpt-6-3-astra) · [Capabilities](../capabilities.md)

OpenAI · `openai-gpt-6-3-astra` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://developers.openai.com/api/docs/models/gpt-6.3-astra) · [Independent evaluation](https://artificialanalysis.ai/models/gpt-6-3-astra)

## Overview

Astra can relate a recording to screenshots and source files, then use tools to investigate a defect. The Responses API accepts audio directly and exposes video through a tool.

**Overall** S · 64 · **Coding** S · 55 · **Reference cost** $24 (XXL) · OpenAI

**Tags** complex reasoning, audio input, tool use, coding, video understanding

## Best at

Direct audio input, tool-assisted video inspection and persistent reasoning support investigations that span recordings and code. The largest component score with Codex was Terminal-Bench 4.1 (66). Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (78.7).

## Weak at

High output prices and optional reasoning increase the cost of long deliberations. Video analysis relies on a tool. The smallest component score was FrontierCode-AA 2.0 (45). The tasks use different grading rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (25.8).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · GPT-6.3 Astra (Max) · 65.4% correct. Among responses outside the correct set, 64.0% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

A convincing root cause can depend on an invented detail or a missed audio cue.

## Recommended use cases

- Locate an intermittent UI failure from a recorded demo
- Migrate a parser and compare output against golden files
- Match spoken incident reports to deployment logs

## When to avoid

Avoid unattended factual reporting and workflows that require native video input without an inspection tool.

## Validation guidance

Replay the cited interval and reproduce the proposed fix in a test.

## Capabilities

**Inputs → outputs** text, image, audio → text

**Context** 1,050,000 tokens · **Max output** 128,000 tokens

1,050,000 total tokens, with separate ceilings of 922,000 input and 128,000 output. Leave space for tools and reasoning.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://developers.openai.com/api/docs/models/gpt-6.3-astra) |  |
| Inputs | Image input | [Supported](https://developers.openai.com/api/docs/models/gpt-6.3-astra) |  |
| Inputs | Audio input | [Supported](https://developers.openai.com/api/docs/models/gpt-6.3-astra) |  |
| Inputs | Video input | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | Video understanding tool in the Responses API |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://developers.openai.com/api/docs/models/gpt-6.3-astra) |  |
| Outputs | Image output | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | Responses API |
| Outputs | Audio output | [Unsupported](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | Native model output |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://developers.openai.com/api/docs/models/gpt-6.3-astra) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://developers.openai.com/api/docs/models/gpt-6.3-astra) |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://developers.openai.com/api/docs/models/gpt-6.3-astra) |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://developers.openai.com/api/docs/models/gpt-6.3-astra) |  |
| API features | Streaming | [Supported](https://developers.openai.com/api/docs/models/gpt-6.3-astra) |  |
| API features | Batch processing | [Supported](https://developers.openai.com/api/docs/models/gpt-6.3-astra) |  |
| Tools | Web search | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | Responses API |
| Tools | File search | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | Responses API |
| Tools | Code execution | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | Responses API |
| Tools | Computer use | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | Responses API |
| Tools | Agentic workflows | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | Responses API |
| Tools | MCP | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | Responses API |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | [Unsupported](https://developers.openai.com/api/docs/models/gpt-6.3-astra) |  |
| Customization and access | Context caching | [Supported](https://developers.openai.com/api/docs/models/gpt-6.3-astra) |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [64 points](https://artificialanalysis.ai/models/gpt-6-3-astra) · GPT-6.3 Astra Max · $6.13 per test task · 12.2 min/task · 127.92 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [55 points](https://artificialanalysis.ai/agents/coding-agents) · Codex · GPT-6.3 Astra (Max) · $6.20 per test task · 22.7 min/task · FrontierCode-AA 2.0 45 · Terminal-Bench 4.1 66 · SWE-Atlas-QnA-AA 55

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [Terminal-Bench 4.1](../benchmarks.md#benchmark-terminal-bench-4-1):** 67.3 %. Tests agent performance on the 4-series terminal tasks using revised task verifiers. OpenAI launch evaluation of agentic terminal tasks. The score reflects the benchmark environment and model configuration. [Evidence](https://openai.com/index/introducing-gpt-6-3-astra/)
- **Source-reported — API serving-speed improvement:** 25 %. OpenAI's launch announcement reports the serving-speed increase for Standard and Fast. It gives no absolute tokens per second or request-latency percentile. [Evidence](https://openai.com/index/introducing-gpt-6-3-astra/)

The task-completion score and the serving-speed change measure different properties. Determine application response time with representative prompts.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 229,000,000,000 tokens (2026-12-07 through 2026-12-13 UTC (inclusive)). OpenRouter’s New and Trending table reports 229 billion tokens, rounded. The model launched December 11 and contributes only three days to this week. [OpenRouter, 2026-12-14](https://openrouter.ai/rankings?view=week)
- **Access** · OpenAI API, OpenRouter API
- **OpenAI · OpenAI API:** `gpt-6.3-astra` (versioned). OpenAI announced direct API access on December 11, 2026. Fast is a separate service tier. [Model](https://developers.openai.com/api/docs/models/gpt-6.3-astra) · [Quickstart](https://developers.openai.com/api/docs/quickstart). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Standard processing, uncached text input and generated text output. Requests exceeding 272,000 input tokens are priced at twice the input rate and 1.5 times the output rate across the entire request. Cached inputs and alternative service tiers have separate prices. [Pricing, 2026-12-14](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
- **OpenRouter · OpenRouter API:** `openai/gpt-6.3-astra` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,050,000 tokens. [Model](https://openrouter.ai/openai/gpt-6.3-astra) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
  - Route context 1,050,000 tokens

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[OpenAI Services Agreement](https://openai.com/policies/services-agreement/). Commercial API use under the applicable OpenAI business agreement and usage policies.

Obtain a lawful basis before transmitting recordings and remove unnecessary identifiers. OpenAI documents endpoint-specific abuse-monitoring retention and application state. Verify project retention settings and endpoint eligibility before sending customer content.

Reasoning over mixed evidence can produce a plausible but ungrounded conclusion. User recordings can contain identifiers and third-party voices.

## Alternatives

- Compare · [Claude Fable 5.2](anthropic-claude-fable-5-2.md) · $24 (XXL) · Anthropic. Reconcile conflicting engineering evidence across a long investigation.
- Lower reference cost · [GPT-6.2 Sol](openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Local option · [gpt-oss-120b](openai-gpt-oss-120b.md) · $0.42 (S) · Oracle. Conduct local text reasoning and structured tool selection.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
- [openai.com/introducing-gpt-6-3-astra](https://openai.com/index/introducing-gpt-6-3-astra/)
- [developers.openai.com/pricing](https://developers.openai.com/api/docs/pricing)
- [developers.openai.com/changelog](https://developers.openai.com/api/docs/changelog)
- [openai.com/services-agreement](https://openai.com/policies/services-agreement/)
- [openai.com/usage-policies](https://openai.com/policies/usage-policies/)
- [developers.openai.com/your-data](https://developers.openai.com/api/docs/guides/your-data)
- [deploymentsafety.openai.com/gpt-6-3-astra](https://deploymentsafety.openai.com/gpt-6-3-astra)
- [artificialanalysis.ai/gpt-6-3-astra-new-number-two-intelligence](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)
