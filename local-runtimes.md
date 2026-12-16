# Run catalog models locally

Start with the model's exact checkpoint or packaged build. Hugging Face Hub distributes weights and model cards. A runtime such as Transformers, Ollama or llama.cpp loads those weights. Hugging Face Inference Providers offers remote inference through a Python client. [Hugging Face Hub](https://huggingface.co/docs/hub/models-the-hub) · [Inference Providers](https://huggingface.co/docs/inference-providers/en/index)

## Contents

- [Compare runtimes](#choose-a-runtime)
- Local setup
  - [Ollama](#ollama)
  - [Hugging Face Transformers](#hugging-face-transformers)
  - [llama.cpp](#llamacpp)
  - [LM Studio](#lm-studio)
  - [vLLM](#vllm)
  - [SGLang](#sglang)
- [Hosted Hugging Face Inference Providers](#hugging-face-inference-providers)
- [Check the fit](#check-the-fit)
- [Locally runnable models](#locally-runnable-models)
- [Catalog overview](README.md#at-a-glance)
- [Benchmark guide](benchmarks.md)

## Choose a runtime

| Option | Execution | Python interface | When to use it |
| --- | --- | --- | --- |
| [Ollama](#ollama) | Local service | `ollama` SDK or HTTP | An exact catalog tag is available and your app needs a simple local API. |
| [Hugging Face Transformers](#hugging-face-transformers) | In your Python process | `transformers` | You need control over model loading, devices, precision or generation. |
| [llama.cpp](#llamacpp) | Local command or service | OpenAI-compatible client for `llama-server` | You have a compatible GGUF and want control over CPU and GPU offload. |
| [LM Studio](#lm-studio) | Local desktop app or service | `lmstudio` SDK or OpenAI-compatible client | You want to compare compatible models in a desktop UI before integrating one. |
| [vLLM](#vllm) | Self-managed inference service | Python offline API or OpenAI-compatible client | You need to serve multiple concurrent requests on a supported accelerator. |
| [SGLang](#sglang) | Self-managed inference service | OpenAI-compatible client | The model publisher documents an SGLang configuration for your hardware. |
| [Hugging Face Inference Providers](#hugging-face-inference-providers) | Remote service | `huggingface_hub.InferenceClient` | You want to test a supported model without provisioning local hardware. |

## Ollama

Install Ollama, start its local service, and run the exact tag from the model index. The first run downloads the build. In your Python environment, install the SDK with `python -m pip install ollama`. This example uses the downloadable OpenAI 20B package. [Ollama Python SDK](https://github.com/ollama/ollama-python) · [Ollama gpt-oss-20b package](https://ollama.com/library/gpt-oss:20b)

~~~bash
ollama run gpt-oss:20b
~~~

~~~python
from ollama import Client

client = Client(host="http://127.0.0.1:11434")
response = client.chat(
    model="gpt-oss:20b",
    messages=[{"role": "user", "content": "Summarize: the synthetic test suite passed."}],
)
print(response.message.content)
~~~

The tag and package identify what gets loaded. An Ollama Cloud tag can also be invoked through an Ollama client and sends the request to Ollama's hosted service. For an offline workload, choose the local tag and verify the loaded model and processor with `ollama ps`. [Ollama Cloud](https://docs.ollama.com/cloud) · [Context length and offload](https://docs.ollama.com/context-length)

## Hugging Face Transformers

Use the exact Hub ID from the catalog and open its runtime instructions before installing dependencies. Check any access or license terms, the model's PyTorch version, supported device and quantization kernels. The model's quickstart specifies the tokenizer or processor, chat template and loading options. For example, OpenAI's gpt-oss recipe covers MXFP4 hardware and `pipeline` setup. Once you have the files, Transformers can load a local directory with `local_files_only=True`. [Transformers quickstart](https://huggingface.co/docs/transformers/main/en/quicktour) · [Offline mode](https://huggingface.co/docs/transformers/en/installation#offline-mode) · [OpenAI gpt-oss recipe](https://developers.openai.com/cookbook/articles/gpt-oss/run-transformers)

## llama.cpp

Use the GGUF linked by the model's runtime instructions. For vision models, follow the instructions for the matching multimodal projector. With a supported build of `llama-server`, you can serve the model on loopback and call it from an OpenAI-compatible Python client. [llama.cpp setup](https://github.com/ggml-org/llama.cpp) · [llama-server reference](https://github.com/ggml-org/llama.cpp/tree/master/tools/server)

~~~bash
llama-server -m path/to/model.gguf --host 127.0.0.1 --port 8080
~~~

## LM Studio

Use Discover or the model's linked LM Studio listing to download a compatible build. Load it in the app, then use the LM Studio Python SDK or start its local API server. Match the exact release and artifact format to the available runtime. The index includes direct LM Studio listings checked for this catalog. [Download a model](https://lmstudio.ai/docs/app/basics/download-model) · [Python SDK](https://lmstudio.ai/docs/python) · [OpenAI-compatible server](https://lmstudio.ai/docs/developer/openai-compat)

## vLLM

Use the model's serving recipe for the exact checkpoint, accelerator and parallelism configuration. Windows users can run vLLM in WSL with a supported Linux distribution and GPU setup. `vllm serve` starts an OpenAI-compatible server. Use the model served by that endpoint when making Python API calls. [vLLM quickstart](https://docs.vllm.ai/en/latest/getting_started/quickstart/) · [GPU installation and WSL](https://docs.vllm.ai/en/latest/getting_started/installation/gpu/)

## SGLang

Follow the checkpoint's SGLang recipe when the publisher documents one. DeepSeek and Mistral entries include accelerator and format constraints in their runtime instructions. SGLang can expose an OpenAI-compatible endpoint for a Python client. [SGLang documentation](https://docs.sglang.io/)

## Hugging Face Inference Providers

Use `huggingface_hub.InferenceClient` with a Hugging Face token that has the required access. Look up provider availability for the exact model and review the rate, data handling and regional terms. Requests go to hosted infrastructure. [InferenceClient](https://huggingface.co/docs/huggingface_hub/en/package_reference/inference_client) · [Provider catalog and quickstart](https://huggingface.co/docs/inference-providers/en/index)

## Check the fit

Compare memory for the exact quantization, runtime and target context. Download size measures storage. RAM, VRAM and unified memory are separate ways to describe the operating budget, and a larger context consumes more runtime memory. For models with gated weights or a separate usage license, review access and use rights before downloading. Record the model revision, runtime version and prompt template so another developer can repeat your evaluation. [Catalog hardware notes](README.md#reading-the-evidence) · [Ollama context length](https://docs.ollama.com/context-length)

## Locally runnable models

This index is generated from [catalog.json](catalog.json). Each row links to the publisher's weights and runtime instructions. Ollama and LM Studio links point to the exact model listings checked for the catalog. For an alternative runtime, confirm that it supports the selected artifact, chat template, and input format.

<!-- BEGIN LOCAL MODEL TABLE -->

| Release | Context | Download and setup | Runtimes | Ollama packages |
| --- | ---: | --- | --- | --- |
| <a name="model-alibaba-qwen3-8-flash-next"></a>[Qwen3.8-Flash-Next](models/alibaba-qwen3-8-flash-next.md) | 256k | [Weights](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) · [Setup](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |
| <a name="model-alibaba-qwen4-35b-a3b"></a>[Qwen4 35B A3B](models/alibaba-qwen4-35b-a3b.md) | 1M | [Weights](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [Setup](https://huggingface.co/Qwen/Qwen4-35B-A3B) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers), [llama.cpp](#llamacpp) | — |
| <a name="model-amazon-ergo"></a>[Amazon Ergo](models/amazon-ergo.md) | unknown | [Weights](https://huggingface.co/Amazon-FMR/Ergo) · [Setup](https://huggingface.co/Amazon-FMR/Ergo) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |
| <a name="model-baidu-ernie-5-5-flash-preview"></a>[ERNIE 5.5 Flash Preview](models/baidu-ernie-5-5-flash-preview.md) | 1.02M | [Weights](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) · [Setup](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview) | [vLLM](#vllm), [SGLang](#sglang) | — |
| <a name="model-cohere-command-a-03-2025"></a>[Command A (March 2025)](models/cohere-command-a-03-2025.md) | 250k | [Weights](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) · [Setup](https://huggingface.co/CohereLabs/c4ai-command-a-03-2025) | [Transformers](#hugging-face-transformers) | [`command-a:111b-03-2025-q4_K_M`](https://ollama.com/library/command-a:111b-03-2025-q4_K_M) |
| <a name="model-cohere-command-a-vision-07-2025"></a>[Command A Vision (July 2025)](models/cohere-command-a-vision-07-2025.md) | 125k | [Weights](https://huggingface.co/CohereLabs/command-a-vision-07-2025) · [Setup](https://huggingface.co/CohereLabs/command-a-vision-07-2025) | [Transformers](#hugging-face-transformers) | — |
| <a name="model-cohere-command-a"></a>[Command A+](models/cohere-command-a.md) | 128k | [Weights](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) · [Setup](https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16) | [vLLM](#vllm), [Transformers](#hugging-face-transformers) | — |
| <a name="model-cohere-north-mini-code"></a>[North Mini Code](models/cohere-north-mini-code.md) | 256k | [Weights](https://huggingface.co/CohereLabs/North-Mini-Code-1.0) · [Setup](https://huggingface.co/CohereLabs/North-Mini-Code-1.0) | [vLLM](#vllm), [Transformers](#hugging-face-transformers) | — |
| <a name="model-deepseek-v4-pro-0813"></a>[DeepSeek V4 Pro (0813)](models/deepseek-v4-pro-0813.md) | 1M | [Weights](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-0813) · [Setup](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4-Pro) | [vLLM](#vllm), [SGLang](#sglang) | — |
| <a name="model-deepseek-v4-1-flash-1017"></a>[DeepSeek V4.1 Flash (1017)](models/deepseek-v4-1-flash-1017.md) | 1M | [Weights](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) · [Setup](https://recipes.vllm.ai/deepseek-ai/DeepSeek-V4.1-Flash) | [vLLM](#vllm) | [`deepseek-v4.1-flash:763b-a16b-1017-mxfp8`](https://ollama.com/library/deepseek-v4.1-flash:763b-a16b-1017-mxfp8) |
| <a name="model-deepseek-v4-1-flash-1214"></a>[DeepSeek V4.1 Flash 1214](models/deepseek-v4-1-flash-1214.md) | 1M | [Weights](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) · [Setup](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | See card | — |
| <a name="model-google-gemma-3-4b-it"></a>[Gemma 3 4B IT](models/google-gemma-3-4b-it.md) | 128k | [Weights](https://huggingface.co/google/gemma-3-4b-it) · [Setup](https://huggingface.co/google/gemma-3-4b-it-qat-q4_0-gguf) | [llama.cpp](#llamacpp), [LM Studio](https://lmstudio.ai/models/google/gemma-3-4b) | [`gemma3:4b-it-q4_K_M`](https://ollama.com/library/gemma3:4b-it-q4_K_M) |
| <a name="model-google-gemma-4-12b-it"></a>[Gemma 4 12B IT](models/google-gemma-4-12b-it.md) | 256k | [Weights](https://huggingface.co/google/gemma-4-12B-it) · [Setup](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf) | [llama.cpp](#llamacpp), [LM Studio](https://lmstudio.ai/models/google/gemma-4-12b) | [`gemma4:12b-it-q4_K_M`](https://ollama.com/library/gemma4:12b-it-q4_K_M) |
| <a name="model-google-gemma-4-26b-a4b-it"></a>[Gemma 4 26B A4B IT](models/google-gemma-4-26b-a4b-it.md) | 256k | [Weights](https://huggingface.co/google/gemma-4-26B-A4B-it) · [Setup](https://huggingface.co/google/gemma-4-26B-A4B-it) | [Transformers](#hugging-face-transformers), [llama.cpp](#llamacpp) | — |
| <a name="model-google-gemma-4-31b-it"></a>[Gemma 4 31B IT](models/google-gemma-4-31b-it.md) | 256k | [Weights](https://huggingface.co/google/gemma-4-31B-it) · [Setup](https://huggingface.co/google/gemma-4-31B-it) | [Transformers](#hugging-face-transformers), [llama.cpp](#llamacpp) | — |
| <a name="model-google-gemma-4-e2b-it"></a>[Gemma 4 E2B IT](models/google-gemma-4-e2b-it.md) | 128k | [Weights](https://huggingface.co/google/gemma-4-E2B-it) · [Setup](https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf) | [llama.cpp](#llamacpp), [LM Studio](https://lmstudio.ai/models/google/gemma-4-e2b) | [`gemma4:e2b-it-q4_K_M`](https://ollama.com/library/gemma4:e2b-it-q4_K_M) |
| <a name="model-google-gemma-4-e4b-it"></a>[Gemma 4 E4B IT](models/google-gemma-4-e4b-it.md) | 128k | [Weights](https://huggingface.co/google/gemma-4-E4B-it) · [Setup](https://huggingface.co/google/gemma-4-E4B-it) | [Transformers](#hugging-face-transformers), [llama.cpp](#llamacpp) | — |
| <a name="model-granite-4-0-h-tiny"></a>[Granite 4.0 H Tiny](models/granite-4-0-h-tiny.md) | 128k | [Weights](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) · [Setup](https://huggingface.co/ibm-granite/granite-4.0-h-tiny) | [Transformers](#hugging-face-transformers) | [`granite4:tiny-h`](https://ollama.com/library/granite4:tiny-h) |
| <a name="model-inclusionai-ling-3-2-air"></a>[Ling 3.2 Air](models/inclusionai-ling-3-2-air.md) | 256k | [Weights](https://huggingface.co/inclusionAI/Ling-3.2-air) · [Setup](https://huggingface.co/inclusionAI/Ling-3.2-air) | [vLLM](#vllm), [SGLang](#sglang) | — |
| <a name="model-inclusionai-ling-3-2-flash"></a>[Ling 3.2 Flash](models/inclusionai-ling-3-2-flash.md) | 256k | [Weights](https://huggingface.co/inclusionAI/Ling-3.2-flash) · [Setup](https://huggingface.co/inclusionAI/Ling-3.2-flash) | [vLLM](#vllm), [SGLang](#sglang) | — |
| <a name="model-institute-of-foundation-models-k2-horizon-0-9b"></a>[K2 Horizon 0.9B](models/institute-of-foundation-models-k2-horizon-0-9b.md) | 128k | [Weights](https://huggingface.co/IFM/K2-Horizon-0.9B) · [Setup](https://huggingface.co/IFM/K2-Horizon-0.9B) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |
| <a name="model-institute-of-foundation-models-k2-horizon-3-7b"></a>[K2 Horizon 3.7B](models/institute-of-foundation-models-k2-horizon-3-7b.md) | 512k | [Weights](https://huggingface.co/IFM/K2-Horizon-3.7B) · [Setup](https://huggingface.co/IFM/K2-Horizon-3.7B) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |
| <a name="model-institute-of-foundation-models-k2-horizon-32b"></a>[K2 Horizon 32B](models/institute-of-foundation-models-k2-horizon-32b.md) | 512k | [Weights](https://huggingface.co/IFM/K2-Horizon-32B) · [Setup](https://huggingface.co/IFM/K2-Horizon-32B) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |
| <a name="model-institute-of-foundation-models-k2-horizon-375b-a23b"></a>[K2 Horizon 375B A23B](models/institute-of-foundation-models-k2-horizon-375b-a23b.md) | 512k | [Weights](https://huggingface.co/IFM/K2-Horizon-375B-A23B) · [Setup](https://huggingface.co/IFM/K2-Horizon-375B-A23B) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |
| <a name="model-institute-of-foundation-models-k2-horizon-7b"></a>[K2 Horizon 7B](models/institute-of-foundation-models-k2-horizon-7b.md) | 512k | [Weights](https://huggingface.co/IFM/K2-Horizon-7B) · [Setup](https://huggingface.co/IFM/K2-Horizon-7B) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |
| <a name="model-institute-of-foundation-models-k2-horizon-mova-36b-a4b"></a>[K2 Horizon MoVA 36B A4B](models/institute-of-foundation-models-k2-horizon-mova-36b-a4b.md) | 512k | [Weights](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) · [Setup](https://huggingface.co/IFM/K2-Horizon-MoVA-36B-A4B) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |
| <a name="model-kimi-k3-1-pro"></a>[Kimi K3.1 Pro](models/kimi-k3-1-pro.md) | 1M | [Weights](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) · [Setup](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | [vLLM](#vllm), [SGLang](#sglang) | — |
| <a name="model-lg-ai-research-k-exaone-2-0"></a>[K-EXAONE 2.0](models/lg-ai-research-k-exaone-2-0.md) | 256k | [Weights](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) · [Setup](https://huggingface.co/LGAI-EXAONE/K-EXAONE-2.0-750B-A37B) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |
| <a name="model-liquid-ai-lfm3-1-7b"></a>[LFM3-1.7B](models/liquid-ai-lfm3-1-7b.md) | 256k | [Weights](https://huggingface.co/LiquidAI/LFM3-1.7B) · [Setup](https://huggingface.co/LiquidAI/LFM3-1.7B) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers), [llama.cpp](#llamacpp) | — |
| <a name="model-liquid-ai-lfm3-vl-2b"></a>[LFM3-VL-2B](models/liquid-ai-lfm3-vl-2b.md) | 128k | [Weights](https://huggingface.co/LiquidAI/LFM3-VL-2B) · [Setup](https://huggingface.co/LiquidAI/LFM3-VL-2B) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers), [llama.cpp](#llamacpp) | — |
| <a name="model-meta-llama-llama-3-2-3b-instruct"></a>[Llama 3.2 3B Instruct](models/meta-llama-llama-3-2-3b-instruct.md) | 128k | [Weights](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) · [Setup](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct) | [Transformers](#hugging-face-transformers), [LM Studio](https://lmstudio.ai/meta/llama-3.2-3b) | [`llama3.2:3b-instruct-q4_K_M`](https://ollama.com/library/llama3.2:3b-instruct-q4_K_M) |
| <a name="model-meta-llama-llama-3-3-70b-instruct"></a>[Llama 3.3 70B Instruct](models/meta-llama-llama-3-3-70b-instruct.md) | 128k | [Weights](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) · [Setup](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct) | [Transformers](#hugging-face-transformers), [LM Studio](https://lmstudio.ai/models/meta/llama-3.3-70b) | [`llama3.3:70b-instruct-q4_K_M`](https://ollama.com/library/llama3.3:70b-instruct-q4_K_M) |
| <a name="model-meta-muse-glimmer"></a>[Muse Glimmer](models/meta-muse-glimmer.md) | 128k | [Weights](https://huggingface.co/meta-models/Muse-Glimmer-30B) · [Setup](https://huggingface.co/meta-models/Muse-Glimmer-30B) | [llama.cpp](#llamacpp) | — |
| <a name="model-meta-muse-spark-open"></a>[Muse Spark Open](models/meta-muse-spark-open.md) | 1M | [Weights](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) · [Setup](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B) | [vLLM](#vllm), [SGLang](#sglang), [llama.cpp](#llamacpp) | — |
| <a name="model-phi-4-reasoning-plus"></a>[Phi-4-reasoning-plus](models/phi-4-reasoning-plus.md) | 32k | [Weights](https://huggingface.co/microsoft/Phi-4-reasoning-plus) · [Setup](https://huggingface.co/microsoft/Phi-4-reasoning-plus) | [Transformers](#hugging-face-transformers), [LM Studio](https://lmstudio.ai/models/microsoft/phi-4-reasoning-plus) | [`phi4-reasoning:14b-plus-q4_K_M`](https://ollama.com/library/phi4-reasoning:14b-plus-q4_K_M) |
| <a name="model-minimax-m3-1-flash"></a>[MiniMax-M3.1-Flash](models/minimax-m3-1-flash.md) | 1M | [Weights](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) · [Setup](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |
| <a name="model-mistral-medium-3-5"></a>[Mistral Medium 3.5](models/mistral-medium-3-5.md) | 256k | [Weights](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) · [Setup](https://huggingface.co/mistralai/Mistral-Medium-3.5-128B) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers), [llama.cpp](#llamacpp) | — |
| <a name="model-devstral-small-2"></a>[Devstral Small 2 (24B Instruct 2512)](models/devstral-small-2.md) | 256k | [Weights](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) · [Setup](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512) | [vLLM](#vllm), [LM Studio](https://www.lmstudio.ai/models/mistralai/devstral-small-2-2512) | [`devstral-small-2:24b-instruct-2512-q4_K_M`](https://ollama.com/library/devstral-small-2:24b-instruct-2512-q4_K_M) |
| <a name="model-ministral-3-8b-instruct"></a>[Ministral 3 8B Instruct](models/ministral-3-8b-instruct.md) | 256k | [Weights](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) · [Setup](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) | [Transformers](#hugging-face-transformers), [vLLM](#vllm), [LM Studio](https://lmstudio.ai/models/mistralai/ministral-3-8b) | [`ministral-3:8b-instruct-2512-q4_K_M`](https://ollama.com/library/ministral-3:8b-instruct-2512-q4_K_M) |
| <a name="model-mistral-large-4"></a>[Mistral Large 4](models/mistral-large-4.md) | 1M | [Weights](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) · [Setup](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B) | [vLLM](#vllm), [SGLang](#sglang) | [`orcarouter/Mistral-Large-4-1T-A52B:mix-256g`](https://ollama.com/orcarouter/Mistral-Large-4-1T-A52B:mix-256g) |
| <a name="model-mistral-small-4"></a>[Mistral Small 4](models/mistral-small-4.md) | 256k | [Weights](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) · [Setup](https://huggingface.co/mistralai/Mistral-Small-4-119B-2603) | [vLLM](#vllm), [SGLang](#sglang), [LM Studio](https://lmstudio.ai/models/mistralai/mistral-small-4) | [`frob/mistral-small-4:119b`](https://ollama.com/frob/mistral-small-4:119b) |
| <a name="model-nvidia-nemotron-3-nano-4b"></a>[NVIDIA Nemotron 3 Nano 4B](models/nvidia-nemotron-3-nano-4b.md) | unknown | [Weights](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) · [Setup](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |
| <a name="model-nvidia-nemotron-3-ultra-550b-a55b"></a>[Nemotron 3 Ultra 550B A55B](models/nvidia-nemotron-3-ultra-550b-a55b.md) | 256k | [Weights](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) · [Setup](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |
| <a name="model-nvidia-nemotron-3-5-lightning"></a>[Nemotron 3.5 Lightning](models/nvidia-nemotron-3-5-lightning.md) | 1M | [Weights](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) · [Setup](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |
| <a name="model-nvidia-nemotron-3-5-super-vl"></a>[Nemotron 3.5 Super VL](models/nvidia-nemotron-3-5-super-vl.md) | 1M | [Weights](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) · [Setup](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |
| <a name="model-nanbeige4-3-33b"></a>[Nanbeige4.3-33B](models/nanbeige4-3-33b.md) | 512k | [Weights](https://huggingface.co/Nanbeige/Nanbeige4.3-33B) · [Setup](https://huggingface.co/Nanbeige/Nanbeige4.3-33B) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |
| <a name="model-nanbeige4-3-3b"></a>[Nanbeige4.3-3B](models/nanbeige4-3-3b.md) | 512k | [Weights](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) · [Setup](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers), [llama.cpp](#llamacpp) | — |
| <a name="model-openai-gpt-oss-120b"></a>[gpt-oss-120b](models/openai-gpt-oss-120b.md) | 128k | [Weights](https://huggingface.co/openai/gpt-oss-120b) · [Setup](https://developers.openai.com/cookbook/articles/gpt-oss/run-transformers) | [Transformers](#hugging-face-transformers), [LM Studio](https://lmstudio.ai/models/openai/gpt-oss-120b) | [`gpt-oss:120b`](https://ollama.com/library/gpt-oss:120b) |
| <a name="model-openai-gpt-oss-20b"></a>[gpt-oss-20b](models/openai-gpt-oss-20b.md) | 128k | [Weights](https://huggingface.co/openai/gpt-oss-20b) · [Setup](https://developers.openai.com/cookbook/articles/gpt-oss/run-transformers) | [Transformers](#hugging-face-transformers), [LM Studio](https://lmstudio.ai/models/openai/gpt-oss-20b) | [`gpt-oss:20b`](https://ollama.com/library/gpt-oss:20b) |
| <a name="model-openbmb-minicpm5-15b-a2-5b"></a>[MiniCPM5-15B-A2.5B](models/openbmb-minicpm5-15b-a2-5b.md) | 512k | [Weights](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) · [Setup](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers), [llama.cpp](#llamacpp) | — |
| <a name="model-qwen-qwen2-5-7b-instruct"></a>[Qwen2.5 7B Instruct](models/qwen-qwen2-5-7b-instruct.md) | 128k | [Weights](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct) · [Setup](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GPTQ-Int4) | [Transformers](#hugging-face-transformers), [LM Studio](https://lmstudio.ai/models/qwen/qwen2.5-7b) | [`qwen2.5:7b-instruct`](https://ollama.com/library/qwen2.5:7b-instruct) |
| <a name="model-qwen-qwen2-5-coder-7b-instruct"></a>[Qwen2.5 Coder 7B Instruct](models/qwen-qwen2-5-coder-7b-instruct.md) | 128k | [Weights](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) · [Setup](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF) | [llama.cpp](#llamacpp), [LM Studio](https://lmstudio.ai/models/qwen/qwen2.5-coder-7b) | [`qwen2.5-coder:7b-instruct`](https://ollama.com/library/qwen2.5-coder:7b-instruct) |
| <a name="model-qwen-qwen3-5-9b"></a>[Qwen3.5 9B](models/qwen-qwen3-5-9b.md) | 256k | [Weights](https://huggingface.co/Qwen/Qwen3.5-9B) · [Setup](https://huggingface.co/Qwen/Qwen3.5-9B) | [Transformers](#hugging-face-transformers), [SGLang](#sglang), [LM Studio](https://lmstudio.ai/models/qwen/qwen3.5-9b) | [`qwen3.5:9b`](https://ollama.com/library/qwen3.5:9b) |
| <a name="model-reflection-beam-1-0"></a>[Beam 1.0](models/reflection-beam-1-0.md) | 1M | [Weights](https://huggingface.co/reflection/Beam-1.0-501B-A23B) · [Setup](https://huggingface.co/reflection/Beam-1.0-501B-A23B) | See card | — |
| <a name="model-sk-telecom-a-x-k2"></a>[A.X-K2](models/sk-telecom-a-x-k2.md) | 256k | [Weights](https://huggingface.co/skt/A.X-K2) · [Setup](https://huggingface.co/skt/A.X-K2) | [vLLM](#vllm), [Transformers](#hugging-face-transformers) | — |
| <a name="model-tencent-hy4"></a>[Tencent Hy4](models/tencent-hy4.md) | 1M | [Weights](https://huggingface.co/tencent/Hy4) · [Setup](https://huggingface.co/tencent/Hy4) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |
| <a name="model-tencent-hy4-flash"></a>[Tencent Hy4 Flash](models/tencent-hy4-flash.md) | 1M | [Weights](https://huggingface.co/tencent/Hy4-flash) · [Setup](https://huggingface.co/tencent/Hy4-flash) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |
| <a name="model-thinking-machines-inkling"></a>[Inkling](models/thinking-machines-inkling.md) | 1M | [Weights](https://huggingface.co/thinkingmachines/Inkling) · [Setup](https://huggingface.co/thinkingmachines/Inkling) | See card | — |
| <a name="model-thinking-machines-inkling-2-mini"></a>[Inkling 2 Mini](models/thinking-machines-inkling-2-mini.md) | 1M | [Weights](https://huggingface.co/thinkingmachines/Inkling-2-Mini) · [Setup](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | [vLLM](#vllm), [SGLang](#sglang), [llama.cpp](#llamacpp) | — |
| <a name="model-thinking-machines-inkling-2-small"></a>[Inkling 2 Small](models/thinking-machines-inkling-2-small.md) | 1M | [Weights](https://huggingface.co/thinkingmachines/Inkling-2-Small) · [Setup](https://huggingface.co/thinkingmachines/Inkling-2-Small) | [vLLM](#vllm), [SGLang](#sglang) | — |
| <a name="model-xiaomi-mimo-v2-6-flash"></a>[MiMo-V2.6-Flash](models/xiaomi-mimo-v2-6-flash.md) | 1M | [Weights](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) · [Setup](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) | [vLLM](#vllm), [SGLang](#sglang) | — |
| <a name="model-xiaomi-mimo-v2-6-pro"></a>[MiMo-V2.6-Pro](models/xiaomi-mimo-v2-6-pro.md) | 1M | [Weights](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) · [Setup](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) | [vLLM](#vllm), [SGLang](#sglang) | — |
| <a name="model-z-ai-glm-5-3-flash"></a>[GLM-5.3-Flash](models/z-ai-glm-5-3-flash.md) | 1M | [Weights](https://huggingface.co/zai-org/GLM-5.3-Flash) · [Setup](https://huggingface.co/zai-org/GLM-5.3-Flash) | [vLLM](#vllm), [SGLang](#sglang), [Transformers](#hugging-face-transformers) | — |

<!-- END LOCAL MODEL TABLE -->

[Back to contents](#contents)
