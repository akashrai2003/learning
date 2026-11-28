# KV memory/cache: cpp utils

**Scope:** python/sglang/srt/mem_cache/cpp_utils · **Tracked files:** 2 · **Revision:** 0d311f2508d8

KV pools, allocators, radix trees, host storage, and eviction policies coordinate device-state lifetime and cache reuse. Read owners and lock/refcount transitions with allocator tests.

## How the files collaborate

Read the interface and the state owner before the tree algorithm: request-token mapping and physical KV allocator are separate from logical prefix nodes. Follow match → lock/refcount → insert → eviction → allocator release, and verify each transition with the nearest cache/pool test. Page alignment and in-flight references constrain correctness.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/mem_cache/cpp_utils/hash_binding.cpp :L63-L87](../../../../OSS/sglang/python/sglang/srt/mem_cache/cpp_utils/hash_binding.cpp#L63-L87) | .cpp | Native symbols: RawTokenBuffer, has_wide_tokens, hash_wide_page, hash_pages_to_hex_blob |
| [python/sglang/srt/mem_cache/cpp_utils/native_hash.py :L9-L33](../../../../OSS/sglang/python/sglang/srt/mem_cache/cpp_utils/native_hash.py#L9-L33) | .py | defines: _cpu_supports_avx2, _load_native_hash_module, ensure_native_hash, _native_hash_input, get_native_hash |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
