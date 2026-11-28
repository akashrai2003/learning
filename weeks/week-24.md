# Week 24: Buffer 2 — consolidate quantization, kernels and serving

Days 162–168 · 17 hours total · 14 technical + 2 career + 1 review hour.

**Weekly output:** Repaired optimization evidence and one selected specialization.

**Prerequisite:** Pass the relevant gates from [week 23](week-23.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-162"></a>

## Day 162 — Dependency audit

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P05 — Module 05 — Testing, Debugging, and Benchmark Discipline](../originals/pytorch-systems-and-deployment-curriculum/modules/05-testing-debugging-and-benchmark-discipline.md); [I44 — Module 44 — Profiling, Benchmarking, and Correctness](../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md). Focus on dependency audit, using the task below to select the relevant subsection.

**External entry:** [PyTorch testing overview](https://github.com/pytorch/pytorch/blob/main/CONTRIBUTING.md#testing). See [resource verification notes](../RESOURCES.md).

**Do:** List unresolved gates from weeks 13–23; choose one correctness and one reproducibility repair.

**Done when:** Each repair is small enough to validate this week.

**Career block:** Recall one coding or debugging pattern relevant to six-month evidence audit; write a tiny example. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-162.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-163"></a>

## Day 163 — Numerics repair

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I21 — Module 21 — Weight-Only INT8/INT4 and Packing](../originals/inference-engineering-curriculum/modules/21-weight-only-int8-int4-and-packing.md); [P24 — Module 24 — TorchAO: Quantization, Sparsity, and Low-Bit Tensors](../originals/pytorch-systems-and-deployment-curriculum/modules/24-torchao-quantization-sparsity-and-low-bit.md). Focus on numerics repair, using the task below to select the relevant subsection.

**External entry:** [TorchAO repository](https://github.com/pytorch/ao). See [resource verification notes](../RESOURCES.md).

**Do:** Re-run quantized packing, calibration and held-out checks on the smallest failing example.

**Done when:** No unexplained packed-format or quality regression remains.

**Career block:** Take one next step on an active opportunity; if no search is active, save one role requirement related to six-month evidence audit. Use the [career reference](../originals/ai-career-acceleration/guides/job-search.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-163.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-164"></a>

## Day 164 — Compiler repair

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P35 — Module 35 — `torch.library` and Python Custom Operators](../originals/pytorch-systems-and-deployment-curriculum/modules/35-torch-library-and-python-custom-ops.md); [P42 — Module 42 — Compiler Debugging, Minimization, and Regression Engineering](../originals/pytorch-systems-and-deployment-curriculum/modules/42-compiler-debugging-minimization-and-regression.md). Focus on compiler repair, using the task below to select the relevant subsection.

**External entry:** [torch.library](https://docs.pytorch.org/docs/stable/library.html). See [resource verification notes](../RESOURCES.md).

**Do:** Reconstruct the custom-op schema/fake implementation and re-run the dynamic input contract.

**Done when:** Unsupported cases fail clearly or fall back correctly.

**Career block:** Add one verified six-month evidence audit observation to an existing case study or resume evidence note. Use the [career reference](../originals/ai-career-acceleration/guides/profile-and-resume.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-164.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-165"></a>

## Day 165 — Kernel repair

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I36 — Module 36 — CUDA Execution, Memory, and Streams](../originals/inference-engineering-curriculum/modules/36-cuda-execution-memory-and-streams.md); [I29 — Module 29 — Attention IO Complexity and Online Softmax](../originals/inference-engineering-curriculum/modules/29-attention-io-complexity-and-online-softmax.md). Focus on kernel repair, using the task below to select the relevant subsection.

**External entry:** [CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/). See [resource verification notes](../RESOURCES.md).

**Do:** Repeat the weakest tail, mask or synchronization test and inspect the first divergent output.

**Done when:** The repaired kernel still agrees with the untouched oracle.

**Career block:** Maintain the single upstream work item or review a relevant test; avoid opening extra scope. Use the [career reference](../originals/ai-career-acceleration/guides/open-source-workflow.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-165.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-166"></a>

## Day 166 — Runtime repair

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I31 — Module 31 — PagedAttention and KV Memory Management](../originals/inference-engineering-curriculum/modules/31-pagedattention-and-memory-management.md); [I34 — Module 34 — Continuous Batching, Chunked Prefill, and Prefix Cache](../originals/inference-engineering-curriculum/modules/34-continuous-batching-chunked-prefill-and-prefix-cache.md). Focus on runtime repair, using the task below to select the relevant subsection.

**External entry:** [Efficient Memory Management with PagedAttention](https://arxiv.org/abs/2309.06180). See [resource verification notes](../RESOURCES.md).

**Do:** Replay allocation, cancellation and long-request fairness cases in the simulator.

**Done when:** All requests have an explicit final state and no leaked blocks.

**Career block:** Explain six-month evidence audit aloud in five minutes, then write the hardest follow-up question. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-166.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-167"></a>

## Day 167 — Second-quarter review

**Time:** 165 min technical + 45 min career + 60 min weekly review = 270 min.

**Read:** [P28 — Module 28 — Evaluation, Quality, and Experiment Tracking](../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md); [I44 — Module 44 — Profiling, Benchmarking, and Correctness](../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md). Focus on second-quarter review, using the task below to select the relevant subsection.

**External entry:** [PyTorch benchmark utilities](https://docs.pytorch.org/docs/stable/benchmark_utils.html). See [resource verification notes](../RESOURCES.md).

**Do:** Choose the primary runtime and one deployment backend for the remaining plan.

**Done when:** Document deferred alternatives and keep one upstream work item active at most.

**Career block:** Use this 45-minute block for a mock with debrief or the highest-value active application; use six-month evidence audit as evidence. Use the [career reference](../originals/ai-career-acceleration/guides/funnel-and-review.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-167.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Close correctness gaps before adding distributed or mobile environments. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-168"></a>

## Day 168 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Close correctness gaps before adding distributed or mobile environments.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 05 — Testing, Debugging, and Benchmark Discipline](<../originals/pytorch-systems-and-deployment-curriculum/modules/05-testing-debugging-and-benchmark-discipline.md#local-source-walk>)** → [pytorch/torch/testing/_comparison.py:L1411-L1437](../../OSS/pytorch/torch/testing/_comparison.py#L1411-L1437) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_comparison.py#L1411-L1437).
  `assert_close` encodes dtype, device, tolerance, and mismatch-reporting rules; compare those rules with the module’s correctness contract before trusting a benchmark.
- **[Module 44 — Profiling, Benchmarking, and Correctness](<../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md#local-source-walk>)** → [vllm/vllm/benchmarks/latency.py:L76-L102](../../OSS/vllm/vllm/benchmarks/latency.py#L76-L102) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/benchmarks/latency.py#L76-L102).
  The latency harness defines request timing and aggregation. Check warm-up, first-token versus completion timing, and whether synchronization brackets actual device work.
- **[Module 21 — Weight-Only INT8/INT4 and Packing](<../originals/inference-engineering-curriculum/modules/21-weight-only-int8-int4-and-packing.md#local-source-walk>)** → [vllm/vllm/model_executor/layers/quantization/awq_triton.py:L283-L309](../../OSS/vllm/vllm/model_executor/layers/quantization/awq_triton.py#L283-L309) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/model_executor/layers/quantization/awq_triton.py#L283-L309).
  AWQ runtime code consumes precomputed activation-aware scales and packed weights. Trace weight unpacking, activation scaling, and the selected matrix kernel.
- **[Module 24 — TorchAO: Quantization, Sparsity, and Low-Bit Tensors](<../originals/pytorch-systems-and-deployment-curriculum/modules/24-torchao-quantization-sparsity-and-low-bit.md#local-source-walk>)** → [pytorch/torch/ao/quantization/quantize_fx.py:L250-L276](../../OSS/pytorch/torch/ao/quantization/quantize_fx.py#L250-L276) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/ao/quantization/quantize_fx.py#L250-L276).
  FX preparation inserts observers or fake-quant modules around graph operations. Trace which graph nodes are annotated and which calibration statistics later control conversion.
- **[Module 35 — `torch.library` and Python Custom Operators](<../originals/pytorch-systems-and-deployment-curriculum/modules/35-torch-library-and-python-custom-ops.md#local-source-walk>)** → [pytorch/torch/_library/custom_ops.py:L37-L63](../../OSS/pytorch/torch/_library/custom_ops.py#L37-L63) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_library/custom_ops.py#L37-L63).
  The Python custom-op decorator registers a callable with dispatcher-visible schema and fake/meta behavior. Follow registration, implementation, and fake-tensor handling as one contract.
- **[Module 42 — Compiler Debugging, Minimization, and Regression Engineering](<../originals/pytorch-systems-and-deployment-curriculum/modules/42-compiler-debugging-minimization-and-regression.md#local-source-walk>)** → [pytorch/torch/_dynamo/utils.py:L758-L784](../../OSS/pytorch/torch/_dynamo/utils.py#L758-L784) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_dynamo/utils.py#L758-L784).
  Compiler timing and diagnostics are instrumented around Dynamo work. Read this helper with the compiler logs in the module and distinguish frontend time from backend compile and execution time.
- **[Module 36 — CUDA Execution, Memory, and Streams](<../originals/inference-engineering-curriculum/modules/36-cuda-execution-memory-and-streams.md#local-source-walk>)** → [pytorch/c10/cuda/CUDAStream.cpp:L221-L247](../../OSS/pytorch/c10/cuda/CUDAStream.cpp#L221-L247) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/c10/cuda/CUDAStream.cpp#L221-L247).
  CUDA stream access is part of the execution contract around kernel launches. Trace stream selection and synchronization before interpreting host-side timing or graph capture.
- **[Module 29 — Attention IO Complexity and Online Softmax](<../originals/inference-engineering-curriculum/modules/29-attention-io-complexity-and-online-softmax.md#local-source-walk>)** → [vllm/vllm/v1/attention/backends/flash_attn.py:L392-L418](../../OSS/vllm/vllm/v1/attention/backends/flash_attn.py#L392-L418) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/attention/backends/flash_attn.py#L392-L418).
  The attention backend receives query, key, value, and block/sequence metadata. Use its layout and launch contract to connect IO complexity to what the kernel can reuse.
- **[Module 31 — PagedAttention and KV Memory Management](<../originals/inference-engineering-curriculum/modules/31-pagedattention-and-memory-management.md#local-source-walk>)** → [vllm/vllm/v1/core/block_pool.py:L103-L129](../../OSS/vllm/vllm/v1/core/block_pool.py#L103-L129) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/core/block_pool.py#L103-L129).
  The block pool owns physical KV blocks and reference counts. Follow allocation and eviction to connect PagedAttention’s logical block table to memory management.
- **[Module 34 — Continuous Batching, Chunked Prefill, and Prefix Cache](<../originals/inference-engineering-curriculum/modules/34-continuous-batching-chunked-prefill-and-prefix-cache.md#local-source-walk>)** → [sglang/python/sglang/srt/managers/scheduler.py:L2240-L2266](../../OSS/sglang/python/sglang/srt/managers/scheduler.py#L2240-L2266) · [pinned upstream `0d311f2508d8`](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/srt/managers/scheduler.py#L2240-L2266).
  The scheduler event loop ingests requests, chooses a batch, and coordinates model-worker progress. Compare prefill/decode choices with the queue and radix-cache state before attributing throughput gains.
- **[Module 28 — Evaluation, Quality, and Experiment Tracking](<../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md#local-source-walk>)** → [pytorch/torch/testing/_comparison.py:L1411-L1437](../../OSS/pytorch/torch/testing/_comparison.py#L1411-L1437) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_comparison.py#L1411-L1437).
  Evaluation needs an explicit numerical contract. Read the comparison helper to distinguish exact equality from tolerance-based checks and to make failures diagnostic.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [Strata](../oss-repo-guides/Strata/README.md)
- [Terminal server request and runtime support](../oss-repo-guides/Strata/components/terminal-server-request-and-runtime-support.md) — explains the 1 source file linked from this page as part of its full component ledger of 9 tracked files.

### [Basalt](../oss-repo-guides/basalt/README.md)
- [Include / Basalt / Model](../oss-repo-guides/basalt/components/include-basalt-model.md) — explains the 1 source file linked from this page as part of its full component ledger of 11 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 024: c10 / direct files, benchmark, core, cuda, more](../oss-repo-guides/pytorch/components/024-c10-direct-files-benchmark-core-cuda-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 262 tracked files.
- [Component 080: torch / _export, _functorch, _higher_order_ops, _lazy, more](../oss-repo-guides/pytorch/components/080-torch-export-functorch-higher-order-ops-lazy-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 290 tracked files.
- [Component 082: torch / ao, autograd, backends, compiler, more](../oss-repo-guides/pytorch/components/082-torch-ao-autograd-backends-compiler-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 273 tracked files.
- [Component 083: torch / direct files, _C, _C_flatbuffer, _awaits, more](../oss-repo-guides/pytorch/components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 226 tracked files.
- [Component 087: torch / testing, utils](../oss-repo-guides/pytorch/components/087-torch-testing-utils.md) — explains the 1 source file linked from this page as part of its full component ledger of 295 tracked files.

### [SGLang](../oss-repo-guides/sglang/README.md)
- [SRT managers](../oss-repo-guides/sglang/components/srt-managers.md) — explains the 1 source file linked from this page as part of its full component ledger of 70 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / Benchmarks](../oss-repo-guides/vllm/components/vllm-benchmarks.md) — explains the 1 source file linked from this page as part of its full component ledger of 35 tracked files.
- [Vllm / Model Executor / Layers / Quantization](../oss-repo-guides/vllm/components/vllm-model-executor-layers-quantization-direct-files.md) — explains the 1 source file linked from this page as part of its full component ledger of 19 tracked files.
- [Vllm / V1 / Attention](../oss-repo-guides/vllm/components/vllm-v1-attention.md) — explains the 1 source file linked from this page as part of its full component ledger of 133 tracked files.
- [Vllm / V1 / Core](../oss-repo-guides/vllm/components/vllm-v1-core.md) — explains the 1 source file linked from this page as part of its full component ledger of 20 tracked files.
