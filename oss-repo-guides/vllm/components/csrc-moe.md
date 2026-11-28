# Csrc / Moe

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 31

## Component responsibility

This guide groups the tracked files owned by `csrc/moe` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`csrc/moe/fused_globalize_align_block_size.cu#L1`](../../../../OSS/vllm/csrc/moe/fused_globalize_align_block_size.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/grouped_topk_kernels.cu#L223`](../../../../OSS/vllm/csrc/moe/grouped_topk_kernels.cu#L223) | Native/CUDA source or interface: WarpSort, WarpSelect. Pair declarations, dispatch, build source registration, and correctness tests. **Symbols:** `WarpSort` (L223), `WarpSelect` (L257). |
| [`csrc/moe/lut_b_moe_sm107.cu#L1`](../../../../OSS/vllm/csrc/moe/lut_b_moe_sm107.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/marlin_moe_wna16/.gitignore#L1`](../../../../OSS/vllm/csrc/moe/marlin_moe_wna16/.gitignore#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`csrc/moe/marlin_moe_wna16/kernel.h#L1`](../../../../OSS/vllm/csrc/moe/marlin_moe_wna16/kernel.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/marlin_moe_wna16/marlin_template.h#L1`](../../../../OSS/vllm/csrc/moe/marlin_moe_wna16/marlin_template.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/marlin_moe_wna16/ops.cu#L1`](../../../../OSS/vllm/csrc/moe/marlin_moe_wna16/ops.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/moeTopKFuncs.cuh#L1`](../../../../OSS/vllm/csrc/moe/moeTopKFuncs.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/moe_align_sum_kernels.cu#L1`](../../../../OSS/vllm/csrc/moe/moe_align_sum_kernels.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/moe_ops.h#L1`](../../../../OSS/vllm/csrc/moe/moe_ops.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/moe_permute_unpermute_op.cu#L1`](../../../../OSS/vllm/csrc/moe/moe_permute_unpermute_op.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/moe_wna16.cu#L1`](../../../../OSS/vllm/csrc/moe/moe_wna16.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/moe_wna16_utils.h#L6`](../../../../OSS/vllm/csrc/moe/moe_wna16_utils.h#L6) | Native/CUDA source or interface: ScalarType, ScalarType, ScalarType. Pair declarations, dispatch, build source registration, and correctness tests. **Symbols:** `ScalarType` (L6), `ScalarType` (L9), `ScalarType` (L40). |
| [`csrc/moe/muse_spark_routing.cu#L1`](../../../../OSS/vllm/csrc/moe/muse_spark_routing.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/permute_unpermute_kernels/dispatch.h#L1`](../../../../OSS/vllm/csrc/moe/permute_unpermute_kernels/dispatch.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/permute_unpermute_kernels/moe_permute_unpermute_kernel.cu#L1`](../../../../OSS/vllm/csrc/moe/permute_unpermute_kernels/moe_permute_unpermute_kernel.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/permute_unpermute_kernels/moe_permute_unpermute_kernel.h#L25`](../../../../OSS/vllm/csrc/moe/permute_unpermute_kernels/moe_permute_unpermute_kernel.h#L25) | Native/CUDA source or interface: CubKeyValueSorter. Pair declarations, dispatch, build source registration, and correctness tests. **Symbols:** `CubKeyValueSorter` (L25). |
| [`csrc/moe/permute_unpermute_kernels/moe_permute_unpermute_kernel.inl#L1`](../../../../OSS/vllm/csrc/moe/permute_unpermute_kernels/moe_permute_unpermute_kernel.inl#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`csrc/moe/topk_softmax_kernels.cu#L1`](../../../../OSS/vllm/csrc/moe/topk_softmax_kernels.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/topk_softplus_sqrt.cu#L1`](../../../../OSS/vllm/csrc/moe/topk_softplus_sqrt.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/topk_softplus_sqrt_bf16_int32.cu#L1`](../../../../OSS/vllm/csrc/moe/topk_softplus_sqrt_bf16_int32.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/topk_softplus_sqrt_bf16_int64.cu#L1`](../../../../OSS/vllm/csrc/moe/topk_softplus_sqrt_bf16_int64.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/topk_softplus_sqrt_bf16_uint32.cu#L1`](../../../../OSS/vllm/csrc/moe/topk_softplus_sqrt_bf16_uint32.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/topk_softplus_sqrt_f16_int32.cu#L1`](../../../../OSS/vllm/csrc/moe/topk_softplus_sqrt_f16_int32.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/topk_softplus_sqrt_f16_int64.cu#L1`](../../../../OSS/vllm/csrc/moe/topk_softplus_sqrt_f16_int64.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/topk_softplus_sqrt_f16_uint32.cu#L1`](../../../../OSS/vllm/csrc/moe/topk_softplus_sqrt_f16_uint32.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/topk_softplus_sqrt_f32_int32.cu#L1`](../../../../OSS/vllm/csrc/moe/topk_softplus_sqrt_f32_int32.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/topk_softplus_sqrt_f32_int64.cu#L1`](../../../../OSS/vllm/csrc/moe/topk_softplus_sqrt_f32_int64.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/topk_softplus_sqrt_f32_uint32.cu#L1`](../../../../OSS/vllm/csrc/moe/topk_softplus_sqrt_f32_uint32.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/topk_softplus_sqrt_kernels.cuh#L1`](../../../../OSS/vllm/csrc/moe/topk_softplus_sqrt_kernels.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/moe/torch_bindings.cpp#L1`](../../../../OSS/vllm/csrc/moe/torch_bindings.cpp#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |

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

**Coverage ledger:** 31 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
