# Csrc / Attention

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 38

## Component responsibility

This guide groups the tracked files owned by `csrc/attention` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`csrc/attention/dcp_utils/dcp_direct_a2a_lse_reduce.cu#L1`](../../../../OSS/vllm/csrc/attention/dcp_utils/dcp_direct_a2a_lse_reduce.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dcp_utils/dcp_direct_common.cuh#L1`](../../../../OSS/vllm/csrc/attention/dcp_utils/dcp_direct_common.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dcp_utils/dcp_direct_kv_gather.cu#L1`](../../../../OSS/vllm/csrc/attention/dcp_utils/dcp_direct_kv_gather.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dcp_utils/dcp_direct_q_gather.cu#L1`](../../../../OSS/vllm/csrc/attention/dcp_utils/dcp_direct_q_gather.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/fused_mqa_topk/candidates.cuh#L1`](../../../../OSS/vllm/csrc/attention/dsa/fused_mqa_topk/candidates.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/fused_mqa_topk/common.cuh#L1`](../../../../OSS/vllm/csrc/attention/dsa/fused_mqa_topk/common.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/fused_mqa_topk/constants.h#L1`](../../../../OSS/vllm/csrc/attention/dsa/fused_mqa_topk/constants.h#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/fused_mqa_topk/deep_gemm_compat.cuh#L1`](../../../../OSS/vllm/csrc/attention/dsa/fused_mqa_topk/deep_gemm_compat.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/fused_mqa_topk/dense_scan.cuh#L1`](../../../../OSS/vllm/csrc/attention/dsa/fused_mqa_topk/dense_scan.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/fused_mqa_topk/fused_mqa_topk.cu#L1`](../../../../OSS/vllm/csrc/attention/dsa/fused_mqa_topk/fused_mqa_topk.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/fused_mqa_topk/persistent_epoch.inc#L1`](../../../../OSS/vllm/csrc/attention/dsa/fused_mqa_topk/persistent_epoch.inc#L1) | Tracked support artifact; identify its producer, consumer, provenance, and whether it is source, generated data, or binary content. |
| [`csrc/attention/dsa/fused_mqa_topk/persistent_kernel.cuh#L1`](../../../../OSS/vllm/csrc/attention/dsa/fused_mqa_topk/persistent_kernel.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/fused_mqa_topk/rescan.cuh#L1`](../../../../OSS/vllm/csrc/attention/dsa/fused_mqa_topk/rescan.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/fused_mqa_topk/select.cuh#L1`](../../../../OSS/vllm/csrc/attention/dsa/fused_mqa_topk/select.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/topk/cooperative_topk.cu#L1`](../../../../OSS/vllm/csrc/attention/dsa/topk/cooperative_topk.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/topk/cooperative_topk.cuh#L1`](../../../../OSS/vllm/csrc/attention/dsa/topk/cooperative_topk.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/topk/cooperative_topk_overflow.cuh#L1`](../../../../OSS/vllm/csrc/attention/dsa/topk/cooperative_topk_overflow.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/topk/persistent_topk.cuh#L1`](../../../../OSS/vllm/csrc/attention/dsa/topk/persistent_topk.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/topk/persistent_topk_overflow.cuh#L1`](../../../../OSS/vllm/csrc/attention/dsa/topk/persistent_topk_overflow.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/topk/sampled_topk.cuh#L1`](../../../../OSS/vllm/csrc/attention/dsa/topk/sampled_topk.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/topk/top_k_per_row.cu#L1`](../../../../OSS/vllm/csrc/attention/dsa/topk/top_k_per_row.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/topk/topk.cu#L1`](../../../../OSS/vllm/csrc/attention/dsa/topk/topk.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/topk/topk_histogram_4096.cuh#L1`](../../../../OSS/vllm/csrc/attention/dsa/topk/topk_histogram_4096.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/dsa/topk/topk_histogram_4096_overflow.cuh#L1`](../../../../OSS/vllm/csrc/attention/dsa/topk/topk_histogram_4096_overflow.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/merge_attn_states.cu#L1`](../../../../OSS/vllm/csrc/attention/merge_attn_states.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/mla/cutlass_sm100_mla/device/sm100_mla.hpp#L70`](../../../../OSS/vllm/csrc/attention/mla/cutlass_sm100_mla/device/sm100_mla.hpp#L70) | Native/CUDA source or interface: Kernel_, MLA. Pair declarations, dispatch, build source registration, and correctness tests. **Symbols:** `Kernel_` (L70), `MLA` (L72). |
| [`csrc/attention/mla/cutlass_sm100_mla/kernel/sm100_fmha_mla_reduction.hpp#L48`](../../../../OSS/vllm/csrc/attention/mla/cutlass_sm100_mla/kernel/sm100_fmha_mla_reduction.hpp#L48) | Native/CUDA source or interface: ElementOut, ElementAcc, ElementScale. Pair declarations, dispatch, build source registration, and correctness tests. **Symbols:** `ElementOut` (L48), `ElementAcc` (L49), `ElementScale` (L50). |
| [`csrc/attention/mla/cutlass_sm100_mla/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L58`](../../../../OSS/vllm/csrc/attention/mla/cutlass_sm100_mla/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L58) | Native/CUDA source or interface: TileShape, Element_, ElementAcc_, ElementOut_, ElementLSE_, TileScheduler. Pair declarations, dispatch, build source registration, and correctness tests. **Symbols:** `TileShape` (L58), `Element_` (L59), `ElementAcc_` (L60), `ElementOut_` (L61), `ElementLSE_` (L62), `TileScheduler` (L63). |
| [`csrc/attention/mla/cutlass_sm100_mla/kernel/sm100_mla_tile_scheduler.hpp#L1`](../../../../OSS/vllm/csrc/attention/mla/cutlass_sm100_mla/kernel/sm100_mla_tile_scheduler.hpp#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/mla/sm100_cutlass_mla_kernel.cu#L1`](../../../../OSS/vllm/csrc/attention/mla/sm100_cutlass_mla_kernel.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/octave_arch.cuh#L1`](../../../../OSS/vllm/csrc/attention/octave_arch.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/octave_attn.cu#L1`](../../../../OSS/vllm/csrc/attention/octave_attn.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/octave_decode_mfma_cdna.cu#L1`](../../../../OSS/vllm/csrc/attention/octave_decode_mfma_cdna.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/octave_decode_wmma_rdna3.cu#L1`](../../../../OSS/vllm/csrc/attention/octave_decode_wmma_rdna3.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/octave_format.cuh#L1`](../../../../OSS/vllm/csrc/attention/octave_format.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/octave_prefill_cdna.cu#L1`](../../../../OSS/vllm/csrc/attention/octave_prefill_cdna.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/octave_prefill_rdna3.cu#L1`](../../../../OSS/vllm/csrc/attention/octave_prefill_rdna3.cu#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/attention/octave_torch_bindings.cpp#L1`](../../../../OSS/vllm/csrc/attention/octave_torch_bindings.cpp#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |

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

**Coverage ledger:** 38 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 35 — GPU Architecture and Blackwell](../../../originals/inference-engineering-curriculum/modules/35-gpu-architecture-and-blackwell.md)

### Combined weekly plans
- [Week 17: Triton fundamentals and one fused operator](../../../weeks/week-17.md)
- [Week 19: CUDA programming and memory movement](../../../weeks/week-19.md)
