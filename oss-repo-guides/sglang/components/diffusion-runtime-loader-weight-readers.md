# Diffusion runtime: loader/weight readers

**Scope:** python/sglang/multimodal_gen/runtime/loader/weight_readers · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/loader/weight_readers/__init__.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/weight_readers/__init__.py#L23-L47) | .py | doc: Ways of reading checkpoint weights, and the rule for picking one. defines: available_reader_names, select_weight_reader |
| [python/sglang/multimodal_gen/runtime/loader/weight_readers/base.py :L26-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/weight_readers/base.py#L26-L47) | .py | doc: What a weight source has to provide, and what distinguishes one from another. defines: WeightReader |
| [python/sglang/multimodal_gen/runtime/loader/weight_readers/runai_streamer.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/weight_readers/runai_streamer.py#L21-L45) | .py | doc: Run:ai Model Streamer: fastest to read, but it copies into anonymous memory. defines: RunaiStreamerReader |
| [python/sglang/multimodal_gen/runtime/loader/weight_readers/safetensors_mmap.py :L30-L54](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/weight_readers/safetensors_mmap.py#L30-L54) | .py | doc: `safe_open`: slower to read, and the only source whose pages stay reclaimable. defines: SafetensorsMmapReader |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
