# MiniMax-M3.1-Flash

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

MiniMax · `minimax-m3-1-flash` · Generally available · Local · Weights · restricted weights

[Publisher documentation](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) · [Independent evaluation](https://artificialanalysis.ai/models/minimax-m3-1-flash)

## Overview

Independent evaluation configuration · MiniMax-M3.1-Flash. The linked publisher checkpoint is MiniMaxAI/MiniMax-M3.1-Flash.

**Overall** B · 29 · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** coding, image input, video input

## Best at

Prototype computer interactions and repair visual regressions.

## Weak at

The long window does not guarantee low latency during repeated screenshot processing.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A suggested action may rely on stale screen coordinates.

## Recommended use cases

- Recreate a missing loading state from a visual test.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Capture the screen after every step and assert the resulting state.

## Capabilities

**Inputs → outputs** text, image, video → text

**Context** 1,000,000 tokens · **Max output** Unverified

Check the context reserved for generation, tool results and reasoning on the selected runtime.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) |  |
| Inputs | Image input | [Supported](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | [Supported](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | Undocumented |  |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [29 points](https://artificialanalysis.ai/models/minimax-m3-1-flash) · MiniMax-M3.1-Flash · $0.49 per test task · 16.7 min/task · 69.13 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`MiniMaxAI/MiniMax-M3.1-Flash`](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) · [Runtime instructions](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [Transformers](../local-runtimes.md#hugging-face-transformers). [Local setup index](../local-runtimes.md#model-minimax-m3-1-flash)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash)

## Security and licensing

[MINIMAX COMMUNITY LICENSE](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it.

## Alternatives

- Higher overall score · [GPT-6.2 Sol](openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Local option · [Kimi K3.1 Pro](kimi-k3-1-pro.md) · $2.04 (M) · OpenRouter. Trace a defect through a large repository and propose a coordinated patch.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash)
- [artificialanalysis.ai/minimax-m3-1-flash](https://artificialanalysis.ai/models/minimax-m3-1-flash)
