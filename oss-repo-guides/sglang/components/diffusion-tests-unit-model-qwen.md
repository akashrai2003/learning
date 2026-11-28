# Diffusion tests: unit/model-qwen

**Scope:** python/sglang/multimodal_gen/test/unit/model-qwen · **Tracked files:** 22 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 22 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_comfyui_qwen_image21.py :L41-L65](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_comfyui_qwen_image21.py#L41-L65) | .py | doc: ComfyUI integrated mode for Qwen-Image 2.1 (``qwen_image21``). defines: test_checkpoint_spec_splits_fused_gate_up_and_int8_scales, test_int8_marker_of_fused_gate_up_covers_both_halves,… |
| [python/sglang/multimodal_gen/test/unit/test_qwen2_5vl_generation.py :L36-L60](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen2_5vl_generation.py#L36-L60) | .py | defines: _StubQwen2_5VL, _AttentionRecorder, test_text_mlp_uses_single_rank_when_intermediate_size_is_not_tp_divisible, test_explicit_attention_mask_is_honored_without_a_cache, test_repetit… |
| [python/sglang/multimodal_gen/test/unit/test_qwen2_5vl_vision_rope.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen2_5vl_vision_rope.py#L27-L51) | .py | defines: _vision_positions, test_offloaded_vision_rope_matches_resident, test_edit_pipeline_rebuilds_vision_rope_after_offload, _create_edit_stages, test_edit_pipeline_vision_rope_survives_… |
| [python/sglang/multimodal_gen/test/unit/test_qwen3_5_encoder.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen3_5_encoder.py#L17-L41) | .py | defines: restore_attention_backend, small_text_encoder, native_encoder, cuda_reference, test_native_encoder_registry_and_checkpoint, test_conditional_generation_checkpoint_loads_only_the_te… |
| [python/sglang/multimodal_gen/test/unit/test_qwen3_encoder.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen3_encoder.py#L11-L35) | .py | defines: _CaptureLayer, _IdentityNorm, test_mlp_reuses_srt_activation_without_server_context, test_default_position_ids_batch_shape, test_fp8_qkv_scale_uses_the_packed_parameter_loader |
| [python/sglang/multimodal_gen/test/unit/test_qwen3_encoder_cuda.py :L39-L63](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen3_encoder_cuda.py#L39-L63) | .py | doc: Qwen3 text encoder RoPE fast path on CUDA; no checkpoint needed. defines: encoder, _encode, test_padded_prompt_encodes_bitwise_like_the_native_rope |
| [python/sglang/multimodal_gen/test/unit/test_qwen3_encoder_graph_cuda.py :L57-L81](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen3_encoder_graph_cuda.py#L57-L81) | .py | doc: Qwen3 text encoder CUDA graph replay; no checkpoint needed. defines: _server_args, encoder, _build_encoder, _request, _encode, test_prompts_of_any_length_replay_one_graph_bitwise_like_… |
| [python/sglang/multimodal_gen/test/unit/test_qwen3vl_text.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen3vl_text.py#L18-L42) | .py | defines: _IdentityAttention, _ExplicitServerArgs, _FakeAttentionImpl, _FakeFABackend, _FakePlatform, test_qwen3vl_attention_uses_interleaved_mrope, test_qwen3vl_auxiliary_component_falls_ba… |
| [python/sglang/multimodal_gen/test/unit/test_qwen3vl_vision.py :L34-L58](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen3vl_vision.py#L34-L58) | .py | defines: test_vision_rope_device_transfer, test_native_vision_layout_matches_qwen3_merge_order, test_native_vision_keeps_checkpoint_parameter_names, test_native_vision_accepts_srt_linear_qu… |
| [python/sglang/multimodal_gen/test/unit/test_qwen_image21.py :L98-L122](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen_image21.py#L98-L122) | .py | defines: qwen21_server_args, test_qwen21_resolution_alignment, test_request_alignment_precedes_pipeline_validation, test_http_size_merging_preserves_alignment, test_cli_720p_shortcut_preser… |
| [python/sglang/multimodal_gen/test/unit/test_qwen_image21_attention_barrier.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen_image21_attention_barrier.py#L16-L40) | .py | doc: CPU regressions for single-GPU Qwen-Image-2.1 VAE tiling. defines: tiny_vae, test_context_tiles_match_untiled_output, test_context_tiling_is_single_process_only, test_nonresidual_archi… |
| [python/sglang/multimodal_gen/test/unit/test_qwen_image21_cuda.py :L65-L89](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen_image21_cuda.py#L65-L89) | .py | doc: Request-scoped prefix KV and graph replay regression tests; no checkpoint needed. defines: model, bf16_model, inputs, batched_inputs, test_batched_targets_preserve_ragged_prefixes_and_… |
| [python/sglang/multimodal_gen/test/unit/test_qwen_image21_distributed.py :L45-L69](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen_image21_distributed.py#L45-L69) | .py | doc: Two-rank TP / spatial-shard checks; ``test_two_ranks`` torchruns this file. defines: test_two_ranks, distributed, test_encoder_tp_shards_weights_and_preserves_conditioning, test_vae_sp… |
| [python/sglang/multimodal_gen/test/unit/test_qwen_image_batched_cfg.py :L46-L70](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen_image_batched_cfg.py#L46-L70) | .py | defines: _tiny_dit, _request, _stage, _denoise_step, test_streamed_dit_runs_both_cfg_branches_in_one_forward, test_layered_stays_serial, test_dit_offloaded_only_for_compile_warmup_stays_ser… |
| [python/sglang/multimodal_gen/test/unit/test_qwen_image_edit_multi_output.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen_image_edit_multi_output.py#L18-L42) | .py | defines: _sequential_requests, TestQwenImageEditMultipleOutputs |
| [python/sglang/multimodal_gen/test/unit/test_qwen_image_fp8_norm_quant.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen_image_fp8_norm_quant.py#L16-L40) | .py | doc: Unit tests for Qwen-Image ModelOpt FP8 norm+quant activation gates. defines: _attention, _block, TestQwenImageFp8NormQuantGate |
| [python/sglang/multimodal_gen/test/unit/test_qwen_image_joint_qkv.py :L59-L83](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen_image_joint_qkv.py#L59-L83) | .py | doc: Unit tests for Qwen-Image joint text-image Q/K/V destination buffers. defines: _linear, _passthrough, _RecordingAttention, _attention, _streams, _joint_flag, _JointQkvCase, TestQwenIma… |
| [python/sglang/multimodal_gen/test/unit/test_qwen_image_layered.py :L41-L65](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen_image_layered.py#L41-L65) | .py | defines: TestQwenImageLayeredPipelineConfig, TestLayeredOutputMapping, TestLayeredCFGOrder, TestQwenImageRequestConstants, _StopAfterPreprocess, TestLayeredInputAlpha |
| [python/sglang/multimodal_gen/test/unit/test_qwen_image_rope.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen_image_rope.py#L24-L48) | .py | defines: _reference_freqs, test_qwen_image_rope_coordinates_and_device_lifecycle, _tiny_qwen_image_dit, _tiny_qwen_image_inputs, test_batched_text_varlen_metadata_is_built_once |
| [python/sglang/multimodal_gen/test/unit/test_qwen_vision_parallel_groups.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen_vision_parallel_groups.py#L18-L42) | .py | doc: Qwen generation projections tested in the diffusion dependency environment. defines: TestQwenGenerationParallelGroups |
| [python/sglang/multimodal_gen/test/unit/test_qwen_vl_inputs.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen_vl_inputs.py#L14-L38) | .py | defines: model, test_qwen_vl_placeholder_masks, test_qwen_vl_embedding_and_decoder_accessors |
| [python/sglang/multimodal_gen/test/unit/test_qwen_vl_rope.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_qwen_vl_rope.py#L16-L40) | .py | defines: _RecordingRotaryEmbedding, test_qwen_vl_rope_supports_transformers_v5_config, test_qwen_vl_rope_enables_interleaved_layout_explicitly, test_qwen_vl_rope_does_not_require_srt_runtim… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
