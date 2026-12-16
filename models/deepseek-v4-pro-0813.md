# DeepSeek V4 Pro (0813)

[Catalog](../README.md) · [Reasoning and research](../README.md#reasoning-and-research) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

DeepSeek · `deepseek-v4-pro-0813` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) · [Independent evaluation](https://artificialanalysis.ai/models/deepseek-v4-pro)

## Overview

Text model with adjustable reasoning effort for long technical decisions and code-heavy tasks.

**Overall** C · 23 · **Coding** Unrated · **Reference cost** $3.432 (L) · DeepSeek

**Tags** long context, reasoning, code, mixture of experts, coding

## Best at

Published results distinguish performance with tools from unaided answers. Lower reasoning settings can reduce work on straightforward requests.

## Weak at

The hosted ID can move to another checkpoint. Serving the published weights needs multiple high-memory accelerators.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A plausible technical argument may cite a nonexistent requirement.

## Recommended use cases

- Reason about long text specifications and code-heavy decisions.

## When to avoid

Avoid unsourced conclusions when the reasoning cannot be reproduced independently.

## Validation guidance

Check each cited paragraph against the pinned specification.

## Capabilities

**Inputs → outputs** text → text

**Context** 1,048,576 tokens · **Max output** Unverified

Publishes 1M context; configuration has 1048576 positions. Direct API documents a maximum 384K output within that window.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | Undocumented |  |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [23 points](https://artificialanalysis.ai/models/deepseek-v4-pro) · DeepSeek V4 Pro 0813 Max · $1.77 per test task · 17.3 min/task · 60.57 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [Humanity’s Last Exam](../benchmarks.md#benchmark-hle):** 42.7 %. Tests whether a model can answer expert-written questions across academic fields, including questions with images. DeepSeek 0813 publisher comparison, no tools. The same row reports 60.0 with tools. [Evidence](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813)
- **Source-reported — [Terminal-Bench 2.1](../benchmarks.md#benchmark-terminal-bench-2-1):** 87.9 %. Tests whether an agent can finish multi-step tasks in a terminal environment. DeepSeek Harness minimal mode, maximum reasoning effort, temperature 1.0 and top-p 0.95 for public coding-agent tasks. [Evidence](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813)

Compare the same harness, sampling and tool allowance. A long reasoning run can increase latency even at a low token rate.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 40,012 downloads (rolling 30 days). Download events on the August 13 Pro checkpoint. Requests to the moving hosted API alias and downloads of other Pro revisions are outside this count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V4-Pro-0813)
- **Access** · DeepSeek API, Ollama Cloud, Hugging Face weights
- **Ollama Cloud:** `ollama run deepseek-v4-pro:0813-cloud`. [Ollama tag](https://ollama.com/library/deepseek-v4-pro:0813-cloud)
- **DeepSeek · DeepSeek API:** `deepseek-v4-pro` (alias). Documented hosted alias. Reconfirm which checkpoint it serves before comparing outcomes. [Model](https://api-docs.deepseek.com/quick_start/pricing/) · [Quickstart](https://api-docs.deepseek.com/). Input / output $1.32 / $3.96 per million tokens. Estimated input / output / overall: $2.64 (M) / $0.792 (S) / $3.432 (L). Peak UTC windows are weekdays 01:00–04:00 and 06:00–10:00, excluding Chinese public holidays. Displayed rates are peak cache-miss input and output, in USD per million. Off-peak rates are $0.66/$1.98. Peak/off-peak cache-hit input costs $0.044/$0.022. [Pricing, 2026-12-14](https://api-docs.deepseek.com/quick_start/pricing/)
- **Ollama · Ollama Cloud:** `deepseek-v4-pro:0813-cloud` (versioned). Use the documented tag through the signed-in Ollama client or its local HTTP API. The request runs in Ollama Cloud. [Model](https://ollama.com/library/deepseek-v4-pro:0813-cloud) · [Quickstart](https://docs.ollama.com/cloud). Input / output $1.32 / $3.96 per million tokens. Estimated input / output / overall: $2.64 (M) / $0.792 (S) / $3.432 (L). Standard pay-as-you-go USD per million uncached input and output tokens. Plan credits may apply. Off-peak rates are half the displayed price; check Ollama’s UTC schedule. [Pricing, 2026-12-14](https://ollama.com/pricing)

## Hardware and local inference

- **Run locally:** [`deepseek-ai/DeepSeek-V4-Pro-0813`](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) · [Runtime instructions](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4-Pro). vLLM or SGLang
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang). [Local setup index](../local-runtimes.md#model-deepseek-v4-pro-0813)
- **Hardware:** artifact 892.74 GB (Mixed-precision released checkpoint including quantized experts). 66 model shards total 892.74 GB. DeepSeek provides a four-GB300 single-node example, and vLLM documents alternative multi-accelerator configurations. Cache and runtime allocations add to the model shards. [Hardware source](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813)

## Security and licensing

[MIT](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813). Commercial use permitted under the MIT license. Retain the copyright and license notice.

Review the hosted provider’s data terms before entering restricted material. Run tools with scoped identities and require approval for externally visible writes.

A model with high benchmark scores can still produce unsupported source references. Hosted prices depend on time and cache status.

## Alternatives

- Higher overall score · [Claude Fable 5.2](anthropic-claude-fable-5-2.md) · $24 (XXL) · Anthropic. Reconcile conflicting engineering evidence across a long investigation.
- Lower reference cost · [gpt-oss-20b](openai-gpt-oss-20b.md) · $0.2 (S) · Oracle. A compact sparse reasoning model with configurable reasoning effort and native low-precision expert weights.
- Local option · [K2 Horizon 375B A23B](institute-of-foundation-models-k2-horizon-375b-a23b.md) · Local compute unpriced. Compare long-context reasoning across the Horizon family.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813)
- [huggingface.co/72e1d3230f6c080a530b0a1d46f8eb4602340597](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813/tree/72e1d3230f6c080a530b0a1d46f8eb4602340597)
- [recipes.vllm.ai/DeepSeek-V4-Pro](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4-Pro)
- [api-docs.deepseek.com/pricing](https://api-docs.deepseek.com/quick_start/pricing/)
- [api-docs.deepseek.com/documentation](https://api-docs.deepseek.com/)
- [huggingface.co/config.json](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813/raw/main/config.json)
