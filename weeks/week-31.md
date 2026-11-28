# Week 31: Edge lifecycle, sustained load and optional accelerator survey

Days 211–217 · 17 hours total · 14 technical + 2 career + 1 review hour.

**Weekly output:** Resource-policy tests and device/host comparison.

**Prerequisite:** Pass the relevant gates from [week 30](week-30.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-211"></a>

## Day 211 — Lifecycle

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [E17 — Week 17: Lifecycle, sustained performance and resource policies](../originals/edge-inference-roadmap/weeks/week-17.md). Focus on lifecycle, using the task below to select the relevant subsection.

**External entry:** [Android application fundamentals](https://developer.android.com/guide/components/fundamentals). See [resource verification notes](../RESOURCES.md).

**Do:** Test stop/restart, backgrounding and request cancellation for the minimal app or host service.

**Done when:** Each request gets one terminal outcome and released resources.

**Career block:** Recall one coding or debugging pattern relevant to resource policies; write a tiny example. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-211.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-212"></a>

## Day 212 — Sustained workload

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [E17 — Week 17: Lifecycle, sustained performance and resource policies](../originals/edge-inference-roadmap/weeks/week-17.md); [E14 — Week 14: ARM NEON, threading and measured optimization](../originals/edge-inference-roadmap/weeks/week-14.md). Focus on sustained workload, using the task below to select the relevant subsection.

**External entry:** [Android application fundamentals](https://developer.android.com/guide/components/fundamentals). See [resource verification notes](../RESOURCES.md).

**Do:** Run repeated bounded requests and record latency, memory and available thermal information.

**Done when:** Separate warm-device behavior from a single cool-device result.

**Career block:** Take one next step on an active opportunity; if no search is active, save one role requirement related to resource policies. Use the [career reference](../originals/ai-career-acceleration/guides/job-search.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-212.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-213"></a>

## Day 213 — Backend comparison

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [E20 — Week 20: Backend comparison and inference infrastructure](../originals/edge-inference-roadmap/weeks/week-20.md). Focus on backend comparison, using the task below to select the relevant subsection.

**External entry:** [llama.cpp Snapdragon guide](https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/snapdragon/README.md). See [resource verification notes](../RESOURCES.md).

**Do:** Compare two actually available paths under the same model/input contract, or compare one path with a documented blocked route.

**Done when:** Keep unsupported features explicit rather than filling missing measurements.

**Career block:** Add one verified resource policies observation to an existing case study or resume evidence note. Use the [career reference](../originals/ai-career-acceleration/guides/profile-and-resume.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-213.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-214"></a>

## Day 214 — Vendor constraints

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [E19 — Week 19: Qualcomm NPU deployment and vendor runtime constraints](../originals/edge-inference-roadmap/weeks/week-19.md). Focus on vendor constraints, using the task below to select the relevant subsection.

**External entry:** [Qualcomm Genie LLM tutorial](https://github.com/qualcomm/ai-hub-apps/blob/release/tutorials/llm_on_genie/README.md). See [resource verification notes](../RESOURCES.md).

**Do:** Inspect the Qualcomm/backend guide only if the device is relevant; otherwise write a compatibility survey.

**Done when:** Check SoC, SDK, firmware, model and partition support before claiming NPU execution.

**Career block:** Maintain the single upstream work item or review a relevant test; avoid opening extra scope. Use the [career reference](../originals/ai-career-acceleration/guides/open-source-workflow.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-214.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-215"></a>

## Day 215 — Offline document slice

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [E21 — Week 21: Offline document assistant: retrieval and resource ownership](../originals/edge-inference-roadmap/weeks/week-21.md); [E22 — Week 22: Capstone: memory management, quality and optional multimodality](../originals/edge-inference-roadmap/weeks/week-22.md). Focus on offline document slice, using the task below to select the relevant subsection.

**External entry:** [SQLite documentation](https://www.sqlite.org/docs.html). See [resource verification notes](../RESOURCES.md).

**Do:** Add a tiny public-text corpus with exact retrieval and citations to the existing app/host path.

**Done when:** One answerable and one unanswerable question produce the intended behavior.

**Career block:** Explain resource policies aloud in five minutes, then write the hardest follow-up question. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-215.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-216"></a>

## Day 216 — Edge quality gate

**Time:** 165 min technical + 45 min career + 60 min weekly review = 270 min.

**Read:** [E23 — Week 23: Evaluation, regression testing and sustained application behavior](../originals/edge-inference-roadmap/weeks/week-23.md); [P28 — Module 28 — Evaluation, Quality, and Experiment Tracking](../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md). Focus on edge quality gate, using the task below to select the relevant subsection.

**External entry:** [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness). See [resource verification notes](../RESOURCES.md).

**Do:** Evaluate a small held-out fixture set and test a missing/corrupt model asset.

**Done when:** Label host-precomputed embeddings and the achieved on-device level precisely.

**Career block:** Use this 45-minute block for a mock with debrief or the highest-value active application; use resource policies as evidence. Use the [career reference](../originals/ai-career-acceleration/guides/funnel-and-review.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-216.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Handle cancellation, restart and limited memory without false accelerator claims. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-217"></a>

## Day 217 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Handle cancellation, restart and limited memory without false accelerator claims.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Week 17: Lifecycle, sustained performance and resource policies](<../originals/edge-inference-roadmap/weeks/week-17.md#local-source-walk>)** → [GenieX/sdk/plugins/llama_cpp/src/llm.cpp:L161-L187](../../OSS/GenieX/sdk/plugins/llama_cpp/src/llm.cpp#L161-L187) · [pinned upstream `cbc93b313d65`](https://github.com/qualcomm/GenieX/blob/cbc93b313d6524b056d67975b8cc9f1f9977727b/sdk/plugins/llama_cpp/src/llm.cpp#L161-L187).
  The plugin keeps runtime-specific loading and generation behind the shared SDK interface. Inspect how model handles, cancellation, callbacks, and device policy are managed over repeated requests.
- **[Week 14: ARM NEON, threading and measured optimization](<../originals/edge-inference-roadmap/weeks/week-14.md#local-source-walk>)** → [llama.cpp/ggml/src/ggml-cpu/arch/arm/quants.c:L138-L164](../../OSS/llama.cpp/ggml/src/ggml-cpu/arch/arm/quants.c#L138-L164) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cpu/arch/arm/quants.c#L138-L164).
  This ARM implementation uses architecture-specific vector operations for quantized dot products. Compare its layout assumptions and tail handling with the portable reference path.
- **[Week 20: Backend comparison and inference infrastructure](<../originals/edge-inference-roadmap/weeks/week-20.md#local-source-walk>)** → [GenieX/sdk/src/registry.cpp:L199-L224](../../OSS/GenieX/sdk/src/registry.cpp#L199-L224) · [pinned upstream `cbc93b313d65`](https://github.com/qualcomm/GenieX/blob/cbc93b313d6524b056d67975b8cc9f1f9977727b/sdk/src/registry.cpp#L199-L224).
  The registry selects a backend through a stable SDK interface. Trace registration, capability selection, and instance creation to see how runtime comparison can share one caller contract.
- **[Week 19: Qualcomm NPU deployment and vendor runtime constraints](<../originals/edge-inference-roadmap/weeks/week-19.md#local-source-walk>)** → [executorch/backends/qualcomm/runtime/QnnExecuTorchBackend.cpp:L34-L60](../../OSS/executorch/backends/qualcomm/runtime/QnnExecuTorchBackend.cpp#L34-L60) · [pinned upstream `48afcd7b824e`](https://github.com/pytorch/executorch/blob/48afcd7b824eb6e1a8e82c5916699c9a0812fa28/backends/qualcomm/runtime/QnnExecuTorchBackend.cpp#L34-L60).
  The Qualcomm backend checks runtime availability and initializes delegated execution. Compare export-time support with device-time runtime and SDK requirements.
- **[Week 21: Offline document assistant: retrieval and resource ownership](<../originals/edge-inference-roadmap/weeks/week-21.md#local-source-walk>)** → [GenieX/sdk/model-manager/src/pull.rs:L129-L155](../../OSS/GenieX/sdk/model-manager/src/pull.rs#L129-L155) · [pinned upstream `cbc93b313d65`](https://github.com/qualcomm/GenieX/blob/cbc93b313d6524b056d67975b8cc9f1f9977727b/sdk/model-manager/src/pull.rs#L129-L155).
  The model manager makes downloaded-artifact ownership and resumable transfer explicit. Trace model identity, destination, and failure cleanup before connecting it to offline inference.
- **[Week 22: Capstone: memory management, quality and optional multimodality](<../originals/edge-inference-roadmap/weeks/week-22.md#local-source-walk>)** → [GenieX/sdk/src/vlm.cpp:L110-L136](../../OSS/GenieX/sdk/src/vlm.cpp#L110-L136) · [pinned upstream `cbc93b313d65`](https://github.com/qualcomm/GenieX/blob/cbc93b313d6524b056d67975b8cc9f1f9977727b/sdk/src/vlm.cpp#L110-L136).
  This VLM API separates multimodal request data from backend implementation. Follow how image/text inputs and generated output cross the common interface.
- **[Week 23: Evaluation, regression testing and sustained application behavior](<../originals/edge-inference-roadmap/weeks/week-23.md#local-source-walk>)** → [GenieX/tests/test_llama_cpp.py:L181-L207](../../OSS/GenieX/tests/test_llama_cpp.py#L181-L207) · [pinned upstream `cbc93b313d65`](https://github.com/qualcomm/GenieX/blob/cbc93b313d6524b056d67975b8cc9f1f9977727b/tests/test_llama_cpp.py#L181-L207).
  Read the focused integration test as an executable behavior contract: identify its model fixture, request, assertion, and cleanup. Use the same pattern when reducing a backend bug.
- **[Module 28 — Evaluation, Quality, and Experiment Tracking](<../originals/pytorch-systems-and-deployment-curriculum/modules/28-evaluation-quality-and-experiment-tracking.md#local-source-walk>)** → [pytorch/torch/testing/_comparison.py:L1411-L1437](../../OSS/pytorch/torch/testing/_comparison.py#L1411-L1437) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/testing/_comparison.py#L1411-L1437).
  Evaluation needs an explicit numerical contract. Read the comparison helper to distinguish exact equality from tolerance-based checks and to make failures diagnostic.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [GenieX](../oss-repo-guides/GenieX/README.md)
- [Backend Model Integration Tests](../oss-repo-guides/GenieX/components/backend-model-integration-tests.md) — explains the 2 source files linked from this page as part of its full component ledger of 2 tracked files.
- [Llama Plugin Llm Generation](../oss-repo-guides/GenieX/components/llama-plugin-llm-generation.md) — explains the 1 source file linked from this page as part of its full component ledger of 1 tracked file.
- [Llama Plugin Vlm Generation](../oss-repo-guides/GenieX/components/llama-plugin-vlm-generation.md) — explains the 1 source file linked from this page as part of its full component ledger of 1 tracked file.
- [Model Manager Routing Cache And Transport](../oss-repo-guides/GenieX/components/model-manager-routing-cache-and-transport.md) — explains the 1 source file linked from this page as part of its full component ledger of 16 tracked files.
- [Qairt Plugin Llm Generation](../oss-repo-guides/GenieX/components/qairt-plugin-llm-generation.md) — explains the 1 source file linked from this page as part of its full component ledger of 1 tracked file.
- [Sdk Llm Vlm Dispatch](../oss-repo-guides/GenieX/components/sdk-llm-vlm-dispatch.md) — explains the 1 source file linked from this page as part of its full component ledger of 2 tracked files.
- [SDK plugin registry and loader](../oss-repo-guides/GenieX/components/sdk-plugin-registry-and-loader.md) — explains the 1 source file linked from this page as part of its full component ledger of 2 tracked files.

### [ExecuTorch](../oss-repo-guides/executorch/README.md)
- [Backends / Qualcomm / Runtime](../oss-repo-guides/executorch/components/backends-qualcomm-runtime.md) — explains the 1 source file linked from this page as part of its full component ledger of 118 tracked files.

### [llama.cpp](../oss-repo-guides/llama.cpp/README.md)
- [GGML CPU Backend And Architecture Kernels](../oss-repo-guides/llama.cpp/components/ggml-cpu-backend-and-architecture-kernels.md) — explains the 1 source file linked from this page as part of its full component ledger of 73 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 087: torch / testing, utils](../oss-repo-guides/pytorch/components/087-torch-testing-utils.md) — explains the 1 source file linked from this page as part of its full component ledger of 295 tracked files.
