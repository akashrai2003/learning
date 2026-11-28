# Backends / Cadence / Vision

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 40

## Component responsibility

This study unit covers `backends/cadence/vision` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/cadence/vision/kernels/BUCK#L1`](../../../../OSS/executorch/backends/cadence/vision/kernels/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/cadence/vision/kernels/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/cadence/vision/kernels/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/cadence/vision/kernels/kernels.cpp#L1`](../../../../OSS/executorch/backends/cadence/vision/kernels/kernels.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/kernels/kernels.h#L1`](../../../../OSS/executorch/backends/cadence/vision/kernels/kernels.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/kernels/targets.bzl#L4`](../../../../OSS/executorch/backends/cadence/vision/kernels/targets.bzl#L4) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L4). |
| [`backends/cadence/vision/operators/BUCK#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/cadence/vision/operators/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/cadence/vision/operators/op_add.cpp#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/op_add.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/operators/op_dequantize_per_tensor.cpp#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/op_dequantize_per_tensor.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/operators/op_embedding.cpp#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/op_embedding.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/operators/op_full.cpp#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/op_full.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/operators/op_im2row_out.cpp#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/op_im2row_out.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/operators/op_quantize_per_tensor.cpp#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/op_quantize_per_tensor.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/operators/op_quantized_conv_out.cpp#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/op_quantized_conv_out.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/operators/op_quantized_fully_connected_out.cpp#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/op_quantized_fully_connected_out.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/operators/op_quantized_layer_norm.cpp#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/op_quantized_layer_norm.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/operators/op_quantized_linear_out.cpp#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/op_quantized_linear_out.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/operators/op_quantized_matmul_out.cpp#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/op_quantized_matmul_out.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/operators/op_quantized_relu_out.cpp#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/op_quantized_relu_out.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/operators/op_requantize_out.cpp#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/op_requantize_out.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/operators/op_softmax.cpp#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/op_softmax.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/operators/op_view_copy.cpp#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/op_view_copy.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/operators/operators.h#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/operators.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/operators/quantized_ops.h#L1`](../../../../OSS/executorch/backends/cadence/vision/operators/quantized_ops.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/operators/targets.bzl#L19`](../../../../OSS/executorch/backends/cadence/vision/operators/targets.bzl#L19) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L19). |
| [`backends/cadence/vision/third-party/BUCK#L1`](../../../../OSS/executorch/backends/cadence/vision/third-party/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/cadence/vision/third-party/dummy.c#L1`](../../../../OSS/executorch/backends/cadence/vision/third-party/dummy.c#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/third-party/include/api.h#L1`](../../../../OSS/executorch/backends/cadence/vision/third-party/include/api.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/third-party/include/dtypes.h#L1`](../../../../OSS/executorch/backends/cadence/vision/third-party/include/dtypes.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/third-party/include_private/common.h#L1`](../../../../OSS/executorch/backends/cadence/vision/third-party/include_private/common.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/third-party/include_private/expf_tbl.h#L1`](../../../../OSS/executorch/backends/cadence/vision/third-party/include_private/expf_tbl.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/third-party/include_private/idma_init.h#L1`](../../../../OSS/executorch/backends/cadence/vision/third-party/include_private/idma_init.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/third-party/include_private/inff_tbl.h#L1`](../../../../OSS/executorch/backends/cadence/vision/third-party/include_private/inff_tbl.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/third-party/include_private/nanf_tbl.h#L1`](../../../../OSS/executorch/backends/cadence/vision/third-party/include_private/nanf_tbl.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/third-party/library/api/tensor_transposef.c#L1`](../../../../OSS/executorch/backends/cadence/vision/third-party/library/api/tensor_transposef.c#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/third-party/library/api/vsoftmaxf.c#L1`](../../../../OSS/executorch/backends/cadence/vision/third-party/library/api/vsoftmaxf.c#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/third-party/library/tables/expf_tbl.c#L1`](../../../../OSS/executorch/backends/cadence/vision/third-party/library/tables/expf_tbl.c#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/third-party/library/tables/inff_tbl.c#L1`](../../../../OSS/executorch/backends/cadence/vision/third-party/library/tables/inff_tbl.c#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/third-party/library/tables/nanf_tbl.c#L1`](../../../../OSS/executorch/backends/cadence/vision/third-party/library/tables/nanf_tbl.c#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/cadence/vision/third-party/targets.bzl#L8`](../../../../OSS/executorch/backends/cadence/vision/third-party/targets.bzl#L8) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L8). |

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

**Coverage ledger:** 40 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
