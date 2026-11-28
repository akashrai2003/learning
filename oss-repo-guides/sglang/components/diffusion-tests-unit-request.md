# Diffusion tests: unit/request

**Scope:** python/sglang/multimodal_gen/test/unit/request · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_image_edit_requests.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_image_edit_requests.py#L20-L44) | .py | defines: _png, test_edit_forwards_sampling_parameters, test_layered_edit_rejects_incomplete_output |
| [python/sglang/multimodal_gen/test/unit/test_request_cancel.py :L61-L85](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_request_cancel.py#L61-L85) | .py | defines: _req, _FakeListener, cancel_state, _cancel_endpoint, _deliver_cancel, test_published_cancel_reaches_listener, test_listener_forgets_oldest_ids, test_publish_without_publisher_is_a_… |
| [python/sglang/multimodal_gen/test/unit/test_request_manifest.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_request_manifest.py#L28-L52) | .py | defines: _write_jsonl, test_load_request_manifest_resolves_inputs_and_preserves_overrides, test_load_request_manifest_rejects_invalid_records, test_load_request_manifest_rejects_duplicate_i… |
| [python/sglang/multimodal_gen/test/unit/test_request_watchdog.py :L39-L63](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_request_watchdog.py#L39-L63) | .py | doc: Request watchdog (--request-time-limit): limits, timing and the failed state. defines: _TaskParams, _req, test_parse_limits, test_limit_lookup_and_request_task, test_off_unless_a_limit… |
| [python/sglang/multimodal_gen/test/unit/test_sequential_server_requests.py :L25-L49](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_sequential_server_requests.py#L25-L49) | .py | defines: test_load_guard_is_terminal_without_stage_checks, test_baseline_generation_requires_loading_measurement, test_request_warmup_is_separate_from_guarded_requests, test_request_warmup_… |
| [python/sglang/multimodal_gen/test/unit/test_video_url_request_extras.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_video_url_request_extras.py#L9-L33) | .py | defines: test_url_video_request_preserves_sampling_extras |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
