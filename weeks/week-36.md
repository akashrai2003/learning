# Week 36: Buffer 3 — deployment and contribution repairs

Days 246–252 · 17 hours total · 14 technical + 2 career + 1 review hour.

**Weekly output:** Clean reproducibility, closed correctness blockers and final scope.

**Prerequisite:** Pass the relevant gates from [week 35](week-35.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-246"></a>

## Day 246 — Release triage

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P62 — Module 62 — PyTorch Ecosystem Capstone](../originals/pytorch-systems-and-deployment-curriculum/modules/62-pytorch-ecosystem-capstone.md); [P05 — Module 05 — Testing, Debugging, and Benchmark Discipline](../originals/pytorch-systems-and-deployment-curriculum/modules/05-testing-debugging-and-benchmark-discipline.md). Focus on release triage, using the task below to select the relevant subsection.

**External entry:** [PyTorch ecosystem](https://pytorch.org/ecosystem/). See [resource verification notes](../RESOURCES.md).

**Do:** List capstone and contribution blockers; choose the two that affect correctness or reproducibility most.

**Done when:** Each blocker has a concrete failure and acceptance check.

**Career block:** Recall one coding or debugging pattern relevant to release readiness; write a tiny example. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-246.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-247"></a>

## Day 247 — Artifact repair

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P51 — Module 51 — `torch.export` and Program Capture](../originals/pytorch-systems-and-deployment-curriculum/modules/51-torch-export-and-program-capture.md); [P53 — Module 53 — ONNX Runtime and Execution Providers](../originals/pytorch-systems-and-deployment-curriculum/modules/53-onnx-runtime-and-execution-providers.md). Focus on artifact repair, using the task below to select the relevant subsection.

**External entry:** [torch.export](https://docs.pytorch.org/docs/stable/export.html). See [resource verification notes](../RESOURCES.md).

**Do:** Re-export or reload the primary artifact in a clean directory and compare output contracts.

**Done when:** No dependency on a stale local cache is hidden.

**Career block:** Take one next step on an active opportunity; if no search is active, save one role requirement related to release readiness. Use the [career reference](../originals/ai-career-acceleration/guides/job-search.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-247.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-248"></a>

## Day 248 — Reliability repair

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [E17 — Week 17: Lifecycle, sustained performance and resource policies](../originals/edge-inference-roadmap/weeks/week-17.md); [E23 — Week 23: Evaluation, regression testing and sustained application behavior](../originals/edge-inference-roadmap/weeks/week-23.md). Focus on reliability repair, using the task below to select the relevant subsection.

**External entry:** [Android application fundamentals](https://developer.android.com/guide/components/fundamentals). See [resource verification notes](../RESOURCES.md).

**Do:** Repeat the weakest cancellation, restart or asset-integrity scenario.

**Done when:** State and request accounting remain correct after recovery.

**Career block:** Add one verified release readiness observation to an existing case study or resume evidence note. Use the [career reference](../originals/ai-career-acceleration/guides/profile-and-resume.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-248.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-249"></a>

## Day 249 — Patch repair

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P60 — Module 60 — PyTorch Testing, CI, and Triage](../originals/pytorch-systems-and-deployment-curriculum/modules/60-pytorch-testing-ci-and-triage.md); [P61 — Module 61 — PyTorch Contribution Engineering](../originals/pytorch-systems-and-deployment-curriculum/modules/61-pytorch-contribution-engineering.md). Focus on patch repair, using the task below to select the relevant subsection.

**External entry:** [PyTorch contributing guide](https://github.com/pytorch/pytorch/blob/main/CONTRIBUTING.md). See [resource verification notes](../RESOURCES.md).

**Do:** Address one review finding or perform a self-review if no external review exists.

**Done when:** Re-run the focused regression after the change.

**Career block:** Maintain the single upstream work item or review a relevant test; avoid opening extra scope. Use the [career reference](../originals/ai-career-acceleration/guides/open-source-workflow.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-249.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-250"></a>

## Day 250 — Evidence audit

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I44 — Module 44 — Profiling, Benchmarking, and Correctness](../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md); [P28 — Module 28 — Evaluation, Quality, and Experiment Tracking](../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md). Focus on evidence audit, using the task below to select the relevant subsection.

**External entry:** [Nsight Systems User Guide](https://docs.nvidia.com/nsight-systems/UserGuide/). See [resource verification notes](../RESOURCES.md).

**Do:** Regenerate one key report and reconcile every metric with raw data.

**Done when:** Remove or narrow unsupported hardware, quality and performance claims.

**Career block:** Explain release readiness aloud in five minutes, then write the hardest follow-up question. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-250.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-251"></a>

## Day 251 — Final-scope review

**Time:** 165 min technical + 45 min career + 60 min weekly review = 270 min.

**Read:** [P62 — Module 62 — PyTorch Ecosystem Capstone](../originals/pytorch-systems-and-deployment-curriculum/modules/62-pytorch-ecosystem-capstone.md). Focus on final-scope review, using the task below to select the relevant subsection.

**External entry:** [PyTorch ecosystem](https://pytorch.org/ecosystem/). See [resource verification notes](../RESOURCES.md).

**Do:** Use the final gate checklist and freeze new features for the remaining three weeks.

**Done when:** Unfinished stretch work moves to EXTENSIONS.md rather than consuming release time.

**Career block:** Use this 45-minute block for a mock with debrief or the highest-value active application; use release readiness as evidence. Use the [career reference](../originals/ai-career-acceleration/guides/funnel-and-review.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-251.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Resolve release-blocking gaps before polishing presentation. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-252"></a>

## Day 252 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Resolve release-blocking gaps before polishing presentation.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 62 — PyTorch Ecosystem Capstone](<../originals/pytorch-systems-and-deployment-curriculum/modules/62-pytorch-ecosystem-capstone.md#local-source-walk>)** → [executorch/runtime/executor/method.cpp:L1946-L1972](../../OSS/executorch/runtime/executor/method.cpp#L1946-L1972) · [pinned upstream `48afcd7b824e`](https://github.com/pytorch/executorch/blob/48afcd7b824eb6e1a8e82c5916699c9a0812fa28/runtime/executor/method.cpp#L1946-L1972).
  The runtime method executes a loaded program’s instruction stream. Trace the program-to-runtime handoff and compare it with the PyTorch export artifact from this module.
- **[Module 05 — Testing, Debugging, and Benchmark Discipline](<../originals/pytorch-systems-and-deployment-curriculum/modules/05-testing-debugging-and-benchmark-discipline.md#local-source-walk>)** → [pytorch/torch/testing/_comparison.py:L1411-L1437](../../OSS/pytorch/torch/testing/_comparison.py#L1411-L1437) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_comparison.py#L1411-L1437).
  `assert_close` encodes dtype, device, tolerance, and mismatch-reporting rules; compare those rules with the module’s correctness contract before trusting a benchmark.
- **[Module 51 — `torch.export` and Program Capture](<../originals/pytorch-systems-and-deployment-curriculum/modules/51-torch-export-and-program-capture.md#local-source-walk>)** → [pytorch/torch/export/__init__.py:L55-L81](../../OSS/pytorch/torch/export/__init__.py#L55-L81) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/export/__init__.py#L55-L81).
  `torch.export.export` captures a graph under explicit shape and control-flow constraints. Compare guards and graph signatures with the program-capture contract in the module.
- **[Module 53 — ONNX Runtime and Execution Providers](<../originals/pytorch-systems-and-deployment-curriculum/modules/53-onnx-runtime-and-execution-providers.md#local-source-walk>)** → [pytorch/torch/onnx/_internal/exporter/_onnx_program.py:L200-L226](../../OSS/pytorch/torch/onnx/_internal/exporter/_onnx_program.py#L200-L226) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/onnx/_internal/exporter/_onnx_program.py#L200-L226).
  `ONNXProgram` packages the exported graph and model metadata for validation and execution. Use this PyTorch-side boundary to separate exporter errors from runtime execution-provider errors.
- **[Week 17: Lifecycle, sustained performance and resource policies](<../originals/edge-inference-roadmap/weeks/week-17.md#local-source-walk>)** → [GenieX/sdk/plugins/llama_cpp/src/llm.cpp:L161-L187](../../OSS/GenieX/sdk/plugins/llama_cpp/src/llm.cpp#L161-L187) · [pinned upstream `cbc93b313d65`](https://github.com/qualcomm/GenieX/blob/cbc93b313d6524b056d67975b8cc9f1f9977727b/sdk/plugins/llama_cpp/src/llm.cpp#L161-L187).
  The plugin keeps runtime-specific loading and generation behind the shared SDK interface. Inspect how model handles, cancellation, callbacks, and device policy are managed over repeated requests.
- **[Week 23: Evaluation, regression testing and sustained application behavior](<../originals/edge-inference-roadmap/weeks/week-23.md#local-source-walk>)** → [GenieX/tests/test_llama_cpp.py:L181-L207](../../OSS/GenieX/tests/test_llama_cpp.py#L181-L207) · [pinned upstream `cbc93b313d65`](https://github.com/qualcomm/GenieX/blob/cbc93b313d6524b056d67975b8cc9f1f9977727b/tests/test_llama_cpp.py#L181-L207).
  Read the focused integration test as an executable behavior contract: identify its model fixture, request, assertion, and cleanup. Use the same pattern when reducing a backend bug.
- **[Module 60 — PyTorch Testing, CI, and Triage](<../originals/pytorch-systems-and-deployment-curriculum/modules/60-pytorch-testing-ci-and-triage.md#local-source-walk>)** → [pytorch/test/test_torch.py:L5184-L5210](../../OSS/pytorch/test/test_torch.py#L5184-L5210) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/test_torch.py#L5184-L5210).
  This test makes device semantics executable: inspect its fixture, assertion, and failure case, then trace the implementation that satisfies the expected behavior.
- **[Module 61 — PyTorch Contribution Engineering](<../originals/pytorch-systems-and-deployment-curriculum/modules/61-pytorch-contribution-engineering.md#local-source-walk>)** → [pytorch/torch/nn/modules/module.py:L1788-L1814](../../OSS/pytorch/torch/nn/modules/module.py#L1788-L1814) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/modules/module.py#L1788-L1814).
  A contribution should start from an observable contract. Use this call path to choose a narrow invariant, then find its nearest focused test before proposing a change.
- **[Module 44 — Profiling, Benchmarking, and Correctness](<../originals/inference-engineering-curriculum/modules/44-profiling-benchmarking-and-correctness.md#local-source-walk>)** → [vllm/vllm/benchmarks/latency.py:L76-L102](../../OSS/vllm/vllm/benchmarks/latency.py#L76-L102) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/benchmarks/latency.py#L76-L102).
  The latency harness defines request timing and aggregation. Check warm-up, first-token versus completion timing, and whether synchronization brackets actual device work.
- **[Module 28 — Evaluation, Quality, and Experiment Tracking](<../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md#local-source-walk>)** → [pytorch/torch/testing/_comparison.py:L1411-L1437](../../OSS/pytorch/torch/testing/_comparison.py#L1411-L1437) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_comparison.py#L1411-L1437).
  Evaluation needs an explicit numerical contract. Read the comparison helper to distinguish exact equality from tolerance-based checks and to make failures diagnostic.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [GenieX](../oss-repo-guides/GenieX/README.md)
- [Backend Model Integration Tests](../oss-repo-guides/GenieX/components/backend-model-integration-tests.md) — explains the 2 source files linked from this page as part of its full component ledger of 2 tracked files.
- [Llama Plugin Llm Generation](../oss-repo-guides/GenieX/components/llama-plugin-llm-generation.md) — explains the 1 source file linked from this page as part of its full component ledger of 1 tracked file.

### [ExecuTorch](../oss-repo-guides/executorch/README.md)
- [Runtime / Executor](../oss-repo-guides/executorch/components/runtime-executor.md) — explains the 1 source file linked from this page as part of its full component ledger of 43 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 037: test / direct files, ao, autograd, backends, more](../oss-repo-guides/pytorch/components/037-test-direct-files-ao-autograd-backends-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 192 tracked files.
- [Component 084: torch / distributions, export, fft, foreach, more](../oss-repo-guides/pytorch/components/084-torch-distributions-export-fft-foreach-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 296 tracked files.
- [Component 085: torch / masked, monitor, mps, mtia, more](../oss-repo-guides/pytorch/components/085-torch-masked-monitor-mps-mtia-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 281 tracked files.
- [Component 086: torch / onnx, optim, package, profiler, more](../oss-repo-guides/pytorch/components/086-torch-onnx-optim-package-profiler-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 200 tracked files.
- [Component 087: torch / testing, utils](../oss-repo-guides/pytorch/components/087-torch-testing-utils.md) — explains the 1 source file linked from this page as part of its full component ledger of 295 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / Benchmarks](../oss-repo-guides/vllm/components/vllm-benchmarks.md) — explains the 1 source file linked from this page as part of its full component ledger of 35 tracked files.
