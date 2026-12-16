# Gemini 4 Hydrogen

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Google · `google-gemini-4-hydrogen` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://aistudio.google.com/docs/models/gemini-4-hydrogen) · [Independent evaluation](https://artificialanalysis.ai/models/gemini-4-hydrogen)

## Overview

Independent evaluation configuration · Gemini 4 Hydrogen Xhigh. The first listed API identifier is gemini-4-hydrogen.

**Overall** A · 54 · **Coding** A · 52 · **Reference cost** $4.5 (L) · Google

**Tags** documents, image input, audio input, video input, PDF input, tool use

## Best at

Triage mixed-media reports and prepare a concise issue list. The largest component score with Antigravity CLI was SWE-Atlas-QnA-AA (60). Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (67.7).

## Weak at

Implicit caching makes exact reuse timing difficult to control in a repeated ingest job. The smallest component score was FrontierCode-AA 2.0 (37). The tasks use different grading rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (32.9).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Gemini 4 Hydrogen (Xhigh) · 50.5% correct. Among responses outside the correct set, 8.5% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

A fast first pass may skip a correction spoken over an unchanged slide.

## Recommended use cases

- Compare a screen recording with a written defect report.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Pair every issue with a timestamp and search for subsequent corrections.

## Capabilities

**Inputs → outputs** text, image, audio, video, PDF → text

**Context** 1,048,576 tokens · **Max output** 65,536 tokens

Synchronous default maximum output is 65,536 tokens. Long decode can use up to the shared 1,048,576-token window.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |  |
| Inputs | Image input | [Supported](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |  |
| Inputs | Audio input | [Supported](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |  |
| Inputs | Video input | [Supported](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |  |
| Inputs | Document input | [Supported](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |  |
| Outputs | Text output | [Supported](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |  |
| Outputs | Image output | [Unsupported](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |  |
| Outputs | Audio output | [Unsupported](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |  |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | [Supported](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |  |
| Tools | Web search | [Tool-based](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | Gemini API tools |
| Tools | File search | [Tool-based](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | Gemini API tools |
| Tools | Code execution | [Tool-based](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | Gemini API tools |
| Tools | Computer use | [Tool-based](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | Gemini API tools |
| Tools | Agentic workflows | [Supported](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | [Limited](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | Implicit cache only |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [54 points](https://artificialanalysis.ai/models/gemini-4-hydrogen) · Gemini 4 Hydrogen Xhigh · $3.16 per test task · 12.8 min/task · 41.26 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [52 points](https://artificialanalysis.ai/agents/coding-agents) · Antigravity CLI · Gemini 4 Hydrogen (Xhigh) · $4.45 per test task · 32.1 min/task · FrontierCode-AA 2.0 37 · Terminal-Bench 4.1 60 · SWE-Atlas-QnA-AA 60

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Google API, OpenRouter API
- **Google · Google API:** `gemini-4-hydrogen` (versioned). Check project and region eligibility with the publisher. [Model](https://aistudio.google.com/docs/models/gemini-4-hydrogen) · [Quickstart](https://ai.google.dev/gemini-api/docs/quickstart). Input / output $1.5 / $7.5 per million tokens. Estimated input / output / overall: $3 (L) / $1.5 (M) / $4.5 (L). Standard paid tier. Output includes thinking. Grounding and caching can change the invoice. [Pricing, 2026-12-16](https://aistudio.google.com/docs/pricing)
  - Route context 1,048,576 tokens · output limit 65,536
- **OpenRouter · OpenRouter API:** `google/gemini-4-hydrogen` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/google/gemini-4-hydrogen) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $1.5 / $7.5 per million tokens. Estimated input / output / overall: $3 (L) / $1.5 (M) / $4.5 (L). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 943,718

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[Gemini API Additional Terms of Service](https://ai.google.dev/gemini-api/terms). Commercial paid-service access subject to Gemini API and Google APIs terms, regional availability and use restrictions.

Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Lower reference cost · [Qwen4 35B A3B](alibaba-qwen4-35b-a3b.md) · $0.0768 (S) · OpenRouter. Prototype a local visual assistant using a sparse checkpoint.
- Local option · [Ling 3.2 Flash](inclusionai-ling-3-2-flash.md) · $0.78 (S) · OpenRouter. Extract evidence from illustrated reports and short video sequences.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://aistudio.google.com/docs/models/gemini-4-hydrogen)
- [artificialanalysis.ai/gemini-4-hydrogen](https://artificialanalysis.ai/models/gemini-4-hydrogen)
- [openrouter.ai/gemini-4-hydrogen](https://openrouter.ai/google/gemini-4-hydrogen)
- [deepmind.google/gemini-4-hydrogen](https://deepmind.google/models/model-cards/gemini-4-hydrogen/)
