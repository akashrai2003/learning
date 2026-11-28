# Diffusion runtime: post training

**Scope:** python/sglang/multimodal_gen/runtime/post_training · **Tracked files:** 10 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/post_training/__init__.py](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/post_training/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/runtime/post_training/flow_rollout_controller.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/post_training/flow_rollout_controller.py#L18-L42) | .py | doc: Per-stream flow-matching rollout controller: the rollout transition and its log-probs. defines: FlowRolloutController |
| [python/sglang/multimodal_gen/runtime/post_training/gpu_worker_post_training_mixin.py :L32-L56](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/post_training/gpu_worker_post_training_mixin.py#L32-L56) | .py | defines: _normalize_gpu_uuid, GPUWorkerPostTrainingMixin |
| [python/sglang/multimodal_gen/runtime/post_training/rl_dataclasses.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/post_training/rl_dataclasses.py#L11-L35) | .py | doc: RL-specific dataclasses used by post-training and rollout paths. defines: RolloutDebugTensors, RolloutDenoisingEnv, RolloutDitTrajectory, RolloutTrajectoryData, _cat_per_output, _slice… |
| [python/sglang/multimodal_gen/runtime/post_training/rollout_hooks.py :L38-L62](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/post_training/rollout_hooks.py#L38-L62) | .py | doc: Rollout hooks for denoise loops. defines: _kwargs_to_cpu, rollout_step_kwargs, _build_scheduler_rollout_controller, prepare_rollout_if_enabled, init_rollout_env_if_enabled, finalize_ro… |
| [python/sglang/multimodal_gen/runtime/post_training/rollout_scheduler.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/post_training/rollout_scheduler.py#L17-L41) | .py | defines: rollout_scheduler_for, get_or_create_rollout_request_scheduler, prepare_rollout_request_scheduler |
| [python/sglang/multimodal_gen/runtime/post_training/scheduler_post_training_mixin.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/post_training/scheduler_post_training_mixin.py#L8-L32) | .py | defines: SchedulerPostTrainingMixin |
| [python/sglang/multimodal_gen/runtime/post_training/sp_utils.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/post_training/sp_utils.py#L17-L41) | .py | doc: Sequence Parallel helpers for post-training rollout code. defines: should_do_sp_collective, gather_stacked_latents_for_sp, all_gather_if_sp_sharded, maybe_trim_sp_rope_seq_for_batch |
| [python/sglang/multimodal_gen/runtime/post_training/tensor_update_checker.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/post_training/tensor_update_checker.py#L18-L42) | .py | doc: Verification helpers for diffusion update_weights_from_tensor workflows. defines: _materialize_local_tensor, compute_tensor_sha256, build_named_tensor_sha256, TensorUpdateChecker |
| [python/sglang/multimodal_gen/runtime/post_training/weights_updater.py :L85-L109](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/post_training/weights_updater.py#L85-L109) | .py | doc: In-place weight updates for diffusion pipeline modules. defines: _get_lora_layer_dict, _group_lora_ab_tensors, get_updatable_modules, _get_weights_iter, _validate_weight_files, _load_w… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
