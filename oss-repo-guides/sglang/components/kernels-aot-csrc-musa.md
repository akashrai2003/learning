# AOT kernels: csrc/musa

**Scope:** python/sglang/kernels/aot/csrc/musa · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/aot/csrc/musa/common.muh :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/musa/common.muh#L1-L25) | .muh | .muh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/aot/csrc/musa/dtype.muh :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/musa/dtype.muh#L1-L25) | .muh | .muh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/aot/csrc/musa/moe_gemv_swiglu.mu :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/musa/moe_gemv_swiglu.mu#L1-L25) | .mu | .mu file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/aot/csrc/musa/pos_encoding_contiguous.mu :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/musa/pos_encoding_contiguous.mu#L1-L25) | .mu | .mu file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/aot/csrc/musa/ternary.mu :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/musa/ternary.mu#L1-L25) | .mu | .mu file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/aot/csrc/musa/top_k_top_p_sampling.mu :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/musa/top_k_top_p_sampling.mu#L1-L25) | .mu | .mu file; use component purpose and neighboring imports/build rules/tests to assign exact role. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
