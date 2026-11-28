# Backends / Cadence / Fusion G3

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 30

## Component responsibility

This study unit covers `backends/cadence/fusion_g3` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/cadence/fusion_g3/operators/BUCK#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/cadence/fusion_g3/operators/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/cadence/fusion_g3/operators/op_add.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_add.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_cat.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_cat.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_clamp.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_clamp.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_dequantize.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_dequantize.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_div.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_div.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_exp.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_exp.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_hardtanh.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_hardtanh.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_lt.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_lt.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_mean.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_mean.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_mul.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_mul.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_native_layer_norm.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_native_layer_norm.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_permute_copy.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_permute_copy.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_quantize.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_quantize.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_rsqrt.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_rsqrt.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_sigmoid.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_sigmoid.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_slice_copy.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_slice_copy.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_softmax.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_softmax.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_sqrt.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_sqrt.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_sub.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_sub.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_tanh.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_tanh.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_transpose_copy.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_transpose_copy.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/op_where.cpp#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/op_where.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/operators.h#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/operators.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/operators/targets.bzl#L16`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/targets.bzl#L16) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L16). |
| [`backends/cadence/fusion_g3/operators/tests/BUCK#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/tests/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/cadence/fusion_g3/operators/tests/test_op_add.cpp#L33`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/tests/test_op_add.cpp#L33) | Test/support file: FusionG3OperatorTest, FusionG3OperatorTest. Read the fixture, assertion and implementation contract together. **Symbols:** `FusionG3OperatorTest` (L33), `FusionG3OperatorTest` (L33). |
| [`backends/cadence/fusion_g3/operators/xt_utils.h#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/operators/xt_utils.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/fusion_g3/third-party/nnlib/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/cadence/fusion_g3/third-party/nnlib/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |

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

**Coverage ledger:** 30 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
