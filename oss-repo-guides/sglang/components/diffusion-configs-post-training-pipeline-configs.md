# Diffusion configuration: post_training/pipeline_configs

**Scope:** python/sglang/multimodal_gen/configs/post_training/pipeline_configs · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Diffusion configs are consumed by registries/loaders to build model components and pipeline stages; follow config defaults to the actual selected runtime.

## How the files collaborate

Configs are consumed by model/pipeline registries and loaders. Follow a schema/default into its model registration, component constructor and runtime stage; distinguish declarative model metadata from runtime implementation and verify compatibility with config tests.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/configs/post_training/pipeline_configs/__init__.py :L1-L14](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/post_training/pipeline_configs/__init__.py#L1-L14) | .py | doc: Rollout / RL hooks mixed into multimodal pipeline configs. |
| [python/sglang/multimodal_gen/configs/post_training/pipeline_configs/qwen_image_rollout_pipeline_mixin.py :L14-L26](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/post_training/pipeline_configs/qwen_image_rollout_pipeline_mixin.py#L14-L26) | .py | doc: Rollout / RL hooks for Qwen-Image pipeline configs. defines: QwenImageRolloutPipelineMixin |
| [python/sglang/multimodal_gen/configs/post_training/pipeline_configs/zimage_rollout_pipeline_mixin.py :L14-L26](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/post_training/pipeline_configs/zimage_rollout_pipeline_mixin.py#L14-L26) | .py | doc: Rollout / RL hooks for Z-Image pipeline configs. defines: ZImageRolloutPipelineMixin |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
