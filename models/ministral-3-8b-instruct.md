# Ministral 3 8B Instruct

[Catalog](../README.md) · [Low-cost, high-volume work](../README.md#low-cost-high-volume-work) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Mistral AI · `ministral-3-8b-instruct` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512)

## Overview

Compact instruction-tuned text and vision model designed for local and distributed inference.

**Overall** Unrated · **Coding** Unrated · **Reference cost** $0.33 (S) · Mistral AI

**Tags** compact, edge inference, vision, structured output

## Best at

A small GPU can support a local extraction prototype before the application sends any records to a provider.

## Weak at

Use benchmarks for the Instruct checkpoint. The separate Reasoning and Base variants have different scores.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

Resizing a narrow receipt can obscure decimal points.

## Recommended use cases

- A small GPU can support a local extraction prototype before the application sends any records to a provider.

## When to avoid

Avoid automatic routing without a rejection path for incomplete and ambiguous records.

## Validation guidance

Compare every price with the image at native resolution.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 262,144 tokens · **Max output** Unverified

Published model and text config support 262144 positions. A 12 GB serving setup does not imply full-context throughput.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) |  |
| Inputs | Image input | [Supported](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | [Supported](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | Native JSON output |
| API features | Function calling | [Supported](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · Unrated. No comparable result in this edition.
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [MATH Maj@1](../benchmarks.md#benchmark-math-maj-1):** 0.876 score (0–1). Tests solutions to competition mathematics problems with a reference final answer. Instruct comparison table, 8B checkpoint only. [Evidence](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512)
- **Source-reported — [MM MTBench](../benchmarks.md#benchmark-mm-mtbench):** 8.08 score. Tests open-ended, multi-turn conversations about images, including follow-up instructions. Instruct comparison table for the 8B vision-language checkpoint. [Evidence](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512)

Compare agreement on representative scans and short outputs before using raw tokens per second as a selection criterion.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 57,012 downloads (rolling 30 days). Download events for the 8B Instruct checkpoint. The Base, Reasoning and separately published quantized variants have independent counters. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/mistralai/Ministral-3-8B-Instruct-2512)
- **Access** · Mistral AI (La Plateforme API), Hugging Face weights, Ollama local
- **Ollama (local):** `ollama run ministral-3:8b-instruct-2512-q4_K_M`. 6 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/ministral-3:8b-instruct-2512-q4_K_M)
- **Mistral AI · La Plateforme API:** `ministral-8b-2512` (versioned). La Plateforme chat completions with an API key. [Model](https://docs.mistral.ai/models/model-cards/ministral-3-8b-25-12) · [Quickstart](https://docs.mistral.ai/inference/quickstarts/send-your-first-request). Input / output $0.15 / $0.15 per million tokens. Estimated input / output / overall: $0.3 (S) / $0.03 (S) / $0.33 (S). Standard API rates in USD per million uncached input and output tokens. [Pricing, 2026-12-14](https://docs.mistral.ai/inference/pricing)

## Hardware and local inference

- **Run locally:** [`mistralai/Ministral-3-8B-Instruct-2512`](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) · [Runtime instructions](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512). vLLM or Transformers
- **Local options:** [Transformers](../local-runtimes.md#hugging-face-transformers), [vLLM](../local-runtimes.md#vllm), [LM Studio](https://lmstudio.ai/models/mistralai/ministral-3-8b). [Local setup index](../local-runtimes.md#model-ministral-3-8b-instruct)
- **Hardware:** artifact 10.42 GB, VRAM 12 GB (FP8). The three model shards total 10.42 GB. Mistral reports a 12 GB FP8 fit, without a batch-size or context guarantee. [Hardware source](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512)

## Security and licensing

[Apache-2.0](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512). Commercial use permitted under Apache 2.0. Preserve applicable license and notice obligations when distributing.

Validate returned keys and data types and redact originals from routine logs. Keep local image handling inside the same access boundary as source documents.

Small changes in resizing can obscure narrow or dense images. Short structured responses can still contain unsupported values.

## Alternatives

- Rated alternative · [Muse Ember 1.1](meta-muse-ember-1-1.md) · $0.21 (S) · OpenRouter. Route small subtasks and organize images in a larger workflow.
- Lower reference cost · [Solar Mini 4.5](upstage-solar-mini-4-5.md) · $0.084 (S) · OpenRouter. Route short English requests to a bounded set of tools.
- Local option · [DeepSeek V4.1 Flash 1214](deepseek-v4-1-flash-1214.md) · $0.84 (S) · OpenRouter. Repeat tool-assisted coding and reasoning jobs on the December checkpoint.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512)
- [huggingface.co/d2ff65a33fc5f72d77a65a2bc366feefd44ca320](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512/tree/d2ff65a33fc5f72d77a65a2bc366feefd44ca320)
- [docs.mistral.ai/ministral-3-8b-25-12](https://docs.mistral.ai/models/model-cards/ministral-3-8b-25-12)
- [docs.mistral.ai/send-your-first-request](https://docs.mistral.ai/inference/quickstarts/send-your-first-request)
- [docs.mistral.ai/pricing](https://docs.mistral.ai/inference/pricing)
