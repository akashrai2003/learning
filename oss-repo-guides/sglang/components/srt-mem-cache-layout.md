# KV memory/cache: layout

**Scope:** python/sglang/srt/mem_cache/layout · **Tracked files:** 4 · **Revision:** 0d311f2508d8

KV pools, allocators, radix trees, host storage, and eviction policies coordinate device-state lifetime and cache reuse. Read owners and lock/refcount transitions with allocator tests.

## How the files collaborate

Read the interface and the state owner before the tree algorithm: request-token mapping and physical KV allocator are separate from logical prefix nodes. Follow match → lock/refcount → insert → eviction → allocator release, and verify each transition with the nearest cache/pool test. Page alignment and in-flight references constrain correctness.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/mem_cache/layout/__init__.py](../../../../OSS/sglang/python/sglang/srt/mem_cache/layout/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/mem_cache/layout/fused_draft.py :L53-L77](../../../../OSS/sglang/python/sglang/srt/mem_cache/layout/fused_draft.py#L53-L77) | .py | doc: Draft-model regions nested inside unified sub-pools' slot entries. defines: DenseDraftRegion, MLADraftRegion, DraftMLAGeometry, DraftKVGeometry, DraftStateGeometry, DraftStateRegion, D… |
| [python/sglang/srt/mem_cache/layout/paged_view.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/mem_cache/layout/paged_view.py#L11-L35) | .py | doc: Paged views over per-slot KV buffers. defines: paged_view, paged_kv_view, paged_row_view |
| [python/sglang/srt/mem_cache/layout/token_major.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/mem_cache/layout/token_major.py#L25-L49) | .py | doc: Token-major cache views over one raw byte buffer. defines: _prod, _contiguous_strides, align_entry_bytes, align_part_offset, DensePart, DenseEntryLayout, build_dense_views, mamba_entry… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
