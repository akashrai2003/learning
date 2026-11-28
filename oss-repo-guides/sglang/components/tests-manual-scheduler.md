# Manual tests: scheduler

**Scope:** test/manual/scheduler · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/scheduler/test_no_chunked_prefill.py :L11-L29](../../../../OSS/sglang/test/manual/scheduler/test_no_chunked_prefill.py#L11-L29) | .py | defines: TestNoChunkedPrefill |
| [test/manual/scheduler/test_no_overlap_scheduler.py :L12-L35](../../../../OSS/sglang/test/manual/scheduler/test_no_overlap_scheduler.py#L12-L35) | .py | doc: Usage: defines: TestOverlapSchedule |
| [test/manual/scheduler/test_scripted_pp_abort.py :L12-L36](../../../../OSS/sglang/test/manual/scheduler/test_scripted_pp_abort.py#L12-L36) | .py | defines: _drain_until_released, _advance_until_in_running_mbs, TestAbortPPCrossSlot |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
