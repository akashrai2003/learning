# Week 33: Runtime alternatives and deployment choices

Days 225–231 · 17 hours total · 14 technical + 2 career + 1 review hour.

**Weekly output:** Evidence-based deployment decision record.

**Prerequisite:** Pass the relevant gates from [week 32](week-32.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-225"></a>

## Day 225 — SGLang source survey

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I47 — Module 47 — SGLang Internals and Contributions](../originals/inference-engineering-curriculum/modules/47-sglang-internals-and-contributions.md). Focus on sglang source survey, using the task below to select the relevant subsection.

**External entry:** [SGLang source](https://github.com/sgl-project/sglang). See [resource verification notes](../RESOURCES.md).

**Do:** Trace one request/cache path in a pinned SGLang checkout and compare with the primary runtime.

**Done when:** Identify a concrete policy difference; running a second full server is optional.

**Career block:** Recall one coding or debugging pattern relevant to deployment decisions; write a tiny example. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-225.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-226"></a>

## Day 226 — llama.cpp/ggml survey

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [I48 — Module 48 — llama.cpp/ggml Internals and Contributions](../originals/inference-engineering-curriculum/modules/48-llamacpp-ggml-internals-and-contributions.md); [E20 — Week 20: Backend comparison and inference infrastructure](../originals/edge-inference-roadmap/weeks/week-20.md). Focus on llama.cpp/ggml survey, using the task below to select the relevant subsection.

**External entry:** [llama.cpp source](https://github.com/ggml-org/llama.cpp). See [resource verification notes](../RESOURCES.md).

**Do:** Trace one quantized tensor from loader to kernel dispatch using the established source skills.

**Done when:** Separate storage format, compute path and hardware backend.

**Career block:** Take one next step on an active opportunity; if no search is active, save one role requirement related to deployment decisions. Use the [career reference](../originals/ai-career-acceleration/guides/job-search.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-226.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-227"></a>

## Day 227 — TensorRT option

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P54 — Module 54 — TensorRT and Torch-TensorRT](../originals/pytorch-systems-and-deployment-curriculum/modules/54-tensorrt-and-torch-tensorrt.md). Focus on tensorrt option, using the task below to select the relevant subsection.

**External entry:** [TensorRT documentation](https://docs.nvidia.com/deeplearning/tensorrt/latest/). See [resource verification notes](../RESOURCES.md).

**Do:** Inspect supported input contracts and target requirements; run a tiny example only if the setup is already feasible.

**Done when:** State engine build constraints and parity checks needed for the target.

**Career block:** Add one verified deployment decisions observation to an existing case study or resume evidence note. Use the [career reference](../originals/ai-career-acceleration/guides/profile-and-resume.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-227.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-228"></a>

## Day 228 — TensorRT-LLM option

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P55 — Module 55 — TensorRT-LLM and Runtime Integration](../originals/pytorch-systems-and-deployment-curriculum/modules/55-tensorrt-llm-and-runtime-integration.md). Focus on tensorrt-llm option, using the task below to select the relevant subsection.

**External entry:** [TensorRT-LLM docs](https://nvidia.github.io/TensorRT-LLM/). See [resource verification notes](../RESOURCES.md).

**Do:** Compare artifact, model-support and runtime assumptions with the primary server.

**Done when:** Produce a source-based decision note rather than an untested speed ranking.

**Career block:** Maintain the single upstream work item or review a relevant test; avoid opening extra scope. Use the [career reference](../originals/ai-career-acceleration/guides/open-source-workflow.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-228.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-229"></a>

## Day 229 — Deployment matrix

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [P56 — Module 56 — AOTInductor Packaging and Native Deployment](../originals/pytorch-systems-and-deployment-curriculum/modules/56-aotinductor-packaging-and-native-deployment.md); [P06 — Module 06 — Framework Landscape and Interoperability](../originals/pytorch-systems-and-deployment-curriculum/modules/06-framework-landscape-and-interoperability.md). Focus on deployment matrix, using the task below to select the relevant subsection.

**External entry:** [AOTInductor documentation](https://docs.pytorch.org/docs/stable/torch.compiler_aot_inductor.html). See [resource verification notes](../RESOURCES.md).

**Do:** Compare eager/compiled PyTorch, ONNX Runtime, ExecuTorch and the chosen LLM runtime for your workload.

**Done when:** Support every measured cell with a result; label all others untested or unsupported.

**Career block:** Explain deployment decisions aloud in five minutes, then write the hardest follow-up question. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-229.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-230"></a>

## Day 230 — Capstone design freeze

**Time:** 165 min technical + 45 min career + 60 min weekly review = 270 min.

**Read:** [P62 — Module 62 — PyTorch Ecosystem Capstone](../originals/pytorch-systems-and-deployment-curriculum/modules/62-pytorch-ecosystem-capstone.md). Focus on capstone design freeze, using the task below to select the relevant subsection.

**External entry:** [PyTorch ecosystem](https://pytorch.org/ecosystem/). See [resource verification notes](../RESOURCES.md).

**Do:** Choose one primary serving or edge capstone path and one small contrast experiment.

**Done when:** Freeze model, data, quality goals and runtime scope for the final six weeks.

**Career block:** Use this 45-minute block for a mock with debrief or the highest-value active application; use deployment decisions as evidence. Use the [career reference](../originals/ai-career-acceleration/guides/funnel-and-review.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-230.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Choose one deployment route and explain rejected alternatives. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-231"></a>

## Day 231 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Choose one deployment route and explain rejected alternatives.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Module 47 — SGLang Internals and Contributions](<../originals/inference-engineering-curriculum/modules/47-sglang-internals-and-contributions.md#local-source-walk>)** → [sglang/python/sglang/srt/managers/scheduler.py:L2240-L2266](../../OSS/sglang/python/sglang/srt/managers/scheduler.py#L2240-L2266) · [pinned upstream `0d311f2508d8`](https://github.com/sgl-project/sglang/blob/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1/python/sglang/srt/managers/scheduler.py#L2240-L2266).
  Trace SGLang’s iteration loop into RadixAttention and prefix-cache state. Compare request ordering, cache reuse, and structured-output ownership with vLLM’s route.
- **[Module 48 — llama.cpp/ggml Internals and Contributions](<../originals/inference-engineering-curriculum/modules/48-llamacpp-ggml-internals-and-contributions.md#local-source-walk>)** → [llama.cpp/src/llama-context.cpp:L2143-L2169](../../OSS/llama.cpp/src/llama-context.cpp#L2143-L2169) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-context.cpp#L2143-L2169).
  Follow decode from the public context API into batch preparation, graph execution, and sampling. Then inspect the GGUF loader and GGML backend to complete the model-to-kernel trace.
- **[Week 20: Backend comparison and inference infrastructure](<../originals/edge-inference-roadmap/weeks/week-20.md#local-source-walk>)** → [GenieX/sdk/src/registry.cpp:L199-L224](../../OSS/GenieX/sdk/src/registry.cpp#L199-L224) · [pinned upstream `cbc93b313d65`](https://github.com/qualcomm/GenieX/blob/cbc93b313d6524b056d67975b8cc9f1f9977727b/sdk/src/registry.cpp#L199-L224).
  The registry selects a backend through a stable SDK interface. Trace registration, capability selection, and instance creation to see how runtime comparison can share one caller contract.
- **[Module 54 — TensorRT and Torch-TensorRT](<../originals/pytorch-systems-and-deployment-curriculum/modules/54-tensorrt-and-torch-tensorrt.md#local-source-walk>)** → [pytorch/torch/export/__init__.py:L55-L81](../../OSS/pytorch/torch/export/__init__.py#L55-L81) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/export/__init__.py#L55-L81).
  This is the PyTorch capture boundary that downstream TensorRT tooling consumes. Inspect dynamic-shape constraints and operator support before tracing the external runtime path.
- **[Module 55 — TensorRT-LLM and Runtime Integration](<../originals/pytorch-systems-and-deployment-curriculum/modules/55-tensorrt-llm-and-runtime-integration.md#local-source-walk>)** → [vllm/vllm/v1/engine/async_llm.py:L100-L126](../../OSS/vllm/vllm/v1/engine/async_llm.py#L100-L126) · [pinned upstream `d9c167204953`](https://github.com/vllm-project/vllm/blob/d9c167204953cfa654e512b96453524f756e64e6/vllm/v1/engine/async_llm.py#L100-L126).
  Use this serving-engine entry point to compare a training/export artifact with runtime loading, scheduling, and request execution; TensorRT-LLM’s implementation is a separate project boundary.
- **[Module 56 — AOTInductor Packaging and Native Deployment](<../originals/pytorch-systems-and-deployment-curriculum/modules/56-aotinductor-packaging-and-native-deployment.md#local-source-walk>)** → [pytorch/torch/_inductor/package/package.py:L17-L43](../../OSS/pytorch/torch/_inductor/package/package.py#L17-L43) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_inductor/package/package.py#L17-L43).
  AOTInductor packaging serializes a compiled model and its runtime-facing metadata. Follow package creation and loading to understand what must ship with a native deployment.
- **[Module 06 — Framework Landscape and Interoperability](<../originals/pytorch-systems-and-deployment-curriculum/modules/06-framework-landscape-and-interoperability.md#local-source-walk>)** → [pytorch/torch/export/__init__.py:L55-L81](../../OSS/pytorch/torch/export/__init__.py#L55-L81) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/export/__init__.py#L55-L81).
  The export entry point captures a callable into a portable graph program. Follow the input constraints and returned program object to separate eager execution from captured execution.
- **[Module 62 — PyTorch Ecosystem Capstone](<../originals/pytorch-systems-and-deployment-curriculum/modules/62-pytorch-ecosystem-capstone.md#local-source-walk>)** → [executorch/runtime/executor/method.cpp:L1946-L1972](../../OSS/executorch/runtime/executor/method.cpp#L1946-L1972) · [pinned upstream `48afcd7b824e`](https://github.com/pytorch/executorch/blob/48afcd7b824eb6e1a8e82c5916699c9a0812fa28/runtime/executor/method.cpp#L1946-L1972).
  The runtime method executes a loaded program’s instruction stream. Trace the program-to-runtime handoff and compare it with the PyTorch export artifact from this module.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [GenieX](../oss-repo-guides/GenieX/README.md)
- [SDK plugin registry and loader](../oss-repo-guides/GenieX/components/sdk-plugin-registry-and-loader.md) — explains the 1 source file linked from this page as part of its full component ledger of 2 tracked files.

### [ExecuTorch](../oss-repo-guides/executorch/README.md)
- [Runtime / Executor](../oss-repo-guides/executorch/components/runtime-executor.md) — explains the 1 source file linked from this page as part of its full component ledger of 43 tracked files.

### [llama.cpp](../oss-repo-guides/llama.cpp/README.md)
- [Src Context Decode And Memory](../oss-repo-guides/llama.cpp/components/src-context-decode-and-memory.md) — explains the 1 source file linked from this page as part of its full component ledger of 28 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 084: torch / distributions, export, fft, foreach, more](../oss-repo-guides/pytorch/components/084-torch-distributions-export-fft-foreach-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 296 tracked files.
- [Component 090: torch/_inductor / heuristics, kernel, lookup_table, package, more](../oss-repo-guides/pytorch/components/090-torch-inductor-heuristics-kernel-lookup-table-package-more.md) — explains the 1 source file linked from this page as part of its full component ledger of 157 tracked files.

### [SGLang](../oss-repo-guides/sglang/README.md)
- [KV memory/cache: core](../oss-repo-guides/sglang/components/srt-mem-cache-core.md) — explains the 1 source file linked from this page as part of its full component ledger of 59 tracked files.
- [SRT managers](../oss-repo-guides/sglang/components/srt-managers.md) — explains the 1 source file linked from this page as part of its full component ledger of 70 tracked files.

### [vLLM](../oss-repo-guides/vllm/README.md)
- [Vllm / V1 / Engine](../oss-repo-guides/vllm/components/vllm-v1-engine.md) — explains the 1 source file linked from this page as part of its full component ledger of 15 tracked files.
