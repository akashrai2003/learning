# Registered tests: moe

**Scope:** test/registered/moe · **Tracked files:** 22 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 22 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/moe/test_cutedsl_moe.py :L30-L54](../../../../OSS/sglang/test/registered/moe/test_cutedsl_moe.py#L30-L54) | .py | defines: _interleave_w13_halves, _create_cutedsl_wrapper_tensors, _quantize_local_expert_weights, _run_wrapper, _quant_dequant_fp4_reference, _compute_reference_moe_fp4, compute_routing, pr… |
| [test/registered/moe/test_flashinfer_a2a_cutedsl_v2.py :L30-L54](../../../../OSS/sglang/test/registered/moe/test_flashinfer_a2a_cutedsl_v2.py#L30-L54) | .py | doc: Test CuteDSL FP4 MoE + FlashInfer alltoall on B200 with DP attention. defines: TestCuteDslFlashinferA2A |
| [test/registered/moe/test_flashinfer_a2a_cutlass.py :L36-L60](../../../../OSS/sglang/test/registered/moe/test_flashinfer_a2a_cutlass.py#L36-L60) | .py | doc: Test FlashInfer Cutlass BF16 MoE + FlashInfer alltoall on B200 with DP attention. defines: TestFlashinferCutlassFlashinferA2A |
| [test/registered/moe/test_flashinfer_fp8_routed.py :L28-L52](../../../../OSS/sglang/test/registered/moe/test_flashinfer_fp8_routed.py#L28-L52) | .py | doc: Native FP8 routing keeps live-count bounds, score values, and deferred top-k. defines: TestFlashinferFp8Routed |
| [test/registered/moe/test_fused_append_remap_per_rank_shared_slots.py :L30-L54](../../../../OSS/sglang/test/registered/moe/test_fused_append_remap_per_rank_shared_slots.py#L30-L54) | .py | doc: Unit tests for fused append + per-rank shared-slot remap. defines: _reference_append_remap, TestFusedAppendRemapPerRankSharedSlots |
| [test/registered/moe/test_fused_append_shared_experts.py :L29-L53](../../../../OSS/sglang/test/registered/moe/test_fused_append_shared_experts.py#L29-L53) | .py | doc: Unit tests for ``fused_append_shared_experts_with_weights``. defines: _eager_append, _eager_gate, TestFusedAppendSharedExperts |
| [test/registered/moe/test_fused_append_shared_experts_top6.py :L28-L52](../../../../OSS/sglang/test/registered/moe/test_fused_append_shared_experts_top6.py#L28-L52) | .py | doc: Unit tests for ``fused_append_shared_experts`` with a non-power-of-two topk. defines: _reference_append, TestFusedAppendSharedExpertsTop6 |
| [test/registered/moe/test_fused_moe.py :L27-L51](../../../../OSS/sglang/test/registered/moe/test_fused_moe.py#L27-L51) | .py | defines: TestFusedMOE, TestFusedMoeSumAllReduce |
| [test/registered/moe/test_glm4_moe_models.py :L17-L41](../../../../OSS/sglang/test/registered/moe/test_glm4_moe_models.py#L17-L41) | .py | defines: TestGLM4MoE |
| [test/registered/moe/test_hash_topk.py :L24-L48](../../../../OSS/sglang/test/registered/moe/test_hash_topk.py#L24-L48) | .py | defines: _set_dummy_server_args, test_hash_topk_remaps_per_rank_fused_shared_slots, test_hash_topk_empty_output_keeps_per_rank_shared_slot, test_deepep_empty_forward_does_not_append_shared_… |
| [test/registered/moe/test_hpc_ops_moe.py :L34-L58](../../../../OSS/sglang/test/registered/moe/test_hpc_ops_moe.py#L34-L58) | .py | doc: Numerical tests for the HPC-Ops FP8 MoE runner backend. defines: _sm90, _ensure_dist_initialized, _quant_blockwise, TestHpcOpsMoeBlockwise |
| [test/registered/moe/test_hybrid_dp_ep_tp_mtp.py :L23-L47](../../../../OSS/sglang/test/registered/moe/test_hybrid_dp_ep_tp_mtp.py#L23-L47) | .py | defines: Test00, Test01, Test02, Test03, Test04, Test05, Test06, Test07 … |
| [test/registered/moe/test_moe_ep.py :L20-L44](../../../../OSS/sglang/test/registered/moe/test_moe_ep.py#L20-L44) | .py | defines: TestEp |
| [test/registered/moe/test_moe_ep_extra.py :L24-L48](../../../../OSS/sglang/test/registered/moe/test_moe_ep_extra.py#L24-L48) | .py | doc: Extra: TP=2 EP=2 with FP8 + DeepGEMM MoE backend. defines: TestEpDeepGEMM |
| [test/registered/moe/test_shared_expert_routing_extra.py :L24-L48](../../../../OSS/sglang/test/registered/moe/test_shared_expert_routing_extra.py#L24-L48) | .py | doc: Extended shared-slot routing and compiled model-context coverage. defines: TestSelectExpertsPerRankSharedSlots, TestSharedExpertsCompiledContext |
| [test/registered/moe/test_topk_padded_region.py :L33-L57](../../../../OSS/sglang/test/registered/moe/test_topk_padded_region.py#L33-L57) | .py | defines: _eager_fill_padded_rows, _ComparisonDtypeRecorder, TestTopkPaddedRegionEagerDtype, TestTopkPaddedRegion, TestFillPaddedRowsStrided, TestZeroPaddedRegionIdempotent, TestPostProcessP… |
| [test/registered/moe/test_topk_renormalize_degenerate.py :L38-L62](../../../../OSS/sglang/test/registered/moe/test_topk_renormalize_degenerate.py#L38-L62) | .py | doc: Regression test: top-k renormalization must not emit NaN for degenerate tokens. defines: TestTopkRenormalizeDegenerate |
| [test/registered/moe/test_torch_compile_moe.py :L23-L47](../../../../OSS/sglang/test/registered/moe/test_torch_compile_moe.py#L23-L47) | .py | defines: TestTorchCompileMoe |
| [test/registered/moe/test_triton_moe_channel_fp8_kernel.py :L17-L41](../../../../OSS/sglang/test/registered/moe/test_triton_moe_channel_fp8_kernel.py#L17-L41) | .py | defines: native_w8a8_per_token_matmul, fp8_mask, torch_w8a8_per_column_moe, TestW8A8FP8FusedMoE |
| [test/registered/moe/test_triton_moe_padding.py :L29-L53](../../../../OSS/sglang/test/registered/moe/test_triton_moe_padding.py#L29-L53) | .py | doc: Padded routes must contribute zero even when every expert is local. defines: TestTritonMoePadding |
| [test/registered/moe/test_xing4_0_model.py :L17-L41](../../../../OSS/sglang/test/registered/moe/test_xing4_0_model.py#L17-L41) | .py | defines: TestXing4_0 |
| [test/registered/moe/test_zero_experts.py :L14-L38](../../../../OSS/sglang/test/registered/moe/test_zero_experts.py#L14-L38) | .py | defines: TestZeroExpertsComputeTriton |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
