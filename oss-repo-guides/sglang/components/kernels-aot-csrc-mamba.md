# AOT kernels: csrc/mamba

**Scope:** python/sglang/kernels/aot/csrc/mamba · **Tracked files:** 2 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/aot/csrc/mamba/causal_conv1d.cu :L48-L72](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/mamba/causal_conv1d.cu#L48-L72) | .cu | Native symbols: Causal_conv1d_fwd_kernel_traits, Causal_conv1d_update_kernel_traits, __launch_bounds__, causal_conv1d_fwd_cuda, causal_conv1d_update_cuda, set_conv_params_fwd, causal_conv1d… |
| [python/sglang/kernels/aot/csrc/mamba/causal_conv1d.h :L11-L35](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/mamba/causal_conv1d.h#L11-L35) | .h | Native symbols: ConvParamsBase, SumOp, Allreduce, shuffle_xor, operator |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
