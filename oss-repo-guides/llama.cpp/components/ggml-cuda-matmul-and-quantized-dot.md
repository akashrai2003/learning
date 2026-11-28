# GGML CUDA Matmul And Quantized Dot

This CUDA module participates in GGML graph execution. The backend checks operation support and tensor placement, selects a device implementation, then launches operation-specific kernels. Paired source/header files define wrappers and helpers; template instances materialize supported type/layout combinations. Keep graph dimensions, strides, quantized blocks, launch geometry, and capability checks visible.

**Scope:** 14 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [GGML Backend Scheduler And Allocation](ggml-backend-scheduler-and-allocation.md), [GGML Public Headers](ggml-public-headers.md), [GGML Quantization Reference And Types](ggml-quantization-reference-and-types.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Concrete quantized matmul path

[mmq type switch](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq.cu#L8) maps a GGML quant type to a templated specialization. The wrapper prepares/quantizes the activation side and carries dimensions/strides in its arguments; a CUDA launch is formed in [tiled MMQ kernel launch](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq.cuh#L1525). Follow block layout, tile dimensions, shared-memory bytes, stream, and fallback. The Q-format consumed here must match the reference/CPU block contract.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [ggml/src/ggml-cuda/mmf.cu:L5](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmf.cu#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmf.cu#L5) — Defines or implements mmf_get_rows_per_block at L5, ggml_cuda_mul_mat_f at L13.
- [ ] [ggml/src/ggml-cuda/mmf.cuh:L13](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmf.cuh#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmf.cuh#L13) — Defines or implements mmf_get_max_block_size at L13, mmf_get_padding at L21.
- [ ] [ggml/src/ggml-cuda/mmid.cu:L5](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmid.cu#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmid.cu#L5) — Defines or implements mm_ids_helper_store at L5, it at L12.
- [ ] [ggml/src/ggml-cuda/mmid.cuh:L3](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmid.cuh#L3) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmid.cuh#L3) — Defines or implements ggml_cuda_mm_id_tile_spec at L3.
- [ ] [ggml/src/ggml-cuda/mmq-few.cu:L24](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq-few.cu#L24) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmq-few.cu#L24) — Defines or implements mmq_few_unit_size_of at L24, mmq_few_unit_size at L29.
- [ ] [ggml/src/ggml-cuda/mmq-few.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq-few.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmq-few.cuh#L1) — CUDA operation/kernel or device helper for the named operation; pair it with dispatch and correctness tests.
- [ ] [ggml/src/ggml-cuda/mmq.cu:L8](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq.cu#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmq.cu#L8) — Defines or implements ggml_cuda_mul_mat_q_switch_type at L8, ggml_cuda_mmq_get_prec_env at L94.
- [ ] [ggml/src/ggml-cuda/mmq.cuh:L22](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmq.cuh#L22) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmq.cuh#L22) — Defines or implements mmq_q8_1_ds_layout at L22, block_q8_1_mmq at L31.
- [ ] [ggml/src/ggml-cuda/mmvf.cu:L8](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmvf.cu#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmvf.cu#L8) — Defines or implements mmvf_load_fp8x2 at L8, constexpr at L43.
- [ ] [ggml/src/ggml-cuda/mmvf.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmvf.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmvf.cuh#L1) — CUDA operation/kernel or device helper for the named operation; pair it with dispatch and correctness tests.
- [ ] [ggml/src/ggml-cuda/mmvq.cu:L14](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmvq.cu#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmvq.cu#L14) — Defines or implements mmvq_should_prefetch at L14, get_vec_dot_q_cuda at L36.
- [ ] [ggml/src/ggml-cuda/mmvq.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/mmvq.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/mmvq.cuh#L1) — CUDA operation/kernel or device helper for the named operation; pair it with dispatch and correctness tests.
- [ ] [ggml/src/ggml-cuda/out-prod.cu:L27](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/out-prod.cu#L27) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/out-prod.cu#L27) — Defines or implements ggml_cuda_out_prod at L27.
- [ ] [ggml/src/ggml-cuda/out-prod.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/out-prod.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/out-prod.cuh#L1) — CUDA operation/kernel or device helper for the named operation; pair it with dispatch and correctness tests.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
