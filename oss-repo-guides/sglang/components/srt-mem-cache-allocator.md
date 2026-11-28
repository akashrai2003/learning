# KV memory/cache: allocator

**Scope:** python/sglang/srt/mem_cache/allocator · **Tracked files:** 8 · **Revision:** 0d311f2508d8

KV pools, allocators, radix trees, host storage, and eviction policies coordinate device-state lifetime and cache reuse. Read owners and lock/refcount transitions with allocator tests.

## How the files collaborate

Read the interface and the state owner before the tree algorithm: request-token mapping and physical KV allocator are separate from logical prefix nodes. Follow match → lock/refcount → insert → eviction → allocator release, and verify each transition with the nearest cache/pool test. Page alignment and in-flight references constrain correctness.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/mem_cache/allocator/__init__.py :L1-L17](../../../../OSS/sglang/python/sglang/srt/mem_cache/allocator/__init__.py#L1-L17) | .py | doc: Token-to-KV-slot allocators. One file per allocation strategy. |
| [python/sglang/srt/mem_cache/allocator/base.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/mem_cache/allocator/base.py#L34-L58) | .py | doc: Copyright 2025 SGLang Team defines: BaseTokenToKVPoolAllocator |
| [python/sglang/srt/mem_cache/allocator/hisparse.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/mem_cache/allocator/hisparse.py#L25-L49) | .py | defines: HiSparseAllocatorBase, HiSparseTokenToKVPoolAllocator, DeepSeekV4HiSparseTokenToKVPoolAllocator |
| [python/sglang/srt/mem_cache/allocator/mamba.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/mem_cache/allocator/mamba.py#L30-L54) | .py | doc: Copyright 2026 SGLang Team defines: MambaSlotAllocator |
| [python/sglang/srt/mem_cache/allocator/page_interleave.py :L59-L83](../../../../OSS/sglang/python/sglang/srt/mem_cache/allocator/page_interleave.py#L59-L83) | .py | doc: Allocator for logical-page KV sharding (see mem_cache/page_interleave.py). defines: PageInterleavePoolAllocator, _host_int_list, page_interleave_shard_size |
| [python/sglang/srt/mem_cache/allocator/paged.py :L38-L62](../../../../OSS/sglang/python/sglang/srt/mem_cache/allocator/paged.py#L38-L62) | .py | doc: Copyright 2025 SGLang Team defines: alloc_extend_naive, alloc_decode_naive, PagedTokenToKVPoolAllocator |
| [python/sglang/srt/mem_cache/allocator/swa.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/mem_cache/allocator/swa.py#L37-L61) | .py | defines: SWATokenToKVPoolAllocator, PureSWATokenToKVPoolAllocator, is_swa_req_ring |
| [python/sglang/srt/mem_cache/allocator/token.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/mem_cache/allocator/token.py#L28-L52) | .py | doc: Copyright 2025 SGLang Team defines: TokenToKVPoolAllocator |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
