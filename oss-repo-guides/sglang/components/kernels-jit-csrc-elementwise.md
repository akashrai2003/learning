# JIT kernels: csrc/elementwise

**Scope:** python/sglang/kernels/jit/csrc/elementwise · **Tracked files:** 25 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 25 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/elementwise/activation.cuh :L17-L41](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/activation.cuh#L17-L41) | .cuh | Native symbols: class, ActivationParams, UnaryActivationParams, ActivationKernel, act_and_mul_kernel, act_kernel, silu_rounding_table_kernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/elementwise/add3.cuh :L13-L37](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/add3.cuh#L13-L37) | .cuh | Native symbols: Add3Params, Add3Kernel, add3_kernel |
| [python/sglang/kernels/jit/csrc/elementwise/add_constant.cuh :L24-L48](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/add_constant.cuh#L24-L48) | .cuh | Native symbols: add_constant_kernel, add_constant_vectorized_kernel, is_aligned_for_vector, add_constant |
| [python/sglang/kernels/jit/csrc/elementwise/adler32_checksum.cuh :L39-L63](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/adler32_checksum.cuh#L39-L63) | .cuh | Native symbols: Adler32State, Adler32StridedKernel, Adler32ReduceKernel, adler32_identity, adler32_compute, adler32_combine, adler32_block_reduce, adler32_strided_kernel |
| [python/sglang/kernels/jit/csrc/elementwise/bias_gelu.cuh :L25-L49](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/bias_gelu.cuh#L25-L49) | .cuh | Native symbols: bias_gelu_tanh_kernel, bias_gelu_tanh |
| [python/sglang/kernels/jit/csrc/elementwise/clamp_position.cuh :L15-L39](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/clamp_position.cuh#L15-L39) | .cuh | Native symbols: ClampPosition, clamp_position_kernel |
| [python/sglang/kernels/jit/csrc/elementwise/concat_mla.cuh :L19-L43](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/concat_mla.cuh#L19-L43) | .cuh | Native symbols: ConcatMlaKKernel, ConcatMlaAbsorbQKernel, concat_mla_k_kernel, concat_mla_absorb_q_kernel |
| [python/sglang/kernels/jit/csrc/elementwise/fast_topk.cuh :L20-L44](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/fast_topk.cuh#L20-L44) | .cuh | Native symbols: FastTopKParams, FastTopKKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/elementwise/fused_eh_norm.cuh :L14-L38](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/fused_eh_norm.cuh#L14-L38) | .cuh | Native symbols: FusedEHNormParams, FusedEHNormKernel, fused_eh_norm_kernel |
| [python/sglang/kernels/jit/csrc/elementwise/fused_metadata_copy.cuh :L47-L71](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/fused_metadata_copy.cuh#L47-L71) | .cuh | Native symbols: ForwardModeEnum, SourcePointers, DestinationPointers, FusedMetadataCopyParams, FusedMetadataCopyMultiParams, FusedMetadataCopyKernel, FusedMetadataCopyMultiKernel, fused_met… |
| [python/sglang/kernels/jit/csrc/elementwise/fused_qknorm_rope.cuh :L43-L67](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/fused_qknorm_rope.cuh#L43-L67) | .cuh | Native symbols: compute_freq, fusedQKNormRopeKernel, fused_qk_norm_rope |
| [python/sglang/kernels/jit/csrc/elementwise/grouped_gemma_rmsnorm.cuh :L14-L38](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/grouped_gemma_rmsnorm.cuh#L14-L38) | .cuh | Native symbols: GroupedGemmaRMSNormParams, GroupedGemmaRMSNormKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/elementwise/hc_combine.cuh :L14-L38](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/hc_combine.cuh#L14-L38) | .cuh | Native symbols: HcCombineParams, HcCombineKernel, HcCombineSplitParams, HcCombineSplitKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/elementwise/hc_combine_decode.cuh :L6-L30](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/hc_combine_decode.cuh#L6-L30) | .cuh | Native symbols: HcCombineDecode, HcCombineNormDecodeParams, HcCombineNormDecode, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/elementwise/kvcache.cuh :L16-L40](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/kvcache.cuh#L16-L40) | .cuh | Native symbols: StoreKVCacheParams, StoreKVCacheKernel, store_kvcache_kernel |
| [python/sglang/kernels/jit/csrc/elementwise/pos_enc.cuh :L22-L46](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/pos_enc.cuh#L22-L46) | .cuh | Native symbols: RotaryEmbeddingKernel, BF16RopeScaleStoreKernel, rotary_embedding_kernel, bf16_rope_scale_store_kernel, launch_kernel, dispatch_by_dtype |
| [python/sglang/kernels/jit/csrc/elementwise/qknorm.cuh :L17-L41](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/qknorm.cuh#L17-L41) | .cuh | Native symbols: QKNormParams, QKNormKernelWarp, QKNormKernelCTA, fused_qknorm_warp, fused_qknorm_half_warp, fused_qknorm_cta |
| [python/sglang/kernels/jit/csrc/elementwise/rmsnorm.cuh :L21-L45](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/rmsnorm.cuh#L21-L45) | .cuh | Native symbols: class, RMSNormTile, RMSNormParams, RMSNormKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/elementwise/rope.cuh :L15-L39](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/rope.cuh#L15-L39) | .cuh | Native symbols: FusedRopeParams, FusedRopeStoreParams, FusedRopeKernel, rope_rotate_head, fused_rope_kernel, fused_rope_store_kernel |
| [python/sglang/kernels/jit/csrc/elementwise/sam_rel_pos_bias.cuh :L15-L39](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/sam_rel_pos_bias.cuh#L15-L39) | .cuh | Native symbols: SamRelPosBiasParams, sam_rel_pos_bias_kernel, sam_rel_pos_bias |
| [python/sglang/kernels/jit/csrc/elementwise/set_mla_kv_buffer.cuh :L18-L42](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/set_mla_kv_buffer.cuh#L18-L42) | .cuh | Native symbols: SetMlaKVBufferParams, SetMlaKVBufferKernel, set_mla_kv_buffer_kernel |
| [python/sglang/kernels/jit/csrc/elementwise/set_mla_kv_concat_q.cuh :L21-L45](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/set_mla_kv_concat_q.cuh#L21-L45) | .cuh | Native symbols: SetMlaKVConcatQParams, SetMlaKVConcatQKernel, SetMlaKVConcatQFp8Params, SetMlaKVConcatQFp8Kernel, set_mla_kv_concat_q_kernel, set_mla_kv_concat_q_fp8_kernel |
| [python/sglang/kernels/jit/csrc/elementwise/small_field_copy.cuh :L18-L42](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/small_field_copy.cuh#L18-L42) | .cuh | Native symbols: SmallFieldCopyKind, SmallFieldCopyParams, SmallFieldCopyVecParams, SmallFieldCopy, small_field_copy_kernel, small_field_copy_vec_kernel |
| [python/sglang/kernels/jit/csrc/elementwise/wan_norm_silu_post.cuh :L21-L45](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/wan_norm_silu_post.cuh#L21-L45) | .cuh | Native symbols: wan_norm_silu_post_kernel, wan_norm_silu_post |
| [python/sglang/kernels/jit/csrc/elementwise/window_unpartition_add.cuh :L24-L48](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/elementwise/window_unpartition_add.cuh#L24-L48) | .cuh | Native symbols: window_unpartition_add_kernel, window_unpartition_add |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
