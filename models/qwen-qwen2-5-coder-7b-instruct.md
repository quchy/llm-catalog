# Qwen2.5 Coder 7B Instruct

[Catalog](../README.md) · [Coding and tool use](../README.md#coding-and-tool-use) · [Tiers](../tiers.md) · [Top 5](../top-5.md) · [Capabilities](../capabilities.md)

Qwen (Alibaba Cloud) · `qwen-qwen2-5-coder-7b-instruct` · Generally available · Local · Weights · open weights

[Publisher documentation](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct)

## Overview

A code-focused instruction model with an official compact GGUF for local development workflows.

**Overall** Unrated · **Coding** Unrated · **Reference cost** Local compute unpriced

**Tags** coding, edge, self-hosted

## Best at

Use it to draft functions, explain a small diff or suggest tests that the project's compiler and test suite can verify.

## Weak at

Generated code can use obsolete interfaces or miss edge cases. Small coding benchmarks do not measure success in an entire repository.

## Unreliable at

No matched AA-Omniscience v1.1 observation in this snapshot. The proposed check is a test case.

**Failure scenario to test**

A generated function may fail on empty or duplicate inputs.

## Recommended use cases

- Use it to draft functions, explain a small diff or suggest tests that the project's compiler and test suite can verify.

## When to avoid

Avoid merging a generated patch without regression tests and review of changed interfaces.

## Validation guidance

Run property tests with boundary values and duplicate keys.

## Capabilities

**Inputs → outputs** text → text

**Context** 131,072 tokens · **Max output** Unverified

Publisher supports 131,072 tokens with YaRN; the distributed default configuration is 32,768. Available memory can impose a smaller local limit.

Select a status for evidence. Undocumented means the reviewed sources did not establish support.

| Area | Feature | Status | Scope |
| --- | --- | --- | --- |
| Inputs | Text input | [Supported](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) |  |
| Inputs | Image input | Undocumented |  |
| Inputs | Audio input | Undocumented |  |
| Inputs | Video input | Undocumented |  |
| Inputs | Document input | Undocumented |  |
| Outputs | Text output | [Supported](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) |  |
| Outputs | Image output | Undocumented |  |
| Outputs | Audio output | Undocumented |  |
| Outputs | Video output | Undocumented |  |
| Outputs | Document output | Undocumented |  |
| Tasks | Reasoning | [Supported](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Mathematics | [Supported](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Coding | [Supported](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) | Publisher card describes this task or evaluates it. Runtime support can vary. |
| Tasks | Multilingual | Undocumented |  |
| API features | Structured outputs | Undocumented |  |
| API features | JSON mode | Undocumented |  |
| API features | Function calling | Undocumented |  |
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
| Customization and access | Downloadable weights | [Supported](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) | Publisher checkpoint. Hardware and runtime constraints apply. |
| Customization and access | Local inference | [Supported](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) | Publisher checkpoint. Hardware and runtime constraints apply. |

## Benchmarks

- [Overall v5.0.2](https://artificialanalysis.ai/leaderboards/models) · 2026-12-16 · Unrated. No comparable result in this edition.
- [Software development v2.1](https://artificialanalysis.ai/agents/coding-agents) · 2026-12-16 · Unrated. No comparable result in this edition.

[Index editions and methodology](../tiers.md) · [Benchmark guide](../benchmarks.md)

- **Source-reported — [HumanEval](../benchmarks.md#benchmark-humaneval):** 88.4 %. Tests whether a model can implement a short Python function from its signature and docstring. Qwen2.5-Coder technical report, Table 16, instruction-tuned checkpoint, EvalPlus evaluation harness; this is the HumanEval column, not HumanEval+. [Evidence](https://arxiv.org/html/2409.12186v3)
- **Source-reported — [HumanEval+](../benchmarks.md#benchmark-humaneval-plus):** 84.1 %. Tests the same Python functions as HumanEval with EvalPlus’s expanded test inputs. Same publisher Table 16, stricter EvalPlus HumanEval+ tests on the 7B instruction-tuned checkpoint. [Evidence](https://arxiv.org/html/2409.12186v3)

Do not transfer the general Qwen2.5-7B model's GPTQ speed or VRAM measurements to this GGUF coding release.

## Deployment and pricing

Costs below use the [catalog workload](../README.md#expected-cost). Independent evaluation costs use their own tasks.

- **Popularity signal** · 1,217,752 downloads (rolling 30 days). Measures downloads of the 7B coding checkpoint. IDE use and inference served by an existing installation are outside the count. [Hugging Face, 2026-12-14](https://huggingface.co/api/models/Qwen/Qwen2.5-Coder-7B-Instruct)
- **Access** · Hugging Face weights, Ollama local
- **Ollama (local):** `ollama run qwen2.5-coder:7b-instruct`. 4.7 GB download. Minimum unverified. [Ollama tag](https://ollama.com/library/qwen2.5-coder:7b-instruct)
- **Expected cost** · No verified metered API price. Budget local compute separately where applicable.

## Hardware and local inference

- **Run locally:** [`Qwen/Qwen2.5-Coder-7B-Instruct`](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) · [Runtime instructions](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF). llama.cpp using the official Q4_K_M GGUF
- **Local options:** [llama.cpp](../local-runtimes.md#llamacpp), [LM Studio](https://lmstudio.ai/models/qwen/qwen2.5-coder-7b). [Local setup index](../local-runtimes.md#model-qwen-qwen2-5-coder-7b-instruct)
- **Hardware:** artifact 4.68 GB (Q4_K_M). 4.68 GB is the publisher's single-file q4_k_m GGUF download. No measured peak RAM, VRAM, or device-specific throughput for this exact coding checkpoint and quantization was verified. [Hardware source](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF/tree/main)

## Security and licensing

[Apache-2.0](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct). Commercial use is permitted subject to the Apache 2.0 license, including applicable redistribution and notice requirements.

Keep the model's source-code context inside the approved environment. Review the diff and run real tests before accepting edits.

A passing unit test can miss an unintended behavior change. Private repository context can appear in verbose traces and generated examples.

## Alternatives

- Rated alternative · [GPT-6.2 Sol](openai-gpt-6-2-sol.md) · $6 (L) · OpenAI. Implement and iterate on interactive browser prototypes.
- Local option · [Kimi K3.1 Pro](kimi-k3-1-pro.md) · $2.04 (M) · OpenRouter. Trace a defect through a large repository and propose a coordinated patch.

## References

Profile reviewed 2026-12-16. Prices and usage retain their original observation dates.

- [Publisher documentation](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct)
- [arxiv.org/2409.12186v3](https://arxiv.org/html/2409.12186v3)
- [huggingface.co/Qwen2.5-Coder-7B-Instruct-GGUF](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF)
- [huggingface.co/main](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF/tree/main)
