# KV memory/cache: sparsity

**Scope:** python/sglang/srt/mem_cache/sparsity · **Tracked files:** 10 · **Revision:** 0d311f2508d8

KV pools, allocators, radix trees, host storage, and eviction policies coordinate device-state lifetime and cache reuse. Read owners and lock/refcount transitions with allocator tests.

## How the files collaborate

Read the interface and the state owner before the tree algorithm: request-token mapping and physical KV allocator are separate from logical prefix nodes. Follow match → lock/refcount → insert → eviction → allocator release, and verify each transition with the nearest cache/pool test. Page alignment and in-flight references constrain correctness.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/mem_cache/sparsity/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/mem_cache/sparsity/__init__.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/mem_cache/sparsity/algorithms/__init__.py :L1-L13](../../../../OSS/sglang/python/sglang/srt/mem_cache/sparsity/algorithms/__init__.py#L1-L13) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/mem_cache/sparsity/algorithms/base_algorithm.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/mem_cache/sparsity/algorithms/base_algorithm.py#L10-L34) | .py | defines: BaseSparseAlgorithm, BaseSparseAlgorithmImpl |
| [python/sglang/srt/mem_cache/sparsity/algorithms/deepseek_dsa.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/mem_cache/sparsity/algorithms/deepseek_dsa.py#L10-L34) | .py | defines: DeepSeekDSAAlgorithm |
| [python/sglang/srt/mem_cache/sparsity/algorithms/quest_algorithm.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/mem_cache/sparsity/algorithms/quest_algorithm.py#L21-L45) | .py | doc: Quest sparse attention algorithm. defines: QuestAlgorithm |
| [python/sglang/srt/mem_cache/sparsity/backend/__init__.py :L1-L7](../../../../OSS/sglang/python/sglang/srt/mem_cache/sparsity/backend/__init__.py#L1-L7) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/mem_cache/sparsity/backend/backend_adaptor.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/mem_cache/sparsity/backend/backend_adaptor.py#L13-L37) | .py | defines: BackendAdaptor, DSABackendAdaptor, FlashAttentionAdaptor |
| [python/sglang/srt/mem_cache/sparsity/core/__init__.py :L1-L11](../../../../OSS/sglang/python/sglang/srt/mem_cache/sparsity/core/__init__.py#L1-L11) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/mem_cache/sparsity/core/sparse_coordinator.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/mem_cache/sparsity/core/sparse_coordinator.py#L19-L43) | .py | defines: RequestTrackers, SparseConfig, SparseCoordinator |
| [python/sglang/srt/mem_cache/sparsity/factory.py :L32-L56](../../../../OSS/sglang/python/sglang/srt/mem_cache/sparsity/factory.py#L32-L56) | .py | defines: _create_sparse_algorithm, _create_backend_adaptor, _parse_sparse_config, parse_hisparse_config, create_sparse_coordinator, register_sparse_coordinator, get_sparse_coordinator |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
