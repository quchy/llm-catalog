# Command A Vision (July 2025)

[Catalog](../README.md) · [Document and visual analysis](../README.md#document-and-visual-analysis) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Cohere · `cohere-command-a-vision-07-2025` · Generally available · Hybrid · Weights · restricted weights

[Publisher documentation](https://huggingface.co/CohereLabs/command-a-vision-07-2025)

## Overview

112B document and image understanding model derived from Command A.

**Overall** Unrated · **Coding** Unrated · **Reference cost** Unpublished

**Tags** document images, OCR, chart interpretation, OCI Frankfurt, extraction

## Best at

A candidate for extracting tables and reading labeled charts with source-image review.

## Weak at

Small print, tiling and compression can affect numerical extraction. Cohere’s direct API limits each request to 20 images.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

Small chart labels can be paired with the wrong metric.

## Recommended use cases

- A candidate for extracting tables and reading labeled charts with source-image review.

## When to avoid

Avoid approving figures when the original page, image or recording cannot be checked.

## Validation guidance

Check the legend and recompute each ratio from the table.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 128,000 tokens · **Max output** 8,000 tokens

Cohere API: 128000 combined and up to 8000 output tokens. Public weights default to 32K and require reconfiguration to use the longer window.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/CohereLabs/command-a-vision-07-2025) |  |
| Inputs | Image input | [Supported](https://huggingface.co/CohereLabs/command-a-vision-07-2025) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/CohereLabs/command-a-vision-07-2025) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Unsupported](https://docs.cohere.com/docs/command-a-vision) | Dedicated reasoning mode on the listed Cohere API |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | Undocumented |  |
| Tasks | Multilingual | [Supported](https://docs.cohere.com/docs/command-a-vision) | Cohere API |
| API features | Structured outputs | [Supported](https://docs.cohere.com/docs/command-a-vision) | Cohere API |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Unsupported](https://docs.cohere.com/docs/command-a-vision) | Cohere API |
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
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/CohereLabs/command-a-vision-07-2025) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/CohereLabs/command-a-vision-07-2025) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · Unrated. No comparable result in this edition.
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [DocVQA](../benchmarks.md#benchmark-docvqa):** 95.9 %. Tests whether a model can locate a short answer on a document page, for example a value beside a field label. Cohere Labs publication, released July 2025 Vision model on the document visual question-answering evaluation. [Evidence](https://huggingface.co/blog/CohereLabs/introducing-command-a-vision-07-2025)
- **Source-reported — [ChartQA](../benchmarks.md#benchmark-chartqa):** 90.9 %. Tests questions that require reading chart values, comparing categories, or performing arithmetic. Same published model comparison on the chart question-answering evaluation. [Evidence](https://huggingface.co/blog/CohereLabs/introducing-command-a-vision-07-2025)

Recheck on the actual scan quality, language and page layout. Neither chart accuracy nor DocVQA measures pipeline latency.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 15,553 downloads (rolling 30 days). Download events on Cohere’s July 2025 vision checkpoint. Hosted image requests and processed document pages are outside this count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/CohereLabs/command-a-vision-07-2025)
- **Access** · Cohere Chat API, Oracle (OCI Generative AI), Hugging Face weights
- **Cohere · Cohere Chat API:** `command-a-vision-07-2025` (versioned). Chat API accepts text and images. For production capacity, contact Cohere sales. [Model](https://docs.cohere.com/docs/command-a-vision) · [Quickstart](https://docs.cohere.com/docs/chat-api). Input / output unknown / unknown per million tokens. Estimated input / output / overall: unknown / unknown / unknown. Cohere describes free use within rate limits for trial and production keys. Ongoing production capacity requires a sales agreement; no per-token production tariff is published on the card. [Pricing, 2026-12-14](https://docs.cohere.com/docs/command-a-vision)
- **Oracle · OCI Generative AI:** `cohere.command-a-vision` (versioned). Oracle lists on-demand and dedicated access in Frankfurt OC1. The OCI model name carries no date and uses OCI-specific image handling. The OCI API accepts one base64-encoded image per run. The Console supports PNG or JPG up to 5 MB. [Model](https://docs.oracle.com/en-us/iaas/Content/generative-ai/cohere-command-a-vision-07-2025.htm) · [Quickstart](https://docs.oracle.com/en-us/iaas/Content/generative-ai/use-playground-chat.htm). Input / output unknown / unknown per million tokens. Estimated input / output / overall: unknown / unknown / unknown. Oracle lists Large Cohere on demand per 10,000 transactions. Dedicated hosting uses provisioned AI unit hours. Neither unit has a fixed input/output token conversion. [Pricing, 2026-12-14](https://www.oracle.com/cloud/price-list/)

## Hardware and local inference

- **Run locally:** [`CohereLabs/command-a-vision-07-2025`](https://huggingface.co/CohereLabs/command-a-vision-07-2025) · [Runtime instructions](https://huggingface.co/CohereLabs/command-a-vision-07-2025). Transformers with the Command A Vision processor
- **Local options:** [Transformers](../local-runtimes.md#hugging-face-transformers). [Local setup index](../local-runtimes.md#model-cohere-command-a-vision-07-2025)
- **Hardware:** artifact 223.74 GB (4-bit for the single-H100 serving example; shard bytes refer to the unquantized distribution.). 50 model shards total 223.74 GB. Cohere reports a single H100 with 4-bit quantization. It does not specify the image count, full-context fit or H100 variant for this example. [Hardware source](https://huggingface.co/blog/CohereLabs/introducing-command-a-vision-07-2025)

## Security and licensing

[CC BY-NC 4.0 with Cohere use restrictions](https://huggingface.co/CohereLabs/command-a-vision-07-2025). Public weights are for noncommercial use with the publisher’s acceptable-use conditions. Obtain commercial permission from Cohere for commercial weight use. Hosted service terms are separate.

Redact identifiers before transfer and keep image bodies out of traces. Treat text extracted from a scan as untrusted document content.

Check totals and units against the original image, especially for dense tables. Regional hosting alone does not establish approval to send an unredacted scan.

## Alternatives

- Rated alternative · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Local option · [Ling 3.2 Flash](inclusionai-ling-3-2-flash.md) · $0.78 (S) · OpenRouter. Extract evidence from illustrated reports and short video sequences.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/CohereLabs/command-a-vision-07-2025)
- [huggingface.co/e1016a8105950a626e7dd91b0a3030f7ae522411](https://huggingface.co/CohereLabs/command-a-vision-07-2025/tree/e1016a8105950a626e7dd91b0a3030f7ae522411)
- [huggingface.co/introducing-command-a-vision-07-2025](https://huggingface.co/blog/CohereLabs/introducing-command-a-vision-07-2025)
- [docs.cohere.com/command-a-vision](https://docs.cohere.com/docs/command-a-vision)
- [docs.cohere.com/chat-api](https://docs.cohere.com/docs/chat-api)
- [docs.oracle.com/cohere-command-a-vision-07-2025.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/cohere-command-a-vision-07-2025.htm)
- [docs.oracle.com/use-playground-chat.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/use-playground-chat.htm)
- [www.oracle.com/price-list](https://www.oracle.com/cloud/price-list/)
- [docs.oracle.com/model-endpoint-regions.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/model-endpoint-regions.htm)
