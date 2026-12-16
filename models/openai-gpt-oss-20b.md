# gpt-oss-20b

[Catalog](../README.md) · [Reasoning and research](../README.md#reasoning-and-research) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

OpenAI · `openai-gpt-oss-20b` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/openai/gpt-oss-20b)

## Overview

A compact sparse reasoning model with configurable reasoning effort and native low-precision expert weights.

**Overall** Unrated · **Coding** Unrated · **Reference cost** $0.2 (S) · Oracle

**Tags** reasoning, coding, self-hosted, consumer-gpu

## Best at

Candidate for locally checking structured technical answers and code explanations.

## Weak at

Reasoning tokens consume the generation budget. Native Harmony formatting and compatible quantization kernels matter.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A compact answer can skip a branch in a multi-step decision.

## Recommended use cases

- Candidate for locally checking structured technical answers and code explanations.

## When to avoid

Avoid unsourced conclusions when the reasoning cannot be reproduced independently.

## Validation guidance

Compare with an exhaustive decision table on small inputs.

## Capabilities

**Inputs → outputs** text → text

**Context** 131,072 tokens · **Max output** Unverified

Upstream configuration permits 131,072 tokens shared by prompt and generation. Hosted route caps can differ.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/openai/gpt-oss-20b) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/openai/gpt-oss-20b) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/openai/gpt-oss-20b) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://openai.com/index/introducing-gpt-oss/) |  |
| Tasks | Coding | [Supported](https://openai.com/index/introducing-gpt-oss/) |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/openai/gpt-oss-20b) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/openai/gpt-oss-20b) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | [Supported](https://openai.com/index/introducing-gpt-oss/) | Downloaded weights |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/openai/gpt-oss-20b) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/openai/gpt-oss-20b) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · Unrated. No comparable result in this edition.
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [AIME 2025 accuracy](../benchmarks.md#benchmark-aime-2025):** 91.7 %. Tests multi-step mathematical problem solving using the 2025 American Invitational Mathematics Examination. OpenAI model card Table 3. High reasoning effort, no tools; publisher benchmark, no local reproduction. [Evidence](https://arxiv.org/html/2508.10925v1)
- **Source-reported — Hosted output token speed:** 1000 tokens/s. Groq production model listing, advertised serving speed on its infrastructure; batch size and prompt length are unspecified. [Evidence](https://console.groq.com/docs/models)

Hosted speed and the local 16 GB loading recipe describe different systems. Measure local decoding and time to first token.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 5,486,988 downloads (rolling 30 days). Signals interest in downloading the smaller reasoning checkpoint. Separate quantization repositories and hosted inference are outside the count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/openai/gpt-oss-20b)
- **Access** · Oracle (OCI Generative AI), GroqCloud API, Ollama Cloud, Hugging Face weights, Ollama local
- **Ollama (local):** `ollama run gpt-oss:20b`. 14 GB download. 16 GB memory guidance. Ollama describes systems with 16 GB of memory for the MXFP4 model. It gives no separate VRAM, context length, or concurrency requirement. [Ollama tag](https://ollama.com/library/gpt-oss:20b)
- **Ollama Cloud:** `ollama run gpt-oss:20b-cloud`. [Ollama tag](https://ollama.com/library/gpt-oss:20b-cloud)
- **Oracle · OCI Generative AI:** `openai.gpt-oss-20b` (versioned). OCI-hosted on-demand access in supported regions. Region, access mode, service limits and IAM apply; OCI documents a 128,000-token endpoint limit. [Model](https://docs.oracle.com/en-us/iaas/Content/generative-ai/openai-gpt-oss-20b.htm) · [Quickstart](https://docs.oracle.com/en-us/iaas/Content/generative-ai/chat-completions-api.htm). Input / output $0.07 / $0.3 per million tokens. Estimated input / output / overall: $0.14 (S) / $0.06 (S) / $0.2 (S). US public pay-as-you-go token SKU, input and output priced separately. Dedicated clusters use hourly pricing. Validate regional terms before budgeting. [Pricing, 2026-12-14](https://www.oracle.com/pl/a/ocom/docs/corporate/pricing/oracle-paas-and-iaas-global-price-list.pdf#page=12)
- **Groq · GroqCloud API:** `openai/gpt-oss-20b` (versioned). Listed for production on GroqCloud. Developer-plan limits and organization access apply. [Model](https://console.groq.com/docs/models) · [Quickstart](https://console.groq.com/docs/quickstart). Input / output $0.17 / $0.36 per million tokens. Estimated input / output / overall: $0.34 (S) / $0.072 (S) / $0.412 (S). Standard uncached text input and generated output in USD per million tokens. Cached input has a separate rate. [Pricing, 2026-12-14](https://console.groq.com/docs/models)
- **Ollama · Ollama Cloud:** `gpt-oss:20b-cloud` (versioned). Use the documented tag through the signed-in Ollama client or its local HTTP API. The request runs in Ollama Cloud. [Model](https://ollama.com/library/gpt-oss:20b-cloud) · [Quickstart](https://docs.ollama.com/cloud). Input / output $0.07 / $0.3 per million tokens. Estimated input / output / overall: $0.14 (S) / $0.06 (S) / $0.2 (S). Standard pay-as-you-go USD per million uncached input and output tokens. Plan credits may apply. [Pricing, 2026-12-14](https://ollama.com/pricing)

## Hardware and local inference

- **Run locally:** [`openai/gpt-oss-20b`](https://huggingface.co/openai/gpt-oss-20b) · [Runtime instructions](https://developers.openai.com/cookbook/articles/gpt-oss/run-transformers). Transformers with MXFP4-compatible kernels; Harmony chat template
- **Local options:** [Transformers](../local-runtimes.md#hugging-face-transformers), [LM Studio](https://lmstudio.ai/models/openai/gpt-oss-20b). [Local setup index](../local-runtimes.md#model-openai-gpt-oss-20b)
- **Hardware:** artifact 13.761 GB, VRAM 16 GB (MXFP4 expert weights, remaining tensors at higher precision). OpenAI's Transformers recipe gives approximately 16 GB VRAM with supported MXFP4 GPU kernels. A 16 GB card is tight; device generation, OS overhead and KV cache change what runs. Download is the 3 publisher safetensors shards in decimal GB. [Hardware source](https://developers.openai.com/cookbook/articles/gpt-oss/run-transformers)

## Security and licensing

[Apache-2.0](https://huggingface.co/openai/gpt-oss-20b). Commercial use is permitted subject to the Apache 2.0 license, including applicable redistribution and notice requirements.

Keep the analysis channel out of user responses and sensitive traces. Validate structured tool arguments and require approval before consequential actions.

A plausible step-by-step explanation can conceal factual or code errors. Long answers at high reasoning effort increase latency and token cost.

## Alternatives

- Rated alternative · [Claude Fable 5.2](anthropic-claude-fable-5-2.md) · $24 (XXL) · Anthropic. Reconcile conflicting engineering evidence across a long investigation.
- Local option · [DeepSeek V4 Pro (0813)](deepseek-v4-pro-0813.md) · $3.432 (L) · DeepSeek. Reason about long text specifications and code-heavy decisions.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/openai/gpt-oss-20b)
- [arxiv.org/2508.10925v1](https://arxiv.org/html/2508.10925v1)
- [developers.openai.com/run-transformers](https://developers.openai.com/cookbook/articles/gpt-oss/run-transformers)
- [huggingface.co/main](https://huggingface.co/openai/gpt-oss-20b/tree/main)
- [www.oracle.com/oracle-paas-and-iaas-global-price-list.pdf](https://www.oracle.com/pl/a/ocom/docs/corporate/pricing/oracle-paas-and-iaas-global-price-list.pdf#page=12)
- [console.groq.com/models](https://console.groq.com/docs/models)
- [docs.oracle.com/openai-gpt-oss-20b.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/openai-gpt-oss-20b.htm)
- [docs.oracle.com/chat-completions-api.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/chat-completions-api.htm)
- [console.groq.com/quickstart](https://console.groq.com/docs/quickstart)
