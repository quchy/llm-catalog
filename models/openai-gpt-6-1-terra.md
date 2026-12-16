# GPT-6.1 Terra

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

OpenAI · `openai-gpt-6-1-terra` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://developers.openai.com/api/docs/models/gpt-6.1-terra) · [Independent evaluation](https://artificialanalysis.ai/models/gpt-6-1-terra)

## Overview

Independent evaluation configuration · GPT-6.1 Terra Max. The first listed API identifier is gpt-6.1-terra.

**Overall** A · 51 · **Coding** A · 49 · **Reference cost** $3 (L) · OpenAI

**Tags** documents, image input, tool use

## Best at

Match product photographs to inventory records or interpret application screens. The largest component score with Codex was SWE-Atlas-QnA-AA (54). Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (64.8).

## Weak at

Tool calling requires the Responses API. A text-only integration cannot drive an interface by itself. The smallest component score was FrontierCode-AA 2.0 (41). The tasks use different grading rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (1.6).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · GPT-6.1 Terra (Max) · 47.6% correct. Among responses outside the correct set, 34.5% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

Lookalike items and disabled controls can be confused.

## Recommended use cases

- Match a photographed connector to the correct part in a small catalog.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Use near-duplicate products as controls and verify the selected identifier.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 1,050,000 tokens · **Max output** 128,000 tokens

Check the context reserved for generation, tool results and reasoning on the selected runtime.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |  |
| Inputs | Image input | [Supported](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |  |
| Inputs | Audio input | [Unsupported](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | Native API modalities |
| Inputs | Video input | [Unsupported](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | Native API modalities |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |  |
| Outputs | Image output | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | Responses API |
| Outputs | Audio output | [Unsupported](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | Native model output |
| Outputs | Video output | [Unsupported](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | Native API modalities |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | Undocumented |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |  |
| API features | Streaming | [Supported](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |  |
| API features | Batch processing | [Supported](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |  |
| Tools | Web search | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | Responses API |
| Tools | File search | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | Responses API |
| Tools | Code execution | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | Responses API |
| Tools | Computer use | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | Responses API |
| Tools | Agentic workflows | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | Responses API |
| Tools | MCP | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | Responses API |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | [Unsupported](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |  |
| Customization and access | Context caching | [Supported](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [51 points](https://artificialanalysis.ai/models/gpt-6-1-terra) · GPT-6.1 Terra Max · $0.96 per test task · 15.8 min/task · 215.51 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [49 points](https://artificialanalysis.ai/agents/coding-agents) · Codex · GPT-6.1 Terra (Max) · $1.53 per test task · 28.1 min/task · FrontierCode-AA 2.0 41 · Terminal-Bench 4.1 51 · SWE-Atlas-QnA-AA 54

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · OpenAI API, OpenRouter API
- **OpenAI · OpenAI API:** `gpt-6.1-terra` (versioned). Check project and region eligibility with the publisher. [Model](https://developers.openai.com/api/docs/models/gpt-6.1-terra) · [Quickstart](https://developers.openai.com/api/docs/quickstart). Input / output $1 / $5 per million tokens. Estimated input / output / overall: $2 (M) / $1 (M) / $3 (L). Standard uncached text. Check long-context and tool charges. [Pricing, 2026-12-16](https://developers.openai.com/api/docs/models/gpt-6.1-terra)
  - Route context 1,050,000 tokens · output limit 128,000
- **OpenRouter · OpenRouter API:** `openai/gpt-6.1-terra` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/openai/gpt-6.1-terra) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $1 / $5 per million tokens. Estimated input / output / overall: $2 (M) / $1 (M) / $3 (L). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,050,000 tokens · output limit 128,000

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[OpenAI Services Agreement](https://openai.com/policies/services-agreement/). Commercial API use under the applicable OpenAI business agreement and usage policies.

Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Lower reference cost · [Qwen4 35B A3B](alibaba-qwen4-35b-a3b.md) · $0.0768 (S) · OpenRouter. Prototype a local visual assistant using a sparse checkpoint.
- Local option · [Ling 3.2 Flash](inclusionai-ling-3-2-flash.md) · $0.78 (S) · OpenRouter. Extract evidence from illustrated reports and short video sequences.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://developers.openai.com/api/docs/models/gpt-6.1-terra)
- [artificialanalysis.ai/gpt-6-1-terra](https://artificialanalysis.ai/models/gpt-6-1-terra)
- [openrouter.ai/gpt-6.1-terra](https://openrouter.ai/openai/gpt-6.1-terra)
