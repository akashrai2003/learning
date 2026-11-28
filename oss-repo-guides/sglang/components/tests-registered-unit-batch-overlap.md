# Registered tests: unit/batch overlap

**Scope:** test/registered/unit/batch_overlap · **Tracked files:** 3 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/batch_overlap/test_tbo_children_dummy_token_mask.py :L33-L57](../../../../OSS/sglang/test/registered/unit/batch_overlap/test_tbo_children_dummy_token_mask.py#L33-L57) | .py | doc: Regression: the TBO split must not resurrect masked idle-rank dummy tokens. defines: _make_extend_batch, _make_decode_capture_batch, TestTboChildrenDummyTokenMask |
| [test/registered/unit/batch_overlap/test_tbo_cuda_graph_num_token_device.py :L35-L59](../../../../OSS/sglang/test/registered/unit/batch_overlap/test_tbo_cuda_graph_num_token_device.py#L35-L59) | .py | doc: Regression: the TBO cuda-graph plugin must allocate its children defines: TestTboCudaGraphNumTokenDevice |
| [test/registered/unit/batch_overlap/test_tbo_filter_batch_marker.py :L27-L51](../../../../OSS/sglang/test/registered/unit/batch_overlap/test_tbo_filter_batch_marker.py#L27-L51) | .py | doc: Regression: TBO filter_batch carries non-Optional ForwardBatch fields. defines: _make_target_verify_batch, _filter, TestTboFilterBatchMarker, _make_valued_batch, TestTboFilterBatchOnRe… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
