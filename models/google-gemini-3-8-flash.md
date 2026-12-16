# Gemini 3.8 Flash

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Google DeepMind · `google-gemini-3-8-flash` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash)

## Overview

Lower-priced candidate for triaging incoming media and extracting chart details from short reports.

**Overall** Unrated · **Coding** Unrated · **Reference cost** $2.25 (M) · Google

**Tags** multimodal intake, chart extraction, promotional rates, extraction

## Best at

Accepts PDF, video, audio, images and text and has a provider-published chart-reasoning score without tools.

## Weak at

The introductory standard token rates end December 31, 2026. OCR quality needs separate assessment in the portfolio's supported languages.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A short media summary may omit a warning on the last page.

## Recommended use cases

- Accepts PDF, video, audio, images and text and has a provider-published chart-reasoning score without tools.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Check the final page and all highlighted exclusions separately.

## Capabilities

**Inputs → outputs** text, image, video, audio, PDF → text

**Context** 1,048,576 tokens · **Max output** 65,536 tokens

The provider lists 1,048,576 input tokens and 65,536 output tokens as separate limits.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) |  |
| Inputs | Image input | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) |  |
| Inputs | Audio input | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) |  |
| Inputs | Video input | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) |  |
| Inputs | Document input | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) |  |
| Outputs | Text output | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) |  |
| Outputs | Image output | [Unsupported](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) |  |
| Outputs | Audio output | [Unsupported](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | Undocumented |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) |  |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) |  |
| Tools | Web search | [Tool-based](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | Gemini API tools |
| Tools | File search | [Tool-based](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | Gemini API tools |
| Tools | Code execution | [Tool-based](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | Gemini API tools |
| Tools | Computer use | [Tool-based](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | Gemini API tools |
| Tools | Agentic workflows | Undocumented |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | [Supported](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · Unrated. No comparable result in this edition.
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [CharXiv Reasoning](../benchmarks.md#benchmark-charxiv-reasoning):** 86.2 %. Tests questions that require combining information across elements of a scientific figure. Google model card: information synthesis from scientific charts, evaluated without tools. [Evidence](https://deepmind.google/models/model-cards/gemini-3-8-flash/)

This chart benchmark differs from Gemini 4 Neon's cited graph-traversal task. Test scans, timestamps and non-English text in the target workload.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · A verified per-release token total is unavailable in this edition of the published OpenRouter rankings. Check the linked public rankings for newer observations.
- **Access** · Google (Gemini Developer API), OpenRouter API
- **Google · Gemini Developer API:** `gemini-3.8-flash` (versioned). Listed for direct API access. Account limits, region and features depend on the provider contract. [Model](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) · [Quickstart](https://ai.google.dev/gemini-api/docs/quickstart). Input / output $0.75 / $3.75 per million tokens. Estimated input / output / overall: $1.5 (M) / $0.75 (S) / $2.25 (M). Paid Standard promotional price through December 31, 2026. From January 1, 2027 the listed rates are $1.50 input and $7.50 output per million. Output includes thinking tokens. Caching and tools are priced separately. [Pricing, 2026-12-14](https://ai.google.dev/gemini-api/docs/pricing#gemini-3.8-flash)
- **OpenRouter · OpenRouter API:** `google/gemini-3.8-flash` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,048,576 tokens. [Model](https://openrouter.ai/google/gemini-3.8-flash) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.825 / $4.125 per million tokens. Estimated input / output / overall: $1.65 (M) / $0.825 (S) / $2.475 (M). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[Gemini API Additional Terms of Service](https://ai.google.dev/gemini-api/terms). Commercial paid-service access subject to Gemini API and Google APIs terms, regional availability and use restrictions.

Use organization-approved paid credentials and restrict media uploads to authorized sources. Run domain- and language-specific safety checks before making generated material visible to customers.

A visual summary can misstate chart units or omit a warning in the original. Google's card identifies differences in multilingual safety behavior compared with the prior release.

## Alternatives

- Rated alternative · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Lower reference cost · [Qwen4 35B A3B](alibaba-qwen4-35b-a3b.md) · $0.0768 (S) · OpenRouter. Prototype a local visual assistant using a sparse checkpoint.
- Local option · [Ling 3.2 Flash](inclusionai-ling-3-2-flash.md) · $0.78 (S) · OpenRouter. Extract evidence from illustrated reports and short video sequences.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash)
- [ai.google.dev/pricing](https://ai.google.dev/gemini-api/docs/pricing#gemini-3.8-flash)
- [deepmind.google/gemini-3-8-flash](https://deepmind.google/models/model-cards/gemini-3-8-flash/)
- [ai.google.dev/changelog](https://ai.google.dev/gemini-api/docs/changelog)
- [ai.google.dev/terms](https://ai.google.dev/gemini-api/terms)
- [policies.google.com/use-policy](https://policies.google.com/terms/generative-ai/use-policy)
