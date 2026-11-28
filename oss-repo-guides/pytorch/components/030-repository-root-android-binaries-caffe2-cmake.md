# Component 030: repository root / android, binaries, caffe2, cmake

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 237 · **Common types:** `.cmake` 71, `.ptl` 35, `.cc` 30, `.h` 22, `.java` 21, `.txt` 10, `.gradle` 7, `.cpp` 7

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `android`, `android/gradle`, `android/gradle/wrapper`, `android/libs`, `android/pytorch_android`, `android/pytorch_android/host`, `android/pytorch_android/src/androidTest/assets`, `android/pytorch_android/src/androidTest/cpp`, `android/pytorch_android/src/androidTest/java/org/pytorch`, `android/pytorch_android/src/androidTest/java/org/pytorch/suite`, `android/pytorch_android/src/main`, `android/pytorch_android/src/main/cpp`, `android/pytorch_android/src/main/java/org/pytorch`, `android/pytorch_android/src/main/res/values`, `android/pytorch_android_torchvision`, `android/pytorch_android_torchvision/src/androidTest/java/org/pytorch/torchvision`; further path groups are listed below. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Build and repository tooling flow:** Trace the developer or CI entry point to the script/action, then to its configuration, compiler/build invocation, outputs and failure reporting. Build flags and environment assumptions shape which C++/CUDA code is compiled, so follow them into the CMake/Bazel targets and affected test workflow. Treat vendored content, generated files and binary fixtures according to provenance instead of editing them as ordinary handwritten implementation.

**Scope-specific walk:** This group combines Android/mobile build integration, Caffe2 compatibility and CMake support. Trace Gradle/CMake inputs into packaged native libraries and Java/Kotlin bindings, then follow platform tests/assets; distinguish checked-in binaries/vendor material from generated output and use Android docs/tests as contract.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [001](../components/001-github-direct-files-issue-template-actions-auto-pr-triage-more.md), [002](../components/002-github-workflows.md), [029](../components/029-repository-root-ci-claude-ctags-d-devcontainer-more.md), [031](../components/031-repository-root-direct-files-agents.md), [032](../components/032-repository-root-functorch-mypy-plugins-scripts-third-party.md), [078](../components/078-tools-direct-files-alerts-amd-build-autograd-more.md), [079](../components/079-tools-stats-test-testing-torchtlx-more.md) and the matching phase in [repo traversal Phase 0](../README.md#phase-0). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`caffe2/core/timer.h` — class/struct around](<../../../../OSS/pytorch/caffe2/core/timer.h#L13>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/caffe2/core/timer.h#L13)
- [`caffe2/serialize/inline_container_test.cc` — writer()](<../../../../OSS/pytorch/caffe2/serialize/inline_container_test.cc#L23>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/caffe2/serialize/inline_container_test.cc#L23)

## Traversal method

1. Start with this scope's public headers, entry points, schemas, configuration and README files, identified by their path and role hints below.
2. For each source file, record inputs, owned state, side effects, errors and outward dependencies. For each test, identify setup, oracle, assertion and cleanup. For each fixture, find its consumer.
3. Follow each dependency into its owner component guide. Read the entire file when studying; do not infer full behavior from a filename or a symbol list.
4. Mark a file *deep-read* only after reviewing it in full and following its relevant callers/tests. Hints below are generated from full-file AST/declaration/heading/config scans; they are indexes, not claims that every line has been semantically reviewed.

## File-level coverage ledger

<details>
<summary>Expand the complete file list for this component</summary>

| Tracked file | Role hint from full-file scan |
|---|---|
| [`android/.gitignore`](../../../../OSS/pytorch/android/.gitignore) | extensionless text/data; first record: local.properties |
| [`android/README.md`](../../../../OSS/pytorch/android/README.md) | Documentation: Android; Demo applications and tutorials; Publishing; lite interpreter build; opening: Please refer to [meta-pytorch/executorch-examples](https://github.com/meta-pytorch/executorch-examples/tree/… |
| [`android/build.gradle`](../../../../OSS/pytorch/android/build.gradle) | .gradle text/data; first record: allprojects { |
| [`android/common.sh`](../../../../OSS/pytorch/android/common.sh) | .sh text/data; first record: set -eux |
| [`android/gradle.properties`](../../../../OSS/pytorch/android/gradle.properties) | .properties text/data; first record: ABI_FILTERS=armeabi-v7a,arm64-v8a,x86,x86_64 |
| [`android/gradle/android_tasks.gradle`](../../../../OSS/pytorch/android/gradle/android_tasks.gradle) | .gradle text/data; first record: afterEvaluate { project -&gt; |
| [`android/gradle/release.gradle`](../../../../OSS/pytorch/android/gradle/release.gradle) | .gradle text/data; first record: apply from: rootProject.file('gradle/android_tasks.gradle') |
| [`android/gradle/wrapper/gradle-wrapper.jar`](../../../../OSS/pytorch/android/gradle/wrapper/gradle-wrapper.jar) | Binary asset/fixture (.jar, 56,177 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/gradle/wrapper/gradle-wrapper.properties`](../../../../OSS/pytorch/android/gradle/wrapper/gradle-wrapper.properties) | .properties text/data; first record: distributionBase=GRADLE_USER_HOME |
| [`android/gradlew`](../../../../OSS/pytorch/android/gradlew) | extensionless text/data; first record: PRG="$0" |
| [`android/gradlew.bat`](../../../../OSS/pytorch/android/gradlew.bat) | .bat text/data; first record: @if "%DEBUG%" == "" @echo off |
| [`android/libs/fbjni`](../../../../OSS/pytorch/android/libs/fbjni) | Tracked path; file unavailable in this checkout. |
| [`android/pytorch_android/CMakeLists.txt`](../../../../OSS/pytorch/android/pytorch_android/CMakeLists.txt) | Documentation: ---[ Vulkan deps; opening: cmake_minimum_required(VERSION 3.10) option(BUILD_LITE_INTERPRETER "Master flag to build pytorch_jni_lite" ON) message( … |
| [`android/pytorch_android/build.gradle`](../../../../OSS/pytorch/android/pytorch_android/build.gradle) | .gradle text/data; first record: apply plugin: 'com.android.library' |
| [`android/pytorch_android/generate_test_asset.cpp`](../../../../OSS/pytorch/android/pytorch_android/generate_test_asset.cpp) | C/C++ source/header; follow included declarations and callers |
| [`android/pytorch_android/gradle.properties`](../../../../OSS/pytorch/android/pytorch_android/gradle.properties) | .properties text/data; first record: POM_NAME=pytorch_android_lite pytorch android api |
| [`android/pytorch_android/host/build.gradle`](../../../../OSS/pytorch/android/pytorch_android/host/build.gradle) | .gradle text/data; first record: plugins { |
| [`android/pytorch_android/host/gradle.properties`](../../../../OSS/pytorch/android/pytorch_android/host/gradle.properties) | .properties text/data; first record: POM_NAME=pytorch_java_only pytorch java api |
| [`android/pytorch_android/src/androidTest/assets/activation_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/activation_ops.ptl) | Binary asset/fixture (.ptl, 19,637 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/android_api_module.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/android_api_module.ptl) | Binary asset/fixture (.ptl, 11,963 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/blas_lapack_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/blas_lapack_ops.ptl) | Binary asset/fixture (.ptl, 5,198 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/comparison_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/comparison_ops.ptl) | Binary asset/fixture (.ptl, 5,256 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/convolution_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/convolution_ops.ptl) | Binary asset/fixture (.ptl, 67,365 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/distance_function_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/distance_function_ops.ptl) | Binary asset/fixture (.ptl, 2,734 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/dropout_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/dropout_ops.ptl) | Binary asset/fixture (.ptl, 10,298 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/dynamic_quant_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/dynamic_quant_ops.ptl) | Binary asset/fixture (.ptl, 372,264 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/fused_quant_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/fused_quant_ops.ptl) | Binary asset/fixture (.ptl, 103,847 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/general_quant_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/general_quant_ops.ptl) | Binary asset/fixture (.ptl, 44,624 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/linear_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/linear_ops.ptl) | Binary asset/fixture (.ptl, 72,740 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/loss_function_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/loss_function_ops.ptl) | Binary asset/fixture (.ptl, 42,506 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/mobilenet_v2.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/mobilenet_v2.ptl) | Binary asset/fixture (.ptl, 13,918,465 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/nn_utils_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/nn_utils_ops.ptl) | Binary asset/fixture (.ptl, 16,606 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/normalization_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/normalization_ops.ptl) | Binary asset/fixture (.ptl, 61,618 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/other_math_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/other_math_ops.ptl) | Binary asset/fixture (.ptl, 13,392 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/padding_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/padding_ops.ptl) | Binary asset/fixture (.ptl, 32,000 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/pointwise_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/pointwise_ops.ptl) | Binary asset/fixture (.ptl, 23,810 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/pooling_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/pooling_ops.ptl) | Binary asset/fixture (.ptl, 66,812 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/recurrent_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/recurrent_ops.ptl) | Binary asset/fixture (.ptl, 50,040 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/reduction_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/reduction_ops.ptl) | Binary asset/fixture (.ptl, 25,372 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/sampling_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/sampling_ops.ptl) | Binary asset/fixture (.ptl, 4,292 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/shuffle_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/shuffle_ops.ptl) | Binary asset/fixture (.ptl, 3,346 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/sparse_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/sparse_ops.ptl) | Binary asset/fixture (.ptl, 14,578 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/spectral_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/spectral_ops.ptl) | Binary asset/fixture (.ptl, 30,026 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/static_quant_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/static_quant_ops.ptl) | Binary asset/fixture (.ptl, 42,466 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/tensor_creation_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/tensor_creation_ops.ptl) | Binary asset/fixture (.ptl, 7,792 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/tensor_general_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/tensor_general_ops.ptl) | Binary asset/fixture (.ptl, 9,124 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/tensor_indexing_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/tensor_indexing_ops.ptl) | Binary asset/fixture (.ptl, 8,042 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/tensor_typing_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/tensor_typing_ops.ptl) | Binary asset/fixture (.ptl, 3,806 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/tensor_view_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/tensor_view_ops.ptl) | Binary asset/fixture (.ptl, 3,922 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/test.pt`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/test.pt) | Binary asset/fixture (.pt, 9,658 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/torchscript_builtin_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/torchscript_builtin_ops.ptl) | Binary asset/fixture (.ptl, 8,900 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/torchscript_collection_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/torchscript_collection_ops.ptl) | Binary asset/fixture (.ptl, 4,438 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/transformer_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/transformer_ops.ptl) | Binary asset/fixture (.ptl, 344,234 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/assets/vision_function_ops.ptl`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/assets/vision_function_ops.ptl) | Binary asset/fixture (.ptl, 37,144 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`android/pytorch_android/src/androidTest/cpp/pytorch_jni_common_test.cpp`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/cpp/pytorch_jni_common_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`android/pytorch_android/src/androidTest/java/org/pytorch/PytorchHostTests.java`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/java/org/pytorch/PytorchHostTests.java) | .java text/data; first record: package org.pytorch; |
| [`android/pytorch_android/src/androidTest/java/org/pytorch/PytorchInstrumentedTests.java`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/java/org/pytorch/PytorchInstrumentedTests.java) | .java text/data; first record: package org.pytorch; |
| [`android/pytorch_android/src/androidTest/java/org/pytorch/PytorchLiteInstrumentedTests.java`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/java/org/pytorch/PytorchLiteInstrumentedTests.java) | .java text/data; first record: package org.pytorch; |
| [`android/pytorch_android/src/androidTest/java/org/pytorch/PytorchTestBase.java`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/java/org/pytorch/PytorchTestBase.java) | .java text/data; first record: package org.pytorch; |
| [`android/pytorch_android/src/androidTest/java/org/pytorch/suite/PytorchInstrumentedTestSuite.java`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/java/org/pytorch/suite/PytorchInstrumentedTestSuite.java) | .java text/data; first record: package org.pytorch.suite; |
| [`android/pytorch_android/src/androidTest/java/org/pytorch/suite/PytorchLiteInstrumentedTestSuite.java`](../../../../OSS/pytorch/android/pytorch_android/src/androidTest/java/org/pytorch/suite/PytorchLiteInstrumentedTestSuite.java) | .java text/data; first record: package org.pytorch.suite; |
| [`android/pytorch_android/src/main/AndroidManifest.xml`](../../../../OSS/pytorch/android/pytorch_android/src/main/AndroidManifest.xml) | .xml text/data; first record: &lt;manifest package="org.pytorch" /&gt; |
| [`android/pytorch_android/src/main/cpp/cmake_macros.h`](../../../../OSS/pytorch/android/pytorch_android/src/main/cpp/cmake_macros.h) | C/C++ source/header; follow included declarations and callers |
| [`android/pytorch_android/src/main/cpp/cmake_macros.h.in`](../../../../OSS/pytorch/android/pytorch_android/src/main/cpp/cmake_macros.h.in) | Empty or comment-only .in file; retained for build, tooling, or test structure. |
| [`android/pytorch_android/src/main/cpp/pytorch_jni_common.cpp`](../../../../OSS/pytorch/android/pytorch_android/src/main/cpp/pytorch_jni_common.cpp) | C/C++ source/header; notable declarations: JHashMap, TensorHybrid, PyTorchAndroidJni |
| [`android/pytorch_android/src/main/cpp/pytorch_jni_common.h`](../../../../OSS/pytorch/android/pytorch_android/src/main/cpp/pytorch_jni_common.h) | C/C++ source/header; notable declarations: Trace, MemoryReadAdapter, JIValue |
| [`android/pytorch_android/src/main/cpp/pytorch_jni_jit.cpp`](../../../../OSS/pytorch/android/pytorch_android/src/main/cpp/pytorch_jni_jit.cpp) | C/C++ source/header; notable declarations: JITCallGuard, PytorchJni |
| [`android/pytorch_android/src/main/cpp/pytorch_jni_lite.cpp`](../../../../OSS/pytorch/android/pytorch_android/src/main/cpp/pytorch_jni_lite.cpp) | C/C++ source/header; notable declarations: LiteJITCallGuard, PytorchJni |
| [`android/pytorch_android/src/main/java/org/pytorch/DType.java`](../../../../OSS/pytorch/android/pytorch_android/src/main/java/org/pytorch/DType.java) | .java text/data; first record: package org.pytorch; |
| [`android/pytorch_android/src/main/java/org/pytorch/Device.java`](../../../../OSS/pytorch/android/pytorch_android/src/main/java/org/pytorch/Device.java) | .java text/data; first record: package org.pytorch; |
| [`android/pytorch_android/src/main/java/org/pytorch/INativePeer.java`](../../../../OSS/pytorch/android/pytorch_android/src/main/java/org/pytorch/INativePeer.java) | .java text/data; first record: package org.pytorch; |
| [`android/pytorch_android/src/main/java/org/pytorch/IValue.java`](../../../../OSS/pytorch/android/pytorch_android/src/main/java/org/pytorch/IValue.java) | .java text/data; first record: package org.pytorch; |
| [`android/pytorch_android/src/main/java/org/pytorch/LiteModuleLoader.java`](../../../../OSS/pytorch/android/pytorch_android/src/main/java/org/pytorch/LiteModuleLoader.java) | .java text/data; first record: package org.pytorch; |
| [`android/pytorch_android/src/main/java/org/pytorch/LiteNativePeer.java`](../../../../OSS/pytorch/android/pytorch_android/src/main/java/org/pytorch/LiteNativePeer.java) | .java text/data; first record: package org.pytorch; |
| [`android/pytorch_android/src/main/java/org/pytorch/MemoryFormat.java`](../../../../OSS/pytorch/android/pytorch_android/src/main/java/org/pytorch/MemoryFormat.java) | .java text/data; first record: package org.pytorch; |
| [`android/pytorch_android/src/main/java/org/pytorch/Module.java`](../../../../OSS/pytorch/android/pytorch_android/src/main/java/org/pytorch/Module.java) | .java text/data; first record: package org.pytorch; |
| [`android/pytorch_android/src/main/java/org/pytorch/NativePeer.java`](../../../../OSS/pytorch/android/pytorch_android/src/main/java/org/pytorch/NativePeer.java) | .java text/data; first record: package org.pytorch; |
| [`android/pytorch_android/src/main/java/org/pytorch/PyTorchAndroid.java`](../../../../OSS/pytorch/android/pytorch_android/src/main/java/org/pytorch/PyTorchAndroid.java) | .java text/data; first record: package org.pytorch; |
| [`android/pytorch_android/src/main/java/org/pytorch/PyTorchCodegenLoader.java`](../../../../OSS/pytorch/android/pytorch_android/src/main/java/org/pytorch/PyTorchCodegenLoader.java) | .java text/data; first record: package org.pytorch; |
| [`android/pytorch_android/src/main/java/org/pytorch/Tensor.java`](../../../../OSS/pytorch/android/pytorch_android/src/main/java/org/pytorch/Tensor.java) | .java text/data; first record: package org.pytorch; |
| [`android/pytorch_android/src/main/res/values/strings.xml`](../../../../OSS/pytorch/android/pytorch_android/src/main/res/values/strings.xml) | .xml text/data; first record: &lt;resources&gt; |
| [`android/pytorch_android/test_asset.jit`](../../../../OSS/pytorch/android/pytorch_android/test_asset.jit) | .jit text/data; first record: def forward(self, input): |
| [`android/pytorch_android_torchvision/CMakeLists.txt`](../../../../OSS/pytorch/android/pytorch_android_torchvision/CMakeLists.txt) | Documentation; opening: cmake_minimum_required(VERSION 3.10) project(pytorch_vision_jni CXX) set(CMAKE_CXX_STANDARD 20 CACHE STRING "The C++ sta… |
| [`android/pytorch_android_torchvision/build.gradle`](../../../../OSS/pytorch/android/pytorch_android_torchvision/build.gradle) | .gradle text/data; first record: apply plugin: 'com.android.library' |
| [`android/pytorch_android_torchvision/gradle.properties`](../../../../OSS/pytorch/android/pytorch_android_torchvision/gradle.properties) | .properties text/data; first record: POM_NAME=pytorch_android_torchvision_lite |
| [`android/pytorch_android_torchvision/src/androidTest/java/org/pytorch/torchvision/TorchVisionInstrumentedTests.java`](../../../../OSS/pytorch/android/pytorch_android_torchvision/src/androidTest/java/org/pytorch/torchvision/TorchVisionInstrumentedTests.java) | .java text/data; first record: package org.pytorch.torchvision; |
| [`android/pytorch_android_torchvision/src/androidTest/java/org/pytorch/torchvision/suite/TorchVisionInstrumentedTestSuite.java`](../../../../OSS/pytorch/android/pytorch_android_torchvision/src/androidTest/java/org/pytorch/torchvision/suite/TorchVisionInstrumentedTestSuite.java) | .java text/data; first record: package org.pytorch.torchvision.suite; |
| [`android/pytorch_android_torchvision/src/main/AndroidManifest.xml`](../../../../OSS/pytorch/android/pytorch_android_torchvision/src/main/AndroidManifest.xml) | .xml text/data; first record: &lt;manifest package="org.pytorch.torchvision" /&gt; |
| [`android/pytorch_android_torchvision/src/main/cpp/pytorch_vision_jni.cpp`](../../../../OSS/pytorch/android/pytorch_android_torchvision/src/main/cpp/pytorch_vision_jni.cpp) | C/C++ source/header; follow included declarations and callers |
| [`android/pytorch_android_torchvision/src/main/java/org/pytorch/torchvision/TensorImageUtils.java`](../../../../OSS/pytorch/android/pytorch_android_torchvision/src/main/java/org/pytorch/torchvision/TensorImageUtils.java) | .java text/data; first record: package org.pytorch.torchvision; |
| [`android/pytorch_android_torchvision/src/main/res/values/strings.xml`](../../../../OSS/pytorch/android/pytorch_android_torchvision/src/main/res/values/strings.xml) | .xml text/data; first record: &lt;resources&gt; |
| [`android/run_tests.sh`](../../../../OSS/pytorch/android/run_tests.sh) | .sh text/data; first record: set -eux |
| [`android/settings.gradle`](../../../../OSS/pytorch/android/settings.gradle) | .gradle text/data; first record: include ':app', ':pytorch_android', ':pytorch_android_torchvision', ':pytorch_host', ':test_app' |
| [`binaries/CMakeLists.txt`](../../../../OSS/pytorch/binaries/CMakeLists.txt) | Documentation; opening: caffe2_binary_target("parallel_info.cc") target_include_directories(parallel_info PUBLIC ${CMAKE_BINARY_DIR}/aten/src) #… |
| [`binaries/aot_model_compiler.cc`](../../../../OSS/pytorch/binaries/aot_model_compiler.cc) | C/C++ source/header; follow included declarations and callers |
| [`binaries/at_launch_benchmark.cc`](../../../../OSS/pytorch/binaries/at_launch_benchmark.cc) | C/C++ source/header; follow included declarations and callers |
| [`binaries/compare_models_torch.cc`](../../../../OSS/pytorch/binaries/compare_models_torch.cc) | C/C++ source/header; follow included declarations and callers |
| [`binaries/core_overhead_benchmark.cc`](../../../../OSS/pytorch/binaries/core_overhead_benchmark.cc) | C/C++ source/header; follow included declarations and callers |
| [`binaries/dump_operator_names.cc`](../../../../OSS/pytorch/binaries/dump_operator_names.cc) | C/C++ source/header; follow included declarations and callers |
| [`binaries/lite_interpreter_model_load.cc`](../../../../OSS/pytorch/binaries/lite_interpreter_model_load.cc) | C/C++ source/header; follow included declarations and callers |
| [`binaries/load_benchmark_torch.cc`](../../../../OSS/pytorch/binaries/load_benchmark_torch.cc) | C/C++ source/header; follow included declarations and callers |
| [`binaries/optimize_for_mobile.cc`](../../../../OSS/pytorch/binaries/optimize_for_mobile.cc) | C/C++ source/header; follow included declarations and callers |
| [`binaries/parallel_info.cc`](../../../../OSS/pytorch/binaries/parallel_info.cc) | C/C++ source/header; follow included declarations and callers |
| [`binaries/record_function_benchmark.cc`](../../../../OSS/pytorch/binaries/record_function_benchmark.cc) | C/C++ source/header; follow included declarations and callers |
| [`binaries/speed_benchmark_torch.cc`](../../../../OSS/pytorch/binaries/speed_benchmark_torch.cc) | C/C++ source/header; notable declarations: Runner, vkRunner |
| [`caffe2/.clang-format`](../../../../OSS/pytorch/caffe2/.clang-format) | extensionless text/data; first record: --- |
| [`caffe2/CMakeLists.txt`](../../../../OSS/pytorch/caffe2/CMakeLists.txt) | Documentation: CMake build instrumentation wraps all custom commands with ctest; --instrument. ATen codegen custom_command in this directory generates; a long command that causes ctest to fail with "Argument li… |
| [`caffe2/core/CMakeLists.txt`](../../../../OSS/pytorch/caffe2/core/CMakeLists.txt) | Documentation; opening: list(APPEND Caffe2_CPU_SRCS "${CMAKE_CURRENT_SOURCE_DIR}/common.cc" ) set(Caffe2_CPU_SRCS ${Caffe2_CPU_SRCS} PARENT_SCOP… |
| [`caffe2/core/common.cc`](../../../../OSS/pytorch/caffe2/core/common.cc) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/core/common.h`](../../../../OSS/pytorch/caffe2/core/common.h) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/core/macros.h.in`](../../../../OSS/pytorch/caffe2/core/macros.h.in) | .in text/data; first record: {"TORCH_VERSION", "${TORCH_VERSION}"}, \ |
| [`caffe2/core/timer.h`](../../../../OSS/pytorch/caffe2/core/timer.h) | C/C++ source/header; notable declarations: Timer |
| [`caffe2/perfkernels/CMakeLists.txt`](../../../../OSS/pytorch/caffe2/perfkernels/CMakeLists.txt) | Documentation: ---[ CPU files.; exclude avx, avx2, avx512, and sve srcs from common_srcs; We will always build common srcs.; We will only build the perf kernel files if the compiler supports avx2; opening: if(M… |
| [`caffe2/perfkernels/common.h`](../../../../OSS/pytorch/caffe2/perfkernels/common.h) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/perfkernels/common_avx.cc`](../../../../OSS/pytorch/caffe2/perfkernels/common_avx.cc) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/perfkernels/common_avx2.cc`](../../../../OSS/pytorch/caffe2/perfkernels/common_avx2.cc) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/perfkernels/common_sve.cc`](../../../../OSS/pytorch/caffe2/perfkernels/common_sve.cc) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/perfkernels/embedding_lookup_idx.cc`](../../../../OSS/pytorch/caffe2/perfkernels/embedding_lookup_idx.cc) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/perfkernels/embedding_lookup_idx.h`](../../../../OSS/pytorch/caffe2/perfkernels/embedding_lookup_idx.h) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/perfkernels/embedding_lookup_idx_avx2.cc`](../../../../OSS/pytorch/caffe2/perfkernels/embedding_lookup_idx_avx2.cc) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/perfkernels/embedding_lookup_idx_sve.cc`](../../../../OSS/pytorch/caffe2/perfkernels/embedding_lookup_idx_sve.cc) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/perfkernels/hp_emblookup_codegen.py`](../../../../OSS/pytorch/caffe2/perfkernels/hp_emblookup_codegen.py) | Python module; top-level: sizeof, unroll, generic, parser, opts, options, code |
| [`caffe2/perfkernels/sve_emblookup_codegen.py`](../../../../OSS/pytorch/caffe2/perfkernels/sve_emblookup_codegen.py) | Python module; top-level: unroll, main |
| [`caffe2/serialize/CMakeLists.txt`](../../../../OSS/pytorch/caffe2/serialize/CMakeLists.txt) | Documentation; opening: file(GLOB tmp CONFIGURE_DEPENDS *_test.cc) |
| [`caffe2/serialize/crc.cc`](../../../../OSS/pytorch/caffe2/serialize/crc.cc) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/serialize/crc_alt.h`](../../../../OSS/pytorch/caffe2/serialize/crc_alt.h) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/serialize/file_adapter.cc`](../../../../OSS/pytorch/caffe2/serialize/file_adapter.cc) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/serialize/file_adapter.h`](../../../../OSS/pytorch/caffe2/serialize/file_adapter.h) | C/C++ source/header; notable declarations: TORCH_API, RAIIFile |
| [`caffe2/serialize/in_memory_adapter.h`](../../../../OSS/pytorch/caffe2/serialize/in_memory_adapter.h) | C/C++ source/header; notable declarations: MemoryReadAdapter |
| [`caffe2/serialize/inline_container.cc`](../../../../OSS/pytorch/caffe2/serialize/inline_container.cc) | C/C++ source/header; notable declarations: MzZipReaderIterWrapper, stat, Finalizer |
| [`caffe2/serialize/inline_container.h`](../../../../OSS/pytorch/caffe2/serialize/inline_container.h) | C/C++ source/header; notable declarations: MzZipReaderIterWrapper, TORCH_API |
| [`caffe2/serialize/inline_container_test.cc`](../../../../OSS/pytorch/caffe2/serialize/inline_container_test.cc) | C/C++ source/header; notable declarations: TestAllocator, ChunkRecordIteratorTest |
| [`caffe2/serialize/istream_adapter.cc`](../../../../OSS/pytorch/caffe2/serialize/istream_adapter.cc) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/serialize/istream_adapter.h`](../../../../OSS/pytorch/caffe2/serialize/istream_adapter.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`caffe2/serialize/read_adapter_interface.cc`](../../../../OSS/pytorch/caffe2/serialize/read_adapter_interface.cc) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/serialize/read_adapter_interface.h`](../../../../OSS/pytorch/caffe2/serialize/read_adapter_interface.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`caffe2/serialize/versions.h`](../../../../OSS/pytorch/caffe2/serialize/versions.h) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/utils/CMakeLists.txt`](../../../../OSS/pytorch/caffe2/utils/CMakeLists.txt) | Documentation; opening: list(APPEND Caffe2_CPU_SRCS utils/string_utils.cc utils/threadpool/ThreadPool.cc ) |
| [`caffe2/utils/fixed_divisor.h`](../../../../OSS/pytorch/caffe2/utils/fixed_divisor.h) | C/C++ source/header; notable declarations: FixedDivisor |
| [`caffe2/utils/proto_wrap.cc`](../../../../OSS/pytorch/caffe2/utils/proto_wrap.cc) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/utils/proto_wrap.h`](../../../../OSS/pytorch/caffe2/utils/proto_wrap.h) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/utils/string_utils.cc`](../../../../OSS/pytorch/caffe2/utils/string_utils.cc) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/utils/string_utils.h`](../../../../OSS/pytorch/caffe2/utils/string_utils.h) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/utils/threadpool/ThreadPool.cc`](../../../../OSS/pytorch/caffe2/utils/threadpool/ThreadPool.cc) | C/C++ source/header; notable declarations: ThreadPoolImpl, FnTask |
| [`caffe2/utils/threadpool/ThreadPool.h`](../../../../OSS/pytorch/caffe2/utils/threadpool/ThreadPool.h) | C/C++ source/header; notable declarations: Task, WorkersPool, TORCH_API |
| [`caffe2/utils/threadpool/ThreadPoolCommon.h`](../../../../OSS/pytorch/caffe2/utils/threadpool/ThreadPoolCommon.h) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/utils/threadpool/WorkersPool.h`](../../../../OSS/pytorch/caffe2/utils/threadpool/WorkersPool.h) | C/C++ source/header; notable declarations: AllocAligned, AlignedDeleter, MakeAligned, BlockingCounter, Task, alignas, State, WorkersPool |
| [`caffe2/utils/threadpool/pthreadpool-cpp.cc`](../../../../OSS/pytorch/caffe2/utils/threadpool/pthreadpool-cpp.cc) | C/C++ source/header; notable declarations: Context |
| [`caffe2/utils/threadpool/pthreadpool-cpp.h`](../../../../OSS/pytorch/caffe2/utils/threadpool/pthreadpool-cpp.h) | C/C++ source/header; notable declarations: PThreadPool |
| [`caffe2/utils/threadpool/pthreadpool.cc`](../../../../OSS/pytorch/caffe2/utils/threadpool/pthreadpool.cc) | C/C++ source/header; notable declarations: compute_1d_tiled_context, compute_2d_context, compute_2d_tiled_context, compute_3d_tiled_context, compute_4d_tiled_context |
| [`caffe2/utils/threadpool/pthreadpool.h`](../../../../OSS/pytorch/caffe2/utils/threadpool/pthreadpool.h) | C/C++ source/header; notable declarations: WithCastToNewThreadPool |
| [`caffe2/utils/threadpool/pthreadpool_impl.cc`](../../../../OSS/pytorch/caffe2/utils/threadpool/pthreadpool_impl.cc) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/utils/threadpool/thread_pool_guard.cpp`](../../../../OSS/pytorch/caffe2/utils/threadpool/thread_pool_guard.cpp) | C/C++ source/header; follow included declarations and callers |
| [`caffe2/utils/threadpool/thread_pool_guard.h`](../../../../OSS/pytorch/caffe2/utils/threadpool/thread_pool_guard.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`cmake/Allowlist.cmake`](../../../../OSS/pytorch/cmake/Allowlist.cmake) | Build/configuration source; key forms: __caffe2_allowlist_included, CAFFE2_ALLOWLISTED_FILES, caffe2_do_allowlist, _tmp |
| [`cmake/BLAS_ABI.cmake`](../../../../OSS/pytorch/cmake/BLAS_ABI.cmake) | Build/configuration source; controls build or generated targets |
| [`cmake/BuildVariables.cmake`](../../../../OSS/pytorch/cmake/BuildVariables.cmake) | Build/configuration source; key forms: Caffe2_CPU_SRCS, Caffe2_GPU_SRCS, Caffe2_CPU_TEST_SRCS, Caffe2_GPU_TEST_SRCS, Caffe2_CPU_INCLUDE, Caffe2_GPU_INCLUDE, Caffe2_DEPENDENCY_LIBS, Caffe2_CUDA_DEPENDENCY_LIBS |
| [`cmake/Caffe2Config.cmake.in`](../../../../OSS/pytorch/cmake/Caffe2Config.cmake.in) | .in text/data; first record: include("${CMAKE_CURRENT_LIST_DIR}/public/utils.cmake") |
| [`cmake/CheckMetal40Shaders.cmake`](../../../../OSS/pytorch/cmake/CheckMetal40Shaders.cmake) | Build/configuration source; controls build or generated targets |
| [`cmake/Codegen.cmake`](../../../../OSS/pytorch/cmake/Codegen.cmake) | Build/configuration source; key forms: filter_list, filter_list_exclude, OPT_FLAG, _source_files_properties, _BUILD_FOR_ADDITIONAL_ARCHS, _file_compile_flags, GEN_ROCM_FLAG, GEN_MPS_FLAG |
| [`cmake/DebugHelper.cmake`](../../../../OSS/pytorch/cmake/DebugHelper.cmake) | Build/configuration source; key forms: print_target_properties |
| [`cmake/Dependencies.cmake`](../../../../OSS/pytorch/cmake/Dependencies.cmake) | Build/configuration source; key forms: CMAKE_MACOSX_RPATH, _rpath_portable_origin, CMAKE_SKIP_BUILD_RPATH, CMAKE_BUILD_WITH_INSTALL_RPATH, CMAKE_INSTALL_RPATH, CMAKE_INSTALL_RPATH_USE_LINK_PATH, UBSAN_FLAG, CAF… |
| [`cmake/EnvVarForwarding.cmake`](../../../../OSS/pytorch/cmake/EnvVarForwarding.cmake) | Build/configuration source; key forms: _ENV_PASSTHROUGH, _ENV_ALIASES, ENVFWD_EFFECTIVE_FILE, _envfwd_note, _seen, ENVFWD_FORWARDED_NAMES, _envfwd_write_effective, _names |
| [`cmake/External/aotriton.cmake`](../../../../OSS/pytorch/cmake/External/aotriton.cmake) | Build/configuration source; key forms: __AOTRITON_INCLUDED, __AOTRITON_EXTERN_PREFIX, __AOTRITON_WIN32_PATCH_DIR, __AOTRITON_INSTALL_DIR, __caffe2_aotriton, __AOTRITON_VER, __AOTRITON_BUILD_VARIANTS, __AOTRITON… |
| [`cmake/External/nccl.cmake`](../../../../OSS/pytorch/cmake/External/nccl.cmake) | Build/configuration source; key forms: __NCCL_INCLUDED, __caffe2_nccl, MAX_JOBS, MAKE_COMMAND, __NCCL_BUILD_DIR, __NCCL_LIBRARY_DEP, NCCL_LIBRARIES, NCCL_FOUND |
| [`cmake/External/nccl_ep.cmake`](../../../../OSS/pytorch/cmake/External/nccl_ep.cmake) | Build/configuration source; key forms: __NCCL_EP_INCLUDED, TORCH_CUDA_ARCH_LIST, __NCCL_EP_ARCHS, __NCCL_EP_ARCH_ARG, __NCCL_EP_SOURCE_DIR, __NCCL_BUILD_DIR, __NCCL_EP_LIB, __NCCL_EP_DEPENDS |
| [`cmake/External/nccl_ep_build/CMakeLists.txt`](../../../../OSS/pytorch/cmake/External/nccl_ep_build/CMakeLists.txt) | Documentation: Driver project that builds nccl-extensions/nccl_ep against a prebuilt NCCL; (the Makefile-built tree in NCCL_HOME). nccl_ep is written to be; add_subdirectory'd, so it has no project()/languages … |
| [`cmake/External/rccl.cmake`](../../../../OSS/pytorch/cmake/External/rccl.cmake) | Build/configuration source; key forms: __NCCL_INCLUDED, __caffe2_nccl, CMAKE_TRY_COMPILE_TARGET_TYPE, rccl_device_header_test |
| [`cmake/External/ucc.cmake`](../../../../OSS/pytorch/cmake/External/ucc.cmake) | Build/configuration source; key forms: __UCC_INCLUDED, __caffe2_ucc |
| [`cmake/FileMirroring.cmake`](../../../../OSS/pytorch/cmake/FileMirroring.cmake) | Build/configuration source; key forms: _cutedsl_rel_path, _cutedsl_src, _cutedsl_dest |
| [`cmake/FlatBuffers.cmake`](../../../../OSS/pytorch/cmake/FlatBuffers.cmake) | Build/configuration source; key forms: FlatBuffers_Include, flatbuffers |
| [`cmake/IncludeSource.cpp.in`](../../../../OSS/pytorch/cmake/IncludeSource.cpp.in) | Empty or comment-only .in file; retained for build, tooling, or test structure. |
| [`cmake/Metal.cmake`](../../../../OSS/pytorch/cmake/Metal.cmake) | Build/configuration source; key forms: METAL_CFLAGS, metal_to_air, air_to_metallib, _OBJECTS, metal_to_metallib_h, BFLOAT_METAL_CODE, METAL_40_PROBE_CODE, CAN_COMPILE_METAL |
| [`cmake/MiscCheck.cmake`](../../../../OSS/pytorch/cmake/MiscCheck.cmake) | Build/configuration source; key forms: CAFFE2_PERF_WITH_AVX, CAFFE2_PERF_WITH_AVX2, CAFFE2_VISIBILITY_FLAG, CMAKE_CXX_FLAGS, CMAKE_SHARED_LINKER_FLAGS, CMAKE_EXE_LINKER_FLAGS, CAFFE2_BUILD_SHARED_LIBS |
| [`cmake/Modules/FindACL.cmake`](../../../../OSS/pytorch/cmake/Modules/FindACL.cmake) | Build/configuration source; controls build or generated targets |
| [`cmake/Modules/FindAPL.cmake`](../../../../OSS/pytorch/cmake/Modules/FindAPL.cmake) | Build/configuration source; key forms: APL_LIBRARIES, APL_DLLS |
| [`cmake/Modules/FindARM.cmake`](../../../../OSS/pytorch/cmake/Modules/FindARM.cmake) | Build/configuration source; key forms: CXX_SVE_FOUND |
| [`cmake/Modules/FindAVX.cmake`](../../../../OSS/pytorch/cmake/Modules/FindAVX.cmake) | Build/configuration source; controls build or generated targets |
| [`cmake/Modules/FindAtlas.cmake`](../../../../OSS/pytorch/cmake/Modules/FindAtlas.cmake) | Build/configuration source; key forms: Atlas_INCLUDE_SEARCH_PATHS, Atlas_LIB_SEARCH_PATHS, LOOKED_FOR, Atlas_INCLUDE_DIR, Atlas_LIBRARIES |
| [`cmake/Modules/FindBLAS.cmake`](../../../../OSS/pytorch/cmake/Modules/FindBLAS.cmake) | Build/configuration source; key forms: __list, _libraries_work, _combined_name, CMAKE_REQUIRED_LIBRARIES, BLAS_INFO, BLAS_IS_ACCELERATE, GENERIC_BLAS, BLAS_FOUND |
| [`cmake/Modules/FindBLIS.cmake`](../../../../OSS/pytorch/cmake/Modules/FindBLIS.cmake) | Build/configuration source; controls build or generated targets |
| [`cmake/Modules/FindCUB.cmake`](../../../../OSS/pytorch/cmake/Modules/FindCUB.cmake) | Build/configuration source; key forms: CUB_INCLUDE_DIRS |
| [`cmake/Modules/FindCUDAToolkit.cmake`](../../../../OSS/pytorch/cmake/Modules/FindCUDAToolkit.cmake) | Build/configuration source; key forms: CUDAToolkit_ROOT_DIR, CUDAToolkit_LIBRARY_ROOT, CUDAToolkit_VERSION, CUDAToolkit_VERSION_MAJOR, CUDAToolkit_VERSION_MINOR, CUDAToolkit_VERSION_PATCH, _CUDAToolkit_find_roo… |
| [`cmake/Modules/FindCUDSS.cmake`](../../../../OSS/pytorch/cmake/Modules/FindCUDSS.cmake) | Build/configuration source; key forms: CUDSS_ROOT, CUDSS_INCLUDE_DIR, CUDSS_LIBRARY, CUDSS_LIBRARY_NAME, CUDSS_VERSION |
| [`cmake/Modules/FindCUSPARSELT.cmake`](../../../../OSS/pytorch/cmake/Modules/FindCUSPARSELT.cmake) | Build/configuration source; key forms: CUSPARSELT_ROOT, CUSPARSELT_INCLUDE_DIR, CUSPARSELT_LIBRARY, CUSPARSELT_LIBRARY_NAME, CUSPARSELT_VERSION |
| [`cmake/Modules/FindFlexiBLAS.cmake`](../../../../OSS/pytorch/cmake/Modules/FindFlexiBLAS.cmake) | Build/configuration source; controls build or generated targets |
| [`cmake/Modules/FindGloo.cmake`](../../../../OSS/pytorch/cmake/Modules/FindGloo.cmake) | Build/configuration source; key forms: Gloo_INCLUDE_DIRS |
| [`cmake/Modules/FindITT.cmake`](../../../../OSS/pytorch/cmake/Modules/FindITT.cmake) | Build/configuration source; controls build or generated targets |
| [`cmake/Modules/FindLAPACK.cmake`](../../../../OSS/pytorch/cmake/Modules/FindLAPACK.cmake) | Build/configuration source; key forms: Check_Lapack_Libraries, _libraries_work, _combined_name, CMAKE_REQUIRED_LIBRARIES, OPEN_LAPACK_WORKS, APL_LAPACK_WORKS, LAPACK_FOUND |
| [`cmake/Modules/FindMAGMA.cmake`](../../../../OSS/pytorch/cmake/Modules/FindMAGMA.cmake) | Build/configuration source; key forms: torch, _property |
| [`cmake/Modules/FindMKL.cmake`](../../../../OSS/pytorch/cmake/Modules/FindMKL.cmake) | Build/configuration source; key forms: _str_list, CMAKE_REQUIRED_LIBRARIES |
| [`cmake/Modules/FindMKLDNN.cmake`](../../../../OSS/pytorch/cmake/Modules/FindMKLDNN.cmake) | Build/configuration source; key forms: DNNL_HOST_COMPILER, DNNL_C_COMPILER, SYCL_CXX_DRIVER, DNNL_LIB_NAME, _xpu_mkldnn_prefix, _xpu_mkldnn_src_dir, _xpu_mkldnn_build_dir, _xpu_mkldnn_lib |
| [`cmake/Modules/FindNCCL.cmake`](../../../../OSS/pytorch/cmake/Modules/FindNCCL.cmake) | Build/configuration source; key forms: NCCL_INCLUDE_DIR, NCCL_LIB_DIR, NCCL_VERSION, CMAKE_FIND_LIBRARY_SUFFIXES, NCCL_HEADER_FILE, OLD_CMAKE_REQUIRED_INCLUDES, CMAKE_REQUIRED_INCLUDES |
| [`cmake/Modules/FindNuma.cmake`](../../../../OSS/pytorch/cmake/Modules/FindNuma.cmake) | Build/configuration source; controls build or generated targets |
| [`cmake/Modules/FindOpenBLAS.cmake`](../../../../OSS/pytorch/cmake/Modules/FindOpenBLAS.cmake) | Build/configuration source; key forms: OPENBLAS_USES_LIBGOMP |
| [`cmake/Modules/FindOpenMP.cmake`](../../../../OSS/pytorch/cmake/Modules/FindOpenMP.cmake) | Build/configuration source; key forms: OpenMP_PREFIX, _OPENMP_FLAG_CANDIDATES, OMP_FLAG_GNU, OMP_FLAG_Clang, OMP_FLAG_AppleClang, OMP_FLAG_HP, OMP_FLAG_Intel, OMP_FLAG_MIPSpro |
| [`cmake/Modules/FindSYCLToolkit.cmake`](../../../../OSS/pytorch/cmake/Modules/FindSYCLToolkit.cmake) | Build/configuration source; key forms: parse_dpclang_version, parse_icx_compiler_version, map_dpclang_version_to_icx, SYCL_FOUND, SYCL_REASON_FAILURE, SYCL_NOT_FOUND_MESSAGE, SYCL_INCLUDE_DIR, SYCL_LIBRARY_DIR |
| [`cmake/Modules/FindSanitizer.cmake`](../../../../OSS/pytorch/cmake/Modules/FindSanitizer.cmake) | Build/configuration source; key forms: UBSAN_FLAGS, _source_code, CMAKE_REQUIRED_FLAGS, CMAKE_REQUIRED_LINK_OPTIONS, _asan_rpath_flag, CMAKE_REQUIRED_QUIET, _run_res, Sanitizer |
| [`cmake/Modules/FindVSX.cmake`](../../../../OSS/pytorch/cmake/Modules/FindVSX.cmake) | Build/configuration source; controls build or generated targets |
| [`cmake/Modules/FindZVECTOR.cmake`](../../../../OSS/pytorch/cmake/Modules/FindZVECTOR.cmake) | Build/configuration source; key forms: CXX_ZVECTOR_FOUND |
| [`cmake/Modules/Findpybind11.cmake`](../../../../OSS/pytorch/cmake/Modules/Findpybind11.cmake) | Build/configuration source; key forms: pybind11_INCLUDE_DIRS |
| [`cmake/Modules/FindvecLib.cmake`](../../../../OSS/pytorch/cmake/Modules/FindvecLib.cmake) | Build/configuration source; key forms: __veclib_include_suffix, vecLib_LINKER_LIBS |
| [`cmake/Modules/README.md`](../../../../OSS/pytorch/cmake/Modules/README.md) | Documentation: [`FindOpenMP.cmake`](./FindOpenMP.cmake); opening: This folder contains various custom cmake modules for finding libraries and packages. Details about some of them are lis… |
| [`cmake/Modules_CUDA_fix/FindCUDA.cmake`](../../../../OSS/pytorch/cmake/Modules_CUDA_fix/FindCUDA.cmake) | Build/configuration source; key forms: UPSTREAM_FIND_CUDA_DIR |
| [`cmake/Modules_CUDA_fix/FindCUDNN.cmake`](../../../../OSS/pytorch/cmake/Modules_CUDA_fix/FindCUDNN.cmake) | Build/configuration source; key forms: CUDNN_ROOT, CUDNN_INCLUDE_DIR, CUDNN_STATIC, CUDNN_LIBNAME, CUDNN_LIBRARY, CUDNN_VERSION |
| [`cmake/Modules_CUDA_fix/README.md`](../../../../OSS/pytorch/cmake/Modules_CUDA_fix/README.md) | Documentation; opening: This `./upstream` subfolder contains fixes for `FindCUDA` that are introduced in later versions of cmake but cause gener… |
| [`cmake/Modules_CUDA_fix/upstream/CMakeInitializeConfigs.cmake`](../../../../OSS/pytorch/cmake/Modules_CUDA_fix/upstream/CMakeInitializeConfigs.cmake) | Build/configuration source; key forms: cmake_initialize_per_config_variable, _CONFIGS, CMAKE_BUILD_TYPE |
| [`cmake/Modules_CUDA_fix/upstream/FindCUDA.cmake`](../../../../OSS/pytorch/cmake/Modules_CUDA_fix/upstream/FindCUDA.cmake) | Build/configuration source; key forms: CUDA_FIND_HELPER_FILE, _full_name, CUDA_, error_message, CUDA_INCLUDE_NVCC_DEPENDENCIES, CUDA_NVCC_DEPEND, CUDA_NVCC_DEPEND_REGENERATE, CUDA_64_BIT_DEVICE_CODE_DEFAULT |
| [`cmake/Modules_CUDA_fix/upstream/FindCUDA/make2cmake.cmake`](../../../../OSS/pytorch/cmake/Modules_CUDA_fix/upstream/FindCUDA/make2cmake.cmake) | Build/configuration source; key forms: dependency_list, file |
| [`cmake/Modules_CUDA_fix/upstream/FindCUDA/parse_cubin.cmake`](../../../../OSS/pytorch/cmake/Modules_CUDA_fix/upstream/FindCUDA/parse_cubin.cmake) | Build/configuration source; key forms: entry, skip |
| [`cmake/Modules_CUDA_fix/upstream/FindCUDA/run_nvcc.cmake`](../../../../OSS/pytorch/cmake/Modules_CUDA_fix/upstream/FindCUDA/run_nvcc.cmake) | Build/configuration source; key forms: CMAKE_COMMAND, source_file, NVCC_generated_dependency_file, cmake_dependency_file, CUDA_make2cmake, CUDA_parse_cubin, build_cubin, CUDA_HOST_COMPILER |
| [`cmake/Modules_CUDA_fix/upstream/FindCUDA/select_compute_arch.cmake`](../../../../OSS/pytorch/cmake/Modules_CUDA_fix/upstream/FindCUDA/select_compute_arch.cmake) | Build/configuration source; key forms: CUDA_VERSION, CUDA_KNOWN_GPU_ARCHITECTURES, CUDA_COMMON_GPU_ARCHITECTURES, CUDA_ALL_GPU_ARCHITECTURES, _cuda_plain_archs, CUDA_DETECT_INSTALLED_GPUS, file, CUDA_GPU_DETECT… |
| [`cmake/Modules_CUDA_fix/upstream/FindPackageMessage.cmake`](../../../../OSS/pytorch/cmake/Modules_CUDA_fix/upstream/FindPackageMessage.cmake) | Build/configuration source; key forms: FIND_PACKAGE_MESSAGE, DETAILS_VAR |
| [`cmake/Modules_CUDA_fix/upstream/README.md`](../../../../OSS/pytorch/cmake/Modules_CUDA_fix/upstream/README.md) | Documentation; opening: If you need to update files under this folder, we recommend you issue PRs against [the CMake mainline branch](https://gi… |
| [`cmake/PackageData.cmake`](../../../../OSS/pytorch/cmake/PackageData.cmake) | Build/configuration source; key forms: TORCH_SRC_DIR, _torch_pkg |
| [`cmake/PostBuildSteps.cmake`](../../../../OSS/pytorch/cmake/PostBuildSteps.cmake) | Build/configuration source; key forms: TORCH_INSTALL_LIB_DIR, TORCH_INSTALL_INCLUDE_DIR, _omp_dll, _libomp140, _cuda_bin, _cuda_dll_patterns, _nvtoolsext, _omp_h_dir |
| [`cmake/PreBuildSteps.cmake`](../../../../OSS/pytorch/cmake/PreBuildSteps.cmake) | Build/configuration source; key forms: _gitmodules_file, _submodule_folders, _all_missing, _expected_files, _found, _skip_nccl, _nccl_dir, _nccl_pin_name |
| [`cmake/ProtoBuf.cmake`](../../../../OSS/pytorch/cmake/ProtoBuf.cmake) | Build/configuration source; key forms: custom_protobuf_find, protobuf_BUILD_TESTS, protobuf_BUILD_EXAMPLES, protobuf_WITH_ZLIB, protobuf_BUILD_SHARED_LIBS, protobuf_MSVC_STATIC_RUNTIME, __caffe2_CMAKE_WINDOWS_E… |
| [`cmake/ProtoBufPatch.cmake`](../../../../OSS/pytorch/cmake/ProtoBufPatch.cmake) | Build/configuration source; key forms: search, content_cc |
| [`cmake/Summary.cmake`](../../../../OSS/pytorch/cmake/Summary.cmake) | Build/configuration source; key forms: caffe2_print_configuration_summary |
| [`cmake/TorchConfig.cmake.in`](../../../../OSS/pytorch/cmake/TorchConfig.cmake.in) | .in text/data; first record: macro(append_torchlib_if_found) |
| [`cmake/TorchConfigVersion.cmake.in`](../../../../OSS/pytorch/cmake/TorchConfigVersion.cmake.in) | .in text/data; first record: set(PACKAGE_VERSION "@TORCH_VERSION@") |
| [`cmake/VulkanDependencies.cmake`](../../../../OSS/pytorch/cmake/VulkanDependencies.cmake) | Build/configuration source; key forms: VULKAN_INCLUDE_DIR, VULKAN_ANDROID_NDK_WRAPPER_DIR, VULKAN_WRAPPER_DIR, VulkanWrapper, GOOGLE_SHADERC_INCLUDE_SEARCH_PATH, GOOGLE_SHADERC_LIBRARY_SEARCH_PATH |
| [`cmake/bolt_profiles/README.md`](../../../../OSS/pytorch/cmake/bolt_profiles/README.md) | Documentation: LLVM BOLT profiles; Archive contents; Custom profiles; How profiles are consumed; opening: This directory holds the BOLT profiles consumed when building with `USE_LLVM_BOLT=ON`. The profiles are … |
| [`cmake/bolt_profiles/torch.tar.zst`](../../../../OSS/pytorch/cmake/bolt_profiles/torch.tar.zst) | Binary asset/fixture (.zst, 7,084,635 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`cmake/cmake_uninstall.cmake.in`](../../../../OSS/pytorch/cmake/cmake_uninstall.cmake.in) | .in text/data; first record: if(NOT EXISTS "@CMAKE_CURRENT_BINARY_DIR@/install_manifest.txt") |
| [`cmake/prioritized_text.txt`](../../../../OSS/pytorch/cmake/prioritized_text.txt) | Documentation; opening: __aarch64_ldadd4_acq_rel _ZN3c1013intrusive_ptrINS_10TensorImplENS_19UndefinedTensorImplEE6reset_Ev _ZN3c1013intrusive_p… |
| [`cmake/public/ComputeLibrary.cmake`](../../../../OSS/pytorch/cmake/public/ComputeLibrary.cmake) | Build/configuration source; key forms: DNNL_AARCH64_USE_ACL, ACL_MINIMUM_VERSION, ACL_VERSION |
| [`cmake/public/LoadHIP.cmake`](../../../../OSS/pytorch/cmake/public/LoadHIP.cmake) | Build/configuration source; key forms: PYTORCH_FOUND_HIP, ROCM_PATH, MAGMA_HOME, ENV, miopen_DIR, find_package_and_print_version, _hip_clang_dir, CMAKE_HIP_COMPILER |
| [`cmake/public/cuda.cmake`](../../../../OSS/pytorch/cmake/public/cuda.cmake) | Build/configuration source; key forms: CUDA_USE_STATIC_CUDA_RUNTIME, CAFFE2_USE_CUDA, CUDAToolkit_ROOT, CMAKE_CUDA_HOST_COMPILER, CMAKE_CUDA_STANDARD, CMAKE_CUDA_STANDARD_REQUIRED, PROJECT_RANDOM_BINARY_DIR, fi… |
| [`cmake/public/gflags.cmake`](../../../../OSS/pytorch/cmake/public/gflags.cmake) | Build/configuration source; key forms: gflags, _property, GFLAGS_ROOT_DIR, GFLAGS_LIBRARY |
| [`cmake/public/glog.cmake`](../../../../OSS/pytorch/cmake/public/glog.cmake) | Build/configuration source; key forms: glog, _property, GLOG_ROOT_DIR |
| [`cmake/public/mkl.cmake`](../../../../OSS/pytorch/cmake/public/mkl.cmake) | Build/configuration source; key forms: caffe2, _property |
| [`cmake/public/mkldnn.cmake`](../../../../OSS/pytorch/cmake/public/mkldnn.cmake) | Build/configuration source; key forms: MKLDNN_USE_NATIVE_ARCH, caffe2, _property |
| [`cmake/public/protobuf.cmake`](../../../../OSS/pytorch/cmake/public/protobuf.cmake) | Build/configuration source; key forms: protobuf, _target_properties, _property |
| [`cmake/public/utils.cmake`](../../../../OSS/pytorch/cmake/public/utils.cmake) | Build/configuration source; key forms: exclude, EXCLUDES, prepend, OUT, caffe2_parse_version_str, dedent, _python_exe, _fixup_cmd |
| [`cmake/public/xpu.cmake`](../../../../OSS/pytorch/cmake/public/xpu.cmake) | Build/configuration source; key forms: XPU_SYCL_COMPILER, XPU_HOST_CXX_DEFINITIONS, PYTORCH_FOUND_XPU, torch, _property, TORCH_XPU_ARCH_LIST, XPU_ENABLE_KINETO |

</details>
