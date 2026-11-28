# Backends / Cuda / Quantize Op Dispatch

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 6

## Component responsibility

This study unit covers `backends/cuda/quantize_op_dispatch` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/cuda/quantize_op_dispatch/__init__.py#L1`](../../../../OSS/executorch/backends/cuda/quantize_op_dispatch/__init__.py#L1) | Quantized-weight F.linear dispatch for CUDA — eager / export trace time. |
| [`backends/cuda/quantize_op_dispatch/_gemm_family_dispatch.py#L38`](../../../../OSS/executorch/backends/cuda/quantize_op_dispatch/_gemm_family_dispatch.py#L38) | Dispatch of quantized ``F.linear`` to a ``QuantizedGemmFamily`` op. **Symbols:** `can_launch_triton` (L38), `select_bucket` (L52), `chunked_dequant_linear` (L67), `quantized_linear` (L86). |
| [`backends/cuda/quantize_op_dispatch/int4_dispatch.py#L46`](../../../../OSS/executorch/backends/cuda/quantize_op_dispatch/int4_dispatch.py#L46) | CudaCoalescedInt4Tensor F.linear dispatch for CUDA — runs at eager / export trace time. **Symbols:** `_dequant_matmul` (L46), `dequant_linear_rows` (L64), `_` (L97). |
| [`backends/cuda/quantize_op_dispatch/int5_dispatch.py#L52`](../../../../OSS/executorch/backends/cuda/quantize_op_dispatch/int5_dispatch.py#L52) | CudaDp4aPlanarInt5Tensor F.linear dispatch for CUDA — eager / export trace time. **Symbols:** `_dequant_matmul_int5` (L52), `dequant_linear_rows` (L71), `_` (L104). |
| [`backends/cuda/quantize_op_dispatch/int6_dispatch.py#L49`](../../../../OSS/executorch/backends/cuda/quantize_op_dispatch/int6_dispatch.py#L49) | CudaDp4aPlanarInt6Tensor F.linear dispatch for CUDA — eager / export trace time. **Symbols:** `_unit_dq_mm_int6` (L49), `dequant_linear_rows` (L67), `_` (L94). |
| [`backends/cuda/quantize_op_dispatch/int8_dispatch.py#L55`](../../../../OSS/executorch/backends/cuda/quantize_op_dispatch/int8_dispatch.py#L55) | IntxUnpackedToInt8Tensor F.linear dispatch for CUDA — eager / export trace time. **Symbols:** `_unit_dq_mm_int8` (L55), `dequant_linear_rows` (L65), `_` (L86). |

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

**Coverage ledger:** 6 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
