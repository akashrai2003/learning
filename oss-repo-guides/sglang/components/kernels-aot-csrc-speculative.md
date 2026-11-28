# AOT kernels: csrc/speculative

**Scope:** python/sglang/kernels/aot/csrc/speculative · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/aot/csrc/speculative/eagle_utils.cu :L32-L56](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/speculative/eagle_utils.cu#L32-L56) | .cu | Native symbols: build_tree_kernel_efficient, verify_tree_greedy |
| [python/sglang/kernels/aot/csrc/speculative/ngram_utils.cu :L13-L36](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/speculative/ngram_utils.cu#L13-L36) | .cu | Native symbols: reconstruct_indices_from_tree_mask |
| [python/sglang/kernels/aot/csrc/speculative/packbit.cu :L26-L50](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/speculative/packbit.cu#L26-L50) | .cu | Native symbols: segment_packbits |
| [python/sglang/kernels/aot/csrc/speculative/speculative_sampling.cu :L31-L55](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/speculative/speculative_sampling.cu#L31-L55) | .cu | Native symbols: tree_speculative_sampling_target_only |
| [python/sglang/kernels/aot/csrc/speculative/speculative_sampling.cuh :L49-L73](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/speculative/speculative_sampling.cuh#L49-L73) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
