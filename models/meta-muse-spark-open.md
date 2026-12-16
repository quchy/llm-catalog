# Muse Spark Open

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Meta · `meta-muse-spark-open` · Generally available · Hybrid · Weights · restricted weights

[Publisher documentation](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) · [Independent evaluation](https://artificialanalysis.ai/models/muse-spark-open)

## Overview

Independent evaluation configuration · Muse Spark Open Xhigh. The linked publisher checkpoint is meta-models/Muse-Spark-Open-816B-A42B.

**Overall** C · 25 · **Coding** Unrated · **Reference cost** $3.35 (L) · OpenRouter

**Tags** documents, image input, audio input, video input

## Best at

Ground a multimodal answer in images and recorded speech.

## Weak at

An 816B checkpoint has high storage and serving demands even with sparse activation.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A speaker can be associated with an unrelated visual cue.

## Recommended use cases

- Cross-check an interview clip against the accompanying presentation.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Test overlapping voices and request supporting time ranges.

## Capabilities

**Inputs → outputs** text, image, audio, video → text

**Context** 1,048,576 tokens · **Max output** 943,718 tokens

OpenRouter lists this context for meta/muse-spark-open. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) |  |
| Inputs | Image input | [Supported](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) |  |
| Inputs | Audio input | [Supported](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) |  |
| Inputs | Video input | [Supported](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for meta/muse-spark-open only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for meta/muse-spark-open only |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [25 points](https://artificialanalysis.ai/models/muse-spark-open) · Muse Spark Open Xhigh · $1.77 per test task · 6.2 min/task · 10.04 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `meta/muse-spark-open` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/meta/muse-spark-open) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $1.25 / $4.25 per million tokens. Estimated input / output / overall: $2.5 (M) / $0.85 (S) / $3.35 (L). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 943,718

## Hardware and local inference

- **Run locally:** [`meta-models/Muse-Spark-Open-816B-A42B`](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) · [Runtime instructions](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [llama.cpp](../local-runtimes.md#llamacpp). [Local setup index](../local-runtimes.md#model-meta-muse-spark-open)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B)

## Security and licensing

[Muse Model License](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Lower reference cost · [Qwen4 35B A3B](alibaba-qwen4-35b-a3b.md) · $0.0768 (S) · OpenRouter. Prototype a local visual assistant using a sparse checkpoint.
- Local option · [Ling 3.2 Flash](inclusionai-ling-3-2-flash.md) · $0.78 (S) · OpenRouter. Extract evidence from illustrated reports and short video sequences.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B)
- [artificialanalysis.ai/muse-spark-open](https://artificialanalysis.ai/models/muse-spark-open)
- [openrouter.ai/muse-spark-open](https://openrouter.ai/meta/muse-spark-open)
