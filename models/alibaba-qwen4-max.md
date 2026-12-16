# Qwen4 Max

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Alibaba · `alibaba-qwen4-max` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) · [Independent evaluation](https://artificialanalysis.ai/models/qwen4-max)

## Overview

Independent evaluation configuration · Qwen4 Max. The first listed API identifier is qwen/qwen4-max.

**Overall** B · 43 · **Coding** Unrated · **Reference cost** $3.705 (L) · OpenRouter

**Tags** documents, image input, video input

## Best at

Turn screenshots and a narrated workflow into a front-end draft. Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (48.3).

## Weak at

The model can propose a front end from video, but a recording rarely captures all validation rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (6.2).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Qwen4 Max · 43.7% correct. Among responses outside the correct set, 28.4% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

Visual agreement alone can hide a missing event or transition.

## Recommended use cases

- Reconstruct the successful and rejected states of a request form.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Test the described interactions against a recorded event sequence.

## Capabilities

**Inputs → outputs** text, image, video → text

**Context** 1,000,000 tokens · **Max output** 131,072 tokens

OpenRouter lists this context for qwen/qwen4-max. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) |  |
| Inputs | Image input | [Supported](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | [Supported](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) |  |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | [Tool-based](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [43 points](https://artificialanalysis.ai/models/qwen4-max) · Qwen4 Max · $3.27 per test task · 18.9 min/task · 79.66 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · OpenRouter API
- **OpenRouter · OpenRouter API:** `qwen/qwen4-max` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/qwen/qwen4-max) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $1.425 / $4.275 per million tokens. Estimated input / output / overall: $2.85 (M) / $0.855 (S) / $3.705 (L). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,000,000 tokens · output limit 131,072

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[Service terms vary by provider](https://openrouter.ai/terms). Check commercial use, retention and region with the serving provider.

Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Lower reference cost · [Qwen4 35B A3B](alibaba-qwen4-35b-a3b.md) · $0.0768 (S) · OpenRouter. Prototype a local visual assistant using a sparse checkpoint.
- Local option · [Ling 3.2 Flash](inclusionai-ling-3-2-flash.md) · $0.78 (S) · OpenRouter. Extract evidence from illustrated reports and short video sequences.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://www.alibabacloud.com/help/en/model-studio/qwen4-max)
- [artificialanalysis.ai/qwen4-max](https://artificialanalysis.ai/models/qwen4-max)
- [openrouter.ai/qwen4-max](https://openrouter.ai/qwen/qwen4-max)
