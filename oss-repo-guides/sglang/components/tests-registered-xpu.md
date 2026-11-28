# Registered tests: xpu

**Scope:** test/registered/xpu · **Tracked files:** 54 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 54 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/xpu/conftest.py :L1-L10](../../../../OSS/sglang/test/registered/xpu/conftest.py#L1-L10) | .py | doc: Make the diffusion perf fixture reachable from this directory. |
| [test/registered/xpu/llm_models/test_xpu_deepseek_v2_lite_chat_fp8_gsm8k_eval.py :L35-L59](../../../../OSS/sglang/test/registered/xpu/llm_models/test_xpu_deepseek_v2_lite_chat_fp8_gsm8k_eval.py#L35-L59) | .py | doc: BMG DeepSeek-V2-Lite-Chat-FP8 GSM8K Completion Evaluation Test (1-GPU) defines: ModelConfig, get_one_example, get_few_shot_examples, get_answer_value, run_gsm8k_benchmark, TestDeepSeek… |
| [test/registered/xpu/llm_models/test_xpu_gemma_4_26b_a4b.py :L21-L41](../../../../OSS/sglang/test/registered/xpu/llm_models/test_xpu_gemma_4_26b_a4b.py#L21-L41) | .py | doc: gemma-4-26B-A4B GSM8K accuracy on Intel XPU (TP=4). defines: TestGemma4_26BA4BXPU |
| [test/registered/xpu/llm_models/test_xpu_llama_3_1_8b.py :L24-L41](../../../../OSS/sglang/test/registered/xpu/llm_models/test_xpu_llama_3_1_8b.py#L24-L41) | .py | doc: Llama-3.1-8B-Instruct GSM8K accuracy on Intel XPU (TP=2). defines: TestLlama31_8BInstructXPU |
| [test/registered/xpu/llm_models/test_xpu_nemotron_3_nano_30b_a3b.py :L21-L45](../../../../OSS/sglang/test/registered/xpu/llm_models/test_xpu_nemotron_3_nano_30b_a3b.py#L21-L45) | .py | doc: NVIDIA-Nemotron-3-Nano-30B-A3B GSM8K accuracy on Intel XPU (TP=4). defines: TestNemotron3Nano30BA3BXPU |
| [test/registered/xpu/llm_models/test_xpu_qwen3_30b_a3b.py :L21-L39](../../../../OSS/sglang/test/registered/xpu/llm_models/test_xpu_qwen3_30b_a3b.py#L21-L39) | .py | doc: Qwen3-30B-A3B GSM8K accuracy on Intel XPU (TP=4). defines: TestQwen3_30BA3BXPU |
| [test/registered/xpu/llm_models/test_xpu_qwen3_5_35b_a3b.py :L21-L45](../../../../OSS/sglang/test/registered/xpu/llm_models/test_xpu_qwen3_5_35b_a3b.py#L21-L45) | .py | doc: Qwen3.5-35B-A3B GSM8K accuracy on Intel XPU (TP=4). defines: TestQwen3_5_35BA3BXPU |
| [test/registered/xpu/llm_models/test_xpu_qwen3_5_9b.py :L22-L46](../../../../OSS/sglang/test/registered/xpu/llm_models/test_xpu_qwen3_5_9b.py#L22-L46) | .py | doc: Qwen3.5-9B GSM8K accuracy on Intel XPU (TP=1). defines: Qwen3_5_9BXPUBase, TestQwen3_5_9BXPUDefault, TestQwen3_5_9BXPUStandaloneGDN |
| [test/registered/xpu/llm_models/test_xpu_qwen3_5_9b_spec_decode.py :L65-L89](../../../../OSS/sglang/test/registered/xpu/llm_models/test_xpu_qwen3_5_9b_spec_decode.py#L65-L89) | .py | doc: Qwen3.5-9B NEXTN and breadth-1 NGRAM decoding on Intel XPU. defines: TestQwen3_5_9BXPUSpecDecode |
| [test/registered/xpu/test_breakable_cuda_graph.py :L41-L65](../../../../OSS/sglang/test/registered/xpu/test_breakable_cuda_graph.py#L41-L65) | .py | doc: Tests for the breakable CUDA graph (BCG) runner on XPU. defines: TestBreakableCUDAGraphBasic, TestBreakGraphHelper, TestXPUBreakableGraph |
| [test/registered/xpu/test_deepseek_ocr.py :L30-L54](../../../../OSS/sglang/test/registered/xpu/test_deepseek_ocr.py#L30-L54) | .py | doc: python3 -m unittest test_deepseek_ocr.py defines: TestDeepSeekOCR, _device_available, TestDeepSeekOCRProcessImageInputBatchedUnequalCrops |
| [test/registered/xpu/test_deepseek_ocr_2_olmbench.py :L47-L71](../../../../OSS/sglang/test/registered/xpu/test_deepseek_ocr_2_olmbench.py#L47-L71) | .py | doc: DeepSeek-OCR-2 olmOCR-bench accuracy on Intel XPU (1-GPU nightly). defines: TestDeepSeekOCR2OlmBenchXPU |
| [test/registered/xpu/test_deepseek_ocr_triton.py :L31-L55](../../../../OSS/sglang/test/registered/xpu/test_deepseek_ocr_triton.py#L31-L55) | .py | doc: python3 -m unittest test_deepseek_ocr_triton.py defines: TestDeepSeekOCRTriton |
| [test/registered/xpu/test_disaggregation_staging_xpu.py :L64-L88](../../../../OSS/sglang/test/registered/xpu/test_disaggregation_staging_xpu.py#L64-L88) | .py | doc: Disaggregation integration tests for the Mooncake backend with the staging defines: _DisaggregationStagingXpuTestMixin, TestDisaggregationMooncakeStaging |
| [test/registered/xpu/test_dsa_indexer_xpu.py :L69-L93](../../../../OSS/sglang/test/registered/xpu/test_dsa_indexer_xpu.py#L69-L93) | .py | doc: XPU unit tests for the DSA (Dynamic Sparse Attention) indexer. defines: MockIndexerMetadata, MockModelRunner, TestDSAIndexerXPU |
| [test/registered/xpu/test_encoder_attention_backend.py :L25-L49](../../../../OSS/sglang/test/registered/xpu/test_encoder_attention_backend.py#L25-L49) | .py | doc: python3 -m unittest test_encoder_attention_backend.py defines: TestEncoderAttention, TestEncoderAttention_Triton |
| [test/registered/xpu/test_fused_inplace_qknorm_rope_xpu.py :L47-L71](../../../../OSS/sglang/test/registered/xpu/test_fused_inplace_qknorm_rope_xpu.py#L47-L71) | .py | doc: Qwen3-MoE's XPU fused QK-norm + RoPE call against the model's unfused path. defines: test_qknorm_rope_matches_model_unfused_path |
| [test/registered/xpu/test_gemma_4_e2b.py :L61-L85](../../../../OSS/sglang/test/registered/xpu/test_gemma_4_e2b.py#L61-L85) | .py | doc: Gemma 4 E2B-it: simple text Q&A on XPU (OpenAI /v1), same shape as defines: _simple_text_messages, _empty_xpu_cache, TestGemma4E2BXPU |
| [test/registered/xpu/test_hicache_transfer_round_trip_xpu.py :L47-L71](../../../../OSS/sglang/test/registered/xpu/test_hicache_transfer_round_trip_xpu.py#L47-L71) | .py | doc: Device<->host KV transfer on Intel XPU is an identity, per kernel pair. defines: _fill_random, _transfer_indices, TestHiCacheTransferRoundTripXpu |
| [test/registered/xpu/test_intel_xpu_backend.py :L22-L46](../../../../OSS/sglang/test/registered/xpu/test_intel_xpu_backend.py#L22-L46) | .py | doc: Usage: defines: intel_xpu_benchmark, TestIntelXPUBackend |
| [test/registered/xpu/test_intel_xpu_linear_attn_dispatch.py :L31-L55](../../../../OSS/sglang/test/registered/xpu/test_intel_xpu_linear_attn_dispatch.py#L31-L55) | .py | doc: Intel XPU linear-attn (GDN) backend dispatch: intel_xpu is opt-in only defines: TestIntelXpuGDNDispatch, TestIntelXpuKDADispatch |
| [test/registered/xpu/test_kda_track_state_xpu.py :L18-L42](../../../../OSS/sglang/test/registered/xpu/test_kda_track_state_xpu.py#L18-L42) | .py | defines: _make_varlen_inputs, _run_chunk_kda, TestKdaTrackStateXpu |
| [test/registered/xpu/test_layernorm_xpu.py :L13-L37](../../../../OSS/sglang/test/registered/xpu/test_layernorm_xpu.py#L13-L37) | .py | doc: Tests for Gemma4RMSNorm forward_xpu dispatch. defines: TestGemma4RMSNormXPU |
| [test/registered/xpu/test_moe_ep_drop_sentinel.py :L22-L46](../../../../OSS/sglang/test/registered/xpu/test_moe_ep_drop_sentinel.py#L22-L46) | .py | doc: python3 -m unittest test_moe_ep_drop_sentinel.py defines: expert_weights, routing, reference_moe, TestXpuMoeEpDropSentinel |
| [test/registered/xpu/test_moe_ld_padding.py :L22-L46](../../../../OSS/sglang/test/registered/xpu/test_moe_ld_padding.py#L22-L46) | .py | doc: python3 -m unittest test_moe_ld_padding.py defines: TestXpuMoeLdPadding, TestXpuMoePaddedWeightsNumerics |
| [test/registered/xpu/test_mxfp8_linear_xpu.py :L41-L65](../../../../OSS/sglang/test/registered/xpu/test_mxfp8_linear_xpu.py#L41-L65) | .py | doc: MXFP8 W8A8 dense linear on XPU, served both ways. defines: _mxfp8_quantize, _dequant, _copy_loader, _compressed_tensors_layer, _fp8_method_layer, _fp8_gemm_backend_from_cli, test_fp8_m… |
| [test/registered/xpu/test_numa_utils_xpu.py :L30-L54](../../../../OSS/sglang/test/registered/xpu/test_numa_utils_xpu.py#L30-L54) | .py | doc: XPU NUMA-binding tests for numa_utils. The CUDA/CPU cases live in defines: _fake_sysfs_reader, _fake_dri_glob, _bdf_from_xpu_uuid, TestIsNumaAvailableXpu, TestListXpuPciAddresses, Test… |
| [test/registered/xpu/test_ptr_table.py :L21-L34](../../../../OSS/sglang/test/registered/xpu/test_ptr_table.py#L21-L34) | .py | doc: Pointer tables built on real XPU memory must round-trip (#35047). defines: TestPtrTableOnDeviceMemory |
| [test/registered/xpu/test_pure_swa_unlimited_ocr.py :L30-L54](../../../../OSS/sglang/test/registered/xpu/test_pure_swa_unlimited_ocr.py#L30-L54) | .py | doc: python3 -m unittest test_unlimited_ocr.py defines: _font, _dense_page_url, TestUnlimitedOCRPageSize1 |
| [test/registered/xpu/test_qsa_indexer_xpu.py :L21-L45](../../../../OSS/sglang/test/registered/xpu/test_qsa_indexer_xpu.py#L21-L45) | .py | doc: XPU unit tests for the Qwen3.8-Flash-Next QSA (sparse-attention) indexer. defines: _ForwardMode, _DispatchIndexer, _DispatchMetadata, TestQSAIndexerForwardXpuDispatch, TestQSACompressG… |
| [test/registered/xpu/test_rope_xpu.py :L17-L41](../../../../OSS/sglang/test/registered/xpu/test_rope_xpu.py#L17-L41) | .py | doc: RotaryEmbedding.forward_xpu must not raise for full-rotary head sizes sgl_kernel lacks. defines: TestRotaryEmbeddingXPU |
| [test/registered/xpu/test_store_cache_xpu.py :L46-L70](../../../../OSS/sglang/test/registered/xpu/test_store_cache_xpu.py#L46-L70) | .py | doc: Verifies the fused ``store_cache_xpu`` KV-cache write path on Intel XPU. defines: _reference_store, TestStoreCacheXPU |
| [test/registered/xpu/test_topk.py :L32-L56](../../../../OSS/sglang/test/registered/xpu/test_topk.py#L32-L56) | .py | defines: _set_seed_and_device, _scatter_by_expert, assert_equal, TestBiasedGroupedTopK |
| [test/registered/xpu/test_triton_attention_backend.py :L29-L53](../../../../OSS/sglang/test/registered/xpu/test_triton_attention_backend.py#L29-L53) | .py | doc: Usage: defines: triton_attention_benchmark, TestTritonAttentionBackend |
| [test/registered/xpu/test_vision_backend_selection.py :L37-L55](../../../../OSS/sglang/test/registered/xpu/test_vision_backend_selection.py#L37-L55) | .py | defines: test_xpu_backend_selection_priority |
| [test/registered/xpu/test_w8a8_int8_linear_xpu.py :L33-L57](../../../../OSS/sglang/test/registered/xpu/test_w8a8_int8_linear_xpu.py#L33-L57) | .py | doc: XPU W8A8 int8 linear through the real loading path: compressed-tensors config -> defines: _config, TestXPUW8A8Int8Linear |
| [test/registered/xpu/test_xpu_basic.py :L24-L46](../../../../OSS/sglang/test/registered/xpu/test_xpu_basic.py#L24-L46) | .py | doc: Basic XPU test: verifies the server starts and produces a non-empty defines: TestXPUBasic |
| [test/registered/xpu/test_xpu_classification.py :L34-L58](../../../../OSS/sglang/test/registered/xpu/test_xpu_classification.py#L34-L58) | .py | doc: XPU classification parity test for Qwen2.5-1.5B-apeach. defines: TestXPUClassification |
| [test/registered/xpu/test_xpu_dcp.py :L19-L43](../../../../OSS/sglang/test/registered/xpu/test_xpu_dcp.py#L19-L43) | .py | defines: _ThreadGroup, TestDCPMatchesFullAttention, TestXPUDCPStartupChecks |
| [test/registered/xpu/test_xpu_dcp_gsm8k.py :L20-L44](../../../../OSS/sglang/test/registered/xpu/test_xpu_dcp_gsm8k.py#L20-L44) | .py | defines: TestXPUDCPGSM8K |
| [test/registered/xpu/test_xpu_embedding.py :L29-L53](../../../../OSS/sglang/test/registered/xpu/test_xpu_embedding.py#L29-L53) | .py | doc: XPU embedding parity test: compares HF and SRT embedding outputs on Intel XPU. defines: TestXPUEmbedding |
| [test/registered/xpu/test_xpu_encoder_decoder_varlen.py :L21-L45](../../../../OSS/sglang/test/registered/xpu/test_xpu_encoder_decoder_varlen.py#L21-L45) | .py | doc: Real-device XPU tests for the encoder-decoder attention path. defines: _sdpa_ref, TestXPUEncoderDecoderVarlen |
| [test/registered/xpu/test_xpu_flux2_dev.py :L81-L105](../../../../OSS/sglang/test/registered/xpu/test_xpu_flux2_dev.py#L81-L105) | .py | doc: FLUX.2-dev text-to-image on Intel XPU (4-GPU nightly). defines: _save_image_and_write_summary, _compute_clip_score, TestFlux2DevXPU |
| [test/registered/xpu/test_xpu_gdn_tree_verify.py :L28-L52](../../../../OSS/sglang/test/registered/xpu/test_xpu_gdn_tree_verify.py#L28-L52) | .py | doc: Numerical parity of the XPU GDN target-verify kernel with Triton on a defines: TestXpuGdnTreeVerify |
| [test/registered/xpu/test_xpu_gemma_bidirectional_attn.py :L24-L48](../../../../OSS/sglang/test/registered/xpu/test_xpu_gemma_bidirectional_attn.py#L24-L48) | .py | doc: Gemma 3 / Gemma 4 bidirectional image attention on XPU (sgl-kernel-xpu defines: _paged_inputs, _reference, _image_batch, _build_block_ids, TestXPUGemma3SlidingWindowBound, TestXPUGemma… |
| [test/registered/xpu/test_xpu_graph.py :L37-L61](../../../../OSS/sglang/test/registered/xpu/test_xpu_graph.py#L37-L61) | .py | doc: XPU Full Graph integration test. defines: TestXPUGraph |
| [test/registered/xpu/test_xpu_graph_metadata.py :L22-L46](../../../../OSS/sglang/test/registered/xpu/test_xpu_graph_metadata.py#L22-L46) | .py | defines: TestXPUGraphMetadata |
| [test/registered/xpu/test_xpu_int4_dense.py :L31-L55](../../../../OSS/sglang/test/registered/xpu/test_xpu_int4_dense.py#L31-L55) | .py | doc: Numeric unit tests for the XPU int4 *dense* linear kernels (GPTQ / AWQ). defines: _awq_pack, _gptq_pack_qweight, _gptq_pack_qzeros, _ct_pack_qweight, _make_layer, _awq_config, _gptq_co… |
| [test/registered/xpu/test_xpu_kv_canary.py :L33-L57](../../../../OSS/sglang/test/registered/xpu/test_xpu_kv_canary.py#L33-L57) | .py | doc: KV-canary end-to-end on Intel XPU. defines: _XPUCanaryE2EBase, TestXPUCanaryBaseline, TestXPUCanaryRealKvBaseline, TestXPUCanaryPerturbDetected |
| [test/registered/xpu/test_xpu_memory_saver.py :L37-L61](../../../../OSS/sglang/test/registered/xpu/test_xpu_memory_saver.py#L37-L61) | .py | doc: Unit tests for Intel XPU memory saver (release/resume memory occupation). defines: _xpu_saver_available, TestXpuMemorySaver |
| [test/registered/xpu/test_xpu_rerank.py :L63-L87](../../../../OSS/sglang/test/registered/xpu/test_xpu_rerank.py#L63-L87) | .py | doc: XPU rerank test suite. defines: format_prompt, yes_no_token_ids, score_from_token_logprobs, TestXPUDecoderRerank, TestXPUCrossEncoderRerank |
| [test/registered/xpu/test_xpu_reward.py :L38-L62](../../../../OSS/sglang/test/registered/xpu/test_xpu_reward.py#L38-L62) | .py | doc: XPU reward parity test: compares HF and SRT reward scores on Intel XPU. defines: TestXPUReward |
| [test/registered/xpu/test_xpu_serving_features.py :L30-L54](../../../../OSS/sglang/test/registered/xpu/test_xpu_serving_features.py#L30-L54) | .py | doc: XPU serving-features test: covers OpenAI API, constrained decoding, defines: TestXPUServingFeatures |
| [test/registered/xpu/test_xpu_zimage_turbo.py :L69-L93](../../../../OSS/sglang/test/registered/xpu/test_xpu_zimage_turbo.py#L69-L93) | .py | doc: Z-Image-Turbo text-to-image on Intel XPU (1-GPU nightly). defines: _save_image_and_write_summary, _compute_clip_score, TestZImageTurboXPU |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
