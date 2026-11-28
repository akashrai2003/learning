# Registered tests: spec

**Scope:** test/registered/spec · **Tracked files:** 48 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 48 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/spec/dflash/test_dflash.py :L28-L52](../../../../OSS/sglang/test/registered/spec/dflash/test_dflash.py#L28-L52) | .py | defines: TestDFlashServerBase, TestDFlashServerPage256, TestDFlashServerPage256OverlapHeadroom4, TestDFlashServerChunkedPrefill, TestDFlashServerNoCudaGraph, TestDFlashServerOverlap, TestDF… |
| [test/registered/spec/dflash/test_dflash_npu_compat.py :L31-L55](../../../../OSS/sglang/test/registered/spec/dflash/test_dflash_npu_compat.py#L31-L55) | .py | doc: Small CPU-side checks for the NPU enablement bits used by Kimi K3.1 DFLASH: defines: TestEmptyQuantMatmulOutput, TestBoolPresencePenalty |
| [test/registered/spec/dflash/test_dflash_ragged_verify.py :L20-L44](../../../../OSS/sglang/test/registered/spec/dflash/test_dflash_ragged_verify.py#L20-L44) | .py | doc: DFLASH under confidence-scheduled verify on the device: sampling acceptance defines: _selector_accept, TestDFlashRaggedVerify |
| [test/registered/spec/dflash/test_muse_glimmer_dflash_assistant_gsm8k.py :L19-L43](../../../../OSS/sglang/test/registered/spec/dflash/test_muse_glimmer_dflash_assistant_gsm8k.py#L19-L43) | .py | defines: TestMuseGlimmerDflashAssistantGSM8K |
| [test/registered/spec/dspark/test_dspark_block_accept_estimator.py :L21-L45](../../../../OSS/sglang/test/registered/spec/dspark/test_dspark_block_accept_estimator.py#L21-L45) | .py | defines: _FakeLayout, _reference_logprob, _make_recorder, _FakeDelayed, _observe, _read_records, TestBlockAcceptEstimateRecorder, _offline_estimate … |
| [test/registered/spec/dspark/test_dspark_confidence_metrics.py :L16-L40](../../../../OSS/sglang/test/registered/spec/dspark/test_dspark_confidence_metrics.py#L16-L40) | .py | defines: _cpu_metrics, TestPerPositionConfidenceMetrics, _probe_inputs, TestConfidenceMetricsProbe |
| [test/registered/spec/dspark/test_dspark_dp_spec_prefill_coordination.py :L23-L47](../../../../OSS/sglang/test/registered/spec/dspark/test_dspark_dp_spec_prefill_coordination.py#L23-L47) | .py | defines: TestDSparkDPSpecPrefillCoordination |
| [test/registered/spec/dspark/test_dspark_dp_tier.py :L19-L43](../../../../OSS/sglang/test/registered/spec/dspark/test_dspark_dp_tier.py#L19-L43) | .py | defines: TestDpGlobalVerifyTierNumTokens, TestDraftDpSyncMetadata, TestBusyIdleGraphKeyIdentity |
| [test/registered/spec/dspark/test_dspark_draft_graph.py :L33-L57](../../../../OSS/sglang/test/registered/spec/dspark/test_dspark_draft_graph.py#L33-L57) | .py | defines: TestDraftMarkovBlockGraph |
| [test/registered/spec/dspark/test_dspark_draft_path_default.py :L27-L51](../../../../OSS/sglang/test/registered/spec/dspark/test_dspark_draft_path_default.py#L27-L51) | .py | defines: _bundled_hf_config, _plain_hf_config, _make_dspark_server_args, TestTargetCheckpointBundlesDsparkDraft, TestDsparkLmHeadDtype, TestDsparkDraftPathDefaulting, TestTargetCheckpointDs… |
| [test/registered/spec/dspark/test_dspark_info_dumper.py :L28-L52](../../../../OSS/sglang/test/registered/spec/dspark/test_dspark_info_dumper.py#L28-L52) | .py | defines: FakeClock, make_dumper, make_obs, TestResolveComponents, TestCoreAndCpuTiming, TestPredictedStepFields, _pending, TestOnlineSpsReporter … |
| [test/registered/spec/dspark/test_dspark_int8_markov_walk.py :L42-L66](../../../../OSS/sglang/test/registered/spec/dspark/test_dspark_int8_markov_walk.py#L42-L66) | .py | defines: _prompts, _launch, _generate, _greedy_outputs, _sampling_accept_length, _serve, TestDSparkInt8MarkovWalk |
| [test/registered/spec/dspark/test_dspark_kernel_parity.py :L39-L63](../../../../OSS/sglang/test/registered/spec/dspark/test_dspark_kernel_parity.py#L39-L63) | .py | doc: Seeded triton-vs-torch parity sweep for the DSpark kernels. defines: _ri, _layout, _Bf16Linear, _case_accept_greedy, _case_accept_sampling, _case_build_block_seq_lens_causal, _case_bui… |
| [test/registered/spec/dspark/test_dspark_minimax_mxfp8_stacked_kv.py :L21-L45](../../../../OSS/sglang/test/registered/spec/dspark/test_dspark_minimax_mxfp8_stacked_kv.py#L21-L45) | .py | defines: Projection, TestMiniMaxStackedKv |
| [test/registered/spec/dspark/test_dspark_scheduler.py :L28-L52](../../../../OSS/sglang/test/registered/spec/dspark/test_dspark_scheduler.py#L28-L52) | .py | defines: _flat_table, _cliff_table, _additive_table, _survival_from_confidence, _bruteforce_budget, schedule_verify_lens_topk_vanilla, _for_each_impl, TestComputeVerifyTokenBudget … |
| [test/registered/spec/dspark/test_dspark_simulated_bonus.py :L15-L39](../../../../OSS/sglang/test/registered/spec/dspark/test_dspark_simulated_bonus.py#L15-L39) | .py | defines: _info, TestSimulatedBonus |
| [test/registered/spec/dspark/test_dspark_sps_table.py :L19-L43](../../../../OSS/sglang/test/registered/spec/dspark/test_dspark_sps_table.py#L19-L43) | .py | defines: _make_table, TestSpsCostTableInvariants, TestSpsCostTableLookup, TestLoadSpsTableFromPath, TestFlatTableLookupIsConstant, TestProfileSpsTable, _build_sps_cost_table_for, TestBuildS… |
| [test/registered/spec/dspark/test_dspark_stacked_ctx_kv_parity.py :L34-L58](../../../../OSS/sglang/test/registered/spec/dspark/test_dspark_stacked_ctx_kv_parity.py#L34-L58) | .py | doc: Parity: dspark stacked ctx-KV write vs the per-layer loop. defines: _MockQKV, _make_attn, _make_model, _per_layer_reference, TestDSparkStackedCtxKvParity |
| [test/registered/spec/dspark/test_dspark_sts.py :L23-L47](../../../../OSS/sglang/test/registered/spec/dspark/test_dspark_sts.py#L23-L47) | .py | defines: TestApplySts, TestConfidencePredict, TestDSparkStsCalibration, TestExpectedCalibrationError, TestFitStsTemperatures, TestStsDataRecorder |
| [test/registered/spec/dspark/test_ragged_verify.py :L24-L48](../../../../OSS/sglang/test/registered/spec/dspark/test_ragged_verify.py#L24-L48) | .py | defines: TestRaggedTargetVerifyGeometry, TestUniformExtendLengths, TestPaddedRaggedVerifyGeometry, TestRaggedVerifyTokenRows, TestCaptureVerifyLens |
| [test/registered/spec/dspark/test_ragged_verify_backend_capability.py :L16-L40](../../../../OSS/sglang/test/registered/spec/dspark/test_ragged_verify_backend_capability.py#L16-L40) | .py | doc: Backend opt-in flags for the ragged-verify graphs. defines: TestRaggedVerifyGraphCapability |
| [test/registered/spec/eagle/test_adaptive_speculative.py :L41-L65](../../../../OSS/sglang/test/registered/spec/eagle/test_adaptive_speculative.py#L41-L65) | .py | defines: TestAdaptiveSpeculativeServer, TestAdaptiveZeroStepBatchSizeServer |
| [test/registered/spec/eagle/test_deepseek_v3_fp4_mtp_small.py :L24-L48](../../../../OSS/sglang/test/registered/spec/eagle/test_deepseek_v3_fp4_mtp_small.py#L24-L48) | .py | defines: TestDeepseekV3FP4MTP |
| [test/registered/spec/eagle/test_dp_spec_prefill_coordination.py :L23-L47](../../../../OSS/sglang/test/registered/spec/eagle/test_dp_spec_prefill_coordination.py#L23-L47) | .py | defines: TestDPSpecPrefillCoordination |
| [test/registered/spec/eagle/test_dp_spec_prefill_coordination_mixed.py :L26-L50](../../../../OSS/sglang/test/registered/spec/eagle/test_dp_spec_prefill_coordination_mixed.py#L26-L50) | .py | defines: TestDPSpecPrefillCoordinationMixed |
| [test/registered/spec/eagle/test_eagle_constrained_decoding.py :L20-L44](../../../../OSS/sglang/test/registered/spec/eagle/test_eagle_constrained_decoding.py#L20-L44) | .py | defines: TestEagleConstrainedDecoding, TestEagleConstrainedDecodingV2 |
| [test/registered/spec/eagle/test_eagle_dp_attention.py :L28-L52](../../../../OSS/sglang/test/registered/spec/eagle/test_eagle_dp_attention.py#L28-L52) | .py | defines: TestEAGLE3EngineDPAttention |
| [test/registered/spec/eagle/test_eagle_reject_sampling.py :L24-L48](../../../../OSS/sglang/test/registered/spec/eagle/test_eagle_reject_sampling.py#L24-L48) | .py | defines: TestQwen35EagleRS |
| [test/registered/spec/eagle/test_spec_eagle.py :L35-L55](../../../../OSS/sglang/test/registered/spec/eagle/test_spec_eagle.py#L35-L55) | .py | doc: EAGLE3 spec-decoding core: overlap x no-overlap matrix at the standard defines: _Core, TestEagle3Overlap, TestEagle3NoOverlap |
| [test/registered/spec/eagle/test_spec_eagle_fa3.py :L23-L47](../../../../OSS/sglang/test/registered/spec/eagle/test_spec_eagle_fa3.py#L23-L47) | .py | doc: fa3 attention backend -- Hopper-only (FlashAttention-3 is sm_90). defines: TestEagle3Fa3, TestEagleLlama2Fa3Page256 |
| [test/registered/spec/eagle/test_spec_eagle_page.py :L22-L37](../../../../OSS/sglang/test/registered/spec/eagle/test_spec_eagle_page.py#L22-L37) | .py | doc: EAGLE3 chain drafting (topk=1) at page_size > 1, flashinfer. defines: TestEagle3Page64 |
| [test/registered/spec/eagle/test_spec_eagle_parity.py :L22-L46](../../../../OSS/sglang/test/registered/spec/eagle/test_spec_eagle_parity.py#L22-L46) | .py | doc: Lossless output parity: spec-decode greedy output == a non-spec reference. defines: _Eagle3ParityBase, TestEagle3ParityCUDA, TestEagle3ParityXPU |
| [test/registered/spec/eagle/test_spec_eagle_stress.py :L23-L47](../../../../OSS/sglang/test/registered/spec/eagle/test_spec_eagle_stress.py#L23-L47) | .py | doc: Perf + stress: throughput and retract-under-pressure. defines: TestEagle3Perf, TestEagleLlama2Retract, TestEagle3Topk16V2Retract |
| [test/registered/spec/eagle/test_spec_eagle_topk.py :L27-L51](../../../../OSS/sglang/test/registered/spec/eagle/test_spec_eagle_topk.py#L27-L51) | .py | doc: topk > 1 tree drafting at page_size=1 (EAGLE3 topk16 + EAGLE/Llama-2 topk8). defines: TestEagle3Topk16, TestEagleLlama2Suite, TestEagleLlama2Chunked4, TestEagleLlama3TokenMap |
| [test/registered/spec/eagle/test_spec_eagle_topk_page.py :L24-L41](../../../../OSS/sglang/test/registered/spec/eagle/test_spec_eagle_topk_page.py#L24-L41) | .py | doc: EAGLE3 tree drafting (topk > 1) at page_size > 1, flashinfer (fa3 is defines: TestEagle3Page4Topk8 |
| [test/registered/spec/eagle/test_spec_eagle_triton.py :L25-L42](../../../../OSS/sglang/test/registered/spec/eagle/test_spec_eagle_triton.py#L25-L42) | .py | doc: triton attention backend, EAGLE3 chain drafting. defines: TestEagle3Triton |
| [test/registered/spec/test_constrained_decoding_spec_reasoning.py :L19-L43](../../../../OSS/sglang/test/registered/spec/test_constrained_decoding_spec_reasoning.py#L19-L43) | .py | defines: ServerWithGrammar |
| [test/registered/spec/test_frozen_kv_mtp.py :L23-L47](../../../../OSS/sglang/test/registered/spec/test_frozen_kv_mtp.py#L23-L47) | .py | defines: get_server_info, get_avg_spec_accept_length, TestFrozenKVMTP |
| [test/registered/spec/test_gemma4_dflash_31b_extra.py :L37-L61](../../../../OSS/sglang/test/registered/spec/test_gemma4_dflash_31b_extra.py#L37-L61) | .py | defines: get_server_info, get_avg_spec_accept_length, TestGemma4DFlash31B |
| [test/registered/spec/test_gemma4_mtp_31b_extra.py :L37-L61](../../../../OSS/sglang/test/registered/spec/test_gemma4_mtp_31b_extra.py#L37-L61) | .py | defines: get_server_info, get_avg_spec_accept_length, TestGemma4MTP31B |
| [test/registered/spec/test_prefill_draft_extend_split_kv.py :L98-L122](../../../../OSS/sglang/test/registered/spec/test_prefill_draft_extend_split_kv.py#L98-L122) | .py | doc: The split prefill draft extend writes the same draft KV bytes as the single pass. defines: _build_runner, _draft_worker, _prefill_batch, _DraftKV, _compare_split, _run_in_child, TestSp… |
| [test/registered/spec/test_spec_mixed_chunk.py :L39-L63](../../../../OSS/sglang/test/registered/spec/test_spec_mixed_chunk.py#L39-L63) | .py | doc: Mixed chunk prefill x speculative decoding, overlap scheduler. defines: TestEagle3MixedChunk, TestDFlashMixedChunk, TestDSparkMixedChunk |
| [test/registered/spec/test_spec_ngram.py :L16-L30](../../../../OSS/sglang/test/registered/spec/test_spec_ngram.py#L16-L30) | .py | defines: TestNgramSpeculativeDecodingPaged |
| [test/registered/spec/test_spec_ngram_extra.py :L27-L51](../../../../OSS/sglang/test/registered/spec/test_spec_ngram_extra.py#L27-L51) | .py | defines: TestNgramSpeculativeDecodingTriton, TestNgramSpeculativeDecodingNoOverlap, TestNgramSpeculativeDecodingFlashinfer |
| [test/registered/spec/test_spec_standalone.py :L17-L26](../../../../OSS/sglang/test/registered/spec/test_spec_standalone.py#L17-L26) | .py | defines: TestStandaloneV2SpeculativeDecodingBase |
| [test/registered/spec/test_spec_standalone_extra.py :L20-L44](../../../../OSS/sglang/test/registered/spec/test_spec_standalone_extra.py#L20-L44) | .py | defines: TestStandaloneSpeculativeDecodingBase, TestStandaloneSpeculativeDecodingTriton, TestStandaloneSpeculativeDecodingFlashinfer |
| [test/registered/spec/uno/test_uno.py :L67-L91](../../../../OSS/sglang/test/registered/spec/uno/test_uno.py#L67-L91) | .py | doc: End-to-end CUDA-graph coverage for linear and tree UNO decoding. defines: _UnoConfig, _resolve_uno_lora_path, TestUnoLoraPathResolution, TestUnoCudaGraph |
| [test/registered/spec/utils/test_build_eagle_tree.py :L16-L40](../../../../OSS/sglang/test/registered/spec/utils/test_build_eagle_tree.py#L16-L40) | .py | defines: TestBuildEagleTree |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
