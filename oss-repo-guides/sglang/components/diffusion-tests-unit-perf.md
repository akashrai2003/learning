# Diffusion tests: unit/perf

**Scope:** python/sglang/multimodal_gen/test/unit/perf · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_perf_baseline_platform.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_perf_baseline_platform.py#L21-L45) | .py | doc: XPU perf-baseline selection: each Arc Pro SKU must load its own baseline file. defines: test_xpu_device_selects_baseline, test_env_override_wins, test_xpu_baselines_cover_same_scenarios |
| [python/sglang/multimodal_gen/test/unit/test_perf_dump_write.py :L22-L46](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_perf_dump_write.py#L22-L46) | .py | defines: _metrics, test_reader_during_a_dump_sees_the_previous_complete_report, test_cli_perf_dump_keeps_the_host_memory_peak, test_only_the_output_rank_writes_the_report, test_finalize_pre… |
| [python/sglang/multimodal_gen/test/unit/test_performance_failure_policy.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_performance_failure_policy.py#L28-L52) | .py | defines: test_cached_consistency_case_preserves_cache_selection, test_cached_consistency_case_preserves_explicit_quality, test_e2e_only_does_not_require_stage_metrics, test_validation_failu… |
| [python/sglang/multimodal_gen/test/unit/test_performance_metrics.py :L47-L71](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_performance_metrics.py#L47-L71) | .py | defines: _isolate_global_component_residency_manager, _perf_record, test_forward_oom_cannot_reuse_a_multi_rank_replica, test_worker_perf_dump_has_one_writer_per_replica, test_stage_role_rea… |
| [python/sglang/multimodal_gen/test/unit/test_runner_perf_baselines.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_runner_perf_baselines.py#L19-L43) | .py | defines: test_default_runner_baseline, test_turbowan_host_budget_has_a_bounded_environment_allowance, test_consumer_host_budget_keeps_the_profile_tolerance, test_runner_override_preserves_o… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
