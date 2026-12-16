# Gemini 3.5 Flash-Lite

[Catalog](../README.md) · [Low-cost, high-volume work](../README.md#low-cost-high-volume-work) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Google · `google-gemini-3-5-flash-lite` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) · [Independent evaluation](https://artificialanalysis.ai/models/gemini-3-5-flash-lite)

## Overview

Independent evaluation configuration · Gemini 3.5 Flash-Lite. The first listed API identifier is gemini-3.5-flash-lite.

**Overall** C · 12 · **Coding** Unrated · **Reference cost** $1.1 (M) · Google

**Tags** volume, image input, audio input, video input, PDF input, tool use

## Best at

Triage incoming PDFs and short clips before deeper review.

## Weak at

A low-cost triage pass is a poor final check of small-print exceptions.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

An important footnote may be lost in a quick summary.

## Recommended use cases

- Flag documents containing a footnote for follow-up review.

## When to avoid

Avoid automatic routing without a rejection path for incomplete and ambiguous records.

## Validation guidance

Test small-print exclusions and route low-confidence pages for review.

## Capabilities

**Inputs → outputs** text, image, audio, video, PDF → text

**Context** 1,048,576 tokens · **Max output** 65,536 tokens

Check the context reserved for generation, tool results and reasoning on the selected runtime.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) |  |
| Inputs | Image input | [Supported](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) |  |
| Inputs | Audio input | [Supported](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) |  |
| Inputs | Video input | [Supported](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) |  |
| Inputs | Document input | [Supported](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) |  |
| Outputs | Text output | [Supported](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) |  |
| Outputs | Image output | [Unsupported](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) |  |
| Outputs | Audio output | [Unsupported](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | Undocumented |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) |  |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | [Supported](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) |  |
| Tools | Web search | [Tool-based](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | Gemini API tools |
| Tools | File search | [Tool-based](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | Gemini API tools |
| Tools | Code execution | [Tool-based](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | Gemini API tools |
| Tools | Computer use | [Tool-based](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | Gemini API tools |
| Tools | Agentic workflows | Undocumented |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | [Supported](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [12 points](https://artificialanalysis.ai/models/gemini-3-5-flash-lite) · Gemini 3.5 Flash-Lite · $0.69 per test task · 1.5 min/task · 4.42 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Google API, OpenRouter API
- **Google · Google API:** `gemini-3.5-flash-lite` (versioned). Check project and region eligibility with the publisher. [Model](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) · [Quickstart](https://ai.google.dev/gemini-api/docs/quickstart). Input / output $0.3 / $2.5 per million tokens. Estimated input / output / overall: $0.6 (S) / $0.5 (S) / $1.1 (M). Standard paid tier. Output includes thinking. Grounding and caching can change the invoice. [Pricing, 2026-12-16](https://aistudio.google.com/docs/pricing)
  - Route context 1,048,576 tokens · output limit 65,536
- **OpenRouter · OpenRouter API:** `google/gemini-3.5-flash-lite` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/google/gemini-3.5-flash-lite) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.3 / $2.5 per million tokens. Estimated input / output / overall: $0.6 (S) / $0.5 (S) / $1.1 (M). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 65,536

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[Gemini API Additional Terms of Service](https://ai.google.dev/gemini-api/terms). Commercial paid-service access subject to Gemini API and Google APIs terms, regional availability and use restrictions.

Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Muse Ember 1.1](meta-muse-ember-1-1.md) · $0.21 (S) · OpenRouter. Route small subtasks and organize images in a larger workflow.
- Lower reference cost · [Solar Mini 4.5](upstage-solar-mini-4-5.md) · $0.084 (S) · OpenRouter. Route short English requests to a bounded set of tools.
- Local option · [DeepSeek V4.1 Flash 1214](deepseek-v4-1-flash-1214.md) · $0.84 (S) · OpenRouter. Repeat tool-assisted coding and reasoning jobs on the December checkpoint.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite)
- [artificialanalysis.ai/gemini-3-5-flash-lite](https://artificialanalysis.ai/models/gemini-3-5-flash-lite)
- [openrouter.ai/gemini-3.5-flash-lite](https://openrouter.ai/google/gemini-3.5-flash-lite)
- [deepmind.google/gemini-3-5-flash-lite](https://deepmind.google/models/model-cards/gemini-3-5-flash-lite/)
