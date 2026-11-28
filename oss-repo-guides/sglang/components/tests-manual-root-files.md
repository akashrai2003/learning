# Manual tests: root-files

**Scope:** test/manual/root-files · **Tracked files:** 52 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 52 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/test_aiter_paged_kv_view.py :L24-L48](../../../../OSS/sglang/test/manual/test_aiter_paged_kv_view.py#L24-L48) | .py | doc: Unit test for the aiter paged-prefill KV view conversion. defines: TestAiterPagedKVView, TestPagedPrefillAsmSupportsGqa |
| [test/manual/test_aiter_unified_draft_extend_env.py :L22-L40](../../../../OSS/sglang/test/manual/test_aiter_unified_draft_extend_env.py#L22-L40) | .py | doc: Unit test for the aiter NEXTN spec-decode draft_extend routing flag. defines: TestAiterUnifiedDraftExtendEnv |
| [test/manual/test_async_dynamic_batch_tokenizer.py :L20-L44](../../../../OSS/sglang/test/manual/test_async_dynamic_batch_tokenizer.py#L20-L44) | .py | doc: Unit tests for AsyncDynamicbatchTokenizer. defines: TestAsyncDynamicbatchTokenizer |
| [test/manual/test_config_integration.py :L18-L42](../../../../OSS/sglang/test/manual/test_config_integration.py#L18-L42) | .py | doc: Test script to verify SGLang config file integration. defines: merger, test_server_args_config_parser, test_server_args_integration, test_cli_override, test_error_handling |
| [test/manual/test_create_custom_4d_mask.py :L47-L71](../../../../OSS/sglang/test/manual/test_create_custom_4d_mask.py#L47-L71) | .py | doc: Unit tests for _create_custom_4d_mask (commit a475156d). defines: _create_custom_4d_mask_reference, _create_custom_4d_mask_new, _make_token_type_ids, _make_random_token_type_ids, _benc… |
| [test/manual/test_cross_node_scheduler_info_sync.py :L44-L68](../../../../OSS/sglang/test/manual/test_cross_node_scheduler_info_sync.py#L44-L68) | .py | doc: Test cross-node scheduler_infos synchronization for remote weight loading. defines: TestCase, get_local_ip, launch_node, test_api, main |
| [test/manual/test_crusoe_backend.py :L27-L51](../../../../OSS/sglang/test/manual/test_crusoe_backend.py#L27-L51) | .py | doc: Manual tests for the Crusoe managed inference backend. defines: TestCrusoeBackend, TestCrusoeBackendInit |
| [test/manual/test_custom_allreduce.py :L24-L48](../../../../OSS/sglang/test/manual/test_custom_allreduce.py#L24-L48) | .py | defines: get_open_port, multi_process_parallel, TestCustomAllReduce |
| [test/manual/test_deepseek_chat_templates.py :L15-L39](../../../../OSS/sglang/test/manual/test_deepseek_chat_templates.py#L15-L39) | .py | doc: Unit tests for DeepSeek chat template tool call handling. defines: TestDeepSeekChatTemplateToolCalls |
| [test/manual/test_deepseek_v31.py :L11-L35](../../../../OSS/sglang/test/manual/test_deepseek_v31.py#L11-L35) | .py | defines: TestDeepseekV31 |
| [test/manual/test_dsa_alias_cli_registry_env.py :L11-L35](../../../../OSS/sglang/test/manual/test_dsa_alias_cli_registry_env.py#L11-L35) | .py | doc: DSA canonical CLI flags, env vars, and the attention registry key. defines: TestDSAChoicesAndFields, TestCLICanonicalFlags, TestAttentionRegistry, TestEnvVarAliases |
| [test/manual/test_dsv41_ragged_prefill.py :L14-L38](../../../../OSS/sglang/test/manual/test_dsv41_ragged_prefill.py#L14-L38) | .py | doc: Standalone CUDA regression for ragged sparse-prefill history gathering. defines: make_cache, rectangular_gather, TestRaggedPrefill |
| [test/manual/test_expert_distribution.py :L20-L44](../../../../OSS/sglang/test/manual/test_expert_distribution.py#L20-L44) | .py | defines: TestExpertDistribution |
| [test/manual/test_expert_location_updater.py :L19-L43](../../../../OSS/sglang/test/manual/test_expert_location_updater.py#L19-L43) | .py | defines: _TestInfo, TestExpertLocationUpdater, _run_subprocess, _execute_test |
| [test/manual/test_fim_completion.py :L15-L39](../../../../OSS/sglang/test/manual/test_fim_completion.py#L15-L39) | .py | defines: TestFimCompletion |
| [test/manual/test_forward_pass_metrics.py :L16-L40](../../../../OSS/sglang/test/manual/test_forward_pass_metrics.py#L16-L40) | .py | doc: Manual test for Forward Pass Metrics (FPM) ZMQ PUB/SUB path. defines: test_schema_roundtrip, test_zmq_pub_sub, test_heartbeat |
| [test/manual/test_get_weights_by_name.py :L26-L50](../../../../OSS/sglang/test/manual/test_get_weights_by_name.py#L26-L50) | .py | defines: _process_return, TestGetWeightsByName |
| [test/manual/test_gfx1151_small_m_kernels.py :L20-L44](../../../../OSS/sglang/test/manual/test_gfx1151_small_m_kernels.py#L20-L44) | .py | doc: Correctness of the gfx115x small-batch kernels against torch references. defines: _dequant, _rand_w4, _rel_err, test_w4a16_small_m_gemm, test_quantize_w4a16_roundtrip, test_w4a16_prefi… |
| [test/manual/test_glm_46_fp8.py :L11-L35](../../../../OSS/sglang/test/manual/test_glm_46_fp8.py#L11-L35) | .py | defines: TestGLM46FP8 |
| [test/manual/test_health_check.py :L11-L29](../../../../OSS/sglang/test/manual/test_health_check.py#L11-L29) | .py | defines: TestHealthCheck |
| [test/manual/test_kda_spec_integration.py :L12-L36](../../../../OSS/sglang/test/manual/test_kda_spec_integration.py#L12-L36) | .py | defines: require_running_server, test_normal_inference_no_regression, test_prefix_caching_still_works, test_batch_inference |
| [test/manual/test_kda_target_verify.py :L4-L28](../../../../OSS/sglang/test/manual/test_kda_target_verify.py#L4-L28) | .py | defines: test_kda_target_verify_equivalence, test_kda_target_verify_bf16 |
| [test/manual/test_kv_events.py :L27-L51](../../../../OSS/sglang/test/manual/test_kv_events.py#L27-L51) | .py | defines: TestKvEvents |
| [test/manual/test_logprobs.py :L99-L123](../../../../OSS/sglang/test/manual/test_logprobs.py#L99-L123) | .py | doc: Logprobs Accuracy Test for SGLang defines: generate_baseline, TestLogprobsDense, main |
| [test/manual/test_mla_tp.py :L16-L40](../../../../OSS/sglang/test/manual/test_mla_tp.py#L16-L40) | .py | defines: TestDeepseekTP2 |
| [test/manual/test_modelopt.py :L18-L42](../../../../OSS/sglang/test/manual/test_modelopt.py#L18-L42) | .py | defines: TestEvalFP8ModelOptQuantAccuracy |
| [test/manual/test_modelopt_fp8kvcache.py :L11-L29](../../../../OSS/sglang/test/manual/test_modelopt_fp8kvcache.py#L11-L29) | .py | defines: TestModelOptFp8KVCacheMethod |
| [test/manual/test_models_from_modelscope.py :L11-L35](../../../../OSS/sglang/test/manual/test_models_from_modelscope.py#L11-L35) | .py | defines: TestDownloadFromModelScope |
| [test/manual/test_moe_quant_once.py :L49-L73](../../../../OSS/sglang/test/manual/test_moe_quant_once.py#L49-L73) | .py | doc: Standalone GPU test for SGLANG_OPT_MOE_QUANT_ONCE (quantize the MoE input defines: _report, _quant_weight_blockwise, _check_quant_equivalence, _check_shared_consumer, _check_shared_con… |
| [test/manual/test_quick_allreduce.py :L32-L56](../../../../OSS/sglang/test/manual/test_quick_allreduce.py#L32-L56) | .py | defines: get_open_port, multi_process_parallel, TestQuickAllReduce, qr_variable_input, qr_graph_replay, TestQuickreduceGraphReplay, TestQuickreduceVariableInput |
| [test/manual/test_qwen3_235b.py :L14-L38](../../../../OSS/sglang/test/manual/test_qwen3_235b.py#L14-L38) | .py | defines: TestQwen3235BFP8 |
| [test/manual/test_ray_engine.py :L78-L102](../../../../OSS/sglang/test/manual/test_ray_engine.py#L78-L102) | .py | doc: Integration tests for RayEngine and Ray HTTP server (requires GPU + Ray). defines: _create_engine_on_pg, _cleanup, TestRayEngineOfflineTP1, TestRayEngineOfflineTP2, TestRayEngineOfflin… |
| [test/manual/test_sagemaker_server.py :L21-L45](../../../../OSS/sglang/test/manual/test_sagemaker_server.py#L21-L45) | .py | doc: python3 -m unittest test_sagemaker_server.TestSageMakerServer.test_chat_completion defines: TestSageMakerServer |
| [test/manual/test_schedule_policy.py :L17-L41](../../../../OSS/sglang/test/manual/test_schedule_policy.py#L17-L41) | .py | defines: _make_req, TestSchedulePolicy |
| [test/manual/test_srt_engine_with_quant_args.py :L7-L31](../../../../OSS/sglang/test/manual/test_srt_engine_with_quant_args.py#L7-L31) | .py | defines: TestSRTEngineWithQuantArgs |
| [test/manual/test_tokenizer_batch_encode.py :L23-L47](../../../../OSS/sglang/test/manual/test_tokenizer_batch_encode.py#L23-L47) | .py | doc: Unit tests for enable_tokenizer_batch_encode feature. defines: TestTokenizerBatchEncode |
| [test/manual/test_tokenizer_manager.py :L32-L56](../../../../OSS/sglang/test/manual/test_tokenizer_manager.py#L32-L56) | .py | doc: Unit tests for TokenizerManager helper methods. defines: TestInputFormatDetection, TestTokenizerInputPreparation, TestTokenizerResultExtraction, TestTokenizerManagerIntegration, _make_… |
| [test/manual/test_torch_flex_attention_backend.py :L20-L44](../../../../OSS/sglang/test/manual/test_torch_flex_attention_backend.py#L20-L44) | .py | doc: Usage: defines: TestTorchFlexAttnBackend |
| [test/manual/test_torch_tp.py :L11-L31](../../../../OSS/sglang/test/manual/test_torch_tp.py#L11-L31) | .py | defines: TestTorchTP |
| [test/manual/test_triton_attention_rocm_mla.py :L16-L40](../../../../OSS/sglang/test/manual/test_triton_attention_rocm_mla.py#L16-L40) | .py | defines: TestTritonAttentionMLA |
| [test/manual/test_triton_moe_wna16.py :L16-L40](../../../../OSS/sglang/test/manual/test_triton_moe_wna16.py#L16-L40) | .py | defines: quantize_weights, torch_moe, test_fused_moe_wn16 |
| [test/manual/test_trtllm_mla.py :L27-L51](../../../../OSS/sglang/test/manual/test_trtllm_mla.py#L27-L51) | .py | defines: _supported, TestTRTLLMMLAAttentionBackendCorrectness |
| [test/manual/test_two_batch_overlap.py :L23-L47](../../../../OSS/sglang/test/manual/test_two_batch_overlap.py#L23-L47) | .py | defines: TestTwoBatchOverlap, TestTwoBatchOverlapUnitTest, TestQwen3TwoBatchOverlap |
| [test/manual/test_vertex_endpoint.py :L20-L44](../../../../OSS/sglang/test/manual/test_vertex_endpoint.py#L20-L44) | .py | doc: python3 -m unittest test_vertex_endpoint.TestVertexEndpoint.test_vertex_generate defines: TestVertexEndpoint |
| [test/manual/test_vlm_accuracy.py :L27-L51](../../../../OSS/sglang/test/manual/test_vlm_accuracy.py#L27-L51) | .py | defines: VisionLLMLogitsBase, TestMiniCPMV2_6Logits, TestMiniCPMV4Logits |
| [test/manual/test_w4a8_deepseek_v3.py :L22-L46](../../../../OSS/sglang/test/manual/test_w4a8_deepseek_v3.py#L22-L46) | .py | defines: TestDeepseekV3W4afp8, TestDeepseekV3W4Afp8Mtp, TestDeepseekV3W4Afp8DeepepNormal, TestDeepseekV3W4Afp8DeepepAutoMtp |
| [test/manual/test_wave_attention_backend.py :L16-L40](../../../../OSS/sglang/test/manual/test_wave_attention_backend.py#L16-L40) | .py | defines: TestWaveAttnBackend |
| [test/manual/test_weight_cache_e2e.py :L24-L48](../../../../OSS/sglang/test/manual/test_weight_cache_e2e.py#L24-L48) | .py | doc: E2E test for WeightCacheDaemon with real model loading. defines: find_free_port, _global_rank, _temp_path, run_single_daemon, main |
| [test/manual/test_weight_loader_v2_equiv.py :L32-L56](../../../../OSS/sglang/test/manual/test_weight_loader_v2_equiv.py#L32-L56) | .py | defines: _init_model_parallel, _load_qwen2_native, _state_dict_cpu, TestWeightLoaderV2Equiv |
| [test/manual/test_weight_validation.py :L20-L44](../../../../OSS/sglang/test/manual/test_weight_validation.py#L20-L44) | .py | doc: Unit tests for weight validation and cache cleanup logic. defines: TestWeightValidation |
| [test/manual/test_weight_version.py :L17-L41](../../../../OSS/sglang/test/manual/test_weight_version.py#L17-L41) | .py | doc: weight_version: /model_info, /update_weight_version, and generate/OpenAI metadata. defines: TestWeightVersion |
| [test/manual/test_whisper_cuda_graph.py :L36-L60](../../../../OSS/sglang/test/manual/test_whisper_cuda_graph.py#L36-L60) | .py | doc: Test Whisper model with CUDA graph support. defines: get_audio_bytes, TestWhisperCudaGraph, TestWhisperNoCudaGraph |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
