# JIT kernels: csrc/distributed

**Scope:** python/sglang/kernels/jit/csrc/distributed · **Tracked files:** 16 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 16 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/distributed/all_reduce_fusion.cuh :L67-L91](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/distributed/all_reduce_fusion.cuh#L67-L91) | .cuh | Native symbols: MoeFinalizeAllReduceParams, RowClusterTrait, MoeFinalizeAllReduceKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/distributed/all_reduce_mhc_hip.cuh :L40-L64](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/distributed/all_reduce_mhc_hip.cuh#L40-L64) | .cuh | Native symbols: AllReduceMhcPostKernel, all_reduce_mhc_post_kernel |
| [python/sglang/kernels/jit/csrc/distributed/beam_all_reduce.cuh :L24-L48](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/distributed/beam_all_reduce.cuh#L24-L48) | .cuh | Native symbols: Params, BeamAllReduceNorm, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/distributed/custom_all_reduce.cuh :L61-L85](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/distributed/custom_all_reduce.cuh#L61-L85) | .cuh | Native symbols: AllReducePushParams, AllReducePullParams, LoadStoreImpl, MultiCastImpl, AllReduceKernel, memcpy_kernel |
| [python/sglang/kernels/jit/csrc/distributed/dpx_pair_push.cuh :L32-L56](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/distributed/dpx_pair_push.cuh#L32-L56) | .cuh | Native symbols: Params, DpxPairPushKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/distributed/ipc.cuh :L25-L49](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/distributed/ipc.cuh#L25-L49) | .cuh | Native symbols: AllocationRange, IPCManager, EqualCUDAIPC, HashCUDAIPC, destroy, operator |
| [python/sglang/kernels/jit/csrc/distributed/ipc_a2a.cuh :L15-L39](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/distributed/ipc_a2a.cuh#L15-L39) | .cuh | Native symbols: now_ns, spin_wait_kernel, bump_signal_kernel, wait_peers_kernel |
| [python/sglang/kernels/jit/csrc/distributed/nvlink_comm.cuh :L28-L52](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/distributed/nvlink_comm.cuh#L28-L52) | .cuh | Native symbols: NVLinkCommPushParams, NVLinkCommPullParams, Primitive, NVLinkComm, RouteInfo, HostParams |
| [python/sglang/kernels/jit/csrc/distributed/quick_all_reduce/quick_all_reduce.cuh :L11-L35](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/distributed/quick_all_reduce/quick_all_reduce.cuh#L11-L35) | .cuh | Native symbols: CodecBase, CodecQ4, Packed, CodecQ8, AllReduceTwoshot, run |
| [python/sglang/kernels/jit/csrc/distributed/quick_all_reduce/quick_all_reduce.h :L27-L51](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/distributed/quick_all_reduce/quick_all_reduce.h#L27-L51) | .h | Native symbols: DeviceComms, allreduce_prototype_twoshot, init, get_world_size, destroy, open_ipc_handles, allreduce |
| [python/sglang/kernels/jit/csrc/distributed/quick_all_reduce/quick_all_reduce_base.h :L51-L75](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/distributed/quick_all_reduce/quick_all_reduce_base.h#L51-L75) | .h | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/csrc/distributed/quick_all_reduce_hip.cuh :L30-L54](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/distributed/quick_all_reduce_hip.cuh#L30-L54) | .cuh | Native symbols: QuickAllReduce |
| [python/sglang/kernels/jit/csrc/distributed/registry.cuh :L33-L57](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/distributed/registry.cuh#L33-L57) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/csrc/distributed/ring_simple.cuh :L36-L60](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/distributed/ring_simple.cuh#L36-L60) | .cuh | Native symbols: alignas, RingWorkSpace, Params, RingHop, HierFifo, HierRingWorkSpace, HierParams, HierHop |
| [python/sglang/kernels/jit/csrc/distributed/tp_qknorm.cuh :L23-L47](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/distributed/tp_qknorm.cuh#L23-L47) | .cuh | Native symbols: ParallelQKNormParams, KernelTrait, FusedParallelQKNormAcrossHead, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/distributed/two_shot_push_unrolled.cuh :L46-L70](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/distributed/two_shot_push_unrolled.cuh#L46-L70) | .cuh | Native symbols: __launch_bounds__ |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
