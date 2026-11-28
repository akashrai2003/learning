# Runtime / Backend

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 15

## Component responsibility

This study unit covers `runtime/backend` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

### The runtime ABI is the other half of backend lowering

The host compiler serializes a backend ID, processed delegate data and compile specs. On target, [`BackendInterface`](../../../../OSS/executorch/runtime/backend/interface.h#L29-L192) defines the `init`, `execute` and `destroy` boundary; `Method` obtains the named backend, initializes it with the delegate bytes, passes its EValue inputs/outputs and releases the opaque handle. See the corresponding [`BackendDelegate` lifetime](runtime-executor.md) and the [EXIR backend bridge](exir-backend.md).

Registration is part of the contract: the target binary must include a backend registry entry whose ID matches the one emitted by the partitioner. The compile-spec key/value format, processed-data format, alignment, tensor metadata and backend library version must agree across exporter and runtime. The interface deliberately keeps vendor-specific payloads opaque to generic runtime code; the backend owns validation of its compiled representation and cleanup on partial failure.

Read the demo backend in [`backends/example`](backends-example.md) before a production delegate. For each backend, pair the host partition/preprocess test with runtime initialization/execute tests. A host-only test shows that data can be produced; it does not prove the target runtime registered or can execute it.

**Exercise:** break one compile-spec key in a local thought experiment. Identify where export, serialization, registry lookup, `init` or `execute` detects the mismatch, and what error should reach the app.

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`runtime/backend/BUCK#L1`](../../../../OSS/executorch/runtime/backend/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`runtime/backend/backend_execution_context.h#L21`](../../../../OSS/executorch/runtime/backend/backend_execution_context.h#L21) | C/C++/CUDA implementation or interface: BackendExecutionContext, BackendExecutionContext. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `BackendExecutionContext` (L21), `BackendExecutionContext` (L21). |
| [`runtime/backend/backend_init_context.h#L29`](../../../../OSS/executorch/runtime/backend/backend_init_context.h#L29) | C/C++/CUDA implementation or interface: MethodMeta, MethodMeta, BackendInitContext, BackendInitContext. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `MethodMeta` (L29), `MethodMeta` (L29), `BackendInitContext` (L35), `BackendInitContext` (L35). |
| [`runtime/backend/backend_option_context.h#L20`](../../../../OSS/executorch/runtime/backend/backend_option_context.h#L20) | C/C++/CUDA implementation or interface: BackendOptionContext, BackendOptionContext. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `BackendOptionContext` (L20), `BackendOptionContext` (L20). |
| [`runtime/backend/backend_options_map.h#L44`](../../../../OSS/executorch/runtime/backend/backend_options_map.h#L44) | C/C++/CUDA implementation or interface: LoadBackendOptionsMap, LoadBackendOptionsMap, EntryView, Entry. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `LoadBackendOptionsMap` (L44), `LoadBackendOptionsMap` (L44), `EntryView` (L180), `Entry` (L219). |
| [`runtime/backend/interface.cpp#L1`](../../../../OSS/executorch/runtime/backend/interface.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/backend/interface.h#L29`](../../../../OSS/executorch/runtime/backend/interface.h#L29) | C/C++/CUDA implementation or interface: SizedBuffer, CompileSpec, BackendInterface, BackendInterface, Backend. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `SizedBuffer` (L29), `CompileSpec` (L34), `BackendInterface` (L45), `BackendInterface` (L45), `Backend` (L168). |
| [`runtime/backend/options.h#L29`](../../../../OSS/executorch/runtime/backend/options.h#L29) | C/C++/CUDA implementation or interface: BackendOption, BackendOptions, BackendOptions. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `BackendOption` (L29), `BackendOptions` (L48), `BackendOptions` (L48). |
| [`runtime/backend/targets.bzl#L3`](../../../../OSS/executorch/runtime/backend/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`runtime/backend/test/BUCK#L1`](../../../../OSS/executorch/runtime/backend/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`runtime/backend/test/backend_init_context_test.cpp#L28`](../../../../OSS/executorch/runtime/backend/test/backend_init_context_test.cpp#L28) | Test/support file: BackendInitContextTest, BackendInitContextTest. Read the fixture, assertion and implementation contract together. **Symbols:** `BackendInitContextTest` (L28), `BackendInitContextTest` (L28). |
| [`runtime/backend/test/backend_interface_update_test.cpp#L34`](../../../../OSS/executorch/runtime/backend/test/backend_interface_update_test.cpp#L34) | Test/support file: MockBackend, MockBackend, BackendInterfaceUpdateTest, BackendInterfaceUpdateTest, StubBackend. Read the fixture, assertion and implementation contract together. **Symbols:** `MockBackend` (L34), `MockBackend` (L34), `BackendInterfaceUpdateTest` (L104), `BackendInterfaceUpdateTest` (L104), `StubBackend` (L293), `StubBackend` (L293), `BackendUpdateTest` (L365), `BackendUpdateTest` (L365). |
| [`runtime/backend/test/backend_options_map_test.cpp#L22`](../../../../OSS/executorch/runtime/backend/test/backend_options_map_test.cpp#L22) | Test/support file: LoadBackendOptionsMapTest, LoadBackendOptionsMapTest, ExampleBackendOptions, ExampleBackendOptions, Precision. Read the fixture, assertion and implementation contract together. **Symbols:** `LoadBackendOptionsMapTest` (L22), `LoadBackendOptionsMapTest` (L22), `ExampleBackendOptions` (L243), `ExampleBackendOptions` (L243), `Precision` (L246). |
| [`runtime/backend/test/backend_options_test.cpp#L19`](../../../../OSS/executorch/runtime/backend/test/backend_options_test.cpp#L19) | Test/support file: BackendOptionsTest, BackendOptionsTest. Read the fixture, assertion and implementation contract together. **Symbols:** `BackendOptionsTest` (L19), `BackendOptionsTest` (L19). |
| [`runtime/backend/test/targets.bzl#L3`](../../../../OSS/executorch/runtime/backend/test/targets.bzl#L3) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L3). |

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

**Coverage ledger:** 15 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
