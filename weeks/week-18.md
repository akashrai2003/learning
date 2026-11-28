# Week 18: Custom operators, dispatcher and native build boundaries

Days 120–126 · 17 hours total · 14 technical + 2 career + 1 review hour.

**Weekly output:** Registered CPU/native op with fake/meta behavior.

**Prerequisite:** Pass the relevant gates from [week 17](week-17.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-120"></a>

## Day 120 — Operator schema

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P35 — Module 35 — `torch.library` and Python Custom Operators](../originals/pytorch-systems-and-deployment-curriculum/modules/35-torch-library-and-python-custom-ops.md); [I41 — Module 41 — PyTorch Custom Operators](../originals/inference-engineering-curriculum/modules/41-pytorch-custom-operators.md). Focus on operator schema, using the task below to select the relevant subsection.

**External entry:** [torch.library](https://docs.pytorch.org/docs/stable/library.html). See [resource verification notes](../RESOURCES.md).

**Do:** Wrap one existing operation with torch.library using explicit shape, dtype and mutation rules.

**Done when:** Invalid inputs fail clearly and the eager path matches the oracle.

**Career block:** Recall one coding or debugging pattern relevant to custom-operator evidence; write a tiny example. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-120.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-121"></a>

## Day 121 — Fake/meta contract

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P35 — Module 35 — `torch.library` and Python Custom Operators](../originals/pytorch-systems-and-deployment-curriculum/modules/35-torch-library-and-python-custom-ops.md). Focus on fake/meta contract, using the task below to select the relevant subsection.

**External entry:** [torch.library](https://docs.pytorch.org/docs/stable/library.html). See [resource verification notes](../RESOURCES.md).

**Do:** Implement shape propagation and run the relevant operator checks.

**Done when:** Metadata output agrees with real execution for the declared shape range.

**Career block:** Take one next step on an active opportunity; if no search is active, save one role requirement related to custom-operator evidence. Use the [career reference](../originals/ai-career-acceleration/guides/job-search.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-121.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-122"></a>

## Day 122 — Native CPU extension

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P36 — Module 36 — C++/CUDA Custom Operators](../originals/pytorch-systems-and-deployment-curriculum/modules/36-cpp-cuda-custom-operators.md); [E06 — Week 06: Concurrency, Python bindings and systems foundations](../originals/edge-inference-roadmap/weeks/week-06.md). Focus on native cpu extension, using the task below to select the relevant subsection.

**External entry:** [Custom C++ and CUDA operators tutorial](https://docs.pytorch.org/tutorials/advanced/cpp_custom_ops.html). See [resource verification notes](../RESOURCES.md).

**Do:** Integrate the existing C++ operator into a small extension; keep the reference implementation.

**Done when:** Clean-build output agrees on supported dtypes and nontrivial shapes.

**Career block:** Add one verified custom-operator evidence observation to an existing case study or resume evidence note. Use the [career reference](../originals/ai-career-acceleration/guides/profile-and-resume.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-122.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-123"></a>

## Day 123 — Dispatcher source walk

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P37 — Module 37 — Dispatcher, ATen, and Autograd in C++](../originals/pytorch-systems-and-deployment-curriculum/modules/37-dispatcher-aten-and-autograd-in-cpp.md); [P38 — Module 38 — `native_functions.yaml`, Codegen, and the Operator Lifecycle](../originals/pytorch-systems-and-deployment-curriculum/modules/38-native-functions-codegen-and-operator-lifecycle.md). Focus on dispatcher source walk, using the task below to select the relevant subsection.

**External entry:** [PyTorch dispatcher walkthrough](https://blog.ezyang.com/2020/09/lets-talk-about-the-pytorch-dispatcher/). See [resource verification notes](../RESOURCES.md).

**Do:** Trace schema, dispatch key and implementation registration for one native operator.

**Done when:** Produce a call-path note with pinned source locations.

**Career block:** Maintain the single upstream work item or review a relevant test; avoid opening extra scope. Use the [career reference](../originals/ai-career-acceleration/guides/open-source-workflow.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-123.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-124"></a>

## Day 124 — Build and ABI diagnosis

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P40 — Module 40 — Build, JIT, Ninja, CMake, and ABI Forensics](../originals/pytorch-systems-and-deployment-curriculum/modules/40-build-jit-ninja-cmake-and-abi.md); [I43 — Module 43 — Build, JIT, Ninja, CMake, and ABI](../originals/inference-engineering-curriculum/modules/43-build-jit-ninja-cmake-and-abi.md). Focus on build and abi diagnosis, using the task below to select the relevant subsection.

**External entry:** [PyTorch from-source build](https://github.com/pytorch/pytorch#from-source). See [resource verification notes](../RESOURCES.md).

**Do:** Reproduce one safe configuration/build mismatch in an isolated build directory and repair it.

**Done when:** Capture the first relevant error and explain compiler versus linker responsibility.

**Career block:** Explain custom-operator evidence aloud in five minutes, then write the hardest follow-up question. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-124.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-125"></a>

## Day 125 — Custom-op gate

**Time:** 165 min technical + 45 min career + 60 min weekly review = 270 min.

**Read:** [P35 — Module 35 — `torch.library` and Python Custom Operators](../originals/pytorch-systems-and-deployment-curriculum/modules/35-torch-library-and-python-custom-ops.md); [P42 — Module 42 — Compiler Debugging, Minimization, and Regression Engineering](../originals/pytorch-systems-and-deployment-curriculum/modules/42-compiler-debugging-minimization-and-regression.md). Focus on custom-op gate, using the task below to select the relevant subsection.

**External entry:** [torch.library](https://docs.pytorch.org/docs/stable/library.html). See [resource verification notes](../RESOURCES.md).

**Do:** Test eager, compile and supported export/fake behavior for the chosen operation.

**Done when:** Document gradients or explicit inference-only limitations; no silent unsupported contract.

**Career block:** Use this 45-minute block for a mock with debrief or the highest-value active application; use custom-operator evidence as evidence. Use the [career reference](../originals/ai-career-acceleration/guides/funnel-and-review.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-125.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: The operator contract survives eager and supported capture paths. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-126"></a>

## Day 126 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** The operator contract survives eager and supported capture paths.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 35 — `torch.library` and Python Custom Operators](<../originals/pytorch-systems-and-deployment-curriculum/modules/35-torch-library-and-python-custom-ops.md#local-source-walk>)** → [pytorch/torch/_library/custom_ops.py:L37-L63](../../OSS/pytorch/torch/_library/custom_ops.py#L37-L63) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_library/custom_ops.py#L37-L63).
  The Python custom-op decorator registers a callable with dispatcher-visible schema and fake/meta behavior. Follow registration, implementation, and fake-tensor handling as one contract.
- **[Module 41 — PyTorch Custom Operators](<../originals/inference-engineering-curriculum/modules/41-pytorch-custom-operators.md#local-source-walk>)** → [pytorch/torch/library.py:L208-L234](../../OSS/pytorch/torch/library.py#L208-L234) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/library.py#L208-L234).
  Use the dispatcher-facing operator registration as the contract boundary, then compare how a runtime such as vLLM calls the registered op and validates fake/meta behavior.
- **[Module 36 — C++/CUDA Custom Operators](<../originals/pytorch-systems-and-deployment-curriculum/modules/36-cpp-cuda-custom-operators.md#local-source-walk>)** → [pytorch/torch/library.py:L208-L234](../../OSS/pytorch/torch/library.py#L208-L234) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/library.py#L208-L234).
  The library API registers native or Python operators under dispatcher namespaces. Trace schema definition, implementation registration, and lifetime of the registration object.
- **[Week 06: Concurrency, Python bindings and systems foundations](<../originals/edge-inference-roadmap/weeks/week-06.md#local-source-walk>)** → [llama.cpp/ggml/src/ggml-cpu/ggml-cpu.c:L3544-L3570](../../OSS/llama.cpp/ggml/src/ggml-cpu/ggml-cpu.c#L3544-L3570) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cpu/ggml-cpu.c#L3544-L3570).
  This CPU backend schedules graph work across threads. Trace work partitioning, synchronization, and thread-pool ownership before measuring a speedup.
- **[Module 37 — Dispatcher, ATen, and Autograd in C++](<../originals/pytorch-systems-and-deployment-curriculum/modules/37-dispatcher-aten-and-autograd-in-cpp.md#local-source-walk>)** → [pytorch/aten/src/ATen/core/dispatch/Dispatcher.h:L573-L599](../../OSS/pytorch/aten/src/ATen/core/dispatch/Dispatcher.h#L573-L599) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/core/dispatch/Dispatcher.h#L573-L599).
  Dispatcher lookup is where schema, dispatch key set, and registered kernels meet. Follow a call from the operator handle to the selected kernel and fallback.
- **[Module 38 — `native_functions.yaml`, Codegen, and the Operator Lifecycle](<../originals/pytorch-systems-and-deployment-curriculum/modules/38-native-functions-codegen-and-operator-lifecycle.md#local-source-walk>)** → [pytorch/torchgen/gen.py:L2874-L2900](../../OSS/pytorch/torchgen/gen.py#L2874-L2900) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torchgen/gen.py#L2874-L2900).
  `torchgen` turns operator metadata into generated declarations and registration code. Follow the generator inputs and emitted artifacts rather than editing generated files by hand.
- **[Module 40 — Build, JIT, Ninja, CMake, and ABI Forensics](<../originals/pytorch-systems-and-deployment-curriculum/modules/40-build-jit-ninja-cmake-and-abi.md#local-source-walk>)** → [pytorch/tools/build_libtorch.py:L27-L53](../../OSS/pytorch/tools/build_libtorch.py#L27-L53) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/tools/build_libtorch.py#L27-L53).
  The LibTorch build helper defines a native build path separate from importing the Python package; trace configuration, build invocation, and produced artifacts.
- **[Module 43 — Build, JIT, Ninja, CMake, and ABI](<../originals/inference-engineering-curriculum/modules/43-build-jit-ninja-cmake-and-abi.md#local-source-walk>)** → [vllm/CMakeLists.txt:L10-L36](../../OSS/vllm/CMakeLists.txt#L10-L36) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/CMakeLists.txt#L10-L36).
  The build file shows which native components and optional backends are compiled. Connect build-time feature gates to runtime availability checks and JIT paths.
- **[Module 42 — Compiler Debugging, Minimization, and Regression Engineering](<../originals/pytorch-systems-and-deployment-curriculum/modules/42-compiler-debugging-minimization-and-regression.md#local-source-walk>)** → [pytorch/torch/_dynamo/utils.py:L758-L784](../../OSS/pytorch/torch/_dynamo/utils.py#L758-L784) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_dynamo/utils.py#L758-L784).
  Compiler timing and diagnostics are instrumented around Dynamo work. Read this helper with the compiler logs in the module and distinguish frontend time from backend compile and execution time.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [llama.cpp](../oss-repo-guides/llama.cpp/README.md)
- [GGML CPU Backend And Architecture Kernels](../oss-repo-guides/llama.cpp/components/ggml-cpu-backend-and-architecture-kernels.md) — explains the 1 source file linked from this page as part of its full component ledger of 73 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 005: aten/src/ATen / core, cpu](../oss-repo-guides/pytorch/components/005-aten-src-aten-core-cpu.md) — explains the 1 source file linked from this page as part of its full component ledger of 221 tracked files.
- [Component 033: repository root / torchgen](../oss-repo-guides/pytorch/components/033-repository-root-torchgen.md) — explains the 1 source file linked from this page as part of its full component ledger of 89 tracked files.
- [Component 078: tools / direct files, alerts, amd_build, autograd, more](../oss-repo-guides/pytorch/components/078-tools-direct-files-alerts-amd-build-autograd-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 281 tracked files.
- [Component 080: torch / _export, _functorch, _higher_order_ops, _lazy, more](../oss-repo-guides/pytorch/components/080-torch-export-functorch-higher-order-ops-lazy-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 290 tracked files.
- [Component 083: torch / direct files, _C, _C_flatbuffer, _awaits, more](../oss-repo-guides/pytorch/components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md) — explains the 2 source files linked from this page as part of its full component ledger of 226 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [[Root]](../oss-repo-guides/vllm/components/repository-root.md) — explains the 1 source file linked from this page as part of its full component ledger of 17 tracked files.
