# Gemini 4 Carbon

[Catalog](../README.md) · [Reasoning and research](../README.md#reasoning-and-research) · [Tiers](../tiers.md) · [Top 5](../top-5.md#analysis-google-gemini-4-carbon) · [Capabilities](../capabilities.md)

Google · `google-gemini-4-carbon` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://aistudio.google.com/docs/models/gemini-4-carbon) · [Independent evaluation](https://artificialanalysis.ai/models/gemini-4-carbon)

## Overview

Independent evaluation configuration · Gemini 4 Carbon High. The first listed API identifier is gemini-4-carbon.

**Overall** S · 60 · **Coding** S · 55 · **Reference cost** $12 (XL) · Google

**Tags** reasoning, image input, audio input, video input, PDF input, tool use, coding

## Best at

Decompose a technical problem and carry a solution across a long derivation. The largest component score with Antigravity CLI was Terminal-Bench 4.1 (65). Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (76.5).

## Weak at

Long decode shares a token budget with input. A large prompt leaves less room for the derivation. The smallest component score was FrontierCode-AA 2.0 (38). The tasks use different grading rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Health (41.8).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Gemini 4 Carbon (High) · 58.3% correct. Among responses outside the correct set, 11.4% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

An early assumption can propagate through a long answer despite consistent notation.

## Recommended use cases

- Check a numerical method against boundary cases
- Derive and test a scheduling algorithm
- Draft a formal specification from contradictory requirements

## When to avoid

Avoid paying for long decode on short, deterministic transformations. Enforce an output budget and test the derivation independently.

## Validation guidance

Solve a small instance independently and test boundary conditions.

## Capabilities

**Inputs → outputs** text, image, audio, video, PDF → text

**Context** 1,048,576 tokens · **Max output** 65,536 tokens

Synchronous default maximum output is 65,536 tokens. Long decode can use up to the shared 1,048,576-token window.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://aistudio.google.com/docs/models/gemini-4-carbon) |  |
| Inputs | Image input | [Supported](https://aistudio.google.com/docs/models/gemini-4-carbon) |  |
| Inputs | Audio input | [Supported](https://aistudio.google.com/docs/models/gemini-4-carbon) |  |
| Inputs | Video input | [Supported](https://aistudio.google.com/docs/models/gemini-4-carbon) |  |
| Inputs | Document input | [Supported](https://aistudio.google.com/docs/models/gemini-4-carbon) |  |
| Outputs | Text output | [Supported](https://aistudio.google.com/docs/models/gemini-4-carbon) |  |
| Outputs | Image output | [Unsupported](https://aistudio.google.com/docs/models/gemini-4-carbon) |  |
| Outputs | Audio output | [Unsupported](https://aistudio.google.com/docs/models/gemini-4-carbon) |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://aistudio.google.com/docs/models/gemini-4-carbon) |  |
| Tasks | Mathematics | [Supported](https://aistudio.google.com/docs/models/gemini-4-carbon) |  |
| Tasks | Coding | [Supported](https://aistudio.google.com/docs/models/gemini-4-carbon) |  |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | [Supported](https://aistudio.google.com/docs/models/gemini-4-carbon) |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://aistudio.google.com/docs/models/gemini-4-carbon) |  |
| API features | Streaming | Undocumented |  |
| API features | Batch processing | [Supported](https://aistudio.google.com/docs/models/gemini-4-carbon) |  |
| Tools | Web search | [Tool-based](https://aistudio.google.com/docs/models/gemini-4-carbon) | Gemini API tools |
| Tools | File search | [Tool-based](https://aistudio.google.com/docs/models/gemini-4-carbon) | Gemini API tools |
| Tools | Code execution | [Tool-based](https://aistudio.google.com/docs/models/gemini-4-carbon) | Gemini API tools |
| Tools | Computer use | [Tool-based](https://aistudio.google.com/docs/models/gemini-4-carbon) | Gemini API tools |
| Tools | Agentic workflows | [Supported](https://aistudio.google.com/docs/models/gemini-4-carbon) |  |
| Tools | MCP | Undocumented |  |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | [Limited](https://aistudio.google.com/docs/models/gemini-4-carbon) | Implicit cache only |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [60 points](https://artificialanalysis.ai/models/gemini-4-carbon) · Gemini 4 Carbon High · $7.76 per test task · 26.1 min/task · 65.4 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [55 points](https://artificialanalysis.ai/agents/coding-agents) · Antigravity CLI · Gemini 4 Carbon (High) · $9.75 per test task · 33.6 min/task · FrontierCode-AA 2.0 38 · Terminal-Bench 4.1 65 · SWE-Atlas-QnA-AA 64

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)


The index combines multiple tasks. Evaluate the intended use case separately.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · No matching usage sample was recorded for this edition.
- **Access** · Google API, OpenRouter API
- **Google · Google API:** `gemini-4-carbon` (versioned). Check project and region eligibility with the publisher. [Model](https://aistudio.google.com/docs/models/gemini-4-carbon) · [Quickstart](https://ai.google.dev/gemini-api/docs/quickstart). Input / output $4 / $20 per million tokens. Estimated input / output / overall: $8 (L) / $4 (L) / $12 (XL). Standard paid tier. Output includes thinking. Grounding and caching can change the invoice. [Pricing, 2026-12-16](https://aistudio.google.com/docs/pricing)
  - Route context 1,048,576 tokens · output limit 65,536
- **OpenRouter · OpenRouter API:** `google/gemini-4-carbon` (alias). Confirm the upstream provider and data terms before sending content. [Model](https://openrouter.ai/google/gemini-4-carbon) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $4 / $20 per million tokens. Estimated input / output / overall: $8 (L) / $4 (L) / $12 (XL). Listed rates for uncached text. Upstream selection, reasoning, tools and cache use can change charges. [Pricing, 2026-12-16](https://openrouter.ai/api/v1/models)
  - Route context 1,048,576 tokens · output limit 943,718

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[Gemini API Additional Terms of Service](https://ai.google.dev/gemini-api/terms). Commercial paid-service access subject to Gemini API and Google APIs terms, regional availability and use restrictions.

Check upstream retention and region before transmitting private inputs.

## Alternatives

- Compare · [Gemini 4 Neon](google-gemini-4-neon.md) · $9 (L) · Google. Connect tables, diagrams and recorded demonstrations across a large document set.
- Higher overall score · [Claude Fable 5.2](anthropic-claude-fable-5-2.md) · $24 (XXL) · Anthropic. Reconcile conflicting engineering evidence across a long investigation.
- Lower reference cost · [Gemini 4 Hydrogen](google-gemini-4-hydrogen.md) · $4.5 (L) · Google. Triage mixed-media reports and prepare a concise issue list.
- Local option · [Phi-4-reasoning-plus](phi-4-reasoning-plus.md) · Local compute unpriced. 14B dense reasoning model optimized for mathematics, with additional reinforcement learning compared with Phi-4-reasoning.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://aistudio.google.com/docs/models/gemini-4-carbon)
- [artificialanalysis.ai/gemini-4-carbon](https://artificialanalysis.ai/models/gemini-4-carbon)
- [openrouter.ai/gemini-4-carbon](https://openrouter.ai/google/gemini-4-carbon)
- [deepmind.google/gemini-4-carbon](https://deepmind.google/models/model-cards/gemini-4-carbon/)
