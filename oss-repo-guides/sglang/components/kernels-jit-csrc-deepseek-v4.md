# JIT kernels: csrc/deepseek v4

**Scope:** python/sglang/kernels/jit/csrc/deepseek_v4 · **Tracked files:** 31 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 31 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/deepseek_v4/block_amax.cuh :L24-L48](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/block_amax.cuh#L24-L48) | .cuh | Native symbols: BlockAmaxConfig, BlockAmaxParams, BlockAmaxKernel, __launch_bounds__, amax8_varlen_kernel |
| [python/sglang/kernels/jit/csrc/deepseek_v4/c1.cuh :L26-L50](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/c1.cuh#L26-L50) | .cuh | Native symbols: Compress1DecodeParams, FlashCompress1Kernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/deepseek_v4/c128_online_v2.cuh :L34-L58](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/c128_online_v2.cuh#L34-L58) | .cuh | Native symbols: Compress128OnlineDecodeParams, Compress128OnlinePrefillParams, Compress128SharedBuffer, FlashCompress128OnlineKernel, OnlineDecodePlanParams, OnlinePrefillStage0Params, Onli… |
| [python/sglang/kernels/jit/csrc/deepseek_v4/c128_v2.cuh :L41-L65](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/c128_v2.cuh#L41-L65) | .cuh | Native symbols: C128Config, C128Trait, Compress128DecodeParams, Compress128PrefillParams, FlashCompress128Kernel |
| [python/sglang/kernels/jit/csrc/deepseek_v4/c2.cuh :L27-L51](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/c2.cuh#L27-L51) | .cuh | Native symbols: Compress2DecodeParams, class, FlashCompress2Kernel, StoreRequests, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/deepseek_v4/c4_v2.cuh :L45-L69](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/c4_v2.cuh#L45-L69) | .cuh | Native symbols: Compress4DecodeParams, Compress4PrefillParams, C4Trait, FlashCompress4Kernel |
| [python/sglang/kernels/jit/csrc/deepseek_v4/c_plan.cuh :L40-L64](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/c_plan.cuh#L40-L64) | .cuh | Native symbols: Prefill0Params, Prefill1Params, DecodeParams, Prefill1ParamsLegacy, DecodeParamsLegacy, __launch_bounds__, plan_compress_prefill_kernel_1, plan_compress_decode_kernel |
| [python/sglang/kernels/jit/csrc/deepseek_v4/candidate_block_table.cuh :L30-L54](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/candidate_block_table.cuh#L30-L54) | .cuh | Native symbols: CandidateBlockTableConfig, WriteItem, Smem, CandidateBlockTableParams, CandidateBlockTableKernel, __launch_bounds__, sort_blocks_transform |
| [python/sglang/kernels/jit/csrc/deepseek_v4/flashmla_sched_meta.cuh :L39-L63](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/flashmla_sched_meta.cuh#L39-L63) | .cuh | Native symbols: Schedule, Params, serial_smem_ints, parallel_walk_smem_ints, windowed_smem_ints, ceil_div_i, ceil_to_i, last_le_index |
| [python/sglang/kernels/jit/csrc/deepseek_v4/fp4_indexer_rope.cuh :L25-L49](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/fp4_indexer_rope.cuh#L25-L49) | .cuh | Native symbols: IndexKParams, IndexQParams, IndexPacked, IndexKKernel, IndexQKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/deepseek_v4/fp4_indexer_rope_hip.cuh :L16-L40](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/fp4_indexer_rope_hip.cuh#L16-L40) | .cuh | Native symbols: IndexKSplitParams, FlashIndexKSplitKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/deepseek_v4/fp8_cvt.cuh :L21-L45](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/fp8_cvt.cuh#L21-L45) | .cuh | Native symbols: cvt_fp8_e4m3_kernel, cvt_fp8_e4m3 |
| [python/sglang/kernels/jit/csrc/deepseek_v4/fp8_wo_a_group_major_quant.cuh :L60-L84](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/fp8_wo_a_group_major_quant.cuh#L60-L84) | .cuh | Native symbols: FP8WoAQuantParams, FP8WoAGroupMajorQuantUE8M0Kernel, FP8WoAGroupMajorQuantUE8M0RopeKernel, fp8_wo_a_group_major_quant_ue8m0_kernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/deepseek_v4/fused_norm_rope.cuh :L24-L48](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/fused_norm_rope.cuh#L24-L48) | .cuh | Native symbols: FusedNormRopeParams, class, FusedNormRopeKernel, fused_norm_rope |
| [python/sglang/kernels/jit/csrc/deepseek_v4/fused_norm_rope_v2.cuh :L42-L66](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/fused_norm_rope_v2.cuh#L42-L66) | .cuh | Native symbols: FusedNormRopeStoreParams, class, FusedNormRopeKernel |
| [python/sglang/kernels/jit/csrc/deepseek_v4/hash_topk.cuh :L18-L42](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/hash_topk.cuh#L18-L42) | .cuh | Native symbols: MoEHashTopKParams, TopKParams, HashTopKKernel, MaskKernel, moe_hash_topk_fused, mask_topk_ids_padded_region |
| [python/sglang/kernels/jit/csrc/deepseek_v4/main_norm_rope.cuh :L71-L95](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/main_norm_rope.cuh#L71-L95) | .cuh | Native symbols: FusedQNormRopeParams, FusedQNormRopeKernel, FusedKNormRopeFlashMLAParams, FusedKNormRopeFlashMLAKernel, FusedQIndexerRopeHadamardQuantParams, FusedQIndexerRopeHadamardQuantK… |
| [python/sglang/kernels/jit/csrc/deepseek_v4/mega_moe_pre_dispatch.cuh :L26-L50](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/mega_moe_pre_dispatch.cuh#L26-L50) | .cuh | Native symbols: MegaMoEPreDispatchParams, MegaMoEPreDispatchKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/deepseek_v4/mhc_boundary_gfx95.cuh :L33-L57](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/mhc_boundary_gfx95.cuh#L33-L57) | .cuh | Native symbols: Params, HcBoundaryPrefillKernel, wait_vmcnt0, wait_lgkmcnt0, lo_bf16, hi_bf16, unpack_bf16x2, pack_bf16x2 |
| [python/sglang/kernels/jit/csrc/deepseek_v4/mhc_post_combine_norm_decode.cuh :L42-L66](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/mhc_post_combine_norm_decode.cuh#L42-L66) | .cuh | Native symbols: MhcPostCombineNormDecodeParams, MhcPostCombineNormDecode, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/deepseek_v4/mhc_post_combine_norm_prefill.cuh :L18-L42](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/mhc_post_combine_norm_prefill.cuh#L18-L42) | .cuh | Native symbols: MhcPostCombineNormPrefillParams, MhcPostCombineNormPrefill, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/deepseek_v4/mxfp8_gemv_gfx95.cuh :L78-L102](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/mxfp8_gemv_gfx95.cuh#L78-L102) | .cuh | Native symbols: Mxfp8GemvGfx950Kernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/deepseek_v4/online_c128_mtp.cuh :L23-L47](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/online_c128_mtp.cuh#L23-L47) | .cuh | Native symbols: OnlineC128MTPWritePrefixParams, OnlineC128MTPMarkPendingParams, OnlineC128MTPCommitPendingParams, OnlineC128MTPWritePrefixKernel, OnlineC128MTPMarkPendingKernel, OnlineC128M… |
| [python/sglang/kernels/jit/csrc/deepseek_v4/paged_mqa_metadata.cuh :L36-L60](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/paged_mqa_metadata.cuh#L36-L60) | .cuh | Native symbols: MetadataParams, IndexerMetadataKernel, __launch_bounds__, paged_mqa_metadata_tiny_kernel, paged_mqa_metadata_small_kernel, phase1_tile_scan_kernel, schedule_from_tiles_kernel |
| [python/sglang/kernels/jit/csrc/deepseek_v4/rope.cuh :L18-L42](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/rope.cuh#L18-L42) | .cuh | Native symbols: FusedQKRopeParams, FusedQKRopeKernel, __launch_bounds__, deepseek_rope_kernel |
| [python/sglang/kernels/jit/csrc/deepseek_v4/silu_and_mul_masked_post_quant.cuh :L25-L49](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/silu_and_mul_masked_post_quant.cuh#L25-L49) | .cuh | Native symbols: SiluMulQuantVarlenParams, SiluAndMulClampParams, SiluAndMulMaskedPostQuantKernel, SiluAndMulClampKernel, SiluMulQuantContigParams, SiluAndMulContigPostQuantKernel, __launch_… |
| [python/sglang/kernels/jit/csrc/deepseek_v4/store.cuh :L28-L52](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/store.cuh#L28-L52) | .cuh | Native symbols: FusedStoreCacheParam, FusedStoreCacheV41Param, FusedStoreCacheFlashMLAKernel, FusedStoreCacheIndexerKernel, fused_store_flashmla_cache, fused_store_flashmla_cache_v41, fused… |
| [python/sglang/kernels/jit/csrc/deepseek_v4/topk_bf16_small.cuh :L40-L64](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/topk_bf16_small.cuh#L40-L64) | .cuh | Native symbols: TopKBF16Config, Smem, TopKBF16Params, TopKBF16Pivot, TopKBF16Kernel, __launch_bounds__, topk_bf16_small_kernel |
| [python/sglang/kernels/jit/csrc/deepseek_v4/topk_v1.cuh :L31-L55](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/topk_v1.cuh#L31-L55) | .cuh | Native symbols: TopKParams, TopKKernel, topk_transform_kernel |
| [python/sglang/kernels/jit/csrc/deepseek_v4/topk_v2.cuh :L47-L71](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/topk_v2.cuh#L47-L71) | .cuh | Native symbols: class, alignas, PageTransform, TopKPagedParams, TopKRaggedParams, TopKRaggedKpoolParams, TopKCandidatesParams, TopKPackedParams |
| [python/sglang/kernels/jit/csrc/deepseek_v4/wo_a_fused.cuh :L185-L209](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/deepseek_v4/wo_a_fused.cuh#L185-L209) | .cuh | Native symbols: WoATrait, alignas, Warp, Barrier, __cluster_dims__ |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
