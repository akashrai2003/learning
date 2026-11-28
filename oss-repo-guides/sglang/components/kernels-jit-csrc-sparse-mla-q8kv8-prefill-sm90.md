# JIT kernels: csrc/sparse mla q8kv8 prefill sm90

**Scope:** python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90 · **Tracked files:** 8 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90/config.h :L51-L55](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90/config.h#L51-L55) | .h | Native symbols: ceil_div |
| [python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90/defines.h :L1-L25](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90/defines.h#L1-L25) | .h | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90/dense_fp8_transpose_v.h :L14-L38](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90/dense_fp8_transpose_v.h#L14-L38) | .h | Native symbols: SmemTransposeFp8_64x64 |
| [python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90/dense_fp8_utils.h :L33-L57](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90/dense_fp8_utils.h#L33-L57) | .h | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90/entry.cuh :L84-L108](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90/entry.cuh#L84-L108) | .cuh | Native symbols: sparse_prefill_q8kv8_dispatch, sparse_prefill_q8kv8_dispatch_full, sparse_prefill_q8kv8_dispatch_topk_length |
| [python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90/helpers.h :L49-L73](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90/helpers.h#L49-L73) | .h | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90/kernel.cuh :L49-L73](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90/kernel.cuh#L49-L73) | .cuh | Native symbols: SparseMlaQ8Kv8PrefillKernel, NamedBarriers, SharedMemoryPlan, TmaParams_t, Warpgroup0, Warpgroup1, sparse_mla_q8kv8_prefill_kernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90/params.h :L21-L45](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90/params.h#L21-L45) | .h | Native symbols: SparseMlaQ8Kv8PrefillParams |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
