# Manual tests: beam search

**Scope:** test/manual/beam_search · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/beam_search/test_beam_parity.py :L38-L62](../../../../OSS/sglang/test/manual/beam_search/test_beam_parity.py#L38-L62) | .py | doc: Beam search parity acceptance test (executable API spec). defines: get_transformers_beam_sequences, _decode_passes, TestBeamParity, TestBeamParityDecodeGraph |
| [test/manual/beam_search/test_beam_search_load.py :L36-L60](../../../../OSS/sglang/test/manual/beam_search/test_beam_search_load.py#L36-L60) | .py | doc: Beam search load and admission-saturation tests. defines: _generate, _run_at_qps, _report_latencies, _BeamLoadTestBase, TestBeamSearchMixedWidthLoad, TestBeamMixedWithNormalTraffic, Te… |
| [test/manual/beam_search/test_beam_search_perf_sweep.py :L32-L56](../../../../OSS/sglang/test/manual/beam_search/test_beam_search_perf_sweep.py#L32-L56) | .py | doc: Beam width sweep benchmark: 100 concurrent ShareGPT prompts defines: _generate, _BeamSweepBase, TestBeamSweepDefaultPool, TestBeamSweepLargePool |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
