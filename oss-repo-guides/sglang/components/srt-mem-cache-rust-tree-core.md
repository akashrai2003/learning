# KV memory/cache: rust tree core

**Scope:** python/sglang/srt/mem_cache/rust_tree_core · **Tracked files:** 4 · **Revision:** 0d311f2508d8

KV pools, allocators, radix trees, host storage, and eviction policies coordinate device-state lifetime and cache reuse. Read owners and lock/refcount transitions with allocator tests.

## How the files collaborate

Read the interface and the state owner before the tree algorithm: request-token mapping and physical KV allocator are separate from logical prefix nodes. Follow match → lock/refcount → insert → eviction → allocator release, and verify each transition with the nearest cache/pool test. Page alignment and in-flight references constrain correctness.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/mem_cache/rust_tree_core/.gitignore :L1-L1](../../../../OSS/sglang/python/sglang/srt/mem_cache/rust_tree_core/.gitignore#L1-L1) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/srt/mem_cache/rust_tree_core/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/srt/mem_cache/rust_tree_core/__init__.py#L1-L1) | .py | doc: The in-tree Rust TreeCore backend; the factory lives in tree_core_registry. |
| [python/sglang/srt/mem_cache/rust_tree_core/adapter.py :L98-L122](../../../../OSS/sglang/python/sglang/srt/mem_cache/rust_tree_core/adapter.py#L98-L122) | .py | doc: The Rust TreeCore adapter: satisfies ``UnifiedTreeCoreInterface`` over the defines: _tlru_float_config, _radix_key_buffer, _kv_event_from_tagged, _CoreIds, _cache_action_from_tagged, _… |
| [python/sglang/srt/mem_cache/rust_tree_core/extension.py :L17-L40](../../../../OSS/sglang/python/sglang/srt/mem_cache/rust_tree_core/extension.py#L17-L40) | .py | doc: Load the bundled Rust TreeCore extension or a fingerprinted local build. defines: load_tree_core_extension |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
