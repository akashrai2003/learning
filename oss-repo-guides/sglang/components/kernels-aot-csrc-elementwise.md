# AOT kernels: csrc/elementwise

**Scope:** python/sglang/kernels/aot/csrc/elementwise · **Tracked files:** 11 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/aot/csrc/elementwise/activation.cu :L37-L61](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/elementwise/activation.cu#L37-L61) | .cu | Native symbols: to_f32, from_f32, silu, gelu, gelu_quick_act, gelu_tanh, silu_and_mul, gelu_tanh_and_mul |
| [python/sglang/kernels/aot/csrc/elementwise/concat_mla.cu :L15-L39](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/elementwise/concat_mla.cu#L15-L39) | .cu | Native symbols: concat_mla_k_kernel, concat_mla_absorb_q_kernel, concat_mla_k, concat_mla_absorb_q |
| [python/sglang/kernels/aot/csrc/elementwise/copy.cu :L8-L32](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/elementwise/copy.cu#L8-L32) | .cu | Native symbols: InputArray, copy_to_gpu_no_ce_kernel, copy_to_gpu_no_ce_impl, copy_to_gpu_no_ce |
| [python/sglang/kernels/aot/csrc/elementwise/deepseek_v4_topk.cu :L51-L75](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/elementwise/deepseek_v4_topk.cu#L51-L75) | .cu | Native symbols: TopKParams, page_to_slot, naive_paged_transform, radix_topk, lane_xor, bitonic_stage, bitonic_network, bitonic_sort_fixed |
| [python/sglang/kernels/aot/csrc/elementwise/dsv4_norm_rope.cu :L60-L84](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/elementwise/dsv4_norm_rope.cu#L60-L84) | .cu | Native symbols: alignas, FusedQIndexerRopeHadamardQuantParams, warp_reduce_max, load, store, bf16_to_float, pack_fp8, cvt_float_to_fp8_e4m3 |
| [python/sglang/kernels/aot/csrc/elementwise/fused_add_rms_norm_kernel.cu :L23-L47](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/elementwise/fused_add_rms_norm_kernel.cu#L23-L47) | .cu | Native symbols: sgl_fused_add_rmsnorm |
| [python/sglang/kernels/aot/csrc/elementwise/fused_add_rms_norm_kernel.mu :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/elementwise/fused_add_rms_norm_kernel.mu#L1-L25) | .mu | .mu file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/aot/csrc/elementwise/pos_enc.cu :L17-L41](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/elementwise/pos_enc.cu#L17-L41) | .cu | Native symbols: rotary_embedding_kernel, rotary_embedding |
| [python/sglang/kernels/aot/csrc/elementwise/topk.cu :L41-L65](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/elementwise/topk.cu#L41-L65) | .cu | Native symbols: FastTopKParams, naive_topk_cuda, naive_topk_transform, naive_topk_transform_ragged, fast_topk_cuda_tl, __launch_bounds__, topk_kernel, topk_transform_decode_kernel |
| [python/sglang/kernels/aot/csrc/elementwise/topk.hip :L76-L100](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/elementwise/topk.hip#L76-L100) | .hip | Native symbols: Common, row_split, launch, check_output, fast_topk_interface, fast_topk_transform_interface, fast_topk_transform_ragged_interface |
| [python/sglang/kernels/aot/csrc/elementwise/utils.cuh :L12-L36](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/elementwise/utils.cuh#L12-L36) | .cuh | Native symbols: st_na_global_v1, st_na_global_v2, st_na_global_v4, ld_na_global_v1, ld_na_global_v2, ld_na_global_v4, prefetch_L2, ceil_div |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
