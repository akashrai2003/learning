# Week 30: Android NDK, JNI and native execution

Days 204–210 · 17 hours total · 14 technical + 2 career + 1 review hour.

**Weekly output:** On-device native baseline or documented host fallback.

**Prerequisite:** Pass the relevant gates from [week 29](week-29.md); carry unresolved blockers forward explicitly.

The original module/week estimates do **not** add to these hours. Use only the sections and exercises named below. The first local resource is the main reading; other local links are supporting references. Read for 20–30 minutes, then implement. The external entry is an optional next click within that same reading block, not another assignment.

<a id="day-204"></a>

## Day 204 — Device and ABI

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [E15 — Week 15: Android NDK deployment and native diagnostics](../originals/edge-inference-roadmap/weeks/week-15.md); [E01 — Week 01: First C++ programs and an Android baseline](../originals/edge-inference-roadmap/weeks/week-01.md). Focus on device and abi, using the task below to select the relevant subsection.

**External entry:** [Android NDK guide](https://developer.android.com/ndk/guides). See [resource verification notes](../RESOURCES.md).

**Do:** Record an available phone's OS, ABI, real RAM and storage; configure NDK/ADB or document missing hardware.

**Done when:** A small native executable runs on the actual target or host fallback is explicitly labeled.

**Career block:** Recall one coding or debugging pattern relevant to native ownership; write a tiny example. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-204.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-205"></a>

## Day 205 — Cross-build

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [E15 — Week 15: Android NDK deployment and native diagnostics](../originals/edge-inference-roadmap/weeks/week-15.md); [E05 — Week 05: CMake, testing, standard algorithms and checkpoint I/O](../originals/edge-inference-roadmap/weeks/week-05.md). Focus on cross-build, using the task below to select the relevant subsection.

**External entry:** [Android NDK guide](https://developer.android.com/ndk/guides). See [resource verification notes](../RESOURCES.md).

**Do:** Build the smallest native program/library using the target toolchain and existing CMake skills.

**Done when:** Host binaries are not mistaken for target binaries.

**Career block:** Take one next step on an active opportunity; if no search is active, save one role requirement related to native ownership. Use the [career reference](../originals/ai-career-acceleration/guides/job-search.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-205.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-206"></a>

## Day 206 — JNI boundary

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [E16 — Week 16: Kotlin, JNI and a minimal offline application](../originals/edge-inference-roadmap/weeks/week-16.md). Focus on jni boundary, using the task below to select the relevant subsection.

**External entry:** [Android JNI tips](https://developer.android.com/training/articles/perf-jni). See [resource verification notes](../RESOURCES.md).

**Do:** Expose one tiny native operation to a minimal Android UI; learn only the Kotlin lifecycle basics needed.

**Done when:** Check argument errors and native exceptions without leaking references.

**Career block:** Add one verified native ownership observation to an existing case study or resume evidence note. Use the [career reference](../originals/ai-career-acceleration/guides/profile-and-resume.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-206.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-207"></a>

## Day 207 — Native ownership

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [E16 — Week 16: Kotlin, JNI and a minimal offline application](../originals/edge-inference-roadmap/weeks/week-16.md); [P39 — Module 39 — LibTorch and the C++ Frontend](../originals/pytorch-systems-and-deployment-curriculum/modules/39-libtorch-and-cpp-frontend.md). Focus on native ownership, using the task below to select the relevant subsection.

**External entry:** [Android JNI tips](https://developer.android.com/training/articles/perf-jni). See [resource verification notes](../RESOURCES.md).

**Do:** Define who owns model, session and output buffers across JNI and worker threads.

**Done when:** Repeated create/run/destroy leaves no growing owned-state count.

**Career block:** Maintain the single upstream work item or review a relevant test; avoid opening extra scope. Use the [career reference](../originals/ai-career-acceleration/guides/open-source-workflow.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-207.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-208"></a>

## Day 208 — Model baseline

**Time:** 135 min technical + 15 min career = 150 min.

**Read:** [E15 — Week 15: Android NDK deployment and native diagnostics](../originals/edge-inference-roadmap/weeks/week-15.md); [E18 — Week 18: ExecuTorch export, graph lowering and delegation](../originals/edge-inference-roadmap/weeks/week-18.md). Focus on model baseline, using the task below to select the relevant subsection.

**External entry:** [Android NDK guide](https://developer.android.com/ndk/guides). See [resource verification notes](../RESOURCES.md).

**Do:** Run one supported small model through the established native/edge runtime on the device.

**Done when:** Record model, runtime, ABI and first-run versus warm timing.

**Career block:** Explain native ownership aloud in five minutes, then write the hardest follow-up question. Use the [career reference](../originals/ai-career-acceleration/guides/interviews.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-208.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

<a id="day-209"></a>

## Day 209 — Mobile gate

**Time:** 165 min technical + 45 min career + 60 min weekly review = 270 min.

**Read:** [E16 — Week 16: Kotlin, JNI and a minimal offline application](../originals/edge-inference-roadmap/weeks/week-16.md); [E17 — Week 17: Lifecycle, sustained performance and resource policies](../originals/edge-inference-roadmap/weeks/week-17.md). Focus on mobile gate, using the task below to select the relevant subsection.

**External entry:** [Android JNI tips](https://developer.android.com/training/articles/perf-jni). See [resource verification notes](../RESOURCES.md).

**Do:** Demonstrate bounded generation or the small supported model with a cancellation/error path.

**Done when:** If no device exists, produce host parity and a precise unverified-device checklist.

**Career block:** Use this 45-minute block for a mock with debrief or the highest-value active application; use native ownership as evidence. Use the [career reference](../originals/ai-career-acceleration/guides/funnel-and-review.md) only for this scoped action; do not also run its original daily schedule.

**Save:** implementation/test or source-walk evidence plus `notes/day-209.md` in your working lab. Record the actual minutes and evidence path in [daily progress](../trackers/daily-progress.csv).

**60-minute review:** 15 min closed-book recall, 20 min evaluate the weekly gate, 15 min career pipeline/review, 10 min choose the next session. Gate: Explain ABI, JNI lifetime and cross-language error handling. Use the [weekly review template](../templates/WEEKLY_REVIEW.md).

<a id="day-210"></a>

## Day 210 — Rest

No required reading, coding, career tasks or catch-up. If you move the long session here, protect another day off. Do not turn every missed task into weekend debt.

**Week gate:** Explain ABI, JNI lifetime and cross-language error handling.

[Weekly index](../WEEK_INDEX.md) · [Progress](../PROGRESS.md) · [Pacing rules](../STUDY_SYSTEM.md)

<!-- OSS_WEEK_SOURCE_WALK:v1 -->
## Direct code entry points

Use these line-linked source slices with the original readings above. Each theory link opens the matching local source-walk section; the code link opens the repository file directly.
- **[Week 15: Android NDK deployment and native diagnostics](<../originals/edge-inference-roadmap/weeks/week-15.md#local-source-walk>)** → [llama.cpp/examples/llama.android/lib/src/main/cpp/ai_chat.cpp:L40-L66](../../OSS/llama.cpp/examples/llama.android/lib/src/main/cpp/ai_chat.cpp#L40-L66) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/llama.android/lib/src/main/cpp/ai_chat.cpp#L40-L66).
  This JNI bridge connects the Android-facing API to native model execution. Trace string/buffer conversion, error return, and native resource lifetime across the boundary.
- **[Week 01: First C++ programs and an Android baseline](<../originals/edge-inference-roadmap/weeks/week-01.md#local-source-walk>)** → [llama.cpp/ggml/include/ggml.h:L214-L240](../../OSS/llama.cpp/ggml/include/ggml.h#L214-L240) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml.h#L214-L240).
  Start at GGML’s public tensor structure: note how a C API exposes shape, type, and ownership information that a first C++ program will later call into.
- **[Week 05: CMake, testing, standard algorithms and checkpoint I/O](<../originals/edge-inference-roadmap/weeks/week-05.md#local-source-walk>)** → [llama.cpp/CMakeLists.txt:L1-L27](../../OSS/llama.cpp/CMakeLists.txt#L1-L27) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/CMakeLists.txt#L1-L27).
  The top-level build selects GGML backends, examples, and tests. Follow one executable target to its linked libraries, then relate a failing build to the right CMake layer.
- **[Week 16: Kotlin, JNI and a minimal offline application](<../originals/edge-inference-roadmap/weeks/week-16.md#local-source-walk>)** → [llama.cpp/examples/llama.android/lib/src/main/cpp/ai_chat.cpp:L40-L66](../../OSS/llama.cpp/examples/llama.android/lib/src/main/cpp/ai_chat.cpp#L40-L66) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/llama.android/lib/src/main/cpp/ai_chat.cpp#L40-L66).
  Follow one Kotlin/Java call through its JNI symbol into C++; annotate ownership of input strings, native handles, and output buffers.
- **[Module 39 — LibTorch and the C++ Frontend](<../originals/pytorch-systems-and-deployment-curriculum/modules/39-libtorch-and-cpp-frontend.md#local-source-walk>)** → [pytorch/torch/csrc/api/include/torch/nn/module.h:L59-L85](../../OSS/pytorch/torch/csrc/api/include/torch/nn/module.h#L59-L85) · [pinned upstream `ec57b6910b07`](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/api/include/torch/nn/module.h#L59-L85).
  The C++ frontend’s `Module` mirrors recursive parameter, buffer, and child-module ownership. Compare its registration and traversal rules with Python `nn.Module`.
- **[Week 18: ExecuTorch export, graph lowering and delegation](<../originals/edge-inference-roadmap/weeks/week-18.md#local-source-walk>)** → [executorch/exir/program/_program.py:L442-L468](../../OSS/executorch/exir/program/_program.py#L442-L468) · [pinned upstream `48afcd7b824e`](https://github.com/pytorch/executorch/blob/48afcd7b824eb6e1a8e82c5916699c9a0812fa28/exir/program/_program.py#L442-L468).
  `to_executorch` lowers an exported graph into the program consumed by the mobile runtime. Trace graph transformations, serialization, and the runtime method entry point.
- **[Week 17: Lifecycle, sustained performance and resource policies](<../originals/edge-inference-roadmap/weeks/week-17.md#local-source-walk>)** → [GenieX/sdk/plugins/llama_cpp/src/llm.cpp:L161-L187](../../OSS/GenieX/sdk/plugins/llama_cpp/src/llm.cpp#L161-L187) · [pinned upstream `cbc93b313d65`](https://github.com/qualcomm/GenieX/blob/cbc93b313d6524b056d67975b8cc9f1f9977727b/sdk/plugins/llama_cpp/src/llm.cpp#L161-L187).
  The plugin keeps runtime-specific loading and generation behind the shared SDK interface. Inspect how model handles, cancellation, callbacks, and device policy are managed over repeated requests.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

This weekly plan routes both its direct code entries and the source walks of its assigned original readings. Open the component page for the complete related-file explanation, then return to the line-linked reading or code entry above.
[Return to the weekly code entries](#direct-code-entry-points).

### [GenieX](../oss-repo-guides/GenieX/README.md)
- [Llama Plugin Llm Generation](../oss-repo-guides/GenieX/components/llama-plugin-llm-generation.md) — explains the 1 source file linked from this page as part of its full component ledger of 1 tracked file.

### [ExecuTorch](../oss-repo-guides/executorch/README.md)
- [Exir / Program](../oss-repo-guides/executorch/components/exir-program.md) — explains the 1 source file linked from this page as part of its full component ledger of 8 tracked files.

### [llama.cpp](../oss-repo-guides/llama.cpp/README.md)
- [Examples Llama Android](../oss-repo-guides/llama.cpp/components/examples-llama-android.md) — explains the 1 source file linked from this page as part of its full component ledger of 57 tracked files.
- [GGML Public Headers](../oss-repo-guides/llama.cpp/components/ggml-public-headers.md) — explains the 1 source file linked from this page as part of its full component ledger of 22 tracked files.
- [Repository Root And Governance](../oss-repo-guides/llama.cpp/components/repository-root-and-governance.md) — explains the 1 source file linked from this page as part of its full component ledger of 61 tracked files.

### [PyTorch](../oss-repo-guides/pytorch/README.md)
- [Component 092: torch/csrc / direct files, acc, api](../oss-repo-guides/pytorch/components/092-torch-csrc-direct-files-acc-api.md) — explains the 1 source file linked from this page as part of its full component ledger of 296 tracked files.
