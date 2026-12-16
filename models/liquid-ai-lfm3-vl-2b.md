# LFM3-VL-2B

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Liquid AI · `liquid-ai-lfm3-vl-2b` · Generally available · Local · Weights · restricted weights

[Publisher documentation](https://huggingface.co/LiquidAI/LFM3-VL-2B) · [Independent evaluation](https://artificialanalysis.ai/models/lfm3-vl-2b)

## Overview

Independent evaluation configuration · LFM3-VL-2B. The linked publisher checkpoint is LiquidAI/LFM3-VL-2B.

**Overall** C · 2 · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** documents, image input, video input

## Best at

Run on-device visual checks over short video and still images.

## Weak at

On-device video quality depends on the frame sampling and resolution budget.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

Small moving objects can disappear between sampled frames.

## Recommended use cases

- Detect whether an object moved between two sampled frames.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Vary sampling intervals and compare detections with annotated frames.

## Capabilities

**Inputs → outputs** text, image, video → text

**Context** 131,072 tokens · **Max output** Unverified

Check the context reserved for generation, tool results and reasoning on the selected runtime.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/LiquidAI/LFM3-VL-2B) |  |
| Inputs | Image input | [Supported](https://huggingface.co/LiquidAI/LFM3-VL-2B) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | [Supported](https://huggingface.co/LiquidAI/LFM3-VL-2B) |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/LiquidAI/LFM3-VL-2B) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/LiquidAI/LFM3-VL-2B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/LiquidAI/LFM3-VL-2B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/LiquidAI/LFM3-VL-2B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/LiquidAI/LFM3-VL-2B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/LiquidAI/LFM3-VL-2B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/LiquidAI/LFM3-VL-2B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/LiquidAI/LFM3-VL-2B) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/LiquidAI/LFM3-VL-2B) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [2 points](https://artificialanalysis.ai/models/lfm3-vl-2b) · LFM3-VL-2B · $0.12 per test task · 2.1 min/task · 7.56 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`LiquidAI/LFM3-VL-2B`](https://huggingface.co/LiquidAI/LFM3-VL-2B) · [Runtime instructions](https://huggingface.co/LiquidAI/LFM3-VL-2B). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [Transformers](../local-runtimes.md#hugging-face-transformers), [llama.cpp](../local-runtimes.md#llamacpp). [Local setup index](../local-runtimes.md#model-liquid-ai-lfm3-vl-2b)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/LiquidAI/LFM3-VL-2B)

## Security and licensing

[lfm 1.0](https://huggingface.co/LiquidAI/LFM3-VL-2B). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it.

## Alternatives

- Higher overall score · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Local option · [Ling 3.2 Flash](inclusionai-ling-3-2-flash.md) · $0.78 (S) · OpenRouter. Extract evidence from illustrated reports and short video sequences.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/LiquidAI/LFM3-VL-2B)
- [artificialanalysis.ai/lfm3-vl-2b](https://artificialanalysis.ai/models/lfm3-vl-2b)
