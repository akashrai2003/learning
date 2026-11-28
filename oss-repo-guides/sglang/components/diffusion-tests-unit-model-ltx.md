# Diffusion tests: unit/model-ltx

**Scope:** python/sglang/multimodal_gen/test/unit/model-ltx · **Tracked files:** 19 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 19 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_comfyui_ltx_av.py :L40-L64](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_comfyui_ltx_av.py#L40-L64) | .py | doc: LTX-2.x audio-video ComfyUI integrated mode: checkpoint spec and step stage. defines: test_dit_config_comes_from_the_file, test_dit_config_rejects_video_only_files, test_dit_keys_exclu… |
| [python/sglang/multimodal_gen/test/unit/test_ltx23_per_sample_adaln.py :L26-L50](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx23_per_sample_adaln.py#L26-L50) | .py | defines: TestLTX23PerSampleAdaLN |
| [python/sglang/multimodal_gen/test/unit/test_ltx2_5_config.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx2_5_config.py#L31-L55) | .py | doc: LTX-2.5 config wiring. defines: TestLTX25DiTConfig, TestLTX25VAEConfig, TestLTX25ConnectorConfig, TestLTX25VocoderConfig, TestLTX25PipelineConfig, TestLTX25ImageConditioningCRF, TestLT… |
| [python/sglang/multimodal_gen/test/unit/test_ltx2_ada_values_layout.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx2_ada_values_layout.py#L10-L34) | .py | defines: _reference_ada_values, TestLTX2AdaValuesLayout |
| [python/sglang/multimodal_gen/test/unit/test_ltx2_bcg_coords.py :L40-L64](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx2_bcg_coords.py#L40-L64) | .py | defines: TestLTX2BCGCoords, TestLTX2GuidanceBCG, _DeviceSigmas, _AttentionBlock, TestLTX2DenseAttentionBCG, TestLTX2StepHostOverhead |
| [python/sglang/multimodal_gen/test/unit/test_ltx2_bongmath_anchor_refine.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx2_bongmath_anchor_refine.py#L10-L34) | .py | defines: _old_loop_fixed_point, TestLTX2BongmathAnchorRefine |
| [python/sglang/multimodal_gen/test/unit/test_ltx2_cfg_parallel_guidance.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx2_cfg_parallel_guidance.py#L27-L51) | .py | defines: TestLTX2CFGParallelGuidance |
| [python/sglang/multimodal_gen/test/unit/test_ltx2_linear_quant_prefixes.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx2_linear_quant_prefixes.py#L31-L55) | .py | doc: LTX-2 DiT linears receive their checkpoint-relative module path. defines: _linear_methods, test_quantization_ignored_layers_match_ltx2_module_paths, test_without_ignored_layers_every_l… |
| [python/sglang/multimodal_gen/test/unit/test_ltx2_modulate_mount.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx2_modulate_mount.py#L8-L32) | .py | defines: TestLtx2ModulateMount |
| [python/sglang/multimodal_gen/test/unit/test_ltx2_per_channel_rms_norm.py :L16-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx2_per_channel_rms_norm.py#L16-L32) | .py | doc: PerChannelRMSNorm must honour the channel_dim it accepts. defines: _reference, test_default_uses_the_configured_dimension, test_forward_override_is_honoured, test_zero_override_is_hono… |
| [python/sglang/multimodal_gen/test/unit/test_ltx2_premerged_stage2.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx2_premerged_stage2.py#L9-L33) | .py | defines: _controller, TestLTX2PremergedStage2 |
| [python/sglang/multimodal_gen/test/unit/test_ltx2_prompt_attention.py :L26-L50](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx2_prompt_attention.py#L26-L50) | .py | defines: _patch_attention_layers, _tiny_model, _forward_kwargs, _cached, TestLTX2PromptMask, TestLTX2PromptKVCache, TestLTX2StagePromptKV |
| [python/sglang/multimodal_gen/test/unit/test_ltx2_prompt_mask_registers.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx2_prompt_mask_registers.py#L14-L38) | .py | defines: _Connectors, _run, TestLTX2RegisteredPromptMask |
| [python/sglang/multimodal_gen/test/unit/test_ltx2_rmsnorm_modulate_fallback.py :L29-L53](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx2_rmsnorm_modulate_fallback.py#L29-L53) | .py | doc: A mounted fast path falls back on inputs it cannot serve. defines: TestFusedRmsNormModulationGuard |
| [python/sglang/multimodal_gen/test/unit/test_ltx2_sp_padding_mask.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx2_sp_padding_mask.py#L15-L39) | .py | defines: TestLTX2SPPaddingMask |
| [python/sglang/multimodal_gen/test/unit/test_ltx2_stg_prefix_share.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx2_stg_prefix_share.py#L24-L48) | .py | defines: TestLTX2STGPrefixShare, TestLTX2STGQuantizedGate |
| [python/sglang/multimodal_gen/test/unit/test_ltx2_vae_channels_last.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx2_vae_channels_last.py#L12-L36) | .py | defines: TestLTX2CausalConvChannelsLast, TestLTX2VAEReflectionPad |
| [python/sglang/multimodal_gen/test/unit/test_ltx_vae_on_frames.py :L42-L66](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx_vae_on_frames.py#L42-L66) | .py | doc: LTX's frame callback must preserve the existing decode and final crop. defines: tiny_vae, legacy_temporal_decode, test_frames_are_final_and_match_legacy_decode, test_temporal_tiled_enc… |
| [python/sglang/multimodal_gen/test/unit/test_ltx_vae_parallel_decode.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ltx_vae_parallel_decode.py#L28-L52) | .py | doc: Two decode ranks must reproduce the single-rank LTX-2 VAE decode. defines: _DecodeGroup, _tiny_vae, _check_decodes, _decode_on_two_ranks, test_two_decode_ranks_match_one_rank |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
