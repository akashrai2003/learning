# Diffusion package: runtime

**Scope:** python/sglang/multimodal_gen/runtime · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/ipc_array.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/ipc_array.py#L28-L52) | .py | doc: Helpers for transferring large arrays between local scheduler processes. defines: NumpyArrayFileRef, TorchTensorFileRef, is_local_endpoint, array_ipc_request, spill_large_arrays_to_fil… |
| [python/sglang/multimodal_gen/runtime/launch_server.py :L52-L76](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/launch_server.py#L52-L76) | .py | defines: _find_available_port, _process_names, _join_processes_with_deadline, _terminate_alive_processes, _kill_alive_processes, _request_monolithic_scheduler_shutdown, shutdown_scheduler_p… |
| [python/sglang/multimodal_gen/runtime/scheduler_client.py :L75-L99](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/scheduler_client.py#L75-L99) | .py | defines: _configure_recv_timeout, _resolve_timeout_ms, run_zeromq_broker, _session_key, _select_replica, _is_fatal_reply, _merge_fanout_results, SchedulerClient … |
| [python/sglang/multimodal_gen/runtime/server_warmup.py :L43-L67](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/server_warmup.py#L43-L67) | .py | defines: _is_ci_log_env, get_first_generation_req, is_warmup_req, is_server_based_warmup, should_return_warmup_result, should_run_server_warmup, is_realtime_serving, should_run_synthetic_se… |
| [python/sglang/multimodal_gen/runtime/warmup_request_builder.py :L68-L92](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/warmup_request_builder.py#L68-L92) | .py | doc: Build synthetic generation warmup requests. defines: get_model_sampling_defaults, _apply_warmup_sampling_overrides, _resolve_default_warmup_resolution, _resolve_representative_warmup_r… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
