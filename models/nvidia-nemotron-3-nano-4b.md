# NVIDIA Nemotron 3 Nano 4B

[Catalog](../README.md) · [Low-cost, high-volume work](../README.md#low-cost-high-volume-work) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

NVIDIA · `nvidia-nemotron-3-nano-4b` · Generally available · Local · Weights · restricted weights

[Publisher documentation](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) · [Independent evaluation](https://artificialanalysis.ai/models/nvidia-nemotron-3-nano-4b)

## Overview

Independent evaluation configuration · NVIDIA Nemotron 3 Nano 4B. The linked publisher checkpoint is nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16.

**Overall** C · 2 · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** volume

## Best at

Test small-model tool use and text extraction under tight resource limits.

## Weak at

The documented text workflow needs an upstream parser for visual forms.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

Numeric strings may lose leading zeros or units.

## Recommended use cases

- Preserve leading zeros while normalizing part numbers.

## When to avoid

Avoid automatic routing without a rejection path for incomplete and ambiguous records.

## Validation guidance

Compare normalized records with the original strings.

## Capabilities

**Inputs → outputs** text → text

**Context** Exact limit unverified · **Max output** Unverified

Artificial Analysis lists approximately 262k tokens. Exact configuration unverified.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [2 points](https://artificialanalysis.ai/models/nvidia-nemotron-3-nano-4b) · NVIDIA Nemotron 3 Nano 4B
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16`](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) · [Runtime instructions](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [Transformers](../local-runtimes.md#hugging-face-transformers). [Local setup index](../local-runtimes.md#model-nvidia-nemotron-3-nano-4b)
- **Hardware:** No verified numeric memory profile (BF16). No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16)

## Security and licensing

[Nvidia Nemotron Open Model License](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it.

## Alternatives

- Higher overall score · [Muse Ember 1.1](meta-muse-ember-1-1.md) · $0.21 (S) · OpenRouter. Route small subtasks and organize images in a larger workflow.
- Local option · [DeepSeek V4.1 Flash 1214](deepseek-v4-1-flash-1214.md) · $0.84 (S) · OpenRouter. Repeat tool-assisted coding and reasoning jobs on the December checkpoint.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16)
- [artificialanalysis.ai/nvidia-nemotron-3-nano-4b](https://artificialanalysis.ai/models/nvidia-nemotron-3-nano-4b)
