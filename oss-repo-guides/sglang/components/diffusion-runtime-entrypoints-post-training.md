# Diffusion runtime: entrypoints/post training

**Scope:** python/sglang/multimodal_gen/runtime/entrypoints/post_training · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/entrypoints/post_training/__init__.py](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/post_training/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/runtime/entrypoints/post_training/io_struct.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/post_training/io_struct.py#L12-L36) | .py | doc: Request/response data structures for post-training APIs. defines: UpdateWeightFromDiskReqInput, UpdateWeightFromTensorReqInput, UpdateWeightFromTensorCheckerReqInput, GetWeightsChecksu… |
| [python/sglang/multimodal_gen/runtime/entrypoints/post_training/rollout_api.py :L36-L60](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/post_training/rollout_api.py#L36-L60) | .py | doc: Rollout HTTP API (``POST /rollout/generate``). defines: _extract_single_sample_tensor, _slice_rollout_trajectory_for_sample, _serialize_rollout_trajectory, _build_response, _build_samp… |
| [python/sglang/multimodal_gen/runtime/entrypoints/post_training/utils.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/post_training/utils.py#L12-L36) | .py | doc: Tensor serialization for post-training / rollout HTTP responses. defines: tensor_to_bytes, bytes_to_tensor, _maybe_serialize, _maybe_deserialize |
| [python/sglang/multimodal_gen/runtime/entrypoints/post_training/weights_api.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/post_training/weights_api.py#L20-L44) | .py | doc: Weight update API for the diffusion engine. defines: _failed_scheduler_reply, update_weights_from_disk, update_weights_from_tensor, update_weights_from_tensor_checker, get_weights_chec… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
