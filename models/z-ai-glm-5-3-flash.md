# GLM-5.3-Flash

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Z AI · `z-ai-glm-5-3-flash` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/zai-org/GLM-5.3-Flash) · [Independent evaluation](https://artificialanalysis.ai/models/glm-5-3-flash)

## Overview

Independent evaluation configuration · GLM-5.3-Flash Max. The linked publisher checkpoint is zai-org/GLM-5.3-Flash.

**Overall** B · 28 · **Coding** B · 39 · **Reference cost** $0.196 (S) · OpenRouter

**Tags** coding, image input

## Best at

Draft small implementation changes from an interface screenshot. The largest component score with Claude Code was SWE-Atlas-QnA-AA (56).

## Weak at

Vision-language support alone does not establish detailed repository understanding. The smallest component score was FrontierCode-AA 2.0 (19). The tasks use different grading rules.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

Image cues can lead to incorrect assumptions about hidden state.

## Recommended use cases

- Generate a regression test from a screenshot and a typed event log.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Compare the patch with the state model and run interaction tests.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 1,048,576 tokens · **Max output** 131,072 tokens

OpenRouter lists this context for z-ai/glm-5.3-flash. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/zai-org/GLM-5.3-Flash) |  |
| Inputs | Image input | [Supported](https://huggingface.co/zai-org/GLM-5.3-Flash) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for z-ai/glm-5.3-flash only |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/zai-org/GLM-5.3-Flash) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for z-ai/glm-5.3-flash only |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://huggingface.co/zai-org/GLM-5.3-Flash) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for z-ai/glm-5.3-flash only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for z-ai/glm-5.3-flash only |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/zai-org/GLM-5.3-Flash) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/zai-org/GLM-5.3-Flash) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/zai-org/GLM-5.3-Flash) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [28 points](https://artificialanalysis.ai/models/glm-5-3-flash) · GLM-5.3-Flash Max · $0.58 per test task · 35.7 min/task · 107.24 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [39 points](https://artificialanalysis.ai/agents/coding-agents) · Claude Code · GLM-5.3-Flash (Max) · $0.58 per test task · 67.8 min/task · FrontierCode-AA 2.0 19 · Terminal-Bench 4.1 42 · SWE-Atlas-QnA-AA 56

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `z-ai/glm-5.3-flash` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/z-ai/glm-5.3-flash) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.074 / $0.24 per million tokens. Estimated input / output / overall: $0.148 (S) / $0.048 (S) / $0.196 (S). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 131,072

## Hardware and local inference

- **Run locally:** [`zai-org/GLM-5.3-Flash`](https://huggingface.co/zai-org/GLM-5.3-Flash) · [Runtime instructions](https://huggingface.co/zai-org/GLM-5.3-Flash). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [Transformers](../local-runtimes.md#hugging-face-transformers). [Local setup index](../local-runtimes.md#model-z-ai-glm-5-3-flash)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/zai-org/GLM-5.3-Flash)

## Security and licensing

[MIT](https://huggingface.co/zai-org/GLM-5.3-Flash). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [GPT-6.2 Sol](openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Local option · [Kimi K3.1 Pro](kimi-k3-1-pro.md) · $2.04 (M) · OpenRouter. Trace a defect through a large repository and propose a coordinated patch.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/zai-org/GLM-5.3-Flash)
- [artificialanalysis.ai/glm-5-3-flash](https://artificialanalysis.ai/models/glm-5-3-flash)
- [openrouter.ai/glm-5.3-flash](https://openrouter.ai/z-ai/glm-5.3-flash)
