# Diffusion runtime: entrypoints/openai

**Scope:** python/sglang/multimodal_gen/runtime/entrypoints/openai · **Tracked files:** 23 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 23 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/common_api.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/common_api.py#L27-L51) | .py | defines: ModelCard, DiffusionModelCard, get_served_pipeline_class, _build_model_card, _handle_lora_request, set_lora, merge_lora_weights, unmerge_lora_weights … |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/image_api.py :L67-L91](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/image_api.py#L67-L91) | .py | defines: _runtime_sampling_quality, _resolve_image_output_format, _b64_encode_images, _json_response, _fallback_image_urls, _raise_if_url_response_undeliverable, _raise_if_image_variant_not… |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/media_privacy.py :L25-L49](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/media_privacy.py#L25-L49) | .py | doc: Bind media jobs to a tenant asserted by an authenticated gateway. defines: validate_gateway_payload, read_gateway_key, MediaGatewayMiddleware |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/mesh_api.py :L49-L73](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/mesh_api.py#L49-L73) | .py | defines: _normalize_format, _build_sampling_params_from_request, _queued_job, _dispatch_job_async, _mesh_resources, create_mesh, list_meshes, retrieve_mesh … |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/prompt_enhancement.py :L25-L49](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/prompt_enhancement.py#L25-L49) | .py | defines: _check_generation_kwargs, PromptEnhancerTaskConfig, PromptEnhancerConfig, PromptEnhancer, _apply_protocol, _floor_multiple, _flux3_reference_size, _flux3_reference_url … |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/protocol.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/protocol.py#L11-L35) | .py | defines: ImageResponseData, ImagePromptTokensDetails, ImageUsage, ImageResponse, ImageGenerationsRequest, VideoResponse, VideoGenerationsRequest, VideoListResponse … |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/__init__.py#L1-L1) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/adapters/cosmos_dreams_realtime_adapter.py :L65-L89](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/adapters/cosmos_dreams_realtime_adapter.py#L65-L89) | .py | doc: Realtime (tick) adapter for Cosmos-Dreams action checkpoints. defines: realtime_manifest, idle_action_row, session_idle_row, validate_action_row, validate_action_script, CosmosDreamsAc… |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/adapters/lingbot_world_realtime_adapter.py :L43-L67](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/adapters/lingbot_world_realtime_adapter.py#L43-L67) | .py | defines: LingBotWorldRealtimeState, LingBotWorldRealtimeAdapter |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/adapters/nomas_realtime_adapter.py :L57-L81](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/adapters/nomas_realtime_adapter.py#L57-L81) | .py | doc: Nomas realtime adapter: one event segment per WebSocket chunk. defines: NomasSegmentEvent, parse_segment_payload, NomasRealtimeState, NomasRealtimeAdapter |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/adapters/sana_wm_realtime_adapter.py :L47-L71](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/adapters/sana_wm_realtime_adapter.py#L47-L71) | .py | defines: _normalize_sana_wm_state_actions, SanaWMRealtimeAdapterState, SanaWMRealtimeAdapter |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/generate_session.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/generate_session.py#L24-L48) | .py | defines: RealtimeChunkContext, GenerateSession |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/realtime_adapter.py :L43-L67](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/realtime_adapter.py#L43-L67) | .py | defines: RealtimeChunkInputs, save_realtime_first_frame, build_realtime_sampling_params, BaseRealtimeModelAdapter |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/realtime_output_adapter.py :L34-L58](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/realtime_output_adapter.py#L34-L58) | .py | defines: RealtimeFrameBatchHeader, RealtimeFrameBatchMessage, RealtimeFrameSendStats, empty_frame_send_stats, _raw_rgb_frame_metadata, _frame_shape_from_metadata, _TransportPayload, _split_… |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/realtime_video_api.py :L48-L72](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/realtime_video_api.py#L48-L72) | .py | defines: _transport_ms, _wait_for_active_session_slot, _log_realtime_chunk_timing, _send_realtime_chunk_stats, _generate_loop, _send_output_and_log, _result_num_frames, _output_pacing_fps … |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/registry.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/registry.py#L18-L42) | .py | defines: register_realtime_model_adapter, _register_builtin_realtime_model_adapters, get_realtime_model_adapter, has_realtime_model_adapter |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/timer.py :L6-L16](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/realtime/timer.py#L6-L16) | .py | defines: RealtimeStageTimer |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/storage.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/storage.py#L14-L38) | .py | defines: CloudStorage |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/stores.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/stores.py#L9-L33) | .py | defines: AsyncDictStore, VideoJobStore |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/utils.py :L57-L81](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/utils.py#L57-L81) | .py | defines: _bad_request, _parse_size_or_raise, _validate_positive_int, flatten_extra_params, _parse_request_extra_container, request_extra_value, request_field_value, get_declared_request_ext… |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/video_api.py :L86-L110](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/video_api.py#L86-L110) | .py | defines: _discard_video_job_task, _start_video_job, shutdown_video_jobs, _multipart_extra_form_keys, _filter_multipart_declared_fields, _merge_multipart_extra_form_fields, _multipart_video_… |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/video_cancel.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/video_cancel.py#L9-L33) | .py | doc: Publishes the ids of deleted video jobs to the replica drivers, see managers/request_cancel.py. defines: CancelDeliveryError, CancelPublisher, start_cancel_publisher, stop_cancel_publi… |
| [python/sglang/multimodal_gen/runtime/entrypoints/openai/video_progress.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/openai/video_progress.py#L18-L42) | .py | doc: Receives per-step progress from the schedulers and updates VIDEO_STORE. defines: VideoProgressTracker, apply_progress, run_progress_listener |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
