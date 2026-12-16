# Claude Opus 5.5

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md#analysis-anthropic-claude-opus-5-5) · [Capabilities](../capabilities.md)

Anthropic · `anthropic-claude-opus-5-5` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://platform.claude.com/docs/en/models/opus-5-5/overview) · [Independent evaluation](https://artificialanalysis.ai/models/claude-opus-5-5)

## Overview

Candidate for analyst-reviewed summaries of technical documents and embedded charts.

**Overall** S · 59 · **Coding** S · 58 · **Reference cost** $12 (XL) · Anthropic

**Tags** chart reading, document synthesis, long context, coding

## Best at

A published no-tools chart evaluation and a long context window support trials on multi-exhibit reports. The largest component score with Claude Code was SWE-Atlas-QnA-AA (66). Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (84.7).

## Weak at

Chart labels, units and trend direction can be misread. Require source references and compare numerical claims against the exhibits. The smallest component score was FrontierCode-AA 2.0 (44). The tasks use different grading rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Business (30.7).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Claude Opus 5.5 (Max, Default Fallback) · 65.5% correct. Among responses outside the correct set, 50.3% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

Dual axes and changes of scale can reverse the apparent trend.

## Recommended use cases

- Verify a claim against two differently scaled charts
- Explain a schema migration to reviewers
- Compare a proposed patch with its interface contract

## When to avoid

Avoid automated sign-off on chart-derived numbers without independent extraction of the underlying data.

## Validation guidance

Record the axis label and units before checking each trend against source data.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 1,000,000 tokens · **Max output** 128,000 tokens

1M-token context window with up to 128,000 generated tokens. Reserve capacity for output, thinking, system instructions and tools.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://platform.claude.com/docs/en/models/opus-5-5/overview) |  |
| Inputs | Image input | [Supported](https://platform.claude.com/docs/en/models/opus-5-5/overview) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | [Supported](https://platform.claude.com/docs/en/build-with-claude/pdf-support) | PDF |
| Outputs | Text output | [Supported](https://platform.claude.com/docs/en/models/opus-5-5/overview) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://platform.claude.com/docs/en/models/opus-5-5/overview) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | Undocumented |  |
| Tasks | Multilingual | [Supported](https://platform.claude.com/docs/en/build-with-claude/multilingual-support) |  |
| API features | Structured outputs | [Supported](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | Claude Messages API |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | Claude Messages API |
| API features | Streaming | [Supported](https://platform.claude.com/docs/en/build-with-claude/streaming) |  |
| API features | Batch processing | [Supported](https://platform.claude.com/docs/en/models/opus-5-5/overview) |  |
| Tools | Web search | [Tool-based](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool) | Claude API. Check the tool version, beta access and cloud platform. |
| Tools | File search | Undocumented |  |
| Tools | Code execution | [Tool-based](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool) | Claude API. Check the tool version, beta access and cloud platform. |
| Tools | Computer use | [Tool-based](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) | Claude API. Check the tool version, beta access and cloud platform. |
| Tools | Agentic workflows | [Tool-based](https://platform.claude.com/docs/en/build-with-claude/tool-use/overview) |  |
| Tools | MCP | [Tool-based](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector) | Claude API. Check the tool version, beta access and cloud platform. |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | [Supported](https://platform.claude.com/docs/en/models/opus-5-5/overview) |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [59 points](https://artificialanalysis.ai/models/claude-opus-5-5) · Claude Opus 5.5 Max, Default Fallback · $10.04 per test task · 25.5 min/task · 393.44 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [58 points](https://artificialanalysis.ai/agents/coding-agents) · Claude Code · Claude Opus 5.5 (Max, Default Fallback) · $12.61 per test task · 65.3 min/task · FrontierCode-AA 2.0 44 · Terminal-Bench 4.1 65 · SWE-Atlas-QnA-AA 66

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [Chartography](../benchmarks.md#benchmark-chartography):** 64.4 %. Tests a model’s ability to interpret specialized charts used by professionals in fields such as medicine and engineering. Anthropic's Fable comparison table gives this score for Opus 5.5 on visual chart recognition without tools. [Evidence](https://www.anthropic.com/claude/fable)
- **Source-reported — Fast mode output throughput:** 2.5 × upper bound. Anthropic advertises up to 2.5 times the standard output tokens per second on this separately priced service. Completion time also includes the prompt and external tool calls. [Evidence](https://platform.claude.com/docs/en/about-claude/pricing)

The chart score covers one visual task. Evaluate OCR, factual entailment and performance for the intended sector separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 11,561,382,734,496 tokens (2026-12-07 through 2026-12-13 UTC (inclusive)). Sum of prompt and completion tokens for the standard variant in OpenRouter’s published weekly rankings. The figure measures traffic on OpenRouter. [OpenRouter, 2026-12-14](https://openrouter.ai/rankings?view=week)
- **Access** · Anthropic (Claude API), OpenRouter API
- **Anthropic · Claude API:** `claude-opus-5-5` (snapshot). Listed for direct API access. Account limits, region and features depend on the provider contract. [Model](https://platform.claude.com/docs/en/models/opus-5-5/overview) · [Quickstart](https://platform.claude.com/docs/en/get-started). Input / output $4 / $20 per million tokens. Estimated input / output / overall: $8 (L) / $4 (L) / $12 (XL). Standard, uncached input and output on the direct API. Prompt cache writes/reads and batch processing have separate rates. US-only inference adds 10% where selected. Fast mode is $8 input and $40 output per million. [Pricing, 2026-12-14](https://platform.claude.com/docs/en/about-claude/pricing)
- **OpenRouter · OpenRouter API:** `anthropic/claude-opus-5.5` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,000,000 tokens. [Model](https://openrouter.ai/anthropic/claude-opus-5.5) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $4 / $20 per million tokens. Estimated input / output / overall: $8 (L) / $4 (L) / $12 (XL). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
  - Route context 1,000,000 tokens

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[Anthropic Commercial Terms](https://www.anthropic.com/legal/commercial-terms). Commercial Claude API use under the applicable commercial agreement and usage policy.

Restrict retrieval to the requesting tenant and confirm cited exhibits against the original. Use scoped server-side Claude API credentials. Review the commercial retention agreement and keep raw customer prompts out of application logs.

Garbled scans or inconsistent units can produce inaccurate quantitative summaries. Combining documents can expose information across customer boundaries.

## Alternatives

- Compare · [Claude Fable 5.2](anthropic-claude-fable-5-2.md) · $24 (XXL) · Anthropic. Reconcile conflicting engineering evidence across a long investigation.
- Higher overall score · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Lower reference cost · [Claude Sonnet 5.5](anthropic-claude-sonnet-5-5.md) · $6 (L) · Anthropic. Revise customer communications across languages and preserve the source intent.
- Local option · [Gemma 4 12B IT](google-gemma-4-12b-it.md) · Local compute unpriced. Ground questions in images and short recordings with a unified checkpoint.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- [platform.claude.com/pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- [www.anthropic.com/fable](https://www.anthropic.com/claude/fable)
- [www.anthropic.com/opus](https://www.anthropic.com/claude/opus)
- [platform.claude.com/model-ids-and-versions](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions)
- [www.anthropic.com/commercial-terms](https://www.anthropic.com/legal/commercial-terms)
- [www.anthropic.com/aup](https://www.anthropic.com/legal/aup)
- [privacy.claude.com/7996866-how-long-do-you-store-my-organization-s-data](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data)
