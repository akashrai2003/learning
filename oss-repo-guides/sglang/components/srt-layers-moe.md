# SRT layers: moe

**Scope:** python/sglang/srt/layers/moe · **Tracked files:** 23 · **Revision:** 0d311f2508d8

MoE routers, expert dispatch, and model layers connect token routing to expert compute and output combination.

## How the files collaborate

Walk router output and expert indices into runner selection, workspace/dispatch, grouped expert GEMM, and output combine. Runner choice depends on platform, dtype, shape, parallelism and available extensions; compare fallback and optimized paths, then trace a correctness test and a benchmark for the same dispatch branch.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 23 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/moe/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/layers/moe/__init__.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/layers/moe/cutlass_moe.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/layers/moe/cutlass_moe.py#L30-L54) | .py | doc: CUTLASS based Fused MoE kernels. defines: cutlass_fused_experts_fp8 |
| [python/sglang/srt/layers/moe/cutlass_w4a8_moe.py :L44-L68](../../../../OSS/sglang/python/sglang/srt/layers/moe/cutlass_w4a8_moe.py#L44-L68) | .py | doc: Cutlass W4A8 MoE kernel. defines: cutlass_w4a8_moe, cutlass_w4a8_moe_deepep_normal, cutlass_w4a8_moe_deepep_ll |
| [python/sglang/srt/layers/moe/expert_executor.py :L11-L31](../../../../OSS/sglang/python/sglang/srt/layers/moe/expert_executor.py#L11-L31) | .py | defines: MoeExpertExecutorContext |
| [python/sglang/srt/layers/moe/expert_pack.py :L41-L65](../../../../OSS/sglang/python/sglang/srt/layers/moe/expert_pack.py#L41-L65) | .py | doc: Runtime reader and VRAM cache for SGLANG-EXPERTPACK-v1. defines: _fixed_string, _sha256_file, ExpertPackHeader, ExpertPackEntry, _CacheSlot, _initialize_runtime_state, ExpertPackStore,… |
| [python/sglang/srt/layers/moe/flashinfer_cutedsl_moe.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/layers/moe/flashinfer_cutedsl_moe.py#L11-L35) | .py | defines: get_cute_dtype, flashinfer_cutedsl_moe_masked |
| [python/sglang/srt/layers/moe/flashinfer_megamoe.py :L47-L71](../../../../OSS/sglang/python/sglang/srt/layers/moe/flashinfer_megamoe.py#L47-L71) | .py | doc: Generic FlashInfer MegaMOE backend (moe_ep.MoEEpMegaLayer). defines: _format_megakernel_config, _capture_safe_ue8m0_pack, FlashInferMegaMoeQuantInfo, _resolve_max_tokens_per_rank, _res… |
| [python/sglang/srt/layers/moe/flashinfer_megamoe_autotune.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/layers/moe/flashinfer_megamoe_autotune.py#L34-L58) | .py | doc: Startup tuning and immutable capacity profiles for FlashInfer MegaMoE. defines: _AutotuneContext, megamoe_autotune_context, forward_megamoe, _log_decode_workspace_skipped, _capacities,… |
| [python/sglang/srt/layers/moe/flashinfer_trtllm_moe.py :L8-L32](../../../../OSS/sglang/python/sglang/srt/layers/moe/flashinfer_trtllm_moe.py#L8-L32) | .py | defines: _fake_fp8_block_scale_moe_out, trtllm_fp8_block_scale_moe_out_wrapper, _fake_fp8_block_scale_routed_moe_out, trtllm_fp8_block_scale_routed_moe_out_wrapper, _fake_fp8_per_tensor_sca… |
| [python/sglang/srt/layers/moe/fused_moe_native.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/layers/moe/fused_moe_native.py#L21-L45) | .py | doc: Torch-native implementation for FusedMoE. This is used for torch.compile. defines: fused_moe_forward_native, moe_forward_native |
| [python/sglang/srt/layers/moe/glm_mxfp4_gluon.py :L42-L66](../../../../OSS/sglang/python/sglang/srt/layers/moe/glm_mxfp4_gluon.py#L42-L66) | .py | doc: Native SGLang integration for GLM Quark MXFP4 Gluon MoE kernels. defines: _require, _pack_weight, _pack_scale, _kernel_name, validate_gluon_quant_method, GlmMxfp4GluonMoeBackend |
| [python/sglang/srt/layers/moe/gluon_backend.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/layers/moe/gluon_backend.py#L15-L39) | .py | defines: GluonMoeBackend, bind_gluon_moe_backend, prepare_gluon_moe_weights, should_use_gluon_moe, forward_gluon_moe |
| [python/sglang/srt/layers/moe/hash_topk.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/layers/moe/hash_topk.py#L34-L58) | .py | defines: HashTopK |
| [python/sglang/srt/layers/moe/kt_ep_wrapper.py :L41-L65](../../../../OSS/sglang/python/sglang/srt/layers/moe/kt_ep_wrapper.py#L41-L65) | .py | doc: KT Expert Parallelism Wrapper for MoE layers. defines: KTConfig, create_kt_config_from_server_args, mask_cpu_expert_ids, KTEPWrapperMethod |
| [python/sglang/srt/layers/moe/mega_gate.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/layers/moe/mega_gate.py#L26-L50) | .py | defines: MegaGateRouting, mega_gate_supported, should_use_mega_gate, _captures_routed_experts, _ones, _physical_dispatch_maps, mega_gate_forward_scope, _gate_row_masks … |
| [python/sglang/srt/layers/moe/mega_moe.py :L54-L78](../../../../OSS/sglang/python/sglang/srt/layers/moe/mega_moe.py#L54-L78) | .py | doc: Mega-MoE forward path and expert-weight prep shared by Deepseek V2/V4. defines: _use_amd_flydsl_mega_moe, _mega_moe_mma_type, _mega_moe_max_num_sms, _configure_mega_moe_deep_gemm_num_s… |
| [python/sglang/srt/layers/moe/mega_moe_flydsl.py :L38-L62](../../../../OSS/sglang/python/sglang/srt/layers/moe/mega_moe_flydsl.py#L38-L62) | .py | doc: Aiter MegaMoEV2 (gfx95) and MegaMoEGfx1250 adapters for the SGLang MegaMoE hooks. defines: _import_aiter_megamoe, _mtpr, _decode_mtpr, _warn_decode_mtpr_merged, _capacities, _is_decode… |
| [python/sglang/srt/layers/moe/mega_moe_sm90.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/layers/moe/mega_moe_sm90.py#L28-L52) | .py | doc: SM90 FP8 Mega-MoE forward path and expert-weight prep. defines: is_sm90_fp8_mega_moe_available, run_sm90_mega_routed, _interleave_l1_weight_only, build_sm90_mega_moe_experts_weights |
| [python/sglang/srt/layers/moe/qwen4_decode.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/layers/moe/qwen4_decode.py#L28-L52) | .py | doc: Single-token BF16 Qwen4 MoE finalize, shared gate and TP4 collective. defines: _get_decode_lease, prepare_qwen4_decode_comm, qwen4_decode_moe |
| [python/sglang/srt/layers/moe/route_quant_handoff.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/layers/moe/route_quant_handoff.py#L37-L61) | .py | doc: Attempt-and-verify handoff for the fused K3 MoE-front prep launch. defines: _Handoff, stage, clear, bind_select_experts, take_padded_rows_masked, try_route_quant_fused, _publish, take_… |
| [python/sglang/srt/layers/moe/topk.py :L113-L137](../../../../OSS/sglang/python/sglang/srt/layers/moe/topk.py#L113-L137) | .py | defines: _compile_unless_batch_invariant, _use_rocm_triton_softmax_topk, _use_aiter_topk_gating_softmax, TopKConfig, TopKOutputChecker, TopKOutputFormat, TopKOutput, StandardTopKOutput … |
| [python/sglang/srt/layers/moe/utils.py :L36-L60](../../../../OSS/sglang/python/sglang/srt/layers/moe/utils.py#L36-L60) | .py | defines: MoeA2ABackend, AscendOpsConfig, _MoeRunnerBackendPredicates, MoeRunnerBackend, RegisteredMoeRunnerBackend, register_moe_runner_backend_name, resolve_moe_runner_backend, DeepEPv2Fp8… |
| [python/sglang/srt/layers/moe/waterfill.py :L33-L57](../../../../OSS/sglang/python/sglang/srt/layers/moe/waterfill.py#L33-L57) | .py | doc: Waterfill: shared expert as 9th routed expert, dispatched to least-loaded rank. defines: expand_topk_with_shared_expert, WaterfillBalancer |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
