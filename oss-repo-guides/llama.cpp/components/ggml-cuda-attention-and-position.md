# GGML CUDA Attention And Position

This CUDA module participates in GGML graph execution. The backend checks operation support and tensor placement, selects a device implementation, then launches operation-specific kernels. Paired source/header files define wrappers and helpers; template instances materialize supported type/layout combinations. Keep graph dimensions, strides, quantized blocks, launch geometry, and capability checks visible.

**Scope:** 9 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [GGML Backend Scheduler And Allocation](ggml-backend-scheduler-and-allocation.md), [GGML Public Headers](ggml-public-headers.md), [GGML Quantization Reference And Types](ggml-quantization-reference-and-types.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Concrete flash-attention path

Attention dispatch checks Q/K/V shapes, mask/bias, KV type, and device support before selecting a kernel. The selector is [flash-attention kernel selector](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/fattn.cu#L579); the dispatch switch is [flash-attention launch selection](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/fattn.cu#L838). In the vector kernel, thread/lane/warp and block indices map to sequence/group work and shared reductions ([thread-to-data mapping](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/fattn.cu#L18)). Compare supported predicates with launch behavior and tests.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [ggml/src/ggml-cuda/fattn-tile.cu:L5](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/fattn-tile.cu#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/fattn-tile.cu#L5) — Defines or implements ggml_cuda_flash_attn_ext_tile_switch_head_size at L5, ggml_cuda_flash_attn_ext_tile at L62.
- [ ] [ggml/src/ggml-cuda/fattn-tile.cuh:L21](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/fattn-tile.cuh#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/fattn-tile.cuh#L21) — Defines or implements ggml_cuda_fattn_tile_get_config_nvidia_fp16 at L21, GGML_CUDA_FATTN_TILE_CONFIG_CASE at L22.
- [ ] [ggml/src/ggml-cuda/fattn-vec.cuh:L4](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/fattn-vec.cuh#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/fattn-vec.cuh#L4) — Defines or implements ggml_cuda_fattn_vec_get_nthreads_host at L4, ggml_cuda_fattn_vec_get_nthreads_device at L9.
- [ ] [ggml/src/ggml-cuda/fattn.cu:L12](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/fattn.cu#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/fattn.cu#L12) — Defines or implements __launch_bounds__ at L12, ggml_cuda_flash_attn_ext_mma_f16_shall_use_sparse at L130.
- [ ] [ggml/src/ggml-cuda/fattn.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/fattn.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/fattn.cuh#L1) — CUDA operation/kernel or device helper for the named operation; pair it with dispatch and correctness tests.
- [ ] [ggml/src/ggml-cuda/rope.cu:L6](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/rope.cu#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/rope.cu#L6) — Defines or implements rope_corr_dims at L6, mrope_sections at L11.
- [ ] [ggml/src/ggml-cuda/rope.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/rope.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/rope.cuh#L1) — CUDA operation/kernel or device helper for the named operation; pair it with dispatch and correctness tests.
- [ ] [ggml/src/ggml-cuda/softmax.cu:L16](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/softmax.cu#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/softmax.cu#L16) — Defines or implements t2f32 at L16, soft_max_params at L25.
- [ ] [ggml/src/ggml-cuda/softmax.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/softmax.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/softmax.cuh#L1) — CUDA operation/kernel or device helper for the named operation; pair it with dispatch and correctness tests.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 30 — FlashAttention Evolution](../../../originals/inference-engineering-curriculum/modules/30-flashattention-evolution.md)

### Combined weekly plans
- [Week 21: Online softmax and efficient attention](../../../weeks/week-21.md)
