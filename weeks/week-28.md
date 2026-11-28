# Week 28: torch.export, ONNX and artifact contracts

Days 190–196 · 17 hours total · 14 technical + 2 career + 1 review hour.

**Weekly output:** Exported small model and runtime parity report.

**Prerequisite:** Pass the relevant gates from [week 27](week-27.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-190"></a>

## Day 190 — Export contract

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P51 — Module 51 — `torch.export` and Program Capture](../originals/pytorch-systems-and-deployment-curriculum/modules/51-torch-export-and-program-capture.md). Focus on export contract, using the task below to select the relevant subsection.

**External entry:** [torch.export](https://docs.pytorch.org/docs/stable/export.html). See [resource verification notes](../RESOURCES.md).

**Do:** Export a supported small module with explicit input dimensions and state.

**Done when:** Exercise the lower/upper allowed bounds and reject an out-of-contract input.

**Career block:** Recall one coding or debugging pattern relevant to export contracts; write a tiny example. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-190.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-191"></a>

## Day 191 — Export debugging

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P51 — Module 51 — `torch.export` and Program Capture](../originals/pytorch-systems-and-deployment-curriculum/modules/51-torch-export-and-program-capture.md); [P35 — Module 35 — `torch.library` and Python Custom Operators](../originals/pytorch-systems-and-deployment-curriculum/modules/35-torch-library-and-python-custom-ops.md). Focus on export debugging, using the task below to select the relevant subsection.

**External entry:** [torch.export](https://docs.pytorch.org/docs/stable/export.html). See [resource verification notes](../RESOURCES.md).

**Do:** Inspect exported operators and isolate one unsupported behavior in a small example.

**Done when:** Document the precise constraint or legal rewrite.

**Career block:** Take one next step on an active opportunity; if no search is active, save one role requirement related to export contracts. Use the [career reference](../originals/ai-career-acceleration/guides/job-search.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-191.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-192"></a>

## Day 192 — ONNX artifact

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P52 — Module 52 — ONNX Export and ONNX IR](../originals/pytorch-systems-and-deployment-curriculum/modules/52-onnx-export-and-onnx-ir.md). Focus on onnx artifact, using the task below to select the relevant subsection.

**External entry:** [PyTorch ONNX exporter](https://docs.pytorch.org/docs/stable/onnx.html). See [resource verification notes](../RESOURCES.md).

**Do:** Export the same supported module to ONNX and inspect inputs, outputs and opset metadata.

**Done when:** The artifact describes the intended dtype and dynamic dimensions.

**Career block:** Add one verified export contracts observation to an existing case study or resume evidence note. Use the [career reference](../originals/ai-career-acceleration/guides/profile-and-resume.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-192.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-193"></a>

## Day 193 — ONNX Runtime parity

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P53 — Module 53 — ONNX Runtime and Execution Providers](../originals/pytorch-systems-and-deployment-curriculum/modules/53-onnx-runtime-and-execution-providers.md). Focus on onnx runtime parity, using the task below to select the relevant subsection.

**External entry:** [ONNX Runtime docs](https://onnxruntime.ai/docs/). See [resource verification notes](../RESOURCES.md).

**Do:** Run the model in an available ONNX Runtime execution provider.

**Done when:** Compare outputs with eager PyTorch across the declared input contract.

**Career block:** Maintain the single upstream work item or review a relevant test; avoid opening extra scope. Use the [career reference](../originals/ai-career-acceleration/guides/open-source-workflow.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-193.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-194"></a>

## Day 194 — Packaging survey

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P56 — Module 56 — AOTInductor Packaging and Native Deployment](../originals/pytorch-systems-and-deployment-curriculum/modules/56-aotinductor-packaging-and-native-deployment.md). Focus on packaging survey, using the task below to select the relevant subsection.

**External entry:** [AOTInductor documentation](https://docs.pytorch.org/docs/stable/torch.compiler_aot_inductor.html). See [resource verification notes](../RESOURCES.md).

**Do:** Inspect AOTInductor packaging and compare its deployment dependencies with ONNX Runtime.

**Done when:** Write an artifact decision table; build a second package only if the core export is complete.

**Career block:** Explain export contracts aloud in five minutes, then write the hardest follow-up question. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-194.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-195"></a>

## Day 195 — Deployment gate

**Time:** 165 min technical + 45 min career + 60 min weekly review = 270 min.

**Read:** [P51 — Module 51 — `torch.export` and Program Capture](../originals/pytorch-systems-and-deployment-curriculum/modules/51-torch-export-and-program-capture.md); [P53 — Module 53 — ONNX Runtime and Execution Providers](../originals/pytorch-systems-and-deployment-curriculum/modules/53-onnx-runtime-and-execution-providers.md). Focus on deployment gate, using the task below to select the relevant subsection.

**External entry:** [torch.export](https://docs.pytorch.org/docs/stable/export.html). See [resource verification notes](../RESOURCES.md).

**Do:** Recreate one exported artifact and its parity report from recorded commands.

**Done when:** Separate export time, runtime load time and steady execution.

**Career block:** Use this 45-minute block for a mock with debrief or the highest-value active application; use export contracts as evidence. Use the [career reference](../originals/ai-career-acceleration/guides/funnel-and-review.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-195.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Declare input constraints and verify outputs in a second runtime. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-196"></a>

## Day 196 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Declare input constraints and verify outputs in a second runtime.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 51 — `torch.export` and Program Capture](<../originals/pytorch-systems-and-deployment-curriculum/modules/51-torch-export-and-program-capture.md#local-source-walk>)** → [pytorch/torch/export/__init__.py:L55-L81](../../OSS/pytorch/torch/export/__init__.py#L55-L81) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/export/__init__.py#L55-L81).
  `torch.export.export` captures a graph under explicit shape and control-flow constraints. Compare guards and graph signatures with the program-capture contract in the module.
- **[Module 35 — `torch.library` and Python Custom Operators](<../originals/pytorch-systems-and-deployment-curriculum/modules/35-torch-library-and-python-custom-ops.md#local-source-walk>)** → [pytorch/torch/_library/custom_ops.py:L37-L63](../../OSS/pytorch/torch/_library/custom_ops.py#L37-L63) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_library/custom_ops.py#L37-L63).
  The Python custom-op decorator registers a callable with dispatcher-visible schema and fake/meta behavior. Follow registration, implementation, and fake-tensor handling as one contract.
- **[Module 52 — ONNX Export and ONNX IR](<../originals/pytorch-systems-and-deployment-curriculum/modules/52-onnx-export-and-onnx-ir.md#local-source-walk>)** → [pytorch/torch/onnx/_internal/exporter/_core.py:L1339-L1365](../../OSS/pytorch/torch/onnx/_internal/exporter/_core.py#L1339-L1365) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/onnx/_internal/exporter/_core.py#L1339-L1365).
  The ONNX exporter translates a captured/exported graph into ONNX IR. Trace decomposition and translation so an unsupported operator can be localized to the right stage.
- **[Module 53 — ONNX Runtime and Execution Providers](<../originals/pytorch-systems-and-deployment-curriculum/modules/53-onnx-runtime-and-execution-providers.md#local-source-walk>)** → [pytorch/torch/onnx/_internal/exporter/_onnx_program.py:L200-L226](../../OSS/pytorch/torch/onnx/_internal/exporter/_onnx_program.py#L200-L226) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/onnx/_internal/exporter/_onnx_program.py#L200-L226).
  `ONNXProgram` packages the exported graph and model metadata for validation and execution. Use this PyTorch-side boundary to separate exporter errors from runtime execution-provider errors.
- **[Module 56 — AOTInductor Packaging and Native Deployment](<../originals/pytorch-systems-and-deployment-curriculum/modules/56-aotinductor-packaging-and-native-deployment.md#local-source-walk>)** → [pytorch/torch/_inductor/package/package.py:L17-L43](../../OSS/pytorch/torch/_inductor/package/package.py#L17-L43) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_inductor/package/package.py#L17-L43).
  AOTInductor packaging serializes a compiled model and its runtime-facing metadata. Follow package creation and loading to understand what must ship with a native deployment.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 080: torch / _export, _functorch, _higher_order_ops, _lazy, more](../oss-repo-guides/pytorch/components/080-torch-export-functorch-higher-order-ops-lazy-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 290 tracked files.
- [Component 084: torch / distributions, export, fft, foreach, more](../oss-repo-guides/pytorch/components/084-torch-distributions-export-fft-foreach-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 296 tracked files.
- [Component 086: torch / onnx, optim, package, profiler, more](../oss-repo-guides/pytorch/components/086-torch-onnx-optim-package-profiler-more.md) — explains the 2 source files linked from this page as part of its full component ledger of 200 tracked files.
- [Component 090: torch/_inductor / heuristics, kernel, lookup_table, package, more](../oss-repo-guides/pytorch/components/090-torch-inductor-heuristics-kernel-lookup-table-package-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 157 tracked files.
