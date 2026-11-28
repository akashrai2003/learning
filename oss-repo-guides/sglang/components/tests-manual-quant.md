# Manual tests: quant

**Scope:** test/manual/quant · **Tracked files:** 18 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 18 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/quant/kv_cache_scales_llama3_1_8b.json :L1-L25](../../../../OSS/sglang/test/manual/quant/kv_cache_scales_llama3_1_8b.json#L1-L25) | .json | JSON keys: model_type, kv_cache |
| [test/manual/quant/kv_cache_scales_llama3_8b.json :L1-L25](../../../../OSS/sglang/test/manual/quant/kv_cache_scales_llama3_8b.json#L1-L25) | .json | JSON keys: model_type, kv_cache |
| [test/manual/quant/kv_cache_scales_qwen2_1_5b.json :L1-L25](../../../../OSS/sglang/test/manual/quant/kv_cache_scales_qwen2_1_5b.json#L1-L25) | .json | JSON keys: model_type, kv_cache |
| [test/manual/quant/test_autoround.py :L15-L39](../../../../OSS/sglang/test/manual/quant/test_autoround.py#L15-L39) | .py | defines: TestAutoRound |
| [test/manual/quant/test_awq_archived.py :L18-L42](../../../../OSS/sglang/test/manual/quant/test_awq_archived.py#L18-L42) | .py | doc: Archived test classes split out of test/registered/e2e/quantization/test_awq.py; not in CI. defines: TestAWQMarlinFloat16 |
| [test/manual/quant/test_block_fp8.py :L31-L55](../../../../OSS/sglang/test/manual/quant/test_block_fp8.py#L31-L55) | .py | defines: native_per_token_group_quant_fp8, TestPerTokenGroupQuantFP8, native_static_quant_fp8, TestStaticQuantFP8, TestPerTensorQuantMlaFP8, TestPerTokenGroupQuantMlaDeepGemmMaskedFP8, nati… |
| [test/manual/quant/test_block_fp8_deep_gemm_blackwell.py :L14-L38](../../../../OSS/sglang/test/manual/quant/test_block_fp8_deep_gemm_blackwell.py#L14-L38) | .py | defines: ceil_div, align, per_token_group_quant_fp8, per_block_quant_fp8, ceil_to_ue8m0, per_token_group_quant_mxfp8, per_block_quant_mxfp8, native_w8a8_block_fp8_matmul … |
| [test/manual/quant/test_compressed_tensors_fp8_block_ue8m0.py :L21-L45](../../../../OSS/sglang/test/manual/quant/test_compressed_tensors_fp8_block_ue8m0.py#L21-L45) | .py | doc: Regression test for the Blackwell DeepGEMM UE8M0 weight-scale bug in the defines: TestCompressedTensorsFp8BlockUE8M0 |
| [test/manual/quant/test_custom_ops.py :L20-L44](../../../../OSS/sglang/test/manual/quant/test_custom_ops.py#L20-L44) | .py | defines: test_scaled_fp8_quant_per_tensor |
| [test/manual/quant/test_cutlass_moe.py :L15-L39](../../../../OSS/sglang/test/manual/quant/test_cutlass_moe.py#L15-L39) | .py | defines: calc_diff, get_model_config, to_fp8, run_test, main |
| [test/manual/quant/test_cutlass_w16a16_moe.py :L25-L49](../../../../OSS/sglang/test/manual/quant/test_cutlass_w16a16_moe.py#L25-L49) | .py | defines: torch_moe_reference, test_flashinfer_bf16_cutlass_moe |
| [test/manual/quant/test_cutlass_w4a8_moe.py :L12-L36](../../../../OSS/sglang/test/manual/quant/test_cutlass_w4a8_moe.py#L12-L36) | .py | defines: pack_int4_values_to_int8, pack_interleave, test_cutlass_w4a8_moe, cutlass_moe, ref |
| [test/manual/quant/test_deepseek_v32_fp4_4gpu.py :L19-L43](../../../../OSS/sglang/test/manual/quant/test_deepseek_v32_fp4_4gpu.py#L19-L43) | .py | defines: TestDeepseekV32FP4DP, TestDeepseekV32FP4TP |
| [test/manual/quant/test_deepseek_v3_fp4_4gpu_trtllm.py :L25-L49](../../../../OSS/sglang/test/manual/quant/test_deepseek_v3_fp4_4gpu_trtllm.py#L25-L49) | .py | doc: DeepSeek-V3 FP4 4-GPU test, TRTLLM variant. defines: TestDeepseekV3FP4 |
| [test/manual/quant/test_eval_fp8_accuracy.py :L17-L41](../../../../OSS/sglang/test/manual/quant/test_eval_fp8_accuracy.py#L17-L41) | .py | defines: TestEvalFP8Accuracy, TestEvalFP8DynamicQuantAccuracy |
| [test/manual/quant/test_fp8_kvcache.py :L18-L42](../../../../OSS/sglang/test/manual/quant/test_fp8_kvcache.py#L18-L42) | .py | defines: TestFp8KvcacheBase, TestFp8KvcacheLlama, TestFp8KvcacheQwen |
| [test/manual/quant/test_nvfp4_gemm_archived.py :L24-L48](../../../../OSS/sglang/test/manual/quant/test_nvfp4_gemm_archived.py#L24-L48) | .py | doc: Archived test classes split out of test/registered/quant/test_nvfp4_gemm.py. defines: FP4GemmBase, TestFP4GemmAuto |
| [test/manual/quant/test_quantization.py :L28-L52](../../../../OSS/sglang/test/manual/quant/test_quantization.py#L28-L52) | .py | defines: parse_models, popen_launch_server_wrapper, check_model_scores, TestNightlyGsm8KEval |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
