# Python package: test/kv canary

**Scope:** python/sglang/test/kv_canary · **Tracked files:** 13 · **Revision:** 0d311f2508d8

Installable Python package component; trace public API, runtime imports, packaging and nearest tests.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 13 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/test/kv_canary/__init__.py](../../../../OSS/sglang/python/sglang/test/kv_canary/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/test/kv_canary/canary_info_e2e_base.py :L22-L46](../../../../OSS/sglang/python/sglang/test/kv_canary/canary_info_e2e_base.py#L22-L46) | .py | defines: CanaryInfoE2EBase, DetokenizerSwapE2EBase, first_mismatch_positions |
| [python/sglang/test/kv_canary/canary_info_utils.py :L31-L55](../../../../OSS/sglang/python/sglang/test/kv_canary/canary_info_utils.py#L31-L55) | .py | defines: make_canary_info_prompt_ids, make_canary_info_payload, reference_canary_infos, recheck_canary_infos, post_parallel_payloads |
| [python/sglang/test/kv_canary/consts.py :L1-L25](../../../../OSS/sglang/python/sglang/test/kv_canary/consts.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/test/kv_canary/e2e_base.py :L31-L55](../../../../OSS/sglang/python/sglang/test/kv_canary/e2e_base.py#L31-L55) | .py | defines: CapturedServerE2EBase, CanaryE2EBase, _make_unique_prompts |
| [python/sglang/test/kv_canary/fixtures.py :L40-L64](../../../../OSS/sglang/python/sglang/test/kv_canary/fixtures.py#L40-L64) | .py | defines: FakeMHAPool, FakeSwaSubPool, FakeSWAPool, _kv_buf_infos, make_mha_pool, make_swa_pool, make_base_config, make_req_to_token_pool … |
| [python/sglang/test/kv_canary/mode_config.py :L13-L37](../../../../OSS/sglang/python/sglang/test/kv_canary/mode_config.py#L13-L37) | .py | defines: _ModeConfig |
| [python/sglang/test/kv_canary/pd_fixture.py :L17-L41](../../../../OSS/sglang/python/sglang/test/kv_canary/pd_fixture.py#L17-L41) | .py | defines: CanaryPDFixture |
| [python/sglang/test/kv_canary/pp_fixture.py :L11-L25](../../../../OSS/sglang/python/sglang/test/kv_canary/pp_fixture.py#L11-L25) | .py | defines: CanaryPPFixture |
| [python/sglang/test/kv_canary/runner_test_base.py :L25-L49](../../../../OSS/sglang/python/sglang/test/kv_canary/runner_test_base.py#L25-L49) | .py | defines: make_config, RecordingEndpoint, make_perturb_config, make_manager, CanaryManagerTestCase |
| [python/sglang/test/kv_canary/utils.py :L11-L35](../../../../OSS/sglang/python/sglang/test/kv_canary/utils.py#L11-L35) | .py | defines: build_canary_server_args, post_parallel_generate |
| [python/sglang/test/kv_canary/violation_assert_mixin.py :L15-L39](../../../../OSS/sglang/python/sglang/test/kv_canary/violation_assert_mixin.py#L15-L39) | .py | defines: CanaryViolationAssertMixin |
| [python/sglang/test/kv_canary/violation_log_utils.py :L15-L39](../../../../OSS/sglang/python/sglang/test/kv_canary/violation_log_utils.py#L15-L39) | .py | defines: find_violation_in_log, assert_no_violation_in_log, wait_for_log_records |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
