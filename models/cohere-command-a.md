# Command A+

[Catalog](../README.md) · [Multilingual extraction and summarization](../README.md#multilingual-extraction-and-summarization) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Cohere · `cohere-command-a` · Generally available · Hybrid · Weights · open weights

[Publisher documentation](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) · [Independent evaluation](https://artificialanalysis.ai/models/command-a-plus)

## Overview

Independent evaluation configuration · Command A+. The linked publisher checkpoint is CohereLabs/command-a-plus-05-2026-bf16.

**Overall** C · 6 · **Coding** Unrated · **Reference cost** $0.9 (S) · OpenRouter

**Tags** multilingual, image input

## Best at

Prepare multilingual retrieval answers with visual evidence and citations.

## Weak at

Provider context figures differ from the publisher's documented input limit.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

An answer can cite a related passage that does not support its claim.

## Recommended use cases

- Check the cited paragraph for each translated answer.

## When to avoid

Avoid issuing binding translations without review by someone fluent in the target language.

## Validation guidance

Check each claim against the exact cited span.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 131,072 tokens · **Max output** 64,000 tokens

The publisher describes 128K input. Hosted providers may quote a different combined window. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) |  |
| Inputs | Image input | [Supported](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | Undocumented |  |
| Tasks | Multilingual | [Supported](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for cohere/command-a-plus only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [6 points](https://artificialanalysis.ai/models/command-a-plus) · Command A+ · $0.00 per test task · 3.7 min/task · 15.81 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Hugging Face weights, OpenRouter API
- **OpenRouter · OpenRouter API:** `cohere/command-a-plus` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/cohere/command-a-plus) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.3 / $1.5 per million tokens. Estimated input / output / overall: $0.6 (S) / $0.3 (S) / $0.9 (S). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 192,000 tokens · output limit 64,000

## Hardware and local inference

- **Run locally:** [`CohereLabs/command-a-plus-05-2026-bf16`](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) · [Runtime instructions](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16). Use the publisher instructions for this checkpoint. Check runtime and precision compatibility before loading.
- **Local options:** [vLLM](../local-runtimes.md#vllm), [Transformers](../local-runtimes.md#hugging-face-transformers). [Local setup index](../local-runtimes.md#model-cohere-command-a)
- **Hardware:** No verified numeric memory profile. No verified minimum for this exact configuration. Size the full checkpoint, cache and concurrency together. [Hardware source](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16)

## Security and licensing

[Apache 2.0](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16). Review the linked license for redistribution, attribution and acceptable use before deployment.

Pin and verify the downloaded revision and review custom code before running it. Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Claude Sonnet 5.5](anthropic-claude-sonnet-5-5.md) · $6 (L) · Anthropic. Revise customer communications across languages and preserve the source intent.
- Lower reference cost · [Mi:dm K 3.0 Pro](kt-midm-k-3-0-pro.md) · $0.56 (S) · OpenRouter. Trial Korean text processing with controlled bilingual examples.
- Local option · [Tencent Hy4](tencent-hy4.md) · $1.0841 (M) · OpenRouter. Compare multilingual instructions and extract evidence across illustrated pages.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16)
- [artificialanalysis.ai/command-a-plus](https://artificialanalysis.ai/models/command-a-plus)
- [openrouter.ai/command-a-plus](https://openrouter.ai/cohere/command-a-plus)
