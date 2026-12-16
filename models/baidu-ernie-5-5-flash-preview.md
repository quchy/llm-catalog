# ERNIE 5.5 Flash Preview

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Baidu · `baidu-ernie-5-5-flash-preview` · Preview · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) · [Independent evaluation](https://artificialanalysis.ai/models/ernie-5-5-flash)

## Overview

Independent evaluation configuration · ERNIE 5.5 Flash Preview. The linked publisher checkpoint is baidu/ERNIE-5.5-Flash-Preview.

**Overall** B · 31 · **Coding** B · 34 · **Reference cost** $0.786 (S) · OpenRouter

**Tags** coding

## Best at

Prototype code generation and procedural 3D scene construction. The largest component score with Claude Code was SWE-Atlas-QnA-AA (55).

## Weak at

This preview requires a fresh regression check before pinning an integration. The smallest component score was FrontierCode-AA 2.0 (10). The tasks use different grading rules.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A syntactically valid scene can have invalid geometry or scale.

## Recommended use cases

- Generate a scene description and test bounding dimensions.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Render a small fixture and assert object counts and dimensions.

## Capabilities

**Inputs → outputs** text → text

**Context** 1,024,000 tokens · **Max output** 921,600 tokens

OpenRouter lists this context for baidu/ernie-5.5-flash-preview. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for baidu/ernie-5.5-flash-preview only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for baidu/ernie-5.5-flash-preview only |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [31 points](https://artificialanalysis.ai/models/ernie-5-5-flash) · ERNIE 5.5 Flash Preview · $1.14 per test task · 11.9 min/task · 11.96 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [34 points](https://artificialanalysis.ai/agents/coding-agents) · Claude Code · ERNIE 5.5 Flash Preview · $15.47 per test task · 32.1 min/task · FrontierCode-AA 2.0 10 · Terminal-Bench 4.1 38 · SWE-Atlas-QnA-AA 55

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `baidu/ernie-5.5-flash-preview` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/baidu/ernie-5.5-flash-preview) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.28 / $1.13 per million tokens. Estimated input / output / overall: $0.56 (S) / $0.226 (S) / $0.786 (S). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,024,000 tokens · output limit 921,600

## Hardware and local inference

- **Run locally:** [`baidu/ERNIE-5.5-Flash-Preview`](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) · [Runtime instructions](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang). [Local setup index](../local-runtimes.md#model-baidu-ernie-5-5-flash-preview)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview)

## Security and licensing

[Apache 2.0](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [GPT-6.2 Sol](openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Lower reference cost · [GLM-5.3-Flash](z-ai-glm-5-3-flash.md) · $0.196 (S) · OpenRouter. Draft small implementation changes from an interface screenshot.
- Local option · [Kimi K3.1 Pro](kimi-k3-1-pro.md) · $2.04 (M) · OpenRouter. Trace a defect through a large repository and propose a coordinated patch.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview)
- [artificialanalysis.ai/ernie-5-5-flash](https://artificialanalysis.ai/models/ernie-5-5-flash)
- [openrouter.ai/ernie-5.5-flash-preview](https://openrouter.ai/baidu/ernie-5.5-flash-preview)
