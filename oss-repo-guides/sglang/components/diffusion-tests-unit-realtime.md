# Diffusion tests: unit/realtime

**Scope:** python/sglang/multimodal_gen/test/unit/realtime · **Tracked files:** 9 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/realtime/test_causal_cross_attention.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/realtime/test_causal_cross_attention.py#L28-L52) | .py | defines: test_causal_cross_attention_cache |
| [python/sglang/multimodal_gen/test/unit/realtime/test_causal_denoising.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/realtime/test_causal_denoising.py#L17-L41) | .py | defines: _Progress, test_causal_transformer_prepares_dit_before_forward, test_causal_dmd_chunk_loop_uses_model_input_builder, test_causal_dmd_forward_context_uses_prepare_hooks, test_causal… |
| [python/sglang/multimodal_gen/test/unit/realtime/test_lingbot_causal_denoising.py :L43-L67](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/realtime/test_lingbot_causal_denoising.py#L43-L67) | .py | defines: _make_interactive_stage, _CountingCamConditioner, test_lingbot_quality_high_uses_bf16_vae_decode_only, test_lingbot_denoising_stage_does_not_own_realtime_cache_refs, test_lingbot_r… |
| [python/sglang/multimodal_gen/test/unit/realtime/test_output_materialization.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/realtime/test_output_materialization.py#L24-L48) | .py | defines: test_materialize_output_sample_converts_tensor_to_uint8_frames, test_save_outputs_can_materialize_without_saving, test_file_path_transport_clears_in_memory_outputs, test_raw_rgb_fr… |
| [python/sglang/multimodal_gen/test/unit/realtime/test_realtime_consistency_harness.py :L44-L68](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/realtime/test_realtime_consistency_harness.py#L44-L68) | .py | defines: test_realtime_ws_url_uses_existing_openai_base_url, test_realtime_init_payload_uses_sampling_params_and_extras, test_realtime_init_payload_can_request_preview_transport, test_realt… |
| [python/sglang/multimodal_gen/test/unit/realtime/test_realtime_control_signals.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/realtime/test_realtime_control_signals.py#L14-L38) | .py | defines: test_control_signal_queue_samples_chunk_and_repeats_last_item, test_control_signal_queue_accepts_multiple_same_kind_control_signals, test_control_signal_queue_samples_control_signa… |
| [python/sglang/multimodal_gen/test/unit/realtime/test_realtime_output_transport.py :L26-L50](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/realtime/test_realtime_output_transport.py#L26-L50) | .py | defines: _WebSocket, _unpack_frame_batch_messages, test_raw_rgb_frame_batches_preserve_frame_bytes_and_metadata, test_raw_rgb_frame_batches_use_tensor_fast_path_without_postprocess, test_ou… |
| [python/sglang/multimodal_gen/test/unit/realtime/test_realtime_runtime.py :L66-L90](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/realtime/test_realtime_runtime.py#L66-L90) | .py | defines: _Req, _State, _TestRealtimeDiffusionStage, test_realtime_diffusion_stage_declares_long_lived_components, test_realtime_diffusion_stage_requires_session, test_realtime_causal_decode… |
| [python/sglang/multimodal_gen/test/unit/realtime/test_realtime_vae.py :L13-L37](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/realtime/test_realtime_vae.py#L13-L37) | .py | defines: test_realtime_vae_decode_state_clears_model_cache_on_dispose, test_causal_vae_decoding_stage_keeps_wan_decoder_cache, test_causal_vae_decoding_stage_prefers_native_causal_decode |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
