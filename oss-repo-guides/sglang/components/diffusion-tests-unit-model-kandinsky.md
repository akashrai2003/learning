# Diffusion tests: unit/model-kandinsky

**Scope:** python/sglang/multimodal_gen/test/unit/model-kandinsky · **Tracked files:** 22 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 22 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/kandinsky6_sr_release_configs.py :L1-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/kandinsky6_sr_release_configs.py#L1-L25) | .py | doc: The real component configs (no weights) of the two official Kandinsky 6 VSR Diffusers repos, verbatim from the Hub. |
| [python/sglang/multimodal_gen/test/unit/kandinsky6_sr_tiny_components.py :L117-L141](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/kandinsky6_sr_tiny_components.py#L117-L141) | .py | doc: Tiny random Kandinsky 6 SR components and requests for the stage-level tests. defines: _randomize, build_components, make_stage, make_request, random_video, super_resolve |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_arch_config.py :L25-L49](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_arch_config.py#L25-L49) | .py | doc: Checkpoint architecture validation and native parameter-name mapping. defines: test_audio_dimension_inheritance_and_overrides, test_incompatible_audio_dimensions_are_rejected, test_che… |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_audio_vae_weight_norm.py :L48-L72](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_audio_vae_weight_norm.py#L48-L72) | .py | doc: GAP 2 regression: ``Kandinsky6AudioVAE`` must not re-renormalize an defines: _tiny_audio_vae_config, test_mmaudio_vae_remove_weight_norm_is_idempotent, test_audio_vae_weights_are_not_r… |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_bf16_dtype.py :L49-L73](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_bf16_dtype.py#L49-L73) | .py | doc: BF16 forward, attention dispatch, CUDA graph and cache lifetime regressions. defines: _randomize, test_bf16_projection_accepts_fp32_conditioning, test_attention_backend_dispatch_and_re… |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_clip_loading.py :L48-L72](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_clip_loading.py#L48-L72) | .py | defines: test_request_max_length_preserves_fixed_encoder_context, test_clip_uses_shared_native_loader, test_clip_bare_and_prefixed_checkpoints_match, test_bare_text_checkpoint_preserves_pro… |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_layerwise_offload.py :L54-L78](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_layerwise_offload.py#L54-L78) | .py | doc: Exercise the declared offload groups, not just component selection. defines: single_gpu, _dit, _audio_vae, _sr_vae, _upscaler, test_layerwise_groups_preserve_repeated_forwards |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_lora.py :L55-L79](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_lora.py#L55-L79) | .py | doc: Load real PEFT safetensors through Kandinsky6's native adapter mapping. defines: test_peft_adapter_maps_to_native_layers |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_pipeline_contract.py :L40-L64](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_pipeline_contract.py#L40-L64) | .py | doc: Pipeline wiring, residency precision and joint video/audio denoising. defines: _make_pipeline, test_disagg_role_rejects_non_monolithic_deployment, _pro_distill_scheduler, test_componen… |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_registry.py :L70-L94](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_registry.py#L70-L94) | .py | doc: Kandinsky 6 model routing and request defaults, without Hub access. defines: clear_registry_cache, test_model_routing, test_detectors_do_not_overlap, test_local_bundle_routing, test_re… |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_rope.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_rope.py#L10-L34) | .py | defines: test_3d_rope_broadcast_matches_materialized_axes, test_rotary_cpu_and_autograd, test_rotary_uses_fused_kernel, test_rotary_cast_preserves_rounding_and_autograd |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_sequence_parallel.py :L35-L59](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_sequence_parallel.py#L35-L59) | .py | doc: Compare native Ulysses/Ring joint video-audio forwards with a single GPU. defines: _forward, _launch, test_joint_video_audio_sequence_parallel, test_joint_video_audio_tensor_sequence_p… |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_config.py :L30-L54](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_config.py#L30-L54) | .py | doc: Kandinsky 6 SR checkpoint configuration and CLI request validation. defines: parse, test_arch_config_parses_an_official_config_and_maps_checkpoint_names, test_unknown_sr_params_keys_ar… |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_decode_parallel.py :L56-L80](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_decode_parallel.py#L56-L80) | .py | doc: SR decode parallelism must preserve causal state and request isolation. defines: _decode, _exact_fp32, _assert_bf16_tile_close, _run_requests, test_sr_parallel_decode |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_http_request.py :L26-L50](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_http_request.py#L26-L50) | .py | doc: Prompt admission and SR fields through the real JSON and multipart endpoints. defines: test_prompt_admission_and_sr_fields, test_multipart_allowlist_drops_undeclared_fields |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_loading.py :L45-L69](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_loading.py#L45-L69) | .py | doc: Strict loading, dtype and config contracts for tiny Kandinsky 6 SR components. defines: cpu_only, _dit_config, _dit, _official_state_dict, _load_through_the_real_loader, test_complete_… |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_official_release_configs.py :L61-L85](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_official_release_configs.py#L61-L85) | .py | doc: Validate release config shapes and component loading without downloading weights. defines: Bundle, _prefixes, _dit_config, _load_scheduler, test_real_transformer_config_builds_the_rele… |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_sequence_parallel.py :L36-L60](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_sequence_parallel.py#L36-L60) | .py | doc: Verify SR token sharding, TP weight loading, and repeated distributed forwards. defines: _forward, _launch, test_sr_two_gpus, test_sr_four_gpus |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_stages.py :L71-L95](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_stages.py#L71-L95) | .py | doc: Native SR stage-chain parity, component residency and video/audio hand-offs. defines: tiny_resolutions, test_stage_chain_reproduces_the_pure_orchestration, test_mismatched_sampler_fail… |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_tiling.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_tiling.py#L31-L55) | .py | doc: Tile blending and initial latent precision. defines: test_hann_blending_preserves_constant_color_including_corners, test_uncovered_pixels_are_zero_not_nan, test_initial_latent_uses_dit… |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_video_io.py :L36-L60](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_sr_video_io.py#L36-L60) | .py | doc: Streaming input / output helpers of Kandinsky 6 video SR (fps and frame budget). defines: clip_to_aligned_frames, _reference_resample, _stream_select, _reference_select, test_streaming… |
| [python/sglang/multimodal_gen/test/unit/test_kandinsky6_stages.py :L43-L67](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_kandinsky6_stages.py#L43-L67) | .py | doc: Image batching and audio/video alignment through real Kandinsky 6 stages. defines: server_args, ImageVAE, test_image_preprocessing_preserves_aspect_and_center_crops, test_image_request… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
