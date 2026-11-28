# Week 38: Portfolio, interviews and systems explanations

Days 260–266 · 17 hours total · 14 technical + 2 career + 1 review hour.

**Weekly output:** Three concise case studies and a skills evidence map.

**Prerequisite:** Pass the relevant gates from [week 37](week-37.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-260"></a>

## Day 260 — Case study one

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P28 — Module 28 — Evaluation, Quality, and Experiment Tracking](../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md); [I44 — Module 44 — Profiling, Benchmarking, and Correctness](../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md). Focus on case study one, using the task below to select the relevant subsection.

**External entry:** [PyTorch benchmark utilities](https://docs.pytorch.org/docs/stable/benchmark_utils.html). See [resource verification notes](../RESOURCES.md).

**Do:** Write the baseline-to-optimization story with question, method, result and limitations.

**Done when:** Every number links to a raw result or is labeled an estimate.

**Career block:** Recall one coding or debugging pattern relevant to portfolio explanations; write a tiny example. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-260.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-261"></a>

## Day 261 — Case study two

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I12 — Module 12 — MQA, GQA, and the KV Cache](../originals/inference-engineering-curriculum/modules/12-mqa-gqa-and-kv-cache.md); [P21 — Module 21 — Attention, KV Cache, and the PyTorch Bridge](../originals/pytorch-systems-and-deployment-curriculum/modules/21-attention-kv-cache-and-pytorch-bridge.md). Focus on case study two, using the task below to select the relevant subsection.

**External entry:** [“Fast Transformer Decoding: One Write-Head is All You Need”](https://arxiv.org/abs/1911.02150). See [resource verification notes](../RESOURCES.md).

**Do:** Explain cached decoding and one bug you repaired using shapes and state diagrams on paper.

**Done when:** Reconstruct the critical function without notes.

**Career block:** Take one next step on an active opportunity; if no search is active, save one role requirement related to portfolio explanations. Use the [career reference](../originals/ai-career-acceleration/guides/job-search.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-261.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-262"></a>

## Day 262 — Case study three

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P51 — Module 51 — `torch.export` and Program Capture](../originals/pytorch-systems-and-deployment-curriculum/modules/51-torch-export-and-program-capture.md); [E20 — Week 20: Backend comparison and inference infrastructure](../originals/edge-inference-roadmap/weeks/week-20.md). Focus on case study three, using the task below to select the relevant subsection.

**External entry:** [torch.export](https://docs.pytorch.org/docs/stable/export.html). See [resource verification notes](../RESOURCES.md).

**Do:** Explain your deployment decision and resource/reliability tradeoffs.

**Done when:** Distinguish tested paths from the alternatives you only surveyed.

**Career block:** Add one verified portfolio explanations observation to an existing case study or resume evidence note. Use the [career reference](../originals/ai-career-acceleration/guides/profile-and-resume.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-262.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-263"></a>

## Day 263 — System-design mock

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I45 — Module 45 — Distributed Inference Parallelism](../originals/inference-engineering-curriculum/modules/45-distributed-inference-parallelism.md); [P50 — Module 50 — Training–Serving Parallelism Bridge](../originals/pytorch-systems-and-deployment-curriculum/modules/50-training-serving-parallelism-bridge.md). Focus on system-design mock, using the task below to select the relevant subsection.

**External entry:** [Megatron-LM paper](https://arxiv.org/abs/1909.08053). See [resource verification notes](../RESOURCES.md).

**Do:** Design a bounded inference service under explicit latency, memory and failure constraints.

**Done when:** Discuss overload, quality, observability and recovery as well as GPU utilization.

**Career block:** Maintain the single upstream work item or review a relevant test; avoid opening extra scope. Use the [career reference](../originals/ai-career-acceleration/guides/open-source-workflow.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-263.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-264"></a>

## Day 264 — Debugging mock

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P42 — Module 42 — Compiler Debugging, Minimization, and Regression Engineering](../originals/pytorch-systems-and-deployment-curriculum/modules/42-compiler-debugging-minimization-and-regression.md); [P60 — Module 60 — PyTorch Testing, CI, and Triage](../originals/pytorch-systems-and-deployment-curriculum/modules/60-pytorch-testing-ci-and-triage.md). Focus on debugging mock, using the task below to select the relevant subsection.

**External entry:** [torch.compile troubleshooting](https://docs.pytorch.org/docs/stable/torch.compiler_troubleshooting.html). See [resource verification notes](../RESOURCES.md).

**Do:** Take a saved compiler, numerics or runtime failure and debug it under a time limit.

**Done when:** Show hypothesis, smallest reproduction and verification of the repair.

**Career block:** Explain portfolio explanations aloud in five minutes, then write the hardest follow-up question. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-264.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-265"></a>

## Day 265 — Portfolio gate

**Time:** 165 min technical + 45 min career + 60 min weekly review = 270 min.

**Read:** [P62 — Module 62 — PyTorch Ecosystem Capstone](../originals/pytorch-systems-and-deployment-curriculum/modules/62-pytorch-ecosystem-capstone.md). Focus on portfolio gate, using the task below to select the relevant subsection.

**External entry:** [PyTorch ecosystem](https://pytorch.org/ecosystem/). See [resource verification notes](../RESOURCES.md).

**Do:** Link the three cases, selected code and contribution dossier from a concise portfolio index.

**Done when:** Skills claimed in the resume have demonstrable evidence; no checklist-based mastery claim.

**Career block:** Use this 45-minute block for a mock with debrief or the highest-value active application; use portfolio explanations as evidence. Use the [career reference](../originals/ai-career-acceleration/guides/funnel-and-review.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-265.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Defend decisions without relying on prepared slides. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-266"></a>

## Day 266 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Defend decisions without relying on prepared slides.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 28 — Evaluation, Quality, and Experiment Tracking](<../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md#local-source-walk>)** → [pytorch/torch/testing/_comparison.py:L1411-L1437](../../OSS/pytorch/torch/testing/_comparison.py#L1411-L1437) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_comparison.py#L1411-L1437).
  Evaluation needs an explicit numerical contract. Read the comparison helper to distinguish exact equality from tolerance-based checks and to make failures diagnostic.
- **[Module 44 — Profiling, Benchmarking, and Correctness](<../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md#local-source-walk>)** → [vllm/vllm/benchmarks/latency.py:L76-L102](../../OSS/vllm/vllm/benchmarks/latency.py#L76-L102) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/benchmarks/latency.py#L76-L102).
  The latency harness defines request timing and aggregation. Check warm-up, first-token versus completion timing, and whether synchronization brackets actual device work.
- **[Module 12 — MQA, GQA, and the KV Cache](<../originals/inference-engineering-curriculum/modules/12-mqa-gqa-and-kv-cache.md#local-source-walk>)** → [vllm/vllm/v1/core/kv_cache_manager.py:L128-L154](../../OSS/vllm/vllm/v1/core/kv_cache_manager.py#L128-L154) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/core/kv_cache_manager.py#L128-L154).
  The KV manager maps request progress to physical cache blocks. Trace allocation, append, and free operations while distinguishing logical token positions from physical storage.
- **[Module 21 — Attention, KV Cache, and the PyTorch Bridge](<../originals/pytorch-systems-and-deployment-curriculum/modules/21-attention-kv-cache-and-pytorch-bridge.md#local-source-walk>)** → [pytorch/torch/nn/functional.py:L6507-L6533](../../OSS/pytorch/torch/nn/functional.py#L6507-L6533) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/functional.py#L6507-L6533).
  Scaled dot-product attention is a public functional boundary that can dispatch to different kernels. Follow mask, causal, dropout, and layout inputs to see why equivalent equations may take different execution paths.
- **[Module 51 — `torch.export` and Program Capture](<../originals/pytorch-systems-and-deployment-curriculum/modules/51-torch-export-and-program-capture.md#local-source-walk>)** → [pytorch/torch/export/__init__.py:L55-L81](../../OSS/pytorch/torch/export/__init__.py#L55-L81) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/export/__init__.py#L55-L81).
  `torch.export.export` captures a graph under explicit shape and control-flow constraints. Compare guards and graph signatures with the program-capture contract in the module.
- **[Week 20: Backend comparison and inference infrastructure](<../originals/edge-inference-roadmap/weeks/week-20.md#local-source-walk>)** → [GenieX/sdk/src/registry.cpp:L199-L224](../../OSS/GenieX/sdk/src/registry.cpp#L199-L224) · [pinned upstream `cbc93b313d65`](https://github.com/qualcomm/GenieX/blob/cbc93b313d6524b056d67975b8cc9f1f9977727b/sdk/src/registry.cpp#L199-L224).
  The registry selects a backend through a stable SDK interface. Trace registration, capability selection, and instance creation to see how runtime comparison can share one caller contract.
- **[Module 45 — Distributed Inference Parallelism](<../originals/inference-engineering-curriculum/modules/45-distributed-inference-parallelism.md#local-source-walk>)** → [vllm/vllm/distributed/parallel_state.py:L423-L449](../../OSS/vllm/vllm/distributed/parallel_state.py#L423-L449) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/distributed/parallel_state.py#L423-L449).
  The coordinator records rank groups and communication topology. Trace group construction to the collective or worker placement that consumes it.
- **[Module 50 — Training–Serving Parallelism Bridge](<../originals/pytorch-systems-and-deployment-curriculum/modules/50-training-serving-parallelism-bridge.md#local-source-walk>)** → [pytorch/torch/export/exported_program.py:L1100-L1126](../../OSS/pytorch/torch/export/exported_program.py#L1100-L1126) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/export/exported_program.py#L1100-L1126).
  The exported program is the interchange point between training code and downstream serving runtimes. Inspect its graph signature, state/constants, and validation before deployment.
- **[Module 42 — Compiler Debugging, Minimization, and Regression Engineering](<../originals/pytorch-systems-and-deployment-curriculum/modules/42-compiler-debugging-minimization-and-regression.md#local-source-walk>)** → [pytorch/torch/_dynamo/utils.py:L758-L784](../../OSS/pytorch/torch/_dynamo/utils.py#L758-L784) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_dynamo/utils.py#L758-L784).
  Compiler timing and diagnostics are instrumented around Dynamo work. Read this helper with the compiler logs in the module and distinguish frontend time from backend compile and execution time.
- **[Module 60 — PyTorch Testing, CI, and Triage](<../originals/pytorch-systems-and-deployment-curriculum/modules/60-pytorch-testing-ci-and-triage.md#local-source-walk>)** → [pytorch/test/test_torch.py:L5184-L5210](../../OSS/pytorch/test/test_torch.py#L5184-L5210) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/test_torch.py#L5184-L5210).
  This test makes device semantics executable: inspect its fixture, assertion, and failure case, then trace the implementation that satisfies the expected behavior.
- **[Module 62 — PyTorch Ecosystem Capstone](<../originals/pytorch-systems-and-deployment-curriculum/modules/62-pytorch-ecosystem-capstone.md#local-source-walk>)** → [executorch/runtime/executor/method.cpp:L1946-L1972](../../OSS/executorch/runtime/executor/method.cpp#L1946-L1972) · [pinned upstream `48afcd7b824e`](https://github.com/pytorch/executorch/blob/48afcd7b824eb6e1a8e82c5916699c9a0812fa28/runtime/executor/method.cpp#L1946-L1972).
  The runtime method executes a loaded program’s instruction stream. Trace the program-to-runtime handoff and compare it with the PyTorch export artifact from this module.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [GenieX](../oss-repo-guides/GenieX/README.md)
- [SDK plugin registry and loader](../oss-repo-guides/GenieX/components/sdk-plugin-registry-and-loader.md) — explains the 1 source file linked from this page as part of its full component ledger of 2 tracked files.

### [Strata](../oss-repo-guides/Strata/README.md)
- [Engine tensor parallel](../oss-repo-guides/Strata/components/engine-tensor-parallel.md) — explains the 1 source file linked from this page as part of its full component ledger of 3 tracked files.

### [Basalt](../oss-repo-guides/basalt/README.md)
- [Src / Model](../oss-repo-guides/basalt/components/src-model.md) — explains the 1 source file linked from this page as part of its full component ledger of 9 tracked files.

### [ExecuTorch](../oss-repo-guides/executorch/README.md)
- [Runtime / Executor](../oss-repo-guides/executorch/components/runtime-executor.md) — explains the 1 source file linked from this page as part of its full component ledger of 43 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 037: test / direct files, ao, autograd, backends, more](../oss-repo-guides/pytorch/components/037-test-direct-files-ao-autograd-backends-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 192 tracked files.
- [Component 083: torch / direct files, _C, _C_flatbuffer, _awaits, more](../oss-repo-guides/pytorch/components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 226 tracked files.
- [Component 084: torch / distributions, export, fft, foreach, more](../oss-repo-guides/pytorch/components/084-torch-distributions-export-fft-foreach-more.md) — explains the 2 source files linked from this page as part of its full component ledger of 296 tracked files.
- [Component 085: torch / masked, monitor, mps, mtia, more](../oss-repo-guides/pytorch/components/085-torch-masked-monitor-mps-mtia-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 281 tracked files.
- [Component 087: torch / testing, utils](../oss-repo-guides/pytorch/components/087-torch-testing-utils.md) — explains the 1 source file linked from this page as part of its full component ledger of 295 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / Benchmarks](../oss-repo-guides/vllm/components/vllm-benchmarks.md) — explains the 1 source file linked from this page as part of its full component ledger of 35 tracked files.
- [Vllm / Distributed](../oss-repo-guides/vllm/components/vllm-distributed.md) — explains the 1 source file linked from this page as part of its full component ledger of 242 tracked files.
- [Vllm / V1 / Core](../oss-repo-guides/vllm/components/vllm-v1-core.md) — explains the 1 source file linked from this page as part of its full component ledger of 20 tracked files.
