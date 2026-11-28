# Diffusion configuration: backend/vmoba

**Scope:** python/sglang/multimodal_gen/configs/backend/vmoba · **Tracked files:** 2 · **Revision:** 0d311f2508d8

Diffusion configs are consumed by registries/loaders to build model components and pipeline stages; follow config defaults to the actual selected runtime.

## How the files collaborate

Configs are consumed by model/pipeline registries and loaders. Follow a schema/default into its model registration, component constructor and runtime stage; distinguish declarative model metadata from runtime implementation and verify compatibility with config tests.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/configs/backend/vmoba/wan_1.3B_77_448_832.json :L1-L16](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/backend/vmoba/wan_1.3B_77_448_832.json#L1-L16) | .json | JSON keys: temporal_chunk_size, temporal_topk, spatial_chunk_size, spatial_topk, st_chunk_size, st_topk, moba_select_mode, moba_threshold, moba_threshold_type, first_full_layer, first_full_… |
| [python/sglang/multimodal_gen/configs/backend/vmoba/wan_1.3B_77_480_832.json :L1-L16](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/backend/vmoba/wan_1.3B_77_480_832.json#L1-L16) | .json | JSON keys: temporal_chunk_size, temporal_topk, spatial_chunk_size, spatial_topk, st_chunk_size, st_topk, moba_select_mode, moba_threshold, moba_threshold_type, first_full_layer, first_full_… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
