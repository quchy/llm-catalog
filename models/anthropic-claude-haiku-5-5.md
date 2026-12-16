# Claude Haiku 5.5

[Catalog](../README.md) · [Low-cost, high-volume work](../README.md#low-cost-high-volume-work) · [Tiers](../tiers.md) · [Top 5](../top-5.md#analysis-anthropic-claude-haiku-5-5) · [Capabilities](../capabilities.md)

Anthropic · `anthropic-claude-haiku-5-5` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://platform.claude.com/docs/en/models/haiku-5-5/overview) · [Independent evaluation](https://artificialanalysis.ai/models/claude-haiku-5-5)

## Overview

Candidate for quick extraction and triage of customer records with well-defined fields.

**Overall** B · 37 · **Coding** B · 30 · **Reference cost** $0.3 (S) · Anthropic

**Tags** CRM extraction, classification, low-latency tier, extraction, coding

## Best at

Published customer trials cover CRM tasks and latency-sensitive agent turns, a useful starting point for replaying internal cases. The largest component score with Claude Code was SWE-Atlas-QnA-AA (34). Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (46.3).

## Weak at

The tokenizer and long-input price step can change actual cost substantially for large legacy prompts. The smallest component score was FrontierCode-AA 2.0 (23). The tasks use different grading rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (-17.1).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Claude Haiku 5.5 (Max) · 34.7% correct. Among responses outside the correct set, 34.2% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

A near-match on a customer name can select the wrong account.

## Recommended use cases

- Route support tickets to one of eight queues
- Extract invoice identifiers and flag blanks
- Separate duplicates from similar customer requests

## When to avoid

Avoid automatic customer merges or consequential routing when multiple records match the same name.

## Validation guidance

Require exact account IDs and send ambiguous matches to review.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 1,000,000 tokens · **Max output** 128,000 tokens

1M-token context window with up to 128,000 generated tokens. Reserve capacity for output, thinking, system instructions and tools.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |  |
| Inputs | Image input | [Supported](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | [Supported](https://platform.claude.com/docs/en/build-with-claude/pdf-support) | PDF |
| Outputs | Text output | [Supported](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | Undocumented |  |
| Tasks | Multilingual | [Supported](https://platform.claude.com/docs/en/build-with-claude/multilingual-support) |  |
| API features | Structured outputs | [Supported](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | Claude Messages API |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | Claude Messages API |
| API features | Streaming | [Supported](https://platform.claude.com/docs/en/build-with-claude/streaming) |  |
| API features | Batch processing | [Supported](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |  |
| Tools | Web search | [Tool-based](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool) | Claude API. Check the tool version, beta access and cloud platform. |
| Tools | File search | Undocumented |  |
| Tools | Code execution | [Tool-based](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool) | Claude API. Check the tool version, beta access and cloud platform. |
| Tools | Computer use | [Tool-based](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) | Claude API. Check the tool version, beta access and cloud platform. |
| Tools | Agentic workflows | [Tool-based](https://platform.claude.com/docs/en/build-with-claude/tool-use/overview) |  |
| Tools | MCP | [Tool-based](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector) | Claude API. Check the tool version, beta access and cloud platform. |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | [Supported](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [37 points](https://artificialanalysis.ai/models/claude-haiku-5-5) · Claude Haiku 5.5 Max · $1.87 per test task · 14.8 min/task · 193.63 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [30 points](https://artificialanalysis.ai/agents/coding-agents) · Claude Code · Claude Haiku 5.5 (Max) · $2.25 per test task · 77.4 min/task · FrontierCode-AA 2.0 23 · Terminal-Bench 4.1 32 · SWE-Atlas-QnA-AA 34

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [HubSpot simulated CRM benchmark](../benchmarks.md#benchmark-hubspot-crm):** 92.8 %. Tests CRM tasks in simulated HubSpot portals, including deal reporting and identifying stale records. HubSpot reported the mean of three runs on its simulated CRM portals. The result appears on Anthropic's product page. [Evidence](https://www.anthropic.com/claude/haiku)
- **Source-reported — Asana inference speed per agent turn:** 2.5 × upper bound. Asana reported up to this speedup per turn in its AI Teammates evaluation versus its undisclosed production model. End-to-end task latency is a separate measurement. [Evidence](https://www.anthropic.com/claude/haiku)

These figures come from separate customer systems and baselines. Measure false-positive rates and end-to-end latency on the intended queue.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 3,504,798,096,414 tokens (2026-12-07 through 2026-12-13 UTC (inclusive)). Sum of prompt and completion tokens for the standard variant in OpenRouter’s published weekly rankings. The figure measures traffic on OpenRouter. [OpenRouter, 2026-12-14](https://openrouter.ai/rankings?view=week)
- **Access** · Anthropic (Claude API), OpenRouter API
- **Anthropic · Claude API:** `claude-haiku-5-5` (snapshot). Listed for direct API access. Account limits, region and features depend on the provider contract. [Model](https://platform.claude.com/docs/en/models/haiku-5-5/overview) · [Quickstart](https://platform.claude.com/docs/en/get-started). Input / output $0.1 / $0.5 per million tokens. Estimated input / output / overall: $0.2 (S) / $0.1 (S) / $0.3 (S). Standard uncached rates for requests up to 100,000 input tokens. Above 100,000 input tokens the input/output rates are $0.50/$2.50 per million. Caching, batch and US-only processing have separate rates. [Pricing, 2026-12-14](https://platform.claude.com/docs/en/about-claude/pricing)
- **OpenRouter · OpenRouter API:** `anthropic/claude-haiku-5.5` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,000,000 tokens. [Model](https://openrouter.ai/anthropic/claude-haiku-5.5) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.1 / $0.5 per million tokens. Estimated input / output / overall: $0.2 (S) / $0.1 (S) / $0.3 (S). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
  - Route context 1,000,000 tokens

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[Anthropic Commercial Terms](https://www.anthropic.com/legal/commercial-terms). Commercial Claude API use under the applicable commercial agreement and usage policy.

Use pseudonymous identifiers, strict field validation and an approval step for CRM writes. Use scoped server-side Claude API credentials. Review the commercial retention agreement and keep raw customer prompts out of application logs.

An incorrect customer match can attach information to the wrong CRM record. Passing long customer histories can unexpectedly move a request into the higher pricing band.

## Alternatives

- Compare · [GPT-6 Luna](openai-gpt-6-luna.md) · $0.3 (S) · OpenAI. Batch short routing decisions and structured record extraction.
- Higher overall score · [Muse Ember 1.1](meta-muse-ember-1-1.md) · $0.21 (S) · OpenRouter. Route small subtasks and organize images in a larger workflow.
- Lower reference cost · [Solar Mini 4.5](upstage-solar-mini-4-5.md) · $0.084 (S) · OpenRouter. Route short English requests to a bounded set of tools.
- Local option · [Granite 4.0 H Tiny](granite-4-0-h-tiny.md) · Unpublished. 7B instruction model combining attention, state-space layers and sparse experts, with about 1B active parameters.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://platform.claude.com/docs/en/models/haiku-5-5/overview)
- [platform.claude.com/pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- [www.anthropic.com/haiku](https://www.anthropic.com/claude/haiku)
- [platform.claude.com/model-ids-and-versions](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions)
- [www.anthropic.com/commercial-terms](https://www.anthropic.com/legal/commercial-terms)
- [www.anthropic.com/aup](https://www.anthropic.com/legal/aup)
- [privacy.claude.com/7996866-how-long-do-you-store-my-organization-s-data](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data)
