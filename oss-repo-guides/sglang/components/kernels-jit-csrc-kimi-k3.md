# JIT kernels: csrc/kimi k3

**Scope:** python/sglang/kernels/jit/csrc/kimi_k3 · **Tracked files:** 10 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/kimi_k3/attn_res/common_hip.cuh :L1-L25](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kimi_k3/attn_res/common_hip.cuh#L1-L25) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/csrc/kimi_k3/attn_res/fused_tma.cuh :L149-L173](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kimi_k3/attn_res/fused_tma.cuh#L149-L173) | .cuh | Native symbols: AttnResTMAParams, KimiK3AttnResTrait, Smem, AttnResFusedTmaKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/kimi_k3/attn_res/read_hip.cuh :L62-L86](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kimi_k3/attn_res/read_hip.cuh#L62-L86) | .cuh | Native symbols: Params, AttnResRead, Shared, K3AttnResReadKernel, __launch_bounds__, launch_gather, launch |
| [python/sglang/kernels/jit/csrc/kimi_k3/comm/ar_fusion.cuh :L58-L82](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kimi_k3/comm/ar_fusion.cuh#L58-L82) | .cuh | Native symbols: FusionParams, PullParams, AllReduceFusionKernel, __launch_bounds__, all_reduce_push_norm_cluster_kernel |
| [python/sglang/kernels/jit/csrc/kimi_k3/comm/gemm_ag.cuh :L37-L61](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kimi_k3/comm/gemm_ag.cuh#L37-L61) | .cuh | Native symbols: ProducerParams, ConsumerParams, GatherParams, GEMMAGKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/kimi_k3/comm/ll_hip.cuh :L1-L25](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kimi_k3/comm/ll_hip.cuh#L1-L25) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/csrc/kimi_k3/comm/moe_front_ag.cuh :L25-L49](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kimi_k3/comm/moe_front_ag.cuh#L25-L49) | .cuh | Native symbols: Params, K3FrontAllGather, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/kimi_k3/comm/sp_collective.cuh :L34-L58](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kimi_k3/comm/sp_collective.cuh#L34-L58) | .cuh | Native symbols: Params, PeerGroup, SPCollectiveKernel, reduce_scatter_res_kernel, all_gather_kernel, all_gather_push_kernel, __launch_bounds__, all_gather_direct_kernel |
| [python/sglang/kernels/jit/csrc/kimi_k3/mla_output_gate.cuh :L19-L43](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kimi_k3/mla_output_gate.cuh#L19-L43) | .cuh | Native symbols: MlaOutputGateParams, MlaOutputGateKernel, mla_output_gate_kernel |
| [python/sglang/kernels/jit/csrc/kimi_k3/situ_and_mul.cuh :L36-L60](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kimi_k3/situ_and_mul.cuh#L36-L60) | .cuh | Native symbols: SituAndMulParams, SituAndMulKernel, SituMulQuantVarlenParams, alignas, SituAndMulMaskedPostQuantKernel, situ_and_mul_kernel, __launch_bounds__ |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
