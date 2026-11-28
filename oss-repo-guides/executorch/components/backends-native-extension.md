# Backends / Native / Extension

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 11

## Component responsibility

This study unit covers `backends/native/extension` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/native/extension/module/BUCK#L1`](../../../../OSS/executorch/backends/native/extension/module/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/native/extension/module/MethodMetaBridge.cpp#L1`](../../../../OSS/executorch/backends/native/extension/module/MethodMetaBridge.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/native/extension/module/MethodMetaBridge.h#L18`](../../../../OSS/executorch/backends/native/extension/module/MethodMetaBridge.h#L18) | C/C++/CUDA implementation or interface: MethodMetaBridge, MethodMetaBridge. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `MethodMetaBridge` (L18), `MethodMetaBridge` (L18). |
| [`backends/native/extension/module/NativeModule.cpp#L43`](../../../../OSS/executorch/backends/native/extension/module/NativeModule.cpp#L43) | C/C++/CUDA implementation or interface: ProviderState, InputSlot, OutputSlot, OutputBinding, MethodState, NativePtnModule. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ProviderState` (L43), `InputSlot` (L243), `OutputSlot` (L269), `OutputBinding` (L311), `MethodState` (L317), `NativePtnModule` (L328), `NativePtnModule` (L328), `RegisterHooks` (L844). |
| [`backends/native/extension/module/NativeModule.h#L14`](../../../../OSS/executorch/backends/native/extension/module/NativeModule.h#L14) | C/C++/CUDA implementation or interface: EngineHost, EngineHost. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `EngineHost` (L14), `EngineHost` (L14). |
| [`backends/native/extension/module/targets.bzl#L7`](../../../../OSS/executorch/backends/native/extension/module/targets.bzl#L7) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L7). |
| [`backends/native/extension/module/test/MethodMetaBridgeTest.cpp#L1`](../../../../OSS/executorch/backends/native/extension/module/test/MethodMetaBridgeTest.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/native/extension/module/test/MethodMetaParityTest.cpp#L1`](../../../../OSS/executorch/backends/native/extension/module/test/MethodMetaParityTest.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/native/extension/module/test/NativeModuleExecutionTest.cpp#L32`](../../../../OSS/executorch/backends/native/extension/module/test/NativeModuleExecutionTest.cpp#L32) | Test/support file: EngineBehavior, TestEngineState, FakeExecutable, FakeExecutable, FakeContext. Read the fixture, assertion and implementation contract together. **Symbols:** `EngineBehavior` (L32), `TestEngineState` (L40), `FakeExecutable` (L57), `FakeExecutable` (L57), `FakeContext` (L152), `FakeContext` (L152), `FakeHost` (L174), `FakeHost` (L174). |
| [`backends/native/extension/module/test/NativeModuleLoadTest.cpp#L30`](../../../../OSS/executorch/backends/native/extension/module/test/NativeModuleLoadTest.cpp#L30) | Test/support file: ShortReadLoader, ShortReadLoader, TemporaryPackageFile, TemporaryPackageFile, NativeModuleLoadTest. Read the fixture, assertion and implementation contract together. **Symbols:** `ShortReadLoader` (L30), `ShortReadLoader` (L30), `TemporaryPackageFile` (L53), `TemporaryPackageFile` (L53), `NativeModuleLoadTest` (L88), `NativeModuleLoadTest` (L88). |
| [`backends/native/extension/module/test/TestData.h#L1`](../../../../OSS/executorch/backends/native/extension/module/test/TestData.h#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |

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

**Coverage ledger:** 11 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
