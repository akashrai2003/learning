# Diffusion runtime: pipelines core

**Scope:** python/sglang/multimodal_gen/runtime/pipelines_core · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/pipelines_core/__init__.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines_core/__init__.py#L23-L47) | .py | doc: Diffusion pipelines for sglang.multimodal_gen. defines: PipelineWithLoRA, build_pipeline |
| [python/sglang/multimodal_gen/runtime/pipelines_core/comfyui_mode.py :L54-L78](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines_core/comfyui_mode.py#L54-L78) | .py | doc: Worker-side support for ``comfyui_mode``. defines: is_comfyui_mode, initialize_comfyui_pipeline, create_comfyui_pipeline_stages, session_id_from_req, _session_family, _evict_other_runs… |
| [python/sglang/multimodal_gen/runtime/pipelines_core/component_loading.py :L14-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines_core/component_loading.py#L14-L33) | .py | doc: Shared helpers for lazily loading pipeline components onto stages. defines: load_transformer_if_needed, register_loaded_transformer |
| [python/sglang/multimodal_gen/runtime/pipelines_core/composed_pipeline_base.py :L85-L109](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines_core/composed_pipeline_base.py#L85-L109) | .py | doc: Base class for composed pipelines. defines: ComposedPipelineBase |
| [python/sglang/multimodal_gen/runtime/pipelines_core/diffusion_scheduler_utils.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines_core/diffusion_scheduler_utils.py#L15-L39) | .py | defines: calculate_linear_shift, retrieve_timesteps, clone_scheduler_runtime, get_or_create_request_scheduler, pred_noise_to_pred_video |
| [python/sglang/multimodal_gen/runtime/pipelines_core/request_utils.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines_core/request_utils.py#L11-L35) | .py | doc: Shared helpers for expanding one request into per-output requests. defines: normalize_output_seeds, output_request_id, split_output_request_id, _with_output_index_suffix, _trace_ctx_fo… |
| [python/sglang/multimodal_gen/runtime/pipelines_core/schedule_batch.py :L46-L70](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines_core/schedule_batch.py#L46-L70) | .py | doc: Data structures for functional pipeline processing. defines: _align_to, BatchMetricsWindow, Req, OutputBatch |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
