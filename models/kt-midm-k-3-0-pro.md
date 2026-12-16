# Mi:dm K 3.0 Pro

[Catalog](../README.md) · [Multilingual extraction and summarization](../README.md#multilingual-extraction-and-summarization) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Korea Telecom · `kt-midm-k-3-0-pro` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://tokenfactory.kt.com/models/kt/midm-k-3.0-pro) · [Independent evaluation](https://artificialanalysis.ai/models/midm-k-3-0-pro)

## Overview

Independent evaluation configuration · Mi:dm K 3.0 Pro. The first listed API identifier is kt/midm-k-3.0-pro.

**Overall** C · 11 · **Coding** Unrated · **Reference cost** $0.56 (S) · OpenRouter

**Tags** multilingual

## Best at

Trial Korean text processing with controlled bilingual examples.

## Weak at

The listed model has a text interface. Scanned input needs a separate extraction step.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A translated title may lose role or formality information.

## Recommended use cases

- Compare the titles in two versions of a Korean announcement.

## When to avoid

Avoid issuing binding translations without review by someone fluent in the target language.

## Validation guidance

Have a Korean reviewer compare titles and honorifics with the source.

## Capabilities

**Inputs → outputs** text → text

**Context** 261,795 tokens · **Max output** 235,615 tokens

OpenRouter lists this context for kt/midm-k-3.0-pro. Check other endpoints independently. Output limit from the listed OpenRouter provider.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://tokenfactory.kt.com/models/kt/midm-k-3.0-pro) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://tokenfactory.kt.com/models/kt/midm-k-3.0-pro) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for kt/midm-k-3.0-pro only |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | Undocumented |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for kt/midm-k-3.0-pro only |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://openrouter.ai/api/v1/models) | OpenRouter route for kt/midm-k-3.0-pro only |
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
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [11 points](https://artificialanalysis.ai/models/midm-k-3-0-pro) · Mi:dm K 3.0 Pro
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · OpenRouter API
- **OpenRouter · OpenRouter API:** `kt/midm-k-3.0-pro` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/kt/midm-k-3.0-pro) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.2 / $0.8 per million tokens. Estimated input / output / overall: $0.4 (S) / $0.16 (S) / $0.56 (S). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 261,795 tokens · output limit 235,615

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[Service terms vary by provider](https://openrouter.ai/terms). Check commercial use, retention and region with the serving provider.

Check upstream retention and region before transmitting private inputs.

## Alternatives

- Higher overall score · [Claude Sonnet 5.5](anthropic-claude-sonnet-5-5.md) · $6 (L) · Anthropic. Revise customer communications across languages and preserve the source intent.
- Local option · [Tencent Hy4](tencent-hy4.md) · $1.0841 (M) · OpenRouter. Compare multilingual instructions and extract evidence across illustrated pages.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://tokenfactory.kt.com/models/kt/midm-k-3.0-pro)
- [artificialanalysis.ai/midm-k-3-0-pro](https://artificialanalysis.ai/models/midm-k-3-0-pro)
- [openrouter.ai/midm-k-3.0-pro](https://openrouter.ai/kt/midm-k-3.0-pro)
