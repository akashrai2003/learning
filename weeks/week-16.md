# Week 16: Guards, functionalization and compiler debugging

Days 106–112 · 17 hours total · 12 technical + 4 career + 1 review hour.

**Weekly output:** Dynamic-shape matrix and minimized graph-break case.

**Prerequisite:** Pass the relevant gates from [week 15](week-15.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-106"></a>

## Day 106 — Guards

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P31 — Module 31 — Guards, Recompilation, and Dynamic Shapes](../originals/pytorch-systems-and-deployment-curriculum/modules/31-guards-recompilation-and-dynamic-shapes.md). Focus on guards, using the task below to select the relevant subsection.

**External entry:** [Dynamic shapes manual](https://docs.pytorch.org/docs/stable/torch.compiler_dynamic_shapes.html). See [resource verification notes](../RESOURCES.md).

**Do:** Vary shape, dtype and one Python value separately; inspect recompilation behavior.

**Done when:** Map each observed recompile to an input change or document the unknown.

**Career block:** Audit actual pipeline outcomes and select the highest-impact next action. Use the [career reference](../originals/ai-career-acceleration/weeks/week-16.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-106.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-107"></a>

## Day 107 — Dynamic shapes

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P31 — Module 31 — Guards, Recompilation, and Dynamic Shapes](../originals/pytorch-systems-and-deployment-curriculum/modules/31-guards-recompilation-and-dynamic-shapes.md); [P51 — Module 51 — `torch.export` and Program Capture](../originals/pytorch-systems-and-deployment-curriculum/modules/51-torch-export-and-program-capture.md). Focus on dynamic shapes, using the task below to select the relevant subsection.

**External entry:** [Dynamic shapes manual](https://docs.pytorch.org/docs/stable/torch.compiler_dynamic_shapes.html). See [resource verification notes](../RESOURCES.md).

**Do:** Declare a small supported shape contract and compare fixed versus varying lengths.

**Done when:** Test an allowed boundary and an explicitly rejected input.

**Career block:** Reconstruct a technical interview answer without notes. Use the [career reference](../originals/ai-career-acceleration/weeks/week-16.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-107.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-108"></a>

## Day 108 — Mutation and functionalization

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P32 — Module 32 — AOTAutograd, Functionalization, and Autograd Graphs](../originals/pytorch-systems-and-deployment-curriculum/modules/32-aotautograd-functionalization-and-autograd-graphs.md); [P07 — Module 07 — Tensor Storage, Views, Strides, and Layouts](../originals/pytorch-systems-and-deployment-curriculum/modules/07-tensor-storage-views-strides-and-layouts.md). Focus on mutation and functionalization, using the task below to select the relevant subsection.

**External entry:** [AOTAutograd source](https://github.com/pytorch/pytorch/tree/main/torch/_functorch). See [resource verification notes](../RESOURCES.md).

**Do:** Compare an in-place toy computation with a functional equivalent.

**Done when:** Values and intended alias behavior remain explicit across capture.

**Career block:** Update capability statements to match demonstrated work. Use the [career reference](../originals/ai-career-acceleration/weeks/week-16.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-108.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-109"></a>

## Day 109 — Backward capture

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P32 — Module 32 — AOTAutograd, Functionalization, and Autograd Graphs](../originals/pytorch-systems-and-deployment-curriculum/modules/32-aotautograd-functionalization-and-autograd-graphs.md); [P10 — Module 10 — Autograd Engine and Gradient Modes](../originals/pytorch-systems-and-deployment-curriculum/modules/10-autograd-engine-and-gradient-modes.md). Focus on backward capture, using the task below to select the relevant subsection.

**External entry:** [AOTAutograd source](https://github.com/pytorch/pytorch/tree/main/torch/_functorch). See [resource verification notes](../RESOURCES.md).

**Do:** Inspect a tiny training graph through AOTAutograd; relate saved state to the autograd baseline.

**Done when:** Explain the forward/backward boundary using the actual example.

**Career block:** Compare any real offers using the existing offer guide; otherwise improve targeting. Use the [career reference](../originals/ai-career-acceleration/weeks/week-16.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-109.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-110"></a>

## Day 110 — Minimization

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P42 — Module 42 — Compiler Debugging, Minimization, and Regression Engineering](../originals/pytorch-systems-and-deployment-curriculum/modules/42-compiler-debugging-minimization-and-regression.md). Focus on minimization, using the task below to select the relevant subsection.

**External entry:** [torch.compile troubleshooting](https://docs.pytorch.org/docs/stable/torch.compiler_troubleshooting.html). See [resource verification notes](../RESOURCES.md).

**Do:** Reduce one graph break or observed compiler error to a short script.

**Done when:** The minimal script reproduces the behavior in a fresh process.

**Career block:** Write a four-week career extension with specific actions. Use the [career reference](../originals/ai-career-acceleration/weeks/week-16.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-110.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-111"></a>

## Day 111 — Compiler gate

**Time:** 120 min technical + 90 min career + 60 min weekly review = 270 min.

**Read:** [P31 — Module 31 — Guards, Recompilation, and Dynamic Shapes](../originals/pytorch-systems-and-deployment-curriculum/modules/31-guards-recompilation-and-dynamic-shapes.md); [P42 — Module 42 — Compiler Debugging, Minimization, and Regression Engineering](../originals/pytorch-systems-and-deployment-curriculum/modules/42-compiler-debugging-minimization-and-regression.md). Focus on compiler gate, using the task below to select the relevant subsection.

**External entry:** [Dynamic shapes manual](https://docs.pytorch.org/docs/stable/torch.compiler_dynamic_shapes.html). See [resource verification notes](../RESOURCES.md).

**Do:** Package the guard matrix, graph-break explanation and fallback into the report.

**Done when:** Explain whether compilation helps the real shape distribution rather than one convenient input.

**Career block:** Review the 16-week career phase; if interviews are active, choose the career-priority pacing option. Use the [career reference](../originals/ai-career-acceleration/weeks/week-16.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-111.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Explain one guard and minimize a compiler failure. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-112"></a>

## Day 112 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Explain one guard and minimize a compiler failure.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 31 — Guards, Recompilation, and Dynamic Shapes](<../originals/pytorch-systems-and-deployment-curriculum/modules/31-guards-recompilation-and-dynamic-shapes.md#local-source-walk>)** → [pytorch/torch/_dynamo/guards.py:L6084-L6110](../../OSS/pytorch/torch/_dynamo/guards.py#L6084-L6110) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_dynamo/guards.py#L6084-L6110).
  Guard construction records assumptions that make a compiled graph reusable. Map each guard to a changing input or global state and note what triggers recompilation.
- **[Module 51 — `torch.export` and Program Capture](<../originals/pytorch-systems-and-deployment-curriculum/modules/51-torch-export-and-program-capture.md#local-source-walk>)** → [pytorch/torch/export/__init__.py:L55-L81](../../OSS/pytorch/torch/export/__init__.py#L55-L81) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/export/__init__.py#L55-L81).
  `torch.export.export` captures a graph under explicit shape and control-flow constraints. Compare guards and graph signatures with the program-capture contract in the module.
- **[Module 32 — AOTAutograd, Functionalization, and Autograd Graphs](<../originals/pytorch-systems-and-deployment-curriculum/modules/32-aotautograd-functionalization-and-autograd-graphs.md#local-source-walk>)** → [pytorch/torch/_functorch/aot_autograd.py:L1141-L1167](../../OSS/pytorch/torch/_functorch/aot_autograd.py#L1141-L1167) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_functorch/aot_autograd.py#L1141-L1167).
  AOTAutograd captures and partitions forward/backward graphs before a compiler sees them. Follow functionalization and graph signatures to understand what the backend receives.
- **[Module 07 — Tensor Storage, Views, Strides, and Layouts](<../originals/pytorch-systems-and-deployment-curriculum/modules/07-tensor-storage-views-strides-and-layouts.md#local-source-walk>)** → [pytorch/torch/storage.py:L467-L493](../../OSS/pytorch/torch/storage.py#L467-L493) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/storage.py#L467-L493).
  Storage owns the raw allocation beneath tensor views. Trace storage identity, byte size, and lifetime separately from a tensor’s shape and stride metadata.
- **[Module 10 — Autograd Engine and Gradient Modes](<../originals/pytorch-systems-and-deployment-curriculum/modules/10-autograd-engine-and-gradient-modes.md#local-source-walk>)** → [pytorch/torch/csrc/autograd/engine.cpp:L1468-L1494](../../OSS/pytorch/torch/csrc/autograd/engine.cpp#L1468-L1494) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/autograd/engine.cpp#L1468-L1494).
  The autograd engine schedules dependency-ready backward nodes and accumulates gradients. Trace the graph task and ready queues against the backward pass described in the module.
- **[Module 42 — Compiler Debugging, Minimization, and Regression Engineering](<../originals/pytorch-systems-and-deployment-curriculum/modules/42-compiler-debugging-minimization-and-regression.md#local-source-walk>)** → [pytorch/torch/_dynamo/utils.py:L758-L784](../../OSS/pytorch/torch/_dynamo/utils.py#L758-L784) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_dynamo/utils.py#L758-L784).
  Compiler timing and diagnostics are instrumented around Dynamo work. Read this helper with the compiler logs in the module and distinguish frontend time from backend compile and execution time.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 080: torch / _export, _functorch, _higher_order_ops, _lazy, more](../oss-repo-guides/pytorch/components/080-torch-export-functorch-higher-order-ops-lazy-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 290 tracked files.
- [Component 083: torch / direct files, _C, _C_flatbuffer, _awaits, more](../oss-repo-guides/pytorch/components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md) — explains the 3 source files linked from this page as part of its full component ledger of 226 tracked files.
- [Component 084: torch / distributions, export, fft, foreach, more](../oss-repo-guides/pytorch/components/084-torch-distributions-export-fft-foreach-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 296 tracked files.
- [Component 091: torch/csrc / autograd, cpu, cuda, dynamo, more](../oss-repo-guides/pytorch/components/091-torch-csrc-autograd-cpu-cuda-dynamo-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 281 tracked files.
