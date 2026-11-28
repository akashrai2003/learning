# Diffusion tests: server

**Scope:** python/sglang/multimodal_gen/test/server · **Tracked files:** 19 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 19 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/server/conftest.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/conftest.py#L12-L36) | .py | defines: pytest_runtest_makereport, perf_results, _write_github_step_summary, _write_results_json, _generate_diffusion_markdown_report, pytest_sessionfinish |
| [python/sglang/multimodal_gen/test/server/gpu_cases.py :L1566-L1590](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/gpu_cases.py#L1566-L1590) | .py | defines: _select_5090_canary_cases, _make_5090_h3_consumer_budget_case, _select_xpu_cases, _discover_unit_tests |
| [python/sglang/multimodal_gen/test/server/manual_praxis_http.py :L22-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/manual_praxis_http.py#L22-L44) | .py | doc: Run explicitly on an H100 with access to the gated Praxis checkpoints. defines: TestPraxisHTTP |
| [python/sglang/multimodal_gen/test/server/realtime_consistency.py :L30-L54](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/realtime_consistency.py#L30-L54) | .py | defines: RealtimeChunkStats, RealtimeCollectionResult, realtime_ws_url, prepare_realtime_first_frame, build_realtime_init_payload, build_realtime_event_payload, parse_realtime_chunk_stats, … |
| [python/sglang/multimodal_gen/test/server/test_request_logger.py :L32-L56](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/test_request_logger.py#L32-L56) | .py | doc: Test request logging for diffusion models. defines: _start_server, _cleanup_server, _create_client, _wait_for_video_completion, _verify_json_logs, _verify_text_logs, image_text_server,… |
| [python/sglang/multimodal_gen/test/server/test_server_1_gpu.py :L15-L18](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/test_server_1_gpu.py#L15-L18) | .py | doc: Config-driven diffusion performance test with pytest parametrization. defines: TestDiffusionServerOneGpu |
| [python/sglang/multimodal_gen/test/server/test_server_1_gpu_5090.py :L17-L20](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/test_server_1_gpu_5090.py#L17-L20) | .py | doc: Config-driven diffusion canary tests for the 1-GPU 5090 PR runner. defines: TestDiffusionServerOneGpu5090 |
| [python/sglang/multimodal_gen/test/server/test_server_2_gpu.py :L17-L20](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/test_server_2_gpu.py#L17-L20) | .py | doc: 2 GPU tests defines: TestDiffusionServerTwoGpu |
| [python/sglang/multimodal_gen/test/server/test_server_4_gpu_h100.py :L17-L18](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/test_server_4_gpu_h100.py#L17-L18) | .py | doc: PR-blocking diffusion smoke tests that require four H100 GPUs. defines: TestDiffusionServerFourGpuH100 |
| [python/sglang/multimodal_gen/test/server/test_server_anima.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/test_server_anima.py#L24-L48) | .py | doc: Opt-in HTTP validation: SGLANG_ANIMA_TEST_MODEL=<HF id or local checkpoint>. defines: server, test_repeated_generation |
| [python/sglang/multimodal_gen/test/server/test_server_b200.py :L17-L20](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/test_server_b200.py#L17-L20) | .py | doc: Config-driven diffusion performance test with pytest parametrization. defines: TestDiffusionServerOneGpuB200 |
| [python/sglang/multimodal_gen/test/server/test_server_common.py :L117-L141](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/test_server_common.py#L117-L141) | .py | doc: Config-driven diffusion generation test with pytest parametrization. defines: PerformanceValidationError, _print_case_log_separator, _key_frame_distances, diffusion_server, DiffusionSe… |
| [python/sglang/multimodal_gen/test/server/test_server_flux3_image.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/test_server_flux3_image.py#L27-L51) | .py | doc: Opt-in FLUX.3 full-checkpoint batching checks. defines: case, test_grouped_requests_multi_output_and_repeat |
| [python/sglang/multimodal_gen/test/server/test_server_kandinsky6.py :L34-L58](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/test_server_kandinsky6.py#L34-L58) | .py | doc: Opt-in checkpoint test; SGLANG_KANDINSKY6_TEST_SERVER_ARGS selects topology. defines: server, _generate_video, test_repeated_requests_and_conditioning_isolation, test_request_cache_dit… |
| [python/sglang/multimodal_gen/test/server/test_server_kandinsky6_sr.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/test_server_kandinsky6_sr.py#L28-L52) | .py | doc: Opt-in SR checkpoint test covering real JSON and multipart video requests. defines: source_videos, server, _generate, test_sr_requests_preserve_video_and_audio |
| [python/sglang/multimodal_gen/test/server/test_server_ming_image.py :L49-L73](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/test_server_ming_image.py#L49-L73) | .py | doc: Opt-in HTTP regression tests for both public Ming checkpoints. defines: case, test_repeated_generation_and_editing |
| [python/sglang/multimodal_gen/test/server/test_server_qwen_image21.py :L33-L57](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/test_server_qwen_image21.py#L33-L57) | .py | doc: Opt-in full-checkpoint tests until nightly runners can access the weights. defines: case, TestQwenImage21Server |
| [python/sglang/multimodal_gen/test/server/test_server_utils.py :L80-L104](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/test_server_utils.py#L80-L104) | .py | doc: Server management and performance validation for diffusion tests. defines: is_missing_diffusers_pipeline_error, _urlopen_with_retry, download_image_from_url, parse_dimensions, ServerCo… |
| [python/sglang/multimodal_gen/test/server/testcase_configs.py :L47-L71](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/testcase_configs.py#L47-L71) | .py | doc: Configuration and data structures for diffusion performance tests. defines: ToleranceConfig, ScenarioConfig, BaselineConfig, DiffusionServerArgs, _infer_modality_from_model_path, Diffu… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
