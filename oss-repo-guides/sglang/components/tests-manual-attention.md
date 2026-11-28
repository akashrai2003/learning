# Manual tests: attention

**Scope:** test/manual/attention · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/attention/test_fa3.py :L60-L84](../../../../OSS/sglang/test/manual/attention/test_fa3.py#L60-L84) | .py | defines: BaseFlashAttentionTest, TestFlashAttention3MLA, TestFlashAttention3SpeculativeDecode, TestFlashAttention3SpeculativeDecodeTopk, TestFlashAttention3MLASpeculativeDecode, TestFlashAt… |
| [test/manual/attention/test_flashattn_backend.py :L22-L46](../../../../OSS/sglang/test/manual/attention/test_flashattn_backend.py#L22-L46) | .py | defines: MockModelRunner, TestFlashAttentionBackend, TestUpdateDraftDecodeSetExpandMetadata |
| [test/manual/attention/test_flashattn_mla_backend.py :L19-L43](../../../../OSS/sglang/test/manual/attention/test_flashattn_mla_backend.py#L19-L43) | .py | defines: MockModelRunner, MockReqToTokenPool, TestFlashAttentionMLABackend |
| [test/manual/attention/test_local_attn.py :L20-L44](../../../../OSS/sglang/test/manual/attention/test_local_attn.py#L20-L44) | .py | defines: TestFlashAttention3LocalAttn |
| [test/manual/attention/test_prefix_chunk_info.py :L97-L121](../../../../OSS/sglang/test/manual/attention/test_prefix_chunk_info.py#L97-L121) | .py | defines: MockForwardBatch, MockReqToTokenPool, check_kv_indices, TestPrefixChunkInfo |
| [test/manual/attention/test_subblock_sage_fp8_sm120.py :L19-L43](../../../../OSS/sglang/test/manual/attention/test_subblock_sage_fp8_sm120.py#L19-L43) | .py | doc: Manual SM120 Sage correctness check against selected-block FP32 attention. defines: TestSubBlockSageFp8Sm120 |
| [test/manual/attention/test_trtllm_mla_backend.py :L72-L96](../../../../OSS/sglang/test/manual/attention/test_trtllm_mla_backend.py#L72-L96) | .py | defines: build_rotary_emb, MockModelRunner, compare_outputs, TestTRTLLMMLA |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
