# Vllm / Models / Common

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 8

## Component responsibility

This guide groups the tracked files owned by `vllm/models/common` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/models/common/__init__.py#L1`](../../../../OSS/vllm/vllm/models/common/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/models/common/ops/__init__.py#L1`](../../../../OSS/vllm/vllm/models/common/ops/__init__.py#L1) | Ops shared across model implementations. |
| [`vllm/models/common/ops/fused_allreduce_rms_norm.py#L26`](../../../../OSS/vllm/vllm/models/common/ops/fused_allreduce_rms_norm.py#L26) | Fused all-reduce + residual-add + RMSNorm for eager model paths. **Symbols:** `_zero_residual` (L26), `fused_allreduce_rms_norm` (L40). |
| [`vllm/models/common/ops/fused_qk_rmsnorm.py#L19`](../../../../OSS/vllm/vllm/models/common/ops/fused_qk_rmsnorm.py#L19) | Python implementation module: FusedQKVRMSNormKernel, CompileKey, kernel, dispatch, get_warmup_keys, warmup_inputs. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `FusedQKVRMSNormKernel` (L19), `CompileKey` (L21), `kernel` (L35), `dispatch` (L92), `get_warmup_keys` (L113), `warmup_inputs` (L133), `__call__` (L167), `fused_q_kv_rmsnorm` (L195). |
| [`vllm/models/common/ops/gemm_rs_ar.py#L28`](../../../../OSS/vllm/vllm/models/common/ops/gemm_rs_ar.py#L28) | SM100 BF16 GEMM with fused tensor-parallel reduce-scatter/all-reduce. **Symbols:** `nanosleep` (L28), `multimem_ld_reduce_16B` (L33), `multimem_st_16B` (L69), `Sm100GemmRsArBF16` (L86), `__init__` (L87), `prepare_tma` (L107), `__call__` (L123), `kernel` (L165). |
| [`vllm/models/common/ops/moe_tail_fusion/__init__.py#L1`](../../../../OSS/vllm/vllm/models/common/ops/moe_tail_fusion/__init__.py#L1) | Building blocks shared by the CuTe DSL kernels that fuse a MoE layer's tail |
| [`vllm/models/common/ops/moe_tail_fusion/primitives.py#L35`](../../../../OSS/vllm/vllm/models/common/ops/moe_tail_fusion/primitives.py#L35) | CuTe DSL primitives shared by the fused MoE-tail kernels: PTX loads and **Symbols:** `_asm` (L35), `load_global_u32x4` (L55), `load_global_u32x2` (L92), `load_global_u64` (L116), `load_global_bf16_as_f32` (L132), `load_volatile_u32` (L148), `store_global_u32x4` (L164), `store_global_u32x2` (L187). |
| [`vllm/models/common/ops/sequence_parallel.py#L17`](../../../../OSS/vllm/vllm/models/common/ops/sequence_parallel.py#L17) | Whether a batch of `num_tokens` shards the stream along the sequence. **Symbols:** `_custom_collective` (L17), `is_sequence_parallel_active` (L26), `sp_all_gather` (L39), `_has_fused_all_gather_matmul` (L52), `can_sp_all_gather_matmul` (L60), `sp_all_gather_matmul` (L71), `sp_reduce_scatter` (L82), `sp_shard` (L94). |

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

**Coverage ledger:** 8 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
