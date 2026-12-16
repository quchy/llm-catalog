# Inkling

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Thinking Machines · `thinking-machines-inkling` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/thinkingmachines/Inkling) · [Independent evaluation](https://artificialanalysis.ai/models/inkling)

## Overview

Independent evaluation configuration · Inkling Xhigh. The linked publisher checkpoint is thinkingmachines/Inkling.

**Overall** C · 13 · **Coding** Unrated · **Reference cost** $3.4 (L) · OpenRouter

**Tags** documents, image input, audio input

## Best at

Combine a short recording with a related image and written question.

## Weak at

A mixed-media evaluation gives little evidence about identifying individual speakers.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

Background speech can be mistaken for the primary speaker.

## Recommended use cases

- Pair an audio description with a reference image.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Check quotations against speaker-labeled audio segments.

## Capabilities

**Inputs → outputs** text, image, audio → text

**Context** 1,048,576 tokens · **Max output** 262,144 tokens

OpenRouter lists this context for thinkingmachines/inkling. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/thinkingmachines/Inkling) |  |
| Inputs | Image input | [Supported](https://huggingface.co/thinkingmachines/Inkling) |  |
| Inputs | Audio input | [Supported](https://huggingface.co/thinkingmachines/Inkling) |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/thinkingmachines/Inkling) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/thinkingmachines/Inkling) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/thinkingmachines/Inkling) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/thinkingmachines/Inkling) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for thinkingmachines/inkling only |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/thinkingmachines/Inkling) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/thinkingmachines/Inkling) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/thinkingmachines/Inkling) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [13 points](https://artificialanalysis.ai/models/inkling) · Inkling Xhigh · $1.35 per test task · 13.4 min/task · 23.69 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `thinkingmachines/inkling` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/thinkingmachines/inkling) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $1.2 / $5 per million tokens. Estimated input / output / overall: $2.4 (M) / $1 (M) / $3.4 (L). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 262,144

## Hardware and local inference

- **Run locally:** [`thinkingmachines/Inkling`](https://huggingface.co/thinkingmachines/Inkling) · [Runtime instructions](https://huggingface.co/thinkingmachines/Inkling). Review the checkpoint instructions. No specific runtime from the local setup guide was verified for this release.
- **Local options:** Review publisher instructions. [Local setup index](../local-runtimes.md#model-thinking-machines-inkling)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/thinkingmachines/Inkling)

## Security and licensing

[Apache 2.0](https://huggingface.co/thinkingmachines/Inkling). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Lower reference cost · [Qwen4 35B A3B](alibaba-qwen4-35b-a3b.md) · $0.0768 (S) · OpenRouter. Prototype a local visual assistant using a sparse checkpoint.
- Local option · [Ling 3.2 Flash](inclusionai-ling-3-2-flash.md) · $0.78 (S) · OpenRouter. Extract evidence from illustrated reports and short video sequences.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/thinkingmachines/Inkling)
- [artificialanalysis.ai/inkling](https://artificialanalysis.ai/models/inkling)
- [openrouter.ai/inkling](https://openrouter.ai/thinkingmachines/inkling)
