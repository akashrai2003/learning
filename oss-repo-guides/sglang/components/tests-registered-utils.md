# Registered tests: utils

**Scope:** test/registered/utils · **Tracked files:** 7 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/utils/test_log_utils.py :L33-L57](../../../../OSS/sglang/test/registered/utils/test_log_utils.py#L33-L57) | .py | defines: TestLogUtils, TestConfigureLoggerFromConfigPath, _parse_log_json, _flush_all, _read_log_file |
| [test/registered/utils/test_network_address.py :L19-L43](../../../../OSS/sglang/test/registered/utils/test_network_address.py#L19-L43) | .py | defines: TestNetworkAddressIPv4, TestNetworkAddressIPv6, TestNetworkAddressHostname, TestNetworkAddressParse, TestNetworkAddressParseErrors, TestZmqEndpointIPv6, TestNetworkAddressBracketSt… |
| [test/registered/utils/test_numa_utils.py :L35-L59](../../../../OSS/sglang/test/registered/utils/test_numa_utils.py#L35-L59) | .py | defines: TestIsNumaAvailable, TestNumaBindWithoutMempolicy, TestConfigureSubprocessCpuOnly, TestQueryNumaNodeForGpu, TestGetNumaNodeIfAvailable, _get_gpu_info, _query_single_numa_node_for_g… |
| [test/registered/utils/test_phase_checker.py :L32-L56](../../../../OSS/sglang/test/registered/utils/test_phase_checker.py#L32-L56) | .py | doc: Unit tests for srt/utils/phase_checker.py — SimplePhaseChecker. defines: _Phase, _phase_value, _assert_flag, TestConstruction, TestUpdateAssertDisabled, TestUpdateAssertEnabled, TestEn… |
| [test/registered/utils/test_socket_utils.py :L23-L47](../../../../OSS/sglang/test/registered/utils/test_socket_utils.py#L23-L47) | .py | defines: TestTryBindSocket, TestSocketUtilities, TestReservePort, TestNormalizeBaseUrl |
| [test/registered/utils/test_stale_shm_cleanup.py :L14-L38](../../../../OSS/sglang/test/registered/utils/test_stale_shm_cleanup.py#L14-L38) | .py | defines: TestMakeShmName, TestCleanupStaleShm |
| [test/registered/utils/test_type_based_dispatcher.py :L10-L34](../../../../OSS/sglang/test/registered/utils/test_type_based_dispatcher.py#L10-L34) | .py | defines: Base, Child, GrandChild, Unknown, TestTypeBasedDispatcher |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
