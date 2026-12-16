# gpt-oss-120b

[Catalog](../README.md) · [Reasoning and research](../README.md#reasoning-and-research) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

OpenAI · `openai-gpt-oss-120b` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/openai/gpt-oss-120b) · [Independent evaluation](https://artificialanalysis.ai/models/gpt-oss-120b)

## Overview

A sparse text model for multi-step reasoning, code analysis and structured tool suggestions.

**Overall** C · 4 · **Coding** Unrated · **Reference cost** $0.42 (S) · Oracle

**Tags** reasoning, coding, self-hosted

## Best at

Compare harder reasoning or code-review tasks when a dedicated accelerator is available.

## Weak at

Reasoning tokens consume the generation budget. Native Harmony formatting and compatible quantization kernels matter.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A detailed derivation may conceal a wrong premise.

## Recommended use cases

- Conduct local text reasoning and structured tool selection.

## When to avoid

Avoid unsourced conclusions when the reasoning cannot be reproduced independently.

## Validation guidance

Verify each premise against the source and recompute the final result.

## Capabilities

**Inputs → outputs** text → text

**Context** 131,072 tokens · **Max output** Unverified

Upstream configuration permits 131,072 tokens shared by prompt and generation. Hosted route caps can differ.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/openai/gpt-oss-120b) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/openai/gpt-oss-120b) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/openai/gpt-oss-120b) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://openai.com/index/introducing-gpt-oss/) |  |
| Tasks | Coding | [Supported](https://openai.com/index/introducing-gpt-oss/) |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/openai/gpt-oss-120b) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/openai/gpt-oss-120b) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | [Supported](https://openai.com/index/introducing-gpt-oss/) | Downloaded weights |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/openai/gpt-oss-120b) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/openai/gpt-oss-120b) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [4 points](https://artificialanalysis.ai/models/gpt-oss-120b) · gpt-oss-120b High · $0.35 per test task · 5.1 min/task · 8.63 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [AIME 2025 accuracy](../benchmarks.md#benchmark-aime-2025):** 92.5 %. Tests multi-step mathematical problem solving using the 2025 American Invitational Mathematics Examination. OpenAI model card Table 3. High reasoning effort, no tools; publisher benchmark, no local reproduction. [Evidence](https://arxiv.org/html/2508.10925v1)
- **Source-reported — Token-level inference speed:** 261.95 tokens/s. Oracle dedicated OAI_H100_X2 (two H100s), concurrency 1; synthetic variable-length generation with mean 480 input and 300 output tokens (standard deviations 240 and 150). [Evidence](https://docs.oracle.com/en-us/iaas/Content/generative-ai/benchmark-openai-gpt-oss-120b.htm)

The Oracle speed measures a dedicated cluster; it cannot predict on-demand or local performance.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 1,798,950 downloads (rolling 30 days). Measures downloads from the 120B checkpoint repository. Hosted reasoning traffic and downloads of mirrors are outside the count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/openai/gpt-oss-120b)
- **Access** · Oracle (OCI Generative AI), GroqCloud API, Ollama Cloud, Hugging Face weights, Ollama local
- **Ollama (local):** `ollama run gpt-oss:120b`. 65 GB download. 80 GB VRAM documented fit. Ollama documents MXFP4 fitting on one 80 GB GPU. The context length and concurrency for that fit are unspecified. [Ollama tag](https://ollama.com/library/gpt-oss:120b)
- **Ollama Cloud:** `ollama run gpt-oss:120b-cloud`. [Ollama tag](https://ollama.com/library/gpt-oss:120b-cloud)
- **Oracle · OCI Generative AI:** `openai.gpt-oss-120b` (versioned). OCI-hosted on-demand access in supported regions. Region, access mode, service limits and IAM apply; OCI documents a 128,000-token endpoint limit. [Model](https://docs.oracle.com/en-us/iaas/Content/generative-ai/openai-gpt-oss-120b.htm) · [Quickstart](https://docs.oracle.com/en-us/iaas/Content/generative-ai/chat-completions-api.htm). Input / output $0.15 / $0.6 per million tokens. Estimated input / output / overall: $0.3 (S) / $0.12 (S) / $0.42 (S). US public pay-as-you-go token SKU, input and output priced separately. Dedicated clusters use hourly pricing. Validate regional terms before budgeting. [Pricing, 2026-12-14](https://www.oracle.com/pl/a/ocom/docs/corporate/pricing/oracle-paas-and-iaas-global-price-list.pdf#page=12)
- **Groq · GroqCloud API:** `openai/gpt-oss-120b` (versioned). Listed for production on GroqCloud. Developer-plan limits and organization access apply. [Model](https://console.groq.com/docs/models) · [Quickstart](https://console.groq.com/docs/quickstart). Input / output $0.33 / $0.71 per million tokens. Estimated input / output / overall: $0.66 (S) / $0.142 (S) / $0.802 (S). Standard uncached text input and generated output in USD per million tokens. Cached input has a separate rate. [Pricing, 2026-12-14](https://console.groq.com/docs/models)
- **Ollama · Ollama Cloud:** `gpt-oss:120b-cloud` (versioned). Use the documented tag through the signed-in Ollama client or its local HTTP API. The request runs in Ollama Cloud. [Model](https://ollama.com/library/gpt-oss:120b-cloud) · [Quickstart](https://docs.ollama.com/cloud). Input / output $0.15 / $0.6 per million tokens. Estimated input / output / overall: $0.3 (S) / $0.12 (S) / $0.42 (S). Standard pay-as-you-go USD per million uncached input and output tokens. Plan credits may apply. [Pricing, 2026-12-14](https://ollama.com/pricing)

## Hardware and local inference

- **Run locally:** [`openai/gpt-oss-120b`](https://huggingface.co/openai/gpt-oss-120b) · [Runtime instructions](https://developers.openai.com/cookbook/articles/gpt-oss/run-transformers). Transformers with MXFP4-compatible kernels; Harmony chat template
- **Local options:** [Transformers](../local-runtimes.md#hugging-face-transformers), [LM Studio](https://lmstudio.ai/models/openai/gpt-oss-120b). [Local setup index](../local-runtimes.md#model-openai-gpt-oss-120b)
- **Hardware:** artifact 65.249 GB, VRAM 80 GB (MXFP4 expert weights, remaining tensors at higher precision). OpenAI cites single-80-GB-GPU operation. The Transformers guide also describes a 60 GB or larger compatible setup. Peak usage depends on KV cache and context. Download is the decimal sum of 15 publisher safetensors shards. [Hardware source](https://openai.com/index/introducing-gpt-oss/)

## Security and licensing

[Apache-2.0](https://huggingface.co/openai/gpt-oss-120b). Commercial use is permitted subject to the Apache 2.0 license, including applicable redistribution and notice requirements.

Keep the analysis channel out of user responses and sensitive traces. Validate structured tool arguments and require approval before consequential actions.

A plausible step-by-step explanation can conceal factual or code errors. Long answers at high reasoning effort increase latency and token cost.

## Alternatives

- Higher overall score · [Claude Fable 5.2](anthropic-claude-fable-5-2.md) · $24 (XXL) · Anthropic. Reconcile conflicting engineering evidence across a long investigation.
- Lower reference cost · [gpt-oss-20b](openai-gpt-oss-20b.md) · $0.2 (S) · Oracle. A compact sparse reasoning model with configurable reasoning effort and native low-precision expert weights.
- Local option · [DeepSeek V4 Pro (0813)](deepseek-v4-pro-0813.md) · $3.432 (L) · DeepSeek. Reason about long text specifications and code-heavy decisions.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/openai/gpt-oss-120b)
- [arxiv.org/2508.10925v1](https://arxiv.org/html/2508.10925v1)
- [developers.openai.com/run-transformers](https://developers.openai.com/cookbook/articles/gpt-oss/run-transformers)
- [huggingface.co/main](https://huggingface.co/openai/gpt-oss-120b/tree/main)
- [openai.com/introducing-gpt-oss](https://openai.com/index/introducing-gpt-oss/)
- [www.oracle.com/oracle-paas-and-iaas-global-price-list.pdf](https://www.oracle.com/pl/a/ocom/docs/corporate/pricing/oracle-paas-and-iaas-global-price-list.pdf#page=12)
- [console.groq.com/models](https://console.groq.com/docs/models)
- [docs.oracle.com/openai-gpt-oss-120b.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/openai-gpt-oss-120b.htm)
- [docs.oracle.com/benchmark-openai-gpt-oss-120b.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/benchmark-openai-gpt-oss-120b.htm)
- [docs.oracle.com/chat-completions-api.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/chat-completions-api.htm)
- [console.groq.com/quickstart](https://console.groq.com/docs/quickstart)
