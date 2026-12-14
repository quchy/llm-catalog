# Model benchmark guide

Use this guide to choose a test that resembles the work you need a model to do. Each entry explains the task, how the score is calculated, one strength, and one limitation. Follow **Catalog results** to see a model’s score, test conditions, and original evidence.

Compare two results only when the benchmark version, split, tools, and scoring procedure match. An accuracy percentage counts correct answers, F1 balances precision and recall, and Elo reflects preferences between competing outputs. For example, DocVQA rewards finding an answer on a page, while ChartQA can require calculations across plotted values. A model can do well on one and struggle with the other.

[Catalog overview](README.md#at-a-glance) · [Grouped model comparisons](README.md#grouped-comparisons)

<!-- BEGIN BENCHMARK GUIDE -->

## Find a benchmark

| Task | Benchmarks |
| --- | --- |
| [Coding and tool use](#group-coding) | [Artificial Analysis Coding Agent Index](#benchmark-aa-coding-agent-index) · [BFCL v3](#benchmark-bfcl-v3) · [DeepSWE 1.1](#benchmark-deepswe-1-1) · [FrontierCode 2.0](#benchmark-frontiercode-2-0) · [HumanEval](#benchmark-humaneval) · [HumanEval+](#benchmark-humaneval-plus) · [LiveCodeBench v6](#benchmark-livecodebench-v6) · [SWE-bench Multilingual](#benchmark-swe-bench-multilingual) · [SWE-bench Pro (Public)](#benchmark-swe-bench-pro-public) · [SWE-bench Verified](#benchmark-swe-bench-verified) · [Terminal-Bench 2.1](#benchmark-terminal-bench-2-1) · [Terminal-Bench 4.1](#benchmark-terminal-bench-4-1) |
| [Vision and documents](#group-vision) | [Chartography](#benchmark-chartography) · [ChartQA](#benchmark-chartqa) · [CharXiv Reasoning](#benchmark-charxiv-reasoning) · [DocVQA](#benchmark-docvqa) · [MM MTBench](#benchmark-mm-mtbench) · [MMLongBench-Doc](#benchmark-mmlongbench-doc) · [MMMU-Pro](#benchmark-mmmu-pro) |
| [Mathematics, science, and general knowledge](#group-reasoning) | [AIME 2025](#benchmark-aime-2025) · [GPQA Diamond](#benchmark-gpqa-diamond) · [Humanity’s Last Exam](#benchmark-hle) · [MATH Maj@1](#benchmark-math-maj-1) · [MMLU-Pro](#benchmark-mmlu-pro) |
| [Instructions, long context, and languages](#group-language) | [AA Long Context Reasoning](#benchmark-aa-long-context-reasoning) · [GraphWalks](#benchmark-graphwalks) · [IFEval](#benchmark-ifeval) · [MGSM](#benchmark-mgsm) |
| [Application workflows](#group-workflows) | [Artificial Analysis AA-3D](#benchmark-aa-3d) · [FinWorkBench (Finch)](#benchmark-finworkbench-finch) · [HubSpot simulated CRM benchmark](#benchmark-hubspot-crm) · [Unity Editor and coding benchmark](#benchmark-unity-editor-coding) |

<a name="group-coding"></a>

## Coding and tool use

<a name="benchmark-aa-coding-agent-index"></a>

### Artificial Analysis Coding Agent Index

Compares coding agents across several repository and terminal evaluations.

- **Scoring.** Combines component benchmark scores into one index for a particular model and agent harness. The component suite changes between editions.
- **Strength.** Summarizes several kinds of engineering work in one screening metric.
- **Limitation.** An aggregate can hide a weak component. Check the index edition behind a release score before comparing it with the current leaderboard.
- **Sources.** [Index methodology](https://artificialanalysis.ai/methodology/coding-agents-benchmarking)

**Catalog results** · [Mistral Large 4](README.md#model-mistral-large-4)

<a name="benchmark-bfcl-v3"></a>

### BFCL v3

Tests whether a model chooses suitable functions and arguments and can carry out multi-turn tool calls.

- **Scoring.** Scores calls against task-specific checks, including arguments and, in multi-turn tasks, expected state changes and response paths.
- **Strength.** Reproducible state checks catch tool calls that look plausible but fail to complete the task.
- **Limitation.** Simulated APIs cover a limited set of behaviors. A high score gives little evidence about handling real permissions or outages.
- **Sources.** [Berkeley v3 methodology](https://gorilla.cs.berkeley.edu/blogs/13_bfcl_v3_multi_turn.html)

**Catalog results** · [Granite 4.0 H Tiny](README.md#model-granite-4-0-h-tiny)

<a name="benchmark-deepswe-1-1"></a>

### DeepSWE 1.1

Tests whether an agent can complete long, multi-step engineering changes in an existing repository.

- **Scoring.** Version 1.1 grades the committed patch in a clean environment and reports how many tasks pass.
- **Strength.** Isolated grading checks whether a change survives outside the agent’s working session.
- **Limitation.** Harness, reasoning budget, and task verifiers influence the pass rate. Match them when comparing scores labeled 1.1 or v1.1.
- **Sources.** [Version 1.1 grading methodology](https://deepswe.datacurve.ai/blog/deepswe-v1-1)

**Catalog results** · [DeepSeek V4.1 Flash (1017)](README.md#model-deepseek-v4-1-flash-1017) · [GPT-6 Luna](README.md#model-openai-gpt-6-luna)

<a name="benchmark-frontiercode-2-0"></a>

### FrontierCode 2.0

Tests whether a coding agent can produce a change an open-source maintainer would merge.

- **Scoring.** Aggregates task-level tests and weighted rubric checks. Missing a blocking requirement can zero the task.
- **Strength.** Rewards test quality, appropriate scope, and fit with the repository as well as functional correctness.
- **Limitation.** Private tasks limit independent reproduction. Harness, reasoning effort, and grading revisions matter.
- **Sources.** [Cognition methodology](https://cognition.com/blog/frontier-code-2.0)

**Catalog results** · [Claude Fable 5.2](README.md#model-anthropic-claude-fable-5-2)

<a name="benchmark-humaneval"></a>

### HumanEval

Tests whether a model can implement a short Python function from its signature and docstring.

- **Scoring.** Execution-based pass@k estimates how often at least one of k sampled solutions passes the supplied tests.
- **Strength.** Objective tests detect functional errors that a text-similarity score would miss.
- **Limitation.** The small isolated functions omit repository context. Limited tests can accept an incorrect implementation, and changing k changes the score.
- **Sources.** [Original evaluation paper](https://openai.com/index/evaluating-large-language-models-trained-on-code/)

**Catalog results** · [Llama 3.3 70B Instruct](README.md#model-meta-llama-llama-3-3-70b-instruct) · [Qwen2.5 7B Instruct](README.md#model-qwen-qwen2-5-7b-instruct) · [Qwen2.5 Coder 7B Instruct](README.md#model-qwen-qwen2-5-coder-7b-instruct)

<a name="benchmark-humaneval-plus"></a>

### HumanEval+

Tests the same Python functions as HumanEval with EvalPlus’s expanded test inputs.

- **Scoring.** Pass@k requires a generated solution to satisfy the original and additional tests.
- **Strength.** Catches edge-case failures that the original suite can miss.
- **Limitation.** The tasks still cover small functions. Match the benchmark variant and sample count when comparing scores.
- **Sources.** [EvalPlus project](https://github.com/evalplus/evalplus)

**Catalog results** · [Qwen2.5 Coder 7B Instruct](README.md#model-qwen-qwen2-5-coder-7b-instruct)

<a name="benchmark-livecodebench-v6"></a>

### LiveCodeBench v6

Tests code generation on dated competitive-programming problems from the v6 release.

- **Scoring.** Solutions run against test cases. The pass rate depends on the date window and number of sampled solutions.
- **Strength.** Problem dates let evaluators select tasks published after a model’s training cutoff.
- **Limitation.** Contest problems cover a limited part of engineering. A v6 label alone leaves the evaluation window and sampling settings unclear.
- **Sources.** [Versioned benchmark and harness](https://github.com/LiveCodeBench/LiveCodeBench#dataset-versions)

**Catalog results** · [Gemma 4 12B IT](README.md#model-google-gemma-4-12b-it) · [Gemma 4 E2B IT](README.md#model-google-gemma-4-e2b-it)

<a name="benchmark-swe-bench-multilingual"></a>

### SWE-bench Multilingual

Tests issue resolution across nine programming languages in 42 repositories.

- **Scoring.** Percentage of 300 issues resolved by a patch that passes the task’s tests.
- **Strength.** Helps evaluate repository repair outside Python using a common task structure.
- **Limitation.** An aggregate can hide failures in the programming language or build system your team uses.
- **Sources.** [Multilingual dataset](https://www.swebench.com/multilingual)

**Catalog results** · [Devstral Small 2 (24B Instruct 2512)](README.md#model-devstral-small-2)

<a name="benchmark-swe-bench-pro-public"></a>

### SWE-bench Pro (Public)

Tests repository-level fixes and features on the public split of Scale’s SWE-bench Pro suite.

- **Scoring.** Share of tasks where the submitted patch satisfies the task and regression checks.
- **Strength.** Difficult changes can require coordinating behavior across several files.
- **Limitation.** Public and commercial splits use different tasks. Check the suite revision and harness before comparing pass rates.
- **Sources.** [Scale public benchmark](https://labs.scale.com/leaderboard/swe_bench_pro?tab=public)

**Catalog results** · [GPT-5.4 mini](README.md#model-openai-gpt-5-4-mini)

<a name="benchmark-swe-bench-verified"></a>

### SWE-bench Verified

Tests an agent’s ability to resolve real issues in Python repositories on a 500-task, human-reviewed subset.

- **Scoring.** Percentage of issues resolved by a patch that passes the required issue and regression tests.
- **Strength.** Existing repositories, issue reports, and executable tests exercise realistic repair work.
- **Limitation.** The public Python tasks represent a narrow slice of engineering. Agent tools and budgets affect resolution rates.
- **Sources.** [Verified dataset](https://www.swebench.com/verified)

**Catalog results** · [Devstral Small 2 (24B Instruct 2512)](README.md#model-devstral-small-2)

<a name="benchmark-terminal-bench-2-1"></a>

### Terminal-Bench 2.1

Tests whether an agent can finish multi-step tasks in a terminal environment.

- **Scoring.** Percentage of tasks that pass their executable verifiers. Version 2.1 revises 28 of the 89 tasks in 2.0.
- **Strength.** The verifier inspects the resulting environment, so a convincing description alone cannot pass.
- **Limitation.** Tool access and time limits matter. Use the same task and verifier versions when comparing agents.
- **Sources.** [Version 2.1 release notes](https://www.tbench.ai/news/terminal-bench-2-1)

**Catalog results** · [DeepSeek V4 Pro (0813)](README.md#model-deepseek-v4-pro-0813)

<a name="benchmark-terminal-bench-4-1"></a>

### Terminal-Bench 4.1

Tests agent performance on the 4-series terminal tasks using revised task verifiers.

- **Scoring.** Percentage of tasks the agent resolves under the 4.1 grading rules.
- **Strength.** The verifier revisions address cases where earlier checks accepted a wrong result or rejected a valid one.
- **Limitation.** The 2.1 task set differs. Even for a prior 4.0 run, the saved artifacts may be insufficient to regrade the result.
- **Sources.** [Version 4.1 release notes](https://www.tbench.ai/news/terminal-bench-4-1)

**Catalog results** · [GPT-6.3 Astra](README.md#model-openai-gpt-6-3-astra)

[Back to benchmark index](#find-a-benchmark)

<a name="group-vision"></a>

## Vision and documents

<a name="benchmark-chartography"></a>

### Chartography

Tests a model’s ability to interpret specialized charts used by professionals in fields such as medicine and engineering.

- **Scoring.** Mean pass@1 on expert-written questions about 100 charts, scored against reference answers and their accepted tolerances.
- **Strength.** Unusual axes, geometries, and domain conventions reveal mistakes that simple bar charts rarely expose.
- **Limitation.** The set is small and tool access can change results. Check whether the scored run used visual tools.
- **Sources.** [Benchmark paper](https://arxiv.org/abs/2608.10677)

**Catalog results** · [Claude Opus 5.5](README.md#model-anthropic-claude-opus-5-5)

<a name="benchmark-chartqa"></a>

### ChartQA

Tests questions that require reading chart values, comparing categories, or performing arithmetic.

- **Scoring.** Relaxed accuracy counts correct answers and accepts numerical predictions within 5% of the reference value.
- **Strength.** Combines visual reading and calculation, useful when choosing a model for chart questions in reports.
- **Limitation.** The tolerance can hide costly numerical errors. The mix of human-written and automatically generated questions affects the result.
- **Sources.** [ChartQA paper](https://aclanthology.org/2022.findings-acl.177/)

**Catalog results** · [Command A Vision (July 2025)](README.md#model-cohere-command-a-vision-07-2025)

<a name="benchmark-charxiv-reasoning"></a>

### CharXiv Reasoning

Tests questions that require combining information across elements of a scientific figure.

- **Scoring.** The reasoning split scores whether the answer to each chart question is correct under the evaluator’s grading procedure.
- **Strength.** Dense published figures expose failures involving axes, legends, panels, and relationships between values.
- **Limitation.** The results depend on the grading setup and the scientific figure mix. The separate descriptive split tests different skills.
- **Sources.** [CharXiv benchmark](https://charxiv.github.io/)

**Catalog results** · [Gemini 3.8 Flash](README.md#model-google-gemini-3-8-flash)

<a name="benchmark-docvqa"></a>

### DocVQA

Tests whether a model can locate a short answer on a document page, for example a value beside a field label.

- **Scoring.** The standard metric, Average Normalized Levenshtein Similarity (ANLS), gives partial credit for small character-level differences from an accepted answer.
- **Strength.** Exercises both text recognition and the page layout needed to associate a value with its label.
- **Limitation.** A one-digit error can earn partial credit even when it makes an invoice amount wrong. The single-page task gives little evidence about multi-page synthesis.
- **Sources.** [DocVQA paper](https://arxiv.org/abs/2007.00398)

**Catalog results** · [Command A Vision (July 2025)](README.md#model-cohere-command-a-vision-07-2025) · [Gemma 3 4B IT](README.md#model-google-gemma-3-4b-it)

<a name="benchmark-mm-mtbench"></a>

### MM MTBench

Tests open-ended, multi-turn conversations about images, including follow-up instructions.

- **Scoring.** A model judge rates answers on a 1–10 scale using the image and reference answers.
- **Strength.** Assesses free-form visual dialogue that short-answer tasks leave out.
- **Limitation.** The judge, reference responses, and conversation history can influence ratings.
- **Sources.** [Evaluation dataset](https://huggingface.co/datasets/mistralai/MM-MT-Bench) · [Scoring protocol](https://arxiv.org/html/2410.07073v2)

**Catalog results** · [Ministral 3 8B Instruct](README.md#model-ministral-3-8b-instruct)

<a name="benchmark-mmlongbench-doc"></a>

### MMLongBench-Doc

Tests whether a model can answer questions from text, charts, tables, or layouts in long PDFs, sometimes using evidence from multiple pages.

- **Scoring.** The original evaluation reports generalized accuracy and F1 using extracted answers. Qwen labels its 57.7 result as a score without specifying the aggregate.
- **Strength.** Includes cross-page questions and cases where the document lacks enough evidence to answer.
- **Limitation.** Page preprocessing and answer extraction affect results. Compare the Qwen figure only with scores known to use the same aggregation.
- **Sources.** [Benchmark paper](https://arxiv.org/html/2407.01523) · [Qwen release table](https://huggingface.co/Qwen/Qwen3.5-9B)

**Catalog results** · [Qwen3.5 9B](README.md#model-qwen-qwen3-5-9b)

<a name="benchmark-mmmu-pro"></a>

### MMMU-Pro

Tests college-level subject questions that require visual evidence across many academic disciplines.

- **Scoring.** Percentage of correct multiple-choice answers. The benchmark includes standard and vision-only presentations.
- **Strength.** Filtering questions answerable from text alone makes image comprehension more important.
- **Limitation.** Answer choices still permit guessing. Match the input format, choice set, and prompting method before comparing scores.
- **Sources.** [Benchmark paper](https://arxiv.org/abs/2409.02813)

**Catalog results** · [Gemma 4 12B IT](README.md#model-google-gemma-4-12b-it) · [Gemma 4 E2B IT](README.md#model-google-gemma-4-e2b-it) · [Qwen3.5 9B](README.md#model-qwen-qwen3-5-9b)

[Back to benchmark index](#find-a-benchmark)

<a name="group-reasoning"></a>

## Mathematics, science, and general knowledge

<a name="benchmark-aime-2025"></a>

### AIME 2025

Tests multi-step mathematical problem solving using the 2025 American Invitational Mathematics Examination.

- **Scoring.** Percentage of problems for which the submitted integer matches the answer key. Check how the publisher samples and aggregates attempts.
- **Strength.** A single numeric answer makes grading objective across models.
- **Limitation.** The annual set is small. A correct integer earns credit even when the explanation is wrong, and tool use can change the score.
- **Sources.** [Competition organizer](https://maa.org/news/aime-thresholds-are-available/) · [Example scoring setup](https://arxiv.org/html/2508.10925v1)

**Catalog results** · [Phi-4-reasoning-plus](README.md#model-phi-4-reasoning-plus) · [gpt-oss-120b](README.md#model-openai-gpt-oss-120b) · [gpt-oss-20b](README.md#model-openai-gpt-oss-20b)

<a name="benchmark-gpqa-diamond"></a>

### GPQA Diamond

Tests specialist science reasoning on 198 selected graduate-level biology, chemistry, and physics questions.

- **Scoring.** Percentage of questions where the model selects the correct answer from four choices.
- **Strength.** Expert-authored questions and plausible distractors test distinctions that matter within each discipline.
- **Limitation.** The small set and multiple-choice format allow chance successes and give little evidence of experimental reasoning.
- **Sources.** [Benchmark paper](https://arxiv.org/html/2311.12022v1)

**Catalog results** · [Phi-4-reasoning-plus](README.md#model-phi-4-reasoning-plus)

<a name="benchmark-hle"></a>

### Humanity’s Last Exam

Tests whether a model can answer expert-written questions across academic fields, including questions with images.

- **Scoring.** Percentage of answers graded correct on the selected set.
- **Strength.** Difficult questions across many disciplines help distinguish candidates for research assistance.
- **Limitation.** Text-only and multimodal subsets, tool access, and dataset revisions can change the result.
- **Sources.** [Project and dataset](https://www.lastexam.ai/)

**Catalog results** · [DeepSeek V4 Pro (0813)](README.md#model-deepseek-v4-pro-0813) · [DeepSeek V4.1 Flash (1017)](README.md#model-deepseek-v4-1-flash-1017)

<a name="benchmark-math-maj-1"></a>

### MATH Maj@1

Tests solutions to competition mathematics problems with a reference final answer.

- **Scoring.** Mistral reports the share correct on a 0–1 scale under the label Maj@1. There is one sampled answer per problem.
- **Strength.** Reference answers support consistent scoring across algebra, geometry, and other contest topics.
- **Limitation.** A final-answer grade gives no partial credit for useful reasoning. The release table gives limited detail on its split and grader.
- **Sources.** [MATH dataset paper](https://arxiv.org/abs/2103.03874) · [Ministral scoring table](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512)

**Catalog results** · [Ministral 3 8B Instruct](README.md#model-ministral-3-8b-instruct)

<a name="benchmark-mmlu-pro"></a>

### MMLU-Pro

Tests academic knowledge and reasoning across 14 subjects using multiple-choice questions.

- **Scoring.** Percentage of correct choices, with up to ten candidate answers per question.
- **Strength.** Broad coverage and plausible alternatives make it a useful first check across disciplines.
- **Limitation.** Averages can hide a weak subject. Prompting, examples, and subject weighting affect comparisons.
- **Sources.** [Benchmark paper](https://arxiv.org/abs/2406.01574)

**Catalog results** · [Command A (March 2025)](README.md#model-cohere-command-a-03-2025) · [Granite 4.0 H Tiny](README.md#model-granite-4-0-h-tiny)

[Back to benchmark index](#find-a-benchmark)

<a name="group-language"></a>

## Instructions, long context, and languages

<a name="benchmark-aa-long-context-reasoning"></a>

### AA Long Context Reasoning

Tests questions that require combining evidence from across long documents.

- **Scoring.** An answer matcher checks the response against a reference. The Mistral release reports the aggregate on a 0–1 scale.
- **Strength.** Helps distinguish multi-step use of distant evidence from simple retrieval.
- **Limitation.** The document mix, context length, matcher, and benchmark revision limit transfer to a different workload.
- **Sources.** [Benchmark methodology](https://artificialanalysis.ai/evaluations/artificial-analysis-long-context-reasoning)

**Catalog results** · [Mistral Small 4](README.md#model-mistral-small-4)

<a name="benchmark-graphwalks"></a>

### GraphWalks

Tests whether a model can follow chains of relationships in a long prompt describing a synthetic directed graph.

- **Scoring.** The cataloged breadth-first search task asks for nodes at a given depth. Google reports set F1, balancing predicted-node precision and recall over 256k–1M-token prompts.
- **Strength.** Known solution sets expose multi-hop failures as the input grows.
- **Limitation.** F1 can reward an incomplete set. Graphs of synthetic identifiers give limited evidence about reading long natural-language documents.
- **Sources.** [GraphWalks dataset](https://huggingface.co/datasets/openai/graphwalks) · [Google scoring setup](https://deepmind.google/models/model-cards/gemini-4-neon/)

**Catalog results** · [Gemini 4 Neon](README.md#model-google-gemini-4-neon)

<a name="benchmark-ifeval"></a>

### IFEval

Tests whether a response follows checkable instructions such as including a required term or meeting a length constraint.

- **Scoring.** Reports the share of individual instructions or whole prompts satisfied under strict or loose checking. Meta averages the four variants in the cataloged result.
- **Strength.** Deterministic checks make formatting and instruction-following failures easy to reproduce.
- **Limitation.** A response can satisfy every constraint and still contain false or irrelevant information.
- **Sources.** [Benchmark paper](https://arxiv.org/abs/2311.07911) · [Meta evaluation table](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)

**Catalog results** · [Llama 3.2 3B Instruct](README.md#model-meta-llama-llama-3-2-3b-instruct)

<a name="benchmark-mgsm"></a>

### MGSM

Tests multilingual mathematical reasoning on the same grade-school word problems translated into ten languages.

- **Scoring.** Accuracy of the final numeric answer in each language, summarized across the evaluated languages.
- **Strength.** Matched translations help expose weaknesses specific to a language.
- **Limitation.** Averages hide language gaps. Hungarian is outside the set, and solving word problems gives little evidence about extracting facts from Hungarian journals.
- **Sources.** [Dataset and languages](https://github.com/google-research/url-nlp/tree/main/mgsm)

**Catalog results** · [Llama 3.3 70B Instruct](README.md#model-meta-llama-llama-3-3-70b-instruct)

[Back to benchmark index](#find-a-benchmark)

<a name="group-workflows"></a>

## Application workflows

<a name="benchmark-aa-3d"></a>

### Artificial Analysis AA-3D

Tests whether a model can build a usable interactive 3D scene from a written brief.

- **Scoring.** Blind comparisons between pairs of browser experiences produce a relative Elo rating.
- **Strength.** Human votes can capture visual quality and interactivity that executable tests miss.
- **Limitation.** Ratings depend on voter preferences and the pool of opponents. Elo cannot be read as a percentage of tasks completed.
- **Sources.** [AA-3D methodology](https://artificialanalysis.ai/methodology/aa-3d)

**Catalog results** · [GPT-6.2 Sol](README.md#model-openai-gpt-6-2-sol)

<a name="benchmark-finworkbench-finch"></a>

### FinWorkBench (Finch)

Tests finance and accounting workflows that require producing or editing deliverables across spreadsheets and supporting files.

- **Scoring.** The benchmark evaluates whether workflow outputs pass the required checks, using human or automated judging.
- **Strength.** Realistic multi-file deliverables exercise calculation, data handling, and reporting together.
- **Limitation.** Tool access and the judge influence the pass rate. The model announcement gives limited detail about those settings.
- **Sources.** [Benchmark paper](https://arxiv.org/abs/2512.13168) · [Evaluation harness](https://github.com/FinWorkBench/Finch)

**Catalog results** · [Mistral Large 4](README.md#model-mistral-large-4)

<a name="benchmark-hubspot-crm"></a>

### HubSpot simulated CRM benchmark

Tests CRM tasks in simulated HubSpot portals, including deal reporting and identifying stale records.

- **Scoring.** HubSpot reports a suite percentage averaged over three runs. Its account does not specify the aggregation formula.
- **Strength.** Ambiguous records exercise judgment in a recognizable business workflow.
- **Limitation.** The customer’s task mix, sample size, and rubric are undisclosed. Transfer to another CRM requires a local test.
- **Sources.** [HubSpot’s account in the release notes](https://www.anthropic.com/claude/haiku)

**Catalog results** · [Claude Haiku 5.5](README.md#model-anthropic-claude-haiku-5-5)

<a name="benchmark-unity-editor-coding"></a>

### Unity Editor and coding benchmark

Tests whether an agent can complete multi-step changes in a Unity project.

- **Scoring.** Unity reports the percentage of tasks completed and describes reopening projects to check results at runtime.
- **Strength.** Checking a running project can catch changes that look correct in source code but fail in the editor.
- **Limitation.** This is a customer evaluation. The published account omits the task set and gives limited detail for independent reproduction.
- **Sources.** [Unity’s account in the release notes](https://www.anthropic.com/claude/sonnet)

**Catalog results** · [Claude Sonnet 5.5](README.md#model-anthropic-claude-sonnet-5-5)

[Back to benchmark index](#find-a-benchmark)

<!-- END BENCHMARK GUIDE -->
