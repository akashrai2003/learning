# JIT kernels: csrc/sampling

**Scope:** python/sglang/kernels/jit/csrc/sampling · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/sampling/argmax.cuh :L33-L57](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/sampling/argmax.cuh#L33-L57) | .cuh | Native symbols: alignas, ArgMaxParams, ArgmaxKernel, argmax_kernel, argmax_finalize_kernel |
| [python/sglang/kernels/jit/csrc/sampling/penalty_counts.cuh :L14-L38](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/sampling/penalty_counts.cuh#L14-L38) | .cuh | Native symbols: AccumulatePenaltyCountsParams, accumulate_penalty_counts_kernel |
| [python/sglang/kernels/jit/csrc/sampling/softmax.cuh :L28-L52](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/sampling/softmax.cuh#L28-L52) | .cuh | Native symbols: alignas, SoftmaxParams, SoftmaxKernel, __launch_bounds__, softmax_kernel |
| [python/sglang/kernels/jit/csrc/sampling/softmax_sample.cuh :L11-L35](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/sampling/softmax_sample.cuh#L11-L35) | .cuh | Native symbols: alignas, SoftmaxSampleParams, SoftmaxSampleKernel, __launch_bounds__, softmax_sample_kernel |
| [python/sglang/kernels/jit/csrc/sampling/verify_penalties.cuh :L21-L45](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/sampling/verify_penalties.cuh#L21-L45) | .cuh | Native symbols: VerifyPenaltiesParams, VerifyPenaltiesLayout, VerifyPenalty, VerifyPenaltyCoefficients, verify_penalties_kernel, apply_verify_penalties |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
