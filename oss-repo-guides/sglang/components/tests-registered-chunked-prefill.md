# Registered tests: chunked prefill

**Scope:** test/registered/chunked_prefill · **Tracked files:** 4 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/chunked_prefill/test_mm_chunked_embedding_unit.py :L33-L57](../../../../OSS/sglang/test/registered/chunked_prefill/test_mm_chunked_embedding_unit.py#L33-L57) | .py | doc: Unit tests for per-item DataEmbeddingFunc results in the chunked mm path. defines: publish_config_and_parallel_state, single_process_runtime_context, _num_tokens, _item_embedding, _enc… |
| [test/registered/chunked_prefill/test_scripted_core_1gpu.py :L24-L48](../../../../OSS/sglang/test/registered/chunked_prefill/test_scripted_core_1gpu.py#L24-L48) | .py | defines: _advance_to_stage, TestScriptedCore, _assert_every_node_hit_once |
| [test/registered/chunked_prefill/test_scripted_core_4gpu.py :L20-L44](../../../../OSS/sglang/test/registered/chunked_prefill/test_scripted_core_4gpu.py#L20-L44) | .py | defines: TestScriptedPpChunkSweep |
| [test/registered/chunked_prefill/test_scripted_swa_1gpu.py :L34-L58](../../../../OSS/sglang/test/registered/chunked_prefill/test_scripted_swa_1gpu.py#L34-L58) | .py | defines: TestScriptedSwaChunkedReqEarlyReturn, TestScriptedSwaMixedChunkDecodeFit |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
