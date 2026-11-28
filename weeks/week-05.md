# Week 05: Checkpoints, CMake and model-state discipline

Days 029–035 · 17 hours total · 12 technical + 4 career + 1 review hour.

**Weekly output:** Reloadable model state and a clean native build.

**Prerequisite:** Pass the relevant gates from [week 04](week-04.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-029"></a>

## Day 029 — Serialization contract

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P16 — Module 16 — Serialization, Checkpoints, and Model Artifacts](../originals/pytorch-systems-and-deployment-curriculum/modules/16-serialization-checkpoints-and-model-artifacts.md); [P11 — Module 11 — Modules, Parameters, Buffers, Hooks, and State](../originals/pytorch-systems-and-deployment-curriculum/modules/11-modules-parameters-buffers-hooks-and-state.md). Focus on serialization contract, using the task below to select the relevant subsection.

**External entry:** [Serialization note](https://docs.pytorch.org/docs/stable/notes/serialization.html). See [resource verification notes](../RESOURCES.md).

**Do:** Save and reload tiny-model parameters and buffers; record model config, format and revision.

**Done when:** Reloaded outputs match the reference for fixed inputs.

**Career block:** Practice a Python data-structure problem with tests. Use the [career reference](../originals/ai-career-acceleration/weeks/week-05.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-029.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-030"></a>

## Day 030 — CMake targets

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [E05 — Week 05: CMake, testing, standard algorithms and checkpoint I/O](../originals/edge-inference-roadmap/weeks/week-05.md). Focus on cmake targets, using the task below to select the relevant subsection.

**External entry:** [CMake tutorial: executable and library targets](https://cmake.org/cmake/help/latest/guide/tutorial/index.html). See [resource verification notes](../RESOURCES.md).

**Do:** Move the native buffer and dot product into a library and executable using CMake.

**Done when:** A clean build directory produces the same test executable.

**Career block:** Act on the next application or existing response. Use the [career reference](../originals/ai-career-acceleration/weeks/week-05.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-030.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-031"></a>

## Day 031 — Training-state replay

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P15 — Module 15 — Randomness, Determinism, and Reproducibility](../originals/pytorch-systems-and-deployment-curriculum/modules/15-randomness-determinism-and-reproducibility.md); [P14 — Module 14 — Optimizers, Schedulers, and Training State](../originals/pytorch-systems-and-deployment-curriculum/modules/14-optimizers-schedulers-and-training-state.md). Focus on training-state replay, using the task below to select the relevant subsection.

**External entry:** [Reproducibility note](https://docs.pytorch.org/docs/stable/notes/randomness.html). See [resource verification notes](../RESOURCES.md).

**Do:** Save optimizer state and random-state information for a tiny training run; resume after a checkpoint.

**Done when:** Compare the resumed next step with an uninterrupted controlled run.

**Career block:** Improve one README section based on the report's reproducibility gaps. Use the [career reference](../originals/ai-career-acceleration/weeks/week-05.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-031.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-032"></a>

## Day 032 — Native checkpoint reader

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [E05 — Week 05: CMake, testing, standard algorithms and checkpoint I/O](../originals/edge-inference-roadmap/weeks/week-05.md); [P16 — Module 16 — Serialization, Checkpoints, and Model Artifacts](../originals/pytorch-systems-and-deployment-curriculum/modules/16-serialization-checkpoints-and-model-artifacts.md). Focus on native checkpoint reader, using the task below to select the relevant subsection.

**External entry:** [CMake tutorial](https://cmake.org/cmake/help/latest/guide/tutorial/index.html). See [resource verification notes](../RESOURCES.md).

**Do:** Define a tiny educational tensor file with shape, dtype and payload length; write it in Python and read it in C++.

**Done when:** Reject truncation, wrong shape and unsupported dtype before accessing memory.

**Career block:** Write a failing fixture for the selected contribution if one is justified. Use the [career reference](../originals/ai-career-acceleration/weeks/week-05.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-032.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-033"></a>

## Day 033 — Regression discipline

**Time:** 120 min technical + 30 min career = 150 min.

**Read:** [P05 — Module 05 — Testing, Debugging, and Benchmark Discipline](../originals/pytorch-systems-and-deployment-curriculum/modules/05-testing-debugging-and-benchmark-discipline.md); [P60 — Module 60 — PyTorch Testing, CI, and Triage](../originals/pytorch-systems-and-deployment-curriculum/modules/60-pytorch-testing-ci-and-triage.md). Focus on regression discipline, using the task below to select the relevant subsection.

**External entry:** [PyTorch testing overview](https://github.com/pytorch/pytorch/blob/main/CONTRIBUTING.md#testing). See [resource verification notes](../RESOURCES.md).

**Do:** Write a regression fixture for one actual parser or checkpoint failure; run the smallest relevant test set.

**Done when:** The test fails on the broken behavior and passes on the repair.

**Career block:** Rehearse a production ownership story with honest metrics. Use the [career reference](../originals/ai-career-acceleration/weeks/week-05.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-033.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-034"></a>

## Day 034 — Build dossier

**Time:** 120 min technical + 90 min career + 60 min weekly review = 270 min.

**Read:** [E05 — Week 05: CMake, testing, standard algorithms and checkpoint I/O](../originals/edge-inference-roadmap/weeks/week-05.md); [I43 — Module 43 — Build, JIT, Ninja, CMake, and ABI](../originals/inference-engineering-curriculum/modules/43-build-jit-ninja-cmake-and-abi.md). Focus on build dossier, using the task below to select the relevant subsection.

**External entry:** [CMake tutorial](https://cmake.org/cmake/help/latest/guide/tutorial/index.html). See [resource verification notes](../RESOURCES.md).

**Do:** Document compiler, build flags, dependencies and the exact clean-build command.

**Done when:** A second directory can rebuild without copying cached binaries.

**Career block:** Do a mock plus focused contribution work; carry unfinished scope instead of opening another issue. Use the [career reference](../originals/ai-career-acceleration/weeks/week-05.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-034.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Reproduce outputs after reload and reject malformed artifacts. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-035"></a>

## Day 035 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Reproduce outputs after reload and reject malformed artifacts.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 16 — Serialization, Checkpoints, and Model Artifacts](<../originals/pytorch-systems-and-deployment-curriculum/modules/16-serialization-checkpoints-and-model-artifacts.md#local-source-walk>)** → [pytorch/torch/serialization.py:L941-L967](../../OSS/pytorch/torch/serialization.py#L941-L967) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/serialization.py#L941-L967).
  Serialization distinguishes tensor storage, metadata, and object reconstruction. Read the save path beside the matching load path and note the trust boundary for pickle-based objects.
- **[Module 11 — Modules, Parameters, Buffers, Hooks, and State](<../originals/pytorch-systems-and-deployment-curriculum/modules/11-modules-parameters-buffers-hooks-and-state.md#local-source-walk>)** → [pytorch/torch/nn/modules/module.py:L1788-L1814](../../OSS/pytorch/torch/nn/modules/module.py#L1788-L1814) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/nn/modules/module.py#L1788-L1814).
  `Module._call_impl` wraps `forward` with hooks and framework state handling; follow this before assuming a module call is just a direct Python method call.
- **[Week 05: CMake, testing, standard algorithms and checkpoint I/O](<../originals/edge-inference-roadmap/weeks/week-05.md#local-source-walk>)** → [llama.cpp/CMakeLists.txt:L1-L27](../../OSS/llama.cpp/CMakeLists.txt#L1-L27) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/CMakeLists.txt#L1-L27).
  The top-level build selects GGML backends, examples, and tests. Follow one executable target to its linked libraries, then relate a failing build to the right CMake layer.
- **[Module 15 — Randomness, Determinism, and Reproducibility](<../originals/pytorch-systems-and-deployment-curriculum/modules/15-randomness-determinism-and-reproducibility.md#local-source-walk>)** → [pytorch/torch/random.py:L45-L71](../../OSS/pytorch/torch/random.py#L45-L71) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/random.py#L45-L71).
  Seeding fans out to framework generators rather than making every external input deterministic. Follow the generator state APIs and record which random source each experiment controls.
- **[Module 14 — Optimizers, Schedulers, and Training State](<../originals/pytorch-systems-and-deployment-curriculum/modules/14-optimizers-schedulers-and-training-state.md#local-source-walk>)** → [pytorch/torch/optim/optimizer.py:L365-L391](../../OSS/pytorch/torch/optim/optimizer.py#L365-L391) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/optim/optimizer.py#L365-L391).
  The optimizer base class owns parameter groups and per-parameter state. Compare its state lifecycle with a concrete optimizer step and checkpoint restore.
- **[Module 05 — Testing, Debugging, and Benchmark Discipline](<../originals/pytorch-systems-and-deployment-curriculum/modules/05-testing-debugging-and-benchmark-discipline.md#local-source-walk>)** → [pytorch/torch/testing/_comparison.py:L1411-L1437](../../OSS/pytorch/torch/testing/_comparison.py#L1411-L1437) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_comparison.py#L1411-L1437).
  `assert_close` encodes dtype, device, tolerance, and mismatch-reporting rules; compare those rules with the module’s correctness contract before trusting a benchmark.
- **[Module 60 — PyTorch Testing, CI, and Triage](<../originals/pytorch-systems-and-deployment-curriculum/modules/60-pytorch-testing-ci-and-triage.md#local-source-walk>)** → [pytorch/test/test_torch.py:L5184-L5210](../../OSS/pytorch/test/test_torch.py#L5184-L5210) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/test_torch.py#L5184-L5210).
  This test makes device semantics executable: inspect its fixture, assertion, and failure case, then trace the implementation that satisfies the expected behavior.
- **[Module 43 — Build, JIT, Ninja, CMake, and ABI](<../originals/inference-engineering-curriculum/modules/43-build-jit-ninja-cmake-and-abi.md#local-source-walk>)** → [vllm/CMakeLists.txt:L10-L36](../../OSS/vllm/CMakeLists.txt#L10-L36) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/CMakeLists.txt#L10-L36).
  The build file shows which native components and optional backends are compiled. Connect build-time feature gates to runtime availability checks and JIT paths.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [llama.cpp](../oss-repo-guides/llama.cpp/README.md)
- [Repository Root And Governance](../oss-repo-guides/llama.cpp/components/repository-root-and-governance.md) — explains the 1 source file linked from this page as part of its full component ledger of 61 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 037: test / direct files, ao, autograd, backends, more](../oss-repo-guides/pytorch/components/037-test-direct-files-ao-autograd-backends-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 192 tracked files.
- [Component 083: torch / direct files, _C, _C_flatbuffer, _awaits, more](../oss-repo-guides/pytorch/components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md) — explains the 2 source files linked from this page as part of its full component ledger of 226 tracked files.
- [Component 085: torch / masked, monitor, mps, mtia, more](../oss-repo-guides/pytorch/components/085-torch-masked-monitor-mps-mtia-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 281 tracked files.
- [Component 086: torch / onnx, optim, package, profiler, more](../oss-repo-guides/pytorch/components/086-torch-onnx-optim-package-profiler-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 200 tracked files.
- [Component 087: torch / testing, utils](../oss-repo-guides/pytorch/components/087-torch-testing-utils.md) — explains the 1 source file linked from this page as part of its full component ledger of 295 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [[Root]](../oss-repo-guides/vllm/components/repository-root.md) — explains the 1 source file linked from this page as part of its full component ledger of 17 tracked files.
