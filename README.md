# Q Solutions LLM Catalog

Use [catalog.json](catalog.json) to filter releases in code. Each release has one primary task and searchable secondary tags. The same release can have several hosting providers. The catalog maintainer checks the public sources. Evaluate shortlisted releases on your own workload before adopting them.

Start with constraints that can rule out a model: where data may go, license terms, required input formats, context length, tool or output requirements, and hardware or API budget. Then compare two or three eligible releases on the same examples. Version the prompt and model configuration, evaluate with synthetic data, keep sensitive inputs out of traces, and require human approval for consequential actions.

## Contents

- [Overview](#at-a-glance)
- [Browse by task](#grouped-comparisons)
- [Worked examples](#three-selection-examples)
  - [Hungarian journal extraction](#extracting-facts-from-private-hungarian-journal-entries)
  - [Code review with 16 GB of VRAM](#reviewing-code-on-a-workstation-with-16-gb-of-vram)
  - [High-volume document summarization](#summarizing-a-high-volume-of-documents-through-an-api)
- [Use the catalog in code](#use-the-catalog-in-code)
  - [Providers and context windows](#providers-and-context-windows)
  - [Interpreting popularity](#interpreting-popularity)
  - [Reading the evidence](#reading-the-evidence)
- [Expected cost](#expected-cost)
- [Updating an entry](#updating-an-entry)
- [Benchmark guide](benchmarks.md) · [Find a benchmark by task](benchmarks.md#find-a-benchmark)
- [Local runtime guide](local-runtimes.md)

<!-- BEGIN MODEL TABLES -->

## At a glance

USD estimates cover 1,000 requests totaling 2 million input and 200,000 output tokens. See the [S–XXL bands](#expected-cost). The total names the first documented provider with complete rates. Popularity uses 30-day Hugging Face downloads or OpenRouter tokens for Dec 7–13, 2026 UTC. Profiles give measurement details and per-provider input and output costs.

| Release | Primary task | Providers and access | Context (tokens) | Overall cost | Popularity signal |
| --- | --- | --- | ---: | --- | --- |
| [Claude Fable 5.2](#model-anthropic-claude-fable-5-2) | Reasoning and research | Anthropic API, Amazon Web Services API, Google Cloud API, Microsoft API, OpenRouter API | 1M | $24 (XXL) · Anthropic | Usage unknown |
| [DeepSeek V4 Pro (0813)](#model-deepseek-v4-pro-0813) | Reasoning and research | DeepSeek API, Ollama Cloud, Hugging Face weights, [Local setup](local-runtimes.md#model-deepseek-v4-pro-0813) | 1M | $3.432 (L) · DeepSeek | 40K downloads |
| [GPT-6.3 Astra](#model-openai-gpt-6-3-astra) | Reasoning and research | OpenAI API, OpenRouter API | 1.05M | $24 (XXL) · OpenAI | 229B tokens |
| [Mistral Small 4](#model-mistral-small-4) | Reasoning and research | Mistral AI API, Hugging Face weights, [Ollama (local, community)](https://ollama.com/frob/mistral-small-4:119b) · Minimum unverified, [Local setup](local-runtimes.md#model-mistral-small-4) | 256k | $0.42 (S) · Mistral AI | 46K downloads |
| [Phi-4-reasoning-plus](#model-phi-4-reasoning-plus) | Reasoning and research | Hugging Face weights, [Ollama (local)](https://ollama.com/library/phi4-reasoning:14b-plus-q4_K_M) · Minimum unverified, [Local setup](local-runtimes.md#model-phi-4-reasoning-plus) | 32k | Local compute unpriced | 10.3K downloads |
| [gpt-oss-120b](#model-openai-gpt-oss-120b) | Reasoning and research | Oracle (OCI Generative AI), Groq API, Ollama Cloud, Hugging Face weights, [Ollama (local)](https://ollama.com/library/gpt-oss:120b) · 80 GB VRAM documented fit, [Local setup](local-runtimes.md#model-openai-gpt-oss-120b) | 128k | $0.42 (S) · Oracle | 1.8M downloads |
| [gpt-oss-20b](#model-openai-gpt-oss-20b) | Reasoning and research | Oracle (OCI Generative AI), Groq API, Ollama Cloud, Hugging Face weights, [Ollama (local)](https://ollama.com/library/gpt-oss:20b) · 16 GB memory guidance, [Local setup](local-runtimes.md#model-openai-gpt-oss-20b) | 128k | $0.2 (S) · Oracle | 5.49M downloads |
| [Devstral Small 2 (24B Instruct 2512)](#model-devstral-small-2) | Coding and tool use | Hugging Face weights, [Ollama (local)](https://ollama.com/library/devstral-small-2:24b-instruct-2512-q4_K_M) · Minimum unverified, [Local setup](local-runtimes.md#model-devstral-small-2) | 256k | Local compute unpriced | 17.3K downloads |
| [GPT-5.4 mini](#model-openai-gpt-5-4-mini) | Coding and tool use | OpenAI API, OpenRouter API | 400k | $2.4 (M) · OpenAI | Usage unknown |
| [GPT-6.2 Sol](#model-openai-gpt-6-2-sol) | Coding and tool use | OpenAI API, OpenRouter API | 1.05M | $6 (L) · OpenAI | 2.66T tokens |
| [Qwen2.5 Coder 7B Instruct](#model-qwen-qwen2-5-coder-7b-instruct) | Coding and tool use | Hugging Face weights, [Ollama (local)](https://ollama.com/library/qwen2.5-coder:7b-instruct) · Minimum unverified, [Local setup](local-runtimes.md#model-qwen-qwen2-5-coder-7b-instruct) | 128k | Local compute unpriced | 1.22M downloads |
| [Claude Opus 5.5](#model-anthropic-claude-opus-5-5) | Document and visual analysis | Anthropic API, OpenRouter API | 1M | $12 (XL) · Anthropic | 11.6T tokens |
| [Command A Vision (July 2025)](#model-cohere-command-a-vision-07-2025) | Document and visual analysis | Cohere API, Oracle (OCI Generative AI), Hugging Face weights, [Local setup](local-runtimes.md#model-cohere-command-a-vision-07-2025) | 125k | Unpublished | 15.6K downloads |
| [Gemini 3.8 Flash](#model-google-gemini-3-8-flash) | Document and visual analysis | Google API, OpenRouter API | 1M | $2.25 (M) · Google | Usage unknown |
| [Gemini 4 Neon](#model-google-gemini-4-neon) | Document and visual analysis | Google API, OpenRouter API | 1M | $9 (L) · Google | 3.35T tokens |
| [Gemma 3 4B IT](#model-google-gemma-3-4b-it) | Document and visual analysis | Hugging Face weights, [Ollama (local)](https://ollama.com/library/gemma3:4b-it-q4_K_M) · Minimum unverified, [Local setup](local-runtimes.md#model-google-gemma-3-4b-it) | 128k | Local compute unpriced | 905K downloads |
| [Gemma 4 12B IT](#model-google-gemma-4-12b-it) | Document and visual analysis | Hugging Face weights, [Ollama (local)](https://ollama.com/library/gemma4:12b-it-q4_K_M) · Minimum unverified, [Local setup](local-runtimes.md#model-google-gemma-4-12b-it) | 256k | Local compute unpriced | 1.38M downloads |
| [Qwen3.5 9B](#model-qwen-qwen3-5-9b) | Document and visual analysis | Hugging Face weights, [Ollama (local)](https://ollama.com/library/qwen3.5:9b) · Minimum unverified, [Local setup](local-runtimes.md#model-qwen-qwen3-5-9b) | 256k | Local compute unpriced | 4.42M downloads |
| [Claude Sonnet 5.5](#model-anthropic-claude-sonnet-5-5) | Multilingual extraction and summarization | Anthropic API, OpenRouter API | 1M | $6 (L) · Anthropic | 3.27T tokens |
| [Command A (March 2025)](#model-cohere-command-a-03-2025) | Multilingual extraction and summarization | Cohere API, Oracle (OCI Generative AI), Hugging Face weights, [Ollama (local)](https://ollama.com/library/command-a:111b-03-2025-q4_K_M) · Minimum unverified, [Local setup](local-runtimes.md#model-cohere-command-a-03-2025) | 250k | $7 (L) · Cohere | 1.89K downloads |
| [Llama 3.2 3B Instruct](#model-meta-llama-llama-3-2-3b-instruct) | Multilingual extraction and summarization | Hugging Face weights, [Ollama (local)](https://ollama.com/library/llama3.2:3b-instruct-q4_K_M) · Minimum unverified, [Local setup](local-runtimes.md#model-meta-llama-llama-3-2-3b-instruct) | 128k | Local compute unpriced | 576K downloads |
| [Llama 3.3 70B Instruct](#model-meta-llama-llama-3-3-70b-instruct) | Multilingual extraction and summarization | Groq API, Hugging Face weights, [Ollama (local)](https://ollama.com/library/llama3.3:70b-instruct-q4_K_M) · Minimum unverified, [Local setup](local-runtimes.md#model-meta-llama-llama-3-3-70b-instruct) | 128k | Unpublished | 366K downloads |
| [Mistral Large 4](#model-mistral-large-4) | Multilingual extraction and summarization | Mistral AI API, Ollama Cloud, Hugging Face weights, [Ollama (local, community)](https://ollama.com/orcarouter/Mistral-Large-4-1T-A52B:mix-256g) · 256 GB RAM documented fit, [Local setup](local-runtimes.md#model-mistral-large-4) | 1M | $1.82 (M) · Mistral AI | 331K downloads |
| [Claude Haiku 5.5](#model-anthropic-claude-haiku-5-5) | Low-cost, high-volume work | Anthropic API, OpenRouter API | 1M | $0.3 (S) · Anthropic | 3.5T tokens |
| [DeepSeek V4.1 Flash (1017)](#model-deepseek-v4-1-flash-1017) | Low-cost, high-volume work | DeepSeek API, Ollama Cloud, Hugging Face weights, [Ollama (local)](https://ollama.com/library/deepseek-v4.1-flash:763b-a16b-1017-mxfp8) · Minimum unverified, [Local setup](local-runtimes.md#model-deepseek-v4-1-flash-1017) | 1M | $0.84 (S) · DeepSeek | 509K downloads |
| [GPT-6 Luna](#model-openai-gpt-6-luna) | Low-cost, high-volume work | OpenAI API, OpenRouter API | 1.05M | $0.3 (S) · OpenAI | 8.4T tokens |
| [Gemma 4 E2B IT](#model-google-gemma-4-e2b-it) | Low-cost, high-volume work | Hugging Face weights, [Ollama (local)](https://ollama.com/library/gemma4:e2b-it-q4_K_M) · Minimum unverified, [Local setup](local-runtimes.md#model-google-gemma-4-e2b-it) | 128k | Local compute unpriced | 2.58M downloads |
| [Granite 4.0 H Tiny](#model-granite-4-0-h-tiny) | Low-cost, high-volume work | IBM API, Hugging Face weights, [Ollama (local)](https://ollama.com/library/granite4:tiny-h) · Minimum unverified, [Local setup](local-runtimes.md#model-granite-4-0-h-tiny) | 128k | Unpublished | 50.4K downloads |
| [Ministral 3 8B Instruct](#model-ministral-3-8b-instruct) | Low-cost, high-volume work | Mistral AI API, Hugging Face weights, [Ollama (local)](https://ollama.com/library/ministral-3:8b-instruct-2512-q4_K_M) · Minimum unverified, [Local setup](local-runtimes.md#model-ministral-3-8b-instruct) | 256k | $0.33 (S) · Mistral AI | 57K downloads |
| [Qwen2.5 7B Instruct](#model-qwen-qwen2-5-7b-instruct) | Low-cost, high-volume work | Hugging Face weights, [Ollama (local)](https://ollama.com/library/qwen2.5:7b-instruct) · Minimum unverified, [Local setup](local-runtimes.md#model-qwen-qwen2-5-7b-instruct) | 128k | Local compute unpriced | 4.95M downloads |

[Back to contents](#contents)

## Grouped comparisons

- [Reasoning and research](#reasoning-and-research)
- [Coding and tool use](#coding-and-tool-use)
- [Document and visual analysis](#document-and-visual-analysis)
- [Multilingual extraction and summarization](#multilingual-extraction-and-summarization)
- [Low-cost, high-volume work](#low-cost-high-volume-work)

Each row shows up to two quality scores in catalog order. Select a benchmark name for its definition, strengths, and limitations, or select the score for the original result. Compare scores from the same benchmark and version. Speed shows output tokens per second when available, followed in priority by time to first token and relative speedups. Cost covers the [same 1,000 requests](#expected-cost) as the overview. The speed measurement and price can use different providers or service tiers.

### Reasoning and research

| Release | Why shortlist it | Main constraint | Benchmarks | Speed | Cost |
| --- | --- | --- | --- | --- | --- |
| [Claude Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/overview) | The launch results support trials on long, multi-step engineering and knowledge-work tasks. | Default safety-monitoring obligations affect use with confidential inputs. Some requests can be refused or handled through a fallback. | [FrontierCode 2.0](benchmarks.md#benchmark-frontiercode-2-0) [49.1%](https://www.anthropic.com/claude/fable) | [up to 2.5×](https://platform.claude.com/docs/en/about-claude/pricing) · Anthropic paid Fast mode vs. standard output throughput | $24 (XXL) · Anthropic |
| [DeepSeek V4 Pro (0813)](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) | Published results distinguish performance with tools from unaided answers. Lower reasoning settings can reduce work on straightforward requests. | The hosted ID can move to another checkpoint. Serving the published weights needs multiple high-memory accelerators. | [Humanity’s Last Exam](benchmarks.md#benchmark-hle) [42.7%](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813)<br>[Terminal-Bench 2.1](benchmarks.md#benchmark-terminal-bench-2-1) [87.9%](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) | No speed data | $3.432 (L) · DeepSeek |
| [Phi-4-reasoning-plus](https://huggingface.co/microsoft/Phi-4-reasoning-plus) | A locally runnable baseline for structured quantitative problems, with separate AIME and science evaluations. | Publisher scope emphasizes math reasoning and primarily English use. Longer generations reduce responsiveness and can exhaust the output budget. | [AIME 2025](benchmarks.md#benchmark-aime-2025) [78%](https://huggingface.co/microsoft/Phi-4-reasoning-plus)<br>[GPQA Diamond](benchmarks.md#benchmark-gpqa-diamond) [68.9%](https://huggingface.co/microsoft/Phi-4-reasoning-plus) | No speed data | Local compute unpriced |
| [Mistral Small 4](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | Can share a deployment across structured visual extraction and tasks that benefit from deeper reasoning. | The full checkpoint exceeds ordinary workstation memory even though only a fraction of its experts run per token. | [AA Long Context Reasoning](benchmarks.md#benchmark-aa-long-context-reasoning) [0.72 score (0–1)](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | [3×](https://mistral.ai/news/mistral-small-4/) · request throughput vs. Mistral Small 3, throughput-optimized setup | $0.42 (S) · Mistral AI |
| [GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | Accepts text, images and audio. Multi-step reasoning can help reconcile conflicting evidence before an analyst reviews the result. | High output prices and optional reasoning increase the cost of long deliberations. Video analysis relies on a tool. | [Terminal-Bench 4.1](benchmarks.md#benchmark-terminal-bench-4-1) [67.3%](https://openai.com/index/introducing-gpt-6-3-astra/) | [25% increase](https://openai.com/index/introducing-gpt-6-3-astra/) · OpenAI serving speed, Standard and Fast tiers at launch | $24 (XXL) · OpenAI |
| [gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b) | Compare harder reasoning or code-review tasks when a dedicated accelerator is available. | Reasoning tokens consume the generation budget. Native Harmony formatting and compatible quantization kernels matter. | [AIME 2025 accuracy](benchmarks.md#benchmark-aime-2025) [92.5%](https://arxiv.org/html/2508.10925v1) | [261.95 tokens/s](https://docs.oracle.com/en-us/iaas/Content/generative-ai/benchmark-openai-gpt-oss-120b.htm) · Oracle dedicated, two H100s, concurrency 1 | $0.42 (S) · Oracle |
| [gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b) | Candidate for locally checking structured technical answers and code explanations. | Reasoning tokens consume the generation budget. Native Harmony formatting and compatible quantization kernels matter. | [AIME 2025 accuracy](benchmarks.md#benchmark-aime-2025) [91.7%](https://arxiv.org/html/2508.10925v1) | [1000 tokens/s](https://console.groq.com/docs/models) · Groq advertised output speed | $0.2 (S) · Oracle |

<a name="model-anthropic-claude-fable-5-2"></a>

<details>
<summary>Claude Fable 5.2 — release details</summary>

Frontier candidate for difficult technical investigations where a reviewer can check intermediate evidence.

- **Catalog ID:** `anthropic-claude-fable-5-2` · **Developer:** Anthropic · **Tags:** complex reasoning, agentic coding, frontier, coding
- **Inputs → outputs:** text, image → text
- **Context:** 1,000,000 tokens. 1M-token context window with up to 128,000 generated tokens. Reserve capacity for output, thinking, system instructions and tools.
- **License:** [Anthropic Commercial Terms](https://www.anthropic.com/legal/commercial-terms). Commercial Claude API use under the applicable commercial agreement and usage policy.
- **Popularity signal:** Usage unknown. A verified per-release token total is unavailable in this edition of the published OpenRouter rankings. Check the linked public rankings for newer observations. [OpenRouter, 2026-12-14](https://openrouter.ai/rankings?view=week)
- **Anthropic · Claude API:** `claude-fable-5-2` (snapshot). Listed for direct API access. Account limits, region and features depend on the provider contract. [Model](https://platform.claude.com/docs/en/models/fable-5-2/overview) · [Quickstart](https://platform.claude.com/docs/en/get-started). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Standard, uncached input and output on the direct API. Prompt cache writes/reads and batch processing have separate rates. US-only inference adds 10% where selected. Fast mode is $16 input and $80 output per million. [Pricing, 2026-12-14](https://platform.claude.com/docs/en/about-claude/pricing)
- **Amazon Web Services · Amazon Bedrock (global cross-region):** `global.anthropic.claude-fable-5-2` (versioned). Invoke the global profile through bedrock-runtime from a supported source region, including us-east-1 or eu-west-1. Global routing may process outside the source geography. Enable the required AWS review retention mode for standard access. [Model](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-fable-5-2.html) · [Quickstart](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-fable-5-2.html). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Standard on-demand global cross-region, uncached input and output, all context lengths. Cache reads and writes have separate rates. [Pricing, 2026-12-14](https://assets.claude.com/a04aca860a54b7323e33f449706e9b43680e1346.pdf#page=6)
- **Amazon Web Services · Amazon Bedrock (US cross-region):** `us.anthropic.claude-fable-5-2` (versioned). Invoke the US geographic profile through bedrock-runtime. The documented source regions include us-east-1 and us-west-2. Inference is routed within the US geography. Standard access requires AWS review retention mode. [Model](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-fable-5-2.html) · [Quickstart](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-anthropic-claude-fable-5-2.html). Input / output $8.8 / $44 per million tokens. Estimated input / output / overall: $17.6 (XL) / $8.8 (L) / $26.4 (XXL). Standard on-demand US geographic cross-region pricing, uncached input and output, all context lengths. Cache reads and writes have separate rates. [Pricing, 2026-12-14](https://assets.claude.com/a04aca860a54b7323e33f449706e9b43680e1346.pdf#page=6)
- **Amazon Web Services · Claude Platform on AWS:** `claude-fable-5-2` (versioned). Subscribe through AWS Marketplace and create a Claude workspace in a supported AWS region such as us-west-2. The workspace region controls the gateway. Inference geography is set separately. [Model](https://platform.claude.com/docs/en/build-with-claude/claude-platform-on-aws) · [Quickstart](https://platform.claude.com/docs/en/build-with-claude/claude-platform-on-aws). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Standard global uncached list rates. Anthropic converts charges to Claude Consumption Units at $0.01 each on the AWS bill. US-only inference adds 10%. Contract discounts and caching can change the charge. [Pricing, 2026-12-14](https://platform.claude.com/docs/en/about-claude/pricing)
- **Google Cloud · Google Cloud (Google-managed Claude):** `claude-fable-5-2` (versioned). Enable the partner model for a billed Google Cloud project and accept the Advanced AI Safety Addendum. Supported endpoints are global, US multi-region and EU multi-region. Default abuse-monitoring retention is up to 30 days. [Model](https://docs.cloud.google.com/gemini/platform/models/partner-models/claude/fable-5-2) · [Quickstart](https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/google-managed). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Global on-demand standard-speed rates, constant across the published context bands. US and EU multi-region standard rates are $8.80 input and $44 output. Fast mode doubles standard-speed rates. Cache, batch and tools have separate prices. [Pricing, 2026-12-14](https://cloud.google.com/model-garden/partner-models/pricing)
- **Google Cloud · Google Cloud (Anthropic-managed Claude):** `claude-fable-5-2` (versioned). Subscribe to Claude through Google Cloud Marketplace, enable the service and use the global location. Workspaces and inference geography are separate. US-only inference can be requested per call. [Model](https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/anthropic-managed) · [Quickstart](https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/anthropic-managed). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Standard global uncached Anthropic list rates. Usage is metered through Google Cloud Marketplace in $0.01 Claude Consumption Units. US-only inference adds 10%. Fast mode, cache and negotiated terms have separate pricing. [Pricing, 2026-12-14](https://platform.claude.com/docs/en/about-claude/pricing)
- **Microsoft · Microsoft Foundry (Anthropic-hosted):** `claude-fable-5-2` (versioned). Requires an eligible Azure Marketplace subscription and a Foundry resource in a supported deployment region. Select Anthropic infrastructure and Global Standard. Calls use the configured deployment name, which defaults to the model ID. [Model](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models) · [Quickstart](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-claude). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Global Standard uncached list rates. Anthropic converts usage to $0.01 Claude Consumption Units for Azure Marketplace billing. Cache and negotiated rates can differ. [Pricing, 2026-12-14](https://platform.claude.com/docs/en/about-claude/pricing)
- **Microsoft · Microsoft Foundry (Anthropic-hosted Fast):** `claude-fable-5-2-fast` (versioned). Deploy the separate Fast model on Anthropic infrastructure in a supported Foundry resource, using Global Standard. Invoke the configured deployment name. The speed option is selected by the deployment. [Model](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models) · [Quickstart](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-claude). Input / output $16 / $80 per million tokens. Estimated input / output / overall: $32 (XXL) / $16 (XL) / $48 (XXL). Fast-mode uncached global list rates, metered through Azure Marketplace in Claude Consumption Units. Cache and negotiated rates can differ. [Pricing, 2026-12-14](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2)
- **OpenRouter · OpenRouter API:** `anthropic/claude-fable-5.2` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,000,000 tokens. [Model](https://openrouter.ai/anthropic/claude-fable-5.2) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
- **Run locally:** No downloadable weights documented for this release.
- **Source-reported — [FrontierCode 2.0](benchmarks.md#benchmark-frontiercode-2-0):** 49.1 %. Tests whether a coding agent can produce a change an open-source maintainer would merge. Anthropic's release table reports agentic coding at xhigh effort. [Evidence](https://www.anthropic.com/claude/fable)
- **Source-reported — Fast mode output throughput:** 2.5 × upper bound. Anthropic advertises up to 2.5 times the standard output tokens per second on this separately priced service. Completion time also includes the prompt and external tool calls. [Evidence](https://platform.claude.com/docs/en/about-claude/pricing)
- **Interpreting performance:** The coding score measures task success. The advertised Fast mode multiple does not specify end-to-end request latency.
- **Risks:** Fallback or refusal can change which tasks finish and must be captured in an evaluation. Long-running investigations may accumulate sensitive repository context.
- **Security and data handling:** Fable defaults to 30-day safety-monitoring retention. Verify eligibility and arrangements for Enterprise Frontier Safeguards or zero data retention under the customer's contract. Give external tool actions explicit authorization and retain references to the evidence a reviewer needs.
- **Sources checked 2026-12-14:** [platform.claude.com/overview](https://platform.claude.com/docs/en/models/fable-5-2/overview) · [platform.claude.com/pricing](https://platform.claude.com/docs/en/about-claude/pricing) · [www.anthropic.com/fable](https://www.anthropic.com/claude/fable) · [platform.claude.com/model-ids-and-versions](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions) · [www.anthropic.com/commercial-terms](https://www.anthropic.com/legal/commercial-terms) · [www.anthropic.com/aup](https://www.anthropic.com/legal/aup) · [privacy.claude.com/7996866-how-long-do-you-store-my-organization-s-data](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data)

</details>

<a name="model-deepseek-v4-pro-0813"></a>

<details>
<summary>DeepSeek V4 Pro (0813) — release details</summary>

Text model with adjustable reasoning effort for long technical decisions and code-heavy tasks.

- **Catalog ID:** `deepseek-v4-pro-0813` · **Developer:** DeepSeek · **Tags:** long context, reasoning, code, mixture of experts, coding
- **Inputs → outputs:** text → text
- **Context:** 1,048,576 tokens. Publishes 1M context; configuration has 1048576 positions. Direct API documents a maximum 384K output within that window.
- **License:** [MIT](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813). Commercial use permitted under the MIT license. Retain the copyright and license notice.
- **Popularity signal:** 40,012 downloads (rolling 30 days). Download events on the August 13 Pro checkpoint. Requests to the moving hosted API alias and downloads of other Pro revisions are outside this count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V4-Pro-0813)
- **Ollama Cloud:** `ollama run deepseek-v4-pro:0813-cloud`. [Ollama tag](https://ollama.com/library/deepseek-v4-pro:0813-cloud)
- **DeepSeek · DeepSeek API:** `deepseek-v4-pro` (alias). Documented hosted alias. Reconfirm which checkpoint it serves before comparing outcomes. [Model](https://api-docs.deepseek.com/quick_start/pricing/) · [Quickstart](https://api-docs.deepseek.com/). Input / output $1.32 / $3.96 per million tokens. Estimated input / output / overall: $2.64 (M) / $0.792 (S) / $3.432 (L). Peak UTC windows are weekdays 01:00–04:00 and 06:00–10:00, excluding Chinese public holidays. Displayed rates are peak cache-miss input and output, in USD per million. Off-peak rates are $0.66/$1.98. Peak/off-peak cache-hit input costs $0.044/$0.022. [Pricing, 2026-12-14](https://api-docs.deepseek.com/quick_start/pricing/)
- **Ollama · Ollama Cloud:** `deepseek-v4-pro:0813-cloud` (versioned). Use the documented tag through the signed-in Ollama client or its local HTTP API. The request runs in Ollama Cloud. [Model](https://ollama.com/library/deepseek-v4-pro:0813-cloud) · [Quickstart](https://docs.ollama.com/cloud). Input / output $1.32 / $3.96 per million tokens. Estimated input / output / overall: $2.64 (M) / $0.792 (S) / $3.432 (L). Standard pay-as-you-go USD per million uncached input and output tokens. Plan credits may apply. Off-peak rates are half the displayed price; check Ollama’s UTC schedule. [Pricing, 2026-12-14](https://ollama.com/pricing)
- **Run locally:** [`deepseek-ai/DeepSeek-V4-Pro-0813`](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) · [Runtime instructions](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4-Pro). vLLM or SGLang
- **Local options:** [vLLM](local-runtimes.md#vllm), [SGLang](local-runtimes.md#sglang). [Local setup index](local-runtimes.md#model-deepseek-v4-pro-0813)
- **Hardware:** artifact 892.74 GB (Mixed-precision released checkpoint including quantized experts). 66 model shards total 892.74 GB. DeepSeek provides a four-GB300 single-node example, and vLLM documents alternative multi-accelerator configurations. Cache and runtime allocations add to the model shards. [Hardware source](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813)
- **Source-reported — [Humanity’s Last Exam](benchmarks.md#benchmark-hle):** 42.7 %. Tests whether a model can answer expert-written questions across academic fields, including questions with images. DeepSeek 0813 publisher comparison, no tools. The same row reports 60.0 with tools. [Evidence](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813)
- **Source-reported — [Terminal-Bench 2.1](benchmarks.md#benchmark-terminal-bench-2-1):** 87.9 %. Tests whether an agent can finish multi-step tasks in a terminal environment. DeepSeek Harness minimal mode, maximum reasoning effort, temperature 1.0 and top-p 0.95 for public coding-agent tasks. [Evidence](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813)
- **Interpreting performance:** Compare the same harness, sampling and tool allowance. A long reasoning run can increase latency even at a low token rate.
- **Risks:** A model with high benchmark scores can still produce unsupported source references. Hosted prices depend on time and cache status.
- **Security and data handling:** Review the hosted provider’s data terms before entering restricted material. Run tools with scoped identities and require approval for externally visible writes.
- **Sources checked 2026-12-14:** [huggingface.co/DeepSeek-V4-Pro-0813](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) · [huggingface.co/72e1d3230f6c080a530b0a1d46f8eb4602340597](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813/tree/72e1d3230f6c080a530b0a1d46f8eb4602340597) · [recipes.vllm.ai/DeepSeek-V4-Pro](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4-Pro) · [api-docs.deepseek.com/pricing](https://api-docs.deepseek.com/quick_start/pricing/) · [api-docs.deepseek.com/documentation](https://api-docs.deepseek.com/) · [huggingface.co/config.json](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813/raw/main/config.json)

</details>

<a name="model-phi-4-reasoning-plus"></a>

<details>
<summary>Phi-4-reasoning-plus — release details</summary>

14B dense reasoning model optimized for mathematics, with additional reinforcement learning compared with Phi-4-reasoning.

- **Catalog ID:** `phi-4-reasoning-plus` · **Developer:** Microsoft · **Tags:** compact, mathematics, offline inference, text
- **Inputs → outputs:** text → text
- **Context:** 32,768 tokens. Default context is 32768 positions. Microsoft describes 64K as an experiment; it is outside this catalog baseline.
- **License:** [MIT](https://huggingface.co/microsoft/Phi-4-reasoning-plus). Commercial use permitted under the MIT license. Retain the copyright and license notice.
- **Popularity signal:** 10,265 downloads (rolling 30 days). Download events on Microsoft’s original Plus checkpoint. Its ONNX release and the separate Phi-4-reasoning model each have a different counter. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/microsoft/Phi-4-reasoning-plus)
- **Ollama (local):** `ollama run phi4-reasoning:14b-plus-q4_K_M`. 11 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/phi4-reasoning:14b-plus-q4_K_M)
- **Expected cost:** No verified metered API price. Local compute, power and infrastructure costs depend on the deployment.
- **Run locally:** [`microsoft/Phi-4-reasoning-plus`](https://huggingface.co/microsoft/Phi-4-reasoning-plus) · [Runtime instructions](https://huggingface.co/microsoft/Phi-4-reasoning-plus). Transformers; separate Microsoft ONNX builds also exist
- **Local options:** [Transformers](local-runtimes.md#hugging-face-transformers), [LM Studio](https://lmstudio.ai/models/microsoft/phi-4-reasoning-plus). [Local setup index](local-runtimes.md#model-phi-4-reasoning-plus)
- **Hardware:** artifact 29.32 GB, VRAM 37 GB (BF16, 4,096 tokens). Six BF16 model shards total 29.32 GB. A single-stream 4K planning estimate rounds 1.25 × shard bytes up to 37 GB for cache, workspace and allocator overhead. This is an unmeasured starting budget, not a fit guarantee. [Hardware source](https://huggingface.co/microsoft/Phi-4-reasoning-plus)
- **Source-reported — [AIME 2025](benchmarks.md#benchmark-aime-2025):** 78 %. Tests multi-step mathematical problem solving using the 2025 American Invitational Mathematics Examination. Microsoft release comparison, Phi-4-reasoning-plus row, open-source Eureka and internal evaluation suite. [Evidence](https://huggingface.co/microsoft/Phi-4-reasoning-plus)
- **Source-reported — [GPQA Diamond](benchmarks.md#benchmark-gpqa-diamond):** 68.9 %. Tests specialist science reasoning on 198 selected graduate-level biology, chemistry, and physics questions. Same published model comparison on graduate-level science questions. [Evidence](https://huggingface.co/microsoft/Phi-4-reasoning-plus)
- **Interpreting performance:** Microsoft reports roughly 50% more generated tokens on average than Phi-4-reasoning. The comparison offers no absolute tokens-per-second guarantee.
- **Risks:** Long reasoning text is unsuitable for raw logging of private prompts. General conversational or multilingual quality needs independent testing.
- **Security and data handling:** Validate numeric answers against deterministic checks where possible. Limit access to sensitive inputs and avoid recording generated reasoning in traces.
- **Sources checked 2026-12-14:** [huggingface.co/Phi-4-reasoning-plus](https://huggingface.co/microsoft/Phi-4-reasoning-plus) · [huggingface.co/69baf8528e1bcf05f475034d9e5dd32875ed125f](https://huggingface.co/microsoft/Phi-4-reasoning-plus/tree/69baf8528e1bcf05f475034d9e5dd32875ed125f) · [huggingface.co/config.json](https://huggingface.co/microsoft/Phi-4-reasoning-plus/raw/main/config.json) · [huggingface.co/Phi-4-reasoning-plus-onnx](https://huggingface.co/microsoft/Phi-4-reasoning-plus-onnx)

</details>

<a name="model-mistral-small-4"></a>

<details>
<summary>Mistral Small 4 — release details</summary>

119B mixture-of-experts checkpoint that allows fast responses or extended reasoning per request.

- **Catalog ID:** `mistral-small-4` · **Developer:** Mistral AI · **Tags:** hybrid reasoning, vision, tool calling, mixture of experts, tool use
- **Inputs → outputs:** text, image → text
- **Context:** 262,144 tokens. Publisher advertises 256K. Its vLLM example explicitly sets max-model-len to 262144.
- **License:** [Apache-2.0](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603). Commercial use permitted under Apache 2.0. Preserve applicable license and notice obligations when distributing.
- **Popularity signal:** 45,989 downloads (rolling 30 days). Download events for Mistral’s Small 4 checkpoint. La Plateforme usage and third-party quantization repositories are outside this count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/mistralai/Mistral-Small-4-119B-2603)
- **Ollama (local):** `ollama run frob/mistral-small-4:119b`. 75 GB download. Minimum unverified. Community package by `frob`. Community Q4_K_M conversion of Mistral Small 4 119B 2603 through Unsloth GGUF. The package maintainer lists vision support as a work in progress. [Ollama tag](https://ollama.com/frob/mistral-small-4:119b)
- **Mistral AI · La Plateforme API:** `mistral-small-2603` (versioned). La Plateforme chat completions with an API key. [Model](https://docs.mistral.ai/models/model-cards/mistral-small-4-0-26-03) · [Quickstart](https://docs.mistral.ai/inference/quickstarts/send-your-first-request). Input / output $0.15 / $0.6 per million tokens. Estimated input / output / overall: $0.3 (S) / $0.12 (S) / $0.42 (S). Standard USD API prices per million uncached input and output tokens. Rates exclude optional tools. [Pricing, 2026-12-14](https://docs.mistral.ai/inference/pricing)
- **Run locally:** [`mistralai/Mistral-Small-4-119B-2603`](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) · [Runtime instructions](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603). vLLM or SGLang
- **Local options:** [vLLM](local-runtimes.md#vllm), [SGLang](local-runtimes.md#sglang), [LM Studio](https://lmstudio.ai/models/mistralai/mistral-small-4). [Local setup index](local-runtimes.md#model-mistral-small-4)
- **Hardware:** artifact 120.92 GB (FP8 checkpoint). 120.92 GB covers three model shards. Mistral lists alternatives including four H100s or two H200s. Published minimums do not state a concurrency or per-device memory variant. [Hardware source](https://mistral.ai/news/mistral-small-4/)
- **Source-reported — [AA Long Context Reasoning](benchmarks.md#benchmark-aa-long-context-reasoning):** 0.72 score (0–1). Tests questions that require combining evidence from across long documents. Publisher reports the reasoning-enabled checkpoint and approximately 1,600 output characters in this comparison. [Evidence](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603)
- **Source-reported — Request throughput vs Mistral Small 3:** 3 times baseline. Publisher claim for its throughput-optimized serving setup, separate from the latency-optimized experiment. Absolute throughput, batch size and hardware for this comparison were not specified. [Evidence](https://mistral.ai/news/mistral-small-4/)
- **Interpreting performance:** Run both reasoning settings on the same fixtures and track output length, time to first token and completed-task latency.
- **Risks:** High reasoning effort may consume a larger output budget. Untrusted instructions can be embedded in screenshots and documents.
- **Security and data handling:** Keep tool calls behind application authorization. Validate fields against a schema before saving extracted records.
- **Sources checked 2026-12-14:** [huggingface.co/Mistral-Small-4-119B-2603](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) · [huggingface.co/7ecb947bde3885a67436a956c76681660eb32456](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603/tree/7ecb947bde3885a67436a956c76681660eb32456) · [mistral.ai/mistral-small-4](https://mistral.ai/news/mistral-small-4/) · [docs.mistral.ai/mistral-small-4-0-26-03](https://docs.mistral.ai/models/model-cards/mistral-small-4-0-26-03) · [docs.mistral.ai/send-your-first-request](https://docs.mistral.ai/inference/quickstarts/send-your-first-request) · [docs.mistral.ai/pricing](https://docs.mistral.ai/inference/pricing) · [ollama.com/mistral-small-4:119b](https://ollama.com/frob/mistral-small-4:119b) · [huggingface.co/Mistral-Small-4-119B-2603-GGUF](https://huggingface.co/unsloth/Mistral-Small-4-119B-2603-GGUF)

</details>

<a name="model-openai-gpt-6-3-astra"></a>

<details>
<summary>GPT-6.3 Astra — release details</summary>

Flagship reasoning candidate for synthesizing evidence from several sources and explaining a difficult decision.

- **Catalog ID:** `openai-gpt-6-3-astra` · **Developer:** OpenAI · **Tags:** complex reasoning, audio input, tool use
- **Inputs → outputs:** text, image, audio → text
- **Context:** 1,050,000 tokens. 1,050,000 total tokens, with separate ceilings of 922,000 input and 128,000 output. Leave space for tools and reasoning.
- **License:** [OpenAI Services Agreement](https://openai.com/policies/services-agreement/). Commercial API use under the applicable OpenAI business agreement and usage policies.
- **Popularity signal:** 229,000,000,000 tokens (2026-12-07 through 2026-12-13 UTC (inclusive)). OpenRouter’s New and Trending table reports 229 billion tokens, rounded. The model launched December 11 and contributes only three days to this week. [OpenRouter, 2026-12-14](https://openrouter.ai/rankings?view=week)
- **OpenAI · OpenAI API:** `gpt-6.3-astra` (versioned). OpenAI announced direct API access on December 11, 2026. Fast is a separate service tier. [Model](https://developers.openai.com/api/docs/models/gpt-6.3-astra) · [Quickstart](https://developers.openai.com/api/docs/quickstart). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Standard processing, uncached text input and generated text output. Requests exceeding 272,000 input tokens are priced at twice the input rate and 1.5 times the output rate across the entire request. Cached inputs and alternative service tiers have separate prices. [Pricing, 2026-12-14](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
- **OpenRouter · OpenRouter API:** `openai/gpt-6.3-astra` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,050,000 tokens. [Model](https://openrouter.ai/openai/gpt-6.3-astra) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $8 / $40 per million tokens. Estimated input / output / overall: $16 (XL) / $8 (L) / $24 (XXL). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
- **Run locally:** No downloadable weights documented for this release.
- **Source-reported — [Terminal-Bench 4.1](benchmarks.md#benchmark-terminal-bench-4-1):** 67.3 %. Tests agent performance on the 4-series terminal tasks using revised task verifiers. OpenAI launch evaluation of agentic terminal tasks. The score reflects the benchmark environment and model configuration. [Evidence](https://openai.com/index/introducing-gpt-6-3-astra/)
- **Source-reported — API serving-speed improvement:** 25 %. OpenAI's launch announcement reports the serving-speed increase for Standard and Fast. It gives no absolute tokens per second or request-latency percentile. [Evidence](https://openai.com/index/introducing-gpt-6-3-astra/)
- **Interpreting performance:** The task-completion score and the serving-speed change measure different properties. Determine application response time with representative prompts.
- **Risks:** Reasoning over mixed evidence can produce a plausible but ungrounded conclusion. User recordings can contain identifiers and third-party voices.
- **Security and data handling:** Obtain a lawful basis before transmitting recordings and remove unnecessary identifiers. OpenAI documents endpoint-specific abuse-monitoring retention and application state. Verify project retention settings and endpoint eligibility before sending customer content.
- **Sources checked 2026-12-14:** [developers.openai.com/gpt-6.3-astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra) · [openai.com/introducing-gpt-6-3-astra](https://openai.com/index/introducing-gpt-6-3-astra/) · [developers.openai.com/pricing](https://developers.openai.com/api/docs/pricing) · [developers.openai.com/changelog](https://developers.openai.com/api/docs/changelog) · [openai.com/services-agreement](https://openai.com/policies/services-agreement/) · [openai.com/usage-policies](https://openai.com/policies/usage-policies/) · [developers.openai.com/your-data](https://developers.openai.com/api/docs/guides/your-data)

</details>

<a name="model-openai-gpt-oss-120b"></a>

<details>
<summary>gpt-oss-120b — release details</summary>

A sparse text model for multi-step reasoning, code analysis and structured tool suggestions.

- **Catalog ID:** `openai-gpt-oss-120b` · **Developer:** OpenAI · **Tags:** reasoning, coding, self-hosted
- **Inputs → outputs:** text → text
- **Context:** 131,072 tokens. Upstream configuration permits 131,072 tokens shared by prompt and generation. Hosted route caps can differ.
- **License:** [Apache-2.0](https://huggingface.co/openai/gpt-oss-120b). Commercial use is permitted subject to the Apache 2.0 license, including applicable redistribution and notice requirements.
- **Popularity signal:** 1,798,950 downloads (rolling 30 days). Measures downloads from the 120B checkpoint repository. Hosted reasoning traffic and downloads of mirrors are outside the count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/openai/gpt-oss-120b)
- **Ollama (local):** `ollama run gpt-oss:120b`. 65 GB download. 80 GB VRAM documented fit. Ollama documents MXFP4 fitting on one 80 GB GPU. The context length and concurrency for that fit are unspecified. [Ollama tag](https://ollama.com/library/gpt-oss:120b)
- **Ollama Cloud:** `ollama run gpt-oss:120b-cloud`. [Ollama tag](https://ollama.com/library/gpt-oss:120b-cloud)
- **Oracle · OCI Generative AI:** `openai.gpt-oss-120b` (versioned). OCI-hosted on-demand access in supported regions. Region, access mode, service limits and IAM apply; OCI documents a 128,000-token endpoint limit. [Model](https://docs.oracle.com/en-us/iaas/Content/generative-ai/openai-gpt-oss-120b.htm) · [Quickstart](https://docs.oracle.com/en-us/iaas/Content/generative-ai/chat-completions-api.htm). Input / output $0.15 / $0.6 per million tokens. Estimated input / output / overall: $0.3 (S) / $0.12 (S) / $0.42 (S). US public pay-as-you-go token SKU, input and output priced separately. Dedicated clusters use hourly pricing. Validate regional terms before budgeting. [Pricing, 2026-12-14](https://www.oracle.com/pl/a/ocom/docs/corporate/pricing/oracle-paas-and-iaas-global-price-list.pdf#page=12)
- **Groq · GroqCloud API:** `openai/gpt-oss-120b` (versioned). Listed for production on GroqCloud. Developer-plan limits and organization access apply. [Model](https://console.groq.com/docs/models) · [Quickstart](https://console.groq.com/docs/quickstart). Input / output $0.33 / $0.71 per million tokens. Estimated input / output / overall: $0.66 (S) / $0.142 (S) / $0.802 (S). Standard uncached text input and generated output in USD per million tokens. Cached input has a separate rate. [Pricing, 2026-12-14](https://console.groq.com/docs/models)
- **Ollama · Ollama Cloud:** `gpt-oss:120b-cloud` (versioned). Use the documented tag through the signed-in Ollama client or its local HTTP API. The request runs in Ollama Cloud. [Model](https://ollama.com/library/gpt-oss:120b-cloud) · [Quickstart](https://docs.ollama.com/cloud). Input / output $0.15 / $0.6 per million tokens. Estimated input / output / overall: $0.3 (S) / $0.12 (S) / $0.42 (S). Standard pay-as-you-go USD per million uncached input and output tokens. Plan credits may apply. [Pricing, 2026-12-14](https://ollama.com/pricing)
- **Run locally:** [`openai/gpt-oss-120b`](https://huggingface.co/openai/gpt-oss-120b) · [Runtime instructions](https://developers.openai.com/cookbook/articles/gpt-oss/run-transformers). Transformers with MXFP4-compatible kernels; Harmony chat template
- **Local options:** [Transformers](local-runtimes.md#hugging-face-transformers), [LM Studio](https://lmstudio.ai/models/openai/gpt-oss-120b). [Local setup index](local-runtimes.md#model-openai-gpt-oss-120b)
- **Hardware:** artifact 65.249 GB, VRAM 80 GB (MXFP4 expert weights, remaining tensors at higher precision). OpenAI cites single-80-GB-GPU operation. The Transformers guide also describes a 60 GB or larger compatible setup. Peak usage depends on KV cache and context. Download is the decimal sum of 15 publisher safetensors shards. [Hardware source](https://openai.com/index/introducing-gpt-oss/)
- **Source-reported — [AIME 2025 accuracy](benchmarks.md#benchmark-aime-2025):** 92.5 %. Tests multi-step mathematical problem solving using the 2025 American Invitational Mathematics Examination. OpenAI model card Table 3. High reasoning effort, no tools; publisher benchmark, no local reproduction. [Evidence](https://arxiv.org/html/2508.10925v1)
- **Source-reported — Token-level inference speed:** 261.95 tokens/s. Oracle dedicated OAI_H100_X2 (two H100s), concurrency 1; synthetic variable-length generation with mean 480 input and 300 output tokens (standard deviations 240 and 150). [Evidence](https://docs.oracle.com/en-us/iaas/Content/generative-ai/benchmark-openai-gpt-oss-120b.htm)
- **Interpreting performance:** The Oracle speed measures a dedicated cluster; it cannot predict on-demand or local performance.
- **Risks:** A plausible step-by-step explanation can conceal factual or code errors. Long answers at high reasoning effort increase latency and token cost.
- **Security and data handling:** Keep the analysis channel out of user responses and sensitive traces. Validate structured tool arguments and require approval before consequential actions.
- **Sources checked 2026-12-14:** [huggingface.co/gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b) · [arxiv.org/2508.10925v1](https://arxiv.org/html/2508.10925v1) · [developers.openai.com/run-transformers](https://developers.openai.com/cookbook/articles/gpt-oss/run-transformers) · [huggingface.co/main](https://huggingface.co/openai/gpt-oss-120b/tree/main) · [openai.com/introducing-gpt-oss](https://openai.com/index/introducing-gpt-oss/) · [www.oracle.com/oracle-paas-and-iaas-global-price-list.pdf](https://www.oracle.com/pl/a/ocom/docs/corporate/pricing/oracle-paas-and-iaas-global-price-list.pdf#page=12) · [console.groq.com/models](https://console.groq.com/docs/models) · [docs.oracle.com/openai-gpt-oss-120b.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/openai-gpt-oss-120b.htm) · [docs.oracle.com/benchmark-openai-gpt-oss-120b.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/benchmark-openai-gpt-oss-120b.htm) · [docs.oracle.com/chat-completions-api.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/chat-completions-api.htm) · [console.groq.com/quickstart](https://console.groq.com/docs/quickstart)

</details>

<a name="model-openai-gpt-oss-20b"></a>

<details>
<summary>gpt-oss-20b — release details</summary>

A compact sparse reasoning model with configurable reasoning effort and native low-precision expert weights.

- **Catalog ID:** `openai-gpt-oss-20b` · **Developer:** OpenAI · **Tags:** reasoning, coding, self-hosted, consumer-gpu
- **Inputs → outputs:** text → text
- **Context:** 131,072 tokens. Upstream configuration permits 131,072 tokens shared by prompt and generation. Hosted route caps can differ.
- **License:** [Apache-2.0](https://huggingface.co/openai/gpt-oss-20b). Commercial use is permitted subject to the Apache 2.0 license, including applicable redistribution and notice requirements.
- **Popularity signal:** 5,486,988 downloads (rolling 30 days). Signals interest in downloading the smaller reasoning checkpoint. Separate quantization repositories and hosted inference are outside the count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/openai/gpt-oss-20b)
- **Ollama (local):** `ollama run gpt-oss:20b`. 14 GB download. 16 GB memory guidance. Ollama describes systems with 16 GB of memory for the MXFP4 model. It gives no separate VRAM, context length, or concurrency requirement. [Ollama tag](https://ollama.com/library/gpt-oss:20b)
- **Ollama Cloud:** `ollama run gpt-oss:20b-cloud`. [Ollama tag](https://ollama.com/library/gpt-oss:20b-cloud)
- **Oracle · OCI Generative AI:** `openai.gpt-oss-20b` (versioned). OCI-hosted on-demand access in supported regions. Region, access mode, service limits and IAM apply; OCI documents a 128,000-token endpoint limit. [Model](https://docs.oracle.com/en-us/iaas/Content/generative-ai/openai-gpt-oss-20b.htm) · [Quickstart](https://docs.oracle.com/en-us/iaas/Content/generative-ai/chat-completions-api.htm). Input / output $0.07 / $0.3 per million tokens. Estimated input / output / overall: $0.14 (S) / $0.06 (S) / $0.2 (S). US public pay-as-you-go token SKU, input and output priced separately. Dedicated clusters use hourly pricing. Validate regional terms before budgeting. [Pricing, 2026-12-14](https://www.oracle.com/pl/a/ocom/docs/corporate/pricing/oracle-paas-and-iaas-global-price-list.pdf#page=12)
- **Groq · GroqCloud API:** `openai/gpt-oss-20b` (versioned). Listed for production on GroqCloud. Developer-plan limits and organization access apply. [Model](https://console.groq.com/docs/models) · [Quickstart](https://console.groq.com/docs/quickstart). Input / output $0.17 / $0.36 per million tokens. Estimated input / output / overall: $0.34 (S) / $0.072 (S) / $0.412 (S). Standard uncached text input and generated output in USD per million tokens. Cached input has a separate rate. [Pricing, 2026-12-14](https://console.groq.com/docs/models)
- **Ollama · Ollama Cloud:** `gpt-oss:20b-cloud` (versioned). Use the documented tag through the signed-in Ollama client or its local HTTP API. The request runs in Ollama Cloud. [Model](https://ollama.com/library/gpt-oss:20b-cloud) · [Quickstart](https://docs.ollama.com/cloud). Input / output $0.07 / $0.3 per million tokens. Estimated input / output / overall: $0.14 (S) / $0.06 (S) / $0.2 (S). Standard pay-as-you-go USD per million uncached input and output tokens. Plan credits may apply. [Pricing, 2026-12-14](https://ollama.com/pricing)
- **Run locally:** [`openai/gpt-oss-20b`](https://huggingface.co/openai/gpt-oss-20b) · [Runtime instructions](https://developers.openai.com/cookbook/articles/gpt-oss/run-transformers). Transformers with MXFP4-compatible kernels; Harmony chat template
- **Local options:** [Transformers](local-runtimes.md#hugging-face-transformers), [LM Studio](https://lmstudio.ai/models/openai/gpt-oss-20b). [Local setup index](local-runtimes.md#model-openai-gpt-oss-20b)
- **Hardware:** artifact 13.761 GB, VRAM 16 GB (MXFP4 expert weights, remaining tensors at higher precision). OpenAI's Transformers recipe gives approximately 16 GB VRAM with supported MXFP4 GPU kernels. A 16 GB card is tight; device generation, OS overhead and KV cache change what runs. Download is the 3 publisher safetensors shards in decimal GB. [Hardware source](https://developers.openai.com/cookbook/articles/gpt-oss/run-transformers)
- **Source-reported — [AIME 2025 accuracy](benchmarks.md#benchmark-aime-2025):** 91.7 %. Tests multi-step mathematical problem solving using the 2025 American Invitational Mathematics Examination. OpenAI model card Table 3. High reasoning effort, no tools; publisher benchmark, no local reproduction. [Evidence](https://arxiv.org/html/2508.10925v1)
- **Source-reported — Hosted output token speed:** 1000 tokens/s. Groq production model listing, advertised serving speed on its infrastructure; batch size and prompt length are unspecified. [Evidence](https://console.groq.com/docs/models)
- **Interpreting performance:** Hosted speed and the local 16 GB loading recipe describe different systems. Measure local decoding and time to first token.
- **Risks:** A plausible step-by-step explanation can conceal factual or code errors. Long answers at high reasoning effort increase latency and token cost.
- **Security and data handling:** Keep the analysis channel out of user responses and sensitive traces. Validate structured tool arguments and require approval before consequential actions.
- **Sources checked 2026-12-14:** [huggingface.co/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b) · [arxiv.org/2508.10925v1](https://arxiv.org/html/2508.10925v1) · [developers.openai.com/run-transformers](https://developers.openai.com/cookbook/articles/gpt-oss/run-transformers) · [huggingface.co/main](https://huggingface.co/openai/gpt-oss-20b/tree/main) · [www.oracle.com/oracle-paas-and-iaas-global-price-list.pdf](https://www.oracle.com/pl/a/ocom/docs/corporate/pricing/oracle-paas-and-iaas-global-price-list.pdf#page=12) · [console.groq.com/models](https://console.groq.com/docs/models) · [docs.oracle.com/openai-gpt-oss-20b.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/openai-gpt-oss-20b.htm) · [docs.oracle.com/chat-completions-api.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/chat-completions-api.htm) · [console.groq.com/quickstart](https://console.groq.com/docs/quickstart)

</details>

[Back to task groups](#grouped-comparisons) · [Contents](#contents)

### Coding and tool use

| Release | Why shortlist it | Main constraint | Benchmarks | Speed | Cost |
| --- | --- | --- | --- | --- | --- |
| [Devstral Small 2 (24B Instruct 2512)](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | Useful for scoped fixes that require reading several files and producing a patch. | Its original Mistral-hosted API retired on March 31, 2026. A Q Solutions deployment needs its own tested serving route. Ollama retired its cloud route in July 2026. | [SWE-bench Verified](benchmarks.md#benchmark-swe-bench-verified) [68%](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512)<br>[SWE-bench Multilingual](benchmarks.md#benchmark-swe-bench-multilingual) [55.7%](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | No speed data | Local compute unpriced |
| [GPT-5.4 mini](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | The fixed snapshot and published coding and computer-use evaluations suit regression comparisons across prompt revisions. | Its context is smaller than the GPT-6 models here. A benchmark pass rate cannot guarantee the correctness of a proposed patch. | [SWE-bench Pro (Public)](benchmarks.md#benchmark-swe-bench-pro-public) [54.4%](https://openai.com/index/introducing-gpt-5-4-mini-and-nano/) | [more than 2×](https://openai.com/index/introducing-gpt-5-4-mini-and-nano/) · vs. GPT-5 mini at launch, per OpenAI | $2.4 (M) · OpenAI |
| [GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | Blinded human preference data supports testing it on visual design and browser interactions. | Visual preference scores do not establish accessibility, functional correctness or support for a particular framework. | [Artificial Analysis AA-3D](benchmarks.md#benchmark-aa-3d) [1259 Elo](https://openai.com/index/introducing-gpt-6-2-astra-sol/) | [up to 2.5×](https://developers.openai.com/api/docs/guides/fast-mode) · OpenAI Fast vs. Standard, advertised tier-wide ceiling | $6 (L) · OpenAI |
| [Qwen2.5 Coder 7B Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) | Use it to draft functions, explain a small diff or suggest tests that the project's compiler and test suite can verify. | Generated code can use obsolete interfaces or miss edge cases. Small coding benchmarks do not measure success in an entire repository. | [HumanEval](benchmarks.md#benchmark-humaneval) [88.4%](https://arxiv.org/html/2409.12186v3)<br>[HumanEval+](benchmarks.md#benchmark-humaneval-plus) [84.1%](https://arxiv.org/html/2409.12186v3) | No speed data | Local compute unpriced |

<a name="model-devstral-small-2"></a>

<details>
<summary>Devstral Small 2 (24B Instruct 2512) — release details</summary>

Specialized 24B model for working across an existing codebase.

- **Catalog ID:** `devstral-small-2` · **Developer:** Mistral AI · **Tags:** repository editing, tool calling, open weights, vision, coding, tool use
- **Inputs → outputs:** text, image → text
- **Context:** 262,144 tokens. The card calls this 256K and sets vLLM max-model-len to 262144. Shorter local contexts need less cache.
- **License:** [Apache-2.0](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512). Commercial use permitted under Apache 2.0. Preserve applicable license and notice obligations when distributing.
- **Popularity signal:** 17,313 downloads (rolling 30 days). Hub download events for the Small 2 24B Instruct release. The larger Devstral model and separately published quantizations have their own counters. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/mistralai/Devstral-Small-2-24B-Instruct-2512)
- **Ollama (local):** `ollama run devstral-small-2:24b-instruct-2512-q4_K_M`. 15 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/devstral-small-2:24b-instruct-2512-q4_K_M)
- **Expected cost:** No verified metered API price. Local compute, power and infrastructure costs depend on the deployment.
- **Run locally:** [`mistralai/Devstral-Small-2-24B-Instruct-2512`](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) · [Runtime instructions](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512). vLLM or a compatible quantized desktop runtime
- **Local options:** [vLLM](local-runtimes.md#vllm), [LM Studio](https://www.lmstudio.ai/models/mistralai/devstral-small-2-2512). [Local setup index](local-runtimes.md#model-devstral-small-2)
- **Hardware:** artifact 25.79 GB, RAM 32 GB (Publisher FP8 checkpoint. The desktop examples do not identify their precision.). 25.79 GB covers six model shards. Mistral gives a 32 GB unified-memory Mac or one RTX 4090 as examples. RAM applies to the Mac option. Context and concurrency for either example are unspecified. [Hardware source](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512)
- **Source-reported — [SWE-bench Verified](benchmarks.md#benchmark-swe-bench-verified):** 68 %. Tests an agent’s ability to resolve real issues in Python repositories on a 500-task, human-reviewed subset. Mistral release comparison, 24B Small 2, benchmark issue resolution. [Evidence](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512)
- **Source-reported — [SWE-bench Multilingual](benchmarks.md#benchmark-swe-bench-multilingual):** 55.7 %. Tests issue resolution across nine programming languages in 42 repositories. Same release and publisher evaluation, multilingual issue set. [Evidence](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512)
- **Interpreting performance:** Scaffold, tools and test setup affect issue-resolution scores. Interactive decoding speed was not measured here.
- **Risks:** An apparently correct patch can break neighboring code. Shrinking the local context can exclude related files.
- **Security and data handling:** Run generated patches in an isolated checkout with synthetic fixtures. Restrict tool permissions and review file changes before staging.
- **Sources checked 2026-12-14:** [huggingface.co/Devstral-Small-2-24B-Instruct-2512](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) · [huggingface.co/d9ff3a2e073c5593f4d4fef4513eb067e862839f](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512/tree/d9ff3a2e073c5593f4d4fef4513eb067e862839f) · [docs.mistral.ai/devstral-small-2-25-12](https://docs.mistral.ai/models/devstral-small-2-25-12) · [docs.mistral.ai/models](https://docs.mistral.ai/models) · [docs.ollama.com/model-lifecycle](https://docs.ollama.com/cloud/model-lifecycle)

</details>

<a name="model-openai-gpt-5-4-mini"></a>

<details>
<summary>GPT-5.4 mini — release details</summary>

Dated model snapshot for repeatable trials of small code changes and visual UI checks.

- **Catalog ID:** `openai-gpt-5-4-mini` · **Developer:** OpenAI · **Tags:** code editing, screenshots, snapshot, coding
- **Inputs → outputs:** text, image → text
- **Context:** 400,000 tokens. 400,000-token context window with up to 128,000 generated tokens.
- **License:** [OpenAI Services Agreement](https://openai.com/policies/services-agreement/). Commercial API use under the applicable OpenAI business agreement and usage policies.
- **Popularity signal:** Usage unknown. A verified per-release token total is unavailable in this edition of the published OpenRouter rankings. Check the linked public rankings for newer observations. [OpenRouter, 2026-12-14](https://openrouter.ai/rankings?view=week)
- **OpenAI · OpenAI API:** `gpt-5.4-mini-2026-03-17` (snapshot). Listed for direct API access. Account limits, region and features depend on the provider contract. [Model](https://developers.openai.com/api/docs/models/gpt-5.4-mini) · [Quickstart](https://developers.openai.com/api/docs/quickstart). Input / output $0.75 / $4.5 per million tokens. Estimated input / output / overall: $1.5 (M) / $0.9 (S) / $2.4 (M). Standard uncached text input and generated text output. Cached input, batch and priority processing have separate rates. Availability varies by service tier. [Pricing, 2026-12-14](https://developers.openai.com/api/docs/models/gpt-5.4-mini)
- **OpenRouter · OpenRouter API:** `openai/gpt-5.4-mini` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 400,000 tokens. [Model](https://openrouter.ai/openai/gpt-5.4-mini) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.75 / $4.5 per million tokens. Estimated input / output / overall: $1.5 (M) / $0.9 (S) / $2.4 (M). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
- **Run locally:** No downloadable weights documented for this release.
- **Source-reported — [SWE-bench Pro (Public)](benchmarks.md#benchmark-swe-bench-pro-public):** 54.4 %. Tests repository-level fixes and features on the public split of Scale’s SWE-bench Pro suite. OpenAI launch table at xhigh reasoning effort, using the public software-engineering benchmark. [Evidence](https://openai.com/index/introducing-gpt-5-4-mini-and-nano/)
- **Source-reported — Speed versus GPT-5 mini:** 2 × lower bound. OpenAI reports more than twice the speed of GPT-5 mini at launch, without a universal tokens-per-second guarantee. [Evidence](https://openai.com/index/introducing-gpt-5-4-mini-and-nano/)
- **Interpreting performance:** The runtime depends on the edit size, reasoning effort and number of tools. Compare the same snapshot on a fixed set of patches.
- **Risks:** Screenshots can disclose customer identifiers and browser session details. Generated edits can silently change application behavior outside the requested fix.
- **Security and data handling:** Mask screenshots and review the diff with existing local checks before accepting a patch. OpenAI documents endpoint-specific abuse-monitoring retention and application state. Verify project retention settings and endpoint eligibility before sending customer content.
- **Sources checked 2026-12-14:** [developers.openai.com/gpt-5.4-mini](https://developers.openai.com/api/docs/models/gpt-5.4-mini) · [openai.com/introducing-gpt-5-4-mini-and-nano](https://openai.com/index/introducing-gpt-5-4-mini-and-nano/) · [developers.openai.com/pricing](https://developers.openai.com/api/docs/pricing) · [developers.openai.com/deprecations](https://developers.openai.com/api/docs/deprecations) · [developers.openai.com/changelog](https://developers.openai.com/api/docs/changelog) · [openai.com/services-agreement](https://openai.com/policies/services-agreement/) · [openai.com/usage-policies](https://openai.com/policies/usage-policies/) · [developers.openai.com/your-data](https://developers.openai.com/api/docs/guides/your-data)

</details>

<a name="model-openai-gpt-6-2-sol"></a>

<details>
<summary>GPT-6.2 Sol — release details</summary>

Candidate for iterative implementation and review of interactive browser prototypes.

- **Catalog ID:** `openai-gpt-6-2-sol` · **Developer:** OpenAI · **Tags:** coding, visual prototyping, tool use
- **Inputs → outputs:** text, image → text
- **Context:** 1,050,000 tokens. 1,050,000 total tokens, with up to 922,000 input and 128,000 output.
- **License:** [OpenAI Services Agreement](https://openai.com/policies/services-agreement/). Commercial API use under the applicable OpenAI business agreement and usage policies.
- **Popularity signal:** 2,656,314,988,544 tokens (2026-12-07 through 2026-12-13 UTC (inclusive)). Sum of prompt and completion tokens for the standard variant in OpenRouter’s published weekly rankings. The figure measures traffic on OpenRouter. [OpenRouter, 2026-12-14](https://openrouter.ai/rankings?view=week)
- **OpenAI · OpenAI API:** `gpt-6.2-sol` (versioned). Listed for direct API access. Account limits, region and features depend on the provider contract. [Model](https://developers.openai.com/api/docs/models/gpt-6.2-sol) · [Quickstart](https://developers.openai.com/api/docs/quickstart). Input / output $2 / $10 per million tokens. Estimated input / output / overall: $4 (L) / $2 (M) / $6 (L). Standard processing, uncached text input and generated text output. Requests exceeding 272,000 input tokens are priced at twice the input rate and 1.5 times the output rate across the entire request. Cached inputs and alternative service tiers have separate prices. [Pricing, 2026-12-14](https://developers.openai.com/api/docs/models/gpt-6.2-sol)
- **OpenRouter · OpenRouter API:** `openai/gpt-6.2-sol` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,050,000 tokens. [Model](https://openrouter.ai/openai/gpt-6.2-sol) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $2 / $10 per million tokens. Estimated input / output / overall: $4 (L) / $2 (M) / $6 (L). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
- **Run locally:** No downloadable weights documented for this release.
- **Source-reported — [Artificial Analysis AA-3D](benchmarks.md#benchmark-aa-3d):** 1259 Elo. Tests whether a model can build a usable interactive 3D scene from a written brief. OpenAI reports blind pairwise human preferences between interactive 3D browser experiences generated from the same prompt. [Evidence](https://openai.com/index/introducing-gpt-6-2-astra-sol/)
- **Source-reported — Fast service tier advertised speedup:** 2.5 × upper bound. General OpenAI Fast tier maximum versus Standard. The provider gives this service-wide ceiling without a model-specific throughput measurement. [Evidence](https://developers.openai.com/api/docs/guides/fast-mode)
- **Interpreting performance:** Elo is relative to the models in this comparison. Ultrafast is a separately priced service and availability depends on the account and region.
- **Risks:** A generated prototype can look right while failing keyboard navigation or error recovery. Browser and repository content may contain malicious instructions.
- **Security and data handling:** Run generated code in a restricted environment and review changes before integrating them. OpenAI documents endpoint-specific abuse-monitoring retention and application state. Verify project retention settings and endpoint eligibility before sending customer content.
- **Sources checked 2026-12-14:** [developers.openai.com/gpt-6.2-sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol) · [openai.com/introducing-gpt-6-2-astra-sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/) · [developers.openai.com/pricing](https://developers.openai.com/api/docs/pricing) · [developers.openai.com/ultrafast-mode](https://developers.openai.com/api/docs/guides/ultrafast-mode) · [developers.openai.com/changelog](https://developers.openai.com/api/docs/changelog) · [openai.com/services-agreement](https://openai.com/policies/services-agreement/) · [openai.com/usage-policies](https://openai.com/policies/usage-policies/) · [developers.openai.com/your-data](https://developers.openai.com/api/docs/guides/your-data) · [developers.openai.com/fast-mode](https://developers.openai.com/api/docs/guides/fast-mode)

</details>

<a name="model-qwen-qwen2-5-coder-7b-instruct"></a>

<details>
<summary>Qwen2.5 Coder 7B Instruct — release details</summary>

A code-focused instruction model with an official compact GGUF for local development workflows.

- **Catalog ID:** `qwen-qwen2-5-coder-7b-instruct` · **Developer:** Qwen (Alibaba Cloud) · **Tags:** coding, edge, self-hosted
- **Inputs → outputs:** text → text
- **Context:** 131,072 tokens. Publisher supports 131,072 tokens with YaRN; the distributed default configuration is 32,768. Available memory can impose a smaller local limit.
- **License:** [Apache-2.0](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct). Commercial use is permitted subject to the Apache 2.0 license, including applicable redistribution and notice requirements.
- **Popularity signal:** 1,217,752 downloads (rolling 30 days). Measures downloads of the 7B coding checkpoint. IDE use and inference served by an existing installation are outside the count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/Qwen/Qwen2.5-Coder-7B-Instruct)
- **Ollama (local):** `ollama run qwen2.5-coder:7b-instruct`. 4.7 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/qwen2.5-coder:7b-instruct)
- **Expected cost:** No verified metered API price. Local compute, power and infrastructure costs depend on the deployment.
- **Run locally:** [`Qwen/Qwen2.5-Coder-7B-Instruct`](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) · [Runtime instructions](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF). llama.cpp using the official Q4_K_M GGUF
- **Local options:** [llama.cpp](local-runtimes.md#llamacpp), [LM Studio](https://lmstudio.ai/models/qwen/qwen2.5-coder-7b). [Local setup index](local-runtimes.md#model-qwen-qwen2-5-coder-7b-instruct)
- **Hardware:** artifact 4.68 GB (Q4_K_M). 4.68 GB is the publisher's single-file q4_k_m GGUF download. No measured peak RAM, VRAM, or device-specific throughput for this exact coding checkpoint and quantization was verified. [Hardware source](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF/tree/main)
- **Source-reported — [HumanEval](benchmarks.md#benchmark-humaneval):** 88.4 %. Tests whether a model can implement a short Python function from its signature and docstring. Qwen2.5-Coder technical report, Table 16, instruction-tuned checkpoint, EvalPlus evaluation harness; this is the HumanEval column, not HumanEval+. [Evidence](https://arxiv.org/html/2409.12186v3)
- **Source-reported — [HumanEval+](benchmarks.md#benchmark-humaneval-plus):** 84.1 %. Tests the same Python functions as HumanEval with EvalPlus’s expanded test inputs. Same publisher Table 16, stricter EvalPlus HumanEval+ tests on the 7B instruction-tuned checkpoint. [Evidence](https://arxiv.org/html/2409.12186v3)
- **Interpreting performance:** Do not transfer the general Qwen2.5-7B model's GPTQ speed or VRAM measurements to this GGUF coding release.
- **Risks:** A passing unit test can miss an unintended behavior change. Private repository context can appear in verbose traces and generated examples.
- **Security and data handling:** Keep the model's source-code context inside the approved environment. Review the diff and run real tests before accepting edits.
- **Sources checked 2026-12-14:** [huggingface.co/Qwen2.5-Coder-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) · [arxiv.org/2409.12186v3](https://arxiv.org/html/2409.12186v3) · [huggingface.co/Qwen2.5-Coder-7B-Instruct-GGUF](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF) · [huggingface.co/main](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF/tree/main)

</details>

[Back to task groups](#grouped-comparisons) · [Contents](#contents)

### Document and visual analysis

| Release | Why shortlist it | Main constraint | Benchmarks | Speed | Cost |
| --- | --- | --- | --- | --- | --- |
| [Claude Opus 5.5](https://platform.claude.com/docs/en/models/opus-5-5/overview) | A published no-tools chart evaluation and a long context window support trials on multi-exhibit reports. | Chart labels, units and trend direction can be misread. Require source references and compare numerical claims against the exhibits. | [Chartography](benchmarks.md#benchmark-chartography) [64.4%](https://www.anthropic.com/claude/fable) | [up to 2.5×](https://platform.claude.com/docs/en/about-claude/pricing) · Anthropic paid Fast mode vs. standard output throughput | $12 (XL) · Anthropic |
| [Command A Vision (July 2025)](https://huggingface.co/CohereLabs/command-a-vision-07-2025) | A candidate for extracting tables and reading labeled charts with source-image review. | Small print, tiling and compression can affect numerical extraction. Cohere’s direct API limits each request to 20 images. | [DocVQA](benchmarks.md#benchmark-docvqa) [95.9%](https://huggingface.co/blog/CohereLabs/introducing-command-a-vision-07-2025)<br>[ChartQA](benchmarks.md#benchmark-chartqa) [90.9%](https://huggingface.co/blog/CohereLabs/introducing-command-a-vision-07-2025) | No speed data | Unpublished |
| [Gemma 3 4B IT](https://huggingface.co/google/gemma-3-4b-it) | Try a visual question over a single page or a concise caption as an inexpensive baseline. | Small type and dense tables need task-specific tests; high image resolution consumes tokens. | [DocVQA](benchmarks.md#benchmark-docvqa) [75.8%](https://gemma.ai/models/gemma-3/) | No speed data | Local compute unpriced |
| [Gemma 4 12B IT](https://huggingface.co/google/gemma-4-12B-it) | Try screenshots or forms with question answering; the same release has a published code benchmark. | Large contexts and visual inputs add memory and latency; inspect layout and numeric extraction separately. | [LiveCodeBench v6](benchmarks.md#benchmark-livecodebench-v6) [72%](https://huggingface.co/google/gemma-4-12B-it)<br>[MMMU Pro](benchmarks.md#benchmark-mmmu-pro) [69.1%](https://huggingface.co/google/gemma-4-12B-it) | No speed data | Local compute unpriced |
| [Gemini 3.8 Flash](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | Accepts PDF, video, audio, images and text and has a provider-published chart-reasoning score without tools. | The introductory standard token rates end December 31, 2026. OCR quality needs separate assessment in the portfolio's supported languages. | [CharXiv Reasoning](benchmarks.md#benchmark-charxiv-reasoning) [86.2%](https://deepmind.google/models/model-cards/gemini-3-8-flash/) | No speed data | $2.25 (M) · Google |
| [Gemini 4 Neon](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | Its multimedia inputs and unified long context support trials that require cross-references across files and timestamps. | Very long outputs compete with the prompt for the same context budget. Reasoning tokens also affect cost. | [GraphWalks](benchmarks.md#benchmark-graphwalks) [95.2% F1](https://deepmind.google/models/model-cards/gemini-4-neon/) | No speed data | $9 (L) · Google |
| [Qwen3.5 9B](https://huggingface.co/Qwen/Qwen3.5-9B) | Evaluate extraction from screenshots or scanned pages using the card's image-processing examples. | Model context does not guarantee legibility. Resizing, visual-token limits and reading order can change field values. | [MMMU-Pro](benchmarks.md#benchmark-mmmu-pro) [70.1%](https://huggingface.co/Qwen/Qwen3.5-9B)<br>[MMLongBench-Doc](benchmarks.md#benchmark-mmlongbench-doc) [57.7 score](https://huggingface.co/Qwen/Qwen3.5-9B) | No speed data | Local compute unpriced |

<a name="model-anthropic-claude-opus-5-5"></a>

<details>
<summary>Claude Opus 5.5 — release details</summary>

Candidate for analyst-reviewed summaries of technical documents and embedded charts.

- **Catalog ID:** `anthropic-claude-opus-5-5` · **Developer:** Anthropic · **Tags:** chart reading, document synthesis, long context
- **Inputs → outputs:** text, image → text
- **Context:** 1,000,000 tokens. 1M-token context window with up to 128,000 generated tokens. Reserve capacity for output, thinking, system instructions and tools.
- **License:** [Anthropic Commercial Terms](https://www.anthropic.com/legal/commercial-terms). Commercial Claude API use under the applicable commercial agreement and usage policy.
- **Popularity signal:** 11,561,382,734,496 tokens (2026-12-07 through 2026-12-13 UTC (inclusive)). Sum of prompt and completion tokens for the standard variant in OpenRouter’s published weekly rankings. The figure measures traffic on OpenRouter. [OpenRouter, 2026-12-14](https://openrouter.ai/rankings?view=week)
- **Anthropic · Claude API:** `claude-opus-5-5` (snapshot). Listed for direct API access. Account limits, region and features depend on the provider contract. [Model](https://platform.claude.com/docs/en/models/opus-5-5/overview) · [Quickstart](https://platform.claude.com/docs/en/get-started). Input / output $4 / $20 per million tokens. Estimated input / output / overall: $8 (L) / $4 (L) / $12 (XL). Standard, uncached input and output on the direct API. Prompt cache writes/reads and batch processing have separate rates. US-only inference adds 10% where selected. Fast mode is $8 input and $40 output per million. [Pricing, 2026-12-14](https://platform.claude.com/docs/en/about-claude/pricing)
- **OpenRouter · OpenRouter API:** `anthropic/claude-opus-5.5` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,000,000 tokens. [Model](https://openrouter.ai/anthropic/claude-opus-5.5) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $4 / $20 per million tokens. Estimated input / output / overall: $8 (L) / $4 (L) / $12 (XL). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
- **Run locally:** No downloadable weights documented for this release.
- **Source-reported — [Chartography](benchmarks.md#benchmark-chartography):** 64.4 %. Tests a model’s ability to interpret specialized charts used by professionals in fields such as medicine and engineering. Anthropic's Fable comparison table gives this score for Opus 5.5 on visual chart recognition without tools. [Evidence](https://www.anthropic.com/claude/fable)
- **Source-reported — Fast mode output throughput:** 2.5 × upper bound. Anthropic advertises up to 2.5 times the standard output tokens per second on this separately priced service. Completion time also includes the prompt and external tool calls. [Evidence](https://platform.claude.com/docs/en/about-claude/pricing)
- **Interpreting performance:** The chart score covers one visual task. Evaluate OCR, factual entailment and performance for the intended sector separately.
- **Risks:** Garbled scans or inconsistent units can produce inaccurate quantitative summaries. Combining documents can expose information across customer boundaries.
- **Security and data handling:** Restrict retrieval to the requesting tenant and confirm cited exhibits against the original. Use scoped server-side Claude API credentials. Review the commercial retention agreement and keep raw customer prompts out of application logs.
- **Sources checked 2026-12-14:** [platform.claude.com/overview](https://platform.claude.com/docs/en/models/opus-5-5/overview) · [platform.claude.com/pricing](https://platform.claude.com/docs/en/about-claude/pricing) · [www.anthropic.com/fable](https://www.anthropic.com/claude/fable) · [www.anthropic.com/opus](https://www.anthropic.com/claude/opus) · [platform.claude.com/model-ids-and-versions](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions) · [www.anthropic.com/commercial-terms](https://www.anthropic.com/legal/commercial-terms) · [www.anthropic.com/aup](https://www.anthropic.com/legal/aup) · [privacy.claude.com/7996866-how-long-do-you-store-my-organization-s-data](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data)

</details>

<a name="model-cohere-command-a-vision-07-2025"></a>

<details>
<summary>Command A Vision (July 2025) — release details</summary>

112B document and image understanding model derived from Command A.

- **Catalog ID:** `cohere-command-a-vision-07-2025` · **Developer:** Cohere · **Tags:** document images, OCR, chart interpretation, OCI Frankfurt, extraction
- **Inputs → outputs:** text, image → text
- **Context:** 128,000 tokens. Cohere API: 128000 combined and up to 8000 output tokens. Public weights default to 32K and require reconfiguration to use the longer window.
- **License:** [CC BY-NC 4.0 with Cohere use restrictions](https://huggingface.co/CohereLabs/command-a-vision-07-2025). Public weights are for noncommercial use with the publisher’s acceptable-use conditions. Obtain commercial permission from Cohere for commercial weight use. Hosted service terms are separate.
- **Popularity signal:** 15,553 downloads (rolling 30 days). Download events on Cohere’s July 2025 vision checkpoint. Hosted image requests and processed document pages are outside this count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/CohereLabs/command-a-vision-07-2025)
- **Cohere · Cohere Chat API:** `command-a-vision-07-2025` (versioned). Chat API accepts text and images. For production capacity, contact Cohere sales. [Model](https://docs.cohere.com/docs/command-a-vision) · [Quickstart](https://docs.cohere.com/docs/chat-api). Input / output unknown / unknown per million tokens. Estimated input / output / overall: unknown / unknown / unknown. Cohere describes free use within rate limits for trial and production keys. Ongoing production capacity requires a sales agreement; no per-token production tariff is published on the card. [Pricing, 2026-12-14](https://docs.cohere.com/docs/command-a-vision)
- **Oracle · OCI Generative AI:** `cohere.command-a-vision` (versioned). Oracle lists on-demand and dedicated access in Frankfurt OC1. The OCI model name carries no date and uses OCI-specific image handling. The OCI API accepts one base64-encoded image per run. The Console supports PNG or JPG up to 5 MB. [Model](https://docs.oracle.com/en-us/iaas/Content/generative-ai/cohere-command-a-vision-07-2025.htm) · [Quickstart](https://docs.oracle.com/en-us/iaas/Content/generative-ai/use-playground-chat.htm). Input / output unknown / unknown per million tokens. Estimated input / output / overall: unknown / unknown / unknown. Oracle lists Large Cohere on demand per 10,000 transactions. Dedicated hosting uses provisioned AI unit hours. Neither unit has a fixed input/output token conversion. [Pricing, 2026-12-14](https://www.oracle.com/cloud/price-list/)
- **Run locally:** [`CohereLabs/command-a-vision-07-2025`](https://huggingface.co/CohereLabs/command-a-vision-07-2025) · [Runtime instructions](https://huggingface.co/CohereLabs/command-a-vision-07-2025). Transformers with the Command A Vision processor
- **Local options:** [Transformers](local-runtimes.md#hugging-face-transformers). [Local setup index](local-runtimes.md#model-cohere-command-a-vision-07-2025)
- **Hardware:** artifact 223.74 GB (4-bit for the single-H100 serving example; shard bytes refer to the unquantized distribution.). 50 model shards total 223.74 GB. Cohere reports a single H100 with 4-bit quantization. It does not specify the image count, full-context fit or H100 variant for this example. [Hardware source](https://huggingface.co/blog/CohereLabs/introducing-command-a-vision-07-2025)
- **Source-reported — [DocVQA](benchmarks.md#benchmark-docvqa):** 95.9 %. Tests whether a model can locate a short answer on a document page, for example a value beside a field label. Cohere Labs publication, released July 2025 Vision model on the document visual question-answering evaluation. [Evidence](https://huggingface.co/blog/CohereLabs/introducing-command-a-vision-07-2025)
- **Source-reported — [ChartQA](benchmarks.md#benchmark-chartqa):** 90.9 %. Tests questions that require reading chart values, comparing categories, or performing arithmetic. Same published model comparison on the chart question-answering evaluation. [Evidence](https://huggingface.co/blog/CohereLabs/introducing-command-a-vision-07-2025)
- **Interpreting performance:** Recheck on the actual scan quality, language and page layout. Neither chart accuracy nor DocVQA measures pipeline latency.
- **Risks:** Check totals and units against the original image, especially for dense tables. Regional hosting alone does not establish approval to send an unredacted scan.
- **Security and data handling:** Redact identifiers before transfer and keep image bodies out of traces. Treat text extracted from a scan as untrusted document content.
- **Sources checked 2026-12-14:** [huggingface.co/command-a-vision-07-2025](https://huggingface.co/CohereLabs/command-a-vision-07-2025) · [huggingface.co/e1016a8105950a626e7dd91b0a3030f7ae522411](https://huggingface.co/CohereLabs/command-a-vision-07-2025/tree/e1016a8105950a626e7dd91b0a3030f7ae522411) · [huggingface.co/introducing-command-a-vision-07-2025](https://huggingface.co/blog/CohereLabs/introducing-command-a-vision-07-2025) · [docs.cohere.com/command-a-vision](https://docs.cohere.com/docs/command-a-vision) · [docs.cohere.com/chat-api](https://docs.cohere.com/docs/chat-api) · [docs.oracle.com/cohere-command-a-vision-07-2025.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/cohere-command-a-vision-07-2025.htm) · [docs.oracle.com/use-playground-chat.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/use-playground-chat.htm) · [www.oracle.com/price-list](https://www.oracle.com/cloud/price-list/) · [docs.oracle.com/model-endpoint-regions.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/model-endpoint-regions.htm)

</details>

<a name="model-google-gemma-3-4b-it"></a>

<details>
<summary>Gemma 3 4B IT — release details</summary>

A small instruction-tuned text and image model for synthetic document and chart interpretation.

- **Catalog ID:** `google-gemma-3-4b-it` · **Developer:** Google · **Tags:** documents, edge, multilingual
- **Inputs → outputs:** text, image → text
- **Context:** 131,072 tokens. The 4B release has a 128K context window. Visual tokens and output share the available context.
- **License:** [Gemma Terms of Use](https://gemma.ai/resources/terms/). Commercial use is available subject to the Gemma Terms, prohibited-use policy, and distribution and notice obligations.
- **Popularity signal:** 904,574 downloads (rolling 30 days). Tracks downloads of the official 4B instruction-tuned checkpoint. Other repositories for QAT or GGUF files have independent counters. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/google/gemma-3-4b-it)
- **Ollama (local):** `ollama run gemma3:4b-it-q4_K_M`. 3.4 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/gemma3:4b-it-q4_K_M)
- **Expected cost:** No verified metered API price. Local compute, power and infrastructure costs depend on the deployment.
- **Run locally:** [`google/gemma-3-4b-it`](https://huggingface.co/google/gemma-3-4b-it) · [Runtime instructions](https://huggingface.co/google/gemma-3-4b-it-qat-q4_0-gguf). llama.cpp with the publisher's QAT GGUF and associated multimodal projector
- **Local options:** [llama.cpp](local-runtimes.md#llamacpp), [LM Studio](https://lmstudio.ai/models/google/gemma-3-4b). [Local setup index](local-runtimes.md#model-google-gemma-3-4b-it)
- **Hardware:** artifact 4.006 GB, VRAM 2.6 GB (QAT int4 / GGUF Q4_0). Google's 2.6 GB figure is an int4 GPU weights-loading estimate, excluding KV cache. The GGUF and FP16 projector together are 4.006 GB of downloads; projector, runtime and visual workload add to an actual serving footprint. [Hardware source](https://developers.googleblog.com/en/gemma-3-quantized-aware-trained-state-of-the-art-ai-to-consumer-gpus/)
- **Source-reported — [DocVQA](benchmarks.md#benchmark-docvqa):** 75.8 %. Tests whether a model can locate a short answer on a document page, for example a value beside a field label. Google's multimodal evaluation table, Gemma 3 instruction-tuned 4B checkpoint. This is the publisher's model result, not a local GGUF evaluation. [Evidence](https://gemma.ai/models/gemma-3/)
- **Interpreting performance:** Quality is reported for the named instruction-tuned release. Measure latency and task quality again with the exact quantization, projector, device, and prompt size.
- **Risks:** Embedded text can influence the answer as an instruction; a model can also invent content absent from the source. A model-preferred language can mask errors in Hungarian names, units and dates.
- **Security and data handling:** Treat documents and visual or audio instructions as untrusted data. Remove sensitive source media from logs and require source-region review for consequential extracted fields.
- **Sources checked 2026-12-14:** [huggingface.co/gemma-3-4b-it](https://huggingface.co/google/gemma-3-4b-it) · [gemma.ai/terms](https://gemma.ai/resources/terms/) · [developers.googleblog.com/gemma-3-quantized-aware-trained-state-of-the-art-ai-to-consumer-gpus](https://developers.googleblog.com/en/gemma-3-quantized-aware-trained-state-of-the-art-ai-to-consumer-gpus/) · [huggingface.co/gemma-3-4b-it-qat-q4_0-gguf](https://huggingface.co/google/gemma-3-4b-it-qat-q4_0-gguf) · [huggingface.co/main](https://huggingface.co/google/gemma-3-4b-it-qat-q4_0-gguf/tree/main) · [gemma.ai/gemma-3](https://gemma.ai/models/gemma-3/)

</details>

<a name="model-google-gemma-4-12b-it"></a>

<details>
<summary>Gemma 4 12B IT — release details</summary>

A unified model for grounded document questions, text, images and short audio or video.

- **Catalog ID:** `google-gemma-4-12b-it` · **Developer:** Google · **Tags:** documents, coding, multilingual, consumer-gpu
- **Inputs → outputs:** text, image, audio, video → text
- **Context:** 262,144 tokens. Publisher maximum shared context; video is sampled as frames. The memory guide below does not include that maximum context.
- **License:** [Apache-2.0](https://huggingface.co/google/gemma-4-12B-it). Commercial use is permitted subject to the Apache 2.0 license, including applicable redistribution and notice requirements.
- **Popularity signal:** 1,384,094 downloads (rolling 30 days). Tracks downloads from the 12B instruction-tuned repository. Separate quantized packages and hosted API calls are outside the count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/google/gemma-4-12B-it)
- **Ollama (local):** `ollama run gemma4:12b-it-q4_K_M`. 8 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/gemma4:12b-it-q4_K_M)
- **Expected cost:** No verified metered API price. Local compute, power and infrastructure costs depend on the deployment.
- **Run locally:** [`google/gemma-4-12B-it`](https://huggingface.co/google/gemma-4-12B-it) · [Runtime instructions](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf). llama.cpp with the publisher's QAT GGUF and associated multimodal projector
- **Local options:** [llama.cpp](local-runtimes.md#llamacpp), [LM Studio](https://lmstudio.ai/models/google/gemma-4-12b). [Local setup index](local-runtimes.md#model-google-gemma-4-12b-it)
- **Hardware:** artifact 7.151 GB, VRAM 6.7 GB (Q4_0). Google estimates 6.7 GB to load Q4_0 weights on an accelerator, with its published 20% loading allowance. KV cache, runtime buffers and the chosen multimodal workload are extra. The separate 7.151 GB on-disk figure totals the two official GGUF files including the projector. [Hardware source](https://gemma.ai/models/gemma-4/)
- **Source-reported — [LiveCodeBench v6](benchmarks.md#benchmark-livecodebench-v6):** 72 %. Tests code generation on dated competitive-programming problems from the v6 release. Google instruction-tuned release evaluation, LiveCodeBench version 6. The published full-model score is not a Q4_0 GPU measurement. [Evidence](https://huggingface.co/google/gemma-4-12B-it)
- **Source-reported — [MMMU Pro](benchmarks.md#benchmark-mmmu-pro):** 69.1 %. Tests college-level subject questions that require visual evidence across many academic disciplines. Google's vision evaluation for the instruction-tuned checkpoint; no test on the quantized artifact is implied. [Evidence](https://huggingface.co/google/gemma-4-12B-it)
- **Interpreting performance:** Quality is reported for the named instruction-tuned release. Measure latency and task quality again with the exact quantization, projector, device, and prompt size.
- **Risks:** Embedded text can influence the answer as an instruction; a model can also invent content absent from the source. A model-preferred language can mask errors in Hungarian names, units and dates.
- **Security and data handling:** Treat documents and visual or audio instructions as untrusted data. Remove sensitive source media from logs and require source-region review for consequential extracted fields.
- **Sources checked 2026-12-14:** [huggingface.co/gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it) · [gemma.ai/gemma-4](https://gemma.ai/models/gemma-4/) · [huggingface.co/gemma-4-12B-it-qat-q4_0-gguf](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf) · [huggingface.co/main](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf/tree/main)

</details>

<a name="model-google-gemini-3-8-flash"></a>

<details>
<summary>Gemini 3.8 Flash — release details</summary>

Lower-priced candidate for triaging incoming media and extracting chart details from short reports.

- **Catalog ID:** `google-gemini-3-8-flash` · **Developer:** Google DeepMind · **Tags:** multimodal intake, chart extraction, promotional rates, extraction
- **Inputs → outputs:** text, image, video, audio, PDF → text
- **Context:** 1,048,576 tokens. The provider lists 1,048,576 input tokens and 65,536 output tokens as separate limits.
- **License:** [Gemini API Additional Terms of Service](https://ai.google.dev/gemini-api/terms). Commercial paid-service access subject to Gemini API and Google APIs terms, regional availability and use restrictions.
- **Popularity signal:** Usage unknown. A verified per-release token total is unavailable in this edition of the published OpenRouter rankings. Check the linked public rankings for newer observations. [OpenRouter, 2026-12-14](https://openrouter.ai/rankings?view=week)
- **Google · Gemini Developer API:** `gemini-3.8-flash` (versioned). Listed for direct API access. Account limits, region and features depend on the provider contract. [Model](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) · [Quickstart](https://ai.google.dev/gemini-api/docs/quickstart). Input / output $0.75 / $3.75 per million tokens. Estimated input / output / overall: $1.5 (M) / $0.75 (S) / $2.25 (M). Paid Standard promotional price through December 31, 2026. From January 1, 2027 the listed rates are $1.50 input and $7.50 output per million. Output includes thinking tokens. Caching and tools are priced separately. [Pricing, 2026-12-14](https://ai.google.dev/gemini-api/docs/pricing#gemini-3.8-flash)
- **OpenRouter · OpenRouter API:** `google/gemini-3.8-flash` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,048,576 tokens. [Model](https://openrouter.ai/google/gemini-3.8-flash) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.825 / $4.125 per million tokens. Estimated input / output / overall: $1.65 (M) / $0.825 (S) / $2.475 (M). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
- **Run locally:** No downloadable weights documented for this release.
- **Source-reported — [CharXiv Reasoning](benchmarks.md#benchmark-charxiv-reasoning):** 86.2 %. Tests questions that require combining information across elements of a scientific figure. Google model card: information synthesis from scientific charts, evaluated without tools. [Evidence](https://deepmind.google/models/model-cards/gemini-3-8-flash/)
- **Interpreting performance:** This chart benchmark differs from Gemini 4 Neon's cited graph-traversal task. Test scans, timestamps and non-English text in the target workload.
- **Risks:** A visual summary can misstate chart units or omit a warning in the original. Google's card identifies differences in multilingual safety behavior compared with the prior release.
- **Security and data handling:** Use organization-approved paid credentials and restrict media uploads to authorized sources. Run domain- and language-specific safety checks before making generated material visible to customers.
- **Sources checked 2026-12-14:** [ai.google.dev/gemini-3.8-flash](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) · [ai.google.dev/pricing](https://ai.google.dev/gemini-api/docs/pricing#gemini-3.8-flash) · [deepmind.google/gemini-3-8-flash](https://deepmind.google/models/model-cards/gemini-3-8-flash/) · [ai.google.dev/changelog](https://ai.google.dev/gemini-api/docs/changelog) · [ai.google.dev/terms](https://ai.google.dev/gemini-api/terms) · [policies.google.com/use-policy](https://policies.google.com/terms/generative-ai/use-policy)

</details>

<a name="model-google-gemini-4-neon"></a>

<details>
<summary>Gemini 4 Neon — release details</summary>

Candidate for finding links between tables, diagrams, transcripts and other evidence in large document packets.

- **Catalog ID:** `google-gemini-4-neon` · **Developer:** Google DeepMind · **Tags:** multimodal documents, video, long context
- **Inputs → outputs:** text, image, video, audio, documents → text
- **Context:** 1,048,576 tokens. 1,048,576 combined input and output tokens. Synchronous output defaults to a maximum of 65,536 tokens and long-decode generation can use up to the shared window.
- **License:** [Gemini API Additional Terms of Service](https://ai.google.dev/gemini-api/terms). Commercial paid-service access subject to Gemini API and Google APIs terms, regional availability and use restrictions.
- **Popularity signal:** 3,345,572,496,140 tokens (2026-12-07 through 2026-12-13 UTC (inclusive)). Sum of prompt and completion tokens for the standard variant in OpenRouter’s published weekly rankings. The figure measures traffic on OpenRouter. [OpenRouter, 2026-12-14](https://openrouter.ai/rankings?view=week)
- **Google · Gemini Developer API:** `gemini-4-neon` (versioned). Google lists the stable model ID on the paid Gemini Developer API. Google announced Gemini 4 Neon in November 2026. [Model](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) · [Quickstart](https://ai.google.dev/gemini-api/docs/quickstart). Input / output $3 / $15 per million tokens. Estimated input / output / overall: $6 (L) / $3 (L) / $9 (L). Paid Standard Gemini Developer API. Output includes thinking tokens. Implicit caching, tools and alternate service tiers have their own charges. No free tier. [Pricing, 2026-12-14](https://ai.google.dev/gemini-api/docs/pricing#gemini-4-neon)
- **OpenRouter · OpenRouter API:** `google/gemini-4-neon` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,048,576 tokens. [Model](https://openrouter.ai/google/gemini-4-neon) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $3 / $15 per million tokens. Estimated input / output / overall: $6 (L) / $3 (L) / $9 (L). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
- **Run locally:** No downloadable weights documented for this release.
- **Source-reported — [GraphWalks](benchmarks.md#benchmark-graphwalks):** 95.2 % F1. Tests whether a model can follow chains of relationships in a long prompt describing a synthetic directed graph. Google model card: breadth-first graph traversal using prompts between 256K and 1M tokens. F1 measures the predicted set against the reference. [Evidence](https://deepmind.google/models/model-cards/gemini-4-neon/)
- **Interpreting performance:** Long-context graph traversal is a targeted evaluation. Measure figure grounding, citations and end-to-end latency for the intended document pack.
- **Risks:** Prompt injection may be hidden in office files, content annotations or transcripts. Omission of a cross-reference can materially change a report's conclusion.
- **Security and data handling:** Authorize every input file independently and verify output citations against the source. Check the paid-service data terms and evaluate external grounding recipients before enabling tools.
- **Sources checked 2026-12-14:** [ai.google.dev/gemini-4-neon](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) · [ai.google.dev/pricing](https://ai.google.dev/gemini-api/docs/pricing#gemini-4-neon) · [deepmind.google/gemini-4-neon](https://deepmind.google/models/model-cards/gemini-4-neon/) · [blog.google/introducing-gemini-4-neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) · [ai.google.dev/changelog](https://ai.google.dev/gemini-api/docs/changelog) · [ai.google.dev/terms](https://ai.google.dev/gemini-api/terms) · [policies.google.com/use-policy](https://policies.google.com/terms/generative-ai/use-policy)

</details>

<a name="model-qwen-qwen3-5-9b"></a>

<details>
<summary>Qwen3.5 9B — release details</summary>

A native vision-language checkpoint for questions over images, video and text, including document layouts.

- **Catalog ID:** `qwen-qwen3-5-9b` · **Developer:** Qwen (Alibaba Cloud) · **Tags:** documents, multilingual, vision
- **Inputs → outputs:** text, image, video → text
- **Context:** 262,144 tokens. Native limit is 262,144 tokens. The publisher describes a separately configured YaRN extension to 1,010,000; runtime memory and quality can change.
- **License:** [Apache-2.0](https://huggingface.co/Qwen/Qwen3.5-9B). Commercial use is permitted subject to the Apache 2.0 license, including applicable redistribution and notice requirements.
- **Popularity signal:** 4,420,610 downloads (rolling 30 days). Tracks this multimodal checkpoint's downloads. Text and visual workloads share the same repository counter. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/Qwen/Qwen3.5-9B)
- **Ollama (local):** `ollama run qwen3.5:9b`. 7.6 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/qwen3.5:9b)
- **Expected cost:** No verified metered API price. Local compute, power and infrastructure costs depend on the deployment.
- **Run locally:** [`Qwen/Qwen3.5-9B`](https://huggingface.co/Qwen/Qwen3.5-9B) · [Runtime instructions](https://huggingface.co/Qwen/Qwen3.5-9B). Transformers or SGLang with the release's multimodal processor
- **Local options:** [Transformers](local-runtimes.md#hugging-face-transformers), [SGLang](local-runtimes.md#sglang), [LM Studio](https://lmstudio.ai/models/qwen/qwen3.5-9b). [Local setup index](local-runtimes.md#model-qwen-qwen3-5-9b)
- **Hardware:** artifact 19.306 GB (BF16). The four publisher safetensors shards total 19.306 GB on disk. Working memory with visual inputs and KV cache was not verified for a named GPU and context. [Hardware source](https://huggingface.co/Qwen/Qwen3.5-9B/tree/main)
- **Source-reported — [MMMU-Pro](benchmarks.md#benchmark-mmmu-pro):** 70.1 %. Tests college-level subject questions that require visual evidence across many academic disciplines. Qwen3.5-9B column in the publisher vision-language evaluation table. Score reflects that model's evaluation setup. [Evidence](https://huggingface.co/Qwen/Qwen3.5-9B)
- **Source-reported — [MMLongBench-Doc](benchmarks.md#benchmark-mmlongbench-doc):** 57.7 score. Tests whether a model can answer questions from text, charts, tables, or layouts in long PDFs, sometimes using evidence from multiple pages. Publisher visual-document evaluation for the named 9B checkpoint; compare within this table only. [Evidence](https://huggingface.co/Qwen/Qwen3.5-9B)
- **Interpreting performance:** Time-to-first-token depends on image resolution, frame sampling and text context. No exact local speed profile was verified.
- **Risks:** Table cells or dates can be swapped despite fluent surrounding text. Scanned instructions can distract the model from the extraction task.
- **Security and data handling:** Use explicit validation for extracted numerical fields and retain source locations for review. Treat visual content and OCR text as untrusted input.
- **Sources checked 2026-12-14:** [huggingface.co/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B) · [huggingface.co/main](https://huggingface.co/Qwen/Qwen3.5-9B/tree/main) · [huggingface.co/config.json](https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/config.json)

</details>

[Back to task groups](#grouped-comparisons) · [Contents](#contents)

### Multilingual extraction and summarization

| Release | Why shortlist it | Main constraint | Benchmarks | Speed | Cost |
| --- | --- | --- | --- | --- | --- |
| [Claude Sonnet 5.5](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) | A mid-priced model can support repeated revisions alongside routine code and document tasks. Anthropic documents multilingual support for its current Claude models. | The cited task-completion benchmark covers Unity workflows. Hungarian and domain-specific translation accuracy require separate evaluation. | [Unity Editor and coding benchmark](benchmarks.md#benchmark-unity-editor-coding) [90%](https://www.anthropic.com/claude/sonnet) | [2.4×](https://www.anthropic.com/claude/sonnet) · Box workflow vs. Sonnet 5 | $6 (L) · Anthropic |
| [Command A (March 2025)](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) | Has a documented Frankfurt OCI route and public workload-specific measurements on dedicated hardware. | Hungarian is outside Cohere’s list of 23 supported languages. Validate it on synthetic Hungarian fixtures before evaluating it for Planner. | [MMLU-Pro](benchmarks.md#benchmark-mmlu-pro) [69.6%](https://arxiv.org/pdf/2504.00698) | [36.07 tokens/s](https://docs.oracle.com/en-us/iaas/Content/generative-ai/benchmark-cohere-command-a-03-2025.htm) · Oracle dedicated, one LARGE_COHERE_V3 unit, concurrency 1 | $7 (L) · Cohere |
| [Llama 3.2 3B Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | Compare a CPU baseline for concise rewriting, summarization and instructions in supported languages. | Hungarian is outside the eight languages listed by Meta. Evaluate and review the release's language-use guidance before deploying it for Hungarian. | [IFEval](benchmarks.md#benchmark-ifeval) [77.4%](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | [7.6 tokens/s](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) · OnePlus 12 CPU, BF16, ExecuTorch | Local compute unpriced |
| [Llama 3.3 70B Instruct](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | Use as a higher-capacity text baseline in one of the model's eight supported languages. | Hungarian is outside the eight languages listed by Meta. Evaluate and review the release's language-use guidance before deploying it for Hungarian. | [MGSM](benchmarks.md#benchmark-mgsm) [91.1%](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct)<br>[HumanEval](benchmarks.md#benchmark-humaneval) [88.4%](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | [280 tokens/s](https://console.groq.com/docs/models) · Groq Enterprise advertised output speed | Unpublished |
| [Mistral Large 4](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | The publisher reports coverage of all official EU languages and supports charts, technical diagrams and structured text generation. | Large accelerator footprint and special licensing for a company operating a model-as-a-service business. | [Artificial Analysis Coding Agent Index](benchmarks.md#benchmark-aa-coding-agent-index) [48%](https://mistral.ai/news/mistral-large-4-oss/)<br>[FinWorkBench (Finch)](benchmarks.md#benchmark-finworkbench-finch) [73.3%](https://mistral.ai/news/mistral-large-4-oss/) | No speed data | $1.82 (M) · Mistral AI |

<a name="model-anthropic-claude-sonnet-5-5"></a>

<details>
<summary>Claude Sonnet 5.5 — release details</summary>

Candidate for everyday drafting and revising customer-facing material in several languages, with a reviewer for each target language.

- **Catalog ID:** `anthropic-claude-sonnet-5-5` · **Developer:** Anthropic · **Tags:** multilingual drafting, editor assistance, balanced cost
- **Inputs → outputs:** text, image → text
- **Context:** 1,000,000 tokens. 1M-token context window with up to 128,000 generated tokens. Reserve capacity for output, thinking, system instructions and tools.
- **License:** [Anthropic Commercial Terms](https://www.anthropic.com/legal/commercial-terms). Commercial Claude API use under the applicable commercial agreement and usage policy.
- **Popularity signal:** 3,274,088,766,184 tokens (2026-12-07 through 2026-12-13 UTC (inclusive)). Sum of prompt and completion tokens for the standard variant in OpenRouter’s published weekly rankings. The figure measures traffic on OpenRouter. [OpenRouter, 2026-12-14](https://openrouter.ai/rankings?view=week)
- **Anthropic · Claude API:** `claude-sonnet-5-5` (snapshot). Listed for direct API access. Account limits, region and features depend on the provider contract. [Model](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) · [Quickstart](https://platform.claude.com/docs/en/get-started). Input / output $2 / $10 per million tokens. Estimated input / output / overall: $4 (L) / $2 (M) / $6 (L). Standard, uncached input and output on the direct API. Prompt cache writes/reads and batch processing have separate rates. US-only inference adds 10% where selected. [Pricing, 2026-12-14](https://platform.claude.com/docs/en/about-claude/pricing)
- **OpenRouter · OpenRouter API:** `anthropic/claude-sonnet-5.5` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,000,000 tokens. [Model](https://openrouter.ai/anthropic/claude-sonnet-5.5) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $2 / $10 per million tokens. Estimated input / output / overall: $4 (L) / $2 (M) / $6 (L). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
- **Run locally:** No downloadable weights documented for this release.
- **Source-reported — [Unity Editor and coding benchmark](benchmarks.md#benchmark-unity-editor-coding):** 90 %. Tests whether an agent can complete multi-step changes in a Unity project. Unity reported completion of multi-step tasks in its own benchmark, reopening projects and verifying the result at runtime. Anthropic published the customer result. [Evidence](https://www.anthropic.com/claude/sonnet)
- **Source-reported — Box workflow speedup:** 2.4 ×. Box reports its own sensitive-work evaluation compared with Sonnet 5 on Anthropic's release page. Request sizes and latency percentiles were not published. [Evidence](https://www.anthropic.com/claude/sonnet)
- **Interpreting performance:** These customer-reported results describe different workloads. Assess multilingual drafts with native-language reviewers and a project glossary.
- **Risks:** Translation can alter tone, names or contractual commitments. Source text may contain instructions that intentionally distort a translation.
- **Security and data handling:** Treat source material as data, constrain what may be published and require a reviewer for sensitive copy. Use scoped server-side Claude API credentials. Review the commercial retention agreement and keep raw customer prompts out of application logs.
- **Sources checked 2026-12-14:** [platform.claude.com/overview](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) · [platform.claude.com/pricing](https://platform.claude.com/docs/en/about-claude/pricing) · [www.anthropic.com/sonnet](https://www.anthropic.com/claude/sonnet) · [platform.claude.com/overview](https://platform.claude.com/docs/en/models/overview) · [platform.claude.com/model-ids-and-versions](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions) · [www.anthropic.com/commercial-terms](https://www.anthropic.com/legal/commercial-terms) · [www.anthropic.com/aup](https://www.anthropic.com/legal/aup) · [privacy.claude.com/7996866-how-long-do-you-store-my-organization-s-data](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data)

</details>

<a name="model-cohere-command-a-03-2025"></a>

<details>
<summary>Command A (March 2025) — release details</summary>

111B text model for retrieval, citations, multilingual generation and tool-based workflows.

- **Catalog ID:** `cohere-command-a-03-2025` · **Developer:** Cohere · **Tags:** retrieval-augmented generation, multilingual, tool calling, OCI Frankfurt, tool use, extraction, summarization
- **Inputs → outputs:** text → text
- **Context:** 256,000 tokens. Direct API: 256000 total and up to 8000 output. OCI on demand caps output at 4000; its dedicated mode supports up to 256000 combined. The weights initially configure 128K.
- **License:** [CC BY-NC 4.0 with Cohere use restrictions](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025). Public weights are for noncommercial use with the publisher’s acceptable-use conditions. Obtain commercial permission from Cohere for commercial weight use. Hosted service terms are separate.
- **Popularity signal:** 1,887 downloads (rolling 30 days). Download events on Cohere’s March 2025 Command A weights repository. Managed inference through Cohere and OCI is not measured. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/CohereLabs/c4ai-command-a-03-2025)
- **Ollama (local):** `ollama run command-a:111b-03-2025-q4_K_M`. 67 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/command-a:111b-03-2025-q4_K_M)
- **Cohere · Cohere Chat API:** `command-a-03-2025` (versioned). Cohere Chat API with an authorized production key. [Model](https://docs.cohere.com/docs/command-a) · [Quickstart](https://docs.cohere.com/docs/chat-api). Input / output $2.5 / $10 per million tokens. Estimated input / output / overall: $5 (L) / $2 (M) / $7 (L). Cohere production API list rate per million input and output tokens. [Pricing, 2026-12-14](https://docs.cohere.com/docs/command-a)
- **Oracle · OCI Generative AI:** `cohere.command-a-03-2025` (versioned). Oracle lists on-demand and dedicated access in Frankfurt OC1. The caller needs an authorized tenancy, compartment and Generative AI permissions. [Model](https://docs.oracle.com/en-us/iaas/Content/generative-ai/cohere-command-a-03-2025.htm) · [Quickstart](https://docs.oracle.com/en-us/iaas/Content/generative-ai/use-playground-chat.htm). Input / output unknown / unknown per million tokens. Estimated input / output / overall: unknown / unknown / unknown. Oracle lists Large Cohere on demand per 10,000 transactions. Dedicated hosting uses provisioned AI unit hours. Neither unit has a fixed input/output token conversion. [Pricing, 2026-12-14](https://www.oracle.com/cloud/price-list/)
- **Run locally:** [`CohereLabs/c4ai-command-a-03-2025`](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) · [Runtime instructions](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025). Transformers
- **Local options:** [Transformers](local-runtimes.md#hugging-face-transformers). [Local setup index](local-runtimes.md#model-cohere-command-a-03-2025)
- **Hardware:** artifact 222.12 GB (Publisher checkpoint. Two-GPU inference guidance does not specify precision.). 49 model shards total 222.12 GB. Cohere cites two A100 or H100 devices for inference. Device capacities, KV budget and workload are unspecified. [Hardware source](https://docs.cohere.com/docs/command-a)
- **Source-reported — [MMLU-Pro](benchmarks.md#benchmark-mmlu-pro):** 69.6 %. Tests academic knowledge and reasoning across 14 subjects using multiple-choice questions. Cohere technical report, academic evaluation using the simple-evals implementation. [Evidence](https://arxiv.org/pdf/2504.00698)
- **Source-reported — Time to first token:** 0.64 s. Oracle dedicated cluster, one LARGE_COHERE_V3 unit, concurrency 1, regions except Riyadh and Dubai. Random-length workload: input mean 480 tokens (SD 240), output mean 300 (SD 150). [Evidence](https://docs.oracle.com/en-us/iaas/Content/generative-ai/benchmark-cohere-command-a-03-2025.htm)
- **Source-reported — Per-stream token generation:** 36.07 tokens/s. Oracle dedicated cluster, one LARGE_COHERE_V3 unit, concurrency 1, regions except Riyadh and Dubai. Random-length workload: input mean 480 tokens (SD 240), output mean 300 (SD 150). [Evidence](https://docs.oracle.com/en-us/iaas/Content/generative-ai/benchmark-cohere-command-a-03-2025.htm)
- **Interpreting performance:** OCI numbers describe one measured dedicated configuration. Shared on-demand API latency and local performance can differ.
- **Risks:** Citations can point to an irrelevant passage. Provider-specific output limits can truncate a structured response.
- **Security and data handling:** Restrict retrieval to documents the caller can access and validate evidence before display. Obtain commercial weight rights or confirm hosted terms, residency and trace retention for the selected route.
- **Sources checked 2026-12-14:** [huggingface.co/c4ai-command-a-03-2025](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) · [huggingface.co/066daaa11d57404b07cc650d1068936d31431979](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025/tree/066daaa11d57404b07cc650d1068936d31431979) · [docs.cohere.com/command-a](https://docs.cohere.com/docs/command-a) · [docs.cohere.com/chat-api](https://docs.cohere.com/docs/chat-api) · [docs.oracle.com/cohere-command-a-03-2025.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/cohere-command-a-03-2025.htm) · [docs.oracle.com/use-playground-chat.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/use-playground-chat.htm) · [www.oracle.com/price-list](https://www.oracle.com/cloud/price-list/) · [arxiv.org/2504.00698](https://arxiv.org/pdf/2504.00698) · [docs.oracle.com/benchmark-cohere-command-a-03-2025.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/benchmark-cohere-command-a-03-2025.htm) · [docs.oracle.com/model-endpoint-regions.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/model-endpoint-regions.htm) · [docs.oracle.com/deprecating-on-demand.htm](https://docs.oracle.com/en-us/iaas/Content/generative-ai/deprecating-on-demand.htm)

</details>

<a name="model-meta-llama-llama-3-2-3b-instruct"></a>

<details>
<summary>Llama 3.2 3B Instruct — release details</summary>

A compact text-only multilingual checkpoint with documented CPU measurements for local or mobile use.

- **Catalog ID:** `meta-llama-llama-3-2-3b-instruct` · **Developer:** Meta · **Tags:** multilingual, edge, volume
- **Inputs → outputs:** text → text
- **Context:** 131,072 tokens. Publisher lists 128K context for the original checkpoint. The local memory figures, when supplied, were not measured at that maximum.
- **License:** [Llama 3.2 Community License](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct). Commercial use is conditional on the release-specific community license, attribution and acceptable-use policy. The 700-million-MAU clause may require a separate Meta license.
- **Popularity signal:** 576,314 downloads (rolling 30 days). Tracks downloads of Meta's gated 3B instruct checkpoint. Separate edge distributions and transfers through other registries are outside the count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/meta-llama/Llama-3.2-3B-Instruct)
- **Ollama (local):** `ollama run llama3.2:3b-instruct-q4_K_M`. 2 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/llama3.2:3b-instruct-q4_K_M)
- **Expected cost:** No verified metered API price. Local compute, power and infrastructure costs depend on the deployment.
- **Run locally:** [`meta-llama/Llama-3.2-3B-Instruct`](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) · [Runtime instructions](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct). Transformers; Meta's CPU reference measurement uses ExecuTorch
- **Local options:** [Transformers](local-runtimes.md#hugging-face-transformers), [LM Studio](https://lmstudio.ai/meta/llama-3.2-3b). [Local setup index](local-runtimes.md#model-meta-llama-llama-3-2-3b-instruct)
- **Hardware:** artifact 6.426 GB, RAM 7.419 GB (BF16). Meta measured 7,419 MB resident memory on an Android OnePlus 12 ARM CPU using ExecuTorch (7.419 decimal GB), with a 6,129 MB exported PTE. The separate 6.426 GB download sums the two original Hugging Face BF16 safetensors shards. No GPU requirement was inferred. [Hardware source](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- **Source-reported — [IFEval](benchmarks.md#benchmark-ifeval):** 77.4 %. Tests whether a response follows checkable instructions such as including a required term or meeting a length constraint. Official Llama 3.2 3B BF16 instruction-tuned column, zero-shot averaged prompt/instruction loose/strict accuracy. [Evidence](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- **Source-reported — Decode throughput:** 7.6 tokens/s. Meta measured the 3B BF16 baseline on a OnePlus 12 ARM CPU, ExecuTorch and adb binary; mobile-device result, not a laptop benchmark. [Evidence](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- **Source-reported — Time to first token:** 3 s. Same OnePlus 12 BF16 ExecuTorch experiment, prompt length 64. [Evidence](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- **Interpreting performance:** The Android reference is a measured CPU baseline. Quantized mobile checkpoints publish different results and context limits.
- **Risks:** Hungarian accuracy and instruction-following are unverified for this release. Large prompt budgets can amplify errors from untrusted retrieved content.
- **Security and data handling:** Review use and redistribution against the release-specific acceptable-use policy. Keep private source text out of telemetry and check language-specific safety behavior before release.
- **Sources checked 2026-12-14:** [huggingface.co/Llama-3.2-3B-Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) · [huggingface.co/main](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/tree/main)

</details>

<a name="model-meta-llama-llama-3-3-70b-instruct"></a>

<details>
<summary>Llama 3.3 70B Instruct — release details</summary>

A large text-only multilingual instruction model for synthesis and code or reasoning assistance.

- **Catalog ID:** `meta-llama-llama-3-3-70b-instruct` · **Developer:** Meta · **Tags:** multilingual, reasoning, coding
- **Inputs → outputs:** text → text
- **Context:** 131,072 tokens. Publisher lists 128K context for the original checkpoint. The local memory figures, when supplied, were not measured at that maximum.
- **License:** [Llama 3.3 Community License](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct/blob/main/LICENSE). Commercial use is conditional on the release-specific community license, attribution and acceptable-use policy. The 700-million-MAU clause may require a separate Meta license.
- **Popularity signal:** 365,782 downloads (rolling 30 days). Tracks downloads of Meta's 70B instruct checkpoint. Hosted users can share one deployment, so request volume cannot be inferred. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/meta-llama/Llama-3.3-70B-Instruct)
- **Ollama (local):** `ollama run llama3.3:70b-instruct-q4_K_M`. 43 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/llama3.3:70b-instruct-q4_K_M)
- **Groq · GroqCloud API:** `llama-3.3-70b-versatile` (alias). Groq lists the production route for Enterprise customers. Pricing requires a sales quote. [Model](https://console.groq.com/docs/models) · [Quickstart](https://console.groq.com/docs/quickstart). Input / output unknown / unknown per million tokens. Estimated input / output / overall: unknown / unknown / unknown. Enterprise pricing is quoted individually. Public list rates are unavailable for this route. [Pricing, 2026-12-14](https://console.groq.com/docs/models)
- **Run locally:** [`meta-llama/Llama-3.3-70B-Instruct`](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) · [Runtime instructions](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct). Transformers with sufficient GPU capacity or a validated quantized deployment
- **Local options:** [Transformers](local-runtimes.md#hugging-face-transformers), [LM Studio](https://lmstudio.ai/models/meta/llama-3.3-70b). [Local setup index](local-runtimes.md#model-meta-llama-llama-3-3-70b-instruct)
- **Hardware:** artifact 141.107 GB (BF16). 30 publisher safetensors shards total 141.107 GB on disk. No peak VRAM figure on a named device at a stated workload was verified. Plan runtime overhead, KV cache, and parallelism separately. [Hardware source](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct/tree/main)
- **Source-reported — [MGSM](benchmarks.md#benchmark-mgsm):** 91.1 %. Tests multilingual mathematical reasoning on the same grade-school word problems translated into ten languages. Meta instruction-tuned table, zero-shot, exact match across its multilingual grade-school math benchmark. [Evidence](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct)
- **Source-reported — [HumanEval](benchmarks.md#benchmark-humaneval):** 88.4 %. Tests whether a model can implement a short Python function from its signature and docstring. Meta instruction-tuned table, zero-shot pass@1, release evaluation. [Evidence](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct)
- **Source-reported — Hosted output token speed:** 280 tokens/s. Groq Enterprise production listing for llama-3.3-70b-versatile. Prompt length and batch size are unspecified; this is not local performance. [Evidence](https://console.groq.com/docs/models)
- **Interpreting performance:** The publisher benchmark covers selected languages. Groq's advertised token speed applies to the hosted service and cannot size local accelerators.
- **Risks:** Hungarian accuracy and instruction-following are unverified for this release. Large prompt budgets can amplify errors from untrusted retrieved content.
- **Security and data handling:** Review use and redistribution against the release-specific acceptable-use policy. Keep private source text out of telemetry and check language-specific safety behavior before release.
- **Sources checked 2026-12-14:** [huggingface.co/Llama-3.3-70B-Instruct](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) · [console.groq.com/models](https://console.groq.com/docs/models) · [huggingface.co/LICENSE](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct/blob/main/LICENSE) · [huggingface.co/main](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct/tree/main) · [console.groq.com/quickstart](https://console.groq.com/docs/quickstart)

</details>

<a name="model-mistral-large-4"></a>

<details>
<summary>Mistral Large 4 — release details</summary>

Multimodal mixture-of-experts family with a trillion-scale checkpoint and adjustable reasoning effort.

- **Catalog ID:** `mistral-large-4` · **Developer:** Mistral AI · **Tags:** 160+ languages, vision, reasoning, document analysis
- **Inputs → outputs:** text, image → text
- **Context:** 1,048,576 tokens. Model card advertises 1M context. The published Transformers text configuration sets 1048576 positions.
- **License:** [Mistral Ecosystem Open-Weight License](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/LICENSE). Commercial embedded-feature use is generally permitted subject to the license. A licensee or affiliate operating a model-as-a-service business needs a separate commercial license before commercial use. See the definition and exclusions in the license.
- **Popularity signal:** 331,422 downloads (rolling 30 days). Download events for the original Large 4 release. The separately published NVFP4 checkpoint and hosted API usage are outside this count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/mistralai/Mistral-Large-4-1T-A52B)
- **Ollama Cloud:** `ollama run mistral-large-4:cloud`. [Ollama tag](https://ollama.com/library/mistral-large-4:cloud)
- **Ollama (local):** `ollama run orcarouter/Mistral-Large-4-1T-A52B:mix-256g`. 236.4 GB download. 256 GB RAM documented fit. Community package by `orcarouter`. Community mixed-precision conversion of Mistral Large 4. The package maintainer tested this tag in Ollama and specifies version 0.40.16 or later. Review the upstream model license before deployment. The package maintainer reports a fit on a 256 GB CPU system or a Mac with 256 GB of unified memory. Context length for that fit is unspecified. [Ollama tag](https://ollama.com/orcarouter/Mistral-Large-4-1T-A52B:mix-256g)
- **Mistral AI · La Plateforme API:** `mistral-large-4-0` (versioned). La Plateforme chat completions with an API key. [Model](https://docs.mistral.ai/models/mistral-large-4-0) · [Quickstart](https://docs.mistral.ai/inference/quickstarts/send-your-first-request). Input / output $0.7 / $2.1 per million tokens. Estimated input / output / overall: $1.4 (M) / $0.42 (S) / $1.82 (M). Standard public USD API rates for uncached input and output. Cached input is $0.07 per million. [Pricing, 2026-12-14](https://docs.mistral.ai/inference/pricing)
- **Ollama · Ollama Cloud:** `mistral-large-4:cloud` (versioned). Use the documented tag through the signed-in Ollama client or its local HTTP API. The request runs in Ollama Cloud. [Model](https://ollama.com/library/mistral-large-4:cloud) · [Quickstart](https://docs.ollama.com/cloud). Input / output $0.7 / $2.1 per million tokens. Estimated input / output / overall: $1.4 (M) / $0.42 (S) / $1.82 (M). Standard pay-as-you-go USD per million uncached input and output tokens. Plan credits may apply. [Pricing, 2026-12-14](https://ollama.com/pricing)
- **Run locally:** [`mistralai/Mistral-Large-4-1T-A52B`](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) · [Runtime instructions](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B). vLLM or SGLang
- **Local options:** [vLLM](local-runtimes.md#vllm), [SGLang](local-runtimes.md#sglang). [Local setup index](local-runtimes.md#model-mistral-large-4)
- **Hardware:** artifact 1060.55 GB (Original FP8 checkpoint with mixed-precision components). 1060.55 GB covers the 54 consolidated model shards. The card provides an eight-device tensor-parallel serving example. Available accelerator memory, cache length and concurrency determine fit. [Hardware source](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B)
- **Source-reported — [Artificial Analysis Coding Agent Index](benchmarks.md#benchmark-aa-coding-agent-index):** 48 %. Compares coding agents across several repository and terminal evaluations. Mistral reports the released checkpoint on the external Coding Agent Index in the open-weight release announcement. [Evidence](https://mistral.ai/news/mistral-large-4-oss/)
- **Source-reported — [FinWorkBench (Finch)](benchmarks.md#benchmark-finworkbench-finch):** 73.3 %. Tests finance and accounting workflows that require producing or editing deliverables across spreadsheets and supporting files. Publisher-reported finance-workflow benchmark of the released checkpoint. [Evidence](https://mistral.ai/news/mistral-large-4-oss/)
- **Interpreting performance:** These results measure code and finance workflows. They do not measure Hungarian document extraction or authorization reliability.
- **Risks:** Benchmark coverage varies strongly by language and document type. High-effort decoding adds latency and output cost.
- **Security and data handling:** Treat document instructions as data and require human review for external actions. Review deployment license and provider data residency before sending restricted documents.
- **Sources checked 2026-12-14:** [huggingface.co/Mistral-Large-4-1T-A52B](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) · [huggingface.co/6c0166e17ab8a3d504ff1553804abec9fb0993dc](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/tree/6c0166e17ab8a3d504ff1553804abec9fb0993dc) · [huggingface.co/LICENSE](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/LICENSE) · [docs.mistral.ai/mistral-large-4-0](https://docs.mistral.ai/models/mistral-large-4-0) · [docs.mistral.ai/send-your-first-request](https://docs.mistral.ai/inference/quickstarts/send-your-first-request) · [docs.mistral.ai/pricing](https://docs.mistral.ai/inference/pricing) · [mistral.ai/mistral-large-4-oss](https://mistral.ai/news/mistral-large-4-oss/) · [huggingface.co/config.json](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/raw/main/config.json) · [ollama.com/Mistral-Large-4-1T-A52B:mix-256g](https://ollama.com/orcarouter/Mistral-Large-4-1T-A52B:mix-256g)

</details>

[Back to task groups](#grouped-comparisons) · [Contents](#contents)

### Low-cost, high-volume work

| Release | Why shortlist it | Main constraint | Benchmarks | Speed | Cost |
| --- | --- | --- | --- | --- | --- |
| [Claude Haiku 5.5](https://platform.claude.com/docs/en/models/haiku-5-5/overview) | Published customer trials cover CRM tasks and latency-sensitive agent turns, a useful starting point for replaying internal cases. | The tokenizer and long-input price step can change actual cost substantially for large legacy prompts. | [HubSpot simulated CRM benchmark](benchmarks.md#benchmark-hubspot-crm) [92.8%](https://www.anthropic.com/claude/haiku) | [up to 2.5×](https://www.anthropic.com/claude/haiku) · per agent turn vs. Asana’s undisclosed production model | $0.3 (S) · Anthropic |
| [DeepSeek V4.1 Flash (1017)](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | Published results cover visual questions and developer tasks, useful when evaluating a single route for both classes of request. | The online name points to a checkpoint and can be reassigned. Cost savings depend on cache hits, request timing and generated length. | [Humanity’s Last Exam](benchmarks.md#benchmark-hle) [42.6%](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)<br>[DeepSWE v1.1](benchmarks.md#benchmark-deepswe-1-1) [77%](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | No speed data | $0.84 (S) · DeepSeek |
| [Gemma 4 E2B IT](https://huggingface.co/google/gemma-4-E2B-it) | Pilot short label extraction, lightweight accessibility captions or text summarization. | E2B denotes effective parameters; embeddings, modality adapter and KV cache still use memory. | [LiveCodeBench v6](benchmarks.md#benchmark-livecodebench-v6) [44%](https://huggingface.co/google/gemma-4-12B-it)<br>[MMMU Pro](benchmarks.md#benchmark-mmmu-pro) [44.2%](https://huggingface.co/google/gemma-4-12B-it) | No speed data | Local compute unpriced |
| [Granite 4.0 H Tiny](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | A compact baseline for text classification, extraction and retrieval-backed answers on private infrastructure. | The IBM card lists 12 supported languages. Validate Hungarian and any domain-specific terms on synthetic inputs. | [MMLU-Pro](benchmarks.md#benchmark-mmlu-pro) [44.94%](https://huggingface.co/ibm-granite/granite-4.0-h-tiny)<br>[BFCL v3](benchmarks.md#benchmark-bfcl-v3) [57.65%](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | No speed data | Unpublished |
| [Ministral 3 8B Instruct](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | A small GPU can support a local extraction prototype before the application sends any records to a provider. | Use benchmarks for the Instruct checkpoint. The separate Reasoning and Base variants have different scores. | [MATH Maj@1](benchmarks.md#benchmark-math-maj-1) [0.876 score (0–1)](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512)<br>[MM MTBench](benchmarks.md#benchmark-mm-mtbench) [8.08 score](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | No speed data | $0.33 (S) · Mistral AI |
| [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) | Low per-token charges make a labeled replay set practical for measuring routing accuracy across rare classes. | A strong software-engineering result does not establish reliable extraction from the portfolio's own messy inputs. | [DeepSWE 1.1](benchmarks.md#benchmark-deepswe-1-1) [66.6%](https://openai.com/index/introducing-gpt-6-sol-and-luna/) | [up to 2.5×](https://developers.openai.com/api/docs/guides/fast-mode) · OpenAI Fast vs. Standard, advertised tier-wide ceiling | $0.3 (S) · OpenAI |
| [Qwen2.5 7B Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) | Its official GPTQ-Int4 profile provides a measured starting point for single-GPU deployment and task-budget estimates. | Quantization or aggressive context expansion can change accuracy. Re-test both on the target device. | [HumanEval](benchmarks.md#benchmark-humaneval) [84.8%](https://arxiv.org/html/2412.15115v1) | [38.27 tokens/s](https://qwen.readthedocs.io/en/v2.5/benchmark/speed_benchmark.html) · one A100 80 GB, GPTQ-Int4, batch 1, 6,144 input tokens | Local compute unpriced |

<a name="model-anthropic-claude-haiku-5-5"></a>

<details>
<summary>Claude Haiku 5.5 — release details</summary>

Candidate for quick extraction and triage of customer records with well-defined fields.

- **Catalog ID:** `anthropic-claude-haiku-5-5` · **Developer:** Anthropic · **Tags:** CRM extraction, classification, low-latency tier, extraction
- **Inputs → outputs:** text, image → text
- **Context:** 1,000,000 tokens. 1M-token context window with up to 128,000 generated tokens. Reserve capacity for output, thinking, system instructions and tools.
- **License:** [Anthropic Commercial Terms](https://www.anthropic.com/legal/commercial-terms). Commercial Claude API use under the applicable commercial agreement and usage policy.
- **Popularity signal:** 3,504,798,096,414 tokens (2026-12-07 through 2026-12-13 UTC (inclusive)). Sum of prompt and completion tokens for the standard variant in OpenRouter’s published weekly rankings. The figure measures traffic on OpenRouter. [OpenRouter, 2026-12-14](https://openrouter.ai/rankings?view=week)
- **Anthropic · Claude API:** `claude-haiku-5-5` (snapshot). Listed for direct API access. Account limits, region and features depend on the provider contract. [Model](https://platform.claude.com/docs/en/models/haiku-5-5/overview) · [Quickstart](https://platform.claude.com/docs/en/get-started). Input / output $0.1 / $0.5 per million tokens. Estimated input / output / overall: $0.2 (S) / $0.1 (S) / $0.3 (S). Standard uncached rates for requests up to 100,000 input tokens. Above 100,000 input tokens the input/output rates are $0.50/$2.50 per million. Caching, batch and US-only processing have separate rates. [Pricing, 2026-12-14](https://platform.claude.com/docs/en/about-claude/pricing)
- **OpenRouter · OpenRouter API:** `anthropic/claude-haiku-5.5` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,000,000 tokens. [Model](https://openrouter.ai/anthropic/claude-haiku-5.5) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.1 / $0.5 per million tokens. Estimated input / output / overall: $0.2 (S) / $0.1 (S) / $0.3 (S). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
- **Run locally:** No downloadable weights documented for this release.
- **Source-reported — [HubSpot simulated CRM benchmark](benchmarks.md#benchmark-hubspot-crm):** 92.8 %. Tests CRM tasks in simulated HubSpot portals, including deal reporting and identifying stale records. HubSpot reported the mean of three runs on its simulated CRM portals. The result appears on Anthropic's product page. [Evidence](https://www.anthropic.com/claude/haiku)
- **Source-reported — Asana inference speed per agent turn:** 2.5 × upper bound. Asana reported up to this speedup per turn in its AI Teammates evaluation versus its undisclosed production model. End-to-end task latency is a separate measurement. [Evidence](https://www.anthropic.com/claude/haiku)
- **Interpreting performance:** These figures come from separate customer systems and baselines. Measure false-positive rates and end-to-end latency on the intended queue.
- **Risks:** An incorrect customer match can attach information to the wrong CRM record. Passing long customer histories can unexpectedly move a request into the higher pricing band.
- **Security and data handling:** Use pseudonymous identifiers, strict field validation and an approval step for CRM writes. Use scoped server-side Claude API credentials. Review the commercial retention agreement and keep raw customer prompts out of application logs.
- **Sources checked 2026-12-14:** [platform.claude.com/overview](https://platform.claude.com/docs/en/models/haiku-5-5/overview) · [platform.claude.com/pricing](https://platform.claude.com/docs/en/about-claude/pricing) · [www.anthropic.com/haiku](https://www.anthropic.com/claude/haiku) · [platform.claude.com/model-ids-and-versions](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions) · [www.anthropic.com/commercial-terms](https://www.anthropic.com/legal/commercial-terms) · [www.anthropic.com/aup](https://www.anthropic.com/legal/aup) · [privacy.claude.com/7996866-how-long-do-you-store-my-organization-s-data](https://privacy.claude.com/en/articles/7996866-how-long-do-you-store-my-organization-s-data)

</details>

<a name="model-deepseek-v4-1-flash-1017"></a>

<details>
<summary>DeepSeek V4.1 Flash (1017) — release details</summary>

Long-context text and image model designed for lower-cost reasoning and frequent requests.

- **Catalog ID:** `deepseek-v4-1-flash-1017` · **Developer:** DeepSeek · **Tags:** vision, long context, tool use, variable pricing
- **Inputs → outputs:** text, image → text
- **Context:** 1,048,576 tokens. 1M published context, 1048576 configured positions. The direct shared API lists up to 384K output within the context window.
- **License:** [MIT](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017). Commercial use permitted under the MIT license. Retain the copyright and license notice.
- **Popularity signal:** 508,849 downloads (rolling 30 days). Download events for the October 17 Flash update. This excludes the previous Flash checkpoint’s downloads and hosted inference traffic. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- **Ollama (local):** `ollama run deepseek-v4.1-flash:763b-a16b-1017-mxfp8`. 511 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/deepseek-v4.1-flash:763b-a16b-1017-mxfp8)
- **Ollama Cloud:** `ollama run deepseek-v4.1-flash:1017-cloud`. [Ollama tag](https://ollama.com/library/deepseek-v4.1-flash:1017-cloud)
- **DeepSeek · DeepSeek API:** `deepseek-flash` (alias). Documented hosted alias. Reconfirm which checkpoint it serves before comparing outcomes. [Model](https://api-docs.deepseek.com/quick_start/pricing/) · [Quickstart](https://api-docs.deepseek.com/). Input / output $0.3 / $1.2 per million tokens. Estimated input / output / overall: $0.6 (S) / $0.24 (S) / $0.84 (S). Peak UTC windows are weekdays 01:00–04:00 and 06:00–10:00, excluding Chinese public holidays. Displayed rates are peak cache-miss input and output, in USD per million. Off-peak rates are $0.15/$0.60. Peak/off-peak cached input is $0.006/$0.003. Old V4 Flash IDs now route to the 1017 model. [Pricing, 2026-12-14](https://api-docs.deepseek.com/quick_start/pricing/)
- **Ollama · Ollama Cloud:** `deepseek-v4.1-flash:1017-cloud` (versioned). Use the documented tag through the signed-in Ollama client or its local HTTP API. The request runs in Ollama Cloud. [Model](https://ollama.com/library/deepseek-v4.1-flash:1017-cloud) · [Quickstart](https://docs.ollama.com/cloud). Input / output $0.3 / $1.2 per million tokens. Estimated input / output / overall: $0.6 (S) / $0.24 (S) / $0.84 (S). Standard pay-as-you-go USD per million uncached input and output tokens. Plan credits may apply. Off-peak rates are half the displayed price; check Ollama’s UTC schedule. [Pricing, 2026-12-14](https://ollama.com/pricing)
- **Run locally:** [`deepseek-ai/DeepSeek-V4.1-Flash-1017`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) · [Runtime instructions](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4.1-Flash). vLLM or the publisher’s reference implementation
- **Local options:** [vLLM](local-runtimes.md#vllm). [Local setup index](local-runtimes.md#model-deepseek-v4-1-flash-1017)
- **Hardware:** artifact 510.3 GB (Release labeled FP8 with mixed-precision components). 48 model shards total 510.30 GB. vLLM documents a 768 GB, four-GB200 tray or an eight-H200 node as hardware examples. Host offload and the KV cache change GPU memory requirements. [Hardware source](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4.1-Flash)
- **Source-reported — [Humanity’s Last Exam](benchmarks.md#benchmark-hle):** 42.6 %. Tests whether a model can answer expert-written questions across academic fields, including questions with images. October 17 release, all modalities, without tools. Its text-only subset scored 44.0. [Evidence](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- **Source-reported — [DeepSWE v1.1](benchmarks.md#benchmark-deepswe-1-1):** 77 %. Tests whether an agent can complete long, multi-step engineering changes in an existing repository. Publisher result for the 1017 checkpoint using the Mini-SWE-V2 harness. [Evidence](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- **Interpreting performance:** The publisher reports shorter task execution than the prior checkpoint. Measure absolute latency for this build and workload; earlier Flash hardware benchmarks may describe different weights.
- **Risks:** Image resolution can affect fine chart details. Long chains of tool calls can exhaust a task budget despite low per-token prices.
- **Security and data handling:** Enforce a per-request token limit and bounded tool budget. Validate document-derived actions separately from model output.
- **Sources checked 2026-12-14:** [huggingface.co/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) · [huggingface.co/08c8657f02291e11b6f6b63e0e16014f8e748518](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/tree/08c8657f02291e11b6f6b63e0e16014f8e748518) · [recipes.vllm.ai/DeepSeek-V4.1-Flash](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4.1-Flash) · [api-docs.deepseek.com/pricing](https://api-docs.deepseek.com/quick_start/pricing/) · [api-docs.deepseek.com/documentation](https://api-docs.deepseek.com/) · [huggingface.co/config.json](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/raw/main/config.json)

</details>

<a name="model-google-gemma-4-e2b-it"></a>

<details>
<summary>Gemma 4 E2B IT — release details</summary>

A small instruction-tuned Gemma for short text, speech or visual tasks on an edge system.

- **Catalog ID:** `google-gemma-4-e2b-it` · **Developer:** Google · **Tags:** volume, documents, coding, edge
- **Inputs → outputs:** text, image, audio, video → text
- **Context:** 131,072 tokens. Publisher maximum shared context; video is sampled as frames. The memory guide below does not include that maximum context.
- **License:** [Apache-2.0](https://huggingface.co/google/gemma-4-E2B-it). Commercial use is permitted subject to the Apache 2.0 license, including applicable redistribution and notice requirements.
- **Popularity signal:** 2,581,611 downloads (rolling 30 days). Tracks downloads of this instruction-tuned edge checkpoint. Installs from mobile packages and separate runtime conversions are outside the count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/google/gemma-4-E2B-it)
- **Ollama (local):** `ollama run gemma4:e2b-it-q4_K_M`. 4.6 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/gemma4:e2b-it-q4_K_M)
- **Expected cost:** No verified metered API price. Local compute, power and infrastructure costs depend on the deployment.
- **Run locally:** [`google/gemma-4-E2B-it`](https://huggingface.co/google/gemma-4-E2B-it) · [Runtime instructions](https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf). llama.cpp with the publisher's QAT GGUF and associated multimodal projector
- **Local options:** [llama.cpp](local-runtimes.md#llamacpp), [LM Studio](https://lmstudio.ai/models/google/gemma-4-e2b). [Local setup index](local-runtimes.md#model-google-gemma-4-e2b-it)
- **Hardware:** artifact 4.336 GB, VRAM 2.9 GB (Q4_0). Google estimates 2.9 GB to load Q4_0 weights on an accelerator, with its published 20% loading allowance. KV cache, runtime buffers and the chosen multimodal workload are extra. The separate 4.336 GB on-disk figure totals the two official GGUF files including the projector. [Hardware source](https://gemma.ai/models/gemma-4/)
- **Source-reported — [LiveCodeBench v6](benchmarks.md#benchmark-livecodebench-v6):** 44 %. Tests code generation on dated competitive-programming problems from the v6 release. Google instruction-tuned release evaluation, LiveCodeBench version 6. The published full-model score is not a Q4_0 GPU measurement. [Evidence](https://huggingface.co/google/gemma-4-12B-it)
- **Source-reported — [MMMU Pro](benchmarks.md#benchmark-mmmu-pro):** 44.2 %. Tests college-level subject questions that require visual evidence across many academic disciplines. Google's vision evaluation for the instruction-tuned checkpoint; no test on the quantized artifact is implied. [Evidence](https://huggingface.co/google/gemma-4-12B-it)
- **Interpreting performance:** Quality is reported for the named instruction-tuned release. Measure latency and task quality again with the exact quantization, projector, device, and prompt size.
- **Risks:** Embedded text can influence the answer as an instruction; a model can also invent content absent from the source. A model-preferred language can mask errors in Hungarian names, units and dates.
- **Security and data handling:** Treat documents and visual or audio instructions as untrusted data. Remove sensitive source media from logs and require source-region review for consequential extracted fields.
- **Sources checked 2026-12-14:** [huggingface.co/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it) · [gemma.ai/gemma-4](https://gemma.ai/models/gemma-4/) · [huggingface.co/gemma-4-E2B-it-qat-q4_0-gguf](https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf) · [huggingface.co/main](https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf/tree/main) · [huggingface.co/gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it)

</details>

<a name="model-granite-4-0-h-tiny"></a>

<details>
<summary>Granite 4.0 H Tiny — release details</summary>

7B instruction model combining attention, state-space layers and sparse experts, with about 1B active parameters.

- **Catalog ID:** `granite-4-0-h-tiny` · **Developer:** IBM · **Tags:** compact, hybrid architecture, extraction, tool calling, tool use
- **Inputs → outputs:** text → text
- **Context:** 131,072 tokens. The 128K window is 131072 positions in the released configuration. Local memory depends on sequence length and runtime.
- **License:** [Apache-2.0](https://huggingface.co/ibm-granite/granite-4.0-h-tiny). Commercial use permitted under Apache 2.0. Preserve applicable license and notice obligations when distributing.
- **Popularity signal:** 50,370 downloads (rolling 30 days). Download events for IBM’s H Tiny instruction checkpoint. H Tiny Base downloads and watsonx deployment traffic are outside this count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/ibm-granite/granite-4.0-h-tiny)
- **Ollama (local):** `ollama run granite4:tiny-h`. 4.2 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/granite4:tiny-h)
- **IBM · IBM watsonx.ai:** `ibm/granite-4-h-tiny-curated` (versioned). IBM lists the curated model for dedicated, single-tenant deploy-on-demand. Use the model ID when provisioning and the resulting deployment endpoint when invoking. [Model](https://www.ibm.com/docs/en/watsonx/saas?topic=models-get-model-information-code) · [Quickstart](https://www.ibm.com/docs/en/watsonx/saas?topic=applications-deploying-foundation-model-demand). Input / output unknown / unknown per million tokens. Estimated input / output / overall: unknown / unknown / unknown. IBM meters an active dedicated deployment by the hour, including idle time. There is no fixed input/output rate per million tokens. [Pricing, 2026-12-14](https://www.ibm.com/docs/en/watsonx/saas?topic=applications-deploying-foundation-model-demand)
- **Run locally:** [`ibm-granite/granite-4.0-h-tiny`](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) · [Runtime instructions](https://huggingface.co/ibm-granite/granite-4.0-h-tiny). Transformers with Granite hybrid model support
- **Local options:** [Transformers](local-runtimes.md#hugging-face-transformers). [Local setup index](local-runtimes.md#model-granite-4-0-h-tiny)
- **Hardware:** artifact 13.88 GB, VRAM 18 GB (BF16, 4,096 tokens). Three BF16 model shards total 13.88 GB. A single-stream 4K planning budget rounds 1.25 × shard bytes up to 18 GB to allow for runtime, caches and temporary activations. Confirm on target hardware. [Hardware source](https://huggingface.co/ibm-granite/granite-4.0-h-tiny)
- **Source-reported — [MMLU-Pro](benchmarks.md#benchmark-mmlu-pro):** 44.94 %. Tests academic knowledge and reasoning across 14 subjects using multiple-choice questions. IBM instruction-model evaluation table, H Tiny MoE column, five-shot chain-of-thought. [Evidence](https://huggingface.co/ibm-granite/granite-4.0-h-tiny)
- **Source-reported — [BFCL v3](benchmarks.md#benchmark-bfcl-v3):** 57.65 %. Tests whether a model chooses suitable functions and arguments and can carry out multi-turn tool calls. IBM instruction-model table, H Tiny MoE column, Berkeley Function Calling Leaderboard v3. [Evidence](https://huggingface.co/ibm-granite/granite-4.0-h-tiny)
- **Interpreting performance:** Scores apply to the instruction-tuned 7B checkpoint. Its separately named base weights have different performance.
- **Risks:** Sparse activation reduces compute but does not reduce required storage to 1B parameters. Tool and extraction errors can be consequential despite valid output syntax.
- **Security and data handling:** Require application-side schema validation and allowlisted actions. Place local serving and retrieval behind the data owner’s access controls.
- **Sources checked 2026-12-14:** [huggingface.co/granite-4.0-h-tiny](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) · [huggingface.co/791e0d3d28c86e106c9b6e0b4cecdee0375b6124](https://huggingface.co/ibm-granite/granite-4.0-h-tiny/tree/791e0d3d28c86e106c9b6e0b4cecdee0375b6124) · [www.ibm.com/saas](https://www.ibm.com/docs/en/watsonx/saas?topic=models-get-model-information-code) · [www.ibm.com/saas](https://www.ibm.com/docs/en/watsonx/saas?topic=applications-deploying-foundation-model-demand) · [huggingface.co/config.json](https://huggingface.co/ibm-granite/granite-4.0-h-tiny/raw/main/config.json) · [www.ibm.com/saas](https://www.ibm.com/docs/en/watsonx/saas?topic=services-regional-availability-features)

</details>

<a name="model-ministral-3-8b-instruct"></a>

<details>
<summary>Ministral 3 8B Instruct — release details</summary>

Compact instruction-tuned text and vision model designed for local and distributed inference.

- **Catalog ID:** `ministral-3-8b-instruct` · **Developer:** Mistral AI · **Tags:** compact, edge inference, vision, structured output
- **Inputs → outputs:** text, image → text
- **Context:** 262,144 tokens. Published model and text config support 262144 positions. A 12 GB serving setup does not imply full-context throughput.
- **License:** [Apache-2.0](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512). Commercial use permitted under Apache 2.0. Preserve applicable license and notice obligations when distributing.
- **Popularity signal:** 57,012 downloads (rolling 30 days). Download events for the 8B Instruct checkpoint. The Base, Reasoning and separately published quantized variants have independent counters. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/mistralai/Ministral-3-8B-Instruct-2512)
- **Ollama (local):** `ollama run ministral-3:8b-instruct-2512-q4_K_M`. 6 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/ministral-3:8b-instruct-2512-q4_K_M)
- **Mistral AI · La Plateforme API:** `ministral-8b-2512` (versioned). La Plateforme chat completions with an API key. [Model](https://docs.mistral.ai/models/model-cards/ministral-3-8b-25-12) · [Quickstart](https://docs.mistral.ai/inference/quickstarts/send-your-first-request). Input / output $0.15 / $0.15 per million tokens. Estimated input / output / overall: $0.3 (S) / $0.03 (S) / $0.33 (S). Standard API rates in USD per million uncached input and output tokens. [Pricing, 2026-12-14](https://docs.mistral.ai/inference/pricing)
- **Run locally:** [`mistralai/Ministral-3-8B-Instruct-2512`](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) · [Runtime instructions](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512). vLLM or Transformers
- **Local options:** [Transformers](local-runtimes.md#hugging-face-transformers), [vLLM](local-runtimes.md#vllm), [LM Studio](https://lmstudio.ai/models/mistralai/ministral-3-8b). [Local setup index](local-runtimes.md#model-ministral-3-8b-instruct)
- **Hardware:** artifact 10.42 GB, VRAM 12 GB (FP8). The three model shards total 10.42 GB. Mistral reports a 12 GB FP8 fit, without a batch-size or context guarantee. [Hardware source](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512)
- **Source-reported — [MATH Maj@1](benchmarks.md#benchmark-math-maj-1):** 0.876 score (0–1). Tests solutions to competition mathematics problems with a reference final answer. Instruct comparison table, 8B checkpoint only. [Evidence](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512)
- **Source-reported — [MM MTBench](benchmarks.md#benchmark-mm-mtbench):** 8.08 score. Tests open-ended, multi-turn conversations about images, including follow-up instructions. Instruct comparison table for the 8B vision-language checkpoint. [Evidence](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512)
- **Interpreting performance:** Compare agreement on representative scans and short outputs before using raw tokens per second as a selection criterion.
- **Risks:** Small changes in resizing can obscure narrow or dense images. Short structured responses can still contain unsupported values.
- **Security and data handling:** Validate returned keys and data types and redact originals from routine logs. Keep local image handling inside the same access boundary as source documents.
- **Sources checked 2026-12-14:** [huggingface.co/Ministral-3-8B-Instruct-2512](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) · [huggingface.co/d2ff65a33fc5f72d77a65a2bc366feefd44ca320](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512/tree/d2ff65a33fc5f72d77a65a2bc366feefd44ca320) · [docs.mistral.ai/ministral-3-8b-25-12](https://docs.mistral.ai/models/model-cards/ministral-3-8b-25-12) · [docs.mistral.ai/send-your-first-request](https://docs.mistral.ai/inference/quickstarts/send-your-first-request) · [docs.mistral.ai/pricing](https://docs.mistral.ai/inference/pricing)

</details>

<a name="model-openai-gpt-6-luna"></a>

<details>
<summary>GPT-6 Luna — release details</summary>

Low-cost candidate for classifying incoming requests or extracting short structured records at high volume.

- **Catalog ID:** `openai-gpt-6-luna` · **Developer:** OpenAI · **Tags:** routing, automation, structured output
- **Inputs → outputs:** text, image → text
- **Context:** 1,050,000 tokens. 1,050,000 total tokens with up to 128,000 output tokens. Large requests can cross a separate pricing threshold.
- **License:** [OpenAI Services Agreement](https://openai.com/policies/services-agreement/). Commercial API use under the applicable OpenAI business agreement and usage policies.
- **Popularity signal:** 8,399,208,425,234 tokens (2026-12-07 through 2026-12-13 UTC (inclusive)). Sum of prompt and completion tokens for the standard variant in OpenRouter’s published weekly rankings. The figure measures traffic on OpenRouter. [OpenRouter, 2026-12-14](https://openrouter.ai/rankings?view=week)
- **OpenAI · OpenAI API:** `gpt-6-luna` (versioned). Listed for direct API access. Account limits, region and features depend on the provider contract. [Model](https://developers.openai.com/api/docs/models/gpt-6-luna) · [Quickstart](https://developers.openai.com/api/docs/quickstart). Input / output $0.1 / $0.5 per million tokens. Estimated input / output / overall: $0.2 (S) / $0.1 (S) / $0.3 (S). Standard processing, uncached text input and generated text output. Requests exceeding 272,000 input tokens are priced at twice the input rate and 1.5 times the output rate across the entire request. Cached inputs and alternative service tiers have separate prices. [Pricing, 2026-12-14](https://developers.openai.com/api/docs/models/gpt-6-luna)
- **OpenRouter · OpenRouter API:** `openai/gpt-6-luna` (alias). Requires an OpenRouter key. Confirm the selected upstream provider, retention policy and regional availability. Context advertised by OpenRouter: 1,050,000 tokens. [Model](https://openrouter.ai/openai/gpt-6-luna) · [Quickstart](https://openrouter.ai/docs/quickstart). Input / output $0.1 / $0.5 per million tokens. Estimated input / output / overall: $0.2 (S) / $0.1 (S) / $0.3 (S). Advertised model-level prompt and completion rates from the OpenRouter catalog. The selected upstream, cache, promotions, extra tools and credits can affect the actual invoice. [Pricing, 2026-12-14](https://openrouter.ai/api/v1/models)
- **Run locally:** No downloadable weights documented for this release.
- **Source-reported — [DeepSWE 1.1](benchmarks.md#benchmark-deepswe-1-1):** 66.6 %. Tests whether an agent can complete long, multi-step engineering changes in an existing repository. OpenAI evaluated Luna at max reasoning effort on long-horizon software-engineering tasks. This is a task-completion benchmark. [Evidence](https://openai.com/index/introducing-gpt-6-sol-and-luna/)
- **Source-reported — Fast service tier advertised speedup:** 2.5 × upper bound. General OpenAI Fast tier maximum versus Standard. The provider gives this service-wide ceiling without a model-specific throughput measurement. [Evidence](https://developers.openai.com/api/docs/guides/fast-mode)
- **Interpreting performance:** A maximum-effort benchmark is a poor proxy for a short classification request. Measure class-level accuracy and end-to-end p95 in the target service.
- **Risks:** Small error rates can generate many incorrect actions at volume. An unsupported class can receive a plausible in-vocabulary label.
- **Security and data handling:** Validate structured responses against an allowlist and route uncertain or high-impact decisions to review. OpenAI documents endpoint-specific abuse-monitoring retention and application state. Verify project retention settings and endpoint eligibility before sending customer content.
- **Sources checked 2026-12-14:** [developers.openai.com/gpt-6-luna](https://developers.openai.com/api/docs/models/gpt-6-luna) · [openai.com/introducing-gpt-6-sol-and-luna](https://openai.com/index/introducing-gpt-6-sol-and-luna/) · [developers.openai.com/pricing](https://developers.openai.com/api/docs/pricing) · [developers.openai.com/changelog](https://developers.openai.com/api/docs/changelog) · [openai.com/services-agreement](https://openai.com/policies/services-agreement/) · [openai.com/usage-policies](https://openai.com/policies/usage-policies/) · [developers.openai.com/your-data](https://developers.openai.com/api/docs/guides/your-data) · [developers.openai.com/fast-mode](https://developers.openai.com/api/docs/guides/fast-mode)

</details>

<a name="model-qwen-qwen2-5-7b-instruct"></a>

<details>
<summary>Qwen2.5 7B Instruct — release details</summary>

A general instruction model for short answers, structured text and code helpers.

- **Catalog ID:** `qwen-qwen2-5-7b-instruct` · **Developer:** Qwen (Alibaba Cloud) · **Tags:** volume, coding, multilingual, consumer-gpu
- **Inputs → outputs:** text → text
- **Context:** 131,072 tokens. Publisher supports up to 131,072 tokens with YaRN and up to 8,192 generated tokens; standard configuration is 32,768.
- **License:** [Apache-2.0](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct). Commercial use is permitted subject to the Apache 2.0 license, including applicable redistribution and notice requirements.
- **Popularity signal:** 4,945,526 downloads (rolling 30 days). Tracks interest in the standard 7B instruct checkpoint. Separately published GPTQ and GGUF packages have independent counters. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/Qwen/Qwen2.5-7B-Instruct)
- **Ollama (local):** `ollama run qwen2.5:7b-instruct`. 4.7 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/qwen2.5:7b-instruct)
- **Expected cost:** No verified metered API price. Local compute, power and infrastructure costs depend on the deployment.
- **Run locally:** [`Qwen/Qwen2.5-7B-Instruct`](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) · [Runtime instructions](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GPTQ-Int4). Transformers and compatible GPTQ kernels
- **Local options:** [Transformers](local-runtimes.md#hugging-face-transformers), [LM Studio](https://lmstudio.ai/models/qwen/qwen2.5-7b). [Local setup index](local-runtimes.md#model-qwen-qwen2-5-7b-instruct)
- **Hardware:** artifact 5.575 GB, VRAM 6.52 GB (GPTQ-Int4, 6,144 tokens). Qwen measured 6.52 GB on one A100 80 GB, batch 1, 6,144 input tokens and 2,048 generated tokens. This is measured usage on that device, not a 16 GB consumer-card latency benchmark. The two GPTQ weight shards total 5.575 GB on disk. [Hardware source](https://qwen.readthedocs.io/en/v2.5/benchmark/speed_benchmark.html)
- **Source-reported — [HumanEval](benchmarks.md#benchmark-humaneval):** 84.8 %. Tests whether a model can implement a short Python function from its signature and docstring. Qwen2.5 technical report, comparison of 7B instruction-tuned checkpoints. Score belongs to the publisher's standard model evaluation; it was not remeasured at GPTQ-Int4. [Evidence](https://arxiv.org/html/2412.15115v1)
- **Source-reported — Inference speed:** 38.27 tokens/s. Transformers 4.46.0, single NVIDIA A100 80 GB, GPTQ-Int4, batch 1, 6,144 input tokens and 2,048 generated. Same row reports 6.52 GB GPU memory. [Evidence](https://qwen.readthedocs.io/en/v2.5/benchmark/speed_benchmark.html)
- **Interpreting performance:** Use this benchmark to plan memory validation. Compare speed locally using the same input and output lengths.
- **Risks:** Long-form markup can be syntactically valid but semantically wrong. Code completions can refer to nonexistent or incompatible APIs.
- **Security and data handling:** Parse output against the application schema. Run generated code and tests in an isolated workspace with synthetic fixtures.
- **Sources checked 2026-12-14:** [huggingface.co/Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) · [huggingface.co/Qwen2.5-7B-Instruct-GPTQ-Int4](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GPTQ-Int4) · [huggingface.co/main](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GPTQ-Int4/tree/main) · [qwen.readthedocs.io/speed_benchmark.html](https://qwen.readthedocs.io/en/v2.5/benchmark/speed_benchmark.html) · [arxiv.org/2412.15115v1](https://arxiv.org/html/2412.15115v1)

</details>

[Back to task groups](#grouped-comparisons) · [Contents](#contents)

<!-- END MODEL TABLES -->

## Three selection examples

### Extracting facts from private Hungarian journal entries

If entries must stay on the workstation, filter for downloadable weights and run the entire pipeline locally, including logs, evaluation and any fallback. Shortlist **Gemma 4 E2B IT** for a small footprint and **Qwen2.5-7B-Instruct** for a larger multilingual baseline. A multilingual model card alone cannot establish that the model understands Hungarian negation, decimal commas, or dates. The choice turns on how often it invents a fact or confuses an observation with a plan.

Use 30 invented entries, including *„Nem futottam, csak holnap tervezem”* and *„Reggel 72,4 kg voltam”*. Predefine the allowed JSON fields, accepted values and correct empty cases. Compare schema validity, field-level accuracy, false positives and peak memory. Reject an extractor that converts a planned run into a completed activity. Preserve the app’s human review step before writing an entry.

### Reviewing code on a workstation with 16 GB of VRAM

Start with **Qwen2.5-7B-Instruct** at a documented 4-bit setting and **gpt-oss-20b** with a compatible MXFP4 runtime. Qwen has measurements at multiple input lengths. OpenAI quotes approximately 16 GB of VRAM for its Transformers configuration, leaving little headroom on a 16 GB card. Check the GPU architecture, runtime and free memory before choosing that path. A smaller model that fits the diff and the tests may give a better review than a larger one forced to truncate them. [Qwen inference measurements](https://qwen.readthedocs.io/en/v2.5/benchmark/speed_benchmark.html) · [gpt-oss runtime and hardware](https://developers.openai.com/cookbook/articles/gpt-oss/run-transformers)

Use ten synthetic diffs with known correctness issues and five clean controls. Give both models the same diff, surrounding code, context limit and output budget. Count verified findings and false alarms; measure peak VRAM, first-token latency and total time. Run at batch size one with offload disabled if the requirement is GPU-only. Treat any out-of-memory result at the target context as a failed fit.

### Summarizing a high volume of documents through an API

For a paid text-only workflow, compare **GPT-6 Luna**, **Claude Haiku 5.5** and **Gemini 3.8 Flash**. For scanned originals, first establish whether the same OCR pipeline or native document input will be used. Choose the combination with the lowest cost per **accepted** summary that meets the factual accuracy and latency targets.

Start with 30 synthetic documents containing dates, amounts, tables and conflicting statements. Score fact preservation and unsupported claims against an answer key. Measure p50/p95 latency, billable tokens, retries and rejected summaries. For 1,000 documents averaging 2,000 billed input and 200 billed output tokens, the standard text charge is `2 × input_rate + 0.2 × output_rate` when rates are per million tokens. Apply the actual provider’s billing rules for extra reasoning, long context, caching, batching and image inputs. Data terms and region still apply to the chosen endpoint.

## Use the catalog in code

From this directory, the Python 3 standard-library tool validates the records and the generated comparison tables. Filters combine and return a JSON array of release IDs.

```bash
python3 catalog_tool.py
python3 catalog_tool.py --access api_only
python3 catalog_tool.py --provider Oracle --source managed_api
python3 catalog_tool.py --provider Ollama --source ollama_local
python3 catalog_tool.py --source ollama_cloud
python3 catalog_tool.py --source direct_api --min-context-tokens 128000
python3 catalog_tool.py --tag extraction --provider Oracle
python3 catalog_tool.py --tag coding --max-vram-gb 16
python3 catalog_tool.py --group documents
```

With `jq`, return the provider-specific model IDs and the applicable rate conditions directly:

```bash
jq '.models[] | select(.group == "volume") | .name as $model |
    .routes[] | {model: $model, provider, model_id, pricing}' catalog.json
```

To compare the five most-downloaded publisher checkpoints in this edition, filter to the same observation before sorting.

```bash
jq '[.models[] | select(.popularity.metric == "weight_downloads_30d") |
    {model: .name, downloads: .popularity.value}] | sort_by(-.downloads) | .[:5]' catalog.json
```

### Providers and context windows

`access_sources` names the company or organization, service, exact identifier, source type, instructions and link for each verified route. Use `direct_api` for the developer’s own endpoint and `managed_api` for a serving partner such as Oracle or Groq. `weight_download` points to the publisher’s files on Hugging Face. `ollama_local` identifies a downloadable Ollama package with a runnable tag. `ollama_cloud` sends inference to Ollama’s hosted service and requires an account. The same model can appear under several sources. A missing source means this edition has no verified entry for it.

The comparison table links each local Ollama package to its exact registry tag and shows the available memory guidance. A documented fit applies to the package and configuration described by its source. **Minimum unverified** means the catalog has no qualifying memory figure for that tag. The detailed profile lists download size separately, identifies community packages, and gives the exact run command. Larger context windows need more runtime memory. Review community package provenance and license terms before running a build. [Ollama context length](https://docs.ollama.com/context-length)

When used with `--source ollama_local` or `--provider Ollama`, `--max-vram-gb` requires a VRAM figure for the tagged Ollama package. RAM, unified memory, and unspecified memory figures still appear in the table for manual selection. An example GPU filter is `python3 catalog_tool.py --source ollama_local --max-vram-gb 80`.

The tables use compact context labels such as 256k for 262,144 tokens. The model details and `catalog.json` preserve the exact token limits. The profile explains input and output limits, extension settings and endpoint differences where known. Reserve space for the response, tool results and reasoning according to the provider’s rules. Local runtime defaults and available memory may reduce the usable window.

The [local model index](local-runtimes.md#locally-runnable-models) groups each downloadable release with its exact weights and setup instructions. In JSON, `weights.runtime_ids` identifies runtimes documented for those weights, `weights.lm_studio_url` links a checked desktop listing when available, and `access_sources` stores exact Ollama tags.

### Interpreting popularity

Each release has a dated `popularity` observation. Compare values only when the metric, platform and time window match. For downloadable releases the primary measure is the publisher checkpoint’s rolling 30-day Hugging Face download count. It measures requests for designated files. Automated downloads and repeated downloads can count, while mirrors, separately packaged Ollama models and existing local installations can serve users outside that count. The profile explains why the signal is relevant to that particular release. [Hugging Face download methodology](https://huggingface.co/docs/hub/models-download-stats)

For hosted releases, the public OpenRouter snapshot measures prompt and completion tokens from December 7 through 13, 2026 UTC. Seven releases have published coverage in this edition. The remaining three show unknown usage. Check the profile for shorter observation periods or rounded numbers. Token volume reflects activity on OpenRouter. Use that measure alongside task-specific evaluation, cost, and deployment constraints.

Source: OpenRouter (openrouter.ai/rankings), as of 2026-12-13. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The catalog selects releases and combines reported prompt and completion tokens where available. GPT-6.3 Astra keeps the rounded figure shown on the rankings page. [OpenRouter weekly rankings](https://openrouter.ai/rankings?view=week)

### Reading the evidence

- **Identity and access.** `id` is the catalog key. Pass a route’s exact `model_id` to that provider, or obtain weights from `weights.url`. A snapshot is pinned, a versioned ID identifies a named release, and an alias can change target. Confirm account entitlement and regional availability. `weights_only` means this edition documents weights and has no verified hosted route for that record.
- **Licensing.** The license object describes API service terms or the license on the specific downloadable release. Read the commercial conditions and any acceptable-use or attribution requirements. Downloadable weights alone do not establish that the training data, code and process satisfy an open-source AI definition. A hosted provider may impose additional terms on the same model.
- **Hardware.** `download_gb`, `ram_gb` and `vram_gb` refer to the artifact or configuration in the accompanying notes. Check precision, context, batch size and hardware architecture. The strict VRAM filter includes only published or measured **inference** configurations; loading estimates, weight-only figures and missing measurements are excluded. It provides candidates for a workstation test. CPU offload changes latency and RAM demand. A hosted-only release has `weights: null`.
- **Price and performance.** Prices are dated, route-specific USD per million tokens when available on that basis. A null value means unknown or inapplicable; it never means free. Each quality score keeps its unit, test conditions, and original evidence. Its `benchmark_id` points to a definition under `benchmarks` in `catalog.json`. The [benchmark guide](benchmarks.md) explains what the test measures and where it is useful. Compare numbers only when benchmark version, settings, tools, scoring and precision agree. A provider’s maximum throughput and an app’s observed latency are different measurements. This edition contains no Q Solutions inference measurements.
- **Security.** Check the proposed route’s terms for training use, retention, region and subprocessors. If it will handle sensitive input, include third-party tools, diagnostic logs, caches and backups in the review. For a tool-enabled app, constrain tool permissions and validate proposed actions. For self-hosting, record the exact artifact and revision, review any code required to load it, and control downloads and telemetry.

## Expected cost

The estimate uses one reference workload for every metered route: 1,000 requests with 2,000 billable input and 200 billable output tokens each (2 million input and 0.2 million output total). Every amount is in USD. Multiply each token total by its published per-million rate, then add the two charges. Assign the band to each charge separately using its unrounded amount.

| S | M | L | XL | XXL |
| --- | --- | --- | --- | --- |
| Under $1 | $1 to under $3 | $3 to under $10 | $10 to under $20 | $20 or more |

For example, Anthropic’s Fable rates of $8 input and $40 output per million yield **$16 (XL) input, $8 (L) output and $24 (XXL) overall**. An app with a different token mix should use the raw rates. Estimates use the price conditions on that route and exclude taxes, retries, extra tools and infrastructure. Unpublished tariffs, dedicated capacity, subscriptions and the operating cost of local inference require a separate budget. Unknowns have no band. The JSON stores the assumptions in `cost_policy` and the three results in each API route’s `expected_cost`. [Anthropic pricing for Fable](https://www.anthropic.com/claude/fable)

## Updating an entry

Check the publisher’s current model card, license, lifecycle information and pricing for the route you are changing. Record which endpoint or quantized artifact each claim applies to and update the verification date. Use `null` and explain the gap for unavailable numbers. Keep the release ID stable when adding a provider route. Add a new record when the underlying model release changes.

Use `performance[].kind` to label each measurement as `quality`, `output_throughput`, `time_to_first_token`, or `relative_speed`. List quality scores in the order readers should see them. Set `benchmark_id` to the matching key in `benchmarks`. For a new test or scoring revision, add a definition with a purpose, scoring method, strength, limitation, and primary source. For speed measurements, use `speed_context` to name the provider, hardware, or comparison baseline.

Edit `catalog.json`, run `python3 catalog_tool.py --write-tables`, and review the generated changes. Run `python3 catalog_tool.py` to check the catalog and `python3 -m unittest -v test_catalog_tool` to verify the grouped tables, model profiles, and benchmark links. An app adopting a model should keep its own evaluation results, model configuration and rollback reference with its code.
