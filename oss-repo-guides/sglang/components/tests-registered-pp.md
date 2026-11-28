# Registered tests: pp

**Scope:** test/registered/pp · **Tracked files:** 4 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/pp/test_pp_gemma4.py :L25-L49](../../../../OSS/sglang/test/registered/pp/test_pp_gemma4.py#L25-L49) | .py | defines: TestGemma4PPAccuracy, TestGemma4PLEPPAccuracy |
| [test/registered/pp/test_pp_parallel_compat.py :L21-L45](../../../../OSS/sglang/test/registered/pp/test_pp_parallel_compat.py#L21-L45) | .py | defines: _Qwen3MoePPCompatMixin, TestQwen3MoePPxCP, TestQwen3MoePPxDP |
| [test/registered/pp/test_pp_single_node.py :L38-L62](../../../../OSS/sglang/test/registered/pp/test_pp_single_node.py#L38-L62) | .py | doc: Usage: defines: TestPPAccuracy, TestDPAttentionDP2PP2, TestPPMixedChunk, TestFixedBugs |
| [test/registered/pp/test_pp_single_node_extra.py :L34-L58](../../../../OSS/sglang/test/registered/pp/test_pp_single_node_extra.py#L34-L58) | .py | doc: Usage: defines: TestQwenVLPPAccuracy, TestQwenPPTieWeightsAccuracy, TestQwenMoePPAccuracy |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
