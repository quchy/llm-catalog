# DeepSeek V4.1 Flash (1017)

[Catalog](../README.md) · [Low-cost, high-volume work](../README.md#low-cost-high-volume-work) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

DeepSeek · `deepseek-v4-1-flash-1017` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)

## Overview

Long-context text and image model designed for lower-cost reasoning and frequent requests.

**Overall** Unrated · **Coding** B · 37 · **Reference cost** $0.84 (S) · DeepSeek

**Tags** vision, long context, tool use, variable pricing

## Best at

Published results cover visual questions and developer tasks, useful when evaluating a single route for both classes of request. The largest component score with DeepSeek Harness was SWE-Atlas-QnA-AA (62).

## Weak at

The online name points to a checkpoint and can be reassigned. Cost savings depend on cache hits, request timing and generated length. The smallest component score was FrontierCode-AA 2.0 (21). The tasks use different grading rules.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A low-resolution chart can hide a change of unit.

## Recommended use cases

- Published results cover visual questions and developer tasks, useful when evaluating a single route for both classes of request.

## When to avoid

Avoid automatic routing without a rejection path for incomplete and ambiguous records.

## Validation guidance

Compare results before and after cropping the chart at native resolution.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 1,048,576 tokens · **Max output** Unverified

1M published context, 1048576 configured positions. The direct shared API lists up to 384K output within the context window.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) |  |
| Inputs | Image input | [Supported](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · Unrated. No comparable result in this edition.
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [37 points](https://artificialanalysis.ai/agents/coding-agents) · DeepSeek Harness · DeepSeek V4.1 Flash 1017 (Max) · $0.32 per test task · 31.4 min/task · FrontierCode-AA 2.0 21 · Terminal-Bench 4.1 28 · SWE-Atlas-QnA-AA 62

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [Humanity’s Last Exam](../benchmarks.md#benchmark-hle):** 42.6 %. Tests whether a model can answer expert-written questions across academic fields, including questions with images. October 17 release, all modalities, without tools. Its text-only subset scored 44.0. [Evidence](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- **Source-reported — [DeepSWE v1.1](../benchmarks.md#benchmark-deepswe-1-1):** 77 %. Tests whether an agent can complete long, multi-step engineering changes in an existing repository. Publisher result for the 1017 checkpoint using the Mini-SWE-V2 harness. [Evidence](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)

The publisher reports shorter task execution than the prior checkpoint. Measure absolute latency for this build and workload; earlier Flash hardware benchmarks may describe different weights.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 508,849 downloads (rolling 30 days). Download events for the October 17 Flash update. This excludes the previous Flash checkpoint’s downloads and hosted inference traffic. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- **Access** · DeepSeek API, Ollama Cloud, Hugging Face weights, Ollama local
- **Ollama (local):** `ollama run deepseek-v4.1-flash:763b-a16b-1017-mxfp8`. 511 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/deepseek-v4.1-flash:763b-a16b-1017-mxfp8)
- **Ollama Cloud:** `ollama run deepseek-v4.1-flash:1017-cloud`. [Ollama tag](https://ollama.com/library/deepseek-v4.1-flash:1017-cloud)
- **DeepSeek · DeepSeek API:** `deepseek-flash` (alias). Documented hosted alias. Reconfirm which checkpoint it serves before comparing outcomes. [Model](https://api-docs.deepseek.com/quick_start/pricing/) · [Quickstart](https://api-docs.deepseek.com/). Input / output $0.3 / $1.2 per million tokens. Estimated input / output / overall: $0.6 (S) / $0.24 (S) / $0.84 (S). Peak UTC windows are weekdays 01:00–04:00 and 06:00–10:00, excluding Chinese public holidays. Displayed rates are peak cache-miss input and output, in USD per million. Off-peak rates are $0.15/$0.60. Peak/off-peak cached input is $0.006/$0.003. Old V4 Flash IDs now route to the 1017 model. [Pricing, 2026-12-14](https://api-docs.deepseek.com/quick_start/pricing/)
- **Ollama · Ollama Cloud:** `deepseek-v4.1-flash:1017-cloud` (versioned). Use the documented tag through the signed-in Ollama client or its local HTTP API. The request runs in Ollama Cloud. [Model](https://ollama.com/library/deepseek-v4.1-flash:1017-cloud) · [Quickstart](https://docs.ollama.com/cloud). Input / output $0.3 / $1.2 per million tokens. Estimated input / output / overall: $0.6 (S) / $0.24 (S) / $0.84 (S). Standard pay-as-you-go USD per million uncached input and output tokens. Plan credits may apply. Off-peak rates are half the displayed price; check Ollama’s UTC schedule. [Pricing, 2026-12-14](https://ollama.com/pricing)

## Hardware and local inference

- **Run locally:** [`deepseek-ai/DeepSeek-V4.1-Flash-1017`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) · [Runtime instructions](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4.1-Flash). vLLM or the publisher’s reference implementation
- **Local options:** [vLLM](../local-runtimes.md#vllm). [Local setup index](../local-runtimes.md#model-deepseek-v4-1-flash-1017)
- **Hardware:** artifact 510.3 GB (Release labeled FP8 with mixed-precision components). 48 model shards total 510.30 GB. vLLM documents a 768 GB, four-GB200 tray or an eight-H200 node as hardware examples. Host offload and the KV cache change GPU memory requirements. [Hardware source](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4.1-Flash)

## Security and licensing

[MIT](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017). Commercial use permitted under the MIT license. Retain the copyright and license notice.

Enforce a per-request token limit and bounded tool budget. Validate document-derived actions separately from model output.

Image resolution can affect fine chart details. Long chains of tool calls can exhaust a task budget despite low per-token prices.

## Alternatives

- Rated alternative · [Muse Ember 1.1](meta-muse-ember-1-1.md) · $0.21 (S) · OpenRouter. Route small subtasks and organize images in a larger workflow.
- Lower reference cost · [Solar Mini 4.5](upstage-solar-mini-4-5.md) · $0.084 (S) · OpenRouter. Route short English requests to a bounded set of tools.
- Local option · [DeepSeek V4.1 Flash 1214](deepseek-v4-1-flash-1214.md) · $0.84 (S) · OpenRouter. Repeat tool-assisted coding and reasoning jobs on the December checkpoint.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- [huggingface.co/08c8657f02291e11b6f6b63e0e16014f8e748518](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/tree/08c8657f02291e11b6f6b63e0e16014f8e748518)
- [recipes.vllm.ai/DeepSeek-V4.1-Flash](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4.1-Flash)
- [api-docs.deepseek.com/pricing](https://api-docs.deepseek.com/quick_start/pricing/)
- [api-docs.deepseek.com/documentation](https://api-docs.deepseek.com/)
- [huggingface.co/config.json](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/raw/main/config.json)
