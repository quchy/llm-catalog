# Ling 3.2 Flash

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

InclusionAI · `inclusionai-ling-3-2-flash` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/inclusionAI/Ling-3.2-flash) · [Independent evaluation](https://artificialanalysis.ai/models/ling-3-2-flash)

## Overview

Independent evaluation configuration · Ling 3.2 Flash. The linked publisher checkpoint is inclusionAI/Ling-3.2-flash.

**Overall** B · 33 · **Coding** Unrated · **Reference cost** $0.78 (S) · OpenRouter

**Tags** documents, image input, video input

## Best at

Extract evidence from illustrated reports and short video sequences. Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (19.7).

## Weak at

The card's multi-GPU examples make a single-workstation deployment uncertain. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (-6.7).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Ling 3.2 Flash · 31.8% correct. Among responses outside the correct set, 34.7% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

Nearby frames can be mistaken for simultaneous events.

## Recommended use cases

- Align a training video with the checklist shown in its slides.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Request frame ranges and check their order in the recording.

## Capabilities

**Inputs → outputs** text, image, video → text

**Context** 262,144 tokens · **Max output** 235,929 tokens

OpenRouter lists this context for inclusionai/ling-3.2-flash. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/inclusionAI/Ling-3.2-flash) |  |
| Inputs | Image input | [Supported](https://huggingface.co/inclusionAI/Ling-3.2-flash) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | [Supported](https://huggingface.co/inclusionAI/Ling-3.2-flash) |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/inclusionAI/Ling-3.2-flash) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/inclusionAI/Ling-3.2-flash) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | Undocumented |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for inclusionai/ling-3.2-flash only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for inclusionai/ling-3.2-flash only |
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
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/inclusionAI/Ling-3.2-flash) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/inclusionAI/Ling-3.2-flash) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [33 points](https://artificialanalysis.ai/models/ling-3-2-flash) · Ling 3.2 Flash · $0.76 per test task · 30 min/task · 37.15 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `inclusionai/ling-3.2-flash` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/inclusionai/ling-3.2-flash) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.3 / $0.9 per million tokens. Estimated input / output / overall: $0.6 (S) / $0.18 (S) / $0.78 (S). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 262,144 tokens · output limit 235,929

## Hardware and local inference

- **Run locally:** [`inclusionAI/Ling-3.2-flash`](https://huggingface.co/inclusionAI/Ling-3.2-flash) · [Runtime instructions](https://huggingface.co/inclusionAI/Ling-3.2-flash). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang). [Local setup index](../local-runtimes.md#model-inclusionai-ling-3-2-flash)
- **Hardware:** No verified numeric memory profile. The card describes 8 × 141 GB H20-3e or H200 systems or a four-GPU B300 setup. [Hardware source](https://huggingface.co/inclusionAI/Ling-3.2-flash)

## Security and licensing

[Mit](https://huggingface.co/inclusionAI/Ling-3.2-flash). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Lower reference cost · [Qwen4 35B A3B](alibaba-qwen4-35b-a3b.md) · $0.0768 (S) · OpenRouter. Prototype a local visual assistant using a sparse checkpoint.
- Local option · [Inkling 2 Small](thinking-machines-inkling-2-small.md) · $0.4 (S) · OpenRouter. Answer questions about screenshots paired with technical instructions.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/inclusionAI/Ling-3.2-flash)
- [artificialanalysis.ai/ling-3-2-flash](https://artificialanalysis.ai/models/ling-3-2-flash)
- [openrouter.ai/ling-3.2-flash](https://openrouter.ai/inclusionai/ling-3.2-flash)
