# Top 5 model selection guide

[Catalog](README.md) · [Tiers](tiers.md) · [Capabilities](capabilities.md)

[Overall](#overall) · [Software development](#coding) · [By use case](#use-case)

The first two lists rank distinct releases by published whole points. We keep the highest measured configuration per release. Equal points share rank. Lower measured cost per task breaks a tie at the cutoff, then the release ID. Multi-model routers are excluded. The third list gives editorial starting points.

Index costs and times describe the benchmark workload. The catalog estimate uses [1,000 short requests](README.md#expected-cost). A missing speed figure means the source gave no comparable measurement.

<a name="overall"></a>

## Top 5 · Overall

[Artificial Analysis Intelligence Index v5.0.2](https://artificialanalysis.ai/leaderboards/models) · [Method](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · 2026-12-16

| Rank | Analysis | Index | Environment | USD/task | Profile |
| --- | --- | --- | --- | --- | --- |
| 1 | [Read analysis](#analysis-anthropic-claude-fable-5-2) | 65 | Claude Fable 5.2 Max, Default Fallback | $26.54 | [Claude Fable 5.2](models/anthropic-claude-fable-5-2.md) |
| 2 | [Read analysis](#analysis-openai-gpt-6-3-astra) | 64 | GPT-6.3 Astra Max | $6.13 | [GPT-6.3 Astra](models/openai-gpt-6-3-astra.md) |
| 3 | [Read analysis](#analysis-google-gemini-4-neon) | 62 | Gemini 4 Neon Xhigh | $6.44 | [Gemini 4 Neon](models/google-gemini-4-neon.md) |
| 4 | [Read analysis](#analysis-google-gemini-4-carbon) | 60 | Gemini 4 Carbon High | $7.76 | [Gemini 4 Carbon](models/google-gemini-4-carbon.md) |
| 5 | [Read analysis](#analysis-anthropic-claude-opus-5-5) | 59 | Claude Opus 5.5 Max, Default Fallback | $10.04 | [Claude Opus 5.5](models/anthropic-claude-opus-5-5.md) |

<a name="coding"></a>

## Top 5 · Software development

[Artificial Analysis Coding Agent Index v2.1](https://artificialanalysis.ai/agents/coding-agents) · [Method](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) · 2026-12-16

The coding index combines repository implementation, terminal workflows and repository questions. Read the component scores below before choosing an agent for a specific ticket.

| Rank | Analysis | Index | Environment | USD/task | Profile |
| --- | --- | --- | --- | --- | --- |
| 1 | [Read analysis](#analysis-google-gemini-4-neon) | 59 | Antigravity CLI | $6.86 | [Gemini 4 Neon](models/google-gemini-4-neon.md) |
| 2 | [Read analysis](#analysis-anthropic-claude-fable-5-2) | 58 | Claude Code | $15.47 | [Claude Fable 5.2](models/anthropic-claude-fable-5-2.md) |
| 2 | [Read analysis](#analysis-anthropic-claude-opus-5-5) | 58 | Claude Code | $12.61 | [Claude Opus 5.5](models/anthropic-claude-opus-5-5.md) |
| 4 | [Read analysis](#analysis-anthropic-claude-sonnet-5-5) | 56 | Claude Code | $11.40 | [Claude Sonnet 5.5](models/anthropic-claude-sonnet-5-5.md) |
| 5 | [Read analysis](#analysis-openai-gpt-6-3-astra) | 55 | Codex | $6.20 | [GPT-6.3 Astra](models/openai-gpt-6-3-astra.md) |

[Gemini 4 Carbon](models/google-gemini-4-carbon.md) also scored 55 at $9.75 per task. [GPT-6.3 Astra](models/openai-gpt-6-3-astra.md) takes the cutoff at $6.20.

<a name="use-case"></a>

## Top 5 · By use case

| Task | Profile | Decision to test |
| --- | --- | --- |
| [Reasoning and research](#analysis-anthropic-claude-fable-5-2) | [Claude Fable 5.2](models/anthropic-claude-fable-5-2.md) | Reconcile conflicting engineering evidence across a long investigation. |
| [Coding and tool use](#analysis-openai-gpt-6-2-sol) | [GPT-6.2 Sol](models/openai-gpt-6-2-sol.md) | Implement and iterate on interactive browser prototypes. |
| [Document and visual analysis](#analysis-google-gemini-4-neon) | [Gemini 4 Neon](models/google-gemini-4-neon.md) | Connect tables, diagrams and recorded demonstrations across a large document set. |
| [Multilingual extraction and summarization](#analysis-anthropic-claude-sonnet-5-5) | [Claude Sonnet 5.5](models/anthropic-claude-sonnet-5-5.md) | Revise customer communications across languages and preserve the source intent. |
| [Low-cost, high-volume work](#analysis-anthropic-claude-haiku-5-5) | [Claude Haiku 5.5](models/anthropic-claude-haiku-5-5.md) | Classify incoming CRM records and extract compact fields at high volume. |

## Selection notes

Each profile below covers all lists in which it appears. The examples and checks are proposed trials. Validate them with representative inputs.

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · [Method](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · 2026-12-16

Net knowledge scores range from −100 to 100. Correct answers add credit and incorrect guesses lose credit. Abstention carries no penalty.

<a name="analysis-anthropic-claude-fable-5-2"></a>

### [Claude Fable 5.2](models/anthropic-claude-fable-5-2.md)

[Overall](#overall) · [Software development](#coding) · [By use case](#use-case)

Use the general leader for investigations where a missing dependency matters more than turnaround. Its Claude Code run also leads this shortlist on repository implementation.

The launch evaluations support extended engineering work and investigations that combine evidence from multiple sources.

**Tradeoffs**

Default safety-monitoring obligations affect use with confidential inputs. Some requests can be refused or handled through a fallback.

A refusal or fallback can leave one branch of an investigation unfinished. Log which model handled each step and reopen every citation.

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Claude Fable 5.2 (Max, Default Fallback) · 79.1% correct. Among responses outside the correct set, 59.3% were wrong. That denominator also includes partial answers and abstentions.

**Three practical trials**

- Trace a billing discrepancy through three services
- Prepare a migration decision with evidence for each dependency
- Reconcile an incident timeline against logs and release history

**Evidence and cost**

- Overall · [65 points](https://artificialanalysis.ai/models/claude-fable-5-2) · Claude Fable 5.2 Max, Default Fallback · $26.54 per test task · 41.9 min/task · 291.73 s to first answer token
- Coding · [58 points](https://artificialanalysis.ai/agents/coding-agents) · Claude Code · Claude Fable 5.2 (Xhigh, Default Fallback) · $15.47 per test task · 53.3 min/task · FrontierCode-AA 2.0 49 · Terminal-Bench 4.1 64 · SWE-Atlas-QnA-AA 62
- Reference workload · $24 (XXL) · Anthropic. [up to 2.5×](https://platform.claude.com/docs/en/about-claude/pricing) · Anthropic paid Fast mode vs. standard output throughput

**Compared with [GPT-6.3 Astra](models/openai-gpt-6-3-astra.md)**

Astra came within one general index point and used far fewer dollars per evaluated task. Fable earned more implementation points in the coding suite. Confirm that fallback handling is acceptable.

- Lower-cost trial · [GPT-6.2 Sol](models/openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Local trial · [gpt-oss-120b](models/openai-gpt-oss-120b.md). Conduct local text reasoning and structured tool selection.

Do not use it as an unattended approval step. Record fallback and refusal outcomes before comparing completion rates.

[Publisher documentation](https://platform.claude.com/docs/en/models/fable-5-2/overview) · [Independent evaluation](https://artificialanalysis.ai/models/claude-fable-5-2)


<a name="analysis-openai-gpt-6-3-astra"></a>

### [GPT-6.3 Astra](models/openai-gpt-6-3-astra.md)

[Overall](#overall) · [Software development](#coding)

Use Astra when an investigation needs audio, visual context and executable checks. Codex paired a strong terminal result with a shorter observed task time than the leading three coding runs.

Direct audio input, tool-assisted video inspection and persistent reasoning support investigations that span recordings and code.

**Tradeoffs**

High output prices and optional reasoning increase the cost of long deliberations. Video analysis relies on a tool.

A convincing root cause can depend on an invented detail or a missed audio cue. Replay the cited interval and reproduce the proposed fix in a test.

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · GPT-6.3 Astra (Max) · 65.4% correct. Among responses outside the correct set, 64.0% were wrong. That denominator also includes partial answers and abstentions.

**Three practical trials**

- Locate an intermittent UI failure from a recorded demo
- Migrate a parser and compare output against golden files
- Match spoken incident reports to deployment logs

**Evidence and cost**

- Overall · [64 points](https://artificialanalysis.ai/models/gpt-6-3-astra) · GPT-6.3 Astra Max · $6.13 per test task · 12.2 min/task · 127.92 s to first answer token
- Coding · [55 points](https://artificialanalysis.ai/agents/coding-agents) · Codex · GPT-6.3 Astra (Max) · $6.20 per test task · 22.7 min/task · FrontierCode-AA 2.0 45 · Terminal-Bench 4.1 66 · SWE-Atlas-QnA-AA 55
- Reference workload · $24 (XXL) · OpenAI. [25% increase](https://openai.com/index/introducing-gpt-6-3-astra/) · OpenAI serving speed, Standard and Fast tiers at launch

**Compared with [Claude Fable 5.2](models/anthropic-claude-fable-5-2.md)**

Fable has a higher implementation score. Astra finished general tasks faster in the observed setting. For factual recall, check the separate wrong-answer measure below before trusting an uncited answer.

- Lower-cost trial · [GPT-6.2 Sol](models/openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Local trial · [gpt-oss-120b](models/openai-gpt-oss-120b.md). Conduct local text reasoning and structured tool selection.

Avoid unattended factual reporting and workflows that require native video input without an inspection tool.

[Publisher documentation](https://developers.openai.com/api/docs/models/gpt-6.3-astra) · [Independent evaluation](https://artificialanalysis.ai/models/gpt-6-3-astra)


<a name="analysis-google-gemini-4-neon"></a>

### [Gemini 4 Neon](models/google-gemini-4-neon.md)

[Overall](#overall) · [Software development](#coding) · [By use case](#use-case)

Use Neon for cross-file work where repository understanding and visual evidence matter. It leads the measured single-model coding environments and has the highest repository Q&A score in that five.

Its multimedia inputs and unified long context support trials that require cross-references across files and timestamps.

**Tradeoffs**

Very long outputs compete with the prompt for the same context budget. Reasoning tokens also affect cost.

Figures from adjacent reporting periods can be joined incorrectly. Require a page, period and unit for every figure and recompute totals.

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Gemini 4 Neon (Xhigh) · 60.5% correct. Among responses outside the correct set, 14.4% were wrong. That denominator also includes partial answers and abstentions.

**Three practical trials**

- Reproduce a dashboard issue from a video and a repository
- Reconcile a quarterly deck with its underlying tables
- Trace a protocol change through diagrams, tests and client code

**Evidence and cost**

- Overall · [62 points](https://artificialanalysis.ai/models/gemini-4-neon) · Gemini 4 Neon Xhigh · $6.44 per test task · 20.7 min/task · 53.04 s to first answer token
- Coding · [59 points](https://artificialanalysis.ai/agents/coding-agents) · Antigravity CLI · Gemini 4 Neon (Xhigh) · $6.86 per test task · 30.5 min/task · FrontierCode-AA 2.0 43 · Terminal-Bench 4.1 65 · SWE-Atlas-QnA-AA 68
- Reference workload · $9 (L) · Google. No speed data

**Compared with [Gemini 4 Carbon](models/google-gemini-4-carbon.md)**

Carbon costs more for the reference workload and trails Neon on repository Q&A. They tie on the terminal component. Run both on long proofs before treating the coding result as decisive for mathematics.

- Lower-cost trial · [Gemini 4 Hydrogen](models/google-gemini-4-hydrogen.md) · $4.5 (L) · Google. Triage mixed-media reports and prepare a concise issue list.
- Local trial · [Gemma 4 12B IT](models/google-gemma-4-12b-it.md). Ground questions in images and short recordings with a unified checkpoint.

Avoid a single unreviewed pass when exact figures are spread across conflicting exhibits.

[Publisher documentation](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) · [Independent evaluation](https://artificialanalysis.ai/models/gemini-4-neon)


<a name="analysis-google-gemini-4-carbon"></a>

### [Gemini 4 Carbon](models/google-gemini-4-carbon.md)

[Overall](#overall)

Use Carbon for long reasoning tasks when an explicit derivation and a substantial answer budget are important. Its API offers long decode under a shared context budget.

Decompose a technical problem and carry a solution across a long derivation.

**Tradeoffs**

Long decode shares a token budget with input. A large prompt leaves less room for the derivation.

An early assumption can propagate through a long answer despite consistent notation. Solve a small instance independently and test boundary conditions.

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Gemini 4 Carbon (High) · 58.3% correct. Among responses outside the correct set, 11.4% were wrong. That denominator also includes partial answers and abstentions.

**Three practical trials**

- Check a numerical method against boundary cases
- Derive and test a scheduling algorithm
- Draft a formal specification from contradictory requirements

**Evidence and cost**

- Overall · [60 points](https://artificialanalysis.ai/models/gemini-4-carbon) · Gemini 4 Carbon High · $7.76 per test task · 26.1 min/task · 65.4 s to first answer token
- Coding · [55 points](https://artificialanalysis.ai/agents/coding-agents) · Antigravity CLI · Gemini 4 Carbon (High) · $9.75 per test task · 33.6 min/task · FrontierCode-AA 2.0 38 · Terminal-Bench 4.1 65 · SWE-Atlas-QnA-AA 64
- Reference workload · $12 (XL) · Google. No speed data

**Compared with [Gemini 4 Neon](models/google-gemini-4-neon.md)**

Neon leads on both measured indices and also costs less for the catalog workload. Test Carbon when your own math and science examples expose a specific advantage.

- Lower-cost trial · [Gemini 4 Hydrogen](models/google-gemini-4-hydrogen.md) · $4.5 (L) · Google. Triage mixed-media reports and prepare a concise issue list.
- Local trial · [Phi-4-reasoning-plus](models/phi-4-reasoning-plus.md). 14B dense reasoning model optimized for mathematics, with additional reinforcement learning compared with Phi-4-reasoning.

Avoid paying for long decode on short, deterministic transformations. Enforce an output budget and test the derivation independently.

[Publisher documentation](https://aistudio.google.com/docs/models/gemini-4-carbon) · [Independent evaluation](https://artificialanalysis.ai/models/gemini-4-carbon)


<a name="analysis-anthropic-claude-opus-5-5"></a>

### [Claude Opus 5.5](models/anthropic-claude-opus-5-5.md)

[Overall](#overall) · [Software development](#coding)

Use Opus to connect exhibits to a written analysis. Its strong repository Q&A result also makes it a candidate for reviewing changes across an unfamiliar codebase.

A published no-tools chart evaluation and a long context window support trials on multi-exhibit reports.

**Tradeoffs**

Chart labels, units and trend direction can be misread. Require source references and compare numerical claims against the exhibits.

Dual axes and changes of scale can reverse the apparent trend. Record the axis label and units before checking each trend against source data.

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Claude Opus 5.5 (Max, Default Fallback) · 65.5% correct. Among responses outside the correct set, 50.3% were wrong. That denominator also includes partial answers and abstentions.

**Three practical trials**

- Verify a claim against two differently scaled charts
- Explain a schema migration to reviewers
- Compare a proposed patch with its interface contract

**Evidence and cost**

- Overall · [59 points](https://artificialanalysis.ai/models/claude-opus-5-5) · Claude Opus 5.5 Max, Default Fallback · $10.04 per test task · 25.5 min/task · 393.44 s to first answer token
- Coding · [58 points](https://artificialanalysis.ai/agents/coding-agents) · Claude Code · Claude Opus 5.5 (Max, Default Fallback) · $12.61 per test task · 65.3 min/task · FrontierCode-AA 2.0 44 · Terminal-Bench 4.1 65 · SWE-Atlas-QnA-AA 66
- Reference workload · $12 (XL) · Anthropic. [up to 2.5×](https://platform.claude.com/docs/en/about-claude/pricing) · Anthropic paid Fast mode vs. standard output throughput

**Compared with [Claude Fable 5.2](models/anthropic-claude-fable-5-2.md)**

Fable earned more implementation points. Opus did better on repository questions and costs less for the fixed text workload. Their rounded coding scores tie.

- Lower-cost trial · [Claude Sonnet 5.5](models/anthropic-claude-sonnet-5-5.md) · $6 (L) · Anthropic. Revise customer communications across languages and preserve the source intent.
- Local trial · [Gemma 4 12B IT](models/google-gemma-4-12b-it.md). Ground questions in images and short recordings with a unified checkpoint.

Avoid automated sign-off on chart-derived numbers without independent extraction of the underlying data.

[Publisher documentation](https://platform.claude.com/docs/en/models/opus-5-5/overview) · [Independent evaluation](https://artificialanalysis.ai/models/claude-opus-5-5)


<a name="analysis-openai-gpt-6-2-sol"></a>

### [GPT-6.2 Sol](models/openai-gpt-6-2-sol.md)

[By use case](#use-case)

Choose Sol for iterative development when repeated tests and revisions dominate cost. Its Codex run used less than a dollar per task in the recorded configuration.

Blinded human preference data supports testing it on visual design and browser interactions.

**Tradeoffs**

Visual preference scores do not establish accessibility, functional correctness or support for a particular framework.

A polished screen can hide broken keyboard navigation or error recovery. Replay failed submissions and complete the workflow with the keyboard.

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · GPT-6.2 Sol (Max) · 61.6% correct. Among responses outside the correct set, 55.4% were wrong. That denominator also includes partial answers and abstentions.

**Three practical trials**

- Implement a settings page with keyboard navigation
- Turn a bug report into a failing regression test
- Refactor a component while preserving browser behavior

**Evidence and cost**

- Overall · [57 points](https://artificialanalysis.ai/models/gpt-6-2-sol) · GPT-6.2 Sol Max · $1.01 per test task · 9.8 min/task · 113.27 s to first answer token
- Coding · [50 points](https://artificialanalysis.ai/agents/coding-agents) · Codex · GPT-6.2 Sol (Xhigh) · $0.90 per test task · 12.6 min/task · FrontierCode-AA 2.0 40 · Terminal-Bench 4.1 58 · SWE-Atlas-QnA-AA 51
- Reference workload · $6 (L) · OpenAI. [up to 2.5×](https://developers.openai.com/api/docs/guides/fast-mode) · OpenAI Fast vs. Standard, advertised tier-wide ceiling

**Compared with [GPT-6.3 Astra](models/openai-gpt-6-3-astra.md)**

Astra scores higher on complex terminal work. Sol is a practical first pass for bounded tickets, with a failing test or unresolved design question as the escalation trigger.

- Lower-cost trial · [GPT-6 Luna](models/openai-gpt-6-luna.md) · $0.3 (S) · OpenAI. Batch short routing decisions and structured record extraction.
- Local trial · [Devstral Small 2 (24B Instruct 2512)](models/devstral-small-2.md). Specialized 24B model for working across an existing codebase.

Avoid accepting a generated UI on visual appearance alone. Test error states, refresh behavior and accessibility.

[Publisher documentation](https://developers.openai.com/api/docs/models/gpt-6.2-sol) · [Independent evaluation](https://artificialanalysis.ai/models/gpt-6-2-sol)


<a name="analysis-anthropic-claude-sonnet-5-5"></a>

### [Claude Sonnet 5.5](models/anthropic-claude-sonnet-5-5.md)

[Software development](#coding) · [By use case](#use-case)

Choose Sonnet for repeated multilingual revisions with source-aligned human review. The language evaluation measures relative performance across languages. It leaves Hungarian domain accuracy open.

Anthropic reports multilingual evaluation results. Use the matched language data to prioritize translation trials.

**Tradeoffs**

The cited task-completion benchmark covers Unity workflows. Hungarian and domain-specific translation accuracy require separate evaluation.

A translation can turn a tentative date into a firm commitment. Compare names, deadlines and modal verbs with a bilingual reviewer.

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Claude Sonnet 5.5 (Max, Default Fallback) · 51.5% correct. Among responses outside the correct set, 43.3% were wrong. That denominator also includes partial answers and abstentions.

**Three practical trials**

- Extract owners and due dates from multilingual notes
- Draft parallel customer messages from an approved fact sheet
- Review a localization patch for untranslated strings

**Evidence and cost**

- Overall · [55 points](https://artificialanalysis.ai/models/claude-sonnet-5-5) · Claude Sonnet 5.5 Max, Default Fallback · $10.02 per test task · 31.9 min/task · 271.33 s to first answer token
- Coding · [56 points](https://artificialanalysis.ai/agents/coding-agents) · Claude Code · Claude Sonnet 5.5 (Max, Default Fallback) · $11.40 per test task · 86.8 min/task · FrontierCode-AA 2.0 39 · Terminal-Bench 4.1 66 · SWE-Atlas-QnA-AA 64
- Reference workload · $6 (L) · Anthropic. [2.4×](https://www.anthropic.com/claude/sonnet) · Box workflow vs. Sonnet 5

**Compared with [Claude Opus 5.5](models/anthropic-claude-opus-5-5.md)**

Opus earned more repository implementation points. Sonnet matched or exceeded its terminal score at a lower reference price. Validate the target languages separately.

- Lower-cost trial · [Claude Haiku 5.5](models/anthropic-claude-haiku-5-5.md) · $0.3 (S) · Anthropic. Classify incoming CRM records and extract compact fields at high volume.
- Local trial · [Qwen2.5 7B Instruct](models/qwen-qwen2-5-7b-instruct.md). A general instruction model for short answers, structured text and code helpers.

Avoid unsupervised translation of commitments or locale-specific terms that change an obligation.

[Publisher documentation](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) · [Independent evaluation](https://artificialanalysis.ai/models/claude-sonnet-5-5)


<a name="analysis-anthropic-claude-haiku-5-5"></a>

### [Claude Haiku 5.5](models/anthropic-claude-haiku-5-5.md)

[By use case](#use-case)

Choose Haiku for frequent classification and extraction with explicit rejection rules. The reference workload is inexpensive, and the publisher describes routing and extraction as target tasks.

Published customer trials cover CRM tasks and latency-sensitive agent turns, a useful starting point for replaying internal cases.

**Tradeoffs**

The tokenizer and long-input price step can change actual cost substantially for large legacy prompts.

A near-match on a customer name can select the wrong account. Require exact account IDs and send ambiguous matches to review.

[AA-Omniscience v1.1](https://artificialanalysis.ai/evaluations/omniscience) · Claude Haiku 5.5 (Max) · 34.7% correct. Among responses outside the correct set, 34.2% were wrong. That denominator also includes partial answers and abstentions.

**Three practical trials**

- Route support tickets to one of eight queues
- Extract invoice identifiers and flag blanks
- Separate duplicates from similar customer requests

**Evidence and cost**

- Overall · [37 points](https://artificialanalysis.ai/models/claude-haiku-5-5) · Claude Haiku 5.5 Max · $1.87 per test task · 14.8 min/task · 193.63 s to first answer token
- Coding · [30 points](https://artificialanalysis.ai/agents/coding-agents) · Claude Code · Claude Haiku 5.5 (Max) · $2.25 per test task · 77.4 min/task · FrontierCode-AA 2.0 23 · Terminal-Bench 4.1 32 · SWE-Atlas-QnA-AA 34
- Reference workload · $0.3 (S) · Anthropic. [up to 2.5×](https://www.anthropic.com/claude/haiku) · per agent turn vs. Asana’s undisclosed production model

**Compared with [GPT-6 Luna](models/openai-gpt-6-luna.md)**

Luna has the same reference price on the listed direct routes. Compare both on rare labels and the proportion of records requiring correction. The general index alone cannot decide a routing workload.

- Lower-cost trial · [Solar Mini 4.5](models/upstage-solar-mini-4-5.md) · $0.084 (S) · OpenRouter. Route short English requests to a bounded set of tools.
- Local trial · [Granite 4.0 H Tiny](models/granite-4-0-h-tiny.md). 7B instruction model combining attention, state-space layers and sparse experts, with about 1B active parameters.

Avoid automatic customer merges or consequential routing when multiple records match the same name.

[Publisher documentation](https://platform.claude.com/docs/en/models/haiku-5-5/overview) · [Independent evaluation](https://artificialanalysis.ai/models/claude-haiku-5-5)
