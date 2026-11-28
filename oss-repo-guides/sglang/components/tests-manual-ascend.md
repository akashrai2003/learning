# Manual tests: ascend

**Scope:** test/manual/ascend · **Tracked files:** 24 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 24 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/ascend/llm_models/test_npu_deepseek_v3_modelslim_mla_fp8.py :L16-L40](../../../../OSS/sglang/test/manual/ascend/llm_models/test_npu_deepseek_v3_modelslim_mla_fp8.py#L16-L40) | .py | doc: Run the ordinary MLA C8 model on eight A5 NPUs, without MTP or DeepEP. defines: TestDeepSeekV3ModelSlimMLAFP8 |
| [test/manual/ascend/llm_models/test_npu_gemma_4_26b_a4b_it_llm.py :L8-L31](../../../../OSS/sglang/test/manual/ascend/llm_models/test_npu_gemma_4_26b_a4b_it_llm.py#L8-L31) | .py | defines: TestGemma426BA4BIt |
| [test/manual/ascend/llm_models/test_npu_gemma_4_31b_llm.py :L8-L31](../../../../OSS/sglang/test/manual/ascend/llm_models/test_npu_gemma_4_31b_llm.py#L8-L31) | .py | defines: TestGemma431B |
| [test/manual/ascend/llm_models/test_npu_gemma_4_e2b_llm.py :L8-L31](../../../../OSS/sglang/test/manual/ascend/llm_models/test_npu_gemma_4_e2b_llm.py#L8-L31) | .py | defines: TestGemma4E2B |
| [test/manual/ascend/llm_models/test_npu_gemma_4_e4b_llm.py :L8-L31](../../../../OSS/sglang/test/manual/ascend/llm_models/test_npu_gemma_4_e4b_llm.py#L8-L31) | .py | defines: TestGemma4E4B |
| [test/manual/ascend/llm_models/test_npu_glm_5_1_w4a8_draft_prefetch.py :L9-L33](../../../../OSS/sglang/test/manual/ascend/llm_models/test_npu_glm_5_1_w4a8_draft_prefetch.py#L9-L33) | .py | defines: TestGLM51W4A8GraphWithDraftPrefetch |
| [test/manual/ascend/llm_models/test_npu_kimi_k3_modelslim_mla_fp8.py :L35-L59](../../../../OSS/sglang/test/manual/ascend/llm_models/test_npu_kimi_k3_modelslim_mla_fp8.py#L35-L59) | .py | doc: Kimi K3 C8 GPQA on two hosts with eight A5 NPUs each, without DSpark. defines: TestKimiK3ModelSlimMLAFP8 |
| [test/manual/ascend/llm_models/test_npu_mimo_v2_5_pro_fp4_dflash.py :L11-L35](../../../../OSS/sglang/test/manual/ascend/llm_models/test_npu_mimo_v2_5_pro_fp4_dflash.py#L11-L35) | .py | defines: TestMiMoV25ProFP4GraphWithDFlash |
| [test/manual/ascend/llm_models/test_npu_mimo_v2_5_w8a8.py :L8-L32](../../../../OSS/sglang/test/manual/ascend/llm_models/test_npu_mimo_v2_5_w8a8.py#L8-L32) | .py | defines: TestMiMoV25W8A8GraphWithMTP |
| [test/manual/ascend/llm_models/test_npu_mimo_v2_flash.py :L8-L32](../../../../OSS/sglang/test/manual/ascend/llm_models/test_npu_mimo_v2_flash.py#L8-L32) | .py | defines: TestMiMoV2FlashGraphWithMTP |
| [test/manual/ascend/llm_models/test_npu_qwen3_6_27b_modelslim_mxfp8_kv_gpqa.py :L22-L46](../../../../OSS/sglang/test/manual/ascend/llm_models/test_npu_qwen3_6_27b_modelslim_mxfp8_kv_gpqa.py#L22-L46) | .py | defines: TestQwen3_6_27BModelSlimMXFP8KVGPQA |
| [test/manual/ascend/test_ascend_deepseek_mtp.py :L23-L47](../../../../OSS/sglang/test/manual/ascend/test_ascend_deepseek_mtp.py#L23-L47) | .py | defines: TestAscendDeepSeekMTP |
| [test/manual/ascend/test_ascend_vocab_mask.py :L9-L33](../../../../OSS/sglang/test/manual/ascend/test_ascend_vocab_mask.py#L9-L33) | .py | defines: _pack_mask, _apply_ref_cpu, test_mask_blocks_disallowed_token_on_npu, test_npu_path_matches_reference_random |
| [test/manual/ascend/test_ascend_w8a8_quantization.py :L32-L56](../../../../OSS/sglang/test/manual/ascend/test_ascend_w8a8_quantization.py#L32-L56) | .py | doc: Usage: defines: TestAscendW8A8 |
| [test/manual/ascend/test_llguidance_npu_mask.py :L35-L59](../../../../OSS/sglang/test/manual/ascend/test_llguidance_npu_mask.py#L35-L59) | .py | doc: NPU device-branch tests for llguidance backend's bitmask application path. defines: _pack_mask, _apply_ref_cpu, _FakeNpuOps, _install_npu_mock |
| [test/manual/ascend/test_mindspore_models.py :L19-L43](../../../../OSS/sglang/test/manual/ascend/test_mindspore_models.py#L19-L43) | .py | doc: Usage: defines: TestMindSporeQwen3 |
| [test/manual/ascend/test_npu_kv_checksum.py :L18-L42](../../../../OSS/sglang/test/manual/ascend/test_npu_kv_checksum.py#L18-L42) | .py | doc: NPU PD checksum integration checks for page mapping and kernel dispatch. defines: reference, TestNPUKvChecksum |
| [test/manual/ascend/test_npu_pd_kv_checksum.py :L89-L113](../../../../OSS/sglang/test/manual/ascend/test_npu_pd_kv_checksum.py#L89-L113) | .py | doc: PD KV checksum (--disaggregation-enable-kv-checksum) end to end on NPU. defines: _NpuPdKvChecksumBase, TestNpuPdKvChecksum, TestNpuPdKvChecksumMatrix |
| [test/manual/ascend/test_npu_piecewise_graph_prefill.py :L17-L41](../../../../OSS/sglang/test/manual/ascend/test_npu_piecewise_graph_prefill.py#L17-L41) | .py | defines: TestPiecewiseGraphPrefillCorrectness, TestPiecewiseGraphPrefillBenchmark |
| [test/manual/ascend/test_npu_prefill_cp_backend.py :L48-L72](../../../../OSS/sglang/test/manual/ascend/test_npu_prefill_cp_backend.py#L48-L72) | .py | doc: Unit tests for the NPU prefill context parallel paths in defines: _RecordingPool, _RecordingStrategy, _cp_batch, _attn_layer, _fia_layer, TestCPKVWrite, TestDoCpAttnFia |
| [test/manual/ascend/vlm_models/test_npu_gemma_4_26b_a4b_it.py :L7-L22](../../../../OSS/sglang/test/manual/ascend/vlm_models/test_npu_gemma_4_26b_a4b_it.py#L7-L22) | .py | defines: TestGemma426BA4BIt |
| [test/manual/ascend/vlm_models/test_npu_gemma_4_31b.py :L7-L22](../../../../OSS/sglang/test/manual/ascend/vlm_models/test_npu_gemma_4_31b.py#L7-L22) | .py | defines: TestGemma431B |
| [test/manual/ascend/vlm_models/test_npu_gemma_4_e2b.py :L7-L22](../../../../OSS/sglang/test/manual/ascend/vlm_models/test_npu_gemma_4_e2b.py#L7-L22) | .py | defines: TestGemma4E2B |
| [test/manual/ascend/vlm_models/test_npu_gemma_4_e4b.py :L7-L22](../../../../OSS/sglang/test/manual/ascend/vlm_models/test_npu_gemma_4_e4b.py#L7-L22) | .py | defines: TestGemma4E4B |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
