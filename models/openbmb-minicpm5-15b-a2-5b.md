# MiniCPM5-15B-A2.5B

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

OpenBMB · `openbmb-minicpm5-15b-a2-5b` · Generally available · Local · Weights · open weights

[Publisher documentation](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) · [Independent evaluation](https://artificialanalysis.ai/models/minicpm5-15b-a2-5b)

## Overview

Independent evaluation configuration · MiniCPM5-15B-A2.5B. The linked publisher checkpoint is openbmb/MiniCPM5-15B-A2.5B.

**Overall** C · 11 · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** coding

## Best at

Prototype compact local coding and tool workflows.

## Weak at

A long context can exhaust memory before reaching the configured maximum.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A generated call can use the right tool with incorrect parameter types.

## Recommended use cases

- Convert an API description into a typed request fixture.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Validate argument types and run against a mock service.

## Capabilities

**Inputs → outputs** text → text

**Context** 524,288 tokens · **Max output** Unverified

Check the context reserved for generation, tool results and reasoning on the selected runtime.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | [Supported](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [11 points](https://artificialanalysis.ai/models/minicpm5-15b-a2-5b) · MiniCPM5-15B-A2.5B · $0.00 per test task · 13.5 min/task · 24.01 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`openbmb/MiniCPM5-15B-A2.5B`](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) · [Runtime instructions](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [Transformers](../local-runtimes.md#hugging-face-transformers), [llama.cpp](../local-runtimes.md#llamacpp). [Local setup index](../local-runtimes.md#model-openbmb-minicpm5-15b-a2-5b)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)

## Security and licensing

[Apache 2.0](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it.

## Alternatives

- Higher overall score · [GPT-6.2 Sol](openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Local option · [Kimi K3.1 Pro](kimi-k3-1-pro.md) · $2.04 (M) · OpenRouter. Trace a defect through a large repository and propose a coordinated patch.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)
- [artificialanalysis.ai/minicpm5-15b-a2-5b](https://artificialanalysis.ai/models/minicpm5-15b-a2-5b)
