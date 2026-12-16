# Granite 4.0 H Tiny

[Catalog](../README.md) · [Low-cost, high-volume work](../README.md#low-cost-high-volume-work) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

IBM · `granite-4-0-h-tiny` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/ibm-granite/granite-4.0-h-tiny)

## Overview

7B instruction model combining attention, state-space layers and sparse experts, with about 1B active parameters.

**Overall** Unrated · **Coding** Unrated · **Reference cost** Unpublished

**Tags** compact, hybrid architecture, extraction, tool calling, tool use

## Best at

A compact baseline for text classification, extraction and retrieval-backed answers on private infrastructure.

## Weak at

The IBM card lists 12 supported languages. Validate Hungarian and any domain-specific terms on synthetic inputs.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A short classification can hide a rare intent under a common category.

## Recommended use cases

- A compact baseline for text classification, extraction and retrieval-backed answers on private infrastructure.

## When to avoid

Avoid automatic routing without a rejection path for incomplete and ambiguous records.

## Validation guidance

Track a confusion matrix and inspect rare-category errors.

## Capabilities

**Inputs → outputs** text → text

**Context** 131,072 tokens · **Max output** Unverified

The 128K window is 131072 positions in the released configuration. Local memory depends on sequence length and runtime.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | Undocumented |  |
| Tasks | Mathematics | [Supported](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | Undocumented |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · Unrated. No comparable result in this edition.
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [MMLU-Pro](../benchmarks.md#benchmark-mmlu-pro):** 44.94 %. Tests academic knowledge and reasoning across 14 subjects using multiple-choice questions. IBM instruction-model evaluation table, H Tiny MoE column, five-shot chain-of-thought. [Evidence](https://huggingface.co/ibm-granite/granite-4.0-h-tiny)
- **Source-reported — [BFCL v3](../benchmarks.md#benchmark-bfcl-v3):** 57.65 %. Tests whether a model chooses suitable functions and arguments and can carry out multi-turn tool calls. IBM instruction-model table, H Tiny MoE column, Berkeley Function Calling Leaderboard v3. [Evidence](https://huggingface.co/ibm-granite/granite-4.0-h-tiny)

Scores apply to the instruction-tuned 7B checkpoint. Its separately named base weights have different performance.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 50,370 downloads (rolling 30 days). Download events for IBM’s H Tiny instruction checkpoint. H Tiny Base downloads and watsonx deployment traffic are outside this count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/ibm-granite/granite-4.0-h-tiny)
- **Access** · IBM watsonx.ai, Hugging Face weights, Ollama local
- **Ollama (local):** `ollama run granite4:tiny-h`. 4.2 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/granite4:tiny-h)
- **IBM · IBM watsonx.ai:** `ibm/granite-4-h-tiny-curated` (versioned). IBM lists the curated model for dedicated, single-tenant deploy-on-demand. Use the model ID when provisioning and the resulting deployment endpoint when invoking. [Model](https://www.ibm.com/docs/en/watsonx/saas?topic=models-get-model-information-code) · [Quickstart](https://www.ibm.com/docs/en/watsonx/saas?topic=applications-deploying-foundation-model-demand). Input / output unknown / unknown per million tokens. Estimated input / output / overall: unknown / unknown / unknown. IBM meters an active dedicated deployment by the hour, including idle time. There is no fixed input/output rate per million tokens. [Pricing, 2026-12-14](https://www.ibm.com/docs/en/watsonx/saas?topic=applications-deploying-foundation-model-demand)

## Hardware and local inference

- **Run locally:** [`ibm-granite/granite-4.0-h-tiny`](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) · [Runtime instructions](https://huggingface.co/ibm-granite/granite-4.0-h-tiny). Transformers with Granite hybrid model support
- **Local options:** [Transformers](../local-runtimes.md#hugging-face-transformers). [Local setup index](../local-runtimes.md#model-granite-4-0-h-tiny)
- **Hardware:** artifact 13.88 GB, VRAM 18 GB (BF16, 4,096 tokens). Three BF16 model shards total 13.88 GB. A single-stream 4K planning budget rounds 1.25 × shard bytes up to 18 GB to allow for runtime, caches and temporary activations. Confirm on target hardware. [Hardware source](https://huggingface.co/ibm-granite/granite-4.0-h-tiny)

## Security and licensing

[Apache-2.0](https://huggingface.co/ibm-granite/granite-4.0-h-tiny). Commercial use permitted under Apache 2.0. Preserve applicable license and notice obligations when distributing.

Require application-side schema validation and allowlisted actions. Place local serving and retrieval behind the data owner’s access controls.

Sparse activation reduces compute but does not reduce required storage to 1B parameters. Tool and extraction errors can be consequential despite valid output syntax.

## Alternatives

- Rated alternative · [Muse Ember 1.1](meta-muse-ember-1-1.md) · $0.21 (S) · OpenRouter. Route small subtasks and organize images in a larger workflow.
- Local option · [DeepSeek V4.1 Flash 1214](deepseek-v4-1-flash-1214.md) · $0.84 (S) · OpenRouter. Repeat tool-assisted coding and reasoning jobs on the December checkpoint.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/ibm-granite/granite-4.0-h-tiny)
- [huggingface.co/791e0d3d28c86e106c9b6e0b4cecdee0375b6124](https://huggingface.co/ibm-granite/granite-4.0-h-tiny/tree/791e0d3d28c86e106c9b6e0b4cecdee0375b6124)
- [www.ibm.com/saas](https://www.ibm.com/docs/en/watsonx/saas?topic=models-get-model-information-code)
- [www.ibm.com/saas](https://www.ibm.com/docs/en/watsonx/saas?topic=applications-deploying-foundation-model-demand)
- [huggingface.co/config.json](https://huggingface.co/ibm-granite/granite-4.0-h-tiny/raw/main/config.json)
- [www.ibm.com/saas](https://www.ibm.com/docs/en/watsonx/saas?topic=services-regional-availability-features)
