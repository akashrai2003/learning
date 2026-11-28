# Csrc

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 57

## Component responsibility

This guide groups the tracked files owned by `csrc` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

### A custom operator crosses several contracts before a kernel runs

This page covers the direct files under `csrc/`; grouped kernel families such as attention, MoE and quantization have their own component pages. Start with [`torch_bindings.cpp`](../../../../OSS/vllm/csrc/torch_bindings.cpp#L1-L80) and [`ops.h`](../../../../OSS/vllm/csrc/ops.h#L1-L100): the extension registers native operations and declares callable entry points, while Python wrappers under `vllm/_custom_ops.py` expose the operator to model/layer code. Registration names, argument order, mutation/alias behavior, dtype/device checks and fake/meta behavior form one public-to-runtime contract.

For one operation, trace in this order: Python caller → custom-op wrapper/schema → registration/binding → dispatcher or C++ entry point → shape/dtype/device/stride guard → launch wrapper → CUDA kernel → output and error path → correctness test → build source list. The Python wrapper can be the point where a portable PyTorch fallback exists; do not assume a registered C++ op is the only implementation or that all platforms compile it.

The simple kernels are useful first examples. [`activation_kernels.cu`](../../../../OSS/vllm/csrc/activation_kernels.cu#L1-L100) is a contained path to reason about elementwise indexing and launch geometry. [`cache_kernels.cu`](../../../../OSS/vllm/csrc/cache_kernels.cu#L1-L120) is a stateful example: writes must agree with block-table layout, cache dtype/packing, sequence positions and scheduler ownership. Layernorm/quantization kernels add reduction and rounding contracts. Complex fused kernels should be studied only after you can derive the simple tensor indexing on paper.

#### CUDA code-review checklist

- Derive the grid/block and thread-to-element mapping for a tiny input, including non-divisible tails and masks.
- Record input/output strides, alignment and contiguous assumptions. Verify how the caller enforces them.
- Track accumulation and output precision separately, especially for quantized inputs and reductions.
- Locate every architecture guard and fallback. Verify which variants are compiled, linked and reachable from the dispatcher.
- Check synchronization, stream/graph behavior, temporary-buffer lifetime and whether work is safe under concurrent requests.
- Pair the kernel with a deterministic correctness test and a benchmark that states shapes, dtype, GPU, warmup and synchronization.

The repository's [`csrc/AGENTS.md`](../../../../OSS/vllm/csrc/AGENTS.md) adds important build guidance: each `.cu` translation unit is compiled per target architecture, so it is a unit of build parallelism; split by an instantiation axis such as dtype/head size, not arbitrary line count; never compile a shared function body under different per-file macros because that can violate ODR; and ensure every compiled variant has a dispatch arm and a test. These rules connect kernel organization directly to link correctness and build time.

Read this page with [attention kernels](csrc-attention.md), [MoE kernels](csrc-moe.md), [quantization kernels](csrc-quantization.md), the [attention-backend selection guide](vllm-v1-attention.md), and the model runner's custom-op callers. A contribution that changes only the kernel file often misses the schema, fallback, build registration or CI selection that makes the change real.

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`csrc/AGENTS.md#L1`](../../../../OSS/vllm/csrc/AGENTS.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`csrc/activation_kernels.cu#L1`](../../../../OSS/vllm/csrc/activation_kernels.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/async_util.cuh#L1`](../../../../OSS/vllm/csrc/async_util.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/cache_kernels.cu#L1`](../../../../OSS/vllm/csrc/cache_kernels.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/cache_kernels_fused.cu#L1`](../../../../OSS/vllm/csrc/cache_kernels_fused.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/concat_mla_q.cuh#L1`](../../../../OSS/vllm/csrc/concat_mla_q.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/cub_helpers.h#L1`](../../../../OSS/vllm/csrc/cub_helpers.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/cuda_utils.h#L1`](../../../../OSS/vllm/csrc/cuda_utils.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/cuda_utils_kernels.cu#L1`](../../../../OSS/vllm/csrc/cuda_utils_kernels.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/cuda_vec_utils.cuh#L1`](../../../../OSS/vllm/csrc/cuda_vec_utils.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/cuda_view.cu#L1`](../../../../OSS/vllm/csrc/cuda_view.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/cumem_allocator.cpp#L1`](../../../../OSS/vllm/csrc/cumem_allocator.cpp#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/cumem_allocator_compat.h#L1`](../../../../OSS/vllm/csrc/cumem_allocator_compat.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/custom_all_gather_reduce_scatter.cu#L1`](../../../../OSS/vllm/csrc/custom_all_gather_reduce_scatter.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/custom_all_gather_reduce_scatter.cuh#L1`](../../../../OSS/vllm/csrc/custom_all_gather_reduce_scatter.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/custom_all_gather_reduce_scatter_ops.cpp#L1`](../../../../OSS/vllm/csrc/custom_all_gather_reduce_scatter_ops.cpp#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/custom_all_reduce.cu#L1`](../../../../OSS/vllm/csrc/custom_all_reduce.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/custom_all_reduce.cuh#L83`](../../../../OSS/vllm/csrc/custom_all_reduce.cuh#L83) | Native/CUDA source or interface: CustomAllreduce. Pair declarations, dispatch, build source registration, and correctness tests. **Symbols:** `CustomAllreduce` (L83). |
| [`csrc/custom_collective_common.cuh#L1`](../../../../OSS/vllm/csrc/custom_collective_common.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/dispatch_utils.h#L1`](../../../../OSS/vllm/csrc/dispatch_utils.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/dsv3_fused_a_gemm.cu#L1`](../../../../OSS/vllm/csrc/dsv3_fused_a_gemm.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/flashkda_registration.cpp#L1`](../../../../OSS/vllm/csrc/flashkda_registration.cpp#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/fp32_router_gemm.cu#L1`](../../../../OSS/vllm/csrc/fp32_router_gemm.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/fp32_router_gemm_entry.cu#L1`](../../../../OSS/vllm/csrc/fp32_router_gemm_entry.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/fs_io.cpp#L1`](../../../../OSS/vllm/csrc/fs_io.cpp#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/fused_deepseek_v4_qnorm_rope_kv_insert_kernel.cu#L1`](../../../../OSS/vllm/csrc/fused_deepseek_v4_qnorm_rope_kv_insert_kernel.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/fused_kimi_k3_mla_key_concat_kv_cache_kernel.cu#L1`](../../../../OSS/vllm/csrc/fused_kimi_k3_mla_key_concat_kv_cache_kernel.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/fused_minimax_m3_qknorm_rope_kv_insert_kernel.cu#L1`](../../../../OSS/vllm/csrc/fused_minimax_m3_qknorm_rope_kv_insert_kernel.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/fused_muse_spark_qknorm_rope_kv_insert_api.cu#L1`](../../../../OSS/vllm/csrc/fused_muse_spark_qknorm_rope_kv_insert_api.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/fused_muse_spark_qknorm_rope_kv_insert_entry.h#L1`](../../../../OSS/vllm/csrc/fused_muse_spark_qknorm_rope_kv_insert_entry.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/fused_muse_spark_qknorm_rope_kv_insert_hd128.cu#L1`](../../../../OSS/vllm/csrc/fused_muse_spark_qknorm_rope_kv_insert_hd128.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/fused_muse_spark_qknorm_rope_kv_insert_hd256.cu#L1`](../../../../OSS/vllm/csrc/fused_muse_spark_qknorm_rope_kv_insert_hd256.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/fused_muse_spark_qknorm_rope_kv_insert_hd64.cu#L1`](../../../../OSS/vllm/csrc/fused_muse_spark_qknorm_rope_kv_insert_hd64.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/fused_muse_spark_qknorm_rope_kv_insert_kernel.cuh#L1`](../../../../OSS/vllm/csrc/fused_muse_spark_qknorm_rope_kv_insert_kernel.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/fused_qknorm_rope_cache_kernel.cu#L1`](../../../../OSS/vllm/csrc/fused_qknorm_rope_cache_kernel.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/fused_qknorm_rope_kernel.cu#L1`](../../../../OSS/vllm/csrc/fused_qknorm_rope_kernel.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/hisparse_kernels.cu#L1`](../../../../OSS/vllm/csrc/hisparse_kernels.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/hy_v4_ihc_kernels.cu#L1`](../../../../OSS/vllm/csrc/hy_v4_ihc_kernels.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/launch_bounds_utils.h#L1`](../../../../OSS/vllm/csrc/launch_bounds_utils.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/layernorm_kernels.cu#L1`](../../../../OSS/vllm/csrc/layernorm_kernels.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/layernorm_quant_kernels.cu#L1`](../../../../OSS/vllm/csrc/layernorm_quant_kernels.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/minimax_reduce_rms_kernel.cu#L196`](../../../../OSS/vllm/csrc/minimax_reduce_rms_kernel.cu#L196) | Native/CUDA source or interface: IndexHelper. Pair declarations, dispatch, build source registration, and correctness tests. **Symbols:** `IndexHelper` (L196). |
| [`csrc/minimax_reduce_rms_kernel.h#L1`](../../../../OSS/vllm/csrc/minimax_reduce_rms_kernel.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/mnnvl_lamport.cuh#L1`](../../../../OSS/vllm/csrc/mnnvl_lamport.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/muse_spark_mul_tanh_soft_cap_kernel.cu#L1`](../../../../OSS/vllm/csrc/muse_spark_mul_tanh_soft_cap_kernel.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/ngram_embedding_kernels.cu#L1`](../../../../OSS/vllm/csrc/ngram_embedding_kernels.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/nvfp4_ds_mla_cache.h#L1`](../../../../OSS/vllm/csrc/nvfp4_ds_mla_cache.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/nvfp4_ds_mla_cache_kernels.cu#L1`](../../../../OSS/vllm/csrc/nvfp4_ds_mla_cache_kernels.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/nvfp4_kv_cache_kernels.cu#L1`](../../../../OSS/vllm/csrc/nvfp4_kv_cache_kernels.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/ops.h#L1`](../../../../OSS/vllm/csrc/ops.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/pos_encoding_kernels.cu#L1`](../../../../OSS/vllm/csrc/pos_encoding_kernels.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/sampler.cu#L1`](../../../../OSS/vllm/csrc/sampler.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/spinloop.cpp#L1`](../../../../OSS/vllm/csrc/spinloop.cpp#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/torch_bindings.cpp#L1`](../../../../OSS/vllm/csrc/torch_bindings.cpp#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/torch_utils.h#L1`](../../../../OSS/vllm/csrc/torch_utils.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/type_convert.cuh#L1`](../../../../OSS/vllm/csrc/type_convert.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/vocab_parallel_embedding_kernels.cu#L1`](../../../../OSS/vllm/csrc/vocab_parallel_embedding_kernels.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 57 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
