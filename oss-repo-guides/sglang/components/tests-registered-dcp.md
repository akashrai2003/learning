# Registered tests: dcp

**Scope:** test/registered/dcp · **Tracked files:** 11 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/dcp/test_dcp_extend_gather_plan.py :L76-L100](../../../../OSS/sglang/test/registered/dcp/test_dcp_extend_gather_plan.py#L76-L100) | .py | doc: CPU unit test for the NPU DCP extend-gather plan. defines: _owned, _combinations, _gather, TestDcpExtendGatherPlan, TestDcpLocalChunkOffsetsAtInterleaveOne, TestDcpLocalPrefixRows, Tes… |
| [test/registered/dcp/test_dcp_layout_unit.py :L50-L74](../../../../OSS/sglang/test/registered/dcp/test_dcp_layout_unit.py#L50-L74) | .py | doc: CPU unit test for the decode-context-parallel (DCP) per-rank KV-length math. defines: _owner_count, TestFilterDcpLocalChunkKvIndices, _expected_interleave, _GatherOnLastRankGroup, _dcp… |
| [test/registered/dcp/test_dsa_dcp_attention.py :L23-L47](../../../../OSS/sglang/test/registered/dcp/test_dsa_dcp_attention.py#L23-L47) | .py | defines: _reference_page_table, _sparse_attention, TestDsaDcpAttention |
| [test/registered/dcp/test_dsv31_dcp8_gsm8k.py :L110-L134](../../../../OSS/sglang/test/registered/dcp/test_dsv31_dcp8_gsm8k.py#L110-L134) | .py | doc: DCP (Decode Context Parallelism) correctness tests for DeepSeek-V3.1. defines: _get_max_total_num_tokens, TestDSV31DCP8TP8GSM8K, TestDSV31DCP8LogprobParity, TestDSV31DCP4TP8GSM8K |
| [test/registered/dcp/test_glm52_dcp4_hicache_amd.py :L35-L59](../../../../OSS/sglang/test/registered/dcp/test_glm52_dcp4_hicache_amd.py#L35-L59) | .py | defines: TestGLM52MXFP4DCP4MTPHiCache, TestGLM52MXFP4DCP4MTPHiCacheEvicted |
| [test/registered/dcp/test_glm53_dcp2.py :L13-L22](../../../../OSS/sglang/test/registered/dcp/test_glm53_dcp2.py#L13-L22) | .py | defines: TestGLM53NVFP4DCP2MTP |
| [test/registered/dcp/test_kimi_linear_dcp4.py :L29-L53](../../../../OSS/sglang/test/registered/dcp/test_kimi_linear_dcp4.py#L29-L53) | .py | doc: Four-Blackwell acceptance coverage for Kimi Linear CuteDSL MLA DCP. defines: _has_four_blackwell_gpus, TestKimiLinearDCP4 |
| [test/registered/dcp/test_kimi_linear_dcp_dspark4.py :L34-L58](../../../../OSS/sglang/test/registered/dcp/test_kimi_linear_dcp_dspark4.py#L34-L58) | .py | doc: Four-Blackwell Kimi Linear CuteDSL MLA DCP + DSpark static acceptance test. defines: _has_four_blackwell_gpus, _write_dummy_qwen3_dspark_draft, _wait_for_port_release, TestKimiLinearDC… |
| [test/registered/dcp/test_qwen3p5_triton_dcp.py :L32-L56](../../../../OSS/sglang/test/registered/dcp/test_qwen3p5_triton_dcp.py#L32-L56) | .py | defines: TestQwen35TritonDCPGsm8k |
| [test/registered/dcp/test_reduce_scatter_along_dim.py :L53-L77](../../../../OSS/sglang/test/registered/dcp/test_reduce_scatter_along_dim.py#L53-L77) | .py | doc: Correctness test for ``GroupCoordinator.reduce_scatter_along_dim``. defines: _dims_for_shape, multiprocess_test, multiprocess_main, test_reduce_scatter_along_dim, init_distributed, _re… |
| [test/registered/dcp/test_trtllm_mla_family_dcp_metadata.py :L36-L60](../../../../OSS/sglang/test/registered/dcp/test_trtllm_mla_family_dcp_metadata.py#L36-L60) | .py | doc: DCP cuda-graph metadata for the trtllm_mla backend family. defines: _routed, _RealVerifyPath, _make_backend, _apply, _DCPMetadataTests, TestTRTLLMMLADCPMetadata, TestCuteDslMLADCPMetad… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
