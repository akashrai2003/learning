# Diffusion tests: unit/profil

**Scope:** python/sglang/multimodal_gen/test/unit/profil · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_helios_denoising_profiler.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_helios_denoising_profiler.py#L24-L48) | .py | defines: _Transformer, _Scheduler, _Profiler, TestHeliosDenoisingProfiler, TestHeliosStepHostOverhead |
| [python/sglang/multimodal_gen/test/unit/test_pipeline_stage_profiling.py :L13-L37](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_pipeline_stage_profiling.py#L13-L37) | .py | defines: NamedNoOpStage, TestPipelineStageProfiling, test_profiler_window_contains_requested_steps |
| [python/sglang/multimodal_gen/test/unit/test_stop_profile.py :L13-L37](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_stop_profile.py#L13-L37) | .py | defines: test_stop_profile_attempts_both_processes |
| [python/sglang/multimodal_gen/test/unit/test_video_api_profiling.py :L25-L49](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_video_api_profiling.py#L25-L49) | .py | defines: test_multipart_video_declares_perf_dump_path_form_field, test_video_api_forwards_profiling_options, test_ltx25_video_extensions_remain_model_specific, test_ltx23_request_defaults_t… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
