# SRT layers: attention / dsa

**Scope:** python/sglang/srt/layers/attention/dsa · **Tracked files:** 26 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Walk model call → RadixAttention → backend registry/selector → metadata preparation → selected backend → kernel wrapper. Compare prefill/decode and eager/CUDA-graph paths; metadata ownership must match KV page layout and the kernel’s shape/dtype contract. Backend-specific tests establish device qualifications.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 26 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/attention/dsa/dsa_backend_hip.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/dsa_backend_hip.py#L27-L51) | .py | doc: Kimi-K3.1 ROCm DSA partials over this rank's fp8_ds_mla shard. defines: sharded_index_k_ctx_lens, forward_triton_dcp_partial, dcp_gather_kv_cache |
| [python/sglang/srt/layers/attention/dsa/dsa_backend_kpool.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/dsa_backend_kpool.py#L29-L53) | .py | defines: _KPoolForwardInputs, DeepseekSparseAttnBackendKPoolMixin |
| [python/sglang/srt/layers/attention/dsa/dsa_backend_mtp_precompute.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/dsa_backend_mtp_precompute.py#L26-L50) | .py | doc: Multi-step precompute utilities for Native Sparse Attention backend. defines: PrecomputedMetadata, compute_cu_seqlens, DeepseekSparseAttnBackendMTPPrecomputeMixin |
| [python/sglang/srt/layers/attention/dsa/dsa_dcp.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/dsa_dcp.py#L22-L46) | .py | defines: trtllm_rows_per_call, DcpPageTableCache, localize_dcp_page_table, dcp_trtllm_sparse_attention, dcp_split_rows, dcp_all_gather_rows_ |
| [python/sglang/srt/layers/attention/dsa/dsa_dcp_sharded.py :L70-L94](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/dsa_dcp_sharded.py#L70-L94) | .py | doc: DSA indexer top-k under decode context parallelism (DCP). defines: _side_stream, DcpCandidateAllGather, init_dcp_candidate_all_gather, DcpTopKMerge, init_dcp_topk_merge, _fill_visible_… |
| [python/sglang/srt/layers/attention/dsa/dsa_dcp_sharded_hip.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/dsa_dcp_sharded_hip.py#L21-L45) | .py | doc: DSA under DCP on ROCm: the indexer top-k as the exact merge of defines: _local_candidates, DcpTopKHip, dcp_global_topk, request_rows_plan, _as_words, dcp_gather_request_rows, fill_capt… |
| [python/sglang/srt/layers/attention/dsa/dsa_fp4_indexer.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/dsa_fp4_indexer.py#L27-L51) | .py | defines: Fp4Indexer, dsa_indexer_cls |
| [python/sglang/srt/layers/attention/dsa/dsa_indexer.py :L116-L140](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/dsa_indexer.py#L116-L140) | .py | defines: _decline_fused, _IndexerTpSplit, _broadcast_indexer_topk_from_rank0_impl, _broadcast_indexer_topk_from_rank0, _make_eager_idle_topk_result, _index_k_write_targets, _index_k_dcp, ro… |
| [python/sglang/srt/layers/attention/dsa/dsa_indexer_hip.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/dsa_indexer_hip.py#L25-L49) | .py | doc: ROCm DSA index-K sharding and shared-request target-verify logits. defines: _PerForwardMemo, _localize_store_loc, dcp_local_store_loc, store_fp4_index_k, paged_logits_persistent_schedu… |
| [python/sglang/srt/layers/attention/dsa/dsa_indexer_kpool.py :L73-L97](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/dsa_indexer_kpool.py#L73-L97) | .py | defines: _should_fuse_kpool_topk, _topk_v2_plan_for, _slice_rows, _mqa_logits_row_chunks, IndexerKPool |
| [python/sglang/srt/layers/attention/dsa/dsa_indexer_metadata.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/dsa_indexer_metadata.py#L21-L45) | .py | defines: BaseIndexerMetadata, DSAIndexerMetadata |
| [python/sglang/srt/layers/attention/dsa/dsa_metadata_manager.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/dsa_metadata_manager.py#L31-L55) | .py | doc: DSA metadata fusion selection and MTP replay reuse. defines: kpool_metadata_fusion_supported, DSAMetadataManagementMixin |
| [python/sglang/srt/layers/attention/dsa/dsa_npu_indexer.py :L36-L60](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/dsa_npu_indexer.py#L36-L60) | .py | defines: _create_hadamard_128_cpu, create_npu_hadamard_128, _quantize_npu_indexer_activation, plan_indexer_query_shard, _IndexerQueryShard, _build_indexer_query_shard, _get_indexer_query_sh… |
| [python/sglang/srt/layers/attention/dsa/dsa_prefill_cuda_graph.py :L36-L60](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/dsa_prefill_cuda_graph.py#L36-L60) | .py | defines: _is_in_piecewise_or_breakable_cuda_graph, pcg_dsa_indexer_prefill_split, _dsa_indexer_prefill_on_capture |
| [python/sglang/srt/layers/attention/dsa/dsa_token_shard.py :L45-L69](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/dsa_token_shard.py#L45-L69) | .py | doc: Runtime gate and tensor plumbing for DSA token sharding. defines: dsa_token_shard_enabled, get_dsa_token_shard_plan, _build_dsa_token_shard_plan, dsa_token_shard_cumulative_query_lens,… |
| [python/sglang/srt/layers/attention/dsa/dsa_token_shard_layout.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/dsa_token_shard_layout.py#L29-L53) | .py | doc: Pure index math for splitting an extend batch's tokens across the defines: DsaTokenShardPlan, plan_dsa_token_shard, cumulative |
| [python/sglang/srt/layers/attention/dsa/dsa_topk_backend.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/dsa_topk_backend.py#L20-L44) | .py | defines: TopkTransformMethod, DSATopKBackend, _topk_unfused, _topk_transform_v2_paged, _topk_transform_v2_packed, _topk_transform_v2_ragged, _build_flashinfer_paged_args, _flashinfer_tie_br… |
| [python/sglang/srt/layers/attention/dsa/gfx950_fused_indexer.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/gfx950_fused_indexer.py#L34-L58) | .py | doc: Marshals production tensors into the four fused kernels' ABIs and owns the defines: supported_hardware, model_shape_supported, _Workspace, _workspace_key, prealloc_workspace, Gfx950Fus… |
| [python/sglang/srt/layers/attention/dsa/head_gate.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/head_gate.py#L1-L25) | .py | Python definitions: _scale_head_gate_graph_fake_impl, scale_head_gate_graph, _logits_head_gate_graph_fake_impl, logits_head_gate_graph |
| [python/sglang/srt/layers/attention/dsa/indexer_prologue_hip.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/indexer_prologue_hip.py#L18-L42) | .py | doc: Kimi-K3.1 NoPE indexer prologue for gfx950 decode and target verify. defines: make_rocm_nope_prologue, RocmNoPEPrologue |
| [python/sglang/srt/layers/attention/dsa/kpool_fp8_index.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/kpool_fp8_index.py#L21-L45) | .py | defines: _preshuffle_tile, _kpool_cache_k_offsets, kpool_max_closed_pools, build_pooled_page_table_64, gather_index_k_scale_prefix_into, _gather_index_k_scale_prefix_into_kernel, kpool_buil… |
| [python/sglang/srt/layers/attention/dsa/kpool_plan.py :L33-L57](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/kpool_plan.py#L33-L57) | .py | defines: _get_ragged_scratch, PoolWriteRows, TailWriteRows, KPoolExtendPlan, KPoolWritePlan, _is_kpool_layout_enabled, _KPoolCpuPlan, _KPoolDecompose … |
| [python/sglang/srt/layers/attention/dsa/kpool_prefill_cuda_graph.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/kpool_prefill_cuda_graph.py#L14-L38) | .py | doc: Breakable prefill bridge for the request-dependent pooled-key indexer. defines: _kpool_indexer_prefill_with_output |
| [python/sglang/srt/layers/attention/dsa/paged_mqa_logits_backend.py :L9-L33](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/paged_mqa_logits_backend.py#L9-L33) | .py | defines: DSAPagedMQALogitsBackend |
| [python/sglang/srt/layers/attention/dsa/prims_ts.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/prims_ts.py#L28-L52) | .py | doc: FlashInfer Prims-TS sparse MLA for the DSA backend (``prims_ts``). defines: _plan_capacity, check_prims_ts_sparse_mla_support, PrimsTSSparseMLA |
| [python/sglang/srt/layers/attention/dsa/utils.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsa/utils.py#L37-L61) | .py | defines: aiter_can_use_preshuffle_paged_mqa, gfx950_fused_indexer_runtime_ok, gfx950_model_shape_supported, hadamard_preserved, compute_dsa_seqlens, should_remap_pd_dsa_seed_to_local_slots,… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
