# Manual tests: 4-gpu-models

**Scope:** test/manual/4-gpu-models · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/4-gpu-models/test_qwen35_fp4_triton.py :L17-L41](../../../../OSS/sglang/test/manual/4-gpu-models/test_qwen35_fp4_triton.py#L17-L41) | .py | defines: TestQwen35FP4 |
| [test/manual/4-gpu-models/test_qwen35_models_archived.py :L33-L57](../../../../OSS/sglang/test/manual/4-gpu-models/test_qwen35_models_archived.py#L33-L57) | .py | doc: Archived test classes split out of test/registered/4-gpu-models/test_qwen35_models.py. defines: TestQwen35FP4, TestQwen35FP4MTP |
| [test/manual/4-gpu-models/test_qwen3_next_models.py :L11-L35](../../../../OSS/sglang/test/manual/4-gpu-models/test_qwen3_next_models.py#L11-L35) | .py | defines: TestQwen3Next, TestQwen3NextLazyExtraBuffer |
| [test/manual/4-gpu-models/test_qwen3_next_models_mtp_archived.py :L18-L42](../../../../OSS/sglang/test/manual/4-gpu-models/test_qwen3_next_models_mtp_archived.py#L18-L42) | .py | doc: Archived test classes split out of test/registered/e2e/models/test_qwen3_next_models_mtp.py. defines: TestQwen3NextMTP, TestQwen3NextMTPV2, TestQwen3NextMTPLazyPoolFull |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
