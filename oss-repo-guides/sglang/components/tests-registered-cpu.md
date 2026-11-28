# Registered tests: cpu

**Scope:** test/registered/cpu · **Tracked files:** 45 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 45 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/cpu/arm64/test_moe.py :L30-L54](../../../../OSS/sglang/test/registered/cpu/arm64/test_moe.py#L30-L54) | .py | doc: Arm64 MoE test. defines: TestFusedExpertsInt8 |
| [test/registered/cpu/quant/test_autoround.py :L23-L47](../../../../OSS/sglang/test/registered/cpu/quant/test_autoround.py#L23-L47) | .py | doc: CPU accuracy test for AutoRound INT4 checkpoints in both packing formats defines: TestAutoRoundCPUConfig, TestAutoRoundCPU |
| [test/registered/cpu/test_activation.py :L21-L45](../../../../OSS/sglang/test/registered/cpu/test_activation.py#L21-L45) | .py | defines: _assert_close, test_activation, test_fused_sigmoid_mul |
| [test/registered/cpu/test_binding.py :L25-L49](../../../../OSS/sglang/test/registered/cpu/test_binding.py#L25-L49) | .py | defines: TestBinding, TestCPUTopology, TestInitThreadsBinding |
| [test/registered/cpu/test_bmm.py :L19-L43](../../../../OSS/sglang/test/registered/cpu/test_bmm.py#L19-L43) | .py | defines: Mod, TestBmm |
| [test/registered/cpu/test_causal_conv1d.py :L24-L48](../../../../OSS/sglang/test/registered/cpu/test_causal_conv1d.py#L24-L48) | .py | defines: causal_conv1d_ref, causal_conv1d_update_ref, TestCausalConv1d |
| [test/registered/cpu/test_comm.py :L21-L45](../../../../OSS/sglang/test/registered/cpu/test_comm.py#L21-L45) | .py | defines: run_distributed_test, all_reduce_fn, shared_memory_cleanup_fn, all_gather_fn, all_gather_into_tensor_fn, reduce_scatter_tensor_fn, init_group, group_all_reduce_fn … |
| [test/registered/cpu/test_conv3d_embed.py :L17-L41](../../../../OSS/sglang/test/registered/cpu/test_conv3d_embed.py#L17-L41) | .py | defines: TestConv3dEmbed |
| [test/registered/cpu/test_cpu_graph.py :L59-L83](../../../../OSS/sglang/test/registered/cpu/test_cpu_graph.py#L59-L83) | .py | doc: Usage: defines: _make_cpu_graph_runner, _make_cpu_prefill_forward_batch, _MiniTransformerBlock, TestCPUGraph |
| [test/registered/cpu/test_decode.py :L16-L40](../../../../OSS/sglang/test/registered/cpu/test_decode.py#L16-L40) | .py | defines: TestDecodeAttention |
| [test/registered/cpu/test_deepseek_coder_v2_lite.py :L26-L50](../../../../OSS/sglang/test/registered/cpu/test_deepseek_coder_v2_lite.py#L26-L50) | .py | doc: Nightly accuracy + performance test for DeepSeek-Coder-V2-Lite-Instruct on CPU. defines: TestDeepSeekCoderV2LiteXeon |
| [test/registered/cpu/test_diffusion_amx.py :L30-L54](../../../../OSS/sglang/test/registered/cpu/test_diffusion_amx.py#L30-L54) | .py | defines: TestCpuAttentionBackendSelection, TestAMXAttentionBatch, TestQwenImagePackedAddedQKV |
| [test/registered/cpu/test_extend.py :L15-L39](../../../../OSS/sglang/test/registered/cpu/test_extend.py#L15-L39) | .py | defines: TestExtendAttention |
| [test/registered/cpu/test_flash_attn.py :L18-L42](../../../../OSS/sglang/test/registered/cpu/test_flash_attn.py#L18-L42) | .py | defines: flash_attn_varlen_ref, flash_attn_non_varlen_ref, TestFlashAttn |
| [test/registered/cpu/test_gemm.py :L26-L50](../../../../OSS/sglang/test/registered/cpu/test_gemm.py#L26-L50) | .py | defines: Mod, TestGemm |
| [test/registered/cpu/test_gemma4_26b.py :L29-L53](../../../../OSS/sglang/test/registered/cpu/test_gemma4_26b.py#L29-L53) | .py | doc: Nightly accuracy + performance test for Google Gemma-4-26B-A4B-it on CPU. defines: TestGemma4_26BCPU |
| [test/registered/cpu/test_gpt_oss_20b.py :L27-L51](../../../../OSS/sglang/test/registered/cpu/test_gpt_oss_20b.py#L27-L51) | .py | doc: Nightly accuracy + performance test for openai/gpt-oss-20b on CPU. defines: TestGPTOSS20BXeon |
| [test/registered/cpu/test_intel_amx_attention_backend_a.py :L24-L48](../../../../OSS/sglang/test/registered/cpu/test_intel_amx_attention_backend_a.py#L24-L48) | .py | defines: TestIntelAMXAttnBackend, TestDPAttention |
| [test/registered/cpu/test_intel_amx_attention_backend_b.py :L21-L38](../../../../OSS/sglang/test/registered/cpu/test_intel_amx_attention_backend_b.py#L21-L38) | .py | doc: For intel_amx attention backend FP8 tests defines: TestIntelAMXAttnBackendQuant |
| [test/registered/cpu/test_intel_amx_attention_backend_c.py :L20-L44](../../../../OSS/sglang/test/registered/cpu/test_intel_amx_attention_backend_c.py#L20-L44) | .py | doc: For intel_amx attention backend w8a8 tests defines: TestIntelAMXAttnBackendQuant |
| [test/registered/cpu/test_llama31_8b.py :L25-L49](../../../../OSS/sglang/test/registered/cpu/test_llama31_8b.py#L25-L49) | .py | doc: Nightly accuracy + performance test for Llama-3.1-8B-Instruct on CPU. defines: TestLlama31_8BXeon |
| [test/registered/cpu/test_llama31_8b_w8a8.py :L26-L50](../../../../OSS/sglang/test/registered/cpu/test_llama31_8b_w8a8.py#L26-L50) | .py | doc: Nightly accuracy + performance test for RedHatAI Llama-3.1-8B-Instruct w8a8 on CPU. defines: TestLlama31_8BW8A8Xeon |
| [test/registered/cpu/test_mamba.py :L23-L47](../../../../OSS/sglang/test/registered/cpu/test_mamba.py#L23-L47) | .py | defines: l2norm, torch_chunk_gated_delta_rule, chunk_gated_delta_rule_update, torch_recurrent_gated_delta_rule, sigmoid_gating_delta_rule_update, torch_gdn_gating, test_chunk_gated_delta_ru… |
| [test/registered/cpu/test_mla.py :L16-L40](../../../../OSS/sglang/test/registered/cpu/test_mla.py#L16-L40) | .py | defines: TestMLA |
| [test/registered/cpu/test_moe.py :L40-L64](../../../../OSS/sglang/test/registered/cpu/test_moe.py#L40-L64) | .py | defines: run_fused_experts, make_routing, make_bf16_weights, make_int8_weights, make_fp8_weights, make_mxfp4_weights, TestFusedExperts |
| [test/registered/cpu/test_norm.py :L21-L45](../../../../OSS/sglang/test/registered/cpu/test_norm.py#L21-L45) | .py | defines: TestNorm, TestFusedRMSNormGated, TestFusedQKRMSNorm, TestLayerNorm, TestFusedQKGemmaRMSNorm, TestFusedQKNorm |
| [test/registered/cpu/test_phi4_reasoning.py :L26-L50](../../../../OSS/sglang/test/registered/cpu/test_phi4_reasoning.py#L26-L50) | .py | doc: Nightly accuracy + performance test for Microsoft Phi-4-reasoning on CPU. defines: TestPhi4ReasoningCPU |
| [test/registered/cpu/test_qkv_proj_with_rope.py :L36-L60](../../../../OSS/sglang/test/registered/cpu/test_qkv_proj_with_rope.py#L36-L60) | .py | defines: layernorm, rotary_emb, native_torch, native_torch_int8, TestQKVProjWithROPE |
| [test/registered/cpu/test_quant_ops.py :L40-L64](../../../../OSS/sglang/test/registered/cpu/test_quant_ops.py#L40-L64) | .py | defines: _dequant_fp8, _ue8m0_to_float, _ref_quant_fp8, _reference_w8a8_int8_linear, _requantize_tensor_scale_int8, TestCPUFp8QuantOps, TestCPUInt8QuantOps, _ct_config … |
| [test/registered/cpu/test_qwen3.py :L17-L41](../../../../OSS/sglang/test/registered/cpu/test_qwen3.py#L17-L41) | .py | defines: fix_query_key_value_ordering_reshape_cat, fix_query_key_value_ordering_reshape_cat_contiguous, test_fused_input_proj, test_fused_qkvzba_split_reshape_cat, test_fused_qkvzba_split_r… |
| [test/registered/cpu/test_qwen35_35b_a3b_gptq_int4.py :L27-L51](../../../../OSS/sglang/test/registered/cpu/test_qwen35_35b_a3b_gptq_int4.py#L27-L51) | .py | doc: Nightly accuracy + performance test for Qwen/Qwen3.5-35B-A3B-GPTQ-Int4 on CPU. defines: TestQwen35_35BXeon |
| [test/registered/cpu/test_qwen35_35b_fp8.py :L27-L51](../../../../OSS/sglang/test/registered/cpu/test_qwen35_35b_fp8.py#L27-L51) | .py | doc: Nightly accuracy + performance test for Qwen3.5-35B-A3B-FP8 on CPU. defines: TestQwen35_35BFP8Xeon |
| [test/registered/cpu/test_qwen35_4b_w8a8.py :L26-L50](../../../../OSS/sglang/test/registered/cpu/test_qwen35_4b_w8a8.py#L26-L50) | .py | doc: Nightly accuracy + performance test for RedHatAI Qwen3.5-4B w8a8 on CPU. defines: TestQwen35_4BW8A8Xeon |
| [test/registered/cpu/test_qwen3_1b7_fp8.py :L25-L49](../../../../OSS/sglang/test/registered/cpu/test_qwen3_1b7_fp8.py#L25-L49) | .py | doc: Nightly accuracy + performance test for Qwen3-1.7B-FP8 on CPU. defines: TestQwen3_1B7FP8Xeon |
| [test/registered/cpu/test_rank_consensus_checker.py :L35-L59](../../../../OSS/sglang/test/registered/cpu/test_rank_consensus_checker.py#L35-L59) | .py | defines: run_distributed_test, _DummyClass, _MethodHost, RankConsensusCheckerTestCase, TestAssertSame, TestRankConsensusDecorator |
| [test/registered/cpu/test_request_decompression.py :L18-L42](../../../../OSS/sglang/test/registered/cpu/test_request_decompression.py#L18-L42) | .py | defines: _drive, TestRequestDecompressionMiddleware |
| [test/registered/cpu/test_request_headers.py :L14-L38](../../../../OSS/sglang/test/registered/cpu/test_request_headers.py#L14-L38) | .py | defines: _obj, TestApplyRoutingHeaders |
| [test/registered/cpu/test_rope.py :L29-L53](../../../../OSS/sglang/test/registered/cpu/test_rope.py#L29-L53) | .py | defines: TestROPE |
| [test/registered/cpu/test_sampling.py :L14-L38](../../../../OSS/sglang/test/registered/cpu/test_sampling.py#L14-L38) | .py | defines: test_murmur_hash32_cpu_known_values, test_murmur_hash32_cpu_shape_and_dtype |
| [test/registered/cpu/test_server_args_backend.py :L18-L42](../../../../OSS/sglang/test/registered/cpu/test_server_args_backend.py#L18-L42) | .py | defines: TestServerArgsCPUBackend, TestServerArgsIBDeviceValidation |
| [test/registered/cpu/test_shared_expert.py :L28-L52](../../../../OSS/sglang/test/registered/cpu/test_shared_expert.py#L28-L52) | .py | defines: TestSharedExpert |
| [test/registered/cpu/test_spec_kernels.py :L16-L40](../../../../OSS/sglang/test/registered/cpu/test_spec_kernels.py#L16-L40) | .py | defines: _topk1_chain_inputs, _gen_draft_tree, _ref_build_tree, _run_build_tree_kernel, _ref_verify_tree_greedy, TestVerifyTreeGreedy, TestBuildTreeKernelEfficient, TestReconstructIndicesFr… |
| [test/registered/cpu/test_store_cache.py :L26-L50](../../../../OSS/sglang/test/registered/cpu/test_store_cache.py#L26-L50) | .py | defines: _store_cache_cpu, _random_tensor, test_store_cache, test_store_cache_int32_indices, test_mha_fp8_e4m3_pool_decode_numerics |
| [test/registered/cpu/test_subblock_sparse_attention.py :L61-L85](../../../../OSS/sglang/test/registered/cpu/test_subblock_sparse_attention.py#L61-L85) | .py | defines: TestSubBlockSageFp8PlanAdapter, TestSubBlockSageFp8DependencyLoader, TestSubBlockSparseAttentionDispatch, TestSubBlockSparseAttentionModalities |
| [test/registered/cpu/test_topk.py :L23-L47](../../../../OSS/sglang/test/registered/cpu/test_topk.py#L23-L47) | .py | defines: TestGroupedTopK, TestBiasedGroupedTopK, TestBiasedTopK, TestTopK, TestCustomTopK |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
