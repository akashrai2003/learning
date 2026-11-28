# AOT kernels: csrc/cpu

**Scope:** python/sglang/kernels/aot/csrc/cpu · **Tracked files:** 45 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 45 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/aot/csrc/cpu/CMakeLists.txt :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/CMakeLists.txt#L1-L25) | .txt | .txt file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/aot/csrc/cpu/aarch64/gemm_int8.cpp :L8-L32](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/aarch64/gemm_int8.cpp#L8-L32) | .cpp | Native symbols: int8_scaled_mm_impl, int8_scaled_mm_cpu, int8_scaled_mm_with_quant |
| [python/sglang/kernels/aot/csrc/cpu/aarch64/moe.cpp :L20-L44](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/aarch64/moe.cpp#L20-L44) | .cpp | Native symbols: fused_experts_int8_kernel_impl, fused_experts_cpu |
| [python/sglang/kernels/aot/csrc/cpu/aarch64/op.h :L36-L60](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/aarch64/op.h#L36-L60) | .h | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/csrc/cpu/aarch64/shm.h :L21-L45](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/aarch64/shm.h#L21-L45) | .h | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/csrc/cpu/activation.cpp :L7-L31](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/activation.cpp#L7-L31) | .cpp | Native symbols: act_and_mul_kernel_impl, fused_sigmoid_mul_kernel_impl, silu_and_mul_cpu, gelu_tanh_and_mul_cpu, gelu_and_mul_cpu, fused_sigmoid_mul_cpu |
| [python/sglang/kernels/aot/csrc/cpu/bmm.cpp :L8-L32](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/bmm.cpp#L8-L32) | .cpp | Native symbols: bmm_kernel_impl, bmm_cpu |
| [python/sglang/kernels/aot/csrc/cpu/common.h :L12-L36](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/common.h#L12-L36) | .h | Native symbols: class, Unroll |
| [python/sglang/kernels/aot/csrc/cpu/conv3d.cpp :L22-L46](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/conv3d.cpp#L22-L46) | .cpp | Native symbols: conv3d_embed_kernel_impl, conv3d_embed_weight_pack, conv3d_embed_cpu |
| [python/sglang/kernels/aot/csrc/cpu/decode.cpp :L26-L50](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/decode.cpp#L26-L50) | .cpp | Native symbols: tinygemm_kernel_nt, tinygemm_kernel_nn, pack_vnni, index_gemm_kernel_nt, index_gemm_kernel_nn, decode_set_kv_buffer, decode_accumulate_kv_splits, decode_attention_kernel_impl |
| [python/sglang/kernels/aot/csrc/cpu/extend.cpp :L26-L50](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/extend.cpp#L26-L50) | .cpp | Native symbols: extend_attention_kernel_impl, extend_attention_cpu |
| [python/sglang/kernels/aot/csrc/cpu/flash_attn.cpp :L42-L66](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/flash_attn.cpp#L42-L66) | .cpp | Native symbols: flash_attn_kernel_impl, flash_attn_varlen_kernel_impl, flash_attn_varlen_func |
| [python/sglang/kernels/aot/csrc/cpu/flash_attn.h :L11-L35](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/flash_attn.h#L11-L35) | .h | Native symbols: flash_attn_softmax |
| [python/sglang/kernels/aot/csrc/cpu/fp8_quant.cpp :L53-L77](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/fp8_quant.cpp#L53-L77) | .cpp | Native symbols: per_token_group_quant_fp8_kernel_impl, static_per_tensor_quant_fp8_kernel_impl, dynamic_per_tensor_quant_fp8_kernel_impl, mxfp8_group_quant_kernel_impl |
| [python/sglang/kernels/aot/csrc/cpu/gemm.cpp :L114-L138](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/gemm.cpp#L114-L138) | .cpp | Native symbols: tinygemm_kernel_nn, brgemm, tinygemm_kernel, weight_packed_linear_kernel_impl, convert_weight_packed, convert_scale_packed, weight_packed_linear, fused_linear_sigmoid_mul |
| [python/sglang/kernels/aot/csrc/cpu/gemm.h :L69-L93](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/gemm.h#L69-L93) | .h | Native symbols: class, convert_weight_packed, fused_experts_int8_kernel_impl, fused_experts_fp_kernel_impl, shared_expert_int8_kernel_impl, fused_experts_int4_w4a8_kernel_impl, shared_exper… |
| [python/sglang/kernels/aot/csrc/cpu/gemm_fp8.cpp :L16-L40](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/gemm_fp8.cpp#L16-L40) | .cpp | Native symbols: tinygemm_kernel_nn, tinygemm_kernel_nn2, brgemm, brgemm2, tinygemm_kernel, tinygemm_kernel2, fp_scaled_mm_kernel_impl, fp8_per_tensor_scaled_mm_kernel_impl |
| [python/sglang/kernels/aot/csrc/cpu/gemm_int4.cpp :L12-L36](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/gemm_int4.cpp#L12-L36) | .cpp | Native symbols: ActDtype, alignas, _dequant_weight_zp_only, _dequant_and_store, _dequant_gemm_accum_small_M, _dequant_gemm_accum, fill_val_stub, _da8w4_linear_impl |
| [python/sglang/kernels/aot/csrc/cpu/gemm_int8.cpp :L8-L32](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/gemm_int8.cpp#L8-L32) | .cpp | Native symbols: scale_C, tinygemm_kernel_nn, tinygemm_kernel, int8_scaled_mm_kernel_impl, int8_scaled_mm_cpu, int8_scaled_mm_with_quant |
| [python/sglang/kernels/aot/csrc/cpu/interface.cpp :L12-L36](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/interface.cpp#L12-L36) | .cpp | Native symbols: initialize, shm_allreduce, shm_allgather, shm_allgather_into_tensor, shm_reduce_scatter_tensor, shm_alltoall |
| [python/sglang/kernels/aot/csrc/cpu/kvcache.cpp :L8-L32](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/kvcache.cpp#L8-L32) | .cpp | Native symbols: store_cache_kernel_impl, store_cache_cpu, copy_all_layer_kv_cache_cpu |
| [python/sglang/kernels/aot/csrc/cpu/mamba/conv.cpp :L19-L43](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/mamba/conv.cpp#L19-L43) | .cpp | Native symbols: tinygemm_kernel, causal_conv1d_fwd_kernel_impl, causal_conv1d_fwd_varlen_kernel_impl, causal_conv1d_update_kernel_impl, causal_conv1d_weight_pack, get_block_indices, causal_… |
| [python/sglang/kernels/aot/csrc/cpu/mamba/fla.cpp :L20-L44](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/mamba/fla.cpp#L20-L44) | .cpp | Native symbols: l2norm_kernel, cumsum_kernel, decay_mask_kernel, apply_mask_kernel, solve_tril_kernel, apply_beta_kernel, update_kernel, update_value_kernel |
| [python/sglang/kernels/aot/csrc/cpu/model/qwen3.cpp :L22-L46](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/model/qwen3.cpp#L22-L46) | .cpp | Native symbols: fused_qkvzba_split_reshape_cat_impl, fused_qkvzba_split_reshape_cat_contiguous_impl, fused_input_proj_kernel_impl |
| [python/sglang/kernels/aot/csrc/cpu/moe.cpp :L30-L54](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/moe.cpp#L30-L54) | .cpp | Native symbols: tinygemm_kernel_nn2, tinygemm_kernel_nn, moe_align_block_size, tinygemm_kernel, fused_experts_kernel_impl, shared_expert_kernel_impl, fused_experts_cpu, shared_expert_cpu |
| [python/sglang/kernels/aot/csrc/cpu/moe.h :L34-L58](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/moe.h#L34-L58) | .h | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/csrc/cpu/moe_fp8.cpp :L6-L30](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/moe_fp8.cpp#L6-L30) | .cpp | Native symbols: fused_experts_fp_kernel_impl, shared_expert_fp8_kernel_impl |
| [python/sglang/kernels/aot/csrc/cpu/moe_int4.cpp :L22-L46](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/moe_int4.cpp#L22-L46) | .cpp | Native symbols: fused_experts_int4_w4a8_kernel_impl |
| [python/sglang/kernels/aot/csrc/cpu/moe_int8.cpp :L30-L54](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/moe_int8.cpp#L30-L54) | .cpp | Native symbols: tinygemm_kernel_vnni, tinygemm_kernel_vnni2, tinygemm_kernel, fused_experts_int8_kernel_impl, shared_expert_int8_kernel_impl |
| [python/sglang/kernels/aot/csrc/cpu/norm.cpp :L5-L29](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/norm.cpp#L5-L29) | .cpp | Native symbols: NormParams, class, NormTraitsBase, NormTraits, NormReduce, NormReduceGeneric, norm4d_kernel_impl, fused_add_norm4d_kernel_impl |
| [python/sglang/kernels/aot/csrc/cpu/normd.cpp :L23-L47](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/normd.cpp#L23-L47) | .cpp | Native symbols: class, DiffusionNormTraits, ModulationParam, fused_scale_shift_cpu, fused_norm_scale_shift_cpu |
| [python/sglang/kernels/aot/csrc/cpu/numa_utils.cpp :L21-L45](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/numa_utils.cpp#L21-L45) | .cpp | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/csrc/cpu/preprocessor.cpp :L64-L88](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/preprocessor.cpp#L64-L88) | .cpp | Native symbols: rescale_and_normalize_kernel_impl, check_input_image, rescale_and_normalize_image |
| [python/sglang/kernels/aot/csrc/cpu/qkv_proj.cpp :L18-L42](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/qkv_proj.cpp#L18-L42) | .cpp | Native symbols: segment_gemm_kernel_impl, rms_norm_kernel_impl, rotary_emb_kernel_impl |
| [python/sglang/kernels/aot/csrc/cpu/quant_fp8.cpp :L9-L33](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/quant_fp8.cpp#L9-L33) | .cpp | Native symbols: quantize_row_fp8, per_token_quant_fp8_kernel_impl |
| [python/sglang/kernels/aot/csrc/cpu/rope.cpp :L5-L29](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/rope.cpp#L5-L29) | .cpp | Native symbols: RopeParams, class, SplitCosSinRow, MropeCosSinRow, RotaryEmbedInternal, rotary_embedding_kernel_impl, apply_multidimensional_rope_cpu, rotary_embedding_cpu |
| [python/sglang/kernels/aot/csrc/cpu/sampling.cpp :L38-L62](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/sampling.cpp#L38-L62) | .cpp | Native symbols: murmur_hash32_kernel_impl, murmur_hash32_cpu |
| [python/sglang/kernels/aot/csrc/cpu/shm.cpp :L21-L45](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/shm.cpp#L21-L45) | .cpp | Native symbols: coll_state, SharedData, stat, allreduce_workspace, shm_context, shared_open, shared_create, wait_buffer_state_until_2 |
| [python/sglang/kernels/aot/csrc/cpu/shm.h :L16-L33](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/shm.h#L16-L33) | .h | Native symbols: shm_default_initialize, all_reduce_outer_loop, reduce_scatter_outer_loop, all_to_all |
| [python/sglang/kernels/aot/csrc/cpu/spec.cpp :L12-L36](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/spec.cpp#L12-L36) | .cpp | Native symbols: assign_req_to_token_pool_kernel_impl, verify_tree_greedy_kernel_impl, build_tree_kernel_efficient_impl, verify_tree_greedy_cpu, build_tree_kernel_efficient_cpu, assign_req_t… |
| [python/sglang/kernels/aot/csrc/cpu/topk.cpp :L50-L74](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/topk.cpp#L50-L74) | .cpp | Native symbols: grouped_topk_kernel_impl, topk_sigmoid_kernel_impl, topk_softmax_kernel_impl, fused_moe_router_kernel_impl, biased_grouped_topk_kernel_impl |
| [python/sglang/kernels/aot/csrc/cpu/torch_extension_cpu.cpp :L24-L48](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/torch_extension_cpu.cpp#L24-L48) | .cpp | Native symbols: silu_and_mul_cpu, gelu_tanh_and_mul_cpu, gelu_and_mul_cpu, fused_sigmoid_mul_cpu, l2norm_cpu, rmsnorm_cpu, gemma_rmsnorm_cpu, gemma3_rmsnorm_cpu |
| [python/sglang/kernels/aot/csrc/cpu/vec.h :L34-L58](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/vec.h#L34-L58) | .h | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/csrc/cpu/vec_pack.h :L35-L59](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/vec_pack.h#L35-L59) | .h | Native symbols: pack_vnni, pack_vnni2 |
| [python/sglang/kernels/aot/csrc/cpu/x86_64/shm.h :L12-L36](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cpu/x86_64/shm.h#L12-L36) | .h | Native source/header; connect binding, launcher, build rule, and test. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
