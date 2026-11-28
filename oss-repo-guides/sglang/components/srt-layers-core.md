# SRT layers: core

**Scope:** python/sglang/srt/layers/ · **Tracked files:** 42 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 42 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/activation.py :L69-L93](../../../../OSS/sglang/python/sglang/srt/layers/activation.py#L69-L93) | .py | doc: Fused operators for activation layers. defines: _jit_act_supported, SiluAndMul, SituAndMul, GeluAndMul, NewGELU, ReLU2, QuickGELU, XIELU … |
| [python/sglang/srt/layers/amx_utils.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/layers/amx_utils.py#L13-L37) | .py | defines: CPUQuantMethod, CPUQuantAlgo, fast_preprocess_cpu, amx_process_weight_after_loading, dim_is_supported, dtype_is_supported, is_dim_conv_weight, _init_amx_conv_state … |
| [python/sglang/srt/layers/attn_residual.py :L39-L63](../../../../OSS/sglang/python/sglang/srt/layers/attn_residual.py#L39-L63) | .py | defines: _supports_attn_res_tma, _use_fast, _use_hip_fused, get_cw, _aggregate_fast, _score_kernel, _combine_kernel, _mix_fused … |
| [python/sglang/srt/layers/attn_residual_hip.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/layers/attn_residual_hip.py#L20-L44) | .py | doc: Kimi-K3's gfx950 TP8 column tail into the attention-residual bank: the defines: StagedRead, get_fp32_norm_weight, gather_covers, gather_tail_read |
| [python/sglang/srt/layers/aux_hidden_states.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/layers/aux_hidden_states.py#L17-L41) | .py | doc: Aux hidden states captured for Eagle3/DFlash draft models. defines: AuxHiddenStateList, AuxHiddenStatePacker, pack_aux_hidden_states |
| [python/sglang/srt/layers/clippable_linear.py :L43-L67](../../../../OSS/sglang/python/sglang/srt/layers/clippable_linear.py#L43-L67) | .py | doc: TP-sharded linear wrappers with per-tensor activation clamping. defines: ClippableRowParallelLinear, ClippableColumnParallelLinear, ClippableQKVParallelLinear, ClippableGLUParallelLine… |
| [python/sglang/srt/layers/conv.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/layers/conv.py#L30-L54) | .py | doc: Conv2d/Conv3d layers with unfold+linear optimization for patch embeddings. defines: _tuplify, _check_enable_linear, _reverse_repeat_tuple, _compute_same_padding_for_pad, _validate_conv… |
| [python/sglang/srt/layers/dp_attention.py :L61-L85](../../../../OSS/sglang/python/sglang/srt/layers/dp_attention.py#L61-L85) | .py | defines: deployment_attn_dp_size, dp_gather_width, dp_slot_in, dp_gather_slot, world_dp_gather_enabled, enable_joiner_all_gather, update_dp_attention_post_scale, DpPaddingMode … |
| [python/sglang/srt/layers/dual_gemm.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/layers/dual_gemm.py#L23-L47) | .py | doc: Reusable model-layer integration for the small-batch dual GEMM kernel. defines: DualGemm |
| [python/sglang/srt/layers/engram.py :L100-L124](../../../../OSS/sglang/python/sglang/srt/layers/engram.py#L100-L124) | .py | doc: Engram: gated n-gram hash memory added to the hc residual stream. defines: _cuda_kernels, _needs_fp8_byte_view, _e8m0_to_float, _is_prime, _find_next_prime, build_compressed_token_map,… |
| [python/sglang/srt/layers/engram_staging.py :L36-L60](../../../../OSS/sglang/python/sglang/srt/layers/engram_staging.py#L36-L60) | .py | doc: Scheduler-side staging of DeepSeek-V4.1 engram rows from the shared host table. defines: EngramRowStager |
| [python/sglang/srt/layers/flashinfer_comm_fusion.py :L40-L64](../../../../OSS/sglang/python/sglang/srt/layers/flashinfer_comm_fusion.py#L40-L64) | .py | defines: _mnnvl_supported, _resolve_backend, uses_cutedsl_ar_fusion, resolve_flashinfer_allreduce_fusion_backend, is_flashinfer_allreduce_unavailable, _make_flashinfer_workspace_allocation_… |
| [python/sglang/srt/layers/flashinfer_mnnvl_cutedsl.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/layers/flashinfer_mnnvl_cutedsl.py#L21-L45) | .py | doc: Process-local access to FlashInfer's MNNVL CuTe DSL fusion workspace. defines: _import_kernel_backend, _ht_shard_split, _ht_reduction_warp_order, _ht_shard_major_is_legal, _ht_retarget… |
| [python/sglang/srt/layers/hc_mix_flydsl.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/layers/hc_mix_flydsl.py#L14-L38) | .py | doc: Optional gfx950 HC mix using AITER's FlyDSL fused GEMM epilogues. defines: _aiter_hc_mix_available, flydsl_hc_mix_weights_supported, flydsl_hc_mix_supported, weight_cache_key |
| [python/sglang/srt/layers/host_shared_memory.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/layers/host_shared_memory.py#L16-L40) | .py | defines: HostSharedMemoryManager, _Record, get_host_shared_memory_manager, set_host_shared_memory_manager |
| [python/sglang/srt/layers/hyperconnection.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/layers/hyperconnection.py#L21-L45) | .py | defines: _hc_gate_stream, HyperConnectionConfig, GroupedGemmaRMSNorm, GatedResidual |
| [python/sglang/srt/layers/int4fp8_utils.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/layers/int4fp8_utils.py#L13-L37) | .py | doc: Common utilities for quark. defines: quantize_fp8_scale_tensorwise, quantize_int4_scale_columnwise, pack_int4_to_int32 |
| [python/sglang/srt/layers/joint_schema_head.py :L36-L60](../../../../OSS/sglang/python/sglang/srt/layers/joint_schema_head.py#L36-L60) | .py | doc: Joint schema head of Clef decision checkpoints. defines: LayoutQuestion, max_joint_prompt_tokens, pack_decision_layout, parse_decision_layout, EvidenceRoutingLayer, JointSchemaHead, _a… |
| [python/sglang/srt/layers/layernorm.py :L191-L215](../../../../OSS/sglang/python/sglang/srt/layers/layernorm.py#L191-L215) | .py | doc: Fused operators for normalization layers. defines: _get_aiter_per_group_quant, _forward_with_allreduce_fusion, _forward_with_allreduce_fusion_quant_per_group, _fp8_static_input_scale, … |
| [python/sglang/srt/layers/layernorm_sp.py :L70-L94](../../../../OSS/sglang/python/sglang/srt/layers/layernorm_sp.py#L70-L94) | .py | doc: Megatron-style LayerNorm sequence parallelism (SP, arXiv:2205.05198). defines: is_muse_spark_architecture, initialize_layernorm_sp, layernorm_sp_enabled, runs_sp, stack_rows, _SPForwar… |
| [python/sglang/srt/layers/linear.py :L61-L85](../../../../OSS/sglang/python/sglang/srt/layers/linear.py#L61-L85) | .py | doc: Adapted from https://github.com/vllm-project/vllm/blob/v0.6.4.post1/vllm/model_executor/layers/linear.py defines: ReplicatedParallelGroup, resolve_linear_parallel_group, _LogicalGroup,… |
| [python/sglang/srt/layers/logits_processor.py :L100-L124](../../../../OSS/sglang/python/sglang/srt/layers/logits_processor.py#L100-L124) | .py | doc: Logits processing. defines: _aiter_lm_head_ok, _runtime_optimized_vocab_shards_enabled, _gfx1250_lmhead_applies, SamplingMaskStatus, SamplingMaskOutput, _trace_e2e_logits, get_in_autot… |
| [python/sglang/srt/layers/logprob_processor.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/layers/logprob_processor.py#L34-L58) | .py | defines: LogprobStage, LogprobResult, compute_row_log_normalizer, get_top_logprobs_raw, get_top_logprobs, get_token_ids_logprobs_raw, get_token_ids_logprobs, _top_logprobs … |
| [python/sglang/srt/layers/logsumexp.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/layers/logsumexp.py#L28-L52) | .py | doc: Single-pass online row logsumexp, optionally fused with a small top-k. defines: _accumulate_block_lse, _combine_lse, _row_logsumexp_kernel, row_logsumexp, _fpval_to_key, _key_to_fpval,… |
| [python/sglang/srt/layers/model_parallel.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/layers/model_parallel.py#L27-L51) | .py | doc: Common utilities for torch model parallelism. defines: _shard_tensor, ColwiseParallelSharded, RowwiseParallelMaybeWait, tensor_parallel, apply_torch_tp |
| [python/sglang/srt/layers/modelopt_utils.py :L33-L45](../../../../OSS/sglang/python/sglang/srt/layers/modelopt_utils.py#L33-L45) | .py | doc: ModelOpt related constants defines: canonicalize_modelopt_quant_algo |
| [python/sglang/srt/layers/mori_gemm_ar.py :L64-L88](../../../../OSS/sglang/python/sglang/srt/layers/mori_gemm_ar.py#L64-L88) | .py | doc: Fused GEMM + all-reduce for DeepSeek-V4.1-Flash ``wo_b`` on ROCm gfx950, via mori cco. defines: mxfp8_shape, mxfp8_route, mxfp8_ready, release_mori_weight, release_all_prepared, mori_w… |
| [python/sglang/srt/layers/mova.py :L32-L56](../../../../OSS/sglang/python/sglang/srt/layers/mova.py#L32-L56) | .py | doc: Inference primitives for mixture-of-value attention (MoVA). defines: _prepare_mova_moe_config, mova_router_topk, routed_linear_reference, _fake_mova_routed_linear_cuda, _routed_linear_… |
| [python/sglang/srt/layers/multi_gate.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/layers/multi_gate.py#L16-L40) | .py | defines: multi_gate_kernel, _kernel_config, create_multi_gate_mm_indices, multi_gate_triton_kernel |
| [python/sglang/srt/layers/n_gram_embedding.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/layers/n_gram_embedding.py#L20-L44) | .py | defines: NgramEmbedding |
| [python/sglang/srt/layers/offloader.py :L33-L57](../../../../OSS/sglang/python/sglang/srt/layers/offloader.py#L33-L57) | .py | defines: BaseOffloader, NoopOffloader, get_offloader, set_offloader, create_offloader, _get_offloaded_device_state, _get_resident_parameter_ids, OffloaderV1 … |
| [python/sglang/srt/layers/parameter.py :L33-L57](../../../../OSS/sglang/python/sglang/srt/layers/parameter.py#L33-L57) | .py | doc: Adapted from https://github.com/vllm-project/vllm/blob/v0.6.4.post1/vllm/model_executor/parameter.py defines: _dtype_rank, copy_with_check, BasevLLMParameter, _ColumnvLLMParameter, Row… |
| [python/sglang/srt/layers/pointer_head.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/layers/pointer_head.py#L21-L45) | .py | doc: Pointer head of Kev decision checkpoints. defines: PointerPooler |
| [python/sglang/srt/layers/pooler.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/layers/pooler.py#L21-L45) | .py | defines: PoolingType, EmbeddingPoolerOutput, pool_hidden_states, pool_at_delimiter_positions, pool_at_positions, score_and_pool, _disable_normalize_embedding, Pooler … |
| [python/sglang/srt/layers/radix_attention.py :L52-L76](../../../../OSS/sglang/python/sglang/srt/layers/radix_attention.py#L52-L76) | .py | doc: Radix attention. defines: AttentionType, RadixAttention |
| [python/sglang/srt/layers/radix_linear_attention.py :L40-L64](../../../../OSS/sglang/python/sglang/srt/layers/radix_linear_attention.py#L40-L64) | .py | doc: Radix linear attention. defines: RadixLinearAttention, _linear_attention_with_output_impl, _linear_extend_in_graph |
| [python/sglang/srt/layers/rocm_linear_utils.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/layers/rocm_linear_utils.py#L30-L54) | .py | defines: aiter_dsv3_router_gemm, rocm_dsv3_router_split_k, get_dsv3_gemm_output_zero_allocator_size |
| [python/sglang/srt/layers/sampler.py :L89-L113](../../../../OSS/sglang/python/sglang/srt/layers/sampler.py#L89-L113) | .py | defines: _trace_e2e_sampler, _SamplingMaskCapture, _select_sampling_mask_rows, Sampler, register_sampler_backend, create_sampler, top_k_top_p_min_p_filter_sorted_probs_torch, top_k_top_p_mi… |
| [python/sglang/srt/layers/sampling_renorm.py :L36-L60](../../../../OSS/sglang/python/sglang/srt/layers/sampling_renorm.py#L36-L60) | .py | doc: Which top-p / top-k renorm variant runs. defines: _flashinfer_has_deterministic, renorm_deterministic, _top_p_renorm_prob, _top_k_renorm_prob, min_p_renorm_prob |
| [python/sglang/srt/layers/sparse_pooler.py :L12-L36](../../../../OSS/sglang/python/sglang/srt/layers/sparse_pooler.py#L12-L36) | .py | defines: SparseEmbeddingOutput, SparsePooler |
| [python/sglang/srt/layers/vocab_parallel_embedding.py :L52-L76](../../../../OSS/sglang/python/sglang/srt/layers/vocab_parallel_embedding.py#L52-L76) | .py | defines: pad_vocab_size, vocab_range_from_per_partition_vocab_size, vocab_range_from_global_vocab_size, VocabParallelEmbeddingShardIndices, get_masked_input_and_mask, get_embedding_tp_kwarg… |
| [python/sglang/srt/layers/zero_copy_context.py :L8-L32](../../../../OSS/sglang/python/sglang/srt/layers/zero_copy_context.py#L8-L32) | .py | defines: ZeroCopyContext, set_moe_output, get_moe_output, get_moe_output_spec |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
