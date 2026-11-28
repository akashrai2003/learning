# Kernel operation wrappers: attention/flash attn

**Scope:** python/sglang/kernels/ops/attention/flash_attn · **Tracked files:** 41 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 41 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/attention/flash_attn/__init__.py](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/kernels/ops/attention/flash_attn/cute/.flake8 :L1-L4](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/.flake8#L1-L4) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/ops/attention/flash_attn/cute/AUTHORS :L1-L8](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/AUTHORS#L1-L8) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/ops/attention/flash_attn/cute/LICENSE :L1-L25](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/LICENSE#L1-L25) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/ops/attention/flash_attn/cute/MANIFEST.in :L1-L5](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/MANIFEST.in#L1-L5) | .in | .in file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/ops/attention/flash_attn/cute/README.md :L1-L25](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/README.md#L1-L25) | .md | Headings: FlashAttention-4 (CuTeDSL); Installation; Usage; Development |
| [python/sglang/kernels/ops/attention/flash_attn/cute/__init__.py :L1-L20](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/__init__.py#L1-L20) | .py | doc: Flash Attention CUTE (CUDA Template Engine) implementation. |
| [python/sglang/kernels/ops/attention/flash_attn/cute/ampere_helpers.py :L8-L32](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/ampere_helpers.py#L8-L32) | .py | defines: get_smem_layout_atom, gemm, gemm_rs |
| [python/sglang/kernels/ops/attention/flash_attn/cute/batch_invariance.py :L10-L16](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/batch_invariance.py#L10-L16) | .py | doc: Process-wide so it need not thread through the autograd entry points. Set defines: set_batch_invariant, is_batch_invariant |
| [python/sglang/kernels/ops/attention/flash_attn/cute/blackwell_helpers.py :L13-L37](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/blackwell_helpers.py#L13-L37) | .py | defines: _tcgen05_mma_kind, gemm_w_idx, gemm_ptx_w_idx, gemm, i64_to_i32x2, gemm_ptx, gemm_ptx_loop, gemm_ptx_partial … |
| [python/sglang/kernels/ops/attention/flash_attn/cute/block_info.py :L16-L40](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/block_info.py#L16-L40) | .py | defines: BlockInfo |
| [python/sglang/kernels/ops/attention/flash_attn/cute/block_sparse_utils.py :L27-L51](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/block_sparse_utils.py#L27-L51) | .py | doc: Block-sparse runtime utilities for CUTE DSL kernels. defines: _get_curr_blocksparse_tensors_varlen, _get_curr_blocksparse_tensors, get_curr_blocksparse_tensors, load_block_list, finish… |
| [python/sglang/kernels/ops/attention/flash_attn/cute/block_sparsity.py :L16-L40](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/block_sparsity.py#L16-L40) | .py | doc: Block-sparsity utilities for FlexAttention defines: ceildiv, BlockSparseTensors, BlockSparseTensorsTorch, _ordered_to_dense_simple, compute_dq_write_order, compute_dq_write_order_from_… |
| [python/sglang/kernels/ops/attention/flash_attn/cute/copy_utils.py :L17-L41](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/copy_utils.py#L17-L41) | .py | defines: cvt_copy, load_s2r, get_copy_atom, make_tmem_copy, copy, tiled_copy_1d, tiled_copy_2d, atomic_add_fp32x4 … |
| [python/sglang/kernels/ops/attention/flash_attn/cute/cu_blocks_kernels.py :L9-L33](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/cu_blocks_kernels.py#L9-L33) | .py | defines: CuSeqlensToBlocksKernel |
| [python/sglang/kernels/ops/attention/flash_attn/cute/cute_dsl_ptxas.py :L24-L48](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/cute_dsl_ptxas.py#L24-L48) | .py | doc: System ptxas replacement for CUTLASS DSL. defines: _log, _get_ptx, _compile_ptx, _patched_load_cuda_library, patch |
| [python/sglang/kernels/ops/attention/flash_attn/cute/cute_dsl_utils.py :L35-L59](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/cute_dsl_utils.py#L35-L59) | .py | defines: get_max_active_clusters, get_device_capacity, assume_strides_aligned, assume_tensor_aligned, to_cute_tensor, to_cute_aux_tensor, get_aux_tensor_metadata, get_broadcast_dims … |
| [python/sglang/kernels/ops/attention/flash_attn/cute/fa_logging.py :L38-L62](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/fa_logging.py#L38-L62) | .py | doc: Unified FlashAttention logging controlled by a single ``FA_LOG_LEVEL`` env var. defines: _parse_log_level, _configure_default_handler, get_fa_log_level, set_fa_log_level, fa_log, fa_pr… |
| [python/sglang/kernels/ops/attention/flash_attn/cute/fast_math.py :L9-L21](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/fast_math.py#L9-L21) | .py | defines: clz |
| [python/sglang/kernels/ops/attention/flash_attn/cute/flash_fwd.py :L48-L72](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/flash_fwd.py#L48-L72) | .py | defines: FlashAttentionForwardBase, FlashAttentionForwardSm80, __getattr__ |
| [python/sglang/kernels/ops/attention/flash_attn/cute/flash_fwd_combine.py :L22-L46](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/flash_fwd_combine.py#L22-L46) | .py | defines: FlashAttentionForwardCombine |
| [python/sglang/kernels/ops/attention/flash_attn/cute/flash_fwd_mla_sm100.py :L41-L65](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/flash_fwd_mla_sm100.py#L41-L65) | .py | defines: FlashAttentionMLAForwardSm100 |
| [python/sglang/kernels/ops/attention/flash_attn/cute/flash_fwd_sm100.py :L192-L216](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/flash_fwd_sm100.py#L192-L216) | .py | defines: DescaleTensors, SfS2TCopies, FlashAttentionForwardSm100 |
| [python/sglang/kernels/ops/attention/flash_attn/cute/flash_fwd_sm100_bias_decode.py :L55-L79](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/flash_fwd_sm100_bias_decode.py#L55-L79) | .py | defines: choose_swa_prediction_tile, cvt_bf16x2_ue8m0x2, cvt_tensor_ue8m0_to_bf16, FlashAttentionDecodeSm100Bias, paged_rel_bias_decode |
| [python/sglang/kernels/ops/attention/flash_attn/cute/flash_fwd_sm90.py :L59-L83](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/flash_fwd_sm90.py#L59-L83) | .py | defines: FlashAttentionForwardSm90 |
| [python/sglang/kernels/ops/attention/flash_attn/cute/interface.py :L76-L100](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/interface.py#L76-L100) | .py | defines: _parse_arch_str, _get_device_arch, _get_device_num_sms, _validate_head_dims, FwdConfig, _tile_size_fwd_sm90, maybe_contiguous, _validate_tensor … |
| [python/sglang/kernels/ops/attention/flash_attn/cute/mask.py :L23-L47](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/mask.py#L23-L47) | .py | defines: call_mask_mod, r2p_bitmask_below, r2p_bitmask_above, mask_r2p_lambda, sm90_col_to_r2p_idx, row_to_r2p_idx, apply_packed_mask_chunk, AttentionMask … |
| [python/sglang/kernels/ops/attention/flash_attn/cute/mma_sm100_desc.py :L16-L40](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/mma_sm100_desc.py#L16-L40) | .py | defines: Major, ScaleIn, Saturate, CFormat, F16F32Format, S8Format, MXF8F6F4Format, MaxShift … |
| [python/sglang/kernels/ops/attention/flash_attn/cute/named_barrier.py :L6-L30](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/named_barrier.py#L6-L30) | .py | defines: NamedBarrierFwd, NamedBarrierFwdSm100, NamedBarrierBwd, NamedBarrierBwdSm100, NamedBarrierFwdSm100_MLA2CTA |
| [python/sglang/kernels/ops/attention/flash_attn/cute/pack_gqa.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/pack_gqa.py#L14-L38) | .py | defines: pack_gqa_layout, make_packgqa_tiled_tma_atom, unpack_gqa_layout, PackGQA |
| [python/sglang/kernels/ops/attention/flash_attn/cute/paged_kv.py :L16-L40](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/paged_kv.py#L16-L40) | .py | defines: PagedKVManager |
| [python/sglang/kernels/ops/attention/flash_attn/cute/pipeline.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/pipeline.py#L20-L44) | .py | defines: _override_create, _make_state, PipelineStateSimple, make_pipeline_state, _call_with_elect_one, _PipelineIndexPhaseMixin, NamedBarrier, PipelineAsync … |
| [python/sglang/kernels/ops/attention/flash_attn/cute/pyproject.toml :L1-L25](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/pyproject.toml#L1-L25) | .toml | Config sections/keys: build-system, project, project.optional-dependencies, project.urls, tool.setuptools, tool.setuptools_scm, [tool.uv.index, tool.uv.sources, tool.ruff, tool.ruff.lint |
| [python/sglang/kernels/ops/attention/flash_attn/cute/seqlen_info.py :L17-L41](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/seqlen_info.py#L17-L41) | .py | defines: SeqlenInfo, SeqlenInfoQK, SeqlenInfoQKNewK |
| [python/sglang/kernels/ops/attention/flash_attn/cute/shearing_bias.py :L24-L48](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/shearing_bias.py#L24-L48) | .py | defines: ShearingBias |
| [python/sglang/kernels/ops/attention/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py :L51-L75](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L51-L75) | .py | defines: BlackwellFusedMultiHeadAttentionForward |
| [python/sglang/kernels/ops/attention/flash_attn/cute/softmax.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/softmax.py#L20-L44) | .py | defines: call_score_mod, call_score_mod_bwd, Softmax, SoftmaxSm100, floor_if_packed, apply_score_mod_inner, apply_score_mod_bwd_inner |
| [python/sglang/kernels/ops/attention/flash_attn/cute/testing.py :L13-L37](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/testing.py#L13-L37) | .py | defines: IndexFirstAxis, IndexPutFirstAxis, unpad_input, pad_input, generate_random_padding_mask, generate_qkv, construct_local_mask, construct_chunk_mask … |
| [python/sglang/kernels/ops/attention/flash_attn/cute/tile_scheduler.py :L37-L61](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/tile_scheduler.py#L37-L61) | .py | defines: SchedulingMode, ClcState, WorkTileInfo, TileSchedulerProtocol, TileSchedulerArguments, SingleTileScheduler, StaticPersistentTileScheduler, SingleTileLPTScheduler … |
| [python/sglang/kernels/ops/attention/flash_attn/cute/topk_gather_kv.py :L18-L42](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/topk_gather_kv.py#L18-L42) | .py | defines: CpasyncGatherKVManager |
| [python/sglang/kernels/ops/attention/flash_attn/cute/utils.py :L21-L45](../../../../OSS/sglang/python/sglang/kernels/ops/attention/flash_attn/cute/utils.py#L21-L45) | .py | defines: AuxData, _is_cuda_12, _get_use_clc_scheduler_default, _get_disable_2cta_default, _compute_base_hash, hash_callable, create_softcap_scoremod, create_softcap_scoremod_bwd … |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
