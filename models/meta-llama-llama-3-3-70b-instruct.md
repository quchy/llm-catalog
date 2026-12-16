# Llama 3.3 70B Instruct

[Catalog](../README.md) · [Multilingual extraction and summarization](../README.md#multilingual-extraction-and-summarization) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Meta · `meta-llama-llama-3-3-70b-instruct` · Generally available · Hybrid · Weights · restricted weights

[Publisher documentation](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct)

## Overview

A large text-only multilingual instruction model for synthesis and code or reasoning assistance.

**Overall** Unrated · **Coding** Unrated · **Reference cost** Unpublished

**Tags** multilingual, reasoning, coding

## Best at

Use as a higher-capacity text baseline in one of the model's eight supported languages.

## Weak at

Hungarian is outside the eight languages listed by Meta. Evaluate and review the release's language-use guidance before deploying it for Hungarian.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

Language-specific phrasing may change the meaning of an extracted condition.

## Recommended use cases

- Use as a higher-capacity text baseline in one of the model's eight supported languages.

## When to avoid

Avoid issuing binding translations without review by someone fluent in the target language.

## Validation guidance

Back-translate obligations and compare with a bilingual reference.

## Capabilities

**Inputs → outputs** text → text

**Context** 131,072 tokens · **Max output** Unverified

Publisher lists 128K context for the original checkpoint. The local memory figures, when supplied, were not measured at that maximum.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · Unrated. No comparable result in this edition.
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [MGSM](../benchmarks.md#benchmark-mgsm):** 91.1 %. Tests multilingual mathematical reasoning on the same grade-school word problems translated into ten languages. Meta instruction-tuned table, zero-shot, exact match across its multilingual grade-school math benchmark. [Evidence](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct)
- **Source-reported — [HumanEval](../benchmarks.md#benchmark-humaneval):** 88.4 %. Tests whether a model can implement a short Python function from its signature and docstring. Meta instruction-tuned table, zero-shot pass@1, release evaluation. [Evidence](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct)
- **Source-reported — Hosted output token speed:** 280 tokens/s. Groq Enterprise production listing for llama-3.3-70b-versatile. Prompt length and batch size are unspecified; this is not local performance. [Evidence](https://console.groq.com/docs/models)

The publisher benchmark covers selected languages. Groq's advertised token speed applies to the hosted service and cannot size local accelerators.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 365,782 downloads (rolling 30 days). Tracks downloads of Meta's 70B instruct checkpoint. Hosted users can share one deployment, so request volume cannot be inferred. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/meta-llama/Llama-3.3-70B-Instruct)
- **Access** · GroqCloud API, Hugging Face weights, Ollama local
- **Ollama (local):** `ollama run llama3.3:70b-instruct-q4_K_M`. 43 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/llama3.3:70b-instruct-q4_K_M)
- **Groq · GroqCloud API:** `llama-3.3-70b-versatile` (alias). Groq lists the production route for Enterprise customers. Pricing requires a sales quote. [Model](https://console.groq.com/docs/models) · [Quickstart](https://console.groq.com/docs/quickstart). Input / output unknown / unknown per million tokens. Estimated input / output / overall: unknown / unknown / unknown. Enterprise pricing is quoted individually. Public list rates are unavailable for this route. [Pricing, 2026-12-14](https://console.groq.com/docs/models)

## Hardware and local inference

- **Run locally:** [`meta-llama/Llama-3.3-70B-Instruct`](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) · [Runtime instructions](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct). Transformers with sufficient GPU capacity or a validated quantized deployment
- **Local options:** [Transformers](../local-runtimes.md#hugging-face-transformers), [LM Studio](https://lmstudio.ai/models/meta/llama-3.3-70b). [Local setup index](../local-runtimes.md#model-meta-llama-llama-3-3-70b-instruct)
- **Hardware:** artifact 141.107 GB (BF16). 30 publisher safetensors shards total 141.107 GB on disk. No peak VRAM figure on a named device at a stated workload was verified. Plan runtime overhead, KV cache, and parallelism separately. [Hardware source](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct/tree/main)

## Security and licensing

[Llama 3.3 Community License](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct/blob/main/LICENSE). Commercial use is conditional on the release-specific community license, attribution and acceptable-use policy. The 700-million-MAU clause may require a separate Meta license.

Review use and redistribution against the release-specific acceptable-use policy. Keep private source text out of telemetry and check language-specific safety behavior before release.

Hungarian accuracy and instruction-following are unverified for this release. Large prompt budgets can amplify errors from untrusted retrieved content.

## Alternatives

- Rated alternative · [Claude Sonnet 5.5](anthropic-claude-sonnet-5-5.md) · $6 (L) · Anthropic. Revise customer communications across languages and preserve the source intent.
- Local option · [Tencent Hy4](tencent-hy4.md) · $1.0841 (M) · OpenRouter. Compare multilingual instructions and extract evidence across illustrated pages.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct)
- [console.groq.com/models](https://console.groq.com/docs/models)
- [huggingface.co/LICENSE](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct/blob/main/LICENSE)
- [huggingface.co/main](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct/tree/main)
- [console.groq.com/quickstart](https://console.groq.com/docs/quickstart)
