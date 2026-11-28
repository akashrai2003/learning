# Vllm / Cute Utils

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 5

## Component responsibility

This guide groups the tracked files owned by `vllm/cute_utils` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/cute_utils/__init__.py#L26`](../../../../OSS/vllm/vllm/cute_utils/__init__.py#L26) | A simple helper that wraps group_modes() and tma_partition() **Symbols:** `torch_to_cute_dtype` (L26), `recast_val` (L47), `to_cta0_smem` (L52), `simple_tma_copy` (L63), `fence_before_tma_store` (L103), `mma_sync` (L118), `_bf16x2_unary` (L163), `_bf16x2_binary` (L177). |
| [`vllm/cute_utils/_tcgen05.py#L23`](../../../../OSS/vllm/vllm/cute_utils/_tcgen05.py#L23) | Python implementation module: _make_tmem_llvm_ptr, alloc, dealloc, make_bf16_idesc, make_sdesc_128B_swizzle, make_mxfp8_idesc. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `_make_tmem_llvm_ptr` (L23), `alloc` (L30), `dealloc` (L47), `make_bf16_idesc` (L57), `make_sdesc_128B_swizzle` (L76), `make_mxfp8_idesc` (L81), `mma_f16` (L86), `mma_ts_f16` (L112). |
| [`vllm/cute_utils/cvt.py#L10`](../../../../OSS/vllm/vllm/cute_utils/cvt.py#L10) | Python implementation module: fp32x2_to_bf16x2, bf16x2_to_fp32x2, fp8x4_to_bf16x4, fp32x2_to_fp8x2, fp8x4_to_fp16x4, fp32x4_to_fp8x4. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `fp32x2_to_bf16x2` (L10), `bf16x2_to_fp32x2` (L23), `fp8x4_to_bf16x4` (L64), `fp32x2_to_fp8x2` (L99), `fp8x4_to_fp16x4` (L115), `fp32x4_to_fp8x4` (L141), `fp32x8_to_fp4x8` (L174). |
| [`vllm/cute_utils/mbarrier.py#L12`](../../../../OSS/vllm/vllm/cute_utils/mbarrier.py#L12) | Python implementation module: _validate, arrive, arrive_expect_tx. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `_validate` (L12), `arrive` (L20), `arrive_expect_tx` (L36). |
| [`vllm/cute_utils/ptx_mem.py#L11`](../../../../OSS/vllm/vllm/cute_utils/ptx_mem.py#L11) | 16-byte global memory accesses at raw (16-byte aligned) addresses. **Symbols:** `ld_global_v4` (L11), `st_global_v4` (L34). |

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

**Coverage ledger:** 5 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
