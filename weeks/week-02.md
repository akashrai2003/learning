# Week 02: Tensor shapes, layouts and C++ control flow

Days 008–014 · 17 hours total · 12 technical + 4 career + 1 review hour.

**Weekly output:** Shape notebook, layout inspector and runner validation.

**Prerequisite:** Pass the relevant gates from [week 01](week-01.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-008"></a>

## Day 008 — Address arithmetic

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P07 — Module 07 — Tensor Storage, Views, Strides, and Layouts](../originals/pytorch-systems-and-deployment-curriculum/modules/07-tensor-storage-views-strides-and-layouts.md); [P08 — Module 08 — Shapes, Indexing, Broadcasting, and einsum](../originals/pytorch-systems-and-deployment-curriculum/modules/08-shapes-indexing-broadcasting-and-einsum.md); [I03 — Module 03 — Tensor Math, Shapes, and Einstein Notation](../originals/inference-engineering-curriculum/modules/03-tensor-math-shapes-and-einsum.md). Focus on address arithmetic, using the task below to select the relevant subsection.

**External entry:** [Tensor views note](https://docs.pytorch.org/docs/stable/tensor_view.html). See [resource verification notes](../RESOURCES.md).

**Do:** Build a layout inspector for shape, stride and offset; hand-compute addresses for a small tensor and its transpose.

**Done when:** Predictions match actual indexing for five cases.

**Career block:** Solve one short dictionary/array problem and explain complexity. Use the [career reference](../originals/ai-career-acceleration/weeks/week-02.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-008.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-009"></a>

## Day 009 — Broadcasting and loops

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P08 — Module 08 — Shapes, Indexing, Broadcasting, and einsum](../originals/pytorch-systems-and-deployment-curriculum/modules/08-shapes-indexing-broadcasting-and-einsum.md); [E02 — Week 02: Control flow, numeric types and reproducible experiments](../originals/edge-inference-roadmap/weeks/week-02.md). Focus on broadcasting and loops, using the task below to select the relevant subsection.

**External entry:** [Broadcasting semantics](https://docs.pytorch.org/docs/stable/notes/broadcasting.html). See [resource verification notes](../RESOURCES.md).

**Do:** Implement a C++ dot product with loops and argument checks; implement the same shape contract in PyTorch.

**Done when:** Compare odd lengths, length one and mismatched inputs against a hand oracle.

**Career block:** Qualify two roles and record eligibility evidence from current postings. Use the [career reference](../originals/ai-career-acceleration/weeks/week-02.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-009.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-010"></a>

## Day 010 — Views and copies

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P07 — Module 07 — Tensor Storage, Views, Strides, and Layouts](../originals/pytorch-systems-and-deployment-curriculum/modules/07-tensor-storage-views-strides-and-layouts.md); [P12 — Module 12 — torch.nn.functional and Dispatch Semantics](../originals/pytorch-systems-and-deployment-curriculum/modules/12-torch-nn-functional-and-dispatch-semantics.md). Focus on views and copies, using the task below to select the relevant subsection.

**External entry:** [Tensor views note](https://docs.pytorch.org/docs/stable/tensor_view.html). See [resource verification notes](../RESOURCES.md).

**Do:** Compare slice, transpose, reshape, clone and expand; record alias behavior before using these in model code.

**Done when:** Explain one view failure and one hidden allocation.

**Career block:** Draft a short baseline-method note; publish only if useful and ready. Use the [career reference](../originals/ai-career-acceleration/weeks/week-02.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-010.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-011"></a>

## Day 011 — Streaming records

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P03 — Module 03 — Python Performance and Data Model](../originals/pytorch-systems-and-deployment-curriculum/modules/03-python-performance-and-data-model.md); [P05 — Module 05 — Testing, Debugging, and Benchmark Discipline](../originals/pytorch-systems-and-deployment-curriculum/modules/05-testing-debugging-and-benchmark-discipline.md). Focus on streaming records, using the task below to select the relevant subsection.

**External entry:** [Python data model](https://docs.python.org/3/reference/datamodel.html). See [resource verification notes](../RESOURCES.md).

**Do:** Extend the baseline parser with fragmented events and delayed first output using a local fixture.

**Done when:** Malformed events and midstream failure remain distinguishable from success.

**Career block:** Read contribution guidance for one primary repo and record the policy date. Use the [career reference](../originals/ai-career-acceleration/weeks/week-02.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-011.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-012"></a>

## Day 012 — Integer and float arithmetic

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [E02 — Week 02: Control flow, numeric types and reproducible experiments](../originals/edge-inference-roadmap/weeks/week-02.md); [P04 — Module 04 — Tensor Math and Numerical Contracts](../originals/pytorch-systems-and-deployment-curriculum/modules/04-tensor-math-and-numerical-contracts.md). Focus on integer and float arithmetic, using the task below to select the relevant subsection.

**External entry:** [C++ language curriculum](https://www.learncpp.com/). See [resource verification notes](../RESOURCES.md).

**Do:** Write a size estimator using checked integer arithmetic and compare float32 reductions with float64.

**Done when:** Show a safe overflow rejection and one rounding counterexample.

**Career block:** Rehearse one backend incident using situation, decision and result. Use the [career reference](../originals/ai-career-acceleration/weeks/week-02.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-012.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-013"></a>

## Day 013 — Layout benchmark

**Time:** 120 min technical + 90 min career + 60 min weekly review = 270 min.

**Read:** [P07 — Module 07 — Tensor Storage, Views, Strides, and Layouts](../originals/pytorch-systems-and-deployment-curriculum/modules/07-tensor-storage-views-strides-and-layouts.md); [I05 — Module 05 — Performance Modeling and Roofline](../originals/inference-engineering-curriculum/modules/05-performance-modeling-and-roofline.md). Focus on layout benchmark, using the task below to select the relevant subsection.

**External entry:** [Tensor views note](https://docs.pytorch.org/docs/stable/tensor_view.html). See [resource verification notes](../RESOURCES.md).

**Do:** Measure contiguous versus transposed matrix multiplication at a few small shapes; include conversion cost.

**Done when:** The report distinguishes metadata operations from data copies.

**Career block:** Run a 30-minute design mock; spend the remaining block on one targeted application and tracker review. Use the [career reference](../originals/ai-career-acceleration/weeks/week-02.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-013.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Predict five tensor layouts and explain one measured copy. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-014"></a>

## Day 014 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Predict five tensor layouts and explain one measured copy.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 07 — Tensor Storage, Views, Strides, and Layouts](<../originals/pytorch-systems-and-deployment-curriculum/modules/07-tensor-storage-views-strides-and-layouts.md#local-source-walk>)** → [pytorch/torch/storage.py:L467-L493](../../OSS/pytorch/torch/storage.py#L467-L493) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/storage.py#L467-L493).
  Storage owns the raw allocation beneath tensor views. Trace storage identity, byte size, and lifetime separately from a tensor’s shape and stride metadata.
- **[Module 08 — Shapes, Indexing, Broadcasting, and einsum](<../originals/pytorch-systems-and-deployment-curriculum/modules/08-shapes-indexing-broadcasting-and-einsum.md#local-source-walk>)** → [pytorch/aten/src/ATen/native/TensorShape.cpp:L606-L632](../../OSS/pytorch/aten/src/ATen/native/TensorShape.cpp#L606-L632) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/TensorShape.cpp#L606-L632).
  The view/reshape path shows when shape changes can reuse storage and when a copy is required; compare its stride checks with the module’s examples.
- **[Module 03 — Tensor Math, Shapes, and Einstein Notation](<../originals/inference-engineering-curriculum/modules/03-tensor-math-shapes-and-einsum.md#local-source-walk>)** → [llama.cpp/ggml/src/ggml.c:L3393-L3419](../../OSS/llama.cpp/ggml/src/ggml.c#L3393-L3419) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml.c#L3393-L3419).
  GGML operations carry explicit tensor shapes, strides, and backend semantics. Use matrix multiplication to check the module’s shape equations against the graph API.
- **[Week 02: Control flow, numeric types and reproducible experiments](<../originals/edge-inference-roadmap/weeks/week-02.md#local-source-walk>)** → [llama.cpp/ggml/include/ggml.h:L214-L240](../../OSS/llama.cpp/ggml/include/ggml.h#L214-L240) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml.h#L214-L240).
  The GGML type definitions connect integer widths and element sizes to tensor storage. Check byte calculations against the exact type-size helpers used by the runtime.
- **[Module 12 — torch.nn.functional and Dispatch Semantics](<../originals/pytorch-systems-and-deployment-curriculum/modules/12-torch-nn-functional-and-dispatch-semantics.md#local-source-walk>)** → [pytorch/aten/src/ATen/core/dispatch/Dispatcher.h:L573-L599](../../OSS/pytorch/aten/src/ATen/core/dispatch/Dispatcher.h#L573-L599) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/core/dispatch/Dispatcher.h#L573-L599).
  The dispatcher is the central operator registry and dispatch front door. Follow an operator schema from registration to the selected backend implementation.
- **[Module 03 — Python Performance and Data Model](<../originals/pytorch-systems-and-deployment-curriculum/modules/03-python-performance-and-data-model.md#local-source-walk>)** → [pytorch/torch/_tensor.py:L98-L124](../../OSS/pytorch/torch/_tensor.py#L98-L124) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_tensor.py#L98-L124).
  The Python tensor wrapper defines Python data-model and dispatch behavior around the native Tensor implementation; connect a Python operation to the ATen call it ultimately reaches.
- **[Module 05 — Testing, Debugging, and Benchmark Discipline](<../originals/pytorch-systems-and-deployment-curriculum/modules/05-testing-debugging-and-benchmark-discipline.md#local-source-walk>)** → [pytorch/torch/testing/_comparison.py:L1411-L1437](../../OSS/pytorch/torch/testing/_comparison.py#L1411-L1437) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_comparison.py#L1411-L1437).
  `assert_close` encodes dtype, device, tolerance, and mismatch-reporting rules; compare those rules with the module’s correctness contract before trusting a benchmark.
- **[Module 04 — Tensor Math and Numerical Contracts](<../originals/pytorch-systems-and-deployment-curriculum/modules/04-tensor-math-and-numerical-contracts.md#local-source-walk>)** → [pytorch/aten/src/ATen/native/LinearAlgebra.cpp:L1618-L1644](../../OSS/pytorch/aten/src/ATen/native/LinearAlgebra.cpp#L1618-L1644) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/LinearAlgebra.cpp#L1618-L1644).
  This is a native linear-algebra implementation path. Trace shape checks and dispatch decisions before the backend kernel so the tensor equations in the module acquire concrete preconditions.
- **[Module 05 — Performance Modeling and Roofline](<../originals/inference-engineering-curriculum/modules/05-performance-modeling-and-roofline.md#local-source-walk>)** → [vllm/vllm/benchmarks/throughput.py:L1021-L1047](../../OSS/vllm/vllm/benchmarks/throughput.py#L1021-L1047) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/benchmarks/throughput.py#L1021-L1047).
  The benchmark harness separates workload construction, warm-up, timing, and reporting. Trace which request count and timing interval contribute to the reported throughput.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [llama.cpp](../oss-repo-guides/llama.cpp/README.md)
- [GGML Core Graph And Tensor](../oss-repo-guides/llama.cpp/components/ggml-core-graph-and-tensor.md) — explains the 1 source file linked from this page as part of its full component ledger of 8 tracked files.
- [GGML Public Headers](../oss-repo-guides/llama.cpp/components/ggml-public-headers.md) — explains the 1 source file linked from this page as part of its full component ledger of 22 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 005: aten/src/ATen / core, cpu](../oss-repo-guides/pytorch/components/005-aten-src-aten-core-cpu.md) — explains the 1 source file linked from this page as part of its full component ledger of 221 tracked files.
- [Component 010: aten/src/ATen/native / direct files, ao_sparse](../oss-repo-guides/pytorch/components/010-aten-src-aten-native-direct-files-ao-sparse.md) — explains the 2 source files linked from this page as part of its full component ledger of 254 tracked files.
- [Component 083: torch / direct files, _C, _C_flatbuffer, _awaits, more](../oss-repo-guides/pytorch/components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md) — explains the 2 source files linked from this page as part of its full component ledger of 226 tracked files.
- [Component 087: torch / testing, utils](../oss-repo-guides/pytorch/components/087-torch-testing-utils.md) — explains the 1 source file linked from this page as part of its full component ledger of 295 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / Benchmarks](../oss-repo-guides/vllm/components/vllm-benchmarks.md) — explains the 1 source file linked from this page as part of its full component ledger of 35 tracked files.
