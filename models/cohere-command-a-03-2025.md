# Command A (March 2025)

[Catalog](../README.md) · [Multilingual extraction and summarization](../README.md#multilingual-extraction-and-summarization) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Cohere · `cohere-command-a-03-2025` · Generally available · Hybrid · Weights · restricted weights

[Publisher documentation](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025)

## Overview

111B text model for retrieval, citations, multilingual generation and tool-based workflows.

**Overall** Unrated · **Coding** Unrated · **Reference cost** $7 (L) · Cohere

**Tags** retrieval-augmented generation, multilingual, tool calling, OCI Frankfurt, tool use, extraction, summarization

## Best at

Has a documented Frankfurt OCI route and public workload-specific measurements on dedicated hardware.

## Weak at

Hungarian is outside Cohere’s list of 23 supported languages. Validate it on synthetic Hungarian fixtures before evaluating it for Planner.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A retrieval answer can point to an irrelevant yet related passage.

## Recommended use cases

- Has a documented Frankfurt OCI route and public workload-specific measurements on dedicated hardware.

## When to avoid

Avoid issuing binding translations without review by someone fluent in the target language.

## Validation guidance

Check entailment against the exact cited quotation.

## Capabilities

**Inputs → outputs** text → text

**Context** 256,000 tokens · **Max output** 8,000 tokens

Direct API: 256000 total and up to 8000 output. OCI on demand caps output at 4000; its dedicated mode supports up to 256000 combined. The weights initially configure 128K.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) |  |
| Inputs | Image input | [Unsupported](https://docs.cohere.com/docs/command-a) | Cohere API |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Unsupported](https://docs.cohere.com/docs/command-a) | Dedicated reasoning mode on the listed Cohere API |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | Undocumented |  |
| Tasks | Multilingual | [Supported](https://docs.cohere.com/docs/command-a) | Cohere API |
| API features | Structured outputs | [Supported](https://docs.cohere.com/docs/command-a) | Cohere API |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · Unrated. No comparable result in this edition.
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [MMLU-Pro](../benchmarks.md#benchmark-mmlu-pro):** 69.6 %. Tests academic knowledge and reasoning across 14 subjects using multiple-choice questions. Cohere technical report, academic evaluation using the simple-evals implementation. [Evidence](https://arxiv.org/pdf/2504.00698)
- **Source-reported — Time to first token:** 0.64 s. Oracle dedicated cluster, one LARGE_COHERE_V3 unit, concurrency 1, regions except Riyadh and Dubai. Random-length workload: input mean 480 tokens (SD 240), output mean 300 (SD 150). [Evidence](https://docs.oracle.com/en-us/iaas/Content/generative-ai/benchmark-cohere-command-a-03-2025.htm)
- **Source-reported — Per-stream token generation:** 36.07 tokens/s. Oracle dedicated cluster, one LARGE_COHERE_V3 unit, concurrency 1, regions except Riyadh and Dubai. Random-length workload: input mean 480 tokens (SD 240), output mean 300 (SD 150). [Evidence](https://docs.oracle.com/en-us/iaas/Content/generative-ai/benchmark-cohere-command-a-03-2025.htm)

OCI numbers describe one measured dedicated configuration. Shared on-demand API latency and local performance can differ.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 1,887 downloads (rolling 30 days). Download events on Cohere’s March 2025 Command A weights repository. Managed inference through Cohere and OCI is not measured. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/CohereLabs/c4ai-command-a-03-2025)
- **Access** · Cohere Chat API, Oracle (OCI Generative AI), Hugging Face weights, Ollama local
- **Ollama (local):** `ollama run command-a:111b-03-2025-q4_K_M`. 67 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/command-a:111b-03-2025-q4_K_M)
- **Cohere · Cohere Chat API:** `command-a-03-2025` (versioned). Cohere Chat API with an authorized production key. [Model](https://docs.cohere.com/docs/command-a) · [Quickstart](https://docs.cohere.com/docs/chat-api). Input / output $2.5 / $10 per million tokens. Estimated input / output / overall: $5 (L) / $2 (M) / $7 (L). Cohere production API list rate per million input and output tokens. [Pricing, 2026-12-14](https://docs.cohere.com/docs/command-a)
- **Oracle · OCI Generative AI:** `cohere.command-a-03-2025` (versioned). Oracle lists on-demand and dedicated access in Frankfurt OC1. The caller needs an authorized tenancy, compartment and Generative AI permissions. [Model](https://docs.oracle.com/en-us/iaas/Content/generative-ai/cohere-command-a-03-2025.htm) · [Quickstart](https://docs.oracle.com/en-us/iaas/Content/generative-ai/use-playground-chat.htm). Input / output unknown / unknown per million tokens. Estimated input / output / overall: unknown / unknown / unknown. Oracle lists Large Cohere on demand per 10,000 transactions. Dedicated hosting uses provisioned AI unit hours. Neither unit has a fixed input/output token conversion. [Pricing, 2026-12-14](https://www.oracle.com/cloud/price-list/)

## Hardware and local inference

- **Run locally:** [`CohereLabs/c4ai-command-a-03-2025`](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) · [Runtime instructions](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025). Transformers
- **Local options:** [Transformers](../local-runtimes.md#hugging-face-transformers). [Local setup index](../local-runtimes.md#model-cohere-command-a-03-2025)
- **Hardware:** artifact 222.12 GB (Publisher checkpoint. Two-GPU inference guidance does not specify precision.). 49 model shards total 222.12 GB. Cohere cites two A100 or H100 devices for inference. Device capacities, KV budget and workload are unspecified. [Hardware source](https://docs.cohere.com/docs/command-a)

## Security and licensing

[CC BY-NC 4.0 with Cohere use restrictions](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025). Public weights are for noncommercial use with the publisher’s acceptable-use conditions. Obtain commercial permission from Cohere for commercial weight use. Hosted service terms are separate.

Restrict retrieval to documents the caller can access and validate evidence before display. Obtain commercial weight rights or confirm hosted terms, residency and trace retention for the selected route.

Citations can point to an irrelevant passage. Provider-specific output limits can truncate a structured response.

## Alternatives

- Rated alternative · [Claude Sonnet 5.5](anthropic-claude-sonnet-5-5.md) · $6 (L) · Anthropic. Revise customer communications across languages and preserve the source intent.
- Lower reference cost · [Mi:dm K 3.0 Pro](kt-midm-k-3-0-pro.md) · $0.56 (S) · OpenRouter. Trial Korean text processing with controlled bilingual examples.
- Local option · [Tencent Hy4](tencent-hy4.md) · $1.0841 (M) · OpenRouter. Compare multilingual instructions and extract evidence across illustrated pages.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025)
- [huggingface.co/066daaa11d57404b07cc650d1068936d31431979](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025/tree/066daaa11d57404b07cc650d1068936d31431979)
- [docs.cohere.com/command-a](https://docs.cohere.com/docs/command-a)
- [docs.cohere.com/chat-api](https://docs.cohere.com/docs/chat-api)
- [docs.oracle.com/cohere-command-a-03-2025.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/cohere-command-a-03-2025.htm)
- [docs.oracle.com/use-playground-chat.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/use-playground-chat.htm)
- [www.oracle.com/price-list](https://www.oracle.com/cloud/price-list/)
- [arxiv.org/2504.00698](https://arxiv.org/pdf/2504.00698)
- [docs.oracle.com/benchmark-cohere-command-a-03-2025.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/benchmark-cohere-command-a-03-2025.htm)
- [docs.oracle.com/model-endpoint-regions.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/model-endpoint-regions.htm)
- [docs.oracle.com/deprecating-on-demand.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/deprecating-on-demand.htm)
