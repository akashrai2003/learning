# KV memory/cache: engram

**Scope:** python/sglang/srt/mem_cache/engram · **Tracked files:** 3 · **Revision:** 0d311f2508d8

KV pools, allocators, radix trees, host storage, and eviction policies coordinate device-state lifetime and cache reuse. Read owners and lock/refcount transitions with allocator tests.

## How the files collaborate

Read the interface and the state owner before the tree algorithm: request-token mapping and physical KV allocator are separate from logical prefix nodes. Follow match → lock/refcount → insert → eviction → allocator release, and verify each transition with the nearest cache/pool test. Page alignment and in-flight references constrain correctness.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/mem_cache/engram/README.md :L1-L25](../../../../OSS/sglang/python/sglang/srt/mem_cache/engram/README.md#L1-L25) | .md | Headings: HiCache Engram storage; Model integration; Usage; Ownership and ordering; Validation |
| [python/sglang/srt/mem_cache/engram/__init__.py :L8-L32](../../../../OSS/sglang/python/sglang/srt/mem_cache/engram/__init__.py#L8-L32) | .py | doc: HiCache storage for immutable Engram tables. defines: _parse_config, create_storage |
| [python/sglang/srt/mem_cache/engram/embedding.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/mem_cache/engram/embedding.py#L20-L44) | .py | doc: Embedding adapters preserving native checkpoint names and TP partitioning. defines: HiCacheVocabParallelEmbedding |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
