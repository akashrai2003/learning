# SRT rocm muse spark

**Scope:** python/sglang/srt/rocm_muse_spark · **Tracked files:** 24 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 24 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/rocm_muse_spark/__init__.py](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/rocm_muse_spark/attention_kv_write.py :L40-L64](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/attention_kv_write.py#L40-L64) | .py | doc: Fused QK norm / RoPE / FP8 KV-cache write for Muse Spark attention on ROCm (decode and target verify). defines: _KVWriteTarget, _attention_shape_ok, _kv_write_target, _note, qkv_proj_n… |
| [python/sglang/srt/rocm_muse_spark/base_fused_op.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/base_fused_op.py#L26-L50) | .py | doc: Base class for fused operations with multi-backend dispatch. defines: FusedOpBackend, _is_hip, BaseFusedOp, _extract_module_config, _describe_arg, _describe_result |
| [python/sglang/srt/rocm_muse_spark/configs/gfx1250_tp8_ep8_a8w4_local_ids_fmoe.csv :L1-L14](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/configs/gfx1250_tp8_ep8_a8w4_local_ids_fmoe.csv#L1-L14) | .csv | .csv file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/srt/rocm_muse_spark/expert_placement.py :L50-L74](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/expert_placement.py#L50-L74) | .py | doc: Online expert placement for the Muse Spark MoE under expert parallelism. defines: plan_swaps, plan_swaps_joint, _source_slots, _move_experts, _renumber_router, ExpertPlacement |
| [python/sglang/srt/rocm_muse_spark/fi_trtllm_moe_finalize_with_rmsnorm_cutedsl.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/fi_trtllm_moe_finalize_with_rmsnorm_cutedsl.py#L1-L25) | .py | doc: CuTeDSL kernel for fused MOE finalize with RMSNorm. |
| [python/sglang/srt/rocm_muse_spark/finalize_allreduce.hip :L35-L59](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/finalize_allreduce.hip#L35-L59) | .hip | Native symbols: Peers, Args, FillArgs, make_rsrc, bst_x4, bld_x4, wg_barrier, bf2f |
| [python/sglang/srt/rocm_muse_spark/finalize_allreduce.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/finalize_allreduce.py#L35-L59) | .py | doc: Muse Spark decode MoE finalize fused with the TP4 / TP8 all-reduce (MI355X, ``SGLANG_ROCM_MUSE_FINALIZE_AR_PUSH``). defines: _IpcHandle, _Args, _FillArgs, _hip_lib, _check, _build, _Ke… |
| [python/sglang/srt/rocm_muse_spark/fp4_moe.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/fp4_moe.py#L35-L59) | .py | doc: Packed NVFP4 routed experts for Muse Spark, on public SGLang + FlashInfer. defines: _native_finalize_enabled, _DirectDispatcher, MuseSpark1xFp4Experts, finalize_with_post_expert_norm |
| [python/sglang/srt/rocm_muse_spark/fused_muse_spark_routing.py :L32-L56](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/fused_muse_spark_routing.py#L32-L56) | .py | doc: Fused Triton kernel for MuseSpark MoE custom routing. defines: _compute_normalized_scores, _select_expert_and_score, fused_muse_spark_routing_kernel_topk8, fused_muse_spark_routing_ker… |
| [python/sglang/srt/rocm_muse_spark/fused_norm_gate.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/fused_norm_gate.py#L24-L48) | .py | doc: Fused RMS-norm + sigmoid gate operation. defines: _as_grouped_gate_view, _rms_norm_gate_fwd_kernel, _rms_norm_gate_config, FusedRMSNormGate |
| [python/sglang/srt/rocm_muse_spark/fused_norm_residual.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/fused_norm_residual.py#L34-L58) | .py | doc: Fused post-norm + residual-add + pre-norm operation. defines: _fused_norm_residual_config, _fused_norm_residual_triton_kernel, FusedPostNormResidualPreNorm |
| [python/sglang/srt/rocm_muse_spark/fused_op_tuning.py :L40-L64](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/fused_op_tuning.py#L40-L64) | .py | doc: Hardware- and shape-keyed launch configs for the fused Triton ops. defines: _hardware_key, _make_predicate, _load, _resolve, resolve, split_extra |
| [python/sglang/srt/rocm_muse_spark/fused_post_expert_norm_weighted_sum_trtllm.py :L39-L63](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/fused_post_expert_norm_weighted_sum_trtllm.py#L39-L63) | .py | doc: Fused post-expert norm + weighted sum for TRTLLM MoE finalize. defines: _should_use_pdl, FusedPostExpertNormWeightedSumTRTLLM |
| [python/sglang/srt/rocm_muse_spark/layers.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/layers.py#L20-L44) | .py | doc: Small, torch-native layer primitives used by the Muse Spark model. defines: GainCenterType, calculate_gain_center, MuseSpark1xRMSNorm, MuseSpark1xRMSNormWithInputScale, MuseSpark1xResi… |
| [python/sglang/srt/rocm_muse_spark/model.py :L133-L157](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/model.py#L133-L157) | .py | doc: Torch-native Muse 1.2 / Muse Spark text model for SGLang. defines: MuseSpark1xLogitsProcessor, _is_rocm, _moe_backend, _want_triton_moe, _want_fused_moe, _warn_tlx_moe_fallback, _run_t… |
| [python/sglang/srt/rocm_muse_spark/muse_moe_flydsl.py :L42-L66](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/muse_moe_flydsl.py#L42-L66) | .py | doc: FlyDSL Muse Spark MoE: same contract as ``muse_moe_triton``. defines: _require_flydsl, _pick_flydsl_config, _cached_finalize_launch, _cached_splitk_silu_launch, _launch_gemm, muse_moe_… |
| [python/sglang/srt/rocm_muse_spark/muse_moe_triton.py :L41-L65](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/muse_moe_triton.py#L41-L65) | .py | doc: Triton kernels for the Muse Spark MoE on ROCm (gfx950): BF16 and MXFP4 (Quark) experts. defines: _fp4_e2m1_to_f32, fused_moe_gemm_kernel, _splitk_silu_mul_kernel, finalize_norm_weighte… |
| [python/sglang/srt/rocm_muse_spark/muse_qk_norm.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/muse_qk_norm.py#L19-L43) | .py | doc: Fused per-head RMSNorm for q and k (+ query scale) in one Triton launch. defines: _rope_pairs, _qk_norm_kernel, qk_norm_supported, fused_qk_norm |
| [python/sglang/srt/rocm_muse_spark/mxfp4_moe.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/mxfp4_moe.py#L29-L53) | .py | doc: Muse Spark MoE experts with MXFP4 activations (Quark MXFP4 checkpoints, MI355X). defines: _has_module, _is_gfx1250, _finalize_per_slot, run_compact_a4, _compact_a4_operands, prepare_a4… |
| [python/sglang/srt/rocm_muse_spark/nvfp4_moe.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/nvfp4_moe.py#L26-L50) | .py | doc: Corrected TRT-LLM FP4 weight alignment for the Muse Spark routed experts. defines: _align_fp4_moe_weights_for_flashinfer_trtllm, MuseSparkNvFp4FusedMoEMethod |
| [python/sglang/srt/rocm_muse_spark/router_pooler.py :L50-L74](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/router_pooler.py#L50-L74) | .py | doc: Muse Spark MoE routing front on ROCm: one kernel sequence for the FP32 router and the BF16 pooler. defines: can_share_router_pooler, can_route_fp8_joint, _routing_front_matches, route_… |
| [python/sglang/srt/rocm_muse_spark/sequence_parallel.py :L74-L98](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/sequence_parallel.py#L74-L98) | .py | doc: Sequence-parallel Muse Spark prefill on ROCm, with Ulysses all-to-all attention. defines: SPShape, sp_shape, sp_shard, sp_gather, _num_cus, _push_tuning, _rs_unrolled_tuning, _push_pla… |
| [python/sglang/srt/rocm_muse_spark/triton_sum.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/rocm_muse_spark/triton_sum.py#L19-L43) | .py | doc: Triton sum kernel for cross-CUDA-version bitwise parity. defines: triton_sum, _triton_sum_kernel |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
