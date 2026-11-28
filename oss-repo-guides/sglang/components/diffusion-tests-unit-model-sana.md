# Diffusion tests: unit/model-sana

**Scope:** python/sglang/multimodal_gen/test/unit/model-sana · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_sana_video.py :L33-L57](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_sana_video.py#L33-L57) | .py | defines: test_sana_video_registry_resolution, test_sana_video_pipeline_latent_shape_and_frame_alignment, test_select_sana_video_prompt_window_keeps_first_and_tail_tokens, test_sana_video_ro… |
| [python/sglang/multimodal_gen/test/unit/test_sana_video2.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_sana_video2.py#L10-L34) | .py | defines: TestSanaVideo2 |
| [python/sglang/multimodal_gen/test/unit/test_sana_video2_pipeline.py :L26-L50](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_sana_video2_pipeline.py#L26-L50) | .py | defines: test_native_registry_precedes_sana_video, test_latent_layout_and_frame_alignment, test_bcg_requires_resident_transformer_only_when_enabled, test_dpm_constant_data_prediction_reache… |
| [python/sglang/multimodal_gen/test/unit/test_sana_video2_sequence_parallel.py :L36-L60](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_sana_video2_sequence_parallel.py#L36-L60) | .py | doc: Compare sequence-parallel SANA-Video 2.0 forwards with a single GPU. defines: test_attention_ignores_tail_padding, test_linear_attention_ignores_padding_spanning_ranks, test_unsupporte… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
