# Week 12: Buffer 1 — repair fundamentals and assess the first quarter

Days 078–084 · 17 hours total · 12 technical + 4 career + 1 review hour.

**Weekly output:** Repaired prerequisite gates and a realistic next-quarter scope.

**Prerequisite:** Pass the relevant gates from [week 11](week-11.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-078"></a>

## Day 078 — Triage

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P05 — Module 05 — Testing, Debugging, and Benchmark Discipline](../originals/pytorch-systems-and-deployment-curriculum/modules/05-testing-debugging-and-benchmark-discipline.md); [I44 — Module 44 — Profiling, Benchmarking, and Correctness](../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md). Focus on triage, using the task below to select the relevant subsection.

**External entry:** [PyTorch testing overview](https://github.com/pytorch/pytorch/blob/main/CONTRIBUTING.md#testing). See [resource verification notes](../RESOURCES.md).

**Do:** List failed gates from weeks 1–11 and rank them by dependency impact; select at most two repairs.

**Done when:** Each selected blocker has a failing input and a clear acceptance check.

**Career block:** Audit two career stories for unsupported claims. Use the [career reference](../originals/ai-career-acceleration/weeks/week-12.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-078.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-079"></a>

## Day 079 — Foundation repair

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P07 — Module 07 — Tensor Storage, Views, Strides, and Layouts](../originals/pytorch-systems-and-deployment-curriculum/modules/07-tensor-storage-views-strides-and-layouts.md); [P10 — Module 10 — Autograd Engine and Gradient Modes](../originals/pytorch-systems-and-deployment-curriculum/modules/10-autograd-engine-and-gradient-modes.md). Focus on foundation repair, using the task below to select the relevant subsection.

**External entry:** [Tensor views note](https://docs.pytorch.org/docs/stable/tensor_view.html). See [resource verification notes](../RESOURCES.md).

**Do:** Reconstruct the weakest tensor, ownership or gradient exercise without notes; repair its failure.

**Done when:** Use a fresh example rather than replaying memorized code.

**Career block:** Act on the best active interview or application next step. Use the [career reference](../originals/ai-career-acceleration/weeks/week-12.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-079.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-080"></a>

## Day 080 — Decoder repair

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I12 — Module 12 — MQA, GQA, and the KV Cache](../originals/inference-engineering-curriculum/modules/12-mqa-gqa-and-kv-cache.md); [I17 — Module 17 — Modern Model Architecture Forensics](../originals/inference-engineering-curriculum/modules/17-modern-model-architecture-forensics.md). Focus on decoder repair, using the task below to select the relevant subsection.

**External entry:** [“Fast Transformer Decoding: One Write-Head is All You Need”](https://arxiv.org/abs/1911.02150). See [resource verification notes](../RESOURCES.md).

**Do:** Re-run checkpoint and cached-generation parity on the smallest failing example.

**Done when:** Find the first wrong intermediate or document an explicitly unsupported architecture.

**Career block:** Condense the first-quarter evidence into a short resume update. Use the [career reference](../originals/ai-career-acceleration/weeks/week-12.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-080.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-081"></a>

## Day 081 — Quantization repair

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I18 — Module 18 — Quantization Fundamentals](../originals/inference-engineering-curriculum/modules/18-quantization-fundamentals.md); [I19 — Module 19 — Calibration, Error Metrics, and Evaluation](../originals/inference-engineering-curriculum/modules/19-calibration-error-metrics-and-evaluation.md). Focus on quantization repair, using the task below to select the relevant subsection.

**External entry:** [Integer-Arithmetic-Only Inference](https://arxiv.org/abs/1712.05877). See [resource verification notes](../RESOURCES.md).

**Do:** Recheck constant scales, axes, calibration leakage and evaluation definitions.

**Done when:** A corrected quantizer still passes the unmodified baseline tests.

**Career block:** List offer questions and decision criteria without assuming an offer exists. Use the [career reference](../originals/ai-career-acceleration/weeks/week-12.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-081.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-082"></a>

## Day 082 — Evidence repair

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P18 — Module 18 — PyTorch Profiler, Memory, and Diagnostics](../originals/pytorch-systems-and-deployment-curriculum/modules/18-pytorch-profiler-memory-and-diagnostics.md); [I44 — Module 44 — Profiling, Benchmarking, and Correctness](../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md). Focus on evidence repair, using the task below to select the relevant subsection.

**External entry:** [Profiler API](https://docs.pytorch.org/docs/stable/profiler.html). See [resource verification notes](../RESOURCES.md).

**Do:** Regenerate one report in a clean output directory and remove unsupported performance claims.

**Done when:** Raw records, scripts and narrative agree.

**Career block:** Practice a design follow-up under a changed memory constraint. Use the [career reference](../originals/ai-career-acceleration/weeks/week-12.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-082.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-083"></a>

## Day 083 — Quarter review

**Time:** 120 min technical + 90 min career + 60 min weekly review = 270 min.

**Read:** [P05 — Module 05 — Testing, Debugging, and Benchmark Discipline](../originals/pytorch-systems-and-deployment-curriculum/modules/05-testing-debugging-and-benchmark-discipline.md); [P28 — Module 28 — Evaluation, Quality, and Experiment Tracking](../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md). Focus on quarter review, using the task below to select the relevant subsection.

**External entry:** [PyTorch testing overview](https://github.com/pytorch/pytorch/blob/main/CONTRIBUTING.md#testing). See [resource verification notes](../RESOURCES.md).

**Do:** Use MILESTONES.md to mark pass, repeat or deferred for each gate; plan the next six weeks from evidence.

**Done when:** If a prerequisite remains broken, shift dependent weeks; never silently mark it complete.

**Career block:** Run a mock, review the three-month pipeline and select one concrete correction. Use the [career reference](../originals/ai-career-acceleration/weeks/week-12.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-083.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Close the highest-impact correctness gaps before new precision work. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-084"></a>

## Day 084 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Close the highest-impact correctness gaps before new precision work.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 05 — Testing, Debugging, and Benchmark Discipline](<../originals/pytorch-systems-and-deployment-curriculum/modules/05-testing-debugging-and-benchmark-discipline.md#local-source-walk>)** → [pytorch/torch/testing/_comparison.py:L1411-L1437](../../OSS/pytorch/torch/testing/_comparison.py#L1411-L1437) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_comparison.py#L1411-L1437).
  `assert_close` encodes dtype, device, tolerance, and mismatch-reporting rules; compare those rules with the module’s correctness contract before trusting a benchmark.
- **[Module 44 — Profiling, Benchmarking, and Correctness](<../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md#local-source-walk>)** → [vllm/vllm/benchmarks/latency.py:L76-L102](../../OSS/vllm/vllm/benchmarks/latency.py#L76-L102) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/benchmarks/latency.py#L76-L102).
  The latency harness defines request timing and aggregation. Check warm-up, first-token versus completion timing, and whether synchronization brackets actual device work.
- **[Module 07 — Tensor Storage, Views, Strides, and Layouts](<../originals/pytorch-systems-and-deployment-curriculum/modules/07-tensor-storage-views-strides-and-layouts.md#local-source-walk>)** → [pytorch/torch/storage.py:L467-L493](../../OSS/pytorch/torch/storage.py#L467-L493) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/storage.py#L467-L493).
  Storage owns the raw allocation beneath tensor views. Trace storage identity, byte size, and lifetime separately from a tensor’s shape and stride metadata.
- **[Module 10 — Autograd Engine and Gradient Modes](<../originals/pytorch-systems-and-deployment-curriculum/modules/10-autograd-engine-and-gradient-modes.md#local-source-walk>)** → [pytorch/torch/csrc/autograd/engine.cpp:L1468-L1494](../../OSS/pytorch/torch/csrc/autograd/engine.cpp#L1468-L1494) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/autograd/engine.cpp#L1468-L1494).
  The autograd engine schedules dependency-ready backward nodes and accumulates gradients. Trace the graph task and ready queues against the backward pass described in the module.
- **[Module 12 — MQA, GQA, and the KV Cache](<../originals/inference-engineering-curriculum/modules/12-mqa-gqa-and-kv-cache.md#local-source-walk>)** → [vllm/vllm/v1/core/kv_cache_manager.py:L128-L154](../../OSS/vllm/vllm/v1/core/kv_cache_manager.py#L128-L154) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/core/kv_cache_manager.py#L128-L154).
  The KV manager maps request progress to physical cache blocks. Trace allocation, append, and free operations while distinguishing logical token positions from physical storage.
- **[Module 17 — Modern Model Architecture Forensics](<../originals/inference-engineering-curriculum/modules/17-modern-model-architecture-forensics.md#local-source-walk>)** → [vllm/vllm/model_executor/models/registry.py:L1265-L1291](../../OSS/vllm/vllm/model_executor/models/registry.py#L1265-L1291) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/models/registry.py#L1265-L1291).
  The model registry maps architecture names to implementations and exposes support/inspection hooks. Trace how checkpoint metadata selects a model class.
- **[Module 18 — Quantization Fundamentals](<../originals/inference-engineering-curriculum/modules/18-quantization-fundamentals.md#local-source-walk>)** → [llama.cpp/ggml/src/ggml-quants.c:L106-L132](../../OSS/llama.cpp/ggml/src/ggml-quants.c#L106-L132) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-quants.c#L106-L132).
  Use the reference block quantizer to connect scale selection and integer packing to the format’s error and storage calculations.
- **[Module 19 — Calibration, Error Metrics, and Evaluation](<../originals/inference-engineering-curriculum/modules/19-calibration-error-metrics-and-evaluation.md#local-source-walk>)** → [vllm/vllm/model_executor/layers/quantization/base_config.py:L117-L143](../../OSS/vllm/vllm/model_executor/layers/quantization/base_config.py#L117-L143) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/layers/quantization/base_config.py#L117-L143).
  A quantization config translates checkpoint metadata into layer methods and capabilities. Follow config validation before any low-level kernel is chosen.
- **[Module 18 — PyTorch Profiler, Memory, and Diagnostics](<../originals/pytorch-systems-and-deployment-curriculum/modules/18-pytorch-profiler-memory-and-diagnostics.md#local-source-walk>)** → [pytorch/torch/profiler/profiler.py:L1150-L1176](../../OSS/pytorch/torch/profiler/profiler.py#L1150-L1176) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/profiler/profiler.py#L1150-L1176).
  The profiler context manages collection, scheduling, and trace export. Follow `step()` and the schedule state machine so measurements include the intended iterations.
- **[Module 28 — Evaluation, Quality, and Experiment Tracking](<../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md#local-source-walk>)** → [pytorch/torch/testing/_comparison.py:L1411-L1437](../../OSS/pytorch/torch/testing/_comparison.py#L1411-L1437) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_comparison.py#L1411-L1437).
  Evaluation needs an explicit numerical contract. Read the comparison helper to distinguish exact equality from tolerance-based checks and to make failures diagnostic.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [llama.cpp](../oss-repo-guides/llama.cpp/README.md)
- [GGML Quantization Reference And Types](../oss-repo-guides/llama.cpp/components/ggml-quantization-reference-and-types.md) — explains the 1 source file linked from this page as part of its full component ledger of 2 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 083: torch / direct files, _C, _C_flatbuffer, _awaits, more](../oss-repo-guides/pytorch/components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 226 tracked files.
- [Component 086: torch / onnx, optim, package, profiler, more](../oss-repo-guides/pytorch/components/086-torch-onnx-optim-package-profiler-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 200 tracked files.
- [Component 087: torch / testing, utils](../oss-repo-guides/pytorch/components/087-torch-testing-utils.md) — explains the 1 source file linked from this page as part of its full component ledger of 295 tracked files.
- [Component 091: torch/csrc / autograd, cpu, cuda, dynamo, more](../oss-repo-guides/pytorch/components/091-torch-csrc-autograd-cpu-cuda-dynamo-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 281 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / Benchmarks](../oss-repo-guides/vllm/components/vllm-benchmarks.md) — explains the 1 source file linked from this page as part of its full component ledger of 35 tracked files.
- [Vllm / Model Executor / Layers / Quantization](../oss-repo-guides/vllm/components/vllm-model-executor-layers-quantization-direct-files.md) — explains the 1 source file linked from this page as part of its full component ledger of 19 tracked files.
- [Vllm / V1 / Core](../oss-repo-guides/vllm/components/vllm-v1-core.md) — explains the 1 source file linked from this page as part of its full component ledger of 20 tracked files.
- [vLLM model family: Registry](../oss-repo-guides/vllm/components/vllm-model-family-registry.md) — explains the 1 source file linked from this page as part of its full component ledger of 1 tracked file.
