# Capability matrix

[Catalog](README.md) · [Tiers](tiers.md) · [Top 5](top-5.md)

[Inputs](#inputs) · [Outputs](#outputs) · [Tasks](#tasks) · [API features](#api-features) · [Tools](#tools) · [Customization and access](#customization-and-access)

**Yes** = Supported · **Ltd** = Limited · **Tool** = Tool-based · **No** = Unsupported · **—** = Undocumented

Select a cell for the source and a model for the applicable endpoint or runtime. Task support means the publisher describes or evaluates that task. It does not imply a quality threshold. Outputs refer to model responses or explicit tools. Writing text in a file format does not establish a document export feature.

## Inputs

| Release | Text input | Image input | Audio input | Video input | Document input |
| --- | --- | --- | --- | --- | --- |
| [A.X-K2](models/sk-telecom-a-x-k2.md) | [Yes](https://huggingface.co/skt/A.X-K2) | [No](https://huggingface.co/skt/A.X-K2) | [No](https://huggingface.co/skt/A.X-K2) | [No](https://huggingface.co/skt/A.X-K2) | — |
| [Agnes 2.5 Pro Theta](models/sapiens-ai-agnes-2-5-pro-theta.md) | — | — | — | — | — |
| [Amazon Ergo](models/amazon-ergo.md) | [Yes](https://huggingface.co/Amazon-FMR/Ergo) | — | — | — | — |
| [Apodex 1.1](models/apodex-1-1.md) | [Yes](https://platform.apodex.ai/docs/models) | [Yes](https://platform.apodex.ai/docs/models) | — | — | — |
| [Beam 1.0](models/reflection-beam-1-0.md) | [Yes](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | — | — | — | — |
| [Beam 2.0 (Pre-RL Checkpoint)](models/reflection-beam-2-0-pre-rl-checkpoint.md) | — | — | — | — | — |
| [Claude Fable 5.2](models/anthropic-claude-fable-5-2.md) | [Yes](https://platform.claude.com/docs/en/models/fable-5-2/overview) | [Yes](https://platform.claude.com/docs/en/models/fable-5-2/overview) | — | — | [Yes](https://platform.claude.com/docs/en/build-with-claude/pdf-support) |
| [Claude Haiku 5.5](models/anthropic-claude-haiku-5-5.md) | [Yes](https://platform.claude.com/docs/en/models/haiku-5-5/overview) | [Yes](https://platform.claude.com/docs/en/models/haiku-5-5/overview) | — | — | [Yes](https://platform.claude.com/docs/en/build-with-claude/pdf-support) |
| [Claude Opus 5.5](models/anthropic-claude-opus-5-5.md) | [Yes](https://platform.claude.com/docs/en/models/opus-5-5/overview) | [Yes](https://platform.claude.com/docs/en/models/opus-5-5/overview) | — | — | [Yes](https://platform.claude.com/docs/en/build-with-claude/pdf-support) |
| [Claude Sonnet 5.5](models/anthropic-claude-sonnet-5-5.md) | [Yes](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) | [Yes](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) | — | — | [Yes](https://platform.claude.com/docs/en/build-with-claude/pdf-support) |
| [Command A (March 2025)](models/cohere-command-a-03-2025.md) | [Yes](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) | [No](https://docs.cohere.com/docs/command-a) | — | — | — |
| [Command A Vision (July 2025)](models/cohere-command-a-vision-07-2025.md) | [Yes](https://huggingface.co/CohereLabs/command-a-vision-07-2025) | [Yes](https://huggingface.co/CohereLabs/command-a-vision-07-2025) | — | — | — |
| [Command A+](models/cohere-command-a.md) | [Yes](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) | [Yes](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) | — | — | — |
| [DeepSeek V4 Pro (0813)](models/deepseek-v4-pro-0813.md) | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) | — | — | — | — |
| [DeepSeek V4.1 Flash (1017)](models/deepseek-v4-1-flash-1017.md) | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | — | — | — |
| [DeepSeek V4.1 Flash 1214](models/deepseek-v4-1-flash-1214.md) | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | — | — | — |
| [Devstral Small 2 (24B Instruct 2512)](models/devstral-small-2.md) | [Yes](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | [Yes](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | — | — | — |
| [ERNIE 5.5 Flash Preview](models/baidu-ernie-5-5-flash-preview.md) | [Yes](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) | — | — | — | — |
| [Gemini 3.5 Flash-Lite](models/google-gemini-3-5-flash-lite.md) | [Yes](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | [Yes](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | [Yes](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | [Yes](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | [Yes](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) |
| [Gemini 3.8 Flash](models/google-gemini-3-8-flash.md) | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) |
| [Gemini 4 Argon](models/google-gemini-4-argon.md) | [Yes](https://aistudio.google.com/docs/models/gemini-4-argon) | [Yes](https://aistudio.google.com/docs/models/gemini-4-argon) | [Yes](https://aistudio.google.com/docs/models/gemini-4-argon) | [Yes](https://aistudio.google.com/docs/models/gemini-4-argon) | [Yes](https://aistudio.google.com/docs/models/gemini-4-argon) |
| [Gemini 4 Carbon](models/google-gemini-4-carbon.md) | [Yes](https://aistudio.google.com/docs/models/gemini-4-carbon) | [Yes](https://aistudio.google.com/docs/models/gemini-4-carbon) | [Yes](https://aistudio.google.com/docs/models/gemini-4-carbon) | [Yes](https://aistudio.google.com/docs/models/gemini-4-carbon) | [Yes](https://aistudio.google.com/docs/models/gemini-4-carbon) |
| [Gemini 4 Hydrogen](models/google-gemini-4-hydrogen.md) | [Yes](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | [Yes](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | [Yes](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | [Yes](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | [Yes](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |
| [Gemini 4 Neon](models/google-gemini-4-neon.md) | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) |
| [Gemma 3 4B IT](models/google-gemma-3-4b-it.md) | [Yes](https://huggingface.co/google/gemma-3-4b-it) | [Yes](https://huggingface.co/google/gemma-3-4b-it) | — | — | — |
| [Gemma 4 12B IT](models/google-gemma-4-12b-it.md) | [Yes](https://huggingface.co/google/gemma-4-12B-it) | [Yes](https://huggingface.co/google/gemma-4-12B-it) | [Yes](https://huggingface.co/google/gemma-4-12B-it) | [Yes](https://huggingface.co/google/gemma-4-12B-it) | — |
| [Gemma 4 26B A4B IT](models/google-gemma-4-26b-a4b-it.md) | [Yes](https://huggingface.co/google/gemma-4-26B-A4B-it) | [Yes](https://huggingface.co/google/gemma-4-26B-A4B-it) | [No](https://huggingface.co/google/gemma-4-26B-A4B-it) | [Yes](https://huggingface.co/google/gemma-4-26B-A4B-it) | — |
| [Gemma 4 31B IT](models/google-gemma-4-31b-it.md) | [Yes](https://huggingface.co/google/gemma-4-31B-it) | [Yes](https://huggingface.co/google/gemma-4-31B-it) | [No](https://huggingface.co/google/gemma-4-31B-it) | [Yes](https://huggingface.co/google/gemma-4-31B-it) | — |
| [Gemma 4 E2B IT](models/google-gemma-4-e2b-it.md) | [Yes](https://huggingface.co/google/gemma-4-E2B-it) | [Yes](https://huggingface.co/google/gemma-4-E2B-it) | [Yes](https://huggingface.co/google/gemma-4-E2B-it) | [Yes](https://huggingface.co/google/gemma-4-E2B-it) | — |
| [Gemma 4 E4B IT](models/google-gemma-4-e4b-it.md) | [Yes](https://huggingface.co/google/gemma-4-E4B-it) | [Yes](https://huggingface.co/google/gemma-4-E4B-it) | [Yes](https://huggingface.co/google/gemma-4-E4B-it) | [Yes](https://huggingface.co/google/gemma-4-E4B-it) | — |
| [GLM-5.3-Flash](models/z-ai-glm-5-3-flash.md) | [Yes](https://huggingface.co/zai-org/GLM-5.3-Flash) | [Yes](https://huggingface.co/zai-org/GLM-5.3-Flash) | — | [Yes](https://openrouter.ai/api/v1/models) | — |
| [GLM-5.4](models/z-ai-glm-5-4.md) | [Yes](https://docs.z.ai/guides/llm/glm-5.4) | [Yes](https://docs.z.ai/guides/llm/glm-5.4) | — | [Yes](https://docs.z.ai/guides/llm/glm-5.4) | — |
| [GPT-5.4 mini](models/openai-gpt-5-4-mini.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | [Yes](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | [No](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | [No](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | — |
| [GPT-6 Luna](models/openai-gpt-6-luna.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-6-luna) | [Yes](https://developers.openai.com/api/docs/models/gpt-6-luna) | [No](https://developers.openai.com/api/docs/models/gpt-6-luna) | [No](https://developers.openai.com/api/docs/models/gpt-6-luna) | — |
| [GPT-6.1 Terra](models/openai-gpt-6-1-terra.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | [No](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | [No](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | — |
| [GPT-6.2 Sol](models/openai-gpt-6-2-sol.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | [No](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | [No](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | — |
| [GPT-6.3 Astra](models/openai-gpt-6-3-astra.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | — |
| [gpt-oss-120b](models/openai-gpt-oss-120b.md) | [Yes](https://huggingface.co/openai/gpt-oss-120b) | — | — | — | — |
| [gpt-oss-20b](models/openai-gpt-oss-20b.md) | [Yes](https://huggingface.co/openai/gpt-oss-20b) | — | — | — | — |
| [Granite 4.0 H Tiny](models/granite-4-0-h-tiny.md) | [Yes](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | — | — | — | — |
| [Grok 4.7](models/spacexai-grok-4-7.md) | [Yes](https://docs.x.ai/developers/models/grok-4.7) | [Yes](https://docs.x.ai/developers/models/grok-4.7) | — | — | — |
| [Inkling](models/thinking-machines-inkling.md) | [Yes](https://huggingface.co/thinkingmachines/Inkling) | [Yes](https://huggingface.co/thinkingmachines/Inkling) | [Yes](https://huggingface.co/thinkingmachines/Inkling) | — | — |
| [Inkling 2 Mini](models/thinking-machines-inkling-2-mini.md) | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | — | — | — |
| [Inkling 2 Small](models/thinking-machines-inkling-2-small.md) | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Small) | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Small) | — | — | — |
| [JoyAI-VL-Preview](models/joy-future-academy-joyai-vl-preview.md) | — | — | — | — | — |
| [JT-4.1 Flash 236B A21B](models/china-mobile-jt-4-1-flash-236b-a21b.md) | — | — | — | — | — |
| [K-EXAONE 2.0](models/lg-ai-research-k-exaone-2-0.md) | [Yes](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) | — | — | — | — |
| [K2 Horizon 0.9B](models/institute-of-foundation-models-k2-horizon-0-9b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-0.9B) | — | — | — | — |
| [K2 Horizon 3.7B](models/institute-of-foundation-models-k2-horizon-3-7b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-3.7B) | — | — | — | — |
| [K2 Horizon 32B](models/institute-of-foundation-models-k2-horizon-32b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-32B) | — | — | — | — |
| [K2 Horizon 375B A23B](models/institute-of-foundation-models-k2-horizon-375b-a23b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-375B-A23B) | — | — | — | — |
| [K2 Horizon 7B](models/institute-of-foundation-models-k2-horizon-7b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-7B) | — | — | — | — |
| [K2 Horizon MoVA 36B A4B](models/institute-of-foundation-models-k2-horizon-mova-36b-a4b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) | — | — | — | — |
| [Kimi K3.1 Pro](models/kimi-k3-1-pro.md) | [Yes](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | [Yes](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | — | [Yes](https://openrouter.ai/api/v1/models) | — |
| [LFM3-1.7B](models/liquid-ai-lfm3-1-7b.md) | [Yes](https://huggingface.co/LiquidAI/LFM3-1.7B) | — | — | — | — |
| [LFM3-VL-2B](models/liquid-ai-lfm3-vl-2b.md) | [Yes](https://huggingface.co/LiquidAI/LFM3-VL-2B) | [Yes](https://huggingface.co/LiquidAI/LFM3-VL-2B) | — | [Yes](https://huggingface.co/LiquidAI/LFM3-VL-2B) | — |
| [Ling 3.2 Air](models/inclusionai-ling-3-2-air.md) | [Yes](https://huggingface.co/inclusionAI/Ling-3.2-air) | [Yes](https://huggingface.co/inclusionAI/Ling-3.2-air) | — | — | — |
| [Ling 3.2 Flash](models/inclusionai-ling-3-2-flash.md) | [Yes](https://huggingface.co/inclusionAI/Ling-3.2-flash) | [Yes](https://huggingface.co/inclusionAI/Ling-3.2-flash) | — | [Yes](https://huggingface.co/inclusionAI/Ling-3.2-flash) | — |
| [Llama 3.2 3B Instruct](models/meta-llama-llama-3-2-3b-instruct.md) | [Yes](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | — | — | — | — |
| [Llama 3.3 70B Instruct](models/meta-llama-llama-3-3-70b-instruct.md) | [Yes](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | — | — | — | — |
| [Mi:dm K 3.0 Pro](models/kt-midm-k-3-0-pro.md) | [Yes](https://tokenfactory.kt.com/models/kt/midm-k-3.0-pro) | — | — | — | — |
| [MiMo-V2.6-Flash](models/xiaomi-mimo-v2-6-flash.md) | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | — |
| [MiMo-V2.6-Pro](models/xiaomi-mimo-v2-6-pro.md) | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) | — |
| [MiniCPM5-15B-A2.5B](models/openbmb-minicpm5-15b-a2-5b.md) | [Yes](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | — | — | — | — |
| [MiniMax-M3.1-Flash](models/minimax-m3-1-flash.md) | [Yes](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | [Yes](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | — | [Yes](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | — |
| [MiniMax-M4](models/minimax-m4.md) | [Yes](https://www.minimax.io/blog/m4) | [Yes](https://www.minimax.io/blog/m4) | — | [Yes](https://openrouter.ai/api/v1/models) | — |
| [Ministral 3 8B Instruct](models/ministral-3-8b-instruct.md) | [Yes](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | [Yes](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | — | — | — |
| [Mistral Large 4](models/mistral-large-4.md) | [Yes](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | [Yes](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | — | — | — |
| [Mistral Medium 3.5](models/mistral-medium-3-5.md) | [Yes](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | [Yes](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | — | — | — |
| [Mistral Small 4](models/mistral-small-4.md) | [Yes](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | [Yes](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | — | — | — |
| [Muse Ember 1.1](models/meta-muse-ember-1-1.md) | [Yes](https://dev.meta.ai/docs/muse-ember) | [Yes](https://dev.meta.ai/docs/muse-ember) | [Yes](https://dev.meta.ai/docs/muse-ember) | [Yes](https://dev.meta.ai/docs/muse-ember) | [Yes](https://dev.meta.ai/docs/muse-ember) |
| [Muse Glimmer](models/meta-muse-glimmer.md) | [Yes](https://huggingface.co/meta-models/Muse-Glimmer-30B) | [Yes](https://huggingface.co/meta-models/Muse-Glimmer-30B) | [No](https://huggingface.co/meta-models/Muse-Glimmer-30B) | — | — |
| [Muse Spark Open](models/meta-muse-spark-open.md) | [Yes](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | [Yes](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | [Yes](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | [Yes](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | — |
| [Muse Wonder](models/meta-muse-wonder.md) | [Yes](https://dev.meta.ai/docs/muse-wonder) | [Yes](https://dev.meta.ai/docs/muse-wonder) | [Yes](https://dev.meta.ai/docs/muse-wonder) | [Yes](https://dev.meta.ai/docs/muse-wonder) | [Yes](https://dev.meta.ai/docs/muse-wonder) |
| [Muse Wonder Full](models/meta-muse-wonder-full.md) | — | — | — | — | — |
| [Nanbeige4.3-33B](models/nanbeige4-3-33b.md) | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-33B) | — | — | — | — |
| [Nanbeige4.3-3B](models/nanbeige4-3-3b.md) | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) | — | — | — | — |
| [Nemotron 3 Ultra 550B A55B](models/nvidia-nemotron-3-ultra-550b-a55b.md) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) | — | — | — | — |
| [Nemotron 3.5 Lightning](models/nvidia-nemotron-3-5-lightning.md) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) | — | — | — | — |
| [Nemotron 3.5 Super VL](models/nvidia-nemotron-3-5-super-vl.md) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) | — | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) | — |
| [Nex N3-Flash-Preview](models/shanghai-innovation-institute-nex-n3-flash-preview.md) | — | — | — | — | — |
| [North Mini Code](models/cohere-north-mini-code.md) | [Yes](https://huggingface.co/CohereLabs/North-Mini-Code-1.0) | — | — | — | — |
| [NVIDIA Nemotron 3 Nano 4B](models/nvidia-nemotron-3-nano-4b.md) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) | — | — | — | — |
| [Phi-4-reasoning-plus](models/phi-4-reasoning-plus.md) | [Yes](https://huggingface.co/microsoft/Phi-4-reasoning-plus) | — | — | — | — |
| [Quasar 1.2 358B](models/multiverse-computing-quasar-1-2-358b.md) | [Yes](https://multiversecomputing.com/models/quasar-1-2-358b) | — | — | — | — |
| [Qwen2.5 7B Instruct](models/qwen-qwen2-5-7b-instruct.md) | [Yes](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) | — | — | — | — |
| [Qwen2.5 Coder 7B Instruct](models/qwen-qwen2-5-coder-7b-instruct.md) | [Yes](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) | — | — | — | — |
| [Qwen3.5 9B](models/qwen-qwen3-5-9b.md) | [Yes](https://huggingface.co/Qwen/Qwen3.5-9B) | [Yes](https://huggingface.co/Qwen/Qwen3.5-9B) | — | [Yes](https://huggingface.co/Qwen/Qwen3.5-9B) | — |
| [Qwen3.8-Flash-Next](models/alibaba-qwen3-8-flash-next.md) | [Yes](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | [Yes](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | — | [Yes](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | — |
| [Qwen4 35B A3B](models/alibaba-qwen4-35b-a3b.md) | [Yes](https://huggingface.co/Qwen/Qwen4-35B-A3B) | [Yes](https://huggingface.co/Qwen/Qwen4-35B-A3B) | — | [Yes](https://huggingface.co/Qwen/Qwen4-35B-A3B) | — |
| [Qwen4 Max](models/alibaba-qwen4-max.md) | [Yes](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) | [Yes](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) | — | [Yes](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) | — |
| [Solar Mini 4.5](models/upstage-solar-mini-4-5.md) | [Yes](https://console.upstage.ai/docs/models/solar-mini-4-5) | — | — | — | — |
| [Solar Pro 4](models/upstage-solar-pro-4.md) | [Yes](https://console.upstage.ai/docs/models/solar-pro-4) | — | — | — | — |
| [Step 5](models/stepfun-step-5.md) | [Yes](https://platform.stepfun.ai/docs/en/guides/models/step-5) | [Yes](https://platform.stepfun.ai/docs/en/guides/models/step-5) | — | [Yes](https://platform.stepfun.ai/docs/en/guides/models/step-5) | — |
| [Tencent Hy4](models/tencent-hy4.md) | [Yes](https://huggingface.co/tencent/Hy4) | [Yes](https://huggingface.co/tencent/Hy4) | — | — | — |
| [Tencent Hy4 Flash](models/tencent-hy4-flash.md) | [Yes](https://huggingface.co/tencent/Hy4-flash) | [Yes](https://huggingface.co/tencent/Hy4-flash) | — | — | — |

## Outputs

| Release | Text output | Image output | Audio output | Video output | Document output |
| --- | --- | --- | --- | --- | --- |
| [A.X-K2](models/sk-telecom-a-x-k2.md) | [Yes](https://huggingface.co/skt/A.X-K2) | — | — | — | — |
| [Agnes 2.5 Pro Theta](models/sapiens-ai-agnes-2-5-pro-theta.md) | — | — | — | — | — |
| [Amazon Ergo](models/amazon-ergo.md) | [Yes](https://huggingface.co/Amazon-FMR/Ergo) | — | — | — | — |
| [Apodex 1.1](models/apodex-1-1.md) | [Yes](https://platform.apodex.ai/docs/models) | — | — | — | — |
| [Beam 1.0](models/reflection-beam-1-0.md) | [Yes](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | — | — | — | — |
| [Beam 2.0 (Pre-RL Checkpoint)](models/reflection-beam-2-0-pre-rl-checkpoint.md) | — | — | — | — | — |
| [Claude Fable 5.2](models/anthropic-claude-fable-5-2.md) | [Yes](https://platform.claude.com/docs/en/models/fable-5-2/overview) | — | — | — | — |
| [Claude Haiku 5.5](models/anthropic-claude-haiku-5-5.md) | [Yes](https://platform.claude.com/docs/en/models/haiku-5-5/overview) | — | — | — | — |
| [Claude Opus 5.5](models/anthropic-claude-opus-5-5.md) | [Yes](https://platform.claude.com/docs/en/models/opus-5-5/overview) | — | — | — | — |
| [Claude Sonnet 5.5](models/anthropic-claude-sonnet-5-5.md) | [Yes](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) | — | — | — | — |
| [Command A (March 2025)](models/cohere-command-a-03-2025.md) | [Yes](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) | — | — | — | — |
| [Command A Vision (July 2025)](models/cohere-command-a-vision-07-2025.md) | [Yes](https://huggingface.co/CohereLabs/command-a-vision-07-2025) | — | — | — | — |
| [Command A+](models/cohere-command-a.md) | [Yes](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) | — | — | — | — |
| [DeepSeek V4 Pro (0813)](models/deepseek-v4-pro-0813.md) | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) | — | — | — | — |
| [DeepSeek V4.1 Flash (1017)](models/deepseek-v4-1-flash-1017.md) | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | — | — | — | — |
| [DeepSeek V4.1 Flash 1214](models/deepseek-v4-1-flash-1214.md) | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | — | — | — | — |
| [Devstral Small 2 (24B Instruct 2512)](models/devstral-small-2.md) | [Yes](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | — | — | — | — |
| [ERNIE 5.5 Flash Preview](models/baidu-ernie-5-5-flash-preview.md) | [Yes](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) | — | — | — | — |
| [Gemini 3.5 Flash-Lite](models/google-gemini-3-5-flash-lite.md) | [Yes](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | [No](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | [No](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | — | — |
| [Gemini 3.8 Flash](models/google-gemini-3-8-flash.md) | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | [No](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | [No](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | — | — |
| [Gemini 4 Argon](models/google-gemini-4-argon.md) | [Yes](https://aistudio.google.com/docs/models/gemini-4-argon) | [No](https://aistudio.google.com/docs/models/gemini-4-argon) | [No](https://aistudio.google.com/docs/models/gemini-4-argon) | — | — |
| [Gemini 4 Carbon](models/google-gemini-4-carbon.md) | [Yes](https://aistudio.google.com/docs/models/gemini-4-carbon) | [No](https://aistudio.google.com/docs/models/gemini-4-carbon) | [No](https://aistudio.google.com/docs/models/gemini-4-carbon) | — | — |
| [Gemini 4 Hydrogen](models/google-gemini-4-hydrogen.md) | [Yes](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | [No](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | [No](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | — | — |
| [Gemini 4 Neon](models/google-gemini-4-neon.md) | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | [No](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | [No](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | — | — |
| [Gemma 3 4B IT](models/google-gemma-3-4b-it.md) | [Yes](https://huggingface.co/google/gemma-3-4b-it) | — | — | — | — |
| [Gemma 4 12B IT](models/google-gemma-4-12b-it.md) | [Yes](https://huggingface.co/google/gemma-4-12B-it) | — | — | — | — |
| [Gemma 4 26B A4B IT](models/google-gemma-4-26b-a4b-it.md) | [Yes](https://huggingface.co/google/gemma-4-26B-A4B-it) | — | — | — | — |
| [Gemma 4 31B IT](models/google-gemma-4-31b-it.md) | [Yes](https://huggingface.co/google/gemma-4-31B-it) | — | — | — | — |
| [Gemma 4 E2B IT](models/google-gemma-4-e2b-it.md) | [Yes](https://huggingface.co/google/gemma-4-E2B-it) | — | — | — | — |
| [Gemma 4 E4B IT](models/google-gemma-4-e4b-it.md) | [Yes](https://huggingface.co/google/gemma-4-E4B-it) | — | — | — | — |
| [GLM-5.3-Flash](models/z-ai-glm-5-3-flash.md) | [Yes](https://huggingface.co/zai-org/GLM-5.3-Flash) | — | — | — | — |
| [GLM-5.4](models/z-ai-glm-5-4.md) | [Yes](https://docs.z.ai/guides/llm/glm-5.4) | — | — | — | — |
| [GPT-5.4 mini](models/openai-gpt-5-4-mini.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | [Tool](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | [No](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | [No](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | — |
| [GPT-6 Luna](models/openai-gpt-6-luna.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-6-luna) | [Tool](https://developers.openai.com/api/docs/models/gpt-6-luna) | [No](https://developers.openai.com/api/docs/models/gpt-6-luna) | [No](https://developers.openai.com/api/docs/models/gpt-6-luna) | — |
| [GPT-6.1 Terra](models/openai-gpt-6-1-terra.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | [No](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | [No](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | — |
| [GPT-6.2 Sol](models/openai-gpt-6-2-sol.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | [No](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | [No](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | — |
| [GPT-6.3 Astra](models/openai-gpt-6-3-astra.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | [No](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | — | — |
| [gpt-oss-120b](models/openai-gpt-oss-120b.md) | [Yes](https://huggingface.co/openai/gpt-oss-120b) | — | — | — | — |
| [gpt-oss-20b](models/openai-gpt-oss-20b.md) | [Yes](https://huggingface.co/openai/gpt-oss-20b) | — | — | — | — |
| [Granite 4.0 H Tiny](models/granite-4-0-h-tiny.md) | [Yes](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | — | — | — | — |
| [Grok 4.7](models/spacexai-grok-4-7.md) | [Yes](https://docs.x.ai/developers/models/grok-4.7) | — | — | — | — |
| [Inkling](models/thinking-machines-inkling.md) | [Yes](https://huggingface.co/thinkingmachines/Inkling) | — | — | — | — |
| [Inkling 2 Mini](models/thinking-machines-inkling-2-mini.md) | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | — | — | — | — |
| [Inkling 2 Small](models/thinking-machines-inkling-2-small.md) | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Small) | — | — | — | — |
| [JoyAI-VL-Preview](models/joy-future-academy-joyai-vl-preview.md) | — | — | — | — | — |
| [JT-4.1 Flash 236B A21B](models/china-mobile-jt-4-1-flash-236b-a21b.md) | — | — | — | — | — |
| [K-EXAONE 2.0](models/lg-ai-research-k-exaone-2-0.md) | [Yes](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) | — | — | — | — |
| [K2 Horizon 0.9B](models/institute-of-foundation-models-k2-horizon-0-9b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-0.9B) | — | — | — | — |
| [K2 Horizon 3.7B](models/institute-of-foundation-models-k2-horizon-3-7b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-3.7B) | — | — | — | — |
| [K2 Horizon 32B](models/institute-of-foundation-models-k2-horizon-32b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-32B) | — | — | — | — |
| [K2 Horizon 375B A23B](models/institute-of-foundation-models-k2-horizon-375b-a23b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-375B-A23B) | — | — | — | — |
| [K2 Horizon 7B](models/institute-of-foundation-models-k2-horizon-7b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-7B) | — | — | — | — |
| [K2 Horizon MoVA 36B A4B](models/institute-of-foundation-models-k2-horizon-mova-36b-a4b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) | — | — | — | — |
| [Kimi K3.1 Pro](models/kimi-k3-1-pro.md) | [Yes](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | — | — | — | — |
| [LFM3-1.7B](models/liquid-ai-lfm3-1-7b.md) | [Yes](https://huggingface.co/LiquidAI/LFM3-1.7B) | — | — | — | — |
| [LFM3-VL-2B](models/liquid-ai-lfm3-vl-2b.md) | [Yes](https://huggingface.co/LiquidAI/LFM3-VL-2B) | — | — | — | — |
| [Ling 3.2 Air](models/inclusionai-ling-3-2-air.md) | [Yes](https://huggingface.co/inclusionAI/Ling-3.2-air) | — | — | — | — |
| [Ling 3.2 Flash](models/inclusionai-ling-3-2-flash.md) | [Yes](https://huggingface.co/inclusionAI/Ling-3.2-flash) | — | — | — | — |
| [Llama 3.2 3B Instruct](models/meta-llama-llama-3-2-3b-instruct.md) | [Yes](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | — | — | — | — |
| [Llama 3.3 70B Instruct](models/meta-llama-llama-3-3-70b-instruct.md) | [Yes](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | — | — | — | — |
| [Mi:dm K 3.0 Pro](models/kt-midm-k-3-0-pro.md) | [Yes](https://tokenfactory.kt.com/models/kt/midm-k-3.0-pro) | — | — | — | — |
| [MiMo-V2.6-Flash](models/xiaomi-mimo-v2-6-flash.md) | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | — | — | — | — |
| [MiMo-V2.6-Pro](models/xiaomi-mimo-v2-6-pro.md) | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) | — | — | — | — |
| [MiniCPM5-15B-A2.5B](models/openbmb-minicpm5-15b-a2-5b.md) | [Yes](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | — | — | — | — |
| [MiniMax-M3.1-Flash](models/minimax-m3-1-flash.md) | [Yes](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | — | — | — | — |
| [MiniMax-M4](models/minimax-m4.md) | [Yes](https://www.minimax.io/blog/m4) | — | — | — | — |
| [Ministral 3 8B Instruct](models/ministral-3-8b-instruct.md) | [Yes](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | — | — | — | — |
| [Mistral Large 4](models/mistral-large-4.md) | [Yes](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | — | — | — | — |
| [Mistral Medium 3.5](models/mistral-medium-3-5.md) | [Yes](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | — | — | — | — |
| [Mistral Small 4](models/mistral-small-4.md) | [Yes](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | — | — | — | — |
| [Muse Ember 1.1](models/meta-muse-ember-1-1.md) | [Yes](https://dev.meta.ai/docs/muse-ember) | — | — | — | — |
| [Muse Glimmer](models/meta-muse-glimmer.md) | [Yes](https://huggingface.co/meta-models/Muse-Glimmer-30B) | — | [No](https://huggingface.co/meta-models/Muse-Glimmer-30B) | — | — |
| [Muse Spark Open](models/meta-muse-spark-open.md) | [Yes](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | — | — | — | — |
| [Muse Wonder](models/meta-muse-wonder.md) | [Yes](https://dev.meta.ai/docs/muse-wonder) | — | — | — | — |
| [Muse Wonder Full](models/meta-muse-wonder-full.md) | — | — | — | — | — |
| [Nanbeige4.3-33B](models/nanbeige4-3-33b.md) | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-33B) | — | — | — | — |
| [Nanbeige4.3-3B](models/nanbeige4-3-3b.md) | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) | — | — | — | — |
| [Nemotron 3 Ultra 550B A55B](models/nvidia-nemotron-3-ultra-550b-a55b.md) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) | — | — | — | — |
| [Nemotron 3.5 Lightning](models/nvidia-nemotron-3-5-lightning.md) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) | — | — | — | — |
| [Nemotron 3.5 Super VL](models/nvidia-nemotron-3-5-super-vl.md) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) | — | — | — | — |
| [Nex N3-Flash-Preview](models/shanghai-innovation-institute-nex-n3-flash-preview.md) | — | — | — | — | — |
| [North Mini Code](models/cohere-north-mini-code.md) | [Yes](https://huggingface.co/CohereLabs/North-Mini-Code-1.0) | — | — | — | — |
| [NVIDIA Nemotron 3 Nano 4B](models/nvidia-nemotron-3-nano-4b.md) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) | — | — | — | — |
| [Phi-4-reasoning-plus](models/phi-4-reasoning-plus.md) | [Yes](https://huggingface.co/microsoft/Phi-4-reasoning-plus) | — | — | — | — |
| [Quasar 1.2 358B](models/multiverse-computing-quasar-1-2-358b.md) | [Yes](https://multiversecomputing.com/models/quasar-1-2-358b) | — | — | — | — |
| [Qwen2.5 7B Instruct](models/qwen-qwen2-5-7b-instruct.md) | [Yes](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) | — | — | — | — |
| [Qwen2.5 Coder 7B Instruct](models/qwen-qwen2-5-coder-7b-instruct.md) | [Yes](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) | — | — | — | — |
| [Qwen3.5 9B](models/qwen-qwen3-5-9b.md) | [Yes](https://huggingface.co/Qwen/Qwen3.5-9B) | — | — | — | — |
| [Qwen3.8-Flash-Next](models/alibaba-qwen3-8-flash-next.md) | [Yes](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | — | — | — | — |
| [Qwen4 35B A3B](models/alibaba-qwen4-35b-a3b.md) | [Yes](https://huggingface.co/Qwen/Qwen4-35B-A3B) | — | — | — | — |
| [Qwen4 Max](models/alibaba-qwen4-max.md) | [Yes](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) | — | — | — | — |
| [Solar Mini 4.5](models/upstage-solar-mini-4-5.md) | [Yes](https://console.upstage.ai/docs/models/solar-mini-4-5) | — | — | — | — |
| [Solar Pro 4](models/upstage-solar-pro-4.md) | [Yes](https://console.upstage.ai/docs/models/solar-pro-4) | — | — | — | — |
| [Step 5](models/stepfun-step-5.md) | [Yes](https://platform.stepfun.ai/docs/en/guides/models/step-5) | — | — | — | — |
| [Tencent Hy4](models/tencent-hy4.md) | [Yes](https://huggingface.co/tencent/Hy4) | — | — | — | — |
| [Tencent Hy4 Flash](models/tencent-hy4-flash.md) | [Yes](https://huggingface.co/tencent/Hy4-flash) | — | — | — | — |

## Tasks

| Release | Reasoning | Mathematics | Coding | Multilingual |
| --- | --- | --- | --- | --- |
| [A.X-K2](models/sk-telecom-a-x-k2.md) | [Yes](https://huggingface.co/skt/A.X-K2) | [Yes](https://huggingface.co/skt/A.X-K2) | [Yes](https://huggingface.co/skt/A.X-K2) | [Yes](https://huggingface.co/skt/A.X-K2) |
| [Agnes 2.5 Pro Theta](models/sapiens-ai-agnes-2-5-pro-theta.md) | — | — | — | — |
| [Amazon Ergo](models/amazon-ergo.md) | [Yes](https://huggingface.co/Amazon-FMR/Ergo) | — | [Yes](https://huggingface.co/Amazon-FMR/Ergo) | — |
| [Apodex 1.1](models/apodex-1-1.md) | [Yes](https://platform.apodex.ai/docs/models) | — | — | — |
| [Beam 1.0](models/reflection-beam-1-0.md) | [Yes](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | [Yes](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | [Yes](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | — |
| [Beam 2.0 (Pre-RL Checkpoint)](models/reflection-beam-2-0-pre-rl-checkpoint.md) | — | — | — | — |
| [Claude Fable 5.2](models/anthropic-claude-fable-5-2.md) | [Yes](https://platform.claude.com/docs/en/models/fable-5-2/overview) | — | [Yes](https://platform.claude.com/docs/en/models/fable-5-2/overview) | [Yes](https://platform.claude.com/docs/en/build-with-claude/multilingual-support) |
| [Claude Haiku 5.5](models/anthropic-claude-haiku-5-5.md) | [Yes](https://platform.claude.com/docs/en/models/haiku-5-5/overview) | — | — | [Yes](https://platform.claude.com/docs/en/build-with-claude/multilingual-support) |
| [Claude Opus 5.5](models/anthropic-claude-opus-5-5.md) | [Yes](https://platform.claude.com/docs/en/models/opus-5-5/overview) | — | — | [Yes](https://platform.claude.com/docs/en/build-with-claude/multilingual-support) |
| [Claude Sonnet 5.5](models/anthropic-claude-sonnet-5-5.md) | [Yes](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) | — | [Yes](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) | [Yes](https://platform.claude.com/docs/en/build-with-claude/multilingual-support) |
| [Command A (March 2025)](models/cohere-command-a-03-2025.md) | [No](https://docs.cohere.com/docs/command-a) | — | — | [Yes](https://docs.cohere.com/docs/command-a) |
| [Command A Vision (July 2025)](models/cohere-command-a-vision-07-2025.md) | [No](https://docs.cohere.com/docs/command-a-vision) | — | — | [Yes](https://docs.cohere.com/docs/command-a-vision) |
| [Command A+](models/cohere-command-a.md) | [Yes](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) | — | — | [Yes](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) |
| [DeepSeek V4 Pro (0813)](models/deepseek-v4-pro-0813.md) | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) | — | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) | — |
| [DeepSeek V4.1 Flash (1017)](models/deepseek-v4-1-flash-1017.md) | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | — | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | — |
| [DeepSeek V4.1 Flash 1214](models/deepseek-v4-1-flash-1214.md) | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | — |
| [Devstral Small 2 (24B Instruct 2512)](models/devstral-small-2.md) | — | — | [Yes](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | — |
| [ERNIE 5.5 Flash Preview](models/baidu-ernie-5-5-flash-preview.md) | [Yes](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) | — | [Yes](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) | — |
| [Gemini 3.5 Flash-Lite](models/google-gemini-3-5-flash-lite.md) | [Yes](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | — | — | — |
| [Gemini 3.8 Flash](models/google-gemini-3-8-flash.md) | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | — | — | — |
| [Gemini 4 Argon](models/google-gemini-4-argon.md) | [Yes](https://aistudio.google.com/docs/models/gemini-4-argon) | — | [Yes](https://aistudio.google.com/docs/models/gemini-4-argon) | — |
| [Gemini 4 Carbon](models/google-gemini-4-carbon.md) | [Yes](https://aistudio.google.com/docs/models/gemini-4-carbon) | [Yes](https://aistudio.google.com/docs/models/gemini-4-carbon) | [Yes](https://aistudio.google.com/docs/models/gemini-4-carbon) | — |
| [Gemini 4 Hydrogen](models/google-gemini-4-hydrogen.md) | [Yes](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | — | [Yes](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | — |
| [Gemini 4 Neon](models/google-gemini-4-neon.md) | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | — | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | — |
| [Gemma 3 4B IT](models/google-gemma-3-4b-it.md) | [Yes](https://huggingface.co/google/gemma-3-4b-it) | [Yes](https://huggingface.co/google/gemma-3-4b-it) | [Yes](https://huggingface.co/google/gemma-3-4b-it) | [Yes](https://huggingface.co/google/gemma-3-4b-it) |
| [Gemma 4 12B IT](models/google-gemma-4-12b-it.md) | [Yes](https://huggingface.co/google/gemma-4-12B-it) | [Yes](https://huggingface.co/google/gemma-4-12B-it) | [Yes](https://huggingface.co/google/gemma-4-12B-it) | [Yes](https://huggingface.co/google/gemma-4-12B-it) |
| [Gemma 4 26B A4B IT](models/google-gemma-4-26b-a4b-it.md) | [Yes](https://huggingface.co/google/gemma-4-26B-A4B-it) | [Yes](https://huggingface.co/google/gemma-4-26B-A4B-it) | [Yes](https://huggingface.co/google/gemma-4-26B-A4B-it) | [Yes](https://huggingface.co/google/gemma-4-26B-A4B-it) |
| [Gemma 4 31B IT](models/google-gemma-4-31b-it.md) | [Yes](https://huggingface.co/google/gemma-4-31B-it) | [Yes](https://huggingface.co/google/gemma-4-31B-it) | [Yes](https://huggingface.co/google/gemma-4-31B-it) | [Yes](https://huggingface.co/google/gemma-4-31B-it) |
| [Gemma 4 E2B IT](models/google-gemma-4-e2b-it.md) | [Yes](https://huggingface.co/google/gemma-4-E2B-it) | [Yes](https://huggingface.co/google/gemma-4-E2B-it) | [Yes](https://huggingface.co/google/gemma-4-E2B-it) | [Yes](https://huggingface.co/google/gemma-4-E2B-it) |
| [Gemma 4 E4B IT](models/google-gemma-4-e4b-it.md) | [Yes](https://huggingface.co/google/gemma-4-E4B-it) | [Yes](https://huggingface.co/google/gemma-4-E4B-it) | [Yes](https://huggingface.co/google/gemma-4-E4B-it) | [Yes](https://huggingface.co/google/gemma-4-E4B-it) |
| [GLM-5.3-Flash](models/z-ai-glm-5-3-flash.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://huggingface.co/zai-org/GLM-5.3-Flash) | — |
| [GLM-5.4](models/z-ai-glm-5-4.md) | [Yes](https://docs.z.ai/guides/llm/glm-5.4) | — | [Yes](https://docs.z.ai/guides/llm/glm-5.4) | — |
| [GPT-5.4 mini](models/openai-gpt-5-4-mini.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | — | [Yes](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | — |
| [GPT-6 Luna](models/openai-gpt-6-luna.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-6-luna) | — | — | — |
| [GPT-6.1 Terra](models/openai-gpt-6-1-terra.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | — | — | — |
| [GPT-6.2 Sol](models/openai-gpt-6-2-sol.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | — | [Yes](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | — |
| [GPT-6.3 Astra](models/openai-gpt-6-3-astra.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | — | [Yes](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | — |
| [gpt-oss-120b](models/openai-gpt-oss-120b.md) | [Yes](https://huggingface.co/openai/gpt-oss-120b) | [Yes](https://openai.com/index/introducing-gpt-oss/) | [Yes](https://openai.com/index/introducing-gpt-oss/) | — |
| [gpt-oss-20b](models/openai-gpt-oss-20b.md) | [Yes](https://huggingface.co/openai/gpt-oss-20b) | [Yes](https://openai.com/index/introducing-gpt-oss/) | [Yes](https://openai.com/index/introducing-gpt-oss/) | — |
| [Granite 4.0 H Tiny](models/granite-4-0-h-tiny.md) | — | [Yes](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | [Yes](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | [Yes](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) |
| [Grok 4.7](models/spacexai-grok-4-7.md) | [Yes](https://docs.x.ai/developers/models/grok-4.7) | — | [Yes](https://docs.x.ai/developers/models/grok-4.7) | — |
| [Inkling](models/thinking-machines-inkling.md) | [Yes](https://huggingface.co/thinkingmachines/Inkling) | [Yes](https://huggingface.co/thinkingmachines/Inkling) | [Yes](https://huggingface.co/thinkingmachines/Inkling) | — |
| [Inkling 2 Mini](models/thinking-machines-inkling-2-mini.md) | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | — | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Mini) |
| [Inkling 2 Small](models/thinking-machines-inkling-2-small.md) | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Small) | — | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Small) | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Small) |
| [JoyAI-VL-Preview](models/joy-future-academy-joyai-vl-preview.md) | — | — | — | — |
| [JT-4.1 Flash 236B A21B](models/china-mobile-jt-4-1-flash-236b-a21b.md) | — | — | — | — |
| [K-EXAONE 2.0](models/lg-ai-research-k-exaone-2-0.md) | [Yes](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) | [Yes](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) | [Yes](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) | [Yes](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) |
| [K2 Horizon 0.9B](models/institute-of-foundation-models-k2-horizon-0-9b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-0.9B) | [Yes](https://huggingface.co/IFM/K2-Horizon-0.9B) | [Yes](https://huggingface.co/IFM/K2-Horizon-0.9B) | — |
| [K2 Horizon 3.7B](models/institute-of-foundation-models-k2-horizon-3-7b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-3.7B) | [Yes](https://huggingface.co/IFM/K2-Horizon-3.7B) | [Yes](https://huggingface.co/IFM/K2-Horizon-3.7B) | — |
| [K2 Horizon 32B](models/institute-of-foundation-models-k2-horizon-32b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-32B) | — | [Yes](https://huggingface.co/IFM/K2-Horizon-32B) | — |
| [K2 Horizon 375B A23B](models/institute-of-foundation-models-k2-horizon-375b-a23b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-375B-A23B) | — | [Yes](https://huggingface.co/IFM/K2-Horizon-375B-A23B) | — |
| [K2 Horizon 7B](models/institute-of-foundation-models-k2-horizon-7b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-7B) | [Yes](https://huggingface.co/IFM/K2-Horizon-7B) | [Yes](https://huggingface.co/IFM/K2-Horizon-7B) | — |
| [K2 Horizon MoVA 36B A4B](models/institute-of-foundation-models-k2-horizon-mova-36b-a4b.md) | [Yes](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) | — | [Yes](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) | — |
| [Kimi K3.1 Pro](models/kimi-k3-1-pro.md) | [Yes](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | — | [Yes](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | — |
| [LFM3-1.7B](models/liquid-ai-lfm3-1-7b.md) | [Yes](https://huggingface.co/LiquidAI/LFM3-1.7B) | [Yes](https://huggingface.co/LiquidAI/LFM3-1.7B) | [Yes](https://huggingface.co/LiquidAI/LFM3-1.7B) | [Yes](https://huggingface.co/LiquidAI/LFM3-1.7B) |
| [LFM3-VL-2B](models/liquid-ai-lfm3-vl-2b.md) | [Yes](https://huggingface.co/LiquidAI/LFM3-VL-2B) | [Yes](https://huggingface.co/LiquidAI/LFM3-VL-2B) | [Yes](https://huggingface.co/LiquidAI/LFM3-VL-2B) | [Yes](https://huggingface.co/LiquidAI/LFM3-VL-2B) |
| [Ling 3.2 Air](models/inclusionai-ling-3-2-air.md) | [Yes](https://huggingface.co/inclusionAI/Ling-3.2-air) | — | — | — |
| [Ling 3.2 Flash](models/inclusionai-ling-3-2-flash.md) | [Yes](https://huggingface.co/inclusionAI/Ling-3.2-flash) | — | — | — |
| [Llama 3.2 3B Instruct](models/meta-llama-llama-3-2-3b-instruct.md) | [Yes](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | [Yes](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | — | [Yes](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) |
| [Llama 3.3 70B Instruct](models/meta-llama-llama-3-3-70b-instruct.md) | [Yes](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | [Yes](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | [Yes](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | [Yes](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) |
| [Mi:dm K 3.0 Pro](models/kt-midm-k-3-0-pro.md) | [Yes](https://openrouter.ai/api/v1/models) | — | — | — |
| [MiMo-V2.6-Flash](models/xiaomi-mimo-v2-6-flash.md) | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | — | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | — |
| [MiMo-V2.6-Pro](models/xiaomi-mimo-v2-6-pro.md) | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) | — | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) | — |
| [MiniCPM5-15B-A2.5B](models/openbmb-minicpm5-15b-a2-5b.md) | [Yes](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | [Yes](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | [Yes](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | — |
| [MiniMax-M3.1-Flash](models/minimax-m3-1-flash.md) | [Yes](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | — | [Yes](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | — |
| [MiniMax-M4](models/minimax-m4.md) | [Yes](https://www.minimax.io/blog/m4) | — | [Yes](https://www.minimax.io/blog/m4) | — |
| [Ministral 3 8B Instruct](models/ministral-3-8b-instruct.md) | [Yes](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | [Yes](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | [Yes](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | [Yes](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) |
| [Mistral Large 4](models/mistral-large-4.md) | [Yes](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | — | [Yes](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | [Yes](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) |
| [Mistral Medium 3.5](models/mistral-medium-3-5.md) | [Yes](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | [Yes](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | [Yes](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | [Yes](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) |
| [Mistral Small 4](models/mistral-small-4.md) | [Yes](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | [Yes](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | [Yes](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | [Yes](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) |
| [Muse Ember 1.1](models/meta-muse-ember-1-1.md) | [Yes](https://dev.meta.ai/docs/muse-ember) | — | — | — |
| [Muse Glimmer](models/meta-muse-glimmer.md) | [Yes](https://huggingface.co/meta-models/Muse-Glimmer-30B) | [Yes](https://huggingface.co/meta-models/Muse-Glimmer-30B) | [Yes](https://huggingface.co/meta-models/Muse-Glimmer-30B) | [Yes](https://huggingface.co/meta-models/Muse-Glimmer-30B) |
| [Muse Spark Open](models/meta-muse-spark-open.md) | [Yes](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | — | [Yes](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | [Yes](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) |
| [Muse Wonder](models/meta-muse-wonder.md) | [Yes](https://dev.meta.ai/docs/muse-wonder) | — | [Yes](https://dev.meta.ai/docs/muse-wonder) | — |
| [Muse Wonder Full](models/meta-muse-wonder-full.md) | — | — | [Yes](https://dev.meta.ai/models/muse-wonder) | — |
| [Nanbeige4.3-33B](models/nanbeige4-3-33b.md) | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-33B) | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-33B) | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-33B) | — |
| [Nanbeige4.3-3B](models/nanbeige4-3-3b.md) | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) | — |
| [Nemotron 3 Ultra 550B A55B](models/nvidia-nemotron-3-ultra-550b-a55b.md) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) |
| [Nemotron 3.5 Lightning](models/nvidia-nemotron-3-5-lightning.md) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) |
| [Nemotron 3.5 Super VL](models/nvidia-nemotron-3-5-super-vl.md) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) |
| [Nex N3-Flash-Preview](models/shanghai-innovation-institute-nex-n3-flash-preview.md) | — | — | — | — |
| [North Mini Code](models/cohere-north-mini-code.md) | [Yes](https://huggingface.co/CohereLabs/North-Mini-Code-1.0) | — | [Yes](https://huggingface.co/CohereLabs/North-Mini-Code-1.0) | — |
| [NVIDIA Nemotron 3 Nano 4B](models/nvidia-nemotron-3-nano-4b.md) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) | — |
| [Phi-4-reasoning-plus](models/phi-4-reasoning-plus.md) | [Yes](https://huggingface.co/microsoft/Phi-4-reasoning-plus) | [Yes](https://huggingface.co/microsoft/Phi-4-reasoning-plus) | [Ltd](https://huggingface.co/microsoft/Phi-4-reasoning-plus) | [No](https://huggingface.co/microsoft/Phi-4-reasoning-plus) |
| [Quasar 1.2 358B](models/multiverse-computing-quasar-1-2-358b.md) | [Yes](https://multiversecomputing.com/models/quasar-1-2-358b) | — | [Yes](https://multiversecomputing.com/models/quasar-1-2-358b) | — |
| [Qwen2.5 7B Instruct](models/qwen-qwen2-5-7b-instruct.md) | — | [Yes](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) | [Yes](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) | [Yes](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) |
| [Qwen2.5 Coder 7B Instruct](models/qwen-qwen2-5-coder-7b-instruct.md) | [Yes](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) | [Yes](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) | [Yes](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) | — |
| [Qwen3.5 9B](models/qwen-qwen3-5-9b.md) | [Yes](https://huggingface.co/Qwen/Qwen3.5-9B) | [Yes](https://huggingface.co/Qwen/Qwen3.5-9B) | [Yes](https://huggingface.co/Qwen/Qwen3.5-9B) | [Yes](https://huggingface.co/Qwen/Qwen3.5-9B) |
| [Qwen3.8-Flash-Next](models/alibaba-qwen3-8-flash-next.md) | [Yes](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | [Yes](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | [Yes](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | — |
| [Qwen4 35B A3B](models/alibaba-qwen4-35b-a3b.md) | [Yes](https://huggingface.co/Qwen/Qwen4-35B-A3B) | — | [Yes](https://huggingface.co/Qwen/Qwen4-35B-A3B) | — |
| [Qwen4 Max](models/alibaba-qwen4-max.md) | [Yes](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) | — | [Yes](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) | — |
| [Solar Mini 4.5](models/upstage-solar-mini-4-5.md) | [Yes](https://console.upstage.ai/docs/models/solar-mini-4-5) | — | — | — |
| [Solar Pro 4](models/upstage-solar-pro-4.md) | [Yes](https://console.upstage.ai/docs/models/solar-pro-4) | — | — | — |
| [Step 5](models/stepfun-step-5.md) | [Yes](https://platform.stepfun.ai/docs/en/guides/models/step-5) | — | [Yes](https://platform.stepfun.ai/docs/en/guides/models/step-5) | — |
| [Tencent Hy4](models/tencent-hy4.md) | [Yes](https://huggingface.co/tencent/Hy4) | [Yes](https://huggingface.co/tencent/Hy4) | [Yes](https://huggingface.co/tencent/Hy4) | [Yes](https://huggingface.co/tencent/Hy4) |
| [Tencent Hy4 Flash](models/tencent-hy4-flash.md) | [Yes](https://huggingface.co/tencent/Hy4-flash) | [Yes](https://huggingface.co/tencent/Hy4-flash) | [Yes](https://huggingface.co/tencent/Hy4-flash) | [Yes](https://huggingface.co/tencent/Hy4-flash) |

## API features

| Release | Structured outputs | JSON mode | Function calling | Streaming | Batch processing |
| --- | --- | --- | --- | --- | --- |
| [A.X-K2](models/sk-telecom-a-x-k2.md) | — | — | — | — | — |
| [Agnes 2.5 Pro Theta](models/sapiens-ai-agnes-2-5-pro-theta.md) | — | — | — | — | — |
| [Amazon Ergo](models/amazon-ergo.md) | — | — | — | — | — |
| [Apodex 1.1](models/apodex-1-1.md) | — | — | — | [Yes](https://platform.apodex.ai/docs/models) | — |
| [Beam 1.0](models/reflection-beam-1-0.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | — | — |
| [Beam 2.0 (Pre-RL Checkpoint)](models/reflection-beam-2-0-pre-rl-checkpoint.md) | — | — | — | — | — |
| [Claude Fable 5.2](models/anthropic-claude-fable-5-2.md) | [Yes](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | — | [Yes](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | [Yes](https://platform.claude.com/docs/en/build-with-claude/streaming) | [Yes](https://platform.claude.com/docs/en/models/fable-5-2/overview) |
| [Claude Haiku 5.5](models/anthropic-claude-haiku-5-5.md) | [Yes](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | — | [Yes](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | [Yes](https://platform.claude.com/docs/en/build-with-claude/streaming) | [Yes](https://platform.claude.com/docs/en/models/haiku-5-5/overview) |
| [Claude Opus 5.5](models/anthropic-claude-opus-5-5.md) | [Yes](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | — | [Yes](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | [Yes](https://platform.claude.com/docs/en/build-with-claude/streaming) | [Yes](https://platform.claude.com/docs/en/models/opus-5-5/overview) |
| [Claude Sonnet 5.5](models/anthropic-claude-sonnet-5-5.md) | [Yes](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | — | [Yes](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | [Yes](https://platform.claude.com/docs/en/build-with-claude/streaming) | [Yes](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) |
| [Command A (March 2025)](models/cohere-command-a-03-2025.md) | [Yes](https://docs.cohere.com/docs/command-a) | — | [Yes](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) | — | — |
| [Command A Vision (July 2025)](models/cohere-command-a-vision-07-2025.md) | [Yes](https://docs.cohere.com/docs/command-a-vision) | — | [No](https://docs.cohere.com/docs/command-a-vision) | — | — |
| [Command A+](models/cohere-command-a.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) | — | — |
| [DeepSeek V4 Pro (0813)](models/deepseek-v4-pro-0813.md) | — | — | — | — | — |
| [DeepSeek V4.1 Flash (1017)](models/deepseek-v4-1-flash-1017.md) | — | — | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | — | — |
| [DeepSeek V4.1 Flash 1214](models/deepseek-v4-1-flash-1214.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | — | — |
| [Devstral Small 2 (24B Instruct 2512)](models/devstral-small-2.md) | — | — | [Yes](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | — | — |
| [ERNIE 5.5 Flash Preview](models/baidu-ernie-5-5-flash-preview.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [Gemini 3.5 Flash-Lite](models/google-gemini-3-5-flash-lite.md) | [Yes](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | — | [Yes](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | — | [Yes](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) |
| [Gemini 3.8 Flash](models/google-gemini-3-8-flash.md) | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | — | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | — | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) |
| [Gemini 4 Argon](models/google-gemini-4-argon.md) | [Yes](https://aistudio.google.com/docs/models/gemini-4-argon) | — | [Yes](https://aistudio.google.com/docs/models/gemini-4-argon) | — | [Yes](https://aistudio.google.com/docs/models/gemini-4-argon) |
| [Gemini 4 Carbon](models/google-gemini-4-carbon.md) | [Yes](https://aistudio.google.com/docs/models/gemini-4-carbon) | — | [Yes](https://aistudio.google.com/docs/models/gemini-4-carbon) | — | [Yes](https://aistudio.google.com/docs/models/gemini-4-carbon) |
| [Gemini 4 Hydrogen](models/google-gemini-4-hydrogen.md) | [Yes](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | — | [Yes](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | — | [Yes](https://aistudio.google.com/docs/models/gemini-4-hydrogen) |
| [Gemini 4 Neon](models/google-gemini-4-neon.md) | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | — | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | — | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) |
| [Gemma 3 4B IT](models/google-gemma-3-4b-it.md) | — | — | — | — | — |
| [Gemma 4 12B IT](models/google-gemma-4-12b-it.md) | — | — | [Yes](https://huggingface.co/google/gemma-4-12B-it) | — | — |
| [Gemma 4 26B A4B IT](models/google-gemma-4-26b-a4b-it.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://huggingface.co/google/gemma-4-26B-A4B-it) | — | — |
| [Gemma 4 31B IT](models/google-gemma-4-31b-it.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://huggingface.co/google/gemma-4-31B-it) | — | — |
| [Gemma 4 E2B IT](models/google-gemma-4-e2b-it.md) | — | — | [Yes](https://huggingface.co/google/gemma-4-E2B-it) | — | — |
| [Gemma 4 E4B IT](models/google-gemma-4-e4b-it.md) | — | — | [Yes](https://huggingface.co/google/gemma-4-E4B-it) | — | — |
| [GLM-5.3-Flash](models/z-ai-glm-5-3-flash.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [GLM-5.4](models/z-ai-glm-5-4.md) | [Yes](https://openrouter.ai/api/v1/models) | [Yes](https://docs.z.ai/guides/capabilities/struct-output) | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [GPT-5.4 mini](models/openai-gpt-5-4-mini.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | — | [Yes](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | [Yes](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | [Yes](https://developers.openai.com/api/docs/models/gpt-5.4-mini) |
| [GPT-6 Luna](models/openai-gpt-6-luna.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-6-luna) | — | [Yes](https://developers.openai.com/api/docs/models/gpt-6-luna) | [Yes](https://developers.openai.com/api/docs/models/gpt-6-luna) | [Yes](https://developers.openai.com/api/docs/models/gpt-6-luna) |
| [GPT-6.1 Terra](models/openai-gpt-6-1-terra.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | — | [Yes](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.1-terra) |
| [GPT-6.2 Sol](models/openai-gpt-6-2-sol.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | — | [Yes](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |
| [GPT-6.3 Astra](models/openai-gpt-6-3-astra.md) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | — | [Yes](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.3-astra) |
| [gpt-oss-120b](models/openai-gpt-oss-120b.md) | — | — | [Yes](https://huggingface.co/openai/gpt-oss-120b) | — | — |
| [gpt-oss-20b](models/openai-gpt-oss-20b.md) | — | — | [Yes](https://huggingface.co/openai/gpt-oss-20b) | — | — |
| [Granite 4.0 H Tiny](models/granite-4-0-h-tiny.md) | — | — | [Yes](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | — | — |
| [Grok 4.7](models/spacexai-grok-4-7.md) | [Yes](https://docs.x.ai/developers/models/grok-4.7) | — | [Yes](https://docs.x.ai/developers/models/grok-4.7) | — | — |
| [Inkling](models/thinking-machines-inkling.md) | — | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [Inkling 2 Mini](models/thinking-machines-inkling-2-mini.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [Inkling 2 Small](models/thinking-machines-inkling-2-small.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [JoyAI-VL-Preview](models/joy-future-academy-joyai-vl-preview.md) | — | — | — | — | — |
| [JT-4.1 Flash 236B A21B](models/china-mobile-jt-4-1-flash-236b-a21b.md) | — | — | — | — | — |
| [K-EXAONE 2.0](models/lg-ai-research-k-exaone-2-0.md) | — | — | [Yes](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) | — | — |
| [K2 Horizon 0.9B](models/institute-of-foundation-models-k2-horizon-0-9b.md) | — | — | [Yes](https://huggingface.co/IFM/K2-Horizon-0.9B) | — | — |
| [K2 Horizon 3.7B](models/institute-of-foundation-models-k2-horizon-3-7b.md) | — | — | [Yes](https://huggingface.co/IFM/K2-Horizon-3.7B) | — | — |
| [K2 Horizon 32B](models/institute-of-foundation-models-k2-horizon-32b.md) | — | — | — | — | — |
| [K2 Horizon 375B A23B](models/institute-of-foundation-models-k2-horizon-375b-a23b.md) | — | — | — | — | — |
| [K2 Horizon 7B](models/institute-of-foundation-models-k2-horizon-7b.md) | — | — | — | — | — |
| [K2 Horizon MoVA 36B A4B](models/institute-of-foundation-models-k2-horizon-mova-36b-a4b.md) | — | — | — | — | — |
| [Kimi K3.1 Pro](models/kimi-k3-1-pro.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | — | — |
| [LFM3-1.7B](models/liquid-ai-lfm3-1-7b.md) | — | — | [Yes](https://huggingface.co/LiquidAI/LFM3-1.7B) | — | — |
| [LFM3-VL-2B](models/liquid-ai-lfm3-vl-2b.md) | — | — | [Yes](https://huggingface.co/LiquidAI/LFM3-VL-2B) | — | — |
| [Ling 3.2 Air](models/inclusionai-ling-3-2-air.md) | — | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [Ling 3.2 Flash](models/inclusionai-ling-3-2-flash.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [Llama 3.2 3B Instruct](models/meta-llama-llama-3-2-3b-instruct.md) | — | — | — | — | — |
| [Llama 3.3 70B Instruct](models/meta-llama-llama-3-3-70b-instruct.md) | — | — | [Yes](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | — | — |
| [Mi:dm K 3.0 Pro](models/kt-midm-k-3-0-pro.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [MiMo-V2.6-Flash](models/xiaomi-mimo-v2-6-flash.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [MiMo-V2.6-Pro](models/xiaomi-mimo-v2-6-pro.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [MiniCPM5-15B-A2.5B](models/openbmb-minicpm5-15b-a2-5b.md) | — | — | [Yes](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | — | — |
| [MiniMax-M3.1-Flash](models/minimax-m3-1-flash.md) | — | — | — | — | — |
| [MiniMax-M4](models/minimax-m4.md) | — | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [Ministral 3 8B Instruct](models/ministral-3-8b-instruct.md) | — | [Yes](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | [Yes](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | — | — |
| [Mistral Large 4](models/mistral-large-4.md) | [Yes](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | [Yes](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | [Yes](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | — | — |
| [Mistral Medium 3.5](models/mistral-medium-3-5.md) | [Yes](https://openrouter.ai/api/v1/models) | [Yes](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | [Yes](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | — | — |
| [Mistral Small 4](models/mistral-small-4.md) | — | [Yes](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | [Yes](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | — | — |
| [Muse Ember 1.1](models/meta-muse-ember-1-1.md) | [Yes](https://dev.meta.ai/docs/muse-ember) | — | [Yes](https://dev.meta.ai/docs/muse-ember) | — | — |
| [Muse Glimmer](models/meta-muse-glimmer.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://huggingface.co/meta-models/Muse-Glimmer-30B) | — | — |
| [Muse Spark Open](models/meta-muse-spark-open.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [Muse Wonder](models/meta-muse-wonder.md) | [Yes](https://dev.meta.ai/docs/muse-wonder) | — | [Yes](https://dev.meta.ai/docs/muse-wonder) | — | — |
| [Muse Wonder Full](models/meta-muse-wonder-full.md) | — | — | — | — | — |
| [Nanbeige4.3-33B](models/nanbeige4-3-33b.md) | — | — | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-33B) | — | — |
| [Nanbeige4.3-3B](models/nanbeige4-3-3b.md) | — | — | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) | — | — |
| [Nemotron 3 Ultra 550B A55B](models/nvidia-nemotron-3-ultra-550b-a55b.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) | — | — |
| [Nemotron 3.5 Lightning](models/nvidia-nemotron-3-5-lightning.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) | — | — |
| [Nemotron 3.5 Super VL](models/nvidia-nemotron-3-5-super-vl.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) | — | — |
| [Nex N3-Flash-Preview](models/shanghai-innovation-institute-nex-n3-flash-preview.md) | — | — | — | — | — |
| [North Mini Code](models/cohere-north-mini-code.md) | — | — | [Yes](https://huggingface.co/CohereLabs/North-Mini-Code-1.0) | — | — |
| [NVIDIA Nemotron 3 Nano 4B](models/nvidia-nemotron-3-nano-4b.md) | — | — | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) | — | — |
| [Phi-4-reasoning-plus](models/phi-4-reasoning-plus.md) | — | — | — | — | — |
| [Quasar 1.2 358B](models/multiverse-computing-quasar-1-2-358b.md) | — | — | [Yes](https://multiversecomputing.com/models/quasar-1-2-358b) | — | — |
| [Qwen2.5 7B Instruct](models/qwen-qwen2-5-7b-instruct.md) | [Ltd](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) | — | — | — | — |
| [Qwen2.5 Coder 7B Instruct](models/qwen-qwen2-5-coder-7b-instruct.md) | — | — | — | — | — |
| [Qwen3.5 9B](models/qwen-qwen3-5-9b.md) | — | — | [Yes](https://huggingface.co/Qwen/Qwen3.5-9B) | — | — |
| [Qwen3.8-Flash-Next](models/alibaba-qwen3-8-flash-next.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [Qwen4 35B A3B](models/alibaba-qwen4-35b-a3b.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [Qwen4 Max](models/alibaba-qwen4-max.md) | [Yes](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) | — | [Yes](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) | — | — |
| [Solar Mini 4.5](models/upstage-solar-mini-4-5.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [Solar Pro 4](models/upstage-solar-pro-4.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [Step 5](models/stepfun-step-5.md) | [Yes](https://platform.stepfun.ai/docs/en/guides/models/step-5) | [Yes](https://platform.stepfun.ai/docs/en/guides/models/step-5) | [Yes](https://platform.stepfun.ai/docs/en/guides/models/step-5) | [Yes](https://platform.stepfun.ai/docs/en/guides/models/step-5) | — |
| [Tencent Hy4](models/tencent-hy4.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |
| [Tencent Hy4 Flash](models/tencent-hy4-flash.md) | [Yes](https://openrouter.ai/api/v1/models) | — | [Yes](https://openrouter.ai/api/v1/models) | — | — |

## Tools

| Release | Web search | File search | Code execution | Computer use | Agentic workflows | MCP | Subagents |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [A.X-K2](models/sk-telecom-a-x-k2.md) | — | — | — | — | [Yes](https://huggingface.co/skt/A.X-K2) | — | — |
| [Agnes 2.5 Pro Theta](models/sapiens-ai-agnes-2-5-pro-theta.md) | — | — | — | — | — | — | — |
| [Amazon Ergo](models/amazon-ergo.md) | — | — | — | — | [Yes](https://huggingface.co/Amazon-FMR/Ergo) | — | — |
| [Apodex 1.1](models/apodex-1-1.md) | — | — | — | — | [Yes](https://platform.apodex.ai/docs/models) | — | — |
| [Beam 1.0](models/reflection-beam-1-0.md) | — | — | — | — | [Yes](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | — | — |
| [Beam 2.0 (Pre-RL Checkpoint)](models/reflection-beam-2-0-pre-rl-checkpoint.md) | — | — | — | — | — | — | — |
| [Claude Fable 5.2](models/anthropic-claude-fable-5-2.md) | [Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool) | — | [Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool) | [Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) | [Tool](https://platform.claude.com/docs/en/build-with-claude/tool-use/overview) | [Tool](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector) | — |
| [Claude Haiku 5.5](models/anthropic-claude-haiku-5-5.md) | [Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool) | — | [Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool) | [Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) | [Tool](https://platform.claude.com/docs/en/build-with-claude/tool-use/overview) | [Tool](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector) | — |
| [Claude Opus 5.5](models/anthropic-claude-opus-5-5.md) | [Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool) | — | [Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool) | [Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) | [Tool](https://platform.claude.com/docs/en/build-with-claude/tool-use/overview) | [Tool](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector) | — |
| [Claude Sonnet 5.5](models/anthropic-claude-sonnet-5-5.md) | [Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool) | — | [Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool) | [Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) | [Tool](https://platform.claude.com/docs/en/build-with-claude/tool-use/overview) | [Tool](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector) | — |
| [Command A (March 2025)](models/cohere-command-a-03-2025.md) | — | — | — | — | [Yes](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) | — | — |
| [Command A Vision (July 2025)](models/cohere-command-a-vision-07-2025.md) | — | — | — | — | — | — | — |
| [Command A+](models/cohere-command-a.md) | — | — | — | — | [Yes](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) | — | — |
| [DeepSeek V4 Pro (0813)](models/deepseek-v4-pro-0813.md) | — | — | — | — | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) | — | — |
| [DeepSeek V4.1 Flash (1017)](models/deepseek-v4-1-flash-1017.md) | — | — | — | — | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | — | — |
| [DeepSeek V4.1 Flash 1214](models/deepseek-v4-1-flash-1214.md) | — | — | — | — | [Tool](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | — | — |
| [Devstral Small 2 (24B Instruct 2512)](models/devstral-small-2.md) | — | — | — | — | [Yes](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | — | — |
| [ERNIE 5.5 Flash Preview](models/baidu-ernie-5-5-flash-preview.md) | — | — | — | — | [Yes](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) | — | — |
| [Gemini 3.5 Flash-Lite](models/google-gemini-3-5-flash-lite.md) | [Tool](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | [Tool](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | [Tool](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | [Tool](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | — | — | — |
| [Gemini 3.8 Flash](models/google-gemini-3-8-flash.md) | [Tool](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | [Tool](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | [Tool](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | [Tool](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | — | — | — |
| [Gemini 4 Argon](models/google-gemini-4-argon.md) | [Tool](https://aistudio.google.com/docs/models/gemini-4-argon) | [Tool](https://aistudio.google.com/docs/models/gemini-4-argon) | [Tool](https://aistudio.google.com/docs/models/gemini-4-argon) | [Tool](https://aistudio.google.com/docs/models/gemini-4-argon) | [Yes](https://aistudio.google.com/docs/models/gemini-4-argon) | — | — |
| [Gemini 4 Carbon](models/google-gemini-4-carbon.md) | [Tool](https://aistudio.google.com/docs/models/gemini-4-carbon) | [Tool](https://aistudio.google.com/docs/models/gemini-4-carbon) | [Tool](https://aistudio.google.com/docs/models/gemini-4-carbon) | [Tool](https://aistudio.google.com/docs/models/gemini-4-carbon) | [Yes](https://aistudio.google.com/docs/models/gemini-4-carbon) | — | — |
| [Gemini 4 Hydrogen](models/google-gemini-4-hydrogen.md) | [Tool](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | [Tool](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | [Tool](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | [Tool](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | [Yes](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | — | — |
| [Gemini 4 Neon](models/google-gemini-4-neon.md) | [Tool](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | [Tool](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | [Tool](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | [Tool](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | — | — |
| [Gemma 3 4B IT](models/google-gemma-3-4b-it.md) | — | — | — | — | — | — | — |
| [Gemma 4 12B IT](models/google-gemma-4-12b-it.md) | — | — | — | — | [Yes](https://huggingface.co/google/gemma-4-12B-it) | — | — |
| [Gemma 4 26B A4B IT](models/google-gemma-4-26b-a4b-it.md) | — | — | — | — | [Yes](https://huggingface.co/google/gemma-4-26B-A4B-it) | — | — |
| [Gemma 4 31B IT](models/google-gemma-4-31b-it.md) | — | — | — | — | [Yes](https://huggingface.co/google/gemma-4-31B-it) | — | — |
| [Gemma 4 E2B IT](models/google-gemma-4-e2b-it.md) | — | — | — | — | [Yes](https://huggingface.co/google/gemma-4-E2B-it) | — | — |
| [Gemma 4 E4B IT](models/google-gemma-4-e4b-it.md) | — | — | — | — | [Yes](https://huggingface.co/google/gemma-4-E4B-it) | — | — |
| [GLM-5.3-Flash](models/z-ai-glm-5-3-flash.md) | — | — | — | — | [Yes](https://huggingface.co/zai-org/GLM-5.3-Flash) | — | — |
| [GLM-5.4](models/z-ai-glm-5-4.md) | — | — | — | — | [Yes](https://docs.z.ai/guides/llm/glm-5.4) | — | — |
| [GPT-5.4 mini](models/openai-gpt-5-4-mini.md) | [Tool](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | [Tool](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | [Tool](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | [Tool](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | [Tool](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | [Tool](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | — |
| [GPT-6 Luna](models/openai-gpt-6-luna.md) | [Tool](https://developers.openai.com/api/docs/models/gpt-6-luna) | [Tool](https://developers.openai.com/api/docs/models/gpt-6-luna) | [Tool](https://developers.openai.com/api/docs/models/gpt-6-luna) | [Tool](https://developers.openai.com/api/docs/models/gpt-6-luna) | [Tool](https://developers.openai.com/api/docs/models/gpt-6-luna) | [Tool](https://developers.openai.com/api/docs/models/gpt-6-luna) | — |
| [GPT-6.1 Terra](models/openai-gpt-6-1-terra.md) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | — |
| [GPT-6.2 Sol](models/openai-gpt-6-2-sol.md) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.2-sol) |
| [GPT-6.3 Astra](models/openai-gpt-6-3-astra.md) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | [Tool](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | — |
| [gpt-oss-120b](models/openai-gpt-oss-120b.md) | — | — | — | — | [Yes](https://huggingface.co/openai/gpt-oss-120b) | — | — |
| [gpt-oss-20b](models/openai-gpt-oss-20b.md) | — | — | — | — | [Yes](https://huggingface.co/openai/gpt-oss-20b) | — | — |
| [Granite 4.0 H Tiny](models/granite-4-0-h-tiny.md) | — | — | — | — | — | — | — |
| [Grok 4.7](models/spacexai-grok-4-7.md) | — | — | — | — | [Yes](https://docs.x.ai/developers/models/grok-4.7) | — | — |
| [Inkling](models/thinking-machines-inkling.md) | — | — | — | — | [Yes](https://huggingface.co/thinkingmachines/Inkling) | — | — |
| [Inkling 2 Mini](models/thinking-machines-inkling-2-mini.md) | — | — | — | — | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | — | — |
| [Inkling 2 Small](models/thinking-machines-inkling-2-small.md) | — | — | — | — | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Small) | — | — |
| [JoyAI-VL-Preview](models/joy-future-academy-joyai-vl-preview.md) | — | — | — | — | — | — | — |
| [JT-4.1 Flash 236B A21B](models/china-mobile-jt-4-1-flash-236b-a21b.md) | — | — | — | — | — | — | — |
| [K-EXAONE 2.0](models/lg-ai-research-k-exaone-2-0.md) | — | — | — | — | [Yes](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) | — | — |
| [K2 Horizon 0.9B](models/institute-of-foundation-models-k2-horizon-0-9b.md) | — | — | — | — | [Yes](https://huggingface.co/IFM/K2-Horizon-0.9B) | — | — |
| [K2 Horizon 3.7B](models/institute-of-foundation-models-k2-horizon-3-7b.md) | — | — | — | — | [Yes](https://huggingface.co/IFM/K2-Horizon-3.7B) | — | — |
| [K2 Horizon 32B](models/institute-of-foundation-models-k2-horizon-32b.md) | — | — | — | — | [Yes](https://huggingface.co/IFM/K2-Horizon-32B) | — | — |
| [K2 Horizon 375B A23B](models/institute-of-foundation-models-k2-horizon-375b-a23b.md) | — | — | — | — | [Yes](https://huggingface.co/IFM/K2-Horizon-375B-A23B) | — | — |
| [K2 Horizon 7B](models/institute-of-foundation-models-k2-horizon-7b.md) | — | — | — | — | [Yes](https://huggingface.co/IFM/K2-Horizon-7B) | — | — |
| [K2 Horizon MoVA 36B A4B](models/institute-of-foundation-models-k2-horizon-mova-36b-a4b.md) | — | — | — | — | [Yes](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) | — | — |
| [Kimi K3.1 Pro](models/kimi-k3-1-pro.md) | — | — | — | — | [Yes](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | — | — |
| [LFM3-1.7B](models/liquid-ai-lfm3-1-7b.md) | — | — | — | — | [Yes](https://huggingface.co/LiquidAI/LFM3-1.7B) | — | — |
| [LFM3-VL-2B](models/liquid-ai-lfm3-vl-2b.md) | — | — | — | — | [Yes](https://huggingface.co/LiquidAI/LFM3-VL-2B) | — | — |
| [Ling 3.2 Air](models/inclusionai-ling-3-2-air.md) | — | — | — | — | — | — | — |
| [Ling 3.2 Flash](models/inclusionai-ling-3-2-flash.md) | — | — | — | — | — | — | — |
| [Llama 3.2 3B Instruct](models/meta-llama-llama-3-2-3b-instruct.md) | — | — | — | — | [Yes](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | — | — |
| [Llama 3.3 70B Instruct](models/meta-llama-llama-3-3-70b-instruct.md) | — | — | — | — | [Yes](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | — | — |
| [Mi:dm K 3.0 Pro](models/kt-midm-k-3-0-pro.md) | — | — | — | — | — | — | — |
| [MiMo-V2.6-Flash](models/xiaomi-mimo-v2-6-flash.md) | — | — | — | — | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | — | — |
| [MiMo-V2.6-Pro](models/xiaomi-mimo-v2-6-pro.md) | — | — | — | — | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) | — | — |
| [MiniCPM5-15B-A2.5B](models/openbmb-minicpm5-15b-a2-5b.md) | — | — | — | — | [Yes](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | — | — |
| [MiniMax-M3.1-Flash](models/minimax-m3-1-flash.md) | — | — | — | — | [Yes](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | — | — |
| [MiniMax-M4](models/minimax-m4.md) | — | — | — | — | [Yes](https://www.minimax.io/blog/m4) | — | — |
| [Ministral 3 8B Instruct](models/ministral-3-8b-instruct.md) | — | — | — | — | [Yes](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | — | — |
| [Mistral Large 4](models/mistral-large-4.md) | — | — | — | — | [Yes](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | — | — |
| [Mistral Medium 3.5](models/mistral-medium-3-5.md) | — | — | — | — | [Yes](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | — | — |
| [Mistral Small 4](models/mistral-small-4.md) | — | — | — | — | [Yes](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | — | — |
| [Muse Ember 1.1](models/meta-muse-ember-1-1.md) | — | — | — | — | [Yes](https://dev.meta.ai/docs/muse-ember) | — | — |
| [Muse Glimmer](models/meta-muse-glimmer.md) | — | — | — | — | [Yes](https://huggingface.co/meta-models/Muse-Glimmer-30B) | — | — |
| [Muse Spark Open](models/meta-muse-spark-open.md) | — | — | — | — | [Yes](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | — | — |
| [Muse Wonder](models/meta-muse-wonder.md) | [Tool](https://dev.meta.ai/docs/muse-wonder) | — | — | [Tool](https://dev.meta.ai/docs/muse-wonder) | [Yes](https://dev.meta.ai/docs/muse-wonder) | — | [Tool](https://dev.meta.ai/docs/muse-wonder) |
| [Muse Wonder Full](models/meta-muse-wonder-full.md) | — | — | — | [Tool](https://dev.meta.ai/models/muse-wonder) | [Yes](https://dev.meta.ai/models/muse-wonder) | — | — |
| [Nanbeige4.3-33B](models/nanbeige4-3-33b.md) | — | — | — | — | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-33B) | — | — |
| [Nanbeige4.3-3B](models/nanbeige4-3-3b.md) | — | — | — | — | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) | — | — |
| [Nemotron 3 Ultra 550B A55B](models/nvidia-nemotron-3-ultra-550b-a55b.md) | — | — | — | — | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) | — | — |
| [Nemotron 3.5 Lightning](models/nvidia-nemotron-3-5-lightning.md) | — | — | — | — | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) | — | — |
| [Nemotron 3.5 Super VL](models/nvidia-nemotron-3-5-super-vl.md) | — | — | — | — | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) | — | — |
| [Nex N3-Flash-Preview](models/shanghai-innovation-institute-nex-n3-flash-preview.md) | — | — | — | — | — | — | — |
| [North Mini Code](models/cohere-north-mini-code.md) | — | — | — | — | [Yes](https://huggingface.co/CohereLabs/North-Mini-Code-1.0) | — | — |
| [NVIDIA Nemotron 3 Nano 4B](models/nvidia-nemotron-3-nano-4b.md) | — | — | — | — | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) | — | — |
| [Phi-4-reasoning-plus](models/phi-4-reasoning-plus.md) | — | — | — | — | — | — | — |
| [Quasar 1.2 358B](models/multiverse-computing-quasar-1-2-358b.md) | — | — | — | — | — | — | — |
| [Qwen2.5 7B Instruct](models/qwen-qwen2-5-7b-instruct.md) | — | — | — | — | — | — | — |
| [Qwen2.5 Coder 7B Instruct](models/qwen-qwen2-5-coder-7b-instruct.md) | — | — | — | — | — | — | — |
| [Qwen3.5 9B](models/qwen-qwen3-5-9b.md) | — | — | — | — | [Yes](https://huggingface.co/Qwen/Qwen3.5-9B) | — | — |
| [Qwen3.8-Flash-Next](models/alibaba-qwen3-8-flash-next.md) | — | — | — | — | [Yes](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | — | — |
| [Qwen4 35B A3B](models/alibaba-qwen4-35b-a3b.md) | — | — | — | — | [Yes](https://huggingface.co/Qwen/Qwen4-35B-A3B) | — | — |
| [Qwen4 Max](models/alibaba-qwen4-max.md) | [Tool](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) | — | — | — | [Yes](https://www.alibabacloud.com/help/en/model-studio/qwen4-max) | — | — |
| [Solar Mini 4.5](models/upstage-solar-mini-4-5.md) | — | — | — | — | [Yes](https://console.upstage.ai/docs/models/solar-mini-4-5) | — | — |
| [Solar Pro 4](models/upstage-solar-pro-4.md) | — | — | — | — | [Yes](https://console.upstage.ai/docs/models/solar-pro-4) | — | — |
| [Step 5](models/stepfun-step-5.md) | — | — | — | — | [Yes](https://platform.stepfun.ai/docs/en/guides/models/step-5) | — | — |
| [Tencent Hy4](models/tencent-hy4.md) | — | — | — | — | [Yes](https://huggingface.co/tencent/Hy4) | — | — |
| [Tencent Hy4 Flash](models/tencent-hy4-flash.md) | — | — | — | — | — | — | — |

## Customization and access

| Release | Fine-tuning | Context caching | Downloadable weights | Local inference |
| --- | --- | --- | --- | --- |
| [A.X-K2](models/sk-telecom-a-x-k2.md) | — | — | [Yes](https://huggingface.co/skt/A.X-K2) | [Yes](https://huggingface.co/skt/A.X-K2) |
| [Agnes 2.5 Pro Theta](models/sapiens-ai-agnes-2-5-pro-theta.md) | — | — | — | — |
| [Amazon Ergo](models/amazon-ergo.md) | — | — | [Yes](https://huggingface.co/Amazon-FMR/Ergo) | [Yes](https://huggingface.co/Amazon-FMR/Ergo) |
| [Apodex 1.1](models/apodex-1-1.md) | — | — | — | — |
| [Beam 1.0](models/reflection-beam-1-0.md) | — | — | [Yes](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | [Yes](https://huggingface.co/reflection/Beam-1.0-501B-A23B) |
| [Beam 2.0 (Pre-RL Checkpoint)](models/reflection-beam-2-0-pre-rl-checkpoint.md) | — | — | — | — |
| [Claude Fable 5.2](models/anthropic-claude-fable-5-2.md) | — | [Yes](https://platform.claude.com/docs/en/models/fable-5-2/overview) | — | — |
| [Claude Haiku 5.5](models/anthropic-claude-haiku-5-5.md) | — | [Yes](https://platform.claude.com/docs/en/models/haiku-5-5/overview) | — | — |
| [Claude Opus 5.5](models/anthropic-claude-opus-5-5.md) | — | [Yes](https://platform.claude.com/docs/en/models/opus-5-5/overview) | — | — |
| [Claude Sonnet 5.5](models/anthropic-claude-sonnet-5-5.md) | — | [Yes](https://platform.claude.com/docs/en/models/sonnet-5-5/overview) | — | — |
| [Command A (March 2025)](models/cohere-command-a-03-2025.md) | — | — | [Yes](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) | [Yes](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) |
| [Command A Vision (July 2025)](models/cohere-command-a-vision-07-2025.md) | — | — | [Yes](https://huggingface.co/CohereLabs/command-a-vision-07-2025) | [Yes](https://huggingface.co/CohereLabs/command-a-vision-07-2025) |
| [Command A+](models/cohere-command-a.md) | — | — | [Yes](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) | [Yes](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) |
| [DeepSeek V4 Pro (0813)](models/deepseek-v4-pro-0813.md) | — | — | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) |
| [DeepSeek V4.1 Flash (1017)](models/deepseek-v4-1-flash-1017.md) | — | — | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) |
| [DeepSeek V4.1 Flash 1214](models/deepseek-v4-1-flash-1214.md) | — | — | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | [Yes](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| [Devstral Small 2 (24B Instruct 2512)](models/devstral-small-2.md) | — | — | [Yes](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | [Yes](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) |
| [ERNIE 5.5 Flash Preview](models/baidu-ernie-5-5-flash-preview.md) | — | — | [Yes](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) | [Yes](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) |
| [Gemini 3.5 Flash-Lite](models/google-gemini-3-5-flash-lite.md) | — | [Yes](https://aistudio.google.com/docs/models/gemini-3.5-flash-lite) | — | — |
| [Gemini 3.8 Flash](models/google-gemini-3-8-flash.md) | — | [Yes](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash) | — | — |
| [Gemini 4 Argon](models/google-gemini-4-argon.md) | — | [Ltd](https://aistudio.google.com/docs/models/gemini-4-argon) | — | — |
| [Gemini 4 Carbon](models/google-gemini-4-carbon.md) | — | [Ltd](https://aistudio.google.com/docs/models/gemini-4-carbon) | — | — |
| [Gemini 4 Hydrogen](models/google-gemini-4-hydrogen.md) | — | [Ltd](https://aistudio.google.com/docs/models/gemini-4-hydrogen) | — | — |
| [Gemini 4 Neon](models/google-gemini-4-neon.md) | — | [Ltd](https://ai.google.dev/gemini-api/docs/models/gemini-4-neon) | — | — |
| [Gemma 3 4B IT](models/google-gemma-3-4b-it.md) | — | — | [Yes](https://huggingface.co/google/gemma-3-4b-it) | [Yes](https://huggingface.co/google/gemma-3-4b-it) |
| [Gemma 4 12B IT](models/google-gemma-4-12b-it.md) | — | — | [Yes](https://huggingface.co/google/gemma-4-12B-it) | [Yes](https://huggingface.co/google/gemma-4-12B-it) |
| [Gemma 4 26B A4B IT](models/google-gemma-4-26b-a4b-it.md) | — | — | [Yes](https://huggingface.co/google/gemma-4-26B-A4B-it) | [Yes](https://huggingface.co/google/gemma-4-26B-A4B-it) |
| [Gemma 4 31B IT](models/google-gemma-4-31b-it.md) | — | — | [Yes](https://huggingface.co/google/gemma-4-31B-it) | [Yes](https://huggingface.co/google/gemma-4-31B-it) |
| [Gemma 4 E2B IT](models/google-gemma-4-e2b-it.md) | — | — | [Yes](https://huggingface.co/google/gemma-4-E2B-it) | [Yes](https://huggingface.co/google/gemma-4-E2B-it) |
| [Gemma 4 E4B IT](models/google-gemma-4-e4b-it.md) | — | — | [Yes](https://huggingface.co/google/gemma-4-E4B-it) | [Yes](https://huggingface.co/google/gemma-4-E4B-it) |
| [GLM-5.3-Flash](models/z-ai-glm-5-3-flash.md) | — | — | [Yes](https://huggingface.co/zai-org/GLM-5.3-Flash) | [Yes](https://huggingface.co/zai-org/GLM-5.3-Flash) |
| [GLM-5.4](models/z-ai-glm-5-4.md) | — | — | — | — |
| [GPT-5.4 mini](models/openai-gpt-5-4-mini.md) | [No](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | [Yes](https://developers.openai.com/api/docs/models/gpt-5.4-mini) | — | — |
| [GPT-6 Luna](models/openai-gpt-6-luna.md) | [No](https://developers.openai.com/api/docs/models/gpt-6-luna) | [Yes](https://developers.openai.com/api/docs/models/gpt-6-luna) | — | — |
| [GPT-6.1 Terra](models/openai-gpt-6-1-terra.md) | [No](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.1-terra) | — | — |
| [GPT-6.2 Sol](models/openai-gpt-6-2-sol.md) | [No](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | — | — |
| [GPT-6.3 Astra](models/openai-gpt-6-3-astra.md) | [No](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | [Yes](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | — | — |
| [gpt-oss-120b](models/openai-gpt-oss-120b.md) | [Yes](https://openai.com/index/introducing-gpt-oss/) | — | [Yes](https://huggingface.co/openai/gpt-oss-120b) | [Yes](https://huggingface.co/openai/gpt-oss-120b) |
| [gpt-oss-20b](models/openai-gpt-oss-20b.md) | [Yes](https://openai.com/index/introducing-gpt-oss/) | — | [Yes](https://huggingface.co/openai/gpt-oss-20b) | [Yes](https://huggingface.co/openai/gpt-oss-20b) |
| [Granite 4.0 H Tiny](models/granite-4-0-h-tiny.md) | — | — | [Yes](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | [Yes](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) |
| [Grok 4.7](models/spacexai-grok-4-7.md) | — | — | — | — |
| [Inkling](models/thinking-machines-inkling.md) | — | — | [Yes](https://huggingface.co/thinkingmachines/Inkling) | [Yes](https://huggingface.co/thinkingmachines/Inkling) |
| [Inkling 2 Mini](models/thinking-machines-inkling-2-mini.md) | — | — | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Mini) |
| [Inkling 2 Small](models/thinking-machines-inkling-2-small.md) | — | — | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Small) | [Yes](https://huggingface.co/thinkingmachines/Inkling-2-Small) |
| [JoyAI-VL-Preview](models/joy-future-academy-joyai-vl-preview.md) | — | — | — | — |
| [JT-4.1 Flash 236B A21B](models/china-mobile-jt-4-1-flash-236b-a21b.md) | — | — | — | — |
| [K-EXAONE 2.0](models/lg-ai-research-k-exaone-2-0.md) | — | — | [Yes](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) | [Yes](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) |
| [K2 Horizon 0.9B](models/institute-of-foundation-models-k2-horizon-0-9b.md) | — | — | [Yes](https://huggingface.co/IFM/K2-Horizon-0.9B) | [Yes](https://huggingface.co/IFM/K2-Horizon-0.9B) |
| [K2 Horizon 3.7B](models/institute-of-foundation-models-k2-horizon-3-7b.md) | — | — | [Yes](https://huggingface.co/IFM/K2-Horizon-3.7B) | [Yes](https://huggingface.co/IFM/K2-Horizon-3.7B) |
| [K2 Horizon 32B](models/institute-of-foundation-models-k2-horizon-32b.md) | — | — | [Yes](https://huggingface.co/IFM/K2-Horizon-32B) | [Yes](https://huggingface.co/IFM/K2-Horizon-32B) |
| [K2 Horizon 375B A23B](models/institute-of-foundation-models-k2-horizon-375b-a23b.md) | — | — | [Yes](https://huggingface.co/IFM/K2-Horizon-375B-A23B) | [Yes](https://huggingface.co/IFM/K2-Horizon-375B-A23B) |
| [K2 Horizon 7B](models/institute-of-foundation-models-k2-horizon-7b.md) | — | — | [Yes](https://huggingface.co/IFM/K2-Horizon-7B) | [Yes](https://huggingface.co/IFM/K2-Horizon-7B) |
| [K2 Horizon MoVA 36B A4B](models/institute-of-foundation-models-k2-horizon-mova-36b-a4b.md) | — | — | [Yes](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) | [Yes](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) |
| [Kimi K3.1 Pro](models/kimi-k3-1-pro.md) | — | — | [Yes](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | [Yes](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) |
| [LFM3-1.7B](models/liquid-ai-lfm3-1-7b.md) | — | — | [Yes](https://huggingface.co/LiquidAI/LFM3-1.7B) | [Yes](https://huggingface.co/LiquidAI/LFM3-1.7B) |
| [LFM3-VL-2B](models/liquid-ai-lfm3-vl-2b.md) | — | — | [Yes](https://huggingface.co/LiquidAI/LFM3-VL-2B) | [Yes](https://huggingface.co/LiquidAI/LFM3-VL-2B) |
| [Ling 3.2 Air](models/inclusionai-ling-3-2-air.md) | — | — | [Yes](https://huggingface.co/inclusionAI/Ling-3.2-air) | [Yes](https://huggingface.co/inclusionAI/Ling-3.2-air) |
| [Ling 3.2 Flash](models/inclusionai-ling-3-2-flash.md) | — | — | [Yes](https://huggingface.co/inclusionAI/Ling-3.2-flash) | [Yes](https://huggingface.co/inclusionAI/Ling-3.2-flash) |
| [Llama 3.2 3B Instruct](models/meta-llama-llama-3-2-3b-instruct.md) | — | — | [Yes](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | [Yes](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) |
| [Llama 3.3 70B Instruct](models/meta-llama-llama-3-3-70b-instruct.md) | — | — | [Yes](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | [Yes](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) |
| [Mi:dm K 3.0 Pro](models/kt-midm-k-3-0-pro.md) | — | — | — | — |
| [MiMo-V2.6-Flash](models/xiaomi-mimo-v2-6-flash.md) | — | — | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) |
| [MiMo-V2.6-Pro](models/xiaomi-mimo-v2-6-pro.md) | — | — | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) | [Yes](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) |
| [MiniCPM5-15B-A2.5B](models/openbmb-minicpm5-15b-a2-5b.md) | [Yes](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | — | [Yes](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | [Yes](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) |
| [MiniMax-M3.1-Flash](models/minimax-m3-1-flash.md) | — | — | [Yes](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | [Yes](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) |
| [MiniMax-M4](models/minimax-m4.md) | — | — | — | — |
| [Ministral 3 8B Instruct](models/ministral-3-8b-instruct.md) | — | — | [Yes](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | [Yes](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) |
| [Mistral Large 4](models/mistral-large-4.md) | — | — | [Yes](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | [Yes](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) |
| [Mistral Medium 3.5](models/mistral-medium-3-5.md) | — | — | [Yes](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | [Yes](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) |
| [Mistral Small 4](models/mistral-small-4.md) | — | — | [Yes](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | [Yes](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) |
| [Muse Ember 1.1](models/meta-muse-ember-1-1.md) | — | — | — | — |
| [Muse Glimmer](models/meta-muse-glimmer.md) | — | — | [Yes](https://huggingface.co/meta-models/Muse-Glimmer-30B) | [Yes](https://huggingface.co/meta-models/Muse-Glimmer-30B) |
| [Muse Spark Open](models/meta-muse-spark-open.md) | — | — | [Yes](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | [Yes](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) |
| [Muse Wonder](models/meta-muse-wonder.md) | — | — | — | — |
| [Muse Wonder Full](models/meta-muse-wonder-full.md) | — | — | — | — |
| [Nanbeige4.3-33B](models/nanbeige4-3-33b.md) | — | — | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-33B) | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-33B) |
| [Nanbeige4.3-3B](models/nanbeige4-3-3b.md) | — | — | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) | [Yes](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) |
| [Nemotron 3 Ultra 550B A55B](models/nvidia-nemotron-3-ultra-550b-a55b.md) | — | — | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) |
| [Nemotron 3.5 Lightning](models/nvidia-nemotron-3-5-lightning.md) | — | — | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) |
| [Nemotron 3.5 Super VL](models/nvidia-nemotron-3-5-super-vl.md) | — | — | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) |
| [Nex N3-Flash-Preview](models/shanghai-innovation-institute-nex-n3-flash-preview.md) | — | — | — | — |
| [North Mini Code](models/cohere-north-mini-code.md) | — | — | [Yes](https://huggingface.co/CohereLabs/North-Mini-Code-1.0) | [Yes](https://huggingface.co/CohereLabs/North-Mini-Code-1.0) |
| [NVIDIA Nemotron 3 Nano 4B](models/nvidia-nemotron-3-nano-4b.md) | — | — | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) | [Yes](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) |
| [Phi-4-reasoning-plus](models/phi-4-reasoning-plus.md) | — | — | [Yes](https://huggingface.co/microsoft/Phi-4-reasoning-plus) | [Yes](https://huggingface.co/microsoft/Phi-4-reasoning-plus) |
| [Quasar 1.2 358B](models/multiverse-computing-quasar-1-2-358b.md) | — | — | — | — |
| [Qwen2.5 7B Instruct](models/qwen-qwen2-5-7b-instruct.md) | — | — | [Yes](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) | [Yes](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) |
| [Qwen2.5 Coder 7B Instruct](models/qwen-qwen2-5-coder-7b-instruct.md) | — | — | [Yes](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) | [Yes](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) |
| [Qwen3.5 9B](models/qwen-qwen3-5-9b.md) | — | — | [Yes](https://huggingface.co/Qwen/Qwen3.5-9B) | [Yes](https://huggingface.co/Qwen/Qwen3.5-9B) |
| [Qwen3.8-Flash-Next](models/alibaba-qwen3-8-flash-next.md) | — | — | [Yes](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | [Yes](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) |
| [Qwen4 35B A3B](models/alibaba-qwen4-35b-a3b.md) | — | — | [Yes](https://huggingface.co/Qwen/Qwen4-35B-A3B) | [Yes](https://huggingface.co/Qwen/Qwen4-35B-A3B) |
| [Qwen4 Max](models/alibaba-qwen4-max.md) | — | — | — | — |
| [Solar Mini 4.5](models/upstage-solar-mini-4-5.md) | — | — | — | — |
| [Solar Pro 4](models/upstage-solar-pro-4.md) | — | — | — | — |
| [Step 5](models/stepfun-step-5.md) | — | [Yes](https://platform.stepfun.ai/docs/en/guides/models/step-5) | — | — |
| [Tencent Hy4](models/tencent-hy4.md) | — | — | [Yes](https://huggingface.co/tencent/Hy4) | [Yes](https://huggingface.co/tencent/Hy4) |
| [Tencent Hy4 Flash](models/tencent-hy4-flash.md) | — | — | [Yes](https://huggingface.co/tencent/Hy4-flash) | [Yes](https://huggingface.co/tencent/Hy4-flash) |
