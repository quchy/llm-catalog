# GPT-6.2 Sol

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md#analysis-openai-gpt-6-2-sol) · [Capabilities](../capabilities.md)

OpenAI · `openai-gpt-6-2-sol` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://developers.openai.com/api/docs/models/gpt-6.2-sol) · [Independent evaluation](https://artificialanalysis.ai/models/gpt-6-2-sol)

## Overview

Candidate for iterative implementation and review of interactive browser prototypes.

**Overall** A · 57 · **Coding** A · 50 · **Reference cost** $6 (L) · OpenAI

**Tags** coding, visual prototyping, tool use

## Best at

Blinded human preference data supports testing it on visual design and browser interactions. The largest component score with Codex was Terminal-Bench 4.1 (58). Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (76.7).

## Weak at

Visual preference scores do not establish accessibility, functional correctness or support for a particular framework. The smallest component score was FrontierCode-AA 2.0 (40). The tasks use different grading rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (20.7).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · GPT-6.2 Sol (Max) · 61.6% correct. Among responses outside the correct set, 55.4% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

A polished screen can hide broken keyboard navigation or error recovery.

## Recommended use cases

- Implement a settings page with keyboard navigation
- Turn a bug report into a failing regression test
- Refactor a component while preserving browser behavior

## When to avoid

Avoid accepting a generated UI on visual appearance alone. Test error states, refresh behavior and accessibility.

## Validation guidance

Replay failed submissions and complete the workflow with the keyboard.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 1,050,000 tokens · **Max output** 128,000 tokens

1,050,000 total tokens, with up to 922,000 input and 128,000 output.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |  |
| Inputs | Image input | [Supported](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |  |
| Inputs | Audio input | [Unsupported](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | Native API modalities |
| Inputs | Video input | [Unsupported](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | Native API modalities |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |  |
| Outputs | Image output | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | Responses API |
| Outputs | Audio output | [Unsupported](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | Native model output |
| Outputs | Video output | [Unsupported](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | Native API modalities |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |  |
| API features | Streaming | [Supported](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |  |
| API features | Batch processing | [Supported](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |  |
| Tools | Web search | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | Responses API |
| Tools | File search | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | Responses API |
| Tools | Code execution | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | Responses API |
| Tools | Computer use | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | Responses API |
| Tools | Agentic workflows | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | Responses API |
| Tools | MCP | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | Responses API |
| Tools | Subagents | [Tool-based](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |  |
| Customization and access | Fine-tuning | [Unsupported](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |  |
| Customization and access | Context caching | [Supported](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [57 points](https://artificialanalysis.ai/models/gpt-6-2-sol) · GPT-6.2 Sol Max · $1.01 per test task · 9.8 min/task · 113.27 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [50 points](https://artificialanalysis.ai/agents/coding-agents) · Codex · GPT-6.2 Sol (Xhigh) · $0.90 per test task · 12.6 min/task · FrontierCode-AA 2.0 40 · Terminal-Bench 4.1 58 · SWE-Atlas-QnA-AA 51

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [Artificial Analysis AA-3D](../benchmarks.md#benchmark-aa-3d):** 1259 Elo. Tests whether a model can build a usable interactive 3D scene from a written brief. OpenAI reports blind pairwise human preferences between interactive 3D browser experiences generated from the same prompt. [Evidence](https://openai.com/index/introducing-gpt-6-2-astra-sol/)
- **Source-reported — Fast service tier advertised speedup:** 2.5 × upper bound. General OpenAI Fast tier maximum versus Standard. The provider gives this service-wide ceiling without a model-specific throughput measurement. [Evidence](https://developers.openai.com/api/docs/guides/fast-mode)

Elo is relative to the models in this comparison. Ultrafast is a separately priced service and availability depends on the account and region.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 2,656,314,988,544 tokens (2026-12-07 through 2026-12-13 UTC (inclusive)). Sum of prompt and completion tokens for the standard variant in OpenRouter’s published weekly rankings. The figure measures traffic on OpenRouter. [OpenRouter, 2026-12-14](https://openrouter.ai/rankings?view=week)
- **Access** · OpenAI API, OpenRouter API
- **OpenAI · OpenAI API:** `gpt-6.2-sol` (versioned). Listed for direct API access. Account limits, region and features depend on the provider contract. [Model](https://developers.openai.com/api/docs/models/gpt-6.2-sol) · [Quickstart](https://developers.openai.com/api/docs/quickstart). Input / output $2 / $10 per million tokens. Estimated input / output / overall: $4 (L) / $2 (M) / $6 (L). Standard processing, uncached text input and generated text output. Requests exceeding 272,000 input tokens are priced at twice the input rate and 1.5 times the output rate across the entire request. Cached inputs and alternative service tiers have separate prices. [Pricing, 2026-12-14](https://developers.openai.com/api/docs/models/gpt-6.2-sol)
- **OpenRouter · OpenRouter API:** `openai/gpt-6.2-sol` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,050,000 tokens. [Model](https://openrouter.ai/openai/gpt-6.2-sol) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $2 / $10 per million tokens. Estimated input / output / overall: $4 (L) / $2 (M) / $6 (L). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
  - Route context 1,050,000 tokens

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[OpenAI Services Agreement](https://openai.com/policies/services-agreement/). Commercial API use under the applicable OpenAI business agreement and usage policies.

Run generated code in a restricted environment and review changes before integrating them. OpenAI documents endpoint-specific abuse-monitoring retention and application state. Verify project retention settings and endpoint eligibility before sending customer content.

A generated prototype can look right while failing keyboard navigation or error recovery. Browser and repository content may contain malicious instructions.

## Alternatives

- Compare · [GPT-6.3 Astra](openai-gpt-6-3-astra.md) · $24 (XXL) · OpenAI. Synthesize a recording, screenshots and a change history into a diagnosis.
- Lower reference cost · [GPT-6 Luna](openai-gpt-6-luna.md) · $0.3 (S) · OpenAI. Batch short routing decisions and structured record extraction.
- Local option · [Devstral Small 2 (24B Instruct 2512)](devstral-small-2.md) · Local compute unpriced. Specialized 24B model for working across an existing codebase.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://developers.openai.com/api/docs/models/gpt-6.2-sol)
- [openai.com/introducing-gpt-6-2-astra-sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/)
- [developers.openai.com/pricing](https://developers.openai.com/api/docs/pricing)
- [developers.openai.com/ultrafast-mode](https://developers.openai.com/api/docs/guides/ultrafast-mode)
- [developers.openai.com/changelog](https://developers.openai.com/api/docs/changelog)
- [openai.com/services-agreement](https://openai.com/policies/services-agreement/)
- [openai.com/usage-policies](https://openai.com/policies/usage-policies/)
- [developers.openai.com/your-data](https://developers.openai.com/api/docs/guides/your-data)
- [developers.openai.com/fast-mode](https://developers.openai.com/api/docs/guides/fast-mode)
