# Diffusion runtime: models

**Scope:** python/sglang/multimodal_gen/runtime/models · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/models/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/__init__.py#L1-L1) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/runtime/models/parameter.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/parameter.py#L21-L45) | .py | defines: BasevLLMParameter, _ColumnvLLMParameter, RowvLLMParameter, ModelWeightParameter, GroupQuantScaleParameter, ChannelQuantScaleParameter, PerTensorScaleParameter, PackedColumnParamete… |
| [python/sglang/multimodal_gen/runtime/models/registry.py :L43-L67](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/registry.py#L43-L67) | .py | defines: _parse_aliases_from_ast, _discover_and_register_models, _BaseRegisteredModel, _RegisteredModel, _LazyRegisteredModel, _try_load_model_cls, _ModelRegistry |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
