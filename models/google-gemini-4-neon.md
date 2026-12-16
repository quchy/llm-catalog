# Gemini 4 Neon

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md#analysis-google-gemini-4-neon) · [Capabilities](../capabilities.md)

Google DeepMind · `google-gemini-4-neon` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) · [Independent evaluation](https://artificialanalysis.ai/models/gemini-4-neon)

## Overview

Candidate for finding links between tables, diagrams, transcripts and other evidence in large document packets.

**Overall** S · 62 · **Coding** S · 59 · **Reference cost** $9 (L) · Google

**Tags** multimodal documents, video, long context, coding

## Best at

Its multimedia inputs and unified long context support trials that require cross-references across files and timestamps. The largest component score with Antigravity CLI was SWE-Atlas-QnA-AA (68). Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (76.5).

## Weak at

Very long outputs compete with the prompt for the same context budget. Reasoning tokens also affect cost. The smallest component score was FrontierCode-AA 2.0 (43). The tasks use different grading rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (41.8).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Gemini 4 Neon (Xhigh) · 60.5% correct. Among responses outside the correct set, 14.4% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

Figures from adjacent reporting periods can be joined incorrectly.

## Recommended use cases

- Reproduce a dashboard issue from a video and a repository
- Reconcile a quarterly deck with its underlying tables
- Trace a protocol change through diagrams, tests and client code

## When to avoid

Avoid a single unreviewed pass when exact figures are spread across conflicting exhibits.

## Validation guidance

Require a page, period and unit for every figure and recompute totals.

## Capabilities

**Inputs → outputs** text, image, video, audio, documents → text

**Context** 1,048,576 tokens · **Max output** 65,536 tokens

1,048,576 combined input and output tokens. Synchronous output defaults to a maximum of 65,536 tokens and long-decode generation can use up to the shared window.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) |  |
| Inputs | Image input | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) |  |
| Inputs | Audio input | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) |  |
| Inputs | Video input | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) |  |
| Inputs | Document input | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) |  |
| Outputs | Text output | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) |  |
| Outputs | Image output | [Unsupported](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) |  |
| Outputs | Audio output | [Unsupported](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) |  |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) |  |
| Tools | Web search | [Tool-based](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | Gemini API tools |
| Tools | File search | [Tool-based](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | Gemini API tools |
| Tools | Code execution | [Tool-based](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | Gemini API tools |
| Tools | Computer use | [Tool-based](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | Gemini API tools |
| Tools | Agentic workflows | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | [Limited](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | Implicit cache only |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [62 points](https://artificialanalysis.ai/models/gemini-4-neon) · Gemini 4 Neon Xhigh · $6.44 per test task · 20.7 min/task · 53.04 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [59 points](https://artificialanalysis.ai/agents/coding-agents) · Antigravity CLI · Gemini 4 Neon (Xhigh) · $6.86 per test task · 30.5 min/task · FrontierCode-AA 2.0 43 · Terminal-Bench 4.1 65 · SWE-Atlas-QnA-AA 68

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [GraphWalks](../benchmarks.md#benchmark-graphwalks):** 95.2 % F1. Tests whether a model can follow chains of relationships in a long prompt describing a synthetic directed graph. Google model card: breadth-first graph traversal using prompts between 256K and 1M tokens. F1 measures the predicted set against the reference. [Evidence](https://deepmind.google/models/model-cards/gemini-4-neon/)

Long-context graph traversal is a targeted evaluation. Measure figure grounding, citations and end-to-end latency for the intended document pack.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 3,345,572,496,140 tokens (2026-12-07 through 2026-12-13 UTC (inclusive)). Sum of prompt and completion tokens for the standard variant in OpenRouter’s published weekly rankings. The figure measures traffic on OpenRouter. [OpenRouter, 2026-12-14](https://openrouter.ai/rankings?view=week)
- **Access** · Google (Gemini Developer API), OpenRouter API
- **Google · Gemini Developer API:** `gemini-4-neon` (versioned). Google lists the stable model ID on the paid Gemini Developer API. Google announced Gemini 4 Neon in November 2026. [Model](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) · [Quickstart](https://ai.google.dev/gemini-api/docs/quickstart). Input / output $3 / $15 per million tokens. Estimated input / output / overall: $6 (L) / $3 (L) / $9 (L). Paid Standard Gemini Developer API. Output includes thinking tokens. Implicit caching, tools and alternate service tiers have their own charges. No free tier. [Pricing, 2026-12-14](https://ai.google.dev/gemini-api/docs/pricing#gemini-4-neon)
- **OpenRouter · OpenRouter API:** `google/gemini-4-neon` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,048,576 tokens. [Model](https://openrouter.ai/google/gemini-4-neon) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $3 / $15 per million tokens. Estimated input / output / overall: $6 (L) / $3 (L) / $9 (L). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[Gemini API Additional Terms of Service](https://ai.google.dev/gemini-api/terms). Commercial paid-service access subject to Gemini API and Google APIs terms, regional availability and use restrictions.

Authorize every input file independently and verify output citations against the source. Check the paid-service data terms and evaluate external grounding recipients before enabling tools.

Prompt injection may be hidden in office files, content annotations or transcripts. Omission of a cross-reference can materially change a report's conclusion.

## Alternatives

- Compare · [Gemini 4 Carbon](google-gemini-4-carbon.md) · $12 (XL) · Google. Decompose a technical problem and carry a solution across a long derivation.
- Lower reference cost · [Gemini 4 Hydrogen](google-gemini-4-hydrogen.md) · $4.5 (L) · Google. Triage mixed-media reports and prepare a concise issue list.
- Local option · [Gemma 4 12B IT](google-gemma-4-12b-it.md) · Local compute unpriced. Ground questions in images and short recordings with a unified checkpoint.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon)
- [ai.google.dev/pricing](https://ai.google.dev/gemini-api/docs/pricing#gemini-4-neon)
- [deepmind.google/gemini-4-neon](https://deepmind.google/models/model-cards/gemini-4-neon/)
- [blog.google/introducing-gemini-4-neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)
- [ai.google.dev/changelog](https://ai.google.dev/gemini-api/docs/changelog)
- [ai.google.dev/terms](https://ai.google.dev/gemini-api/terms)
- [policies.google.com/use-policy](https://policies.google.com/terms/generative-ai/use-policy)
