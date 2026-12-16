# Mistral Small 4

[Catalog](../README.md) · [Reasoning and research](../README.md#reasoning-and-research) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Mistral AI · `mistral-small-4` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) · [Independent evaluation](https://artificialanalysis.ai/models/mistral-small-4)

## Overview

119B mixture-of-experts checkpoint that allows fast responses or extended reasoning per request.

**Overall** C · 4 · **Coding** Unrated · **Reference cost** $0.42 (S) · Mistral AI

**Tags** hybrid reasoning, vision, tool calling, mixture of experts, tool use

## Best at

Can share a deployment across structured visual extraction and tasks that benefit from deeper reasoning.

## Weak at

The full checkpoint exceeds ordinary workstation memory even though only a fraction of its experts run per token.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A fast answer can skip a necessary reasoning step.

## Recommended use cases

- Compare fast answers with extended deliberation in one deployment.

## When to avoid

Avoid unsourced conclusions when the reasoning cannot be reproduced independently.

## Validation guidance

Run difficult counterexamples at both settings and check intermediate values.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 262,144 tokens · **Max output** Unverified

Publisher advertises 256K. Its vLLM example explicitly sets max-model-len to 262144.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) |  |
| Inputs | Image input | [Supported](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | [Supported](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | [Supported](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | Publisher describes JSON output. Check runtime enforcement. |
| API features | Function calling | [Supported](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [4 points](https://artificialanalysis.ai/models/mistral-small-4) · Mistral Small 4 Reasoning · $0.04 per test task · 1.6 min/task · 11.43 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [AA Long Context Reasoning](../benchmarks.md#benchmark-aa-long-context-reasoning):** 0.72 score (0–1). Tests questions that require combining evidence from across long documents. Publisher reports the reasoning-enabled checkpoint and approximately 1,600 output characters in this comparison. [Evidence](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603)
- **Source-reported — Request throughput vs Mistral Small 3:** 3 times baseline. Publisher claim for its throughput-optimized serving setup, separate from the latency-optimized experiment. Absolute throughput, batch size and hardware for this comparison were not specified. [Evidence](https://mistral.ai/news/mistral-small-4/)

Run both reasoning settings on the same fixtures and track output length, time to first token and completed-task latency.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 45,989 downloads (rolling 30 days). Download events for Mistral’s Small 4 checkpoint. La Plateforme usage and third-party quantization repositories are outside this count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/mistralai/Mistral-Small-4-119B-2603)
- **Access** · Mistral AI (La Plateforme API), Hugging Face weights, Ollama local
- **Ollama (local):** `ollama run frob/mistral-small-4:119b`. 75 GB download. Minimum unverified. Community package by `frob`. Community Q4_K_M conversion of Mistral Small 4 119B 2603 through Unsloth GGUF. The package maintainer lists vision support as a work in progress. [Ollama tag](https://ollama.com/frob/mistral-small-4:119b)
- **Mistral AI · La Plateforme API:** `mistral-small-2603` (versioned). La Plateforme chat completions with an API key. [Model](https://docs.mistral.ai/models/model-cards/mistral-small-4-0-26-03) · [Quickstart](https://docs.mistral.ai/inference/quickstarts/send-your-first-request). Input / output $0.15 / $0.6 per million tokens. Estimated input / output / overall: $0.3 (S) / $0.12 (S) / $0.42 (S). Standard USD API prices per million uncached input and output tokens. Rates exclude optional tools. [Pricing, 2026-12-14](https://docs.mistral.ai/inference/pricing)

## Hardware and local inference

- **Run locally:** [`mistralai/Mistral-Small-4-119B-2603`](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) · [Runtime instructions](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603). vLLM or SGLang
- **Local options:** [vLLM](../local-runtimes.md#vllm), [SGLang](../local-runtimes.md#sglang), [LM Studio](https://lmstudio.ai/models/mistralai/mistral-small-4). [Local setup index](../local-runtimes.md#model-mistral-small-4)
- **Hardware:** artifact 120.92 GB (FP8 checkpoint). 120.92 GB covers three model shards. Mistral lists alternatives including four H100s or two H200s. Published minimums do not state a concurrency or per-device memory variant. [Hardware source](https://mistral.ai/news/mistral-small-4/)

## Security and licensing

[Apache-2.0](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603). Commercial use permitted under Apache 2.0. Preserve applicable license and notice obligations when distributing.

Keep tool calls behind application authorization. Validate fields against a schema before saving extracted records.

High reasoning effort may consume a larger output budget. Untrusted instructions can be embedded in screenshots and documents.

## Alternatives

- Higher overall score · [Claude Fable 5.2](anthropic-claude-fable-5-2.md) · $24 (XXL) · Anthropic. Reconcile conflicting engineering evidence across a long investigation.
- Lower reference cost · [gpt-oss-20b](openai-gpt-oss-20b.md) · $0.2 (S) · Oracle. A compact sparse reasoning model with configurable reasoning effort and native low-precision expert weights.
- Local option · [DeepSeek V4 Pro (0813)](deepseek-v4-pro-0813.md) · $3.432 (L) · DeepSeek. Reason about long text specifications and code-heavy decisions.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603)
- [huggingface.co/7ecb947bde3885a67436a956c76681660eb32456](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603/tree/7ecb947bde3885a67436a956c76681660eb32456)
- [mistral.ai/mistral-small-4](https://mistral.ai/news/mistral-small-4/)
- [docs.mistral.ai/mistral-small-4-0-26-03](https://docs.mistral.ai/models/model-cards/mistral-small-4-0-26-03)
- [docs.mistral.ai/send-your-first-request](https://docs.mistral.ai/inference/quickstarts/send-your-first-request)
- [docs.mistral.ai/pricing](https://docs.mistral.ai/inference/pricing)
- [ollama.com/mistral-small-4:119b](https://ollama.com/frob/mistral-small-4:119b)
- [huggingface.co/Mistral-Small-4-119B-2603-GGUF](https://huggingface.co/unsloth/Mistral-Small-4-119B-2603-GGUF)
