# KV memory/cache: pool host

**Scope:** python/sglang/srt/mem_cache/pool_host · **Tracked files:** 18 · **Revision:** 0d311f2508d8

KV pools, allocators, radix trees, host storage, and eviction policies coordinate device-state lifetime and cache reuse. Read owners and lock/refcount transitions with allocator tests.

## How the files collaborate

Read the interface and the state owner before the tree algorithm: request-token mapping and physical KV allocator are separate from logical prefix nodes. Follow match → lock/refcount → insert → eviction → allocator release, and verify each transition with the nearest cache/pool test. Page alignment and in-flight references constrain correctness.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 18 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/mem_cache/pool_host/__init__.py :L1-L10](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/__init__.py#L1-L10) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/mem_cache/pool_host/_kvcacheio.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/_kvcacheio.py#L21-L45) | .py | doc: `sgl_kernel.kvcacheio` KV-transfer ops for XPU, from the sgl-kernel-xpu wheel. defines: unavailable_stub, require_kvcacheio_ops |
| [python/sglang/srt/mem_cache/pool_host/base.py :L47-L71](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/base.py#L47-L71) | .py | defines: prepare_page_unified_write_back_staging, uses_shared_host_layout, shared_host_layout_domains, host_memory_budget_scope, ranks_per_host, _hugetlb_supported, _hugetlb_page_size_and_m… |
| [python/sglang/srt/mem_cache/pool_host/common.py :L36-L60](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/common.py#L36-L60) | .py | defines: HostTensorAllocator, ShmHostTensorAllocator, _get_allocator_class_from_storage, get_allocator_from_storage, get_allocator_type, get_storage_page_align, get_allocator_class_from_sto… |
| [python/sglang/srt/mem_cache/pool_host/dsa.py :L62-L86](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/dsa.py#L62-L86) | .py | defines: DSAIndexerPoolHost |
| [python/sglang/srt/mem_cache/pool_host/group.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/group.py#L21-L45) | .py | defines: PoolEntry, HostPoolGroup |
| [python/sglang/srt/mem_cache/pool_host/hisparse.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/hisparse.py#L11-L35) | .py | defines: HiSparseHostPoolMixin |
| [python/sglang/srt/mem_cache/pool_host/mamba.py :L61-L85](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/mamba.py#L61-L85) | .py | defines: MambaPoolHost |
| [python/sglang/srt/mem_cache/pool_host/mha.py :L103-L127](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/mha.py#L103-L127) | .py | defines: prepare_mha_write_back_staging, MHATokenToKVPoolHost, MHATokenToKOnlyPoolHost, HiSparseMHATokenToKVPoolHost, AsymmetricMHATokenToKVPoolHost, get_mha_host_pool_cls |
| [python/sglang/srt/mem_cache/pool_host/mha_mxfp8.py :L38-L62](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/mha_mxfp8.py#L38-L62) | .py | doc: Host (L2) pool for the MXFP8 block-scaled MHA KV cache. defines: MHATokenToKVPoolMXFP8Host, NPUModelSlimMXFP8KDynamicVPerChannelHost |
| [python/sglang/srt/mem_cache/pool_host/minimax_m3_nvfp4.py :L40-L64](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/minimax_m3_nvfp4.py#L40-L64) | .py | doc: HiCache host mirrors of the MiniMax M3.1 NVFP4 main and index page rows. defines: _merge_ranges, MiniMaxM3Nvfp4IndexKPoolHost, MiniMaxM3Nvfp4MainKVPoolHost |
| [python/sglang/srt/mem_cache/pool_host/mla.py :L85-L109](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/mla.py#L85-L109) | .py | defines: MLAHostAllocation, MLATokenToKVPoolHost |
| [python/sglang/srt/mem_cache/pool_host/npu_host_memory.py :L50-L74](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/npu_host_memory.py#L50-L74) | .py | doc: NPU host DRAM mapped into device VA space for the AIV IO path. defines: host_memory_backend, memfabric_host_memory_enabled, acl_host_memory_enabled, _log_acl_mmap_host_pool, ascendc_io… |
| [python/sglang/srt/mem_cache/pool_host/page_interleave.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/page_interleave.py#L28-L52) | .py | doc: HiCache host pool for logical-page KV sharding (mem_cache/page_interleave.py). defines: PageInterleaveHostPool |
| [python/sglang/srt/mem_cache/pool_host/page_unified.py :L48-L72](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/page_unified.py#L48-L72) | .py | doc: The ``page_unified`` host KV layout: one page block's byte order. defines: PageUnifiedLayout, KVHostGeometry, resolve_kv_host_geometry |
| [python/sglang/srt/mem_cache/pool_host/qsa.py :L7-L31](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/qsa.py#L7-L31) | .py | defines: QSAIndexerPoolHost |
| [python/sglang/srt/mem_cache/pool_host/rocm_budget.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/rocm_budget.py#L26-L50) | .py | doc: gfx950 host-pool budgets: the amdgpu driver pins host memory only up to its TTM defines: rocm_pinnable_share_bytes, clamp_plain_budget, mamba_host_ratio, clamp_mamba_pool |
| [python/sglang/srt/mem_cache/pool_host/unified.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/mem_cache/pool_host/unified.py#L20-L44) | .py | defines: _capture_page_envelope, UnifiedPageEnvelopeHostPool |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
