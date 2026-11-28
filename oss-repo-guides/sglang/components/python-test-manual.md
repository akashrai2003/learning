# Python package: test/manual

**Scope:** python/sglang/test/manual · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Installable Python package component; trace public API, runtime imports, packaging and nearest tests.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/test/manual/disaggregation/test_chunked_prefill_abort.py :L26-L50](../../../../OSS/sglang/python/sglang/test/manual/disaggregation/test_chunked_prefill_abort.py#L26-L50) | .py | defines: _decode_response, _is_abort_result, TestChunkedPrefillAbortE2E |
| [python/sglang/test/manual/disaggregation/test_disaggregation_chunked_prefill_abort.py :L22-L46](../../../../OSS/sglang/python/sglang/test/manual/disaggregation/test_disaggregation_chunked_prefill_abort.py#L22-L46) | .py | defines: _decode_response, _is_abort_result, TestDisaggChunkedPrefillAbort |
| [python/sglang/test/manual/disaggregation/test_disaggregation_peer_liveness_abort.py :L31-L55](../../../../OSS/sglang/python/sglang/test/manual/disaggregation/test_disaggregation_peer_liveness_abort.py#L31-L55) | .py | defines: _body_text, _decode_response, _finish_reason, _is_abort_result, _is_success_result, TestDisaggregationPeerLivenessAbort, TestDisaggregationPeerLivenessCleanRecovery |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
