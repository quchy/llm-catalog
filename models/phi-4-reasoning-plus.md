# Phi-4-reasoning-plus

[Catalog](../README.md) · [Reasoning and research](../README.md#reasoning-and-research) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Microsoft · `phi-4-reasoning-plus` · Generally available · Local · Weights · open weights

[Publisher documentation](https://huggingface.co/microsoft/Phi-4-reasoning-plus)

## Overview

14B dense reasoning model optimized for mathematics, with additional reinforcement learning compared with Phi-4-reasoning.

**Overall** Unrated · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** compact, mathematics, offline inference, text

## Best at

A locally runnable baseline for structured quantitative problems, with separate AIME and science evaluations.

## Weak at

Publisher scope emphasizes math reasoning and primarily English use. Longer generations reduce responsiveness and can exhaust the output budget.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A proof may use a valid formula outside its assumptions.

## Recommended use cases

- A locally runnable baseline for structured quantitative problems, with separate AIME and science evaluations.

## When to avoid

Avoid unsourced conclusions when the reasoning cannot be reproduced independently.

## Validation guidance

Try a limiting case and check every transformation symbolically.

## Capabilities

**Inputs → outputs** text → text

**Context** 32,768 tokens · **Max output** Unverified

Default context is 32768 positions. Microsoft describes 64K as an experiment; it is outside this catalog baseline.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/microsoft/Phi-4-reasoning-plus) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/microsoft/Phi-4-reasoning-plus) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/microsoft/Phi-4-reasoning-plus) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/microsoft/Phi-4-reasoning-plus) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Limited](https://huggingface.co/microsoft/Phi-4-reasoning-plus) | LiveCodeBench is reported. The card focuses on mathematical reasoning. |
| Tasks | Multilingual | [Unsupported](https://huggingface.co/microsoft/Phi-4-reasoning-plus) | Microsoft limits the intended use to English. |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | Undocumented |  |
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
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/microsoft/Phi-4-reasoning-plus) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/microsoft/Phi-4-reasoning-plus) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · Unrated. No comparable result in this edition.
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [AIME 2025](../benchmarks.md#benchmark-aime-2025):** 78 %. Tests multi-step mathematical problem solving using the 2025 American Invitational Mathematics Examination. Microsoft release comparison, Phi-4-reasoning-plus row, open-source Eureka and internal evaluation suite. [Evidence](https://huggingface.co/microsoft/Phi-4-reasoning-plus)
- **Source-reported — [GPQA Diamond](../benchmarks.md#benchmark-gpqa-diamond):** 68.9 %. Tests specialist science reasoning on 198 selected graduate-level biology, chemistry, and physics questions. Same published model comparison on graduate-level science questions. [Evidence](https://huggingface.co/microsoft/Phi-4-reasoning-plus)

Microsoft reports roughly 50% more generated tokens on average than Phi-4-reasoning. The comparison offers no absolute tokens-per-second guarantee.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 10,265 downloads (rolling 30 days). Download events on Microsoft’s original Plus checkpoint. Its ONNX release and the separate Phi-4-reasoning model each have a different counter. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/microsoft/Phi-4-reasoning-plus)
- **Access** · Hugging Face weights, Ollama local
- **Ollama (local):** `ollama run phi4-reasoning:14b-plus-q4_K_M`. 11 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/phi4-reasoning:14b-plus-q4_K_M)
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`microsoft/Phi-4-reasoning-plus`](https://huggingface.co/microsoft/Phi-4-reasoning-plus) · [Runtime instructions](https://huggingface.co/microsoft/Phi-4-reasoning-plus). Transformers; separate Microsoft ONNX builds also exist
- **Local options:** [Transformers](../local-runtimes.md#hugging-face-transformers), [LM Studio](https://lmstudio.ai/models/microsoft/phi-4-reasoning-plus). [Local setup index](../local-runtimes.md#model-phi-4-reasoning-plus)
- **Hardware:** artifact 29.32 GB, VRAM 37 GB (BF16, 4,096 tokens). Six BF16 model shards total 29.32 GB. A single-stream 4K planning estimate rounds 1.25 × shard bytes up to 37 GB for cache, workspace and allocator overhead. This is an unmeasured starting budget, not a fit guarantee. [Hardware source](https://huggingface.co/microsoft/Phi-4-reasoning-plus)

## Security and licensing

[MIT](https://huggingface.co/microsoft/Phi-4-reasoning-plus). Commercial use permitted under the MIT license. Retain the copyright and license notice.

Validate numeric answers against deterministic checks where possible. Limit access to sensitive inputs and avoid recording generated reasoning in traces.

Long reasoning text is unsuitable for raw logging of private prompts. General conversational or multilingual quality needs independent testing.

## Alternatives

- Rated alternative · [Claude Fable 5.2](anthropic-claude-fable-5-2.md) · $24 (XXL) · Anthropic. Reconcile conflicting engineering evidence across a long investigation.
- Local option · [DeepSeek V4 Pro (0813)](deepseek-v4-pro-0813.md) · $3.432 (L) · DeepSeek. Reason about long text specifications and code-heavy decisions.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/microsoft/Phi-4-reasoning-plus)
- [huggingface.co/69baf8528e1bcf05f475034d9e5dd32875ed125f](https://huggingface.co/microsoft/Phi-4-reasoning-plus/tree/69baf8528e1bcf05f475034d9e5dd32875ed125f)
- [huggingface.co/config.json](https://huggingface.co/microsoft/Phi-4-reasoning-plus/raw/main/config.json)
- [huggingface.co/Phi-4-reasoning-plus-onnx](https://huggingface.co/microsoft/Phi-4-reasoning-plus-onnx)
