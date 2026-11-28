# Backends / Cuda Direct Files

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 13

## Component responsibility

This study unit covers `backends/cuda` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/cuda/BUCK#L1`](../../../../OSS/executorch/backends/cuda/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/cuda/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/cuda/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/cuda/__init__.py#L1`](../../../../OSS/executorch/backends/cuda/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/cuda/aoti_packed_int4_tensor.py#L18`](../../../../OSS/executorch/backends/cuda/aoti_packed_int4_tensor.py#L18) | Nibble-packed W4/BF16 weights for the AOTI Triton matmul path. **Symbols:** `AotiPackedInt4Tensor` (L18), `__new__` (L28), `from_intx_unpacked_to_int8_tensor` (L45), `dequantize` (L85), `to` (L94), `_` (L115), `_` (L140), `_` (L145). |
| [`backends/cuda/coalesced_int4_tensor.py#L66`](../../../../OSS/executorch/backends/cuda/coalesced_int4_tensor.py#L66) | ExecuTorch-internal INT4 tensor for the CUDA W4A8 dp4a decode kernel. **Symbols:** `_encode_uint8_per_super` (L66), `_unpack_nibble_qdata` (L104), `CudaCoalescedInt4Tensor` (L112), `__new__` (L132), `__init__` (L152), `_quantization_type` (L176), `from_exportable_int4_tensor` (L183), `dequantize` (L213). |
| [`backends/cuda/cuda_backend.py#L111`](../../../../OSS/executorch/backends/cuda/cuda_backend.py#L111) | Conservatively treating loads as reduction-masked keeps each definition in its **Symbols:** `_is_cpu_clone_active` (L111), `_aoti_device_type_for_weight` (L115), `_keep_triton_reduction_loads_loop_scoped` (L130), `_has_rmask` (L141), `_Depth` (L151), `__init__` (L152), `_CompilePatch` (L156), `__init__` (L168). |
| [`backends/cuda/cuda_partitioner.py#L20`](../../../../OSS/executorch/backends/cuda/cuda_partitioner.py#L20) | CUDA partitioner driven by AOTInductor backend. **Symbols:** `CudaPartitioner` (L20), `__init__` (L29). |
| [`backends/cuda/cuda_weight_collector.py#L34`](../../../../OSS/executorch/backends/cuda/cuda_weight_collector.py#L34) | One AOTI shared library and its CUDA runtime-selection metadata. **Symbols:** `CudaWeightEntry` (L34), `CudaWeightArtifact` (L46), `CudaAotiVariant` (L57), `CudaAotiMetadata` (L67), `_source_identity` (L74), `_MovedSource` (L88), `_CudaWeightCapture` (L97), `record_moved_sources` (L107). |
| [`backends/cuda/dp4a_planar_int5_tensor.py#L68`](../../../../OSS/executorch/backends/cuda/dp4a_planar_int5_tensor.py#L68) | ExecuTorch-internal dp4a-planar INT5 tensor for the CUDA W5A8 dp4a decode kernel. **Symbols:** `pack_int5` (L68), `unpack_int5` (L111), `_encode_uint8_per_super` (L138), `CudaDp4aPlanarInt5Tensor` (L177), `__new__` (L195), `__init__` (L212), `_quantization_type` (L232), `_from_intx_int8` (L236). |
| [`backends/cuda/dp4a_planar_int6_tensor.py#L70`](../../../../OSS/executorch/backends/cuda/dp4a_planar_int6_tensor.py#L70) | ExecuTorch-internal dp4a-planar INT6 tensor for the CUDA W6A8 dp4a decode kernel. **Symbols:** `pack_int6` (L70), `unpack_int6` (L113), `_encode_int8_per_super` (L141), `CudaDp4aPlanarInt6Tensor` (L185), `__new__` (L196), `__init__` (L214), `_quantization_type` (L230), `_from_intx_int8` (L237). |
| [`backends/cuda/merge_ptes.py#L52`](../../../../OSS/executorch/backends/cuda/merge_ptes.py#L52) | One CUDA PTE input and its optional external tensor data. **Symbols:** `CudaPteInput` (L52), `CudaPteProvenance` (L60), `CudaPteMergeResult` (L69), `_PtdBlob` (L75), `_PtdIndex` (L80), `__init__` (L81), `keys` (L108), `size` (L111). |
| [`backends/cuda/rocm.md#L1`](../../../../OSS/executorch/backends/cuda/rocm.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`backends/cuda/target_smem.py#L21`](../../../../OSS/executorch/backends/cuda/target_smem.py#L21) | Export-time CUDA shared-memory targeting for cross-architecture artifacts. **Symbols:** `_target_smem_bytes` (L21), `target_smem_context` (L35), `target_max_shared_mem` (L52). |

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

**Coverage ledger:** 13 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
