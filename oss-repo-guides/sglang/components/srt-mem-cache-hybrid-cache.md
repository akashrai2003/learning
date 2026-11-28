# KV memory/cache: hybrid cache

**Scope:** python/sglang/srt/mem_cache/hybrid_cache · **Tracked files:** 4 · **Revision:** 0d311f2508d8

KV pools, allocators, radix trees, host storage, and eviction policies coordinate device-state lifetime and cache reuse. Read owners and lock/refcount transitions with allocator tests.

## How the files collaborate

Read the interface and the state owner before the tree algorithm: request-token mapping and physical KV allocator are separate from logical prefix nodes. Follow match → lock/refcount → insert → eviction → allocator release, and verify each transition with the nearest cache/pool test. Page alignment and in-flight references constrain correctness.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/mem_cache/hybrid_cache/host_pool_config.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/mem_cache/hybrid_cache/host_pool_config.py#L21-L45) | .py | doc: HiCache capacity and transfer bindings prepared before host allocation. defines: HostPoolConfig, HostPoolGroupConfig, with_packed_draft_layer_mapping, _host_pool_infos, _pool_infos_by_… |
| [python/sglang/srt/mem_cache/hybrid_cache/hybrid_cache_controller.py :L75-L99](../../../../OSS/sglang/python/sglang/srt/mem_cache/hybrid_cache/hybrid_cache_controller.py#L75-L99) | .py | defines: _host_salt, _synth_backup_trace_id, _synth_backup_span_id, PPPrefetchPoolSpec, PPPrefetchTicket, PPPrefetchDecision, PPPrefetchState, _trailing_chain_groups … |
| [python/sglang/srt/mem_cache/hybrid_cache/hybrid_pool_assembler.py :L72-L96](../../../../OSS/sglang/python/sglang/srt/mem_cache/hybrid_cache/hybrid_pool_assembler.py#L72-L96) | .py | defines: _get_allocator_type, _evict_swa_for_device_alloc, _evict_mamba_for_device_alloc, _make_layer_mapper, _stage_local_layer_mapping, _dsv4_transfer_layer_mapping, _device_capacity_toke… |
| [python/sglang/srt/mem_cache/hybrid_cache/linker_pool_assembler.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/mem_cache/hybrid_cache/linker_pool_assembler.py#L23-L47) | .py | doc: Materialize hybrid device pools for external cache linkers. defines: DevicePoolEntry, DevicePoolGroup, _with_packed_draft_mapping, _build_deepseek_v4_device_pool_group, _build_kv_devic… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
