# Diffusion runtime: managers

**Scope:** python/sglang/multimodal_gen/runtime/managers · **Tracked files:** 12 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 12 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/managers/cpu_worker.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/cpu_worker.py#L21-L45) | .py | defines: CPUWorker |
| [python/sglang/multimodal_gen/runtime/managers/dynamic_batch_admission.py :L46-L70](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/dynamic_batch_admission.py#L46-L70) | .py | doc: Admission control for native diffusion batching. defines: AdmissionLimit, BatchingRule, BatchAdmissionController, load_batching_config, _config_entries, _validate_rule_keys, _optional_… |
| [python/sglang/multimodal_gen/runtime/managers/forward_context.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/forward_context.py#L23-L47) | .py | defines: ForwardContext, get_forward_context, get_forward_context_or_none, request_allows, request_allows_lossless, set_forward_context |
| [python/sglang/multimodal_gen/runtime/managers/gpu_worker.py :L139-L163](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/gpu_worker.py#L139-L163) | .py | defines: _device_has_allocator_cache, _device_module, _device_initialized, _ExpandedOutputParts, _worker_cpu_intra_op_threads, _bind_worker_to_gpu_numa_node, _shape_label, fit_auto_residenc… |
| [python/sglang/multimodal_gen/runtime/managers/pi05_segment_scheduler.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/pi05_segment_scheduler.py#L17-L41) | .py | doc: Opt-in completion-boundary scheduling for the native pi0.5 pipeline. defines: _flow, _remaining, Pi05SegmentSchedulerMixin |
| [python/sglang/multimodal_gen/runtime/managers/progress_reporter.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/progress_reporter.py#L16-L40) | .py | doc: Sends per-step request progress from each DP replica to the HTTP server. defines: ProgressReporter, ReportingTqdm, init_progress_reporter, get_progress_reporter |
| [python/sglang/multimodal_gen/runtime/managers/request_cancel.py :L38-L62](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/request_cancel.py#L38-L62) | .py | doc: Stops cancelled requests at request, stage, and sampling-step boundaries. defines: CancelListener, is_request_cancel_enabled, poll_cancellations, init_request_cancel, _is_checked, rais… |
| [python/sglang/multimodal_gen/runtime/managers/request_cancel_error.py :L9-L12](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/request_cancel_error.py#L9-L12) | .py | doc: The error of a cancelled request. defines: RequestCancelledError |
| [python/sglang/multimodal_gen/runtime/managers/request_gc.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/request_gc.py#L12-L36) | .py | doc: Move automatic cyclic GC out of worker execution, without freezing objects. defines: RequestGarbageCollector |
| [python/sglang/multimodal_gen/runtime/managers/request_watchdog.py :L56-L80](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/request_watchdog.py#L56-L80) | .py | doc: Request watchdog: report a request that executes past its time limit. defines: parse_request_time_limits, request_time_limit, request_watchdog_endpoint, install_stack_dump_handler, Exe… |
| [python/sglang/multimodal_gen/runtime/managers/scheduler.py :L115-L139](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/scheduler.py#L115-L139) | .py | defines: _DeferredOutput, _SequentiallyReturnedOutputs, Scheduler |
| [python/sglang/multimodal_gen/runtime/managers/worker_bootstrap.py :L52-L76](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/managers/worker_bootstrap.py#L52-L76) | .py | doc: Import-safe specifications and entry points for diffusion child processes. defines: _warn_if_runtime_imported_early, _restore_config_tensor, _ConfigPickler, ServerArgsPayload, Schedule… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
