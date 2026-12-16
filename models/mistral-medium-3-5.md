# Mistral Medium 3.5

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Mistral · `mistral-medium-3-5` · Generally available · Hybrid · Weights · restricted weights

[Publisher documentation](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) · [Independent evaluation](https://artificialanalysis.ai/models/mistral-medium-3-5)

## Overview

Independent evaluation configuration · Mistral Medium 3.5. The linked publisher checkpoint is mistralai/Mistral-Medium-3.5-128B.

**Overall** C · 5 · **Coding** Unrated · **Reference cost** $4.5 (L) · OpenRouter

**Tags** coding, image input

## Best at

Switch between instruction following, reasoning and development work locally.

## Weak at

A dense 128B checkpoint is costly to load for short interactive sessions.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A reasoning setting can change latency and completion length.

## Recommended use cases

- Compare high and low effort on an isolated lint fix.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Measure the same coding task at two effort levels and compare tests.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 262,144 tokens · **Max output** 209,715 tokens

Check the context reserved for generation, tool results and reasoning on the selected runtime. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) |  |
| Inputs | Image input | [Supported](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for mistralai/mistral-medium-3-5 only |
| API features | JSON mode | [Supported](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | Publisher describes JSON output. Check runtime enforcement. |
| API features | Function calling | [Supported](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [5 points](https://artificialanalysis.ai/models/mistral-medium-3-5) · Mistral Medium 3.5 · $1.04 per test task · 5 min/task · 26.5 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `mistralai/mistral-medium-3-5` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/mistralai/mistral-medium-3-5) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $1.5 / $7.5 per million tokens. Estimated input / output / overall: $3 (L) / $1.5 (M) / $4.5 (L). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 262,144 tokens · output limit 209,715

## Hardware and local inference

- **Run locally:** [`mistralai/Mistral-Medium-3.5-128B`](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) · [Runtime instructions](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [Transformers](../local-runtimes.md#hugging-face-transformers), [llama.cpp](../local-runtimes.md#llamacpp). [Local setup index](../local-runtimes.md#model-mistral-medium-3-5)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B)

## Security and licensing

[Modified MIT License](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [GPT-6.2 Sol](openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Lower reference cost · [GLM-5.3-Flash](z-ai-glm-5-3-flash.md) · $0.196 (S) · OpenRouter. Draft small implementation changes from an interface screenshot.
- Local option · [Kimi K3.1 Pro](kimi-k3-1-pro.md) · $2.04 (M) · OpenRouter. Trace a defect through a large repository and propose a coordinated patch.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B)
- [artificialanalysis.ai/mistral-medium-3-5](https://artificialanalysis.ai/models/mistral-medium-3-5)
- [openrouter.ai/mistral-medium-3-5](https://openrouter.ai/mistralai/mistral-medium-3-5)
