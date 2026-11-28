# GGML CUDA Runtime And Dispatch

This CUDA module participates in GGML graph execution. The backend checks operation support and tensor placement, selects a device implementation, then launches operation-specific kernels. Paired source/header files define wrappers and helpers; template instances materialize supported type/layout combinations. Keep graph dimensions, strides, quantized blocks, launch geometry, and capability checks visible.

**Scope:** 25 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [GGML Backend Scheduler And Allocation](ggml-backend-scheduler-and-allocation.md), [GGML Public Headers](ggml-public-headers.md), [GGML Quantization Reference And Types](ggml-quantization-reference-and-types.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Concrete CUDA dispatch path

CUDA graph execution reaches [per-node graph dispatch](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/ggml-cuda.cu#L3456), which calls [operation switch](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/ggml-cuda.cu#L2577). Matrix multiplication dispatch considers device capability, warp size, operand type, and shape before choosing vector, quantized matrix, or library fallback paths; inspect [matmul path selection](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/ggml-cuda.cu#L2236). Unsupported combinations must be rejected or fall back explicitly.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [ggml/src/ggml-cuda/common.cuh:L132](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/common.cuh#L132) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/common.cuh#L132) — Defines or implements ggml_cuda_syncwarp at L132, ggml_cuda_prefetch_l2 at L138.
- [ ] [ggml/src/ggml-cuda/cp-async.cuh:L8](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/cp-async.cuh#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/cp-async.cuh#L8) — Defines or implements ggml_cuda_cvta_generic_to_shared at L8, cp_async_cg_16 at L24.
- [ ] [ggml/src/ggml-cuda/cpy-utils.cuh:L6](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/cpy-utils.cuh#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/cpy-utils.cuh#L6) — Defines or implements best_index_int8 at L6, quantize_f32_q4_0_block at L17.
- [ ] [ggml/src/ggml-cuda/dequantize.cuh:L4](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/dequantize.cuh#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/dequantize.cuh#L4) — Defines or implements dequantize_q1_0 at L4, dequantize_q2_0 at L26.
- [ ] [ggml/src/ggml-cuda/fattn-common.cuh:L23](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/fattn-common.cuh#L23) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/fattn-common.cuh#L23) — Defines or implements fattn_indexed_bias at L23, for_head at L30.
- [ ] [ggml/src/ggml-cuda/fattn-mma-f16.cuh:L10](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/fattn-mma-f16.cuh#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/fattn-mma-f16.cuh#L10) — Defines or implements fattn_mma_config at L10, nstages_target at L23.
- [ ] [ggml/src/ggml-cuda/gated-delta-net-mma.cu:L19](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/gated-delta-net-mma.cu#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/gated-delta-net-mma.cu#L19) — Defines or implements index at L19, store2 at L27.
- [ ] [ggml/src/ggml-cuda/gated-delta-net-mma.cuh:L7](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/gated-delta-net-mma.cuh#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/gated-delta-net-mma.cuh#L7) — Defines or implements ggml_cuda_gdn_mma_args at L7.
- [ ] [ggml/src/ggml-cuda/ggml-cuda.cu:L108](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/ggml-cuda.cu#L108) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/ggml-cuda.cu#L108) — Defines or implements ggml_cuda_error at L108, ggml_cuda_get_physical_device at L120.
- [ ] [ggml/src/ggml-cuda/graph.cuh:L22](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/graph.cuh#L22) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/graph.cuh#L22) — Defines or implements ggml_cuda_graph_cluster at L22, ggml_cuda_graph_instance at L32.
- [ ] [ggml/src/ggml-cuda/mma.cuh:L28](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mma.cuh#L28) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mma.cuh#L28) — Defines or implements ggml_cuda_movmatrix at L28.
- [ ] [ggml/src/ggml-cuda/mmq-config-ampere.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq-config-ampere.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmq-config-ampere.cuh#L1) — Defines or implements ggml_cuda_mmq_get_config_ampere at L1.
- [ ] [ggml/src/ggml-cuda/mmq-config-blackwell.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq-config-blackwell.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmq-config-blackwell.cuh#L1) — Defines or implements ggml_cuda_mmq_get_config_blackwell at L1.
- [ ] [ggml/src/ggml-cuda/mmq-config-cdna.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq-config-cdna.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmq-config-cdna.cuh#L1) — Defines or implements ggml_cuda_mmq_get_config_cdna at L1.
- [ ] [ggml/src/ggml-cuda/mmq-config-gcn.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq-config-gcn.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmq-config-gcn.cuh#L1) — Defines or implements ggml_cuda_mmq_get_config_gcn at L1.
- [ ] [ggml/src/ggml-cuda/mmq-config-pascal-dp4a.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq-config-pascal-dp4a.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmq-config-pascal-dp4a.cuh#L1) — Defines or implements ggml_cuda_mmq_get_config_pascal_dp4a at L1.
- [ ] [ggml/src/ggml-cuda/mmq-config-pascal-older.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq-config-pascal-older.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmq-config-pascal-older.cuh#L1) — Defines or implements ggml_cuda_mmq_get_config_pascal_older at L1.
- [ ] [ggml/src/ggml-cuda/mmq-config-rdna2.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq-config-rdna2.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmq-config-rdna2.cuh#L1) — Defines or implements ggml_cuda_mmq_get_config_rdna2 at L1.
- [ ] [ggml/src/ggml-cuda/mmq-config-rdna3-5.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq-config-rdna3-5.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmq-config-rdna3-5.cuh#L1) — Defines or implements ggml_cuda_mmq_get_config_rdna3_5 at L1.
- [ ] [ggml/src/ggml-cuda/mmq-config-rdna3.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq-config-rdna3.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmq-config-rdna3.cuh#L1) — Defines or implements ggml_cuda_mmq_get_config_rdna3 at L1.
- [ ] [ggml/src/ggml-cuda/mmq-config-rdna4.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq-config-rdna4.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmq-config-rdna4.cuh#L1) — Defines or implements ggml_cuda_mmq_get_config_rdna4 at L1.
- [ ] [ggml/src/ggml-cuda/mmq-load-tiles.cuh:L633](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq-load-tiles.cuh#L633) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmq-load-tiles.cuh#L633) — Defines or implements unpack_scales_q3_K at L633, unpack_scales_q45_K at L736.
- [ ] [ggml/src/ggml-cuda/mmq-vec-dot.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq-vec-dot.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmq-vec-dot.cuh#L1) — CUDA operation/kernel or device helper for the named operation; pair it with dispatch and correctness tests.
- [ ] [ggml/src/ggml-cuda/reduce_rows.cuh:L3](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/reduce_rows.cuh#L3) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/reduce_rows.cuh#L3) — Defines or implements reduce_row_f32 at L3, reduce_rows_f32 at L38.
- [ ] [ggml/src/ggml-cuda/vecdotq.cuh:L7](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/vecdotq.cuh#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/vecdotq.cuh#L7) — Defines or implements get_int_b1 at L7, get_int_b2 at L18.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
