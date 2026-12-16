# Claude Fable 5.2

[Catalog](../README.md) · [Reasoning and research](../README.md#reasoning-and-research) · [Tiers](../tiers.md) · [Top 5](../top-5.md#analysis-anthropic-claude-fable-5-2) · [Capabilities](../capabilities.md)

Anthropic · `anthropic-claude-fable-5-2` · Generally available · Cloud · Weights · proprietary

[Publisher documentation](https://platform.claude.com/docs/en/models/fable-5-2/overview) · [Independent evaluation](https://artificialanalysis.ai/models/claude-fable-5-2)

## Overview

Frontier candidate for difficult technical investigations where a reviewer can check intermediate evidence.

**Overall** S · 65 · **Coding** S · 58 · **Reference cost** $24 (XXL) · Anthropic

**Tags** complex reasoning, agentic coding, frontier, coding

## Best at

The launch evaluations support extended engineering work and investigations that combine evidence from multiple sources. The largest component score with Claude Code was Terminal-Bench 4.1 (64). Highest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Software Engineering (SWE) (92.7).

## Weak at

Default safety-monitoring obligations affect use with confidential inputs. Some requests can be refused or handled through a fallback. The smallest component score was FrontierCode-AA 2.0 (49). The tasks use different grading rules. Lowest [knowledge domain](https://artificialanalysis.ai/evaluations/omniscience) by net score · Business (57.1).

## Unreliable at

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Claude Fable 5.2 (Max, Default Fallback) · 79.1% correct. Among responses outside the correct set, 59.3% were wrong. That denominator also includes partial answers and abstentions.

**Failure scenario to test**

A refusal or fallback can leave one branch of an investigation unfinished.

## Recommended use cases

- Trace a billing discrepancy through three services
- Prepare a migration decision with evidence for each dependency
- Reconcile an incident timeline against logs and release history

## When to avoid

Do not use it as an unattended approval step. Record fallback and refusal outcomes before comparing completion rates.

## Validation guidance

Log which model handled each step and reopen every citation.

## Capabilities

**Inputs → outputs** text, image → text

**Context** 1,000,000 tokens · **Max output** 128,000 tokens

1M-token context window with up to 128,000 generated tokens. Reserve capacity for output, thinking, system instructions and tools.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://platform.claude.com/docs/en/models/fable-5-2/overview) |  |
| Inputs | Image input | [Supported](https://platform.claude.com/docs/en/models/fable-5-2/overview) |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | [Supported](https://platform.claude.com/docs/en/build-with-claude/pdf-support) | PDF |
| Outputs | Text output | [Supported](https://platform.claude.com/docs/en/models/fable-5-2/overview) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://platform.claude.com/docs/en/models/fable-5-2/overview) |  |
| Tasks | Mathematics | Undocumented |  |
| Tasks | Coding | [Supported](https://platform.claude.com/docs/en/models/fable-5-2/overview) |  |
| Tasks | Multilingual | [Supported](https://platform.claude.com/docs/en/build-with-claude/multilingual-support) |  |
| API features | Structured outputs | [Supported](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | Claude Messages API |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | [Supported](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | Claude Messages API |
| API features | Streaming | [Supported](https://platform.claude.com/docs/en/build-with-claude/streaming) |  |
| API features | Batch processing | [Supported](https://platform.claude.com/docs/en/models/fable-5-2/overview) |  |
| Tools | Web search | [Tool-based](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool) | Claude API. Check the tool version, beta access and cloud platform. |
| Tools | File search | Undocumented |  |
| Tools | Code execution | [Tool-based](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool) | Claude API. Check the tool version, beta access and cloud platform. |
| Tools | Computer use | [Tool-based](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) | Claude API. Check the tool version, beta access and cloud platform. |
| Tools | Agentic workflows | [Tool-based](https://platform.claude.com/docs/en/build-with-claude/tool-use/overview) |  |
| Tools | MCP | [Tool-based](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector) | Claude API. Check the tool version, beta access and cloud platform. |
| Tools | Subagents | Undocumented |  |
| Customization and access | Fine-tuning | Undocumented |  |
| Customization and access | Context caching | [Supported](https://platform.claude.com/docs/en/models/fable-5-2/overview) |  |
| Customization and access | Downloadable weights | Undocumented |  |
| Customization and access | Local inference | Undocumented |  |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · [65 points](https://artificialanalysis.ai/models/claude-fable-5-2) · Claude Fable 5.2 Max, Default Fallback · $26.54 per test task · 41.9 min/task · 291.73 s to first answer token
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · [58 points](https://artificialanalysis.ai/agents/coding-agents) · Claude Code · Claude Fable 5.2 (Xhigh, Default Fallback) · $15.47 per test task · 53.3 min/task · FrontierCode-AA 2.0 49 · Terminal-Bench 4.1 64 · SWE-Atlas-QnA-AA 62

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [FrontierCode 2.0](../benchmarks.md#benchmark-frontiercode-2-0):** 49.1 %. Tests whether a coding agent can produce a change an open-source maintainer would merge. Anthropic's release table reports agentic coding at xhigh effort. [Evidence](https://www.anthropic.com/claude/fable)
- **Source-reported — Fast mode output throughput:** 2.5 × upper bound. Anthropic advertises up to 2.5 times the standard output tokens per second on this separately priced service. Completion time also includes the prompt and external tool calls. [Evidence](https://platform.claude.com/docs/en/about-claude/pricing)

The coding score measures task success. The advertised Fast mode multiple does not specify end-to-end request latency.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · A verified per-release token total is unavailable in this edition of the published OpenRouter rankings. Check the linked public rankings for newer observations.
- **Access** · Anthropic (Claude API), Amazon Web Services (Amazon Bedrock (global cross-region)), Amazon Web Services (Amazon Bedrock (US cross-region)), Amazon Web Services (Claude Platform on AWS), Google Cloud (Google-managed Claude), Google Cloud (Anthropic-managed Claude), Microsoft Foundry (Anthropic-hosted), Microsoft Foundry (Anthropic-hosted Fast), OpenRouter API
- **Anthropic · Claude API:** `claude-fable-5-2` (snapshot). Listed for direct API access. Account limits, region and features depend on the provider contract. [Model](https://platform.claude.com/docs/en/models/fable-5-2/overview) · [Quickstart](https://platform.claude.com/docs/en/get-started). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Standard, uncached input and output on the direct API. Prompt cache writes/reads and batch processing have separate rates. US-only inference adds 10% where selected. Fast mode is $16 input and $80 output per million. [Pricing, 2026-12-14](https://platform.claude.com/docs/en/about-claude/pricing)
- **Amazon Web Services · Amazon Bedrock (global cross-region):** `global.anthropic.claude-fable-5-2` (versioned). Invoke the global profile through bedrock-runtime from a supported source region, including us-east-1 or eu-west-1. Global routing may process outside the source geography. Enable the required AWS review retention mode for standard access. [Model](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-fable-5-2.html) · [Quickstart](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-fable-5-2.html). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Standard on-demand global cross-region, uncached input and output, all context lengths. Cache reads and writes have separate rates. [Pricing, 2026-12-14](https://assets.claude.com/a04aca860a54b7323e33f449706e9b43680e1346.pdf#page=6)
- **Amazon Web Services · Amazon Bedrock (US cross-region):** `us.anthropic.claude-fable-5-2` (versioned). Invoke the US geographic profile through bedrock-runtime. The documented source regions include us-east-1 and us-west-2. Inference is routed within the US geography. Standard access requires AWS review retention mode. [Model](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-fable-5-2.html) · [Quickstart](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-fable-5-2.html). Input / output $8.8 / $44 per million tokens. Estimated input / output / overall: $17.6 (XL) / $8.8 (L) / $26.4 (XXL). Standard on-demand US geographic cross-region pricing, uncached input and output, all context lengths. Cache reads and writes have separate rates. [Pricing, 2026-12-14](https://assets.claude.com/a04aca860a54b7323e33f449706e9b43680e1346.pdf#page=6)
- **Amazon Web Services · Claude Platform on AWS:** `claude-fable-5-2` (versioned). Subscribe through AWS Marketplace and create a Claude workspace in a supported AWS region such as us-west-2. The workspace region controls the gateway. Inference geography is set separately. [Model](https://platform.claude.com/docs/en/build-with-claude/claude-platform-on-aws) · [Quickstart](https://platform.claude.com/docs/en/build-with-claude/claude-platform-on-aws). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Standard global uncached list rates. Anthropic converts charges to Claude Consumption Units at $0.01 each on the AWS bill. US-only inference adds 10%. Contract discounts and caching can change the charge. [Pricing, 2026-12-14](https://platform.claude.com/docs/en/about-claude/pricing)
- **Google Cloud · Google Cloud (Google-managed Claude):** `claude-fable-5-2` (versioned). Enable the partner model for a billed Google Cloud project and accept the Advanced AI Safety Addendum. Supported endpoints are global, US multi-region and EU multi-region. Default abuse-monitoring retention is up to 30 days. [Model](https://docs.cloud.google.com/gemini/platform/models/partner-models/claude/fable-5-2) · [Quickstart](https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/google-managed). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Global on-demand standard-speed rates, constant across the published context bands. US and EU multi-region standard rates are $8.80 input and $44 output. Fast mode doubles standard-speed rates. Cache, batch and tools have separate prices. [Pricing, 2026-12-14](https://cloud.google.com/model-garden/partner-models/pricing)
- **Google Cloud · Google Cloud (Anthropic-managed Claude):** `claude-fable-5-2` (versioned). Subscribe to Claude through Google Cloud Marketplace, enable the service and use the global location. Workspaces and inference geography are separate. US-only inference can be requested per call. [Model](https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/anthropic-managed) · [Quickstart](https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/anthropic-managed). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Standard global uncached Anthropic list rates. Usage is metered through Google Cloud Marketplace in $0.01 Claude Consumption Units. US-only inference adds 10%. Fast mode, cache and negotiated terms have separate pricing. [Pricing, 2026-12-14](https://platform.claude.com/docs/en/about-claude/pricing)
- **Microsoft · Microsoft Foundry (Anthropic-hosted):** `claude-fable-5-2` (versioned). Requires an eligible Azure Marketplace subscription and a Foundry resource in a supported deployment region. Select Anthropic infrastructure and Global Standard. Calls use the configured deployment name, which defaults to the model ID. [Model](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models) · [Quickstart](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-claude). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Global Standard uncached list rates. Anthropic converts usage to $0.01 Claude Consumption Units for Azure Marketplace billing. Cache and negotiated rates can differ. [Pricing, 2026-12-14](https://platform.claude.com/docs/en/about-claude/pricing)
- **Microsoft · Microsoft Foundry (Anthropic-hosted Fast):** `claude-fable-5-2-fast` (versioned). Deploy the separate Fast model on Anthropic infrastructure in a supported Foundry resource, using Global Standard. Invoke the configured deployment name. The speed option is selected by the deployment. [Model](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models) · [Quickstart](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-claude). Input / output $16 / $80 per million tokens. Estimated input / output / overall: $32 (XXL) / $16 (XL) / $48 (XXL). Fast-mode uncached global list rates, metered through Azure Marketplace in Claude Consumption Units. Cache and negotiated rates can differ. [Pricing, 2026-12-14](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2)
- **OpenRouter · OpenRouter API:** `anthropic/claude-fable-5.2` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,000,000 tokens. [Model](https://openrouter.ai/anthropic/claude-fable-5.2) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
  - Route context 1,000,000 tokens

## Hardware and local inference

- **Run locally:** No downloadable weights documented for this release.

## Security and licensing

[Anthropic Commercial Terms](https://www.anthropic.com/legal/commercial-terms). Commercial Claude API use under the applicable commercial agreement and usage policy.

Fable defaults to 30-day safety-monitoring retention. Verify eligibility and arrangements for Enterprise Frontier Safeguards or zero data retention under the customer's contract. Give external tool actions explicit authorization and retain references to the evidence a reviewer needs.

Fallback or refusal can change which tasks finish and must be captured in an evaluation. Long-running investigations may accumulate sensitive repository context.

## Alternatives

- Compare · [GPT-6.3 Astra](openai-gpt-6-3-astra.md) · $24 (XXL) · OpenAI. Synthesize a recording, screenshots and a change history into a diagnosis.
- Lower reference cost · [GPT-6.2 Sol](openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Local option · [gpt-oss-120b](openai-gpt-oss-120b.md) · $0.42 (S) · Oracle. Conduct local text reasoning and structured tool selection.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://platform.claude.com/docs/en/models/fable-5-2/overview)
- [platform.claude.com/pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- [www.anthropic.com/fable](https://www.anthropic.com/claude/fable)
- [platform.claude.com/model-ids-and-versions](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions)
- [www.anthropic.com/commercial-terms](https://www.anthropic.com/legal/commercial-terms)
- [www.anthropic.com/aup](https://www.anthropic.com/legal/aup)
- [privacy.claude.com/7996866-how-long-do-you-store-my-organization-s-data](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data)
