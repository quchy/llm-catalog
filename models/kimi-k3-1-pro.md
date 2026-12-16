# Kimi K3.1 Pro

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Kimi · `kimi-k3-1-pro` · Generally available · Hybrid · Weights · restricted weights

[Publisher documentation](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) · [Independent evaluation](https://artificialanalysis.ai/models/kimi-k3-1-pro)

## Overview

Independent evaluation configuration · Kimi K3.1 Pro. The linked publisher checkpoint is moonshotai/Kimi-K3.1-Pro.

**Overall** A · 47 · **Coding** A · 49 · **Reference cost** $2.04 (M) · OpenRouter

**Tags** coding, image input

## Best at

Trace a defect through a large repository and propose a coordinated patch. The largest component score with Kimi Code CLI was Terminal-Bench 4.1 (67). Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (50).

## Weak at

Serving a 3T-class checkpoint locally requires substantial capacity planning. The smallest component score was FrontierCode-AA 2.0 (22). The tasks use different grading rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (15.3).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Kimi K3.1 Pro · 48.9% correct. Among responses outside the correct set, 37.3% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

A broad patch can silently change unrelated public behavior.

## Recommended use cases

- Locate an incompatible serialization change across services.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Run compatibility tests and inspect changes outside the failing path.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 1,048,576 tokens · **Max output** 693,000 tokens

Check the context reserved for generation, tool results and reasoning on the selected runtime. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) |  |
| Inputs | Image input | [Supported](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for moonshotai/kimi-k3.1-pro only |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for moonshotai/kimi-k3.1-pro only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [47 points](https://artificialanalysis.ai/models/kimi-k3-1-pro) · Kimi K3.1 Pro · $3.68 per test task · 38 min/task · 181.44 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [49 points](https://artificialanalysis.ai/agents/coding-agents) · Kimi Code CLI · Kimi K3.1 Pro · $2.94 per test task · 41.8 min/task · FrontierCode-AA 2.0 22 · Terminal-Bench 4.1 67 · SWE-Atlas-QnA-AA 57

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `moonshotai/kimi-k3.1-pro` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/moonshotai/kimi-k3.1-pro) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.21 / $8.1 per million tokens. Estimated input / output / overall: $0.42 (S) / $1.62 (M) / $2.04 (M). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 693,000

## Hardware and local inference

- **Run locally:** [`moonshotai/Kimi-K3.1-Pro`](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) · [Runtime instructions](https://huggingface.co/moonshotai/Kimi-K3.1-Pro). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang). [Local setup index](../local-runtimes.md#model-kimi-k3-1-pro)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)

## Security and licensing

[Kimi K3.1-Pro Licence](https://huggingface.co/moonshotai/Kimi-K3.1-Pro). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [GPT-6.2 Sol](openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Lower reference cost · [GLM-5.3-Flash](z-ai-glm-5-3-flash.md) · $0.196 (S) · OpenRouter. Draft small implementation changes from an interface screenshot.
- Local option · [Amazon Ergo](amazon-ergo.md) · Local compute unpriced. Plan repository edits and inspect build failures across dependent packages.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)
- [artificialanalysis.ai/kimi-k3-1-pro](https://artificialanalysis.ai/models/kimi-k3-1-pro)
- [openrouter.ai/kimi-k3.1-pro](https://openrouter.ai/moonshotai/kimi-k3.1-pro)
