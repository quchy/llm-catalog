# Devstral Small 2 (24B Instruct 2512)

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Mistral AI · `devstral-small-2` · Generally available · Local · Weights · open weights

[Publisher documentation](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512)

## Overview

Specialized 24B model for working across an existing codebase.

**Overall** Unrated · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** repository editing, tool calling, open weights, vision, coding, tool use

## Best at

Useful for scoped fixes that require reading several files and producing a patch.

## Weak at

Its original Mistral-hosted API retired on March 31, 2026. A Q Solutions deployment needs its own tested serving route. Ollama retired its cloud route in July 2026.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A repository patch can fix the reported test and break a neighboring module.

## Recommended use cases

- Useful for scoped fixes that require reading several files and producing a patch.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Run tests in both the edited module and its consumers.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 262,144 tokens · **Max output** Unverified

The card calls this 256K and sets vLLM max-model-len to 262144. Shorter local contexts need less cache.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) |  |
| Inputs | Image input | [Supported](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | Undocumented |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · Unrated. No comparable result in this edition.
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [SWE-bench Verified](../benchmarks.md#benchmark-swe-bench-verified):** 68 %. Tests an agent’s ability to resolve real issues in Python repositories on a 500-task, human-reviewed subset. Mistral release comparison, 24B Small 2, benchmark issue resolution. [Evidence](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512)
- **Source-reported — [SWE-bench Multilingual](../benchmarks.md#benchmark-swe-bench-multilingual):** 55.7 %. Tests issue resolution across nine programming languages in 42 repositories. Same release and publisher evaluation, multilingual issue set. [Evidence](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512)

Scaffold, tools and test setup affect issue-resolution scores. Interactive decoding speed was not measured here.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 17,313 downloads (rolling 30 days). Hub download events for the Small 2 24B Instruct release. The larger Devstral model and separately published quantizations have their own counters. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/mistralai/Devstral-Small-2-24B-Instruct-2512)
- **Access** · Hugging Face weights, Ollama local
- **Ollama (local):** `ollama run devstral-small-2:24b-instruct-2512-q4_K_M`. 15 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/devstral-small-2:24b-instruct-2512-q4_K_M)
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`mistralai/Devstral-Small-2-24B-Instruct-2512`](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) · [Runtime instructions](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512). vLLM or a compatible quantized desktop runtime
- **Local options:** [vLLM](../local-runtimes.md#vllm), [LM Studio](https://www.lmstudio.ai/models/mistralai/devstral-small-2-2512). [Local setup index](../local-runtimes.md#model-devstral-small-2)
- **Hardware:** artifact 25.79 GB, RAM 32 GB (Publisher FP8 checkpoint. The desktop examples do not identify their precision.). 25.79 GB covers six model shards. Mistral gives a 32 GB unified-memory Mac or one RTX 4090 as examples. RAM applies to the Mac option. Context and concurrency for either example are unspecified. [Hardware source](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512)

## Security and licensing

[Apache-2.0](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512). Commercial use permitted under Apache 2.0. Preserve applicable license and notice obligations when distributing.

Run generated patches in an isolated checkout with synthetic fixtures. Restrict tool permissions and review file changes before staging.

An apparently correct patch can break neighboring code. Shrinking the local context can exclude related files.

## Alternatives

- Rated alternative · [GPT-6.2 Sol](openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Local option · [Kimi K3.1 Pro](kimi-k3-1-pro.md) · $2.04 (M) · OpenRouter. Trace a defect through a large repository and propose a coordinated patch.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512)
- [huggingface.co/d9ff3a2e073c5593f4d4fef4513eb067e862839f](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512/tree/d9ff3a2e073c5593f4d4fef4513eb067e862839f)
- [docs.mistral.ai/devstral-small-2-25-12](https://docs.mistral.ai/models/devstral-small-2-25-12)
- [docs.mistral.ai/models](https://docs.mistral.ai/models)
- [docs.ollama.com/model-lifecycle](https://docs.ollama.com/cloud/model-lifecycle)
