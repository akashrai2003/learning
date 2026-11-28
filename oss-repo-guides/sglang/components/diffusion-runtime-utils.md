# Diffusion runtime: utils

**Scope:** python/sglang/multimodal_gen/runtime/utils · **Tracked files:** 24 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 24 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/utils/argparse.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/argparse.py#L18-L42) | .py | defines: StoreBoolean, FlexibleArgumentParser |
| [python/sglang/multimodal_gen/runtime/utils/camera_geometry.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/camera_geometry.py#L10-L34) | .py | doc: Camera pose and Plucker ray utilities. defines: se3_inverse, compute_relative_poses, create_meshgrid, get_plucker_embeddings, camera_poses_to_plucker |
| [python/sglang/multimodal_gen/runtime/utils/common.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/common.py#L17-L41) | .py | defines: add_prefix, upload_without_sync, normalize_gpu_ids, parse_size, parse_tcp_host_port, format_tcp_endpoint, is_port_available, get_zmq_socket … |
| [python/sglang/multimodal_gen/runtime/utils/condition_expansion.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/condition_expansion.py#L9-L33) | .py | defines: PromptToSampleBatchExpander |
| [python/sglang/multimodal_gen/runtime/utils/device_errors.py :L7-L31](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/device_errors.py#L7-L31) | .py | doc: Device failures that make a diffusion worker or client unsafe to reuse. defines: DiffusionRuntimeError, is_out_of_memory_error, is_unrecoverable_device_error |
| [python/sglang/multimodal_gen/runtime/utils/external_model_package.py :L13-L20](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/external_model_package.py#L13-L20) | .py | defines: load_external_model_package |
| [python/sglang/multimodal_gen/runtime/utils/hf_diffusers_utils.py :L78-L102](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/hf_diffusers_utils.py#L78-L102) | .py | doc: Utilities for Huggingface Transformers. defines: _model_hub_name, _is_revisionless_snapshot_root, _snapshot_has_files, _is_modelscope_not_found_error, _is_diffusers_component_entry, _i… |
| [python/sglang/multimodal_gen/runtime/utils/image_io.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/image_io.py#L9-L33) | .py | defines: temporary_media_directory, ensure_path_within_root, save_image_bytes_to_path, save_base64_image_to_path |
| [python/sglang/multimodal_gen/runtime/utils/logging_utils.py :L34-L58](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/logging_utils.py#L34-L58) | .py | doc: Logging configuration for sglang.multimodal_gen. defines: ColoredFormatter, SortedHelpFormatter, _log_once_guard, _print_info_once, _print_warning_once, get_is_main_process, get_is_loc… |
| [python/sglang/multimodal_gen/runtime/utils/mesh3d_utils.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/mesh3d_utils.py#L24-L48) | .py | doc: Adapted from Hunyuan3D-2: https://github.com/Tencent/Hunyuan3D-2 defines: transform_pos, get_mv_matrix, get_orthographic_projection_matrix, get_perspective_projection_matrix, export_to… |
| [python/sglang/multimodal_gen/runtime/utils/model_overlay.py :L103-L127](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/model_overlay.py#L103-L127) | .py | defines: _compute_overlay_fingerprint, get_diffusion_cache_root, _load_model_overlay_registry, _normalize_model_overlay_registry, resolve_model_overlay, resolve_model_overlay_target, is_mod… |
| [python/sglang/multimodal_gen/runtime/utils/numerics_policy.py :L34-L58](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/numerics_policy.py#L34-L58) | .py | doc: Explicit control of the two approximate numerics PyTorch enables by default. defines: apply_numerics_policy |
| [python/sglang/multimodal_gen/runtime/utils/nvtx_pytorch_hooks.py :L50-L74](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/nvtx_pytorch_hooks.py#L50-L74) | .py | doc: PyTorch hooks for layerwise NVTX profiling in SGLang Diffusion. defines: maybe_nvtx_range, DiffusionNvtxHooks, _collect_input_shapes, _append_tensor_shapes |
| [python/sglang/multimodal_gen/runtime/utils/perf_logger.py :L38-L62](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/perf_logger.py#L38-L62) | .py | defines: MemorySnapshot, RequestMetrics, get_diffusion_perf_log_dir, get_git_commit_hash, _HostAnonSampler, capture_memory_snapshot, RequestPerfRecord, StageProfiler … |
| [python/sglang/multimodal_gen/runtime/utils/precision.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/precision.py#L14-L38) | .py | defines: precision_to_dtype, resolve_precision, resolve_decode_precision, resolve_component_precision_override, resolve_component_precision, autocast_enabled, autocast_enabled_for_device, a… |
| [python/sglang/multimodal_gen/runtime/utils/precision_types.py :L1-L14](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/precision_types.py#L1-L14) | .py | doc: Canonical string→dtype map for diffusion precision configs. |
| [python/sglang/multimodal_gen/runtime/utils/process.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/process.py#L16-L40) | .py | defines: local_media_subprocess_env, kill_itself_when_parent_died, use_thread_lock_for_tqdm, defer_full_gc_for_imports, _restore_gc_thresholds_in_forked_child, kill_process_tree |
| [python/sglang/multimodal_gen/runtime/utils/profiler.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/profiler.py#L27-L51) | .py | defines: maybe_record_function, _resolve_profiler_log_dir, SGLDiffusionProfiler |
| [python/sglang/multimodal_gen/runtime/utils/quantization_utils.py :L58-L82](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/quantization_utils.py#L58-L82) | .py | defines: process_model_weights_after_loading, _merge_comfy_quant_marker, _checkpoint_prefix, inspect_comfy_quant_markers, resolve_comfy_checkpoint_quantization, normalize_flat_modelopt_quan… |
| [python/sglang/multimodal_gen/runtime/utils/request_logger.py :L46-L70](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/request_logger.py#L46-L70) | .py | defines: DiffusionRequestLogger |
| [python/sglang/multimodal_gen/runtime/utils/torch_compile.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/torch_compile.py#L16-L40) | .py | defines: maybe_enable_inductor_compute_comm_overlap, apply_inductor_config, build_torch_compile_kwargs, resolve_torch_compile_mode, resolve_torch_compile_kwargs, compile_matching_submodules… |
| [python/sglang/multimodal_gen/runtime/utils/trace_wrapper.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/trace_wrapper.py#L18-L42) | .py | doc: Context-manager wrappers around sglang.srt.observability.trace for diffusion tracing. defines: DiffStageConfig, DiffStage, init_diffusion_tracing, trace_req, trace_slice |
| [python/sglang/multimodal_gen/runtime/utils/vision.py :L46-L70](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/vision.py#L46-L70) | .py | defines: pil_to_numpy, numpy_to_pt, normalize, preprocess_image, call_with_sanitized_media_errors, load_image, download_video_to_stream, open_video_source … |
| [python/sglang/multimodal_gen/runtime/utils/weight_attrs.py :L12-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/utils/weight_attrs.py#L12-L33) | .py | defines: set_weight_attrs, make_synced_weight_loader |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
