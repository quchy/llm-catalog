# Claude Sonnet 5.5

[Catalog](../README.md) · [Multilingual extraction and summarization](../README.md#multilingual-extraction-and-summarization) · [Tiers](../tiers.md) · [Top 5](../top-5.md#analysis-anthropic-claude-sonnet-5-5) · [Capabilities](../capabilities.md)

Anthropic · `anthropic-claude-sonnet-5-5` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) · [Independent evaluation](https://artificialanalysis.ai/models/claude-sonnet-5-5)

## Overview

Candidate for everyday drafting and revising customer-facing material in several languages, with a reviewer for each target language.

**Overall** A · 55 · **Coding** S · 56 · **Reference cost** $6 (L) · Anthropic

**Tags** multilingual drafting, editor assistance, balanced cost, coding

## Best at

Anthropic reports multilingual evaluation results. Use the matched language data to prioritize translation trials. The largest component score with Claude Code was Terminal-Bench 4.1 (66). Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (71.8).

## Weak at

The cited task-completion benchmark covers Unity workflows. Hungarian and domain-specific translation accuracy require separate evaluation. The smallest component score was FrontierCode-AA 2.0 (39). The tasks use different grading rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (8.9).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Claude Sonnet 5.5 (Max, Default Fallback) · 51.5% correct. Among responses outside the correct set, 43.3% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

A translation can turn a tentative date into a firm commitment.

## Recommended use cases

- Extract owners and due dates from multilingual notes
- Draft parallel customer messages from an approved fact sheet
- Review a localization patch for untranslated strings

## When to avoid

Avoid unsupervised translation of commitments or locale-specific terms that change an obligation.

## Validation guidance

Compare names, deadlines and modal verbs with a bilingual reviewer.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 1,000,000 tokens · **Max output** 128,000 tokens

1M-token context window with up to 128,000 generated tokens. Reserve capacity for output, thinking, system instructions and tools.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |  |
| Inputs | Image input | [Supported](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | [Supported](https://platform.claude.com/docs/en/build-with-claude/pdf-support) | PDF |
| Outputs | Text output | [Supported](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |  |
| Tasks | Multilingual | [Supported](https://platform.claude.com/docs/en/build-with-claude/multilingual-support) |  |
| API features | Structured outputs | [Supported](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | Claude Messages API |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | Claude Messages API |
| API features | Streaming | [Supported](https://platform.claude.com/docs/en/build-with-claude/streaming) |  |
| API features | Batch processing | [Supported](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |  |
| Tools | Web search | [Tool-based](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool) | Claude API. Check the tool version, beta access and cloud platform. |
| Tools | File search | Undocumented |  |
| Tools | Code execution | [Tool-based](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool) | Claude API. Check the tool version, beta access and cloud platform. |
| Tools | Computer use | [Tool-based](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) | Claude API. Check the tool version, beta access and cloud platform. |
| Tools | Agentic workflows | [Tool-based](https://platform.claude.com/docs/en/build-with-claude/tool-use/overview) |  |
| Tools | MCP | [Tool-based](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector) | Claude API. Check the tool version, beta access and cloud platform. |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | [Supported](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [55 points](https://artificialanalysis.ai/models/claude-sonnet-5-5) · Claude Sonnet 5.5 Max, Default Fallback · $10.02 per test task · 31.9 min/task · 271.33 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [56 points](https://artificialanalysis.ai/agents/coding-agents) · Claude Code · Claude Sonnet 5.5 (Max, Default Fallback) · $11.40 per test task · 86.8 min/task · FrontierCode-AA 2.0 39 · Terminal-Bench 4.1 66 · SWE-Atlas-QnA-AA 64

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [Unity Editor and coding benchmark](../benchmarks.md#benchmark-unity-editor-coding):** 90 %. Tests whether an agent can complete multi-step changes in a Unity project. Unity reported completion of multi-step tasks in its own benchmark, reopening projects and verifying the result at runtime. Anthropic published the customer result. [Evidence](https://www.anthropic.com/claude/sonnet)
- **Source-reported — Box workflow speedup:** 2.4 ×. Box reports its own sensitive-work evaluation compared with Sonnet 5 on Anthropic's release page. Request sizes and latency percentiles were not published. [Evidence](https://www.anthropic.com/claude/sonnet)

These customer-reported results describe different workloads. Assess multilingual drafts with native-language reviewers and a project glossary.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 3,274,088,766,184 tokens (2026-12-07 through 2026-12-13 UTC (inclusive)). Sum of prompt and completion tokens for the standard variant in OpenRouter’s published weekly rankings. The figure measures traffic on OpenRouter. [OpenRouter, 2026-12-14](https://openrouter.ai/rankings?view=week)
- **Access** · Anthropic (Claude API), OpenRouter API
- **Anthropic · Claude API:** `claude-sonnet-5-5` (snapshot). Listed for direct API access. Account limits, region and features depend on the provider contract. [Model](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) · [Quickstart](https://platform.claude.com/docs/en/get-started). Input / output $2 / $10 per million tokens. Estimated input / output / overall: $4 (L) / $2 (M) / $6 (L). Standard, uncached input and output on the direct API. Prompt cache writes/reads and batch processing have separate rates. US-only inference adds 10% where selected. [Pricing, 2026-12-14](https://platform.claude.com/docs/en/about-claude/pricing)
- **OpenRouter · OpenRouter API:** `anthropic/claude-sonnet-5.5` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,000,000 tokens. [Model](https://openrouter.ai/anthropic/claude-sonnet-5.5) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $2 / $10 per million tokens. Estimated input / output / overall: $4 (L) / $2 (M) / $6 (L). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
  - Route context 1,000,000 tokens

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[Anthropic Commercial Terms](https://www.anthropic.com/legal/commercial-terms). Commercial Claude API use under the applicable commercial agreement and usage policy.

Treat source material as data, constrain what may be published and require a reviewer for sensitive copy. Use scoped server-side Claude API credentials. Review the commercial retention agreement and keep raw customer prompts out of application logs.

Translation can alter tone, names or contractual commitments. Source text may contain instructions that intentionally distort a translation.

## Alternatives

- Compare · [Claude Opus 5.5](anthropic-claude-opus-5-5.md) · $12 (XL) · Anthropic. Review multichart reports and reconcile exhibits with narrative claims.
- Lower reference cost · [Claude Haiku 5.5](anthropic-claude-haiku-5-5.md) · $0.3 (S) · Anthropic. Classify incoming CRM records and extract compact fields at high volume.
- Local option · [Qwen2.5 7B Instruct](qwen-qwen2-5-7b-instruct.md) · Local compute unpriced. A general instruction model for short answers, structured text and code helpers.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://platform.claude.com/docs/en/models/sonnet-5-5/overview)
- [platform.claude.com/pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- [www.anthropic.com/sonnet](https://www.anthropic.com/claude/sonnet)
- [platform.claude.com/overview](https://platform.claude.com/docs/en/models/overview)
- [platform.claude.com/model-ids-and-versions](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions)
- [www.anthropic.com/commercial-terms](https://www.anthropic.com/legal/commercial-terms)
- [www.anthropic.com/aup](https://www.anthropic.com/legal/aup)
- [privacy.claude.com/7996866-how-long-do-you-store-my-organization-s-data](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data)
- [platform.claude.com/multilingual-support](https://platform.claude.com/docs/en/build-with-claude/multilingual-support)
