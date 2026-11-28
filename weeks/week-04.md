# Week 04: Autograd, RAII and the first case study

Days 022–028 · 17 hours total · 12 technical + 4 career + 1 review hour.

**Weekly output:** Gradient checks, an owning native buffer and baseline report v1.

**Prerequisite:** Pass the relevant gates from [week 03](week-03.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-022"></a>

## Day 022 — Autograd mechanics

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P10 — Module 10 — Autograd Engine and Gradient Modes](../originals/pytorch-systems-and-deployment-curriculum/modules/10-autograd-engine-and-gradient-modes.md). Focus on autograd mechanics, using the task below to select the relevant subsection.

**External entry:** [Autograd mechanics](https://docs.pytorch.org/docs/stable/notes/autograd.html). See [resource verification notes](../RESOURCES.md).

**Do:** Build a tiny differentiable scalar expression and inspect its graph; compare automatic gradients with finite differences.

**Done when:** Check gradients away from nondifferentiable points with a stated tolerance.

**Career block:** Solve a binary-search boundary problem and explain the invariant. Use the [career reference](../originals/ai-career-acceleration/weeks/week-04.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-022.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-023"></a>

## Day 023 — Module state

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P11 — Module 11 — Modules, Parameters, Buffers, Hooks, and State](../originals/pytorch-systems-and-deployment-curriculum/modules/11-modules-parameters-buffers-hooks-and-state.md); [P12 — Module 12 — torch.nn.functional and Dispatch Semantics](../originals/pytorch-systems-and-deployment-curriculum/modules/12-torch-nn-functional-and-dispatch-semantics.md). Focus on module state, using the task below to select the relevant subsection.

**External entry:** [torch.nn.Module](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html). See [resource verification notes](../RESOURCES.md).

**Do:** Create a tiny nn.Module with a parameter and a buffer; compare train/eval and gradient modes.

**Done when:** Show that eval mode and disabling gradients solve different problems.

**Career block:** Prepare one application using the first case study. Use the [career reference](../originals/ai-career-acceleration/weeks/week-04.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-023.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-024"></a>

## Day 024 — RAII and moves

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [E04 — Week 04: Classes, RAII, moves and a minimal tensor](../originals/edge-inference-roadmap/weeks/week-04.md). Focus on raii and moves, using the task below to select the relevant subsection.

**External entry:** [C++ language curriculum](https://www.learncpp.com/). See [resource verification notes](../RESOURCES.md).

**Do:** Wrap a vector-backed tensor buffer in a class; define clear copy and move behavior without raw owning pointers.

**Done when:** Copy, move and destruction preserve values and leave no double ownership.

**Career block:** Draft the first benchmark report's public summary. Use the [career reference](../originals/ai-career-acceleration/weeks/week-04.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-024.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-025"></a>

## Day 025 — Mutation and aliases

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P10 — Module 10 — Autograd Engine and Gradient Modes](../originals/pytorch-systems-and-deployment-curriculum/modules/10-autograd-engine-and-gradient-modes.md); [P07 — Module 07 — Tensor Storage, Views, Strides, and Layouts](../originals/pytorch-systems-and-deployment-curriculum/modules/07-tensor-storage-views-strides-and-layouts.md). Focus on mutation and aliases, using the task below to select the relevant subsection.

**External entry:** [Autograd mechanics](https://docs.pytorch.org/docs/stable/notes/autograd.html). See [resource verification notes](../RESOURCES.md).

**Do:** Trigger an isolated in-place autograd failure; repair it by making the intended state transition explicit.

**Done when:** The repair preserves both forward values and the expected gradient.

**Career block:** Check the chosen contribution reproduction against current upstream. Use the [career reference](../originals/ai-career-acceleration/weeks/week-04.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-025.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-026"></a>

## Day 026 — First portfolio case study

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [I44 — Module 44 — Profiling, Benchmarking, and Correctness](../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md); [P18 — Module 18 — PyTorch Profiler, Memory, and Diagnostics](../originals/pytorch-systems-and-deployment-curriculum/modules/18-pytorch-profiler-memory-and-diagnostics.md). Focus on first portfolio case study, using the task below to select the relevant subsection.

**External entry:** [Nsight Systems User Guide](https://docs.nvidia.com/nsight-systems/UserGuide/). See [resource verification notes](../RESOURCES.md).

**Do:** Turn the week-three sweep into a concise context/concurrency report with raw data and failure counts.

**Done when:** Someone can verify every plotted number from the recorded runs.

**Career block:** Rehearse inference-service system design under a memory limit. Use the [career reference](../originals/ai-career-acceleration/weeks/week-04.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-026.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-027"></a>

## Day 027 — Foundation gate

**Time:** 120 min technical + 90 min career + 60 min weekly review = 270 min.

**Read:** [E04 — Week 04: Classes, RAII, moves and a minimal tensor](../originals/edge-inference-roadmap/weeks/week-04.md); [P10 — Module 10 — Autograd Engine and Gradient Modes](../originals/pytorch-systems-and-deployment-curriculum/modules/10-autograd-engine-and-gradient-modes.md). Focus on foundation gate, using the task below to select the relevant subsection.

**External entry:** [C++ language curriculum](https://www.learncpp.com/). See [resource verification notes](../RESOURCES.md).

**Do:** Rebuild one ownership example and one gradient example from an empty file; fix the weakest report section.

**Done when:** Pass the week gate before adding checkpoint or native integration work.

**Career block:** Audit the first month's interview/application evidence and change one weak part of the funnel. Use the [career reference](../originals/ai-career-acceleration/weeks/week-04.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-027.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Explain backward state and resource cleanup; reproduce the first report. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-028"></a>

## Day 028 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Explain backward state and resource cleanup; reproduce the first report.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 10 — Autograd Engine and Gradient Modes](<../originals/pytorch-systems-and-deployment-curriculum/modules/10-autograd-engine-and-gradient-modes.md#local-source-walk>)** → [pytorch/torch/csrc/autograd/engine.cpp:L1468-L1494](../../OSS/pytorch/torch/csrc/autograd/engine.cpp#L1468-L1494) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/autograd/engine.cpp#L1468-L1494).
  The autograd engine schedules dependency-ready backward nodes and accumulates gradients. Trace the graph task and ready queues against the backward pass described in the module.
- **[Module 11 — Modules, Parameters, Buffers, Hooks, and State](<../originals/pytorch-systems-and-deployment-curriculum/modules/11-modules-parameters-buffers-hooks-and-state.md#local-source-walk>)** → [pytorch/torch/nn/modules/module.py:L1788-L1814](../../OSS/pytorch/torch/nn/modules/module.py#L1788-L1814) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/modules/module.py#L1788-L1814).
  `Module._call_impl` wraps `forward` with hooks and framework state handling; follow this before assuming a module call is just a direct Python method call.
- **[Module 12 — torch.nn.functional and Dispatch Semantics](<../originals/pytorch-systems-and-deployment-curriculum/modules/12-torch-nn-functional-and-dispatch-semantics.md#local-source-walk>)** → [pytorch/aten/src/ATen/core/dispatch/Dispatcher.h:L573-L599](../../OSS/pytorch/aten/src/ATen/core/dispatch/Dispatcher.h#L573-L599) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/core/dispatch/Dispatcher.h#L573-L599).
  The dispatcher is the central operator registry and dispatch front door. Follow an operator schema from registration to the selected backend implementation.
- **[Week 04: Classes, RAII, moves and a minimal tensor](<../originals/edge-inference-roadmap/weeks/week-04.md#local-source-walk>)** → [llama.cpp/src/llama-context.h:L41-L67](../../OSS/llama.cpp/src/llama-context.h#L41-L67) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-context.h#L41-L67).
  The context object groups model execution state and resource ownership. Trace constructor/destructor and move/copy restrictions to connect RAII to the inference lifecycle.
- **[Module 07 — Tensor Storage, Views, Strides, and Layouts](<../originals/pytorch-systems-and-deployment-curriculum/modules/07-tensor-storage-views-strides-and-layouts.md#local-source-walk>)** → [pytorch/torch/storage.py:L467-L493](../../OSS/pytorch/torch/storage.py#L467-L493) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/storage.py#L467-L493).
  Storage owns the raw allocation beneath tensor views. Trace storage identity, byte size, and lifetime separately from a tensor’s shape and stride metadata.
- **[Module 44 — Profiling, Benchmarking, and Correctness](<../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md#local-source-walk>)** → [vllm/vllm/benchmarks/latency.py:L76-L102](../../OSS/vllm/vllm/benchmarks/latency.py#L76-L102) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/benchmarks/latency.py#L76-L102).
  The latency harness defines request timing and aggregation. Check warm-up, first-token versus completion timing, and whether synchronization brackets actual device work.
- **[Module 18 — PyTorch Profiler, Memory, and Diagnostics](<../originals/pytorch-systems-and-deployment-curriculum/modules/18-pytorch-profiler-memory-and-diagnostics.md#local-source-walk>)** → [pytorch/torch/profiler/profiler.py:L1150-L1176](../../OSS/pytorch/torch/profiler/profiler.py#L1150-L1176) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/profiler/profiler.py#L1150-L1176).
  The profiler context manages collection, scheduling, and trace export. Follow `step()` and the schedule state machine so measurements include the intended iterations.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [llama.cpp](../oss-repo-guides/llama.cpp/README.md)
- [Src Context Decode And Memory](../oss-repo-guides/llama.cpp/components/src-context-decode-and-memory.md) — explains the 1 source file linked from this page as part of its full component ledger of 28 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 005: aten/src/ATen / core, cpu](../oss-repo-guides/pytorch/components/005-aten-src-aten-core-cpu.md) — explains the 1 source file linked from this page as part of its full component ledger of 221 tracked files.
- [Component 083: torch / direct files, _C, _C_flatbuffer, _awaits, more](../oss-repo-guides/pytorch/components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 226 tracked files.
- [Component 085: torch / masked, monitor, mps, mtia, more](../oss-repo-guides/pytorch/components/085-torch-masked-monitor-mps-mtia-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 281 tracked files.
- [Component 086: torch / onnx, optim, package, profiler, more](../oss-repo-guides/pytorch/components/086-torch-onnx-optim-package-profiler-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 200 tracked files.
- [Component 091: torch/csrc / autograd, cpu, cuda, dynamo, more](../oss-repo-guides/pytorch/components/091-torch-csrc-autograd-cpu-cuda-dynamo-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 281 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / Benchmarks](../oss-repo-guides/vllm/components/vllm-benchmarks.md) — explains the 1 source file linked from this page as part of its full component ledger of 35 tracked files.
