# Registered tests: mock model

**Scope:** test/registered/mock_model · **Tracked files:** 11 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/mock_model/test_e2e_cp.py :L12-L36](../../../../OSS/sglang/test/registered/mock_model/test_e2e_cp.py#L12-L36) | .py | defines: TestE2EContextParallel |
| [test/registered/mock_model/test_e2e_pd.py :L38-L62](../../../../OSS/sglang/test/registered/mock_model/test_e2e_pd.py#L38-L62) | .py | defines: _send_parallel_requests, _make_input_ids, _MockModelPDBase, TestPdTransferCanaryClean, TestPdTransferChecksumFullRealData |
| [test/registered/mock_model/test_e2e_pp.py :L13-L21](../../../../OSS/sglang/test/registered/mock_model/test_e2e_pp.py#L13-L21) | .py | defines: TestE2EPipelineParallel |
| [test/registered/mock_model/test_e2e_spec_eagle.py :L13-L35](../../../../OSS/sglang/test/registered/mock_model/test_e2e_spec_eagle.py#L13-L35) | .py | defines: TestE2ESpeculativeEagle |
| [test/registered/mock_model/test_e2e_tp.py :L13-L37](../../../../OSS/sglang/test/registered/mock_model/test_e2e_tp.py#L13-L37) | .py | defines: TestE2ETensorParallel |
| [test/registered/mock_model/test_self_e2e_perturb_next_token_swap.py :L12-L36](../../../../OSS/sglang/test/registered/mock_model/test_self_e2e_perturb_next_token_swap.py#L12-L36) | .py | defines: TestPerturbNextTokenSwap |
| [test/registered/mock_model/test_self_unit_canary_mock_wiring.py :L22-L46](../../../../OSS/sglang/test/registered/mock_model/test_self_unit_canary_mock_wiring.py#L22-L46) | .py | defines: _StubForwardBatch, _scalar_expected_token, TestFillExpectedInputs, TestMockModelServerLaunchHelpers |
| [test/registered/mock_model/test_self_unit_install.py :L19-L43](../../../../OSS/sglang/test/registered/mock_model/test_self_unit_install.py#L19-L43) | .py | defines: _publish, TestInstallTokenOracleFromEnv |
| [test/registered/mock_model/test_self_unit_oracle.py :L23-L47](../../../../OSS/sglang/test/registered/mock_model/test_self_unit_oracle.py#L23-L47) | .py | defines: _signed_to_unsigned_i64, _call, TestHashOracle, TestSplitmix64Tensor |
| [test/registered/mock_model/test_self_unit_oracle_torch_vs_ref.py :L17-L41](../../../../OSS/sglang/test/registered/mock_model/test_self_unit_oracle_torch_vs_ref.py#L17-L41) | .py | defines: TestHashOracleTorchVsRef |
| [test/registered/mock_model/test_self_unit_sampler_hookpoint.py :L28-L50](../../../../OSS/sglang/test/registered/mock_model/test_self_unit_sampler_hookpoint.py#L28-L50) | .py | doc: install_oracle_sampler registration into sglang's sampler-backend registry. defines: TestInstallOracleSampler |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
