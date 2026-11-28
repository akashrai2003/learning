# Third Party

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 20

## Component responsibility

This study unit covers `third-party` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`third-party/CMakeLists.txt#L1`](../../../../OSS/executorch/third-party/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`third-party/TARGETS#L1`](../../../../OSS/executorch/third-party/TARGETS#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`third-party/ao`](../../../../OSS/executorch/third-party/ao) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`third-party/flatbuffers`](../../../../OSS/executorch/third-party/flatbuffers) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`third-party/flatcc`](../../../../OSS/executorch/third-party/flatcc) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`third-party/flatcc-host/CMakeLists.txt#L1`](../../../../OSS/executorch/third-party/flatcc-host/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`third-party/flatcc_defs.bzl#L3`](../../../../OSS/executorch/third-party/flatcc_defs.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_flatcc_targets` (L3). |
| [`third-party/gflags`](../../../../OSS/executorch/third-party/gflags) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`third-party/gflags.bzl#L4`](../../../../OSS/executorch/third-party/gflags.bzl#L4) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_gflags` (L4). |
| [`third-party/gflags_defs.bzl#L4`](../../../../OSS/executorch/third-party/gflags_defs.bzl#L4) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `gflags_sources` (L4), `gflags_library` (L73). |
| [`third-party/googletest`](../../../../OSS/executorch/third-party/googletest) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`third-party/gtest_defs.bzl#L10`](../../../../OSS/executorch/third-party/gtest_defs.bzl#L10) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_gtest_targets` (L10). |
| [`third-party/ios-cmake`](../../../../OSS/executorch/third-party/ios-cmake) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`third-party/json`](../../../../OSS/executorch/third-party/json) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`third-party/link_python.sh#L1`](../../../../OSS/executorch/third-party/link_python.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`third-party/link_torch.sh#L1`](../../../../OSS/executorch/third-party/link_torch.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`third-party/pocketfft`](../../../../OSS/executorch/third-party/pocketfft) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`third-party/prebuilt_python_defs.bzl#L3`](../../../../OSS/executorch/third-party/prebuilt_python_defs.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_prebuilt_python_library` (L3), `add_prebuilt_python_library_targets` (L18). |
| [`third-party/prelude`](../../../../OSS/executorch/third-party/prelude) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`third-party/pybind11`](../../../../OSS/executorch/third-party/pybind11) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |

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

**Coverage ledger:** 20 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
