# Step 5

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

StepFun · `stepfun-step-5` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://platform.stepfun.ai/docs/en/guides/models/step-5) · [Independent evaluation](https://artificialanalysis.ai/models/step-5)

## Overview

Independent evaluation configuration · Step 5. The first listed API identifier is stepfun/step-5.

**Overall** B · 40 · **Coding** Unrated · **Reference cost** $2.54 (M) · OpenRouter

**Tags** coding, image input, video input

The measured release is Step 5. Preview scores and Preview documentation were excluded.

## Best at

Evaluate visual reasoning alongside code changes on the released endpoint.

## Weak at

The preview and final release have different identifiers. Preview measurements cannot fill gaps in this record.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

Preview examples may rely on request fields absent from the released endpoint.

## Recommended use cases

- Turn an annotated screenshot into a layout test.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Inspect the actual model ID and validate a minimal tool round trip.

## Capabilities

**Inputs → outputs** text, image, video → text

**Context** 1,048,576 tokens · **Max output** 943,718 tokens

StepFun describes a 1M context window and up to 64K output. Exact numeric limits shown here are for the listed OpenRouter route.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://platform.stepfun.ai/docs/en/guides/models/step-5) |  |
| Inputs | Image input | [Supported](https://platform.stepfun.ai/docs/en/guides/models/step-5) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | [Supported](https://platform.stepfun.ai/docs/en/guides/models/step-5) |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://platform.stepfun.ai/docs/en/guides/models/step-5) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://platform.stepfun.ai/docs/en/guides/models/step-5) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://platform.stepfun.ai/docs/en/guides/models/step-5) |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://platform.stepfun.ai/docs/en/guides/models/step-5) |  |
| API features | JSON mode | [Supported](https://platform.stepfun.ai/docs/en/guides/models/step-5) |  |
| API features | Function calling | [Supported](https://platform.stepfun.ai/docs/en/guides/models/step-5) |  |
| API features | Streaming | [Supported](https://platform.stepfun.ai/docs/en/guides/models/step-5) |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://platform.stepfun.ai/docs/en/guides/models/step-5) |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | [Supported](https://platform.stepfun.ai/docs/en/guides/models/step-5) |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [40 points](https://artificialanalysis.ai/models/step-5) · Step 5 · $1.48 per test task · 7.2 min/task · 32.63 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · OpenRouter API
- **OpenRouter · OpenRouter API:** `stepfun/step-5` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/stepfun/step-5) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $1 / $2.7 per million tokens. Estimated input / output / overall: $2 (M) / $0.54 (S) / $2.54 (M). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 943,718

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[Service terms vary by provider](https://openrouter.ai/terms). Check commercial use, retention and region with the serving provider.

Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [GPT-6.2 Sol](openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Lower reference cost · [GLM-5.3-Flash](z-ai-glm-5-3-flash.md) · $0.196 (S) · OpenRouter. Draft small implementation changes from an interface screenshot.
- Local option · [Kimi K3.1 Pro](kimi-k3-1-pro.md) · $2.04 (M) · OpenRouter. Trace a defect through a large repository and propose a coordinated patch.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://platform.stepfun.ai/docs/en/guides/models/step-5)
- [openrouter.ai/step-5](https://openrouter.ai/stepfun/step-5)
- [artificialanalysis.ai/step-5](https://artificialanalysis.ai/models/step-5)
