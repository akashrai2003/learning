# Diffusion runtime: weights

**Scope:** python/sglang/multimodal_gen/runtime/weights · **Tracked files:** 2 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/weights/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/weights/__init__.py#L1-L1) | .py | doc: Weight source contracts shared by runtime loaders. |
| [python/sglang/multimodal_gen/runtime/weights/source.py :L33-L57](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/weights/source.py#L33-L57) | .py | doc: Resolve weight sources for runtime loaders. defines: WeightSource, WeightInventory, ResolvedWeight, ResolvedWeightSet, NoSafetensorsWeightsError, filter_duplicate_precision_variant_saf… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
