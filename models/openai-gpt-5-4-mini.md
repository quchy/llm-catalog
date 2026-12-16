# GPT-5.4 mini

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

OpenAI · `openai-gpt-5-4-mini` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://developers.openai.com/api/docs/models/gpt-5.4-mini)

## Overview

Dated model snapshot for repeatable trials of small code changes and visual UI checks.

**Overall** Unrated · **Coding** Unrated · **Reference cost** $2.4 (M) · OpenAI

**Tags** code editing, screenshots, snapshot, coding

## Best at

The fixed snapshot and published coding and computer-use evaluations suit regression comparisons across prompt revisions.

## Weak at

Its context is smaller than the GPT-6 models here. A benchmark pass rate cannot guarantee the correctness of a proposed patch.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A screenshot-based fix can miss an invisible focus trap.

## Recommended use cases

- The fixed snapshot and published coding and computer-use evaluations suit regression comparisons across prompt revisions.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Replay keyboard traversal and assert the resulting focus order.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 400,000 tokens · **Max output** 128,000 tokens

400,000-token context window with up to 128,000 generated tokens.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://developers.openai.com/api/docs/models/gpt-5.4-mini) |  |
| Inputs | Image input | [Supported](https://developers.openai.com/api/docs/models/gpt-5.4-mini) |  |
| Inputs | Audio input | [Unsupported](https://developers.openai.com/api/docs/models/gpt-5.4-mini) |  |
| Inputs | Video input | [Unsupported](https://developers.openai.com/api/docs/models/gpt-5.4-mini) |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://developers.openai.com/api/docs/models/gpt-5.4-mini) |  |
| Outputs | Image output | [Tool-based](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | Responses API |
| Outputs | Audio output | [Unsupported](https://developers.openai.com/api/docs/models/gpt-5.4-mini) |  |
| Outputs | Video output | [Unsupported](https://developers.openai.com/api/docs/models/gpt-5.4-mini) |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://developers.openai.com/api/docs/models/gpt-5.4-mini) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://developers.openai.com/api/docs/models/gpt-5.4-mini) |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://developers.openai.com/api/docs/models/gpt-5.4-mini) |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://developers.openai.com/api/docs/models/gpt-5.4-mini) |  |
| API features | Streaming | [Supported](https://developers.openai.com/api/docs/models/gpt-5.4-mini) |  |
| API features | Batch processing | [Supported](https://developers.openai.com/api/docs/models/gpt-5.4-mini) |  |
| Tools | Web search | [Tool-based](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | Responses API |
| Tools | File search | [Tool-based](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | Responses API |
| Tools | Code execution | [Tool-based](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | Responses API |
| Tools | Computer use | [Tool-based](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | Responses API |
| Tools | Agentic workflows | [Tool-based](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | Responses API |
| Tools | MCP | [Tool-based](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | Responses API |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | [Unsupported](https://developers.openai.com/api/docs/models/gpt-5.4-mini) |  |
| Customization and access | Context caching | [Supported](https://developers.openai.com/api/docs/models/gpt-5.4-mini) |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · Unrated. No comparable result in this edition.
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [SWE-bench Pro (Public)](../benchmarks.md#benchmark-swe-bench-pro-public):** 54.4 %. Tests repository-level fixes and features on the public split of Scale’s SWE-bench Pro suite. OpenAI launch table at xhigh reasoning effort, using the public software-engineering benchmark. [Evidence](https://openai.com/index/introducing-gpt-5-4-mini-and-nano/)
- **Source-reported — Speed versus GPT-5 mini:** 2 × lower bound. OpenAI reports more than twice the speed of GPT-5 mini at launch, without a universal tokens-per-second guarantee. [Evidence](https://openai.com/index/introducing-gpt-5-4-mini-and-nano/)

The runtime depends on the edit size, reasoning effort and number of tools. Compare the same snapshot on a fixed set of patches.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · A verified per-release token total is unavailable in this edition of the published OpenRouter rankings. Check the linked public rankings for newer observations.
- **Access** · OpenAI API, OpenRouter API
- **OpenAI · OpenAI API:** `gpt-5.4-mini-2026-03-17` (snapshot). Listed for direct API access. Account limits, region and features depend on the provider contract. [Model](https://developers.openai.com/api/docs/models/gpt-5.4-mini) · [Quickstart](https://developers.openai.com/api/docs/quickstart). Input / output $0.75 / $4.5 per million tokens. Estimated input / output / overall: $1.5 (M) / $0.9 (S) / $2.4 (M). Standard uncached text input and generated text output. Cached input, batch and priority processing have separate rates. Availability varies by service tier. [Pricing, 2026-12-14](https://developers.openai.com/api/docs/models/gpt-5.4-mini)
- **OpenRouter · OpenRouter API:** `openai/gpt-5.4-mini` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 400,000 tokens. [Model](https://openrouter.ai/openai/gpt-5.4-mini) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.75 / $4.5 per million tokens. Estimated input / output / overall: $1.5 (M) / $0.9 (S) / $2.4 (M). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
  - Route context 400,000 tokens

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[OpenAI Services Agreement](https://openai.com/policies/services-agreement/). Commercial API use under the applicable OpenAI business agreement and usage policies.

Mask screenshots and review the diff with existing local checks before accepting a patch. OpenAI documents endpoint-specific abuse-monitoring retention and application state. Verify project retention settings and endpoint eligibility before sending customer content.

Screenshots can disclose customer identifiers and browser session details. Generated edits can silently change application behavior outside the requested fix.

## Alternatives

- Rated alternative · [GPT-6.2 Sol](openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Lower reference cost · [GLM-5.3-Flash](z-ai-glm-5-3-flash.md) · $0.196 (S) · OpenRouter. Draft small implementation changes from an interface screenshot.
- Local option · [Kimi K3.1 Pro](kimi-k3-1-pro.md) · $2.04 (M) · OpenRouter. Trace a defect through a large repository and propose a coordinated patch.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://developers.openai.com/api/docs/models/gpt-5.4-mini)
- [openai.com/introducing-gpt-5-4-mini-and-nano](https://openai.com/index/introducing-gpt-5-4-mini-and-nano/)
- [developers.openai.com/pricing](https://developers.openai.com/api/docs/pricing)
- [developers.openai.com/deprecations](https://developers.openai.com/api/docs/deprecations)
- [developers.openai.com/changelog](https://developers.openai.com/api/docs/changelog)
- [openai.com/services-agreement](https://openai.com/policies/services-agreement/)
- [openai.com/usage-policies](https://openai.com/policies/usage-policies/)
- [developers.openai.com/your-data](https://developers.openai.com/api/docs/guides/your-data)
