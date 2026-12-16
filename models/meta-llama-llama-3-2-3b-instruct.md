# Llama 3.2 3B Instruct

[Catalog](../README.md) · [Multilingual extraction and summarization](../README.md#multilingual-extraction-and-summarization) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Meta · `meta-llama-llama-3-2-3b-instruct` · Generally available · Local · Weights · restricted weights

[Publisher documentation](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)

## Overview

A compact text-only multilingual checkpoint with documented CPU measurements for local or mobile use.

**Overall** Unrated · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** multilingual, edge, volume

## Best at

Compare a CPU baseline for concise rewriting, summarization and instructions in supported languages.

## Weak at

Hungarian is outside the eight languages listed by Meta. Evaluate and review the release's language-use guidance before deploying it for Hungarian.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A plan expressed in Hungarian may be mistaken for completed activity.

## Recommended use cases

- Compare a CPU baseline for concise rewriting, summarization and instructions in supported languages.

## When to avoid

Avoid issuing binding translations without review by someone fluent in the target language.

## Validation guidance

Include negated and future-tense cases with expected empty fields.

## Capabilities

**Inputs → outputs** text → text

**Context** 131,072 tokens · **Max output** Unverified

Publisher lists 128K context for the original checkpoint. The local memory figures, when supplied, were not measured at that maximum.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | Undocumented |  |
| Tasks | Multilingual | [Supported](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | Undocumented |  |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · Unrated. No comparable result in this edition.
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [IFEval](../benchmarks.md#benchmark-ifeval):** 77.4 %. Tests whether a response follows checkable instructions such as including a required term or meeting a length constraint. Official Llama 3.2 3B BF16 instruction-tuned column, zero-shot averaged prompt/instruction loose/strict accuracy. [Evidence](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- **Source-reported — Decode throughput:** 7.6 tokens/s. Meta measured the 3B BF16 baseline on a OnePlus 12 ARM CPU, ExecuTorch and adb binary; mobile-device result, not a laptop benchmark. [Evidence](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- **Source-reported — Time to first token:** 3 s. Same OnePlus 12 BF16 ExecuTorch experiment, prompt length 64. [Evidence](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)

The Android reference is a measured CPU baseline. Quantized mobile checkpoints publish different results and context limits.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 576,314 downloads (rolling 30 days). Tracks downloads of Meta's gated 3B instruct checkpoint. Separate edge distributions and transfers through other registries are outside the count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/meta-llama/Llama-3.2-3B-Instruct)
- **Access** · Hugging Face weights, Ollama local
- **Ollama (local):** `ollama run llama3.2:3b-instruct-q4_K_M`. 2 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/llama3.2:3b-instruct-q4_K_M)
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`meta-llama/Llama-3.2-3B-Instruct`](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) · [Runtime instructions](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct). Transformers; Meta's CPU reference measurement uses ExecuTorch
- **Local options:** [Transformers](../local-runtimes.md#hugging-face-transformers), [LM Studio](https://lmstudio.ai/meta/llama-3.2-3b). [Local setup index](../local-runtimes.md#model-meta-llama-llama-3-2-3b-instruct)
- **Hardware:** artifact 6.426 GB, RAM 7.419 GB (BF16). Meta measured 7,419 MB resident memory on an Android OnePlus 12 ARM CPU using ExecuTorch (7.419 decimal GB), with a 6,129 MB exported PTE. The separate 6.426 GB download sums the two original Hugging Face BF16 safetensors shards. No GPU requirement was inferred. [Hardware source](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)

## Security and licensing

[Llama 3.2 Community License](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct). Commercial use is conditional on the release-specific community license, attribution and acceptable-use policy. The 700-million-MAU clause may require a separate Meta license.

Review use and redistribution against the release-specific acceptable-use policy. Keep private source text out of telemetry and check language-specific safety behavior before release.

Hungarian accuracy and instruction-following are unverified for this release. Large prompt budgets can amplify errors from untrusted retrieved content.

## Alternatives

- Rated alternative · [Claude Sonnet 5.5](anthropic-claude-sonnet-5-5.md) · $6 (L) · Anthropic. Revise customer communications across languages and preserve the source intent.
- Local option · [Tencent Hy4](tencent-hy4.md) · $1.0841 (M) · OpenRouter. Compare multilingual instructions and extract evidence across illustrated pages.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- [huggingface.co/main](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/tree/main)
