# AOT kernels: csrc/allreduce

**Scope:** python/sglang/kernels/aot/csrc/allreduce · **Tracked files:** 9 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/aot/csrc/allreduce/custom_all_reduce.cu :L16-L40](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/allreduce/custom_all_reduce.cu#L16-L40) | .cu | Native symbols: _is_weak_contiguous, all_reduce, dispose, register_buffer, register_graph_buffers |
| [python/sglang/kernels/aot/csrc/allreduce/custom_all_reduce.cuh :L41-L65](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/allreduce/custom_all_reduce.cuh#L41-L65) | .cuh | Native symbols: Signal, __align__, packed_t, CustomAllreduce, __launch_bounds__, check_rank_data_capacity, register_buffer, register_graph_buffers |
| [python/sglang/kernels/aot/csrc/allreduce/custom_all_reduce.hip :L16-L40](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/allreduce/custom_all_reduce.hip#L16-L40) | .hip | Native symbols: _is_weak_contiguous, _all_reduce, all_reduce_reg, all_reduce_unreg, dispose, register_buffer, register_graph_buffers, free_meta_buffer |
| [python/sglang/kernels/aot/csrc/allreduce/custom_all_reduce_hip.cuh :L34-L58](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/allreduce/custom_all_reduce_hip.cuh#L34-L58) | .cuh | Native symbols: Signal, __align__, packed_t, CustomAllreduce, __launch_bounds__, check_rank_data_capacity, register_buffer, register_graph_buffers |
| [python/sglang/kernels/aot/csrc/allreduce/deterministic_all_reduce.hip :L24-L48](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/allreduce/deterministic_all_reduce.hip#L24-L48) | .hip | Native symbols: _is_weak_contiguous_det, launch_deterministic, deterministic_all_reduce_impl, deterministic_all_reduce_reg, deterministic_all_reduce_unreg |
| [python/sglang/kernels/aot/csrc/allreduce/quick_all_reduce.cu :L19-L43](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/allreduce/quick_all_reduce.cu#L19-L43) | .cu | Native symbols: qr_destroy, qr_get_handle, qr_open_handles, qr_all_reduce |
| [python/sglang/kernels/aot/csrc/allreduce/quick_all_reduce.cuh :L8-L32](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/allreduce/quick_all_reduce.cuh#L8-L32) | .cuh | Native symbols: CodecBase, CodecFP, CodecQ4, CodecQ6, CodecQ8, AllReduceTwoshot, run |
| [python/sglang/kernels/aot/csrc/allreduce/quick_all_reduce.h :L23-L47](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/allreduce/quick_all_reduce.h#L23-L47) | .h | Native symbols: QuickReduceQuantLevel, DeviceComms, allreduce_prototype_twoshot, init, get_world_size, get_rank, status, destroy |
| [python/sglang/kernels/aot/csrc/allreduce/quick_all_reduce_base.h :L85-L109](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/allreduce/quick_all_reduce_base.h#L85-L109) | .h | Native source/header; connect binding, launcher, build rule, and test. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
