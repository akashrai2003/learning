# Diffusion tests: unit/model-glm

**Scope:** python/sglang/multimodal_gen/test/unit/model-glm · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_glm_image_ar.py :L22-L46](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_glm_image_ar.py#L22-L46) | .py | defines: _ProcessorInputs, _FakeProcessor, _FakeResponse, _FakeBatchResponse, TestGlmImageARSrtBackend |
| [python/sglang/multimodal_gen/test/unit/test_glm_image_attention.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_glm_image_attention.py#L21-L45) | .py | doc: GLM-Image attention rotates its image tokens on every CUDA layout. defines: test_in_place_rope_on_contiguous_views_matches_the_copy_back_path, test_declared_attention_backends_constrai… |
| [python/sglang/multimodal_gen/test/unit/test_glm_image_multi_output.py :L29-L53](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_glm_image_multi_output.py#L29-L53) | .py | defines: _DummyVisionLanguageEncoder, _RecordingGlmImageAR, _DummySchedulerConfig, _DummyScheduler, _RecordingBeforeDenoisingStage, _NpuForwardProbe, test_npu_fused_scale_shift_accepts_broa… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
