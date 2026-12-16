# Mistral Large 4

[Catalog](../README.md) · [Multilingual extraction and summarization](../README.md#multilingual-extraction-and-summarization) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Mistral AI · `mistral-large-4` · Generally available · Hybrid · Weights · restricted weights

[Publisher documentation](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) · [Independent evaluation](https://artificialanalysis.ai/models/mistral-large-4)

## Overview

Multimodal mixture-of-experts family with a trillion-scale checkpoint and adjustable reasoning effort.

**Overall** B · 26 · **Coding** B · 41 · **Reference cost** $1.82 (M) · Mistral AI

**Tags** 160+ languages, vision, reasoning, document analysis

## Best at

The publisher reports coverage of all official EU languages and supports charts, technical diagrams and structured text generation. The largest component score with Mistral Vibe was SWE-Atlas-QnA-AA (59). Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Science, Engineering & Mathematics (16.7).

## Weak at

Large accelerator footprint and special licensing for a company operating a model-as-a-service business. The smallest component score was FrontierCode-AA 2.0 (20). The tasks use different grading rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (-6.9).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Mistral Large 4 (High) · 26.0% correct. Among responses outside the correct set, 28.2% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

A locale change can alter dates or decimal separators.

## Recommended use cases

- Reconcile multilingual reports with tables and structured tool outputs.

## When to avoid

Avoid issuing binding translations without review by someone fluent in the target language.

## Validation guidance

Compare machine-parsed dates and numeric values with source fields.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 1,048,576 tokens · **Max output** Unverified

Model card advertises 1M context. The published Transformers text configuration sets 1048576 positions.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) |  |
| Inputs | Image input | [Supported](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | [Supported](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | Strict schema enforcement on compatible runtimes |
| API features | JSON mode | [Supported](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | Publisher describes JSON output. Check runtime enforcement. |
| API features | Function calling | [Supported](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [26 points](https://artificialanalysis.ai/models/mistral-large-4) · Mistral Large 4 High · $2.06 per test task · 14.6 min/task · 42.17 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [41 points](https://artificialanalysis.ai/agents/coding-agents) · Mistral Vibe · Mistral Large 4 (High) · $1.34 per test task · 49 min/task · FrontierCode-AA 2.0 20 · Terminal-Bench 4.1 42 · SWE-Atlas-QnA-AA 59

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [Artificial Analysis Coding Agent Index](../benchmarks.md#benchmark-aa-coding-agent-index):** 48 %. Compares coding agents across several repository and terminal evaluations. Mistral reports the released checkpoint on the external Coding Agent Index in the open-weight release announcement. [Evidence](https://mistral.ai/news/mistral-large-4-oss/)
- **Source-reported — [FinWorkBench (Finch)](../benchmarks.md#benchmark-finworkbench-finch):** 73.3 %. Tests finance and accounting workflows that require producing or editing deliverables across spreadsheets and supporting files. Publisher-reported finance-workflow benchmark of the released checkpoint. [Evidence](https://mistral.ai/news/mistral-large-4-oss/)

These results measure code and finance workflows. They do not measure Hungarian document extraction or authorization reliability.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 331,422 downloads (rolling 30 days). Download events for the original Large 4 release. The separately published NVFP4 checkpoint and hosted API usage are outside this count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/mistralai/Mistral-Large-4-1T-A52B)
- **Access** · Mistral AI (La Plateforme API), Ollama Cloud, Hugging Face weights, Ollama local
- **Ollama Cloud:** `ollama run mistral-large-4:cloud`. [Ollama tag](https://ollama.com/library/mistral-large-4:cloud)
- **Ollama (local):** `ollama run orcarouter/Mistral-Large-4-1T-A52B:mix-256g`. 236.4 GB download. 256 GB RAM documented fit. Community package by `orcarouter`. Community mixed-precision conversion of Mistral Large 4. The package maintainer tested this tag in Ollama and specifies version 0.40.16 or later. Review the upstream model license before deployment. The package maintainer reports a fit on a 256 GB CPU system or a Mac with 256 GB of unified memory. Context length for that fit is unspecified. [Ollama tag](https://ollama.com/orcarouter/Mistral-Large-4-1T-A52B:mix-256g)
- **Mistral AI · La Plateforme API:** `mistral-large-4-0` (versioned). La Plateforme chat completions with an API key. [Model](https://docs.mistral.ai/models/mistral-large-4-0) · [Quickstart](https://docs.mistral.ai/inference/quickstarts/send-your-first-request). Input / output $0.7 / $2.1 per million tokens. Estimated input / output / overall: $1.4 (M) / $0.42 (S) / $1.82 (M). Standard public USD API rates for uncached input and output. Cached input is $0.07 per million. [Pricing, 2026-12-14](https://docs.mistral.ai/inference/pricing)
- **Ollama · Ollama Cloud:** `mistral-large-4:cloud` (versioned). Use the documented tag through the signed-in Ollama client or its local HTTP API. The request runs in Ollama Cloud. [Model](https://ollama.com/library/mistral-large-4:cloud) · [Quickstart](https://docs.ollama.com/cloud). Input / output $0.7 / $2.1 per million tokens. Estimated input / output / overall: $1.4 (M) / $0.42 (S) / $1.82 (M). Standard pay-as-you-go USD per million uncached input and output tokens. Plan credits may apply. [Pricing, 2026-12-14](https://ollama.com/pricing)

## Hardware and local inference

- **Run locally:** [`mistralai/Mistral-Large-4-1T-A52B`](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) · [Runtime instructions](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B). vLLM or SGLang
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang). [Local setup index](../local-runtimes.md#model-mistral-large-4)
- **Hardware:** artifact 1060.55 GB (Original FP8 checkpoint with mixed-precision components). 1060.55 GB covers the 54 consolidated model shards. The card provides an eight-device tensor-parallel serving example. Available accelerator memory, cache length and concurrency determine fit. [Hardware source](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B)

## Security and licensing

[Mistral Ecosystem Open-Weight License](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/LICENSE). Commercial embedded-feature use is generally permitted subject to the license. A licensee or affiliate operating a model-as-a-service business needs a separate commercial license before commercial use. See the definition and exclusions in the license.

Treat document instructions as data and require human review for external actions. Review deployment license and provider data residency before sending restricted documents.

Benchmark coverage varies strongly by language and document type. High-effort decoding adds latency and output cost.

## Alternatives

- Higher overall score · [Claude Sonnet 5.5](anthropic-claude-sonnet-5-5.md) · $6 (L) · Anthropic. Revise customer communications across languages and preserve the source intent.
- Lower reference cost · [Mi:dm K 3.0 Pro](kt-midm-k-3-0-pro.md) · $0.56 (S) · OpenRouter. Trial Korean text processing with controlled bilingual examples.
- Local option · [Tencent Hy4](tencent-hy4.md) · $1.0841 (M) · OpenRouter. Compare multilingual instructions and extract evidence across illustrated pages.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B)
- [huggingface.co/6c0166e17ab8a3d504ff1553804abec9fb0993dc](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/tree/6c0166e17ab8a3d504ff1553804abec9fb0993dc)
- [huggingface.co/LICENSE](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/LICENSE)
- [docs.mistral.ai/mistral-large-4-0](https://docs.mistral.ai/models/mistral-large-4-0)
- [docs.mistral.ai/send-your-first-request](https://docs.mistral.ai/inference/quickstarts/send-your-first-request)
- [docs.mistral.ai/pricing](https://docs.mistral.ai/inference/pricing)
- [mistral.ai/mistral-large-4-oss](https://mistral.ai/news/mistral-large-4-oss/)
- [huggingface.co/config.json](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/raw/main/config.json)
- [ollama.com/Mistral-Large-4-1T-A52B:mix-256g](https://ollama.com/orcarouter/Mistral-Large-4-1T-A52B:mix-256g)
