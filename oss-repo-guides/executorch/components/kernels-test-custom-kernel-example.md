# Kernels / Test / Custom Kernel Example

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 7

## Component responsibility

This study unit covers `kernels/test/custom_kernel_example` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`kernels/test/custom_kernel_example/BUCK#L1`](../../../../OSS/executorch/kernels/test/custom_kernel_example/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/test/custom_kernel_example/README.md#L1`](../../../../OSS/executorch/kernels/test/custom_kernel_example/README.md#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/test/custom_kernel_example/my_functions.yaml#L1`](../../../../OSS/executorch/kernels/test/custom_kernel_example/my_functions.yaml#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/test/custom_kernel_example/op_relu.cpp#L1`](../../../../OSS/executorch/kernels/test/custom_kernel_example/op_relu.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/test/custom_kernel_example/supported_features_def.yaml#L1`](../../../../OSS/executorch/kernels/test/custom_kernel_example/supported_features_def.yaml#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/test/custom_kernel_example/targets.bzl#L15`](../../../../OSS/executorch/kernels/test/custom_kernel_example/targets.bzl#L15) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L15). |
| [`kernels/test/custom_kernel_example/tests.bzl#L4`](../../../../OSS/executorch/kernels/test/custom_kernel_example/tests.bzl#L4) | Test/support file: define_common_test_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_test_targets` (L4). |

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

**Coverage ledger:** 7 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
