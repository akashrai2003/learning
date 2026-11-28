# Csrc / Rocm

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 47

## Component responsibility

This guide groups the tracked files owned by `csrc/rocm` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`csrc/rocm/.gitignore#L1`](../../../../OSS/vllm/csrc/rocm/.gitignore#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`csrc/rocm/attention_dispatch.cu#L1`](../../../../OSS/vllm/csrc/rocm/attention_dispatch.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/attention_kernels.cuh#L1`](../../../../OSS/vllm/csrc/rocm/attention_kernels.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/dispatch_utils.h#L1`](../../../../OSS/vllm/csrc/rocm/dispatch_utils.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/generate_paged_attn.py#L170`](../../../../OSS/vllm/csrc/rocm/generate_paged_attn.py#L170) | Generate the ROCm paged attention translation units and their dispatch. **Symbols:** `variant_name` (L170), `entry_point` (L244), `block_size_switch` (L248), `group_variants` (L280), `generate_dispatch` (L293), `generate_entries` (L362), `generate_tu` (L370), `remove_old_files` (L374). |
| [`csrc/rocm/moe_q_gemm_rdna3.cu#L1`](../../../../OSS/vllm/csrc/rocm/moe_q_gemm_rdna3.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/moe_w4a8_decode_rdna3.cu#L1`](../../../../OSS/vllm/csrc/rocm/moe_w4a8_decode_rdna3.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/mxfp4_w4a8_gemv_rdna3.cu#L1`](../../../../OSS/vllm/csrc/rocm/mxfp4_w4a8_gemv_rdna3.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/ops.h#L1`](../../../../OSS/vllm/csrc/rocm/ops.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/q_gemm_rdna3.cu#L1`](../../../../OSS/vllm/csrc/rocm/q_gemm_rdna3.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/q_gemm_rdna3_wmma.cu#L1`](../../../../OSS/vllm/csrc/rocm/q_gemm_rdna3_wmma.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/qdq_4_rdna3.cuh#L1`](../../../../OSS/vllm/csrc/rocm/qdq_4_rdna3.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/quickreduce/base.h#L1`](../../../../OSS/vllm/csrc/rocm/quickreduce/base.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/quickreduce/custom_quickreduce.cu#L1`](../../../../OSS/vllm/csrc/rocm/quickreduce/custom_quickreduce.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/quickreduce/quick_reduce.h#L1`](../../../../OSS/vllm/csrc/rocm/quickreduce/quick_reduce.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/quickreduce/quick_reduce_impl.cuh#L1`](../../../../OSS/vllm/csrc/rocm/quickreduce/quick_reduce_impl.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/quickreduce/torch_bindings.cpp#L1`](../../../../OSS/vllm/csrc/rocm/quickreduce/torch_bindings.cpp#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/rdna35_gdn_chunked.cu#L1`](../../../../OSS/vllm/csrc/rocm/rdna35_gdn_chunked.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/rdna_attn_common.cuh#L1`](../../../../OSS/vllm/csrc/rocm/rdna_attn_common.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/rdna_attn_instances.cuh#L1`](../../../../OSS/vllm/csrc/rocm/rdna_attn_instances.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/rdna_attn_launch.h#L1`](../../../../OSS/vllm/csrc/rocm/rdna_attn_launch.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/rdna_attn_types.h#L1`](../../../../OSS/vllm/csrc/rocm/rdna_attn_types.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/rdna_decode_attn.cu#L1`](../../../../OSS/vllm/csrc/rocm/rdna_decode_attn.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/rdna_decode_batch_configs.h#L1`](../../../../OSS/vllm/csrc/rocm/rdna_decode_batch_configs.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/rdna_decode_configs.h#L1`](../../../../OSS/vllm/csrc/rocm/rdna_decode_configs.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/rdna_prefill_attn.cu#L1`](../../../../OSS/vllm/csrc/rocm/rdna_prefill_attn.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/rdna_prefill_batch_configs.h#L1`](../../../../OSS/vllm/csrc/rocm/rdna_prefill_batch_configs.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/rdna_prefill_configs.h#L1`](../../../../OSS/vllm/csrc/rocm/rdna_prefill_configs.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/rdna_registry.cu#L1`](../../../../OSS/vllm/csrc/rocm/rdna_registry.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/skinny_gemms.cuh#L1`](../../../../OSS/vllm/csrc/rocm/skinny_gemms.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/skinny_gemms_int4.cuh#L1`](../../../../OSS/vllm/csrc/rocm/skinny_gemms_int4.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/skinny_gemms_int4.h#L1`](../../../../OSS/vllm/csrc/rocm/skinny_gemms_int4.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/skinny_gemms_int4_api.cu#L1`](../../../../OSS/vllm/csrc/rocm/skinny_gemms_int4_api.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/skinny_gemms_int4_n1.cu#L1`](../../../../OSS/vllm/csrc/rocm/skinny_gemms_int4_n1.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/skinny_gemms_int4_n2.cu#L1`](../../../../OSS/vllm/csrc/rocm/skinny_gemms_int4_n2.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/skinny_gemms_int4_n3.cu#L1`](../../../../OSS/vllm/csrc/rocm/skinny_gemms_int4_n3.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/skinny_gemms_int4_n4.cu#L1`](../../../../OSS/vllm/csrc/rocm/skinny_gemms_int4_n4.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/skinny_gemms_int4_n5.cu#L1`](../../../../OSS/vllm/csrc/rocm/skinny_gemms_int4_n5.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/skinny_gemms_int4_n6.cu#L1`](../../../../OSS/vllm/csrc/rocm/skinny_gemms_int4_n6.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/skinny_gemms_int4_n7.cu#L1`](../../../../OSS/vllm/csrc/rocm/skinny_gemms_int4_n7.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/skinny_gemms_int4_n8.cu#L1`](../../../../OSS/vllm/csrc/rocm/skinny_gemms_int4_n8.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/skinny_gemms_llmm1.cu#L1`](../../../../OSS/vllm/csrc/rocm/skinny_gemms_llmm1.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/skinny_gemms_swmmac.cu#L1`](../../../../OSS/vllm/csrc/rocm/skinny_gemms_swmmac.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/skinny_gemms_wvsplitk.cu#L1`](../../../../OSS/vllm/csrc/rocm/skinny_gemms_wvsplitk.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/skinny_gemms_wvsplitkq.cu#L1`](../../../../OSS/vllm/csrc/rocm/skinny_gemms_wvsplitkq.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/skinny_gemms_wvsplitkrc.cu#L1`](../../../../OSS/vllm/csrc/rocm/skinny_gemms_wvsplitkrc.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/rocm/torch_bindings.cpp#L1`](../../../../OSS/vllm/csrc/rocm/torch_bindings.cpp#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |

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

**Coverage ledger:** 47 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
