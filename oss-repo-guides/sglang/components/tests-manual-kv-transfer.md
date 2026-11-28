# Manual tests: kv transfer

**Scope:** test/manual/kv_transfer · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/kv_transfer/test_disaggregation_staging_nixl_xpu.py :L60-L84](../../../../OSS/sglang/test/manual/kv_transfer/test_disaggregation_staging_nixl_xpu.py#L60-L84) | .py | doc: Disaggregation integration tests for the NIXL backend with the staging buffer on defines: TestDisaggregationNixlStaging |
| [test/manual/kv_transfer/test_mooncake_transfer_engine.py :L15-L39](../../../../OSS/sglang/test/manual/kv_transfer/test_mooncake_transfer_engine.py#L15-L39) | .py | defines: run_cmd, main |
| [test/manual/kv_transfer/test_mooncake_transfer_engine_init.py :L29-L53](../../../../OSS/sglang/test/manual/kv_transfer/test_mooncake_transfer_engine_init.py#L29-L53) | .py | doc: Test script for validating Mooncake transfer-engine gating and initialization. defines: ServerArgs, _check_mooncake_te_condition, run_mooncake_init, run_test, test_condition_logic, main |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
