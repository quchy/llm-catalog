# Apodex 1.1

[Catalog](../README.md) · [Reasoning and research](../README.md#reasoning-and-research) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Apodex · `apodex-1-1` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://platform.apodex.ai/docs/models) · [Independent evaluation](https://artificialanalysis.ai/models/apodex-1-1)

## Overview

Independent evaluation configuration · Apodex 1.1. The first listed API identifier is apodex-1.1.

**Overall** C · 14 · **Coding** Unrated · **Reference cost** $1.2 (M) · Apodex

**Tags** reasoning, image input

## Best at

Synthesize long documents under complex written instructions.

## Weak at

Longer answers require streaming beyond the documented synchronous ceiling.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A nonstreaming answer may stop before covering all requested sections.

## Recommended use cases

- Extract a nested checklist from a large product specification.

## When to avoid

Avoid unsourced conclusions when the reasoning cannot be reproduced independently.

## Validation guidance

Check completion status and validate the final section count.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 262,144 tokens · **Max output** 32,768 tokens

The 32,768-token ceiling applies to nonstreaming output. Streaming can continue to the context limit.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://platform.apodex.ai/docs/models) |  |
| Inputs | Image input | [Supported](https://platform.apodex.ai/docs/models) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://platform.apodex.ai/docs/models) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://platform.apodex.ai/docs/models) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | Undocumented |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | Undocumented |  |
| API features | Streaming | [Supported](https://platform.apodex.ai/docs/models) |  |
| API features | Batch processing | Undocumented |  |
| Tools | Web search | Undocumented |  |
| Tools | File search | Undocumented |  |
| Tools | Code execution | Undocumented |  |
| Tools | Computer use | Undocumented |  |
| Tools | Agentic workflows | [Supported](https://platform.apodex.ai/docs/models) |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | Undocumented |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [14 points](https://artificialanalysis.ai/models/apodex-1-1) · Apodex 1.1 · $0.76 per test task · 14 min/task · 21.36 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Apodex API
- **Apodex · Apodex API:** `apodex-1.1` (versioned). Check project and region eligibility with the publisher. [Model](https://platform.apodex.ai/docs/models) · [Quickstart](https://platform.apodex.ai/docs). Input / output $0.3 / $3 per million tokens. Estimated input / output / overall: $0.6 (S) / $0.6 (S) / $1.2 (M). Standard uncached text rates. Check service eligibility before use. [Pricing, 2026-12-16](https://platform.apodex.ai/docs/models)
  - Route context 262,144 tokens · output limit 32,768

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[Applicable provider agreement unverified](https://platform.apodex.ai/docs/models). Check commercial use, retention and region with the serving provider.

Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Claude Fable 5.2](anthropic-claude-fable-5-2.md) · $24 (XXL) · Anthropic. Reconcile conflicting engineering evidence across a long investigation.
- Lower reference cost · [gpt-oss-20b](openai-gpt-oss-20b.md) · $0.2 (S) · Oracle. A compact sparse reasoning model with configurable reasoning effort and native low-precision expert weights.
- Local option · [DeepSeek V4 Pro (0813)](deepseek-v4-pro-0813.md) · $3.432 (L) · DeepSeek. Reason about long text specifications and code-heavy decisions.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://platform.apodex.ai/docs/models)
- [artificialanalysis.ai/apodex-1-1](https://artificialanalysis.ai/models/apodex-1-1)
