# Diffusion package: configs

**Scope:** python/sglang/multimodal_gen/configs · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Diffusion configs are consumed by registries/loaders to build model components and pipeline stages; follow config defaults to the actual selected runtime.

## How the files collaborate

Configs are consumed by model/pipeline registries and loaders. Follow a schema/default into its model registration, component constructor and runtime stage; distinguish declarative model metadata from runtime implementation and verify compatibility with config tests.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/configs/__init__.py :L1-L3](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/__init__.py#L1-L3) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/configs/attention_roles.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/attention_roles.py#L15-L39) | .py | doc: Attention roles. defines: AttentionRole, make_component_role_key, split_component_role_key |
| [python/sglang/multimodal_gen/configs/sensenova_u1.py :L32-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sensenova_u1.py#L32-L55) | .py | doc: Shared constants for the native SenseNova-U1 integration. defines: is_sensenova_u1_model, is_sensenova_u1_adapter_only_model |
| [python/sglang/multimodal_gen/configs/task_type.py :L7-L31](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/task_type.py#L7-L31) | .py | doc: Shared task and output types for pipeline capabilities and requests. defines: DataType, ModelTaskType, get_request_task_type |
| [python/sglang/multimodal_gen/configs/utils.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/utils.py#L10-L34) | .py | defines: optional_positive_finite_float, expand_path_fields, update_config_from_args |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
