# JIT kernels: csrc/inkling2

**Scope:** python/sglang/kernels/jit/csrc/inkling2 · **Tracked files:** 12 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 12 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/inkling2/exchange.cuh :L20-L44](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling2/exchange.cuh#L20-L44) | .cuh | Native symbols: __launch_bounds__, combine |
| [python/sglang/kernels/jit/csrc/inkling2/gate_sink.cuh :L17-L41](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling2/gate_sink.cuh#L17-L41) | .cuh | Native symbols: sigmoid, __launch_bounds__, run |
| [python/sglang/kernels/jit/csrc/inkling2/moe_lowm_sm120.cuh :L58-L82](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling2/moe_lowm_sm120.cuh#L58-L82) | .cuh | Native symbols: __launch_bounds__, moe_combine_bf16_kernel |
| [python/sglang/kernels/jit/csrc/inkling2/moe_nvfp4_quant_lowm_sm120.cuh :L49-L73](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling2/moe_nvfp4_quant_lowm_sm120.cuh#L49-L73) | .cuh | Native symbols: __launch_bounds__, const |
| [python/sglang/kernels/jit/csrc/inkling2/moe_route_lowm_sm120.cuh :L31-L55](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling2/moe_route_lowm_sm120.cuh#L31-L55) | .cuh | Native symbols: __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/inkling2/norm_ctrl_sm120.cuh :L27-L51](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling2/norm_ctrl_sm120.cuh#L27-L51) | .cuh | Native symbols: Ptr4, alignas, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/inkling2/prologue.cuh :L24-L48](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling2/prologue.cuh#L24-L48) | .cuh | Native symbols: Params, bf, rsqrt_approx, lane_sum8, clip_coeff, to_f, load2, store2 |
| [python/sglang/kernels/jit/csrc/inkling2/route.cuh :L19-L43](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling2/route.cuh#L19-L43) | .cuh | Native symbols: Layout, block_exclusive_scan, same_lanes, __launch_bounds__, route_metadata |
| [python/sglang/kernels/jit/csrc/inkling2/routed_quant.cuh :L19-L43](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling2/routed_quant.cuh#L19-L43) | .cuh | Native symbols: e4m3_round, e2m1_pack, quantize_part, part_max, scale_base, scale_offset, row_expert, block_max_reduce |
| [python/sglang/kernels/jit/csrc/inkling2/routed_quant_sm120.cuh :L40-L64](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling2/routed_quant_sm120.cuh#L40-L64) | .cuh | Native symbols: __launch_bounds__, nvfp4_quantize, nvfp4_swiglu_quantize, mxfp8_quantize, mxfp8_swiglu_quantize |
| [python/sglang/kernels/jit/csrc/inkling2/routed_rows.cuh :L19-L43](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling2/routed_rows.cuh#L19-L43) | .cuh | Native symbols: In, Raw, get, __launch_bounds__, run |
| [python/sglang/kernels/jit/csrc/inkling2/sconv.cuh :L24-L48](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling2/sconv.cuh#L24-L48) | .cuh | Native symbols: Vec, Params, Gather, load, zero, set, store, round_bf16 |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
