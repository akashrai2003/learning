# Manual tests: distributed

**Scope:** test/manual/distributed · **Tracked files:** 2 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/distributed/test_dp_attention_archived.py :L29-L53](../../../../OSS/sglang/test/manual/distributed/test_dp_attention_archived.py#L29-L53) | .py | doc: Archived test classes split out of test/registered/distributed/test_dp_attention.py. defines: TestDPAttentionDP2TP2DeepseekV3MTP |
| [test/manual/distributed/test_dp_attention_large.py :L28-L52](../../../../OSS/sglang/test/manual/distributed/test_dp_attention_large.py#L28-L52) | .py | defines: TestDPAttentionDP2TP4, TestDPAttentionDP2TP2DeepseekV3MTP, TestDPAttentionDP2TP4VLM |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
