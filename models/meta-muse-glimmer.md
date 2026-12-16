# Muse Glimmer

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Meta · `meta-muse-glimmer` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/meta-models/Muse-Glimmer-30B) · [Independent evaluation](https://artificialanalysis.ai/models/muse-glimmer)

## Overview

Independent evaluation configuration · Muse Glimmer High. The linked publisher checkpoint is meta-models/Muse-Glimmer-30B.

**Overall** C · 6 · **Coding** Unrated · **Reference cost** $0.44 (S) · OpenRouter

**Tags** coding, image input

## Best at

Test tool selection and recovery in a small local agent.

## Weak at

Audio is outside its documented modalities. Spoken instructions need separate transcription.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A failed request can be mistaken for successful completion.

## Recommended use cases

- Recover from a failed image lookup with one controlled retry.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Return a simulated error and require evidence of a corrected call.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 131,072 tokens · **Max output** 117,964 tokens

Check the context reserved for generation, tool results and reasoning on the selected runtime. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/meta-models/Muse-Glimmer-30B) |  |
| Inputs | Image input | [Supported](https://huggingface.co/meta-models/Muse-Glimmer-30B) |  |
| Inputs | Audio input | [Unsupported](https://huggingface.co/meta-models/Muse-Glimmer-30B) |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/meta-models/Muse-Glimmer-30B) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | [Unsupported](https://huggingface.co/meta-models/Muse-Glimmer-30B) |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/meta-models/Muse-Glimmer-30B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/meta-models/Muse-Glimmer-30B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/meta-models/Muse-Glimmer-30B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/meta-models/Muse-Glimmer-30B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for meta/muse-glimmer-30b only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/meta-models/Muse-Glimmer-30B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/meta-models/Muse-Glimmer-30B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/meta-models/Muse-Glimmer-30B) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/meta-models/Muse-Glimmer-30B) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [6 points](https://artificialanalysis.ai/models/muse-glimmer) · Muse Glimmer High · $0.15 per test task · 4.7 min/task · 15.79 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `meta/muse-glimmer-30b` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/meta/muse-glimmer-30b) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.13 / $0.9 per million tokens. Estimated input / output / overall: $0.26 (S) / $0.18 (S) / $0.44 (S). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 131,072 tokens · output limit 117,964

## Hardware and local inference

- **Run locally:** [`meta-models/Muse-Glimmer-30B`](https://huggingface.co/meta-models/Muse-Glimmer-30B) · [Runtime instructions](https://huggingface.co/meta-models/Muse-Glimmer-30B). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [llama.cpp](../local-runtimes.md#llamacpp). [Local setup index](../local-runtimes.md#model-meta-muse-glimmer)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/meta-models/Muse-Glimmer-30B)

## Security and licensing

[Apache 2.0](https://huggingface.co/meta-models/Muse-Glimmer-30B). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [GPT-6.2 Sol](openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Lower reference cost · [GLM-5.3-Flash](z-ai-glm-5-3-flash.md) · $0.196 (S) · OpenRouter. Draft small implementation changes from an interface screenshot.
- Local option · [Kimi K3.1 Pro](kimi-k3-1-pro.md) · $2.04 (M) · OpenRouter. Trace a defect through a large repository and propose a coordinated patch.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/meta-models/Muse-Glimmer-30B)
- [artificialanalysis.ai/muse-glimmer](https://artificialanalysis.ai/models/muse-glimmer)
- [openrouter.ai/muse-glimmer-30b](https://openrouter.ai/meta/muse-glimmer-30b)
