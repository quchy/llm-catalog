# MiMo-V2.6-Pro

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Xiaomi · `xiaomi-mimo-v2-6-pro` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) · [Independent evaluation](https://artificialanalysis.ai/models/mimo-v2-6-pro)

## Overview

Independent evaluation configuration · MiMo-V2.6-Pro. The linked publisher checkpoint is XiaomiMiMo/MiMo-V2.6-Pro-RL.

**Overall** B · 30 · **Coding** Unrated · **Reference cost** $1.044 (M) · OpenRouter

**Tags** documents, image input, audio input, video input

## Best at

Cross-check multimodal observations against a written problem statement.

## Weak at

Single-modality scores do not settle timing accuracy across audio and video.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A transcript may lose the timing relationship between sound and motion.

## Recommended use cases

- Identify a warning sound and the corresponding on-screen alert.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Check the audio and video at each cited timestamp.

## Capabilities

**Inputs → outputs** text, image, audio, video → text

**Context** 1,048,576 tokens · **Max output** 131,072 tokens

OpenRouter lists this context for xiaomi/mimo-v2.6-pro. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) |  |
| Inputs | Image input | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) |  |
| Inputs | Audio input | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) |  |
| Inputs | Video input | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for xiaomi/mimo-v2.6-pro only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for xiaomi/mimo-v2.6-pro only |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [30 points](https://artificialanalysis.ai/models/mimo-v2-6-pro) · MiMo-V2.6-Pro · $0.26 per test task · 43.9 min/task · 42.46 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `xiaomi/mimo-v2.6-pro` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/xiaomi/mimo-v2.6-pro) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.435 / $0.87 per million tokens. Estimated input / output / overall: $0.87 (S) / $0.174 (S) / $1.044 (M). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 131,072

## Hardware and local inference

- **Run locally:** [`XiaomiMiMo/MiMo-V2.6-Pro-RL`](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) · [Runtime instructions](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang). [Local setup index](../local-runtimes.md#model-xiaomi-mimo-v2-6-pro)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL)

## Security and licensing

[MIT](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Lower reference cost · [Qwen4 35B A3B](alibaba-qwen4-35b-a3b.md) · $0.0768 (S) · OpenRouter. Prototype a local visual assistant using a sparse checkpoint.
- Local option · [Ling 3.2 Flash](inclusionai-ling-3-2-flash.md) · $0.78 (S) · OpenRouter. Extract evidence from illustrated reports and short video sequences.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL)
- [artificialanalysis.ai/mimo-v2-6-pro](https://artificialanalysis.ai/models/mimo-v2-6-pro)
- [openrouter.ai/mimo-v2.6-pro](https://openrouter.ai/xiaomi/mimo-v2.6-pro)
