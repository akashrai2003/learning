# JIT kernels: csrc/speculative

**Scope:** python/sglang/kernels/jit/csrc/speculative · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/speculative/dflash_simulated_accept.cuh :L18-L42](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/speculative/dflash_simulated_accept.cuh#L18-L42) | .cuh | Native symbols: DFlashIntTensor, DFlashSimulatedAcceptParams, dflash_simulated_accept_kernel |
| [python/sglang/kernels/jit/csrc/speculative/dspark_markov_walk.cuh :L162-L186](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/speculative/dspark_markov_walk.cuh#L162-L186) | .cuh | Native symbols: Smem, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/speculative/l2_prefetch.cuh :L17-L39](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/speculative/l2_prefetch.cuh#L17-L39) | .cuh | Native symbols: L2PrefetchKernel, l2_prefetch_kernel |
| [python/sglang/kernels/jit/csrc/speculative/ngram_embedding.cuh :L18-L42](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/speculative/ngram_embedding.cuh#L18-L42) | .cuh | Native symbols: NgramEmbeddingKernel, ComputeNGramIdsKernel, UpdateTokenTableKernel |
| [python/sglang/kernels/jit/csrc/speculative/sampling.cuh :L34-L58](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/speculative/sampling.cuh#L34-L58) | .cuh | Native symbols: tree_speculative_sampling_target_only |
| [python/sglang/kernels/jit/csrc/speculative/tree.cuh :L91-L115](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/speculative/tree.cuh#L91-L115) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
