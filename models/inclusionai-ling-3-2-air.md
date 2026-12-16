# Ling 3.2 Air

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

InclusionAI · `inclusionai-ling-3-2-air` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/inclusionAI/Ling-3.2-air) · [Independent evaluation](https://artificialanalysis.ai/models/ling-3-2-air)

## Overview

Independent evaluation configuration · Ling-3.2-air. The linked publisher checkpoint is inclusionAI/Ling-3.2-air.

**Overall** C · 23 · **Coding** Unrated · **Reference cost** $1.2 (M) · OpenRouter

**Tags** documents, image input

## Best at

Check professional document workflows against the publisher's automation results.

## Weak at

The card's long-prompt configuration calls for multiple high-memory GPUs.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A partially filled document can look complete while missing required fields.

## Recommended use cases

- Find incomplete cells in a report assembled by a multi-step workflow.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Validate every required cell and recompute formula outputs.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 262,144 tokens · **Max output** 32,768 tokens

OpenRouter lists this context for inclusionai/ling-3.2-air. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/inclusionAI/Ling-3.2-air) |  |
| Inputs | Image input | [Supported](https://huggingface.co/inclusionAI/Ling-3.2-air) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/inclusionAI/Ling-3.2-air) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/inclusionAI/Ling-3.2-air) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | Undocumented |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for inclusionai/ling-3.2-air only |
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
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/inclusionAI/Ling-3.2-air) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/inclusionAI/Ling-3.2-air) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [23 points](https://artificialanalysis.ai/models/ling-3-2-air) · Ling-3.2-air
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `inclusionai/ling-3.2-air` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/inclusionai/ling-3.2-air) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.5 / $1 per million tokens. Estimated input / output / overall: $1 (M) / $0.2 (S) / $1.2 (M). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 262,144 tokens · output limit 32,768

## Hardware and local inference

- **Run locally:** [`inclusionAI/Ling-3.2-air`](https://huggingface.co/inclusionAI/Ling-3.2-air) · [Runtime instructions](https://huggingface.co/inclusionAI/Ling-3.2-air). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang). [Local setup index](../local-runtimes.md#model-inclusionai-ling-3-2-air)
- **Hardware:** No verified numeric memory profile. The documented 256K example uses four 141 GB H20-3e or H200 GPUs. [Hardware source](https://huggingface.co/inclusionAI/Ling-3.2-air)

## Security and licensing

[MIT](https://huggingface.co/inclusionAI/Ling-3.2-air). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Lower reference cost · [Qwen4 35B A3B](alibaba-qwen4-35b-a3b.md) · $0.0768 (S) · OpenRouter. Prototype a local visual assistant using a sparse checkpoint.
- Local option · [Ling 3.2 Flash](inclusionai-ling-3-2-flash.md) · $0.78 (S) · OpenRouter. Extract evidence from illustrated reports and short video sequences.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/inclusionAI/Ling-3.2-air)
- [artificialanalysis.ai/ling-3-2-air](https://artificialanalysis.ai/models/ling-3-2-air)
- [openrouter.ai/ling-3.2-air](https://openrouter.ai/inclusionai/ling-3.2-air)
