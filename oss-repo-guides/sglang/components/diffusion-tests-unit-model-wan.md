# Diffusion tests: unit/model-wan

**Scope:** python/sglang/multimodal_gen/test/unit/model-wan · **Tracked files:** 17 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 17 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_lora_musubi_wan.py :L38-L62](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_lora_musubi_wan.py#L38-L62) | .py | doc: musubi-tuner Wan LoRAs (lora_unet_blocks_N_*) load like the official Wan layout. defines: _musubi, _delta, test_musubi_wan_matches_the_diffusers_conversion, test_musubi_wan_normalizes_… |
| [python/sglang/multimodal_gen/test/unit/test_turbo_wan_backend.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_turbo_wan_backend.py#L9-L33) | .py | defines: TestTurboWanBackendSelection |
| [python/sglang/multimodal_gen/test/unit/test_wan_animate_2_config.py :L116-L140](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_wan_animate_2_config.py#L116-L140) | .py | doc: Unit tests for the Wan-Animate-2 configs, registry wiring, request handling and the defines: test_pipeline_local_loader_preserves_shared_transformer_registry, test_text_encoder_counts_… |
| [python/sglang/multimodal_gen/test/unit/test_wan_animate_2_parallelism.py :L61-L85](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_wan_animate_2_parallelism.py#L61-L85) | .py | doc: Unit tests for the Wan-Animate-2 block mask, shape math and per-clip reference K/V ownership. defines: _mask_probe, test_block_mask_head_agnostic_and_masks_correctly, test_geometry_cac… |
| [python/sglang/multimodal_gen/test/unit/test_wan_gelu_mlp.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_wan_gelu_mlp.py#L23-L47) | .py | defines: test_wan_gelu_mlp_quality_path_and_lossless_restore, test_wan_nvfp4_mlp_defers_bias_for_gelu_fusion, test_wan_nvfp4_mlp_does_not_mark_excluded_linear |
| [python/sglang/multimodal_gen/test/unit/test_wan_pipeline_config.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_wan_pipeline_config.py#L19-L43) | .py | defines: test_wan_prompt_embed_accessors_return_transformer_tensor, test_wan_text_padding_is_off_by_default, test_wan_text_padding_modes, test_wan_text_padding_rejects_unknown_mode, test_wa… |
| [python/sglang/multimodal_gen/test/unit/test_wan_rocm_flydsl_dispatch.py :L22-L46](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_wan_rocm_flydsl_dispatch.py#L22-L46) | .py | defines: _supports_5120, test_wan_high_quality_aligned_norm_uses_flydsl, test_wan_norm_uses_native_when_disabled_or_unaligned, test_wan_transformer_block_marks_high_quality_sites, test_wan_… |
| [python/sglang/multimodal_gen/test/unit/test_wan_s2v_audio_encoder.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_wan_s2v_audio_encoder.py#L18-L42) | .py | doc: Wan2.2-S2V audio bucketing: which audio features each output video frame receives. defines: _bucket, _taps, test_audio_bucket_clamps_taps_and_zero_fills_past_the_audio, test_audio_buck… |
| [python/sglang/multimodal_gen/test/unit/test_wan_s2v_audio_encoder_placement.py :L32-L56](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_wan_s2v_audio_encoder_placement.py#L32-L56) | .py | doc: Wan2.2-S2V before-denoising stage: residency, output rate, remote-input downloads. defines: _stage, _AudioEncoder, test_every_request_stages_the_audio_encoder_through_the_residency_man… |
| [python/sglang/multimodal_gen/test/unit/test_wan_streamed_encode.py :L42-L66](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_wan_streamed_encode.py#L42-L66) | .py | doc: Encoding Wan video while its VAE decodes must not change the MP4. defines: _vae_config, _vae, _server_args, _stage, _video_request, TestStreamedEncode |
| [python/sglang/multimodal_gen/test/unit/test_wan_t2v_size.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_wan_t2v_size.py#L28-L52) | .py | defines: _server_args, _build_video_sampling, test_http_size_aligns_to_the_patch_grid, test_i2v_config_keeps_requested_size, test_diffusers_backend_keeps_requested_size, test_warmup_resolut… |
| [python/sglang/multimodal_gen/test/unit/test_wan_temb_table_slices.py :L38-L62](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_wan_temb_table_slices.py#L38-L62) | .py | defines: TestWanTembTableSlices, _RopeRecorder, TestWanStepHostOverhead |
| [python/sglang/multimodal_gen/test/unit/test_wan_ti2v_helpers.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_wan_ti2v_helpers.py#L16-L40) | .py | defines: TestWanTI2VHelpers |
| [python/sglang/multimodal_gen/test/unit/test_wan_ti2v_size.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_wan_ti2v_size.py#L18-L42) | .py | defines: _ti2v_server_args, _build_video_sampling, test_http_size_aligns_to_the_patch_grid, test_diffusers_backend_keeps_requested_size, test_text_only_warmup_resolution_aligns_to_the_patch… |
| [python/sglang/multimodal_gen/test/unit/test_wan_vae_attention_rows.py :L14-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_wan_vae_attention_rows.py#L14-L33) | .py | doc: The Wan VAE attention block over a row range equals those rows of the defines: TestWanVaeAttentionRows |
| [python/sglang/multimodal_gen/test/unit/test_wan_vae_dupup.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_wan_vae_dupup.py#L27-L51) | .py | defines: test_add_into_matches_materialized_shortcut, test_residual_up_block_uses_fused_shortcut |
| [python/sglang/multimodal_gen/test/unit/test_wan_vae_on_frames.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_wan_vae_on_frames.py#L16-L40) | .py | doc: AutoencoderKLWan.decode hands out every frame once, in order, once it is final. defines: _vae, test_causal_decode_hands_out_each_latent_frames_pixels, test_whole_clip_decode_hands_over… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
