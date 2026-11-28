# Diffusion tests: unit/sana wm

**Scope:** python/sglang/multimodal_gen/test/unit/sana_wm · **Tracked files:** 8 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/sana_wm/conftest.py :L6-L12](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/sana_wm/conftest.py#L6-L12) | .py | defines: single_threaded_cpu |
| [python/sglang/multimodal_gen/test/unit/sana_wm/test_pipeline_config.py :L68-L92](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/sana_wm/test_pipeline_config.py#L68-L92) | .py | defines: _GlobalStageArgsMixin, TestSanaWMPipelineConfig, TestSanaWMSamplingParams, TestSanaWMRegistry, TestSanaWMTwoStagePipeline, TestSanaWMPipeline, TestSanaWMBeforeDenoisingStage, TestS… |
| [python/sglang/multimodal_gen/test/unit/sana_wm/test_realtime_chain.py :L35-L59](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/sana_wm/test_realtime_chain.py#L35-L59) | .py | doc: Realtime chain stages — latent-prep plan arithmetic + noise discipline. defines: _TestRealtimeStage, _prep_stage, _realtime_stage, _camera_stage, _batch, _server_args, test_realtime_in… |
| [python/sglang/multimodal_gen/test/unit/sana_wm/test_streaming_cached.py :L33-L57](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/sana_wm/test_streaming_cached.py#L33-L57) | .py | doc: S1a-2a tests — chunk-causal cached scan combiners for streaming `forward_long`. defines: _rand, _inputs, test_gdn_cached_single_chunk_reduces_to_bidirectional, test_cam_cached_single_c… |
| [python/sglang/multimodal_gen/test/unit/sana_wm/test_streaming_forward_long.py :L62-L86](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/sana_wm/test_streaming_forward_long.py#L62-L86) | .py | doc: S1a-2c tests — streaming `forward_long` assembly on the #26153 SANA-WM DiT. defines: _rope, test_rope_full_equals_range_from_zero, test_rope_window_equals_slice_of_full, test_rope_fram… |
| [python/sglang/multimodal_gen/test/unit/sana_wm/test_streaming_realtime_path.py :L37-L61](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/sana_wm/test_streaming_realtime_path.py#L37-L61) | .py | doc: Realtime (per-chunk) path of SanaWMStreamingDenoisingStage. defines: _ZeroCross, _global_args, _tiny_model, _stage_and_args, _tick, _noise, test_realtime_path_multi_tick_carries_state,… |
| [python/sglang/multimodal_gen/test/unit/sana_wm/test_streaming_stage.py :L43-L67](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/sana_wm/test_streaming_stage.py#L43-L67) | .py | doc: S1c tests — streaming denoising stage: KV accumulator + chunk-loop composition. defines: test_autoregressive_segments_first_chunk_absorbs_remainder, _state_block, _concat_block, test_a… |
| [python/sglang/multimodal_gen/test/unit/sana_wm/test_streaming_vae.py :L26-L50](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/sana_wm/test_streaming_vae.py#L26-L50) | .py | doc: S2 tests — streaming causal-VAE decode: conv_cache + upsampler trim. defines: _chunks, test_causal_conv_chunked_equals_monolithic, test_upsampler_chunked_equals_monolithic, test_resnet… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
