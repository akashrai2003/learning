# Manual tests: mla

**Scope:** test/manual/mla · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/mla/test_flashmla_archived.py :L29-L53](../../../../OSS/sglang/test/manual/mla/test_flashmla_archived.py#L29-L53) | .py | doc: Archived test classes split out of test/registered/mla/test_flashmla.py. defines: TestFlashMLAAttnBackend |
| [test/manual/mla/test_mla.py :L15-L39](../../../../OSS/sglang/test/manual/mla/test_mla.py#L15-L39) | .py | defines: TestMLA |
| [test/manual/mla/test_mla_deepseek_v3.py :L18-L42](../../../../OSS/sglang/test/manual/mla/test_mla_deepseek_v3.py#L18-L42) | .py | defines: TestMLADeepseekV3, TestMLADeepseekV3DisableFusedFunc, TestMLADeepseekV3Fa3Fp8Kvcache, TestDeepseekV3MTP |
| [test/manual/mla/test_mla_flashinfer_archived.py :L24-L48](../../../../OSS/sglang/test/manual/mla/test_mla_flashinfer_archived.py#L24-L48) | .py | doc: Archived test classes split out of test/registered/mla/test_mla_flashinfer.py. defines: TestFlashinferMLA |
| [test/manual/mla/test_mla_int8_deepseek_v3_archived.py :L25-L49](../../../../OSS/sglang/test/manual/mla/test_mla_int8_deepseek_v3_archived.py#L25-L49) | .py | doc: Archived test classes split out of test/registered/mla/test_mla_int8_deepseek_v3.py. defines: TestMLADeepseekV3ChannelInt8, TestMLADeepseekV3BlockInt8 |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
