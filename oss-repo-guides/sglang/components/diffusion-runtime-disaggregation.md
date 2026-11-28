# Diffusion runtime: disaggregation

**Scope:** python/sglang/multimodal_gen/runtime/disaggregation · **Tracked files:** 8 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/disaggregation/__init__.py :L1-L2](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/disaggregation/__init__.py#L1-L2) | .py | doc: Disaggregation support for diffusion pipelines. |
| [python/sglang/multimodal_gen/runtime/disaggregation/dispatch_policy.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/disaggregation/dispatch_policy.py#L8-L32) | .py | doc: Dispatch policies for multi-instance disaggregated diffusion pipelines. defines: DispatchPolicy, RoundRobin, MaxFreeSlotsFirst, PoolDispatcher, create_dispatch_policy |
| [python/sglang/multimodal_gen/runtime/disaggregation/extra_tensors.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/disaggregation/extra_tensors.py#L15-L39) | .py | doc: Transfer request extras with nested tensors through the normal tensor codec. defines: extract_extra_tensors, restore_extra_tensors |
| [python/sglang/multimodal_gen/runtime/disaggregation/metrics.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/disaggregation/metrics.py#L10-L34) | .py | doc: Observability metrics for disaggregated diffusion pipelines. defines: RoleStats, DisaggMetrics |
| [python/sglang/multimodal_gen/runtime/disaggregation/orchestrator.py :L71-L95](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/disaggregation/orchestrator.py#L71-L95) | .py | doc: Central request router for disaggregated diffusion pipelines. defines: _deserialize_request_metrics, _GlmDistributedRequest, _GlmDistributedModeState, _EncoderTTAEntry, _TransferReques… |
| [python/sglang/multimodal_gen/runtime/disaggregation/request_state.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/disaggregation/request_state.py#L15-L39) | .py | doc: Request state machine for disaggregated diffusion pipelines. defines: RequestState, RequestRecord, RequestTracker |
| [python/sglang/multimodal_gen/runtime/disaggregation/roles.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/disaggregation/roles.py#L10-L34) | .py | doc: Role definitions for diffusion pipeline disaggregation. defines: _matches_component_type, RoleType, get_module_role, filter_modules_for_role |
| [python/sglang/multimodal_gen/runtime/disaggregation/scheduler_mixin.py :L82-L106](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/disaggregation/scheduler_mixin.py#L82-L106) | .py | doc: Mixin that adds disaggregated diffusion scheduling to the Scheduler. defines: _advertised_pool_work_endpoint, _expand_glm_distributed_outputs, _is_tensor_like, _to_json_serializable, _… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
