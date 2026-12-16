# Gemini 4 Argon

[Catalog](../README.md) · [Reasoning and research](../README.md#reasoning-and-research) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Google · `google-gemini-4-argon` · Retired · Access unverified · Weights · unknown

[Publisher documentation](https://aistudio.google.com/docs/models/gemini-4-argon) · [Independent evaluation](https://artificialanalysis.ai/models/gemini-4-argon)

## Overview

This entry preserves the evaluated release for historical comparison.

**Overall** A · 51 · **Coding** A · 45 · **Reference cost** Access unverified

**Tags** reasoning, image input, audio input, video input, PDF input

> **Reference only.** Google deprecated the Argon ID. Existing projects are redirected to Carbon and new projects cannot select Argon.

## Best at

Reproduce historical Gemini evaluations using archived outputs. The largest component score with Antigravity CLI was Terminal-Bench 4.1 (57).

## Weak at

The historical score cannot predict how a redirected Carbon request performs. The smallest component score was FrontierCode-AA 2.0 (25). The tasks use different grading rules.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A fresh request under the old identifier may measure Carbon instead.

## Recommended use cases

Historical or research comparison only.

- Contrast stored Argon outputs with Carbon on identical prompts.

## When to avoid

Exclude from deployment shortlists until the exact release, access route and applicable terms are verified.

## Validation guidance

Inspect the returned model version and segregate migrated runs.

## Capabilities

**Evaluated inputs → outputs** text, image, audio, video, PDF → text

**Context** 1,048,576 tokens · **Max output** 65,536 tokens

Synchronous default maximum output is 65,536 tokens. Long decode can use up to the shared 1,048,576-token window. Historical limits only.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://aistudio.google.com/docs/models/gemini-4-argon) |  |
| Inputs | Image input | [Supported](https://aistudio.google.com/docs/models/gemini-4-argon) |  |
| Inputs | Audio input | [Supported](https://aistudio.google.com/docs/models/gemini-4-argon) |  |
| Inputs | Video input | [Supported](https://aistudio.google.com/docs/models/gemini-4-argon) |  |
| Inputs | Document input | [Supported](https://aistudio.google.com/docs/models/gemini-4-argon) |  |
| Outputs | Text output | [Supported](https://aistudio.google.com/docs/models/gemini-4-argon) |  |
| Outputs | Image output | [Unsupported](https://aistudio.google.com/docs/models/gemini-4-argon) |  |
| Outputs | Audio output | [Unsupported](https://aistudio.google.com/docs/models/gemini-4-argon) |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://aistudio.google.com/docs/models/gemini-4-argon) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://aistudio.google.com/docs/models/gemini-4-argon) |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://aistudio.google.com/docs/models/gemini-4-argon) |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://aistudio.google.com/docs/models/gemini-4-argon) |  |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | [Supported](https://aistudio.google.com/docs/models/gemini-4-argon) |  |
| Tools | Web search | [Tool-based](https://aistudio.google.com/docs/models/gemini-4-argon) | Gemini API tools |
| Tools | File search | [Tool-based](https://aistudio.google.com/docs/models/gemini-4-argon) | Gemini API tools |
| Tools | Code execution | [Tool-based](https://aistudio.google.com/docs/models/gemini-4-argon) | Gemini API tools |
| Tools | Computer use | [Tool-based](https://aistudio.google.com/docs/models/gemini-4-argon) | Gemini API tools |
| Tools | Agentic workflows | [Supported](https://aistudio.google.com/docs/models/gemini-4-argon) |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | [Limited](https://aistudio.google.com/docs/models/gemini-4-argon) | Implicit cache only |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [51 points](https://artificialanalysis.ai/models/gemini-4-argon) · Gemini 4 Argon High · $7.06 per test task · 27 min/task · 38.82 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [45 points](https://artificialanalysis.ai/agents/coding-agents) · Antigravity CLI · Gemini 4 Argon (High) · $9.46 per test task · 37.7 min/task · FrontierCode-AA 2.0 25 · Terminal-Bench 4.1 57 · SWE-Atlas-QnA-AA 55

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[Unverified](https://aistudio.google.com/docs/models/gemini-4-argon). No verified API or downloadable checkpoint in this edition.

Keep this entry for comparison only until access and terms are verified.

## Alternatives

- Higher overall score · [Claude Fable 5.2](anthropic-claude-fable-5-2.md) · $24 (XXL) · Anthropic. Reconcile conflicting engineering evidence across a long investigation.
- Local option · [DeepSeek V4 Pro (0813)](deepseek-v4-pro-0813.md) · $3.432 (L) · DeepSeek. Reason about long text specifications and code-heavy decisions.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://aistudio.google.com/docs/models/gemini-4-argon)
- [artificialanalysis.ai/gemini-4-argon](https://artificialanalysis.ai/models/gemini-4-argon)
