# Diffusion runtime: pipelines core/executors

**Scope:** python/sglang/multimodal_gen/runtime/pipelines_core/executors · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/pipelines_core/executors/parallel_executor.py :L33-L57](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines_core/executors/parallel_executor.py#L33-L57) | .py | defines: _move_value_to_local_device, _relocate_batch_to_local_device, ParallelExecutor |
| [python/sglang/multimodal_gen/runtime/pipelines_core/executors/pipeline_executor.py :L55-L79](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines_core/executors/pipeline_executor.py#L55-L79) | .py | doc: Base class for all pipeline executors. defines: _forward_error_ends_the_replica, PipelineExecutor |
| [python/sglang/multimodal_gen/runtime/pipelines_core/executors/sync_executor.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines_core/executors/sync_executor.py#L19-L43) | .py | doc: Synchronous pipeline executor implementation. defines: SyncExecutor |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
