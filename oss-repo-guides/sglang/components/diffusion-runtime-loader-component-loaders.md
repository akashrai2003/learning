# Diffusion runtime: loader/component loaders

**Scope:** python/sglang/multimodal_gen/runtime/loader/component_loaders · **Tracked files:** 18 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 18 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/adapter_loader.py :L15-L22](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/adapter_loader.py#L15-L22) | .py | defines: AdapterLoader |
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/audio_encoder_loader.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/audio_encoder_loader.py#L12-L36) | .py | defines: AudioEncoderLoader |
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/bridge_loader.py :L9-L11](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/bridge_loader.py#L9-L11) | .py | defines: BridgeLoader |
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/component_loader.py :L85-L109](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/component_loader.py#L85-L109) | .py | defines: ComponentCheckpointUnsupportedError, NativeComponentLoaderRequired, uses_native_transformers_quantization, _load_auto_tokenizer_with_roberta_processing_compat, ComponentLoader, Wei… |
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/diffusion_decoder_loader.py :L11-L16](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/diffusion_decoder_loader.py#L11-L16) | .py | defines: DiffusionDecoderLoader |
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/image_encoder_loader.py :L7-L23](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/image_encoder_loader.py#L7-L23) | .py | defines: ImageEncoderLoader |
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/latent_upscaler_loader.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/latent_upscaler_loader.py#L21-L45) | .py | doc: Loader of the ``latent_upscaler`` component of an official Kandinsky 6 SR repo. defines: LatentUpscalerLoader |
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/magi2_loader.py :L100-L124](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/magi2_loader.py#L100-L124) | .py | defines: Magi2ExpertShard, _read_weight_map, _target_name, _expert_target, _read_rows, _fuse_w13, _transpose_w2, _rms_norm_param_names … |
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/ming_image.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/ming_image.py#L20-L44) | .py | defines: MingImageEncoderLoader, MingImageTokenizerLoader |
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/pe_loader.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/pe_loader.py#L27-L51) | .py | defines: _read_model_max_length, PEModelWrapper, SGLangPEModelWrapper, PELoader |
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/scheduler_loader.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/scheduler_loader.py#L16-L40) | .py | defines: _supported_init_kwargs, SchedulerLoader |
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/sound_tokenizer_loader.py :L8-L15](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/sound_tokenizer_loader.py#L8-L15) | .py | defines: SoundTokenizerLoader |
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/text_encoder_loader.py :L129-L153](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/text_encoder_loader.py#L129-L153) | .py | defines: _delegate_quantized_checkpoint_to_transformers, _get_srt_encoder_quant_config, _get_encoder_quant_config, _configure_encoder_quantization, _resolve_and_configure_encoder_quantizati… |
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/transformer_loader.py :L54-L78](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/transformer_loader.py#L54-L78) | .py | defines: _resolve_checkpoint_load_device, _minimax_h3_adaln_cache_key_filter, _default_quantized_attention_backend, _warn_if_expected_param_dtype_missing, _server_args_for_transformer_compo… |
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/upsampler_loader.py :L42-L66](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/upsampler_loader.py#L42-L66) | .py | defines: _parse_hf_url, _download_hf_file, _find_safetensors_file, _normalize_config, _infer_config_from_state_dict, _load_explicit_config, UpsamplerLoader |
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/vae_loader.py :L74-L98](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/vae_loader.py#L74-L98) | .py | defines: _require_native_loader_for_quantized_vae, _backfill_ltx2_audio_vae_latent_stats, _convert_conv3d_weights_to_channels_last_3d, _should_use_channels_last_3d, _channels_last_3d_overri… |
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/vl_encoder_loader.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/vl_encoder_loader.py#L15-L39) | .py | defines: VisionLanguageEncoderLoader |
| [python/sglang/multimodal_gen/runtime/loader/component_loaders/vocoder_loader.py :L9-L13](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/component_loaders/vocoder_loader.py#L9-L13) | .py | defines: VocoderLoader |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
