# Registered tests: unit/dsa

**Scope:** test/registered/unit/dsa · **Tracked files:** 3 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/dsa/test_dcp_gather_request_rows.py :L17-L41](../../../../OSS/sglang/test/registered/unit/dsa/test_dcp_gather_request_rows.py#L17-L41) | .py | doc: The ROCm DCP prefill gather must rebuild every request's rows in position order from the ranks' interleaved shares. defines: _shares, _Group, TestDCPGatherRequestRows |
| [test/registered/unit/dsa/test_dsa_gfx950_fused_workspace.py :L21-L45](../../../../OSS/sglang/test/registered/unit/dsa/test_dsa_gfx950_fused_workspace.py#L21-L45) | .py | doc: Workspace bookkeeping: the buffers are scratch, so one per (device, fp8 defines: CountingWorkspace, TestFusedIndexerHardwareGate, TestAiterPreshuffleGate, TestFusedIndexerWorkspace |
| [test/registered/unit/dsa/test_dsa_metadata_runtime_bs.py :L20-L44](../../../../OSS/sglang/test/registered/unit/dsa/test_dsa_metadata_runtime_bs.py#L20-L44) | .py | doc: Unit tests for kernels/ops/attention/dsa/metadata.py defines: _kernel_defs, TestDSAMetadataRuntimeBatchSize |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
