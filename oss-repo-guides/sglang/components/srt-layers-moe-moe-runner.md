# SRT layers: moe / moe runner

**Scope:** python/sglang/srt/layers/moe/moe_runner · **Tracked files:** 14 · **Revision:** 0d311f2508d8

MoE runners/configuration choose expert kernels and workspaces by backend, shape, and architecture.

## How the files collaborate

Walk router output and expert indices into runner selection, workspace/dispatch, grouped expert GEMM, and output combine. Runner choice depends on platform, dtype, shape, parallelism and available extensions; compare fallback and optimized paths, then trace a correctness test and a benchmark for the same dispatch branch.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 14 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/moe/moe_runner/__init__.py :L1-L4](../../../../OSS/sglang/python/sglang/srt/layers/moe/moe_runner/__init__.py#L1-L4) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/layers/moe/moe_runner/aiter.py :L50-L74](../../../../OSS/sglang/python/sglang/srt/layers/moe/moe_runner/aiter.py#L50-L74) | .py | defines: AiterQuantType, AiterMoeQuantInfo, AiterRunnerInput, AiterRunnerOutput, aiter_swiglu_oai_limit, _aiter_activation, _aiter_quant_type, _aiter_fused_moe_supports_no_combine … |
| [python/sglang/srt/layers/moe/moe_runner/ascend.py :L44-L68](../../../../OSS/sglang/python/sglang/srt/layers/moe/moe_runner/ascend.py#L44-L68) | .py | doc: Ascend MoE runner backend with NPU‑specific ops. defines: _uses_fused_gmm1, _reshape_received_scale, AscendRunnerInput, AscendRunnerOutput, AscendRunnerCore, AscendQuantInfo, _routing_… |
| [python/sglang/srt/layers/moe/moe_runner/base.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/layers/moe/moe_runner/base.py#L26-L50) | .py | defines: moe_output_buffer_ctx, MoeRunnerConfig, RunnerInput, RunnerOutput, MoeQuantInfo, MoeRunnerCore, DispatchMoeRunnerCore, FusedOpPool … |
| [python/sglang/srt/layers/moe/moe_runner/deep_gemm.py :L91-L115](../../../../OSS/sglang/python/sglang/srt/layers/moe/moe_runner/deep_gemm.py#L91-L115) | .py | defines: _is_h20, _cast_to_e8m0_with_rounding_up, copy_list_to_gpu_no_ce, set_masked_standard_layout_memory_budget, _estimate_masked_standard_layout_peak_bytes, _masked_activation_unsupport… |
| [python/sglang/srt/layers/moe/moe_runner/deep_gemm_sm120.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/layers/moe/moe_runner/deep_gemm_sm120.py#L34-L58) | .py | doc: SM120-specific DeepGEMM MoE path. defines: use_swizzle, allows_masked_standard_layout, _eligible, maybe_pre_permute, maybe_post_permute, _pre_permute_standard_contig |
| [python/sglang/srt/layers/moe/moe_runner/flashinfer_cutedsl.py :L48-L72](../../../../OSS/sglang/python/sglang/srt/layers/moe/moe_runner/flashinfer_cutedsl.py#L48-L72) | .py | defines: use_cutedsl_moe_swap_ab, _use_cutedsl_moe_swap_ab, cutedsl_quant_scale_to_scalar, resolve_cutedsl_standard_scales, _cutedsl_wrapper_activation_type, _make_per_token_global_scale, r… |
| [python/sglang/srt/layers/moe/moe_runner/flashinfer_cutlass.py :L52-L76](../../../../OSS/sglang/python/sglang/srt/layers/moe/moe_runner/flashinfer_cutlass.py#L52-L76) | .py | doc: FlashInfer CUTLASS MoE fused funcs. defines: FlashInferCutlassMoeQuantInfo, materialize_swiglu_params_for_cutlass, FlashInferCutlassMxfp4MoeQuantInfo, _flashinfer_cutlass_fused_moe, _c… |
| [python/sglang/srt/layers/moe/moe_runner/flashinfer_trtllm.py :L70-L94](../../../../OSS/sglang/python/sglang/srt/layers/moe/moe_runner/flashinfer_trtllm.py#L70-L94) | .py | defines: trtllm_moe_enable_pdl, FlashInferTrtllmDeferredFinalizeOutput, flashinfer_trtllm_deferred_finalize_context, is_deferred_finalize_enabled, finalize_flashinfer_trtllm_deferred_output… |
| [python/sglang/srt/layers/moe/moe_runner/hpc_ops.py :L49-L73](../../../../OSS/sglang/python/sglang/srt/layers/moe/moe_runner/hpc_ops.py#L49-L73) | .py | defines: has_hpc_ops, pad_hpc_ops_block_scale, HpcOpsMoeQuantInfo, _check_runner_config_supported, fused_experts_none_to_hpc_ops |
| [python/sglang/srt/layers/moe/moe_runner/humming.py :L57-L81](../../../../OSS/sglang/python/sglang/srt/layers/moe/moe_runner/humming.py#L57-L81) | .py | defines: get_standard_humming_moe_gemm_type, HummingRunnerInput, HummingRunnerOutput, HummingMoeQuantInfo, _humming_moe_runner_core_run_fake, humming_moe_runner_core_run, HummingRunnerCore,… |
| [python/sglang/srt/layers/moe/moe_runner/marlin.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/layers/moe/moe_runner/marlin.py#L24-L48) | .py | defines: _unpack_packed_topk_kernel, _fused_unpack_packed_topk, MarlinMoeQuantInfo, fused_experts_none_to_marlin |
| [python/sglang/srt/layers/moe/moe_runner/runner.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/layers/moe/moe_runner/runner.py#L37-L61) | .py | defines: register_moe_runner_core, MoeRunner |
| [python/sglang/srt/layers/moe/moe_runner/triton.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/layers/moe/moe_runner/triton.py#L29-L53) | .py | defines: TritonRunnerInput, TritonRunnerOutput, TritonMoeQuantInfo, _topk_ids_may_be_nonlocal, TritonRunnerCore, fused_experts_none_to_triton, pre_permute_standard_to_triton, post_permute_t… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
