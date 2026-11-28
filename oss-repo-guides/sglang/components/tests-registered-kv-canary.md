# Registered tests: kv canary

**Scope:** test/registered/kv_canary · **Tracked files:** 34 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 34 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kv_canary/test_e2e_base.py :L14-L31](../../../../OSS/sglang/test/registered/kv_canary/test_e2e_base.py#L14-L31) | .py | defines: TestCanaryE2EBase |
| [test/registered/kv_canary/test_self_e2e_baseline.py :L14-L38](../../../../OSS/sglang/test/registered/kv_canary/test_self_e2e_baseline.py#L14-L38) | .py | defines: _BaselineBase, TestBaselineMha, TestBaselineSwa |
| [test/registered/kv_canary/test_self_e2e_bench_speed.py :L42-L66](../../../../OSS/sglang/test/registered/kv_canary/test_self_e2e_bench_speed.py#L42-L66) | .py | defines: _make_server_args, _make_bench_args, _run_one_canary_setting, _make_scenario_key, _resolve_profile_root, TestCanarySelfBenchSpeed |
| [test/registered/kv_canary/test_self_e2e_canary_info.py :L19-L43](../../../../OSS/sglang/test/registered/kv_canary/test_self_e2e_canary_info.py#L19-L43) | .py | defines: TestCanaryInfoPassthroughEagle, TestPerturbDetokenizerSwapLogEagle, TestPerturbDetokenizerSwapCanaryDisabledEagle |
| [test/registered/kv_canary/test_self_e2e_pd_baseline.py :L12-L31](../../../../OSS/sglang/test/registered/kv_canary/test_self_e2e_pd_baseline.py#L12-L31) | .py | defines: TestPDBaselineMha, TestPDBaselineSwa |
| [test/registered/kv_canary/test_self_e2e_pd_perturb.py :L14-L38](../../../../OSS/sglang/test/registered/kv_canary/test_self_e2e_pd_perturb.py#L14-L38) | .py | defines: _PDPerturbBase, TestPDPerturbMhaFull, TestPDPerturbSwaFull, TestPDPerturbSwaSwa |
| [test/registered/kv_canary/test_self_e2e_perturb_raise.py :L14-L38](../../../../OSS/sglang/test/registered/kv_canary/test_self_e2e_perturb_raise.py#L14-L38) | .py | defines: TestPerturbRaiseMha |
| [test/registered/kv_canary/test_self_e2e_perturb_real_kv_unused_cache.py :L16-L40](../../../../OSS/sglang/test/registered/kv_canary/test_self_e2e_perturb_real_kv_unused_cache.py#L16-L40) | .py | defines: _PerturbRealKvUnusedCacheBase, TestPerturbRealKvUnusedCacheMhaFull, TestPerturbRealKvUnusedCacheSwaFull, TestPerturbRealKvUnusedCacheSwaSwa |
| [test/registered/kv_canary/test_self_e2e_perturb_real_kv_used.py :L16-L40](../../../../OSS/sglang/test/registered/kv_canary/test_self_e2e_perturb_real_kv_used.py#L16-L40) | .py | defines: _PerturbRealKvUsedBase, TestPerturbRealKvUsedMhaFull, TestPerturbRealKvUsedSwaFull, TestPerturbRealKvUsedSwaSwa |
| [test/registered/kv_canary/test_self_e2e_perturb_req_to_token.py :L14-L38](../../../../OSS/sglang/test/registered/kv_canary/test_self_e2e_perturb_req_to_token.py#L14-L38) | .py | defines: _PerturbReqToTokenBase, TestPerturbReqToTokenMha, TestPerturbReqToTokenSwa |
| [test/registered/kv_canary/test_self_e2e_pp_baseline.py :L13-L24](../../../../OSS/sglang/test/registered/kv_canary/test_self_e2e_pp_baseline.py#L13-L24) | .py | defines: TestPPBaselineSwa |
| [test/registered/kv_canary/test_self_e2e_pp_perturb.py :L15-L39](../../../../OSS/sglang/test/registered/kv_canary/test_self_e2e_pp_perturb.py#L15-L39) | .py | defines: TestPPPerturbSwaSwa |
| [test/registered/kv_canary/test_self_e2e_pr_25015.py :L40-L64](../../../../OSS/sglang/test/registered/kv_canary/test_self_e2e_pr_25015.py#L40-L64) | .py | doc: Regression for PR #25015 EAGLE positions misalign: revert the fix and expect canary fire. defines: _EaglePositionsBase, TestEaglePositionsMisalignRegression, TestEaglePositionsMatchWit… |
| [test/registered/kv_canary/test_self_e2e_pr_26329.py :L31-L55](../../../../OSS/sglang/test/registered/kv_canary/test_self_e2e_pr_26329.py#L31-L55) | .py | doc: Regression for PR #26329 EAGLE chunked-prefill rotation. defines: _EagleChunkedRotationBase, TestEagleChunkedRotationRegression, TestEagleChunkedRotationClean |
| [test/registered/kv_canary/test_self_unit_buffer_alloc.py :L21-L45](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_buffer_alloc.py#L21-L45) | .py | defines: _config, TestResolveRealKvReadBytes, TestMakeRowSource |
| [test/registered/kv_canary/test_self_unit_canary_info.py :L72-L96](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_canary_info.py#L72-L96) | .py | defines: TestCanaryInfoConfiguration, _golden_canary_info, _make_checker, TestCanaryInfoDigest, TestCanaryInfoChecker, _make_state, _make_hook, _make_recv … |
| [test/registered/kv_canary/test_self_unit_capacities.py :L24-L48](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_capacities.py#L24-L48) | .py | defines: TestComputeLaunchCapacities |
| [test/registered/kv_canary/test_self_unit_capture_refusal.py :L23-L47](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_capture_refusal.py#L23-L47) | .py | defines: TestTorchReferenceConflictsWithDecodeGraph |
| [test/registered/kv_canary/test_self_unit_e2e_base.py :L30-L54](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_e2e_base.py#L30-L54) | .py | defines: _DummyHarness, TestAssertSwaDivergenceObserved |
| [test/registered/kv_canary/test_self_unit_endpoint.py :L32-L56](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_endpoint.py#L32-L56) | .py | defines: _make_endpoint, _make_kernel_args, TestSelfUnitEndpoint |
| [test/registered/kv_canary/test_self_unit_future_tensor.py :L22-L46](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_future_tensor.py#L22-L46) | .py | defines: _FakeEvent, TestFutureTensors |
| [test/registered/kv_canary/test_self_unit_perturb.py :L50-L74](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_perturb.py#L50-L74) | .py | defines: TestParseTargetGroupKind, TestPickTargetGroup, TestPerturbManager, TestRealKvPostForwardPerturb, TestReqToTokenPerturb, TestRealKvUsedPerturb, TestRealKvUnusedCachePerturb, TestPer… |
| [test/registered/kv_canary/test_self_unit_plan_input.py :L26-L50](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_plan_input.py#L26-L50) | .py | defines: _make_static_plan_input, TestSelfUnitPlanInput |
| [test/registered/kv_canary/test_self_unit_pool_patcher.py :L31-L55](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_pool_patcher.py#L31-L55) | .py | defines: PoolPatcherHelper, TestAttachCanaryBuffers, TestRealKvSources, TestPoolPatcherBufferInfos, TestCanaryBufferBudget |
| [test/registered/kv_canary/test_self_unit_pool_patcher_utils.py :L13-L37](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_pool_patcher_utils.py#L13-L37) | .py | defines: _FakeObj, TestPoolPatcherUtils |
| [test/registered/kv_canary/test_self_unit_radix_walker.py :L23-L47](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_radix_walker.py#L23-L47) | .py | defines: TestSelfUnitRadixWalker |
| [test/registered/kv_canary/test_self_unit_req_to_expected_token_ids_manager.py :L30-L54](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_req_to_expected_token_ids_manager.py#L30-L54) | .py | defines: _make_req, TestComputeReqAllIdsInfo, TestPopulateReqToExpectedTokenIds |
| [test/registered/kv_canary/test_self_unit_runner_health.py :L26-L50](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_runner_health.py#L26-L50) | .py | defines: TestSelfUnitManagerHealth, TestKernelRunCounterDeltaCheck |
| [test/registered/kv_canary/test_self_unit_runner_per_forward.py :L27-L51](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_runner_per_forward.py#L27-L51) | .py | defines: TestManagerPerForward, TestLaunchEndpointsPerForward, TestManagerBeforeForward, _drive_one_cycle, TestCanaryManagerActiveSingleForwardManagerDispatch |
| [test/registered/kv_canary/test_self_unit_runner_swa_divergence.py :L38-L62](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_runner_swa_divergence.py#L38-L62) | .py | defines: _make_verify_plan, _make_allocator_stub, _make_req_to_token_pool_stub, _make_identity_mapping, _make_identity_req_to_token, _make_forward_batch, _parse_swa_divergence_line, _run_co… |
| [test/registered/kv_canary/test_self_unit_runner_sweep.py :L23-L47](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_runner_sweep.py#L23-L47) | .py | defines: _run_one_cycle, TestSelfUnitManagerSweep |
| [test/registered/kv_canary/test_self_unit_sweep_plan_builder.py :L20-L44](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_sweep_plan_builder.py#L20-L44) | .py | defines: TestSelfUnitSweepPlanBuilder |
| [test/registered/kv_canary/test_self_unit_token_oracle.py :L20-L44](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_token_oracle.py#L20-L44) | .py | defines: TestTokenOracleManager |
| [test/registered/kv_canary/test_self_unit_violation.py :L25-L49](../../../../OSS/sglang/test/registered/kv_canary/test_self_unit_violation.py#L25-L49) | .py | defines: _make_row, TestViolationReporter, _make_reporter, TestLogOrRaiseViolation |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
