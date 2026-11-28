# GGML CUDA Recurrent And Sequence Kernels

This CUDA module participates in GGML graph execution. The backend checks operation support and tensor placement, selects a device implementation, then launches operation-specific kernels. Paired source/header files define wrappers and helpers; template instances materialize supported type/layout combinations. Keep graph dimensions, strides, quantized blocks, launch geometry, and capability checks visible.

**Scope:** 16 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [GGML Backend Scheduler And Allocation](ggml-backend-scheduler-and-allocation.md), [GGML Public Headers](ggml-public-headers.md), [GGML Quantization Reference And Types](ggml-quantization-reference-and-types.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Sequence state on device

These kernels implement stateful or scan-like operations used by recurrent/hybrid model graphs. Read input/output state layout and sequence-dimension contracts from the GGML operation, then match each launch to row/head/sequence indexing. Compare state updates and boundary cases with backend-operation tests and the architecture graph that supplies them.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [ggml/src/ggml-cuda/dsv4-hc.cu:L8](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/dsv4-hc.cu#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/dsv4-hc.cu#L8) — Defines or implements dsv4_hc_comb_norm_cols at L8, dsv4_hc_comb_norm_rows at L22.
- [ ] [ggml/src/ggml-cuda/dsv4-hc.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/dsv4-hc.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/dsv4-hc.cuh#L1) — CUDA operation/kernel or device helper for the named operation; pair it with dispatch and correctness tests.
- [ ] [ggml/src/ggml-cuda/gated_delta_net.cu:L10](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/gated_delta_net.cu#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/gated_delta_net.cu#L10) — Defines or implements gdn_replay_args at L10, __launch_bounds__ at L28.
- [ ] [ggml/src/ggml-cuda/gated_delta_net.cuh:L5](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/gated_delta_net.cuh#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/gated_delta_net.cuh#L5) — Defines or implements ggml_cuda_gated_delta_net_fused_cache at L5.
- [ ] [ggml/src/ggml-cuda/gla.cu:L64](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/gla.cu#L64) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/gla.cu#L64) — Defines or implements ggml_cuda_op_gated_linear_attn at L64.
- [ ] [ggml/src/ggml-cuda/gla.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/gla.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/gla.cuh#L1) — CUDA operation/kernel or device helper for the named operation; pair it with dispatch and correctness tests.
- [ ] [ggml/src/ggml-cuda/inkling2.cu:L59](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/inkling2.cu#L59) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/inkling2.cu#L59) — Defines or implements short_conv_f32 at L59, constexpr at L106.
- [ ] [ggml/src/ggml-cuda/inkling2.cuh:L21](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/inkling2.cuh#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/inkling2.cuh#L21) — Defines or implements ggml_cuda_short_conv_args at L21.
- [ ] [ggml/src/ggml-cuda/lightning-indexer.cu:L75](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/lightning-indexer.cu#L75) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/lightning-indexer.cu#L75) — Defines or implements constexpr at L75.
- [ ] [ggml/src/ggml-cuda/lightning-indexer.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/lightning-indexer.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/lightning-indexer.cuh#L1) — CUDA operation/kernel or device helper for the named operation; pair it with dispatch and correctness tests.
- [ ] [ggml/src/ggml-cuda/ssm-conv.cu:L162](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/ssm-conv.cu#L162) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/ssm-conv.cu#L162) — Defines or implements ggml_cuda_op_ssm_conv at L162.
- [ ] [ggml/src/ggml-cuda/ssm-conv.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/ssm-conv.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/ssm-conv.cuh#L1) — CUDA operation/kernel or device helper for the named operation; pair it with dispatch and correctness tests.
- [ ] [ggml/src/ggml-cuda/ssm-scan.cu:L34](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/ssm-scan.cu#L34) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/ssm-scan.cu#L34) — Defines or implements __launch_bounds__ at L34, GGML_CUDA_CC_IS_NVIDIA at L864.
- [ ] [ggml/src/ggml-cuda/ssm-scan.cuh:L4](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/ssm-scan.cuh#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/ssm-scan.cuh#L4) — Defines or implements ggml_cuda_ssm_scan_fused_cache at L4.
- [ ] [ggml/src/ggml-cuda/wkv.cu:L5](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/wkv.cu#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/wkv.cu#L5) — Defines or implements rwkv_wkv_f32 at L5, rwkv_wkv7_f32 at L69.
- [ ] [ggml/src/ggml-cuda/wkv.cuh:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/wkv.cuh#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/wkv.cuh#L1) — CUDA operation/kernel or device helper for the named operation; pair it with dispatch and correctness tests.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
