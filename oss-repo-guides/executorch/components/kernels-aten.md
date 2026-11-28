# Kernels / Aten

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 16

## Component responsibility

This study unit covers `kernels/aten` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`kernels/aten/BUCK#L1`](../../../../OSS/executorch/kernels/aten/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`kernels/aten/cpu/BUCK#L1`](../../../../OSS/executorch/kernels/aten/cpu/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`kernels/aten/cpu/op__clone_dim_order.cpp#L1`](../../../../OSS/executorch/kernels/aten/cpu/op__clone_dim_order.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/aten/cpu/op__empty_dim_order.cpp#L1`](../../../../OSS/executorch/kernels/aten/cpu/op__empty_dim_order.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/aten/cpu/op__to_dim_order_copy.cpp#L1`](../../../../OSS/executorch/kernels/aten/cpu/op__to_dim_order_copy.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/aten/cpu/targets.bzl#L29`](../../../../OSS/executorch/kernels/aten/cpu/targets.bzl#L29) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L29). |
| [`kernels/aten/cpu/util/BUCK#L1`](../../../../OSS/executorch/kernels/aten/cpu/util/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`kernels/aten/cpu/util/copy_ops_util.cpp#L1`](../../../../OSS/executorch/kernels/aten/cpu/util/copy_ops_util.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/aten/cpu/util/copy_ops_util.h#L1`](../../../../OSS/executorch/kernels/aten/cpu/util/copy_ops_util.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`kernels/aten/cpu/util/targets.bzl#L3`](../../../../OSS/executorch/kernels/aten/cpu/util/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`kernels/aten/edge_dialect_aten_op.yaml#L1`](../../../../OSS/executorch/kernels/aten/edge_dialect_aten_op.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`kernels/aten/functions.yaml#L1`](../../../../OSS/executorch/kernels/aten/functions.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`kernels/aten/targets.bzl#L4`](../../../../OSS/executorch/kernels/aten/targets.bzl#L4) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L4). |
| [`kernels/aten/test/BUCK#L1`](../../../../OSS/executorch/kernels/aten/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/aten/test/supported_features_def.yaml#L1`](../../../../OSS/executorch/kernels/aten/test/supported_features_def.yaml#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/aten/test/targets.bzl#L3`](../../../../OSS/executorch/kernels/aten/test/targets.bzl#L3) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L3). |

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

**Coverage ledger:** 16 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
