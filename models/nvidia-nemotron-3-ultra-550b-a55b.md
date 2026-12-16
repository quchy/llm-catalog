# Nemotron 3 Ultra 550B A55B

[Catalog](../README.md) · [Reasoning and research](../README.md#reasoning-and-research) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

NVIDIA · `nvidia-nemotron-3-ultra-550b-a55b` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) · [Independent evaluation](https://artificialanalysis.ai/models/nemotron-3-ultra-550b-a55b)

## Overview

Independent evaluation configuration · Nemotron 3 Ultra 550B A55B Reasoning. The linked publisher checkpoint is nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16.

**Overall** C · 12 · **Coding** Unrated · **Reference cost** $1.44 (M) · OpenRouter

**Tags** reasoning

## Best at

Evaluate reasoning and tool planning on a large self-hosted text model.

## Weak at

The documented minimum GPU configurations exceed a typical workstation.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A long tool sequence may drift away from the original objective.

## Recommended use cases

- Cross-check intermediate results of a distributed planning task.

## When to avoid

Avoid unsourced conclusions when the reasoning cannot be reproduced independently.

## Validation guidance

Check each intermediate artifact against a predeclared acceptance test.

## Capabilities

**Inputs → outputs** text → text

**Context** 262,144 tokens · **Max output** 16,384 tokens

OpenRouter lists this context for nvidia/nemotron-3-ultra-550b-a55b. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for nvidia/nemotron-3-ultra-550b-a55b only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [12 points](https://artificialanalysis.ai/models/nemotron-3-ultra-550b-a55b) · Nemotron 3 Ultra 550B A55B Reasoning · $2.50 per test task · 4.8 min/task · 3.75 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `nvidia/nemotron-3-ultra-550b-a55b` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/nvidia/nemotron-3-ultra-550b-a55b) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.5 / $2.2 per million tokens. Estimated input / output / overall: $1 (M) / $0.44 (S) / $1.44 (M). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 262,144 tokens · output limit 16,384

## Hardware and local inference

- **Run locally:** [`nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16`](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) · [Runtime instructions](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [Transformers](../local-runtimes.md#hugging-face-transformers). [Local setup index](../local-runtimes.md#model-nvidia-nemotron-3-ultra-550b-a55b)
- **Hardware:** No verified numeric memory profile (BF16). NVIDIA lists eight B200 or H200 GPUs, or sixteen H100 GPUs, among its configurations. [Hardware source](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16)

## Security and licensing

[OpenMDW](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Claude Fable 5.2](anthropic-claude-fable-5-2.md) · $24 (XXL) · Anthropic. Reconcile conflicting engineering evidence across a long investigation.
- Lower reference cost · [gpt-oss-20b](openai-gpt-oss-20b.md) · $0.2 (S) · Oracle. A compact sparse reasoning model with configurable reasoning effort and native low-precision expert weights.
- Local option · [DeepSeek V4 Pro (0813)](deepseek-v4-pro-0813.md) · $3.432 (L) · DeepSeek. Reason about long text specifications and code-heavy decisions.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16)
- [artificialanalysis.ai/nemotron-3-ultra-550b-a55b](https://artificialanalysis.ai/models/nemotron-3-ultra-550b-a55b)
- [openrouter.ai/nemotron-3-ultra-550b-a55b](https://openrouter.ai/nvidia/nemotron-3-ultra-550b-a55b)
