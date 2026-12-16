# Beam 1.0

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Reflection · `reflection-beam-1-0` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/reflection/Beam-1.0-501B-A23B) · [Independent evaluation](https://artificialanalysis.ai/models/reflection-beam)

## Overview

Independent evaluation configuration · Beam 1.0. The linked publisher checkpoint is reflection/Beam-1.0-501B-A23B.

**Overall** C · 18 · **Coding** C · 15 · **Reference cost** $0.8 (S) · OpenRouter

**Tags** coding

## Best at

Evaluate open-weight agent workflows with a reproducible inference setup. The largest component score with Mirror was SWE-Atlas-QnA-AA (38). Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (16.5).

## Weak at

A score for one inference configuration cannot characterize every weight precision. The smallest component score was Terminal-Bench 4.1 (4). The tasks use different grading rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (-8.7).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Beam 1.0 · 30.7% correct. Among responses outside the correct set, 41.0% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

Different numerical formats can change tool choices on borderline prompts.

## Recommended use cases

- Compare tool calls produced at BF16 and lower precision.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Pin precision and compare tool traces on identical inputs.

## Capabilities

**Inputs → outputs** text → text

**Context** 1,048,576 tokens · **Max output** 943,718 tokens

OpenRouter lists this context for reflection/beam-1.0-501b-a23b. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/reflection/Beam-1.0-501B-A23B) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/reflection/Beam-1.0-501B-A23B) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for reflection/beam-1.0-501b-a23b only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [18 points](https://artificialanalysis.ai/models/reflection-beam) · Beam 1.0 · $0.28 per test task · 1.4 min/task · 5.23 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [15 points](https://artificialanalysis.ai/agents/coding-agents) · Mirror · Beam 1.0 · $0.31 per test task · 40.5 min/task · FrontierCode-AA 2.0 5 · Terminal-Bench 4.1 4 · SWE-Atlas-QnA-AA 38

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `reflection/beam-1.0-501b-a23b` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/reflection/beam-1.0-501b-a23b) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.3 / $1 per million tokens. Estimated input / output / overall: $0.6 (S) / $0.2 (S) / $0.8 (S). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 943,718

## Hardware and local inference

- **Run locally:** [`reflection/Beam-1.0-501B-A23B`](https://huggingface.co/reflection/Beam-1.0-501B-A23B) · [Runtime instructions](https://huggingface.co/reflection/Beam-1.0-501B-A23B). Review the checkpoint instructions. No specific runtime from the local setup guide was verified for this release.
- **Local options:** Review publisher instructions. [Local setup index](../local-runtimes.md#model-reflection-beam-1-0)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/reflection/Beam-1.0-501B-A23B)

## Security and licensing

[Apache 2.0](https://huggingface.co/reflection/Beam-1.0-501B-A23B). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [GPT-6.2 Sol](openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Lower reference cost · [GLM-5.3-Flash](z-ai-glm-5-3-flash.md) · $0.196 (S) · OpenRouter. Draft small implementation changes from an interface screenshot.
- Local option · [Kimi K3.1 Pro](kimi-k3-1-pro.md) · $2.04 (M) · OpenRouter. Trace a defect through a large repository and propose a coordinated patch.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/reflection/Beam-1.0-501B-A23B)
- [artificialanalysis.ai/reflection-beam](https://artificialanalysis.ai/models/reflection-beam)
- [openrouter.ai/beam-1.0-501b-a23b](https://openrouter.ai/reflection/beam-1.0-501b-a23b)
