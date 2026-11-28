# Manual tests: hicache

**Scope:** test/manual/hicache · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/hicache/test_disaggregation_hicache.py :L20-L44](../../../../OSS/sglang/test/manual/hicache/test_disaggregation_hicache.py#L20-L44) | .py | defines: DisaggregationHiCacheBase, TestDisaggregationPrefillWithHiCache, TestDisaggregationDecodeWithHiCache |
| [test/manual/hicache/test_modelslim_hicache.py :L29-L53](../../../../OSS/sglang/test/manual/hicache/test_modelslim_hicache.py#L29-L53) | .py | doc: L2 round-trip correctness for the manual Ascend ModelSlim KV tests. defines: _tokens, _generate, ModelSlimHiCacheMixin |
| [test/manual/hicache/test_npu_kimi_k3_hicache.py :L8-L32](../../../../OSS/sglang/test/manual/hicache/test_npu_kimi_k3_hicache.py#L8-L32) | .py | defines: TestKimiK3MixedWithHiCacheL2 |
| [test/manual/hicache/test_npu_modelslim_gqa_mxfp8_hicache.py :L25-L49](../../../../OSS/sglang/test/manual/hicache/test_npu_modelslim_gqa_mxfp8_hicache.py#L25-L49) | .py | doc: Qwen3.6-27B GQA MXFP8 KV, local pinned-memory L2, TP2 without MTP. defines: TestQwenGQAMXFP8HiCache |
| [test/manual/hicache/test_npu_modelslim_mla_fp8_hicache.py :L21-L45](../../../../OSS/sglang/test/manual/hicache/test_npu_modelslim_mla_fp8_hicache.py#L21-L45) | .py | doc: DeepSeek-V3.1-Terminus MLA FP8 KV on TP8 without MTP, using ACL-registered host L2. defines: TestDeepSeekMLAFP8HiCache |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
