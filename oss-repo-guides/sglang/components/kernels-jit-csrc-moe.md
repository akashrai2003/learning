# JIT kernels: csrc/moe

**Scope:** python/sglang/kernels/jit/csrc/moe · **Tracked files:** 19 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 19 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/moe/align_single_token.cuh :L21-L45](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/align_single_token.cuh#L21-L45) | .cuh | Native symbols: AlignSingleTokenParams, AlignSingleTokenKernel, align_single_token_kernel |
| [python/sglang/kernels/jit/csrc/moe/cutlass_prepare_moe_input.cuh :L18-L42](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/cutlass_prepare_moe_input.cuh#L18-L42) | .cuh | Native symbols: count_expert_routes, compute_expert_offsets, complete_route_maps |
| [python/sglang/kernels/jit/csrc/moe/expert_pack_mxfp4.cuh :L26-L50](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/expert_pack_mxfp4.cuh#L26-L50) | .cuh | Native symbols: MatvecOperands, fp4_value, load_scalar, store_scalar, mxfp4_matvec_kernel, mxfp4_matvec_dual_kernel, verify_matvec_inputs, verify_role_range |
| [python/sglang/kernels/jit/csrc/moe/gguf_moe_vec.cuh :L19-L43](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/gguf_moe_vec.cuh#L19-L43) | .cuh | Native symbols: MoeVecFormat, gguf_moe_a8_vec |
| [python/sglang/kernels/jit/csrc/moe/inkling_gate_topk_renorm.cuh :L27-L51](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/inkling_gate_topk_renorm.cuh#L27-L51) | .cuh | Native symbols: InklingGateStatics, inkling_fp_key, inkling_pack_routed, inkling_gate_load_statics, inkling_gate_row, inkling_gemv_partial, dispatch_inkling_gate_topk_renorm_v2, dispatch_in… |
| [python/sglang/kernels/jit/csrc/moe/k3_a8w4_gfx950.cuh :L188-L212](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/k3_a8w4_gfx950.cuh#L188-L212) | .cuh | Native symbols: GateUpParams, GateUpCfg, DownParams, DownWsCfg, K3A8W4MoE, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/moe/kimi_k3_fused_routing.cuh :L16-L40](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/kimi_k3_fused_routing.cuh#L16-L40) | .cuh | Native symbols: KimiK3RoutingMetaParams, KimiK3FusedRoutingParams, KimiK3RoutingSmem, KimiK3FusedRoutingKernel, __launch_bounds__, kimi_k3_fused_routing_kernel |
| [python/sglang/kernels/jit/csrc/moe/moe_align_kernel.cu :L42-L66](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/moe_align_kernel.cu#L42-L66) | .cu | Native symbols: MoeAlignBlockSizeKernel, sentinel_expert_bucket, count_and_sort_expert_tokens_kernel, count_and_sort_checked_expert_tokens_kernel, moe_align_block_size_kernel, moe_align_blo… |
| [python/sglang/kernels/jit/csrc/moe/moe_finalize_fuse_shared.cuh :L68-L92](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/moe_finalize_fuse_shared.cuh#L68-L92) | .cuh | Native symbols: Params, Token, MoeFinalizeKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/moe/moe_permute_prepare.cu :L24-L48](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/moe_permute_prepare.cu#L24-L48) | .cu | Native symbols: lower_bound, moe_permute_prepare_kernel, moe_permute_prepare |
| [python/sglang/kernels/jit/csrc/moe/mxfp4_decode/moe_mxfp4.cuh :L56-L80](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/mxfp4_decode/moe_mxfp4.cuh#L56-L80) | .cuh | Native symbols: Shape, Ring, VInfo, RouteParams, Params, Smem, Info, Role |
| [python/sglang/kernels/jit/csrc/moe/paged_experts.cuh :L45-L69](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/paged_experts.cuh#L45-L69) | .cuh | Native symbols: paged_experts_decide_kernel, paged_experts_precopy_plan_kernel, for_each_tensor, grid_stride, grid_tid, paged_experts_gather_kernel, paged_experts_rows_to_slots_kernel, page… |
| [python/sglang/kernels/jit/csrc/moe/route_quant_fused.cuh :L20-L44](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/route_quant_fused.cuh#L20-L44) | .cuh | Native symbols: RouteQuantFusedParams, RouteQuantFusedKernel, __launch_bounds__, route_quant_fused_kernel |
| [python/sglang/kernels/jit/csrc/moe/route_radix.cuh :L23-L47](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/route_radix.cuh#L23-L47) | .cuh | Native symbols: RadixSelectBase, alignas, LargeRouterRadixTrait, Smem, RouteRadixParams, MoEFrontTrait, MoEFrontParams, RouteRadixKernel |
| [python/sglang/kernels/jit/csrc/moe/route_radix4_hip.cuh :L59-L83](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/route_radix4_hip.cuh#L59-L83) | .cuh | Native symbols: RouteRadix4Params, RouteRadix4Kernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/moe/route_warp.cuh :L33-L57](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/route_warp.cuh#L33-L57) | .cuh | Native symbols: Params, class, RouteWarpKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/moe/shuffle_weighted_sum.cuh :L16-L40](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/shuffle_weighted_sum.cuh#L16-L40) | .cuh | Native symbols: reduce, shuffle_weighted_sum_cuda |
| [python/sglang/kernels/jit/csrc/moe/topk_sum.cuh :L21-L45](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/topk_sum.cuh#L21-L45) | .cuh | Native symbols: TopkSumParams, TopkSumKernel, topk_sum_kernel |
| [python/sglang/kernels/jit/csrc/moe/tvm_ffi_utils.h :L86-L105](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/moe/tvm_ffi_utils.h#L86-L105) | .h | Native source/header; connect binding, launcher, build rule, and test. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
