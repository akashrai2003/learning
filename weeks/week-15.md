# Week 15: FX graphs and torch.compile

Days 099–105 · 17 hours total · 12 technical + 4 career + 1 review hour.

**Weekly output:** Eager/compiled comparison with an annotated graph.

**Prerequisite:** Pass the relevant gates from [week 14](week-14.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-099"></a>

## Day 099 — FX graph

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P29 — Module 29 — FX Graphs and Program Transforms](../originals/pytorch-systems-and-deployment-curriculum/modules/29-fx-graphs-and-program-transforms.md). Focus on fx graph, using the task below to select the relevant subsection.

**External entry:** [FX documentation](https://docs.pytorch.org/docs/stable/fx.html). See [resource verification notes](../RESOURCES.md).

**Do:** Trace a small module and annotate nodes, shapes and mutable state.

**Done when:** The traced module matches eager output on fixed inputs.

**Career block:** Repair the weakest coding pattern observed so far. Use the [career reference](../originals/ai-career-acceleration/weeks/week-15.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-099.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-100"></a>

## Day 100 — First compilation

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P30 — Module 30 — `torch.compile` and TorchDynamo](../originals/pytorch-systems-and-deployment-curriculum/modules/30-torch-compile-and-torchdynamo.md); [I42 — Module 42 — Compiler Stack: Dynamo, Inductor, and Triton](../originals/inference-engineering-curriculum/modules/42-compiler-stack-dynamo-inductor-and-triton.md). Focus on first compilation, using the task below to select the relevant subsection.

**External entry:** [torch.compile](https://docs.pytorch.org/docs/stable/generated/torch.compile.html). See [resource verification notes](../RESOURCES.md).

**Do:** Compile a small decoder block or linear/norm chain with a pinned PyTorch version.

**Done when:** Record cold compile time separately from warmed execution.

**Career block:** Prepare a high-fit application with the canonical case study. Use the [career reference](../originals/ai-career-acceleration/weeks/week-15.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-100.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-101"></a>

## Day 101 — One graph rewrite

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P29 — Module 29 — FX Graphs and Program Transforms](../originals/pytorch-systems-and-deployment-curriculum/modules/29-fx-graphs-and-program-transforms.md). Focus on one graph rewrite, using the task below to select the relevant subsection.

**External entry:** [FX documentation](https://docs.pytorch.org/docs/stable/fx.html). See [resource verification notes](../RESOURCES.md).

**Do:** Apply a small semantics-preserving rewrite to a toy graph, using a clear reference.

**Done when:** Test positive and negative inputs plus more than one shape.

**Career block:** Draft a short case-study summary tied to actual results. Use the [career reference](../originals/ai-career-acceleration/weeks/week-15.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-101.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-102"></a>

## Day 102 — Compiler measurements

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P30 — Module 30 — `torch.compile` and TorchDynamo](../originals/pytorch-systems-and-deployment-curriculum/modules/30-torch-compile-and-torchdynamo.md); [P18 — Module 18 — PyTorch Profiler, Memory, and Diagnostics](../originals/pytorch-systems-and-deployment-curriculum/modules/18-pytorch-profiler-memory-and-diagnostics.md). Focus on compiler measurements, using the task below to select the relevant subsection.

**External entry:** [torch.compile](https://docs.pytorch.org/docs/stable/generated/torch.compile.html). See [resource verification notes](../RESOURCES.md).

**Do:** Profile eager and compiled paths under the same shape distribution.

**Done when:** Include warm-up, synchronization and memory allocation boundaries.

**Career block:** Rehearse a negotiation conversation using hypothetical terms clearly labeled. Use the [career reference](../originals/ai-career-acceleration/weeks/week-15.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-102.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-103"></a>

## Day 103 — Generated code

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P33 — Module 33 — TorchInductor: Fusion, Scheduling, and Code Generation](../originals/pytorch-systems-and-deployment-curriculum/modules/33-torchinductor-fusion-scheduling-and-codegen.md). Focus on generated code, using the task below to select the relevant subsection.

**External entry:** [TorchInductor docs](https://docs.pytorch.org/docs/stable/torch.compiler.html). See [resource verification notes](../RESOURCES.md).

**Do:** Locate one generated kernel and trace it back to the graph operation.

**Done when:** Identify one fusion and one boundary without claiming full compiler mastery.

**Career block:** Run a focused interview rehearsal with follow-up questions. Use the [career reference](../originals/ai-career-acceleration/weeks/week-15.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-103.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-104"></a>

## Day 104 — Compile report

**Time:** 120 min technical + 90 min career + 60 min weekly review = 270 min.

**Read:** [P30 — Module 30 — `torch.compile` and TorchDynamo](../originals/pytorch-systems-and-deployment-curriculum/modules/30-torch-compile-and-torchdynamo.md); [I44 — Module 44 — Profiling, Benchmarking, and Correctness](../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md). Focus on compile report, using the task below to select the relevant subsection.

**External entry:** [torch.compile](https://docs.pytorch.org/docs/stable/generated/torch.compile.html). See [resource verification notes](../RESOURCES.md).

**Do:** Write the smallest reproducible eager-versus-compiled experiment with a fallback command.

**Done when:** A clean run reproduces correctness and separates compile overhead from throughput.

**Career block:** Audit resume evidence, demo reliability and active opportunities before final-round work. Use the [career reference](../originals/ai-career-acceleration/weeks/week-15.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-104.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Explain capture boundaries and separate compile time from steady state. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-105"></a>

## Day 105 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Explain capture boundaries and separate compile time from steady state.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 29 — FX Graphs and Program Transforms](<../originals/pytorch-systems-and-deployment-curriculum/modules/29-fx-graphs-and-program-transforms.md#local-source-walk>)** → [pytorch/torch/fx/graph.py:L1401-L1427](../../OSS/pytorch/torch/fx/graph.py#L1401-L1427) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/fx/graph.py#L1401-L1427).
  An FX `Graph` stores operations as nodes with arguments and users. Follow node creation, replacement, and linting to understand how a program transform preserves use-def consistency.
- **[Module 30 — `torch.compile` and TorchDynamo](<../originals/pytorch-systems-and-deployment-curriculum/modules/30-torch-compile-and-torchdynamo.md#local-source-walk>)** → [pytorch/torch/_dynamo/convert_frame.py:L2577-L2603](../../OSS/pytorch/torch/_dynamo/convert_frame.py#L2577-L2603) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_dynamo/convert_frame.py#L2577-L2603).
  Dynamo converts a Python frame into a guarded graph and may resume eager execution around unsupported code; trace the frame entry, graph break, and cache path.
- **[Module 42 — Compiler Stack: Dynamo, Inductor, and Triton](<../originals/inference-engineering-curriculum/modules/42-compiler-stack-dynamo-inductor-and-triton.md#local-source-walk>)** → [pytorch/torch/_dynamo/convert_frame.py:L830-L856](../../OSS/pytorch/torch/_dynamo/convert_frame.py#L830-L856) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_dynamo/convert_frame.py#L830-L856).
  Dynamo frame conversion explains graph capture and guard creation beneath runtime compilation. Relate graph breaks and cache reuse to the serving engine’s warm-up behavior.
- **[Module 18 — PyTorch Profiler, Memory, and Diagnostics](<../originals/pytorch-systems-and-deployment-curriculum/modules/18-pytorch-profiler-memory-and-diagnostics.md#local-source-walk>)** → [pytorch/torch/profiler/profiler.py:L1150-L1176](../../OSS/pytorch/torch/profiler/profiler.py#L1150-L1176) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/profiler/profiler.py#L1150-L1176).
  The profiler context manages collection, scheduling, and trace export. Follow `step()` and the schedule state machine so measurements include the intended iterations.
- **[Module 33 — TorchInductor: Fusion, Scheduling, and Code Generation](<../originals/pytorch-systems-and-deployment-curriculum/modules/33-torchinductor-fusion-scheduling-and-codegen.md#local-source-walk>)** → [pytorch/torch/_inductor/compile_fx.py:L3177-L3203](../../OSS/pytorch/torch/_inductor/compile_fx.py#L3177-L3203) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_inductor/compile_fx.py#L3177-L3203).
  This is a major FX-to-Inductor compilation entry point. Trace graph lowering, scheduling, code generation, and the executable returned to the caller.
- **[Module 44 — Profiling, Benchmarking, and Correctness](<../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md#local-source-walk>)** → [vllm/vllm/benchmarks/latency.py:L76-L102](../../OSS/vllm/vllm/benchmarks/latency.py#L76-L102) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/benchmarks/latency.py#L76-L102).
  The latency harness defines request timing and aggregation. Check warm-up, first-token versus completion timing, and whether synchronization brackets actual device work.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 083: torch / direct files, _C, _C_flatbuffer, _awaits, more](../oss-repo-guides/pytorch/components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 226 tracked files.
- [Component 084: torch / distributions, export, fft, foreach, more](../oss-repo-guides/pytorch/components/084-torch-distributions-export-fft-foreach-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 296 tracked files.
- [Component 086: torch / onnx, optim, package, profiler, more](../oss-repo-guides/pytorch/components/086-torch-onnx-optim-package-profiler-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 200 tracked files.
- [Component 089: torch/_inductor / direct files, analysis, autoheuristic, codegen, more](../oss-repo-guides/pytorch/components/089-torch-inductor-direct-files-analysis-autoheuristic-codegen-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 299 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / Benchmarks](../oss-repo-guides/vllm/components/vllm-benchmarks.md) — explains the 1 source file linked from this page as part of its full component ledger of 35 tracked files.
