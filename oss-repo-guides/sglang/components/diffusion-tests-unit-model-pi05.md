# Diffusion tests: unit/model-pi05

**Scope:** python/sglang/multimodal_gen/test/unit/model-pi05 · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_pi05_action_api.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_pi05_action_api.py#L28-L52) | .py | defines: _server_args, test_pi05_uses_action_sampling_params_not_visual_sampling_params, test_action_adjust_skips_visual_image_video_logic, test_action_request_schema_builds_pi05_sampling_p… |
| [python/sglang/multimodal_gen/test/unit/test_pi05_modelopt_fp8.py :L34-L58](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_pi05_modelopt_fp8.py#L34-L58) | .py | doc: Checkpoint contract: fused scales and FP32 stability modules must survive FP8. defines: tiny_model, TestPi05ModelOptFp8 |
| [python/sglang/multimodal_gen/test/unit/test_pi05_prefix_cache.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_pi05_prefix_cache.py#L11-L35) | .py | defines: _context, test_pi05_prefix_cache_full_hit_returns_context, test_pi05_prefix_cache_different_key_misses, test_pi05_prefix_cache_zero_capacity_does_not_retain_context, test_pi05_pref… |
| [python/sglang/multimodal_gen/test/unit/test_pi05_runtime_helpers.py :L49-L73](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_pi05_runtime_helpers.py#L49-L73) | .py | defines: _prefix_context, test_vla_split_group_marks_all_action_ranks, test_denoise_graph_skips_prefix_copy_for_same_digest, test_denoise_graph_copies_mutable_prefix_graph_output, test_deno… |
| [python/sglang/multimodal_gen/test/unit/test_pi05_segment.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_pi05_segment.py#L19-L43) | .py | defines: prefix, Denoiser, reference, test_pause_resume_refill_matches_independent_trajectories, test_resume_uses_original_grid_and_dt, test_masked_padding_preserves_original_prefixes, test… |
| [python/sglang/multimodal_gen/test/unit/test_pi05_segment_scheduler.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_pi05_segment_scheduler.py#L23-L47) | .py | defines: Request, Scheduler, request_type, test_original_arrival_beats_requeue_position_and_checks_admission, test_fresh_wait_but_continuation_bypasses_batch_delay, test_control_is_a_batchi… |
| [python/sglang/multimodal_gen/test/unit/test_pi05_segment_stages.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_pi05_segment_stages.py#L17-L41) | .py | defines: Model, request, setup, test_stage_resume_skips_preprocessing_prefix_and_noise, test_unmarked_request_uses_existing_whole_trajectory_path, test_parked_request_releases_retired_cohor… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
