# JIT kernels: csrc/kvcacheio

**Scope:** python/sglang/kernels/jit/csrc/kvcacheio · **Tracked files:** 8 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/kvcacheio/hicache.cuh :L37-L61](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kvcacheio/hicache.cuh#L37-L61) | .cuh | Native symbols: LocalStorage, HicacheKernelParams, HicachePageUnifiedKernelParams, HiCacheKernel |
| [python/sglang/kernels/jit/csrc/kvcacheio/hicache_tma.cuh :L89-L113](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kvcacheio/hicache_tma.cuh#L89-L113) | .cuh | Native symbols: HicacheTmaParams, HicacheTmaSmem, ChunkInfo, Prefetch, HiCacheTmaKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/kvcacheio/hisparse.cuh :L31-L55](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kvcacheio/hisparse.cuh#L31-L55) | .cuh | Native symbols: SmemLayout, hash_slot, transfer_item_warp, transfer_dsv4_item_warp, popc_mask, copy_miss_item, __launch_bounds__, warp_inclusive_scan |
| [python/sglang/kernels/jit/csrc/kvcacheio/hisparse_spec.cuh :L34-L58](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kvcacheio/hisparse_spec.cuh#L34-L58) | .cuh | Native symbols: SpecCacheState, SpecMissWorkspace, CompactHashPosition, PackedRingState, PackedRingEntry, next_epoch, cursor, pack |
| [python/sglang/kernels/jit/csrc/kvcacheio/page_row.cuh :L13-L37](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kvcacheio/page_row.cuh#L13-L37) | .cuh | Native symbols: PageRowParams, PageRowKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/kvcacheio/relayout.cuh :L7-L31](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kvcacheio/relayout.cuh#L7-L31) | .cuh | Native symbols: HicacheRelayoutParams, HicachePageUnifiedRelayoutParams, hicache_relayout_kernel, hicache_page_unified_relayout_kernel |
| [python/sglang/kernels/jit/csrc/kvcacheio/staged_write_back.cuh :L39-L63](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kvcacheio/staged_write_back.cuh#L39-L63) | .cuh | Native symbols: HiCacheStagedWriteBackKernel, HiCachePageUnifiedWriteBackKernel |
| [python/sglang/kernels/jit/csrc/kvcacheio/transfer_mamba.cuh :L17-L41](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kvcacheio/transfer_mamba.cuh#L17-L41) | .cuh | Native symbols: MambaTransferParams, TransferMambaKernel, __launch_bounds__ |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
