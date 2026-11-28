# Week 10: Quality evaluation and a stronger serving report

Days 064–070 · 17 hours total · 12 technical + 4 career + 1 review hour.

**Weekly output:** Held-out evaluation fixtures and benchmark report v2.

**Prerequisite:** Pass the relevant gates from [week 09](week-09.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-064"></a>

## Day 064 — Quality contract

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P28 — Module 28 — Evaluation, Quality, and Experiment Tracking](../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md); [I19 — Module 19 — Calibration, Error Metrics, and Evaluation](../originals/inference-engineering-curriculum/modules/19-calibration-error-metrics-and-evaluation.md). Focus on quality contract, using the task below to select the relevant subsection.

**External entry:** [PyTorch benchmark utilities](https://docs.pytorch.org/docs/stable/benchmark_utils.html). See [resource verification notes](../RESOURCES.md).

**Do:** Create a small reviewed evaluation set with answerable and unanswerable synthetic examples and a held-out split.

**Done when:** Define scoring and denominators before trying optimization.

**Career block:** Implement retry/backoff logic with a bounded total budget. Use the [career reference](../originals/ai-career-acceleration/weeks/week-10.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-064.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-065"></a>

## Day 065 — Generation evaluation

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P28 — Module 28 — Evaluation, Quality, and Experiment Tracking](../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md); [I44 — Module 44 — Profiling, Benchmarking, and Correctness](../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md). Focus on generation evaluation, using the task below to select the relevant subsection.

**External entry:** [PyTorch benchmark utilities](https://docs.pytorch.org/docs/stable/benchmark_utils.html). See [resource verification notes](../RESOURCES.md).

**Do:** Run the reference model or selected serving model on fixed fixtures; save outputs and configuration.

**Done when:** Report failures separately and inspect at least two disagreement cases.

**Career block:** Act on one relevant application or response. Use the [career reference](../originals/ai-career-acceleration/weeks/week-10.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-065.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-066"></a>

## Day 066 — Latency distributions

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I44 — Module 44 — Profiling, Benchmarking, and Correctness](../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md); [P18 — Module 18 — PyTorch Profiler, Memory, and Diagnostics](../originals/pytorch-systems-and-deployment-curriculum/modules/18-pytorch-profiler-memory-and-diagnostics.md). Focus on latency distributions, using the task below to select the relevant subsection.

**External entry:** [Nsight Systems User Guide](https://docs.nvidia.com/nsight-systems/UserGuide/). See [resource verification notes](../RESOURCES.md).

**Do:** Extend the runner to report sample counts, TTFT, completion latency and output throughput with explicit timing boundaries.

**Done when:** A delayed-first-output fixture produces the expected recorded timing.

**Career block:** Draft the reliability lesson from a timeout/cancellation test. Use the [career reference](../originals/ai-career-acceleration/weeks/week-10.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-066.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-067"></a>

## Day 067 — Memory hierarchy

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [E11 — Week 11: Profiling and the memory hierarchy](../originals/edge-inference-roadmap/weeks/week-11.md); [I05 — Module 05 — Performance Modeling and Roofline](../originals/inference-engineering-curriculum/modules/05-performance-modeling-and-roofline.md). Focus on memory hierarchy, using the task below to select the relevant subsection.

**External entry:** [llama.cpp repository and benchmark sources](https://github.com/ggml-org/llama.cpp). See [resource verification notes](../RESOURCES.md).

**Do:** Profile the native operator or decoder; compare a predicted bottleneck with observed allocations or timing.

**Done when:** Identify one concrete optimization hypothesis and a falsifying test.

**Career block:** Rehearse a small take-home task; stop at the time limit. Use the [career reference](../originals/ai-career-acceleration/weeks/week-10.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-067.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-068"></a>

## Day 068 — Contribution scouting

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P60 — Module 60 — PyTorch Testing, CI, and Triage](../originals/pytorch-systems-and-deployment-curriculum/modules/60-pytorch-testing-ci-and-triage.md); [I46 — Module 46 — vLLM Internals and Contributions](../originals/inference-engineering-curriculum/modules/46-vllm-internals-and-contributions.md). Focus on contribution scouting, using the task below to select the relevant subsection.

**External entry:** [PyTorch contributing guide](https://github.com/pytorch/pytorch/blob/main/CONTRIBUTING.md). See [resource verification notes](../RESOURCES.md).

**Do:** Reproduce one small issue or documentation ambiguity in the primary runtime; save a local minimal reproducer.

**Done when:** Confirm behavior at a pinned revision; do not invent an issue to satisfy a quota.

**Career block:** Explain idempotency, cancellation and failure accounting. Use the [career reference](../originals/ai-career-acceleration/weeks/week-10.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-068.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-069"></a>

## Day 069 — Evidence release

**Time:** 120 min technical + 90 min career + 60 min weekly review = 270 min.

**Read:** [P28 — Module 28 — Evaluation, Quality, and Experiment Tracking](../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md); [I44 — Module 44 — Profiling, Benchmarking, and Correctness](../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md). Focus on evidence release, using the task below to select the relevant subsection.

**External entry:** [PyTorch benchmark utilities](https://docs.pytorch.org/docs/stable/benchmark_utils.html). See [resource verification notes](../RESOURCES.md).

**Do:** Package the serving report and one quality baseline alongside the decoder tests.

**Done when:** All later optimizations have a stable correctness and quality baseline.

**Career block:** Review the take-home, rehearse system design and update the pipeline. Use the [career reference](../originals/ai-career-acceleration/weeks/week-10.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-069.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Distinguish operator error, model quality and serving performance. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-070"></a>

## Day 070 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Distinguish operator error, model quality and serving performance.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 28 — Evaluation, Quality, and Experiment Tracking](<../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md#local-source-walk>)** → [pytorch/torch/testing/_comparison.py:L1411-L1437](../../OSS/pytorch/torch/testing/_comparison.py#L1411-L1437) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_comparison.py#L1411-L1437).
  Evaluation needs an explicit numerical contract. Read the comparison helper to distinguish exact equality from tolerance-based checks and to make failures diagnostic.
- **[Module 19 — Calibration, Error Metrics, and Evaluation](<../originals/inference-engineering-curriculum/modules/19-calibration-error-metrics-and-evaluation.md#local-source-walk>)** → [vllm/vllm/model_executor/layers/quantization/base_config.py:L117-L143](../../OSS/vllm/vllm/model_executor/layers/quantization/base_config.py#L117-L143) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/layers/quantization/base_config.py#L117-L143).
  A quantization config translates checkpoint metadata into layer methods and capabilities. Follow config validation before any low-level kernel is chosen.
- **[Module 44 — Profiling, Benchmarking, and Correctness](<../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md#local-source-walk>)** → [vllm/vllm/benchmarks/latency.py:L76-L102](../../OSS/vllm/vllm/benchmarks/latency.py#L76-L102) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/benchmarks/latency.py#L76-L102).
  The latency harness defines request timing and aggregation. Check warm-up, first-token versus completion timing, and whether synchronization brackets actual device work.
- **[Module 18 — PyTorch Profiler, Memory, and Diagnostics](<../originals/pytorch-systems-and-deployment-curriculum/modules/18-pytorch-profiler-memory-and-diagnostics.md#local-source-walk>)** → [pytorch/torch/profiler/profiler.py:L1150-L1176](../../OSS/pytorch/torch/profiler/profiler.py#L1150-L1176) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/profiler/profiler.py#L1150-L1176).
  The profiler context manages collection, scheduling, and trace export. Follow `step()` and the schedule state machine so measurements include the intended iterations.
- **[Week 11: Profiling and the memory hierarchy](<../originals/edge-inference-roadmap/weeks/week-11.md#local-source-walk>)** → [llama.cpp/tools/server/bench/bench.py:L20-L46](../../OSS/llama.cpp/tools/server/bench/bench.py#L20-L46) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/bench/bench.py#L20-L46).
  The benchmark driver shows how prompts, warm-up, repetitions, and output records are assembled. Separate model-load time, prompt processing, and token-generation timing.
- **[Module 05 — Performance Modeling and Roofline](<../originals/inference-engineering-curriculum/modules/05-performance-modeling-and-roofline.md#local-source-walk>)** → [vllm/vllm/benchmarks/throughput.py:L1021-L1047](../../OSS/vllm/vllm/benchmarks/throughput.py#L1021-L1047) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/benchmarks/throughput.py#L1021-L1047).
  The benchmark harness separates workload construction, warm-up, timing, and reporting. Trace which request count and timing interval contribute to the reported throughput.
- **[Module 60 — PyTorch Testing, CI, and Triage](<../originals/pytorch-systems-and-deployment-curriculum/modules/60-pytorch-testing-ci-and-triage.md#local-source-walk>)** → [pytorch/test/test_torch.py:L5184-L5210](../../OSS/pytorch/test/test_torch.py#L5184-L5210) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/test_torch.py#L5184-L5210).
  This test makes device semantics executable: inspect its fixture, assertion, and failure case, then trace the implementation that satisfies the expected behavior.
- **[Module 46 — vLLM Internals and Contributions](<../originals/inference-engineering-curriculum/modules/46-vllm-internals-and-contributions.md#local-source-walk>)** → [vllm/vllm/v1/core/sched/scheduler.py:L728-L754](../../OSS/vllm/vllm/v1/core/sched/scheduler.py#L728-L754) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/core/sched/scheduler.py#L728-L754).
  Trace one request through scheduler output, KV block allocation, worker execution, and sampled-token return; write down which process owns each state transition.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [llama.cpp](../oss-repo-guides/llama.cpp/README.md)
- [Tools Server Benchmarks](../oss-repo-guides/llama.cpp/components/tools-server-benchmarks.md) — explains the 1 source file linked from this page as part of its full component ledger of 9 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 037: test / direct files, ao, autograd, backends, more](../oss-repo-guides/pytorch/components/037-test-direct-files-ao-autograd-backends-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 192 tracked files.
- [Component 086: torch / onnx, optim, package, profiler, more](../oss-repo-guides/pytorch/components/086-torch-onnx-optim-package-profiler-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 200 tracked files.
- [Component 087: torch / testing, utils](../oss-repo-guides/pytorch/components/087-torch-testing-utils.md) — explains the 1 source file linked from this page as part of its full component ledger of 295 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / Benchmarks](../oss-repo-guides/vllm/components/vllm-benchmarks.md) — explains the 2 source files linked from this page as part of its full component ledger of 35 tracked files.
- [Vllm / Model Executor / Layers / Quantization](../oss-repo-guides/vllm/components/vllm-model-executor-layers-quantization-direct-files.md) — explains the 1 source file linked from this page as part of its full component ledger of 19 tracked files.
- [Vllm / V1 / Core](../oss-repo-guides/vllm/components/vllm-v1-core.md) — explains the 1 source file linked from this page as part of its full component ledger of 20 tracked files.
