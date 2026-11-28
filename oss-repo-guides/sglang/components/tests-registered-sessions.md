# Registered tests: sessions

**Scope:** test/registered/sessions · **Tracked files:** 6 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/sessions/test_session_control.py :L32-L56](../../../../OSS/sglang/test/registered/sessions/test_session_control.py#L32-L56) | .py | doc: Usage: defines: remove_prefix, TestSessionControl, TestSessionControlVision, TestSessionControlMrope |
| [test/registered/sessions/test_session_latency.py :L61-L85](../../../../OSS/sglang/test/registered/sessions/test_session_latency.py#L61-L85) | .py | doc: Benchmark: Streaming Session Inter-Turn Latency defines: TurnResult, ModeResult, _generate_input_chunks, _generate_random_input_chunks, _send_generate, _record_turn, _run_one_session, … |
| [test/registered/sessions/test_streaming_session.py :L30-L54](../../../../OSS/sglang/test/registered/sessions/test_streaming_session.py#L30-L54) | .py | doc: Per-commit streaming-session tests. defines: TestStreamingSession, TestStreamingSessionDisableRadixCache, TestStreamingSessionEagleV2RetractLargePage, TestStreamingSessionAbortLeakRepro |
| [test/registered/sessions/test_streaming_session_extra.py :L17-L41](../../../../OSS/sglang/test/registered/sessions/test_streaming_session_extra.py#L17-L41) | .py | defines: TestStreamingSessionRetractMixedChunk, TestStreamingSessionRetractLargePage, TestStreamingSessionEagle, TestStreamingSessionEagleV2, TestStreamingSessionEagleRetractLargePage |
| [test/registered/sessions/test_streaming_session_swa.py :L26-L50](../../../../OSS/sglang/test/registered/sessions/test_streaming_session_swa.py#L26-L50) | .py | doc: Per-commit streaming-session tests on a hybrid-SWA model. defines: TestStreamingSessionSWA, TestStreamingSessionSWARetractLargePage, TestStreamingSessionSWAAbortLeakRepro |
| [test/registered/sessions/test_streaming_session_swa_extra.py :L20-L36](../../../../OSS/sglang/test/registered/sessions/test_streaming_session_swa_extra.py#L20-L36) | .py | doc: Label-gated SWA streaming-session variants. defines: TestStreamingSessionSWARetractMixedChunk |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
