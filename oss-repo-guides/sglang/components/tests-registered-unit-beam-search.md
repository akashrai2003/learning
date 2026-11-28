# Registered tests: unit/beam search

**Scope:** test/registered/unit/beam_search · **Tracked files:** 7 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/beam_search/test_beam_decode_cuda_graph_runner.py :L45-L69](../../../../OSS/sglang/test/registered/unit/beam_search/test_beam_decode_cuda_graph_runner.py#L45-L69) | .py | doc: Beam decode graph inputs: loading a batch, and which batches replay. defines: _inputs, _metadata, TestBeamGraphInputs, TestFixedWidthSharedContextInput |
| [test/registered/unit/beam_search/test_beam_search_core.py :L29-L53](../../../../OSS/sglang/test/registered/unit/beam_search/test_beam_search_core.py#L29-L53) | .py | doc: Golden and differential tests for the beam search core. defines: T, run_select, reference_select, unpack, TestJointSelectGolden, TestJointSelectDifferential, TestHistory, TestBeamGroup |
| [test/registered/unit/beam_search/test_decode_batch_prep_sync_free.py :L25-L49](../../../../OSS/sglang/test/registered/unit/beam_search/test_decode_batch_prep_sync_free.py#L25-L49) | .py | defines: _FakeRunner, _decode_batch, _prepare, TestBeamDecodeBatchPrep |
| [test/registered/unit/beam_search/test_fork.py :L24-L48](../../../../OSS/sglang/test/registered/unit/beam_search/test_fork.py#L24-L48) | .py | doc: Unit tests for the fork primitives: prompt alias, share-on-fork reparent, defines: _DenseModelConfig, TestRemapKvMapping, TestCollectOrphanSlots, TestAliasMembersPromptKV, _FakeReqToTo… |
| [test/registered/unit/beam_search/test_launch_half_sync_free.py :L28-L52](../../../../OSS/sglang/test/registered/unit/beam_search/test_launch_half_sync_free.py#L28-L52) | .py | defines: _Req, _ReqToTokenPool, _Storage, _DenseModelConfig, _FutureMap, _setup, _forward, _run_request_steps … |
| [test/registered/unit/beam_search/test_logits_capture.py :L16-L40](../../../../OSS/sglang/test/registered/unit/beam_search/test_logits_capture.py#L16-L40) | .py | defines: _req, _decode_batch, TestLogitsCapture |
| [test/registered/unit/beam_search/test_output_decode.py :L29-L53](../../../../OSS/sglang/test/registered/unit/beam_search/test_output_decode.py#L29-L53) | .py | doc: Stop trimming must use each beam's own finish reason, not the leader's. defines: _trim, _header, _IdTokenizer, _select, _mixed_group, _decode, TestDecodeBeamSearchOutput |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
