# Qwen2.5 7B Instruct

[Catalog](../README.md) · [Low-cost, high-volume work](../README.md#low-cost-high-volume-work) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Qwen (Alibaba Cloud) · `qwen-qwen2-5-7b-instruct` · Generally available · Local · Weights · open weights

[Publisher documentation](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)

## Overview

A general instruction model for short answers, structured text and code helpers.

**Overall** Unrated · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** volume, coding, multilingual, consumer-gpu

## Best at

Its official GPTQ-Int4 profile provides a measured starting point for single-GPU deployment and task-budget estimates.

## Weak at

Quantization or aggressive context expansion can change accuracy. Re-test both on the target device.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

Well-formed structured text can still contain an invented value.

## Recommended use cases

- Its official GPTQ-Int4 profile provides a measured starting point for single-GPU deployment and task-budget estimates.

## When to avoid

Avoid automatic routing without a rejection path for incomplete and ambiguous records.

## Validation guidance

Check all nonempty fields against explicit spans of the input.

## Capabilities

**Inputs → outputs** text → text

**Context** 131,072 tokens · **Max output** 8,192 tokens

Publisher supports up to 131,072 tokens with YaRN and up to 8,192 generated tokens; standard configuration is 32,768.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | Undocumented |  |
| Tasks | Mathematics | [Supported](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | [Limited](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) | Instruction following for JSON. No runtime guarantee of schema enforcement. |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | Undocumented |  |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | Undocumented |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · Unrated. No comparable result in this edition.
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [HumanEval](../benchmarks.md#benchmark-humaneval):** 84.8 %. Tests whether a model can implement a short Python function from its signature and docstring. Qwen2.5 technical report, comparison of 7B instruction-tuned checkpoints. Score belongs to the publisher's standard model evaluation; it was not remeasured at GPTQ-Int4. [Evidence](https://arxiv.org/html/2412.15115v1)
- **Source-reported — Inference speed:** 38.27 tokens/s. Transformers 4.46.0, single NVIDIA A100 80 GB, GPTQ-Int4, batch 1, 6,144 input tokens and 2,048 generated. Same row reports 6.52 GB GPU memory. [Evidence](https://qwen.readthedocs.io/en/v2.5/benchmark/speed_benchmark.html)

Use this benchmark to plan memory validation. Compare speed locally using the same input and output lengths.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 4,945,526 downloads (rolling 30 days). Tracks interest in the standard 7B instruct checkpoint. Separately published GPTQ and GGUF packages have independent counters. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/Qwen/Qwen2.5-7B-Instruct)
- **Access** · Hugging Face weights, Ollama local
- **Ollama (local):** `ollama run qwen2.5:7b-instruct`. 4.7 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/qwen2.5:7b-instruct)
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`Qwen/Qwen2.5-7B-Instruct`](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) · [Runtime instructions](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GPTQ-Int4). Transformers and compatible GPTQ kernels
- **Local options:** [Transformers](../local-runtimes.md#hugging-face-transformers), [LM Studio](https://lmstudio.ai/models/qwen/qwen2.5-7b). [Local setup index](../local-runtimes.md#model-qwen-qwen2-5-7b-instruct)
- **Hardware:** artifact 5.575 GB, VRAM 6.52 GB (GPTQ-Int4, 6,144 tokens). Qwen measured 6.52 GB on one A100 80 GB, batch 1, 6,144 input tokens and 2,048 generated tokens. This is measured usage on that device, not a 16 GB consumer-card latency benchmark. The two GPTQ weight shards total 5.575 GB on disk. [Hardware source](https://qwen.readthedocs.io/en/v2.5/benchmark/speed_benchmark.html)

## Security and licensing

[Apache-2.0](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct). Commercial use is permitted subject to the Apache 2.0 license, including applicable redistribution and notice requirements.

Parse output against the application schema. Run generated code and tests in an isolated workspace with synthetic fixtures.

Long-form markup can be syntactically valid but semantically wrong. Code completions can refer to nonexistent or incompatible APIs.

## Alternatives

- Rated alternative · [Muse Ember 1.1](meta-muse-ember-1-1.md) · $0.21 (S) · OpenRouter. Route small subtasks and organize images in a larger workflow.
- Local option · [DeepSeek V4.1 Flash 1214](deepseek-v4-1-flash-1214.md) · $0.84 (S) · OpenRouter. Repeat tool-assisted coding and reasoning jobs on the December checkpoint.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
- [huggingface.co/Qwen2.5-7B-Instruct-GPTQ-Int4](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GPTQ-Int4)
- [huggingface.co/main](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GPTQ-Int4/tree/main)
- [qwen.readthedocs.io/speed_benchmark.html](https://qwen.readthedocs.io/en/v2.5/benchmark/speed_benchmark.html)
- [arxiv.org/2412.15115v1](https://arxiv.org/html/2412.15115v1)
