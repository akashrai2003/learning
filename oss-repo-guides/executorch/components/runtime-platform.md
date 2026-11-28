# Runtime / Platform

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 36

## Component responsibility

This study unit covers `runtime/platform` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`runtime/platform/BUCK#L1`](../../../../OSS/executorch/runtime/platform/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`runtime/platform/abort.cpp#L1`](../../../../OSS/executorch/runtime/platform/abort.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/platform/abort.h#L1`](../../../../OSS/executorch/runtime/platform/abort.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/platform/assert.h#L1`](../../../../OSS/executorch/runtime/platform/assert.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/platform/clock.h#L1`](../../../../OSS/executorch/runtime/platform/clock.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/platform/compat_unistd.h#L1`](../../../../OSS/executorch/runtime/platform/compat_unistd.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/platform/compiler.h#L1`](../../../../OSS/executorch/runtime/platform/compiler.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/platform/default/android.cpp#L1`](../../../../OSS/executorch/runtime/platform/default/android.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/platform/default/minimal.cpp#L1`](../../../../OSS/executorch/runtime/platform/default/minimal.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/platform/default/posix.cpp#L1`](../../../../OSS/executorch/runtime/platform/default/posix.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/platform/default/zephyr.cpp#L1`](../../../../OSS/executorch/runtime/platform/default/zephyr.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/platform/log.bzl#L3`](../../../../OSS/executorch/runtime/platform/log.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `et_logging_enabled` (L3), `et_log_level` (L6), `get_et_logging_flags` (L19). |
| [`runtime/platform/log.cpp#L1`](../../../../OSS/executorch/runtime/platform/log.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/platform/log.h#L52`](../../../../OSS/executorch/runtime/platform/log.h#L52) | C/C++/CUDA implementation or interface: LogLevel. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `LogLevel` (L52). |
| [`runtime/platform/platform.cpp#L1`](../../../../OSS/executorch/runtime/platform/platform.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/platform/platform.h#L163`](../../../../OSS/executorch/runtime/platform/platform.h#L163) | C/C++/CUDA implementation or interface: PalImpl. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `PalImpl` (L163). |
| [`runtime/platform/profiler.cpp#L1`](../../../../OSS/executorch/runtime/platform/profiler.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/platform/profiler.h#L144`](../../../../OSS/executorch/runtime/platform/profiler.h#L144) | C/C++/CUDA implementation or interface: ExecutorchProfiler, ExecutorchProfiler, ExecutorchProfilerInstructionScope, ExecutorchProfilerInstructionScope. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ExecutorchProfiler` (L144), `ExecutorchProfiler` (L144), `ExecutorchProfilerInstructionScope` (L163), `ExecutorchProfilerInstructionScope` (L163). |
| [`runtime/platform/runtime.cpp#L1`](../../../../OSS/executorch/runtime/platform/runtime.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/platform/runtime.h#L1`](../../../../OSS/executorch/runtime/platform/runtime.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/platform/system.h#L1`](../../../../OSS/executorch/runtime/platform/system.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/platform/targets.bzl#L5`](../../../../OSS/executorch/runtime/platform/targets.bzl#L5) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `_select_pal` (L5), `profiling_enabled` (L15), `get_profiling_flags` (L18), `define_common_targets` (L34). |
| [`runtime/platform/test/BUCK#L1`](../../../../OSS/executorch/runtime/platform/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`runtime/platform/test/CMakeLists.txt#L1`](../../../../OSS/executorch/runtime/platform/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`runtime/platform/test/clock_test.cpp#L17`](../../../../OSS/executorch/runtime/platform/test/clock_test.cpp#L17) | Test/support file: PalSpy, PalSpy. Read the fixture, assertion and implementation contract together. **Symbols:** `PalSpy` (L17), `PalSpy` (L17). |
| [`runtime/platform/test/executor_pal_death_test.cpp#L1`](../../../../OSS/executorch/runtime/platform/test/executor_pal_death_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`runtime/platform/test/executor_pal_override_test.cpp#L1`](../../../../OSS/executorch/runtime/platform/test/executor_pal_override_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`runtime/platform/test/executor_pal_runtime_override_test.cpp#L50`](../../../../OSS/executorch/runtime/platform/test/executor_pal_runtime_override_test.cpp#L50) | Test/support file: RuntimePalOverrideTest, RuntimePalOverrideTest. Read the fixture, assertion and implementation contract together. **Symbols:** `RuntimePalOverrideTest` (L50), `RuntimePalOverrideTest` (L50). |
| [`runtime/platform/test/executor_pal_static_runtime_override_test.cpp#L1`](../../../../OSS/executorch/runtime/platform/test/executor_pal_static_runtime_override_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`runtime/platform/test/executor_pal_test.cpp#L1`](../../../../OSS/executorch/runtime/platform/test/executor_pal_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`runtime/platform/test/logging_test.cpp#L18`](../../../../OSS/executorch/runtime/platform/test/logging_test.cpp#L18) | Test/support file: LoggingTest, LoggingTest, TruncCase. Read the fixture, assertion and implementation contract together. **Symbols:** `LoggingTest` (L18), `LoggingTest` (L18), `TruncCase` (L68). |
| [`runtime/platform/test/pal_spy.h#L15`](../../../../OSS/executorch/runtime/platform/test/pal_spy.h#L15) | Test/support file: PalSpy, PalSpy. Read the fixture, assertion and implementation contract together. **Symbols:** `PalSpy` (L15), `PalSpy` (L15). |
| [`runtime/platform/test/stub_platform.cpp#L1`](../../../../OSS/executorch/runtime/platform/test/stub_platform.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`runtime/platform/test/stub_platform.h#L20`](../../../../OSS/executorch/runtime/platform/test/stub_platform.h#L20) | Test/support file: PlatformIntercept, PlatformIntercept, InterceptWith, InterceptWith. Read the fixture, assertion and implementation contract together. **Symbols:** `PlatformIntercept` (L20), `PlatformIntercept` (L20), `InterceptWith` (L60), `InterceptWith` (L60). |
| [`runtime/platform/test/targets.bzl#L3`](../../../../OSS/executorch/runtime/platform/test/targets.bzl#L3) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L3). |
| [`runtime/platform/types.h#L1`](../../../../OSS/executorch/runtime/platform/types.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |

## How to learn this module

1. Identify the input contract: model graph, exported program, serialized buffer, runtime value, delegate request, build option, or test fixture.
2. Follow one representative operation through this module. Record data layout, dtype, device, memory ownership, error propagation, and whether control returns to Python, the portable runtime, or a delegated backend.
3. Pair implementation with its closest test and docs. For generated files, locate the generator; for binary/model artifacts, identify the producer and consumer.
4. Compare the local path with the repository-wide diagram in the [traversal guide](../README.md), then write one invariant and one smallest contribution-sized exercise. No build or test is run as part of this guide.

## Questions to answer

- Which layer owns this decision and which layer only executes it?
- What representation crosses the boundary, and who owns/frees each buffer?
- What fallback or error is selected when an operator/backend/target is unsupported?
- Which test demonstrates the behavior on the actual public or runtime path?

**Coverage ledger:** 36 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
