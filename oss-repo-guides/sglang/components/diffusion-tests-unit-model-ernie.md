# Diffusion tests: unit/model-ernie

**Scope:** python/sglang/multimodal_gen/test/unit/model-ernie · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_ernie_image_parallel.py :L25-L49](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ernie_image_parallel.py#L25-L49) | .py | defines: _worker, test_two_rank_ernie_image_matches_dense |
| [python/sglang/multimodal_gen/test/unit/test_ernie_image_pipeline_config.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ernie_image_pipeline_config.py#L14-L38) | .py | defines: TestErnieImagePostprocessText, TestErnieImagePrepareCondKwargs |
| [python/sglang/multimodal_gen/test/unit/test_ernie_rope_geglu_fusion.py :L13-L37](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_ernie_rope_geglu_fusion.py#L13-L37) | .py | defines: _reference_rotary_bshd, _make_freqs, TestErnieRopeFusion, TestErnieGegluFusion |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
