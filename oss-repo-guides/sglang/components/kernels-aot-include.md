# AOT kernels: include

**Scope:** python/sglang/kernels/aot/include · **Tracked files:** 21 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 21 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/aot/include/hip/dsa_topk_coop.cuh :L105-L129](../../../../OSS/sglang/python/sglang/kernels/aot/include/hip/dsa_topk_coop.cuh#L105-L129) | .cuh | Native symbols: alignas, OutMap, CoopParams, CoopSmem, Slice, RefineStart, RowState, CoopMbWorkspace |
| [python/sglang/kernels/aot/include/hip/hip_act_and_mul.cuh :L30-L54](../../../../OSS/sglang/python/sglang/kernels/aot/include/hip/hip_act_and_mul.cuh#L30-L54) | .cuh | Native symbols: act_and_mul_kernel, act_only_kernel |
| [python/sglang/kernels/aot/include/hip/hip_math_def.h :L82-L98](../../../../OSS/sglang/python/sglang/kernels/aot/include/hip/hip_math_def.h#L82-L98) | .h | Native symbols: castToFloat, castFromFloat |
| [python/sglang/kernels/aot/include/hip/hip_vec_dtypes.h :L31-L55](../../../../OSS/sglang/python/sglang/kernels/aot/include/hip/hip_vec_dtypes.h#L31-L55) | .h | Native symbols: vec_t |
| [python/sglang/kernels/aot/include/hip/impl/hip_vec_bf16_impl.h :L24-L48](../../../../OSS/sglang/python/sglang/kernels/aot/include/hip/impl/hip_vec_bf16_impl.h#L24-L48) | .h | Native symbols: vec_t |
| [python/sglang/kernels/aot/include/hip/impl/hip_vec_fp32_impl.h :L12-L36](../../../../OSS/sglang/python/sglang/kernels/aot/include/hip/impl/hip_vec_fp32_impl.h#L12-L36) | .h | Native symbols: vec_t |
| [python/sglang/kernels/aot/include/hip/impl/hip_vec_half_impl.h :L17-L41](../../../../OSS/sglang/python/sglang/kernels/aot/include/hip/impl/hip_vec_half_impl.h#L17-L41) | .h | Native symbols: vec_t |
| [python/sglang/kernels/aot/include/musa/dispatch_utils.h :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/include/musa/dispatch_utils.h#L1-L25) | .h | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/include/musa/integer_subbyte.h :L27-L49](../../../../OSS/sglang/python/sglang/kernels/aot/include/musa/integer_subbyte.h#L27-L49) | .h | Native symbols: integer_subbyte |
| [python/sglang/kernels/aot/include/pytorch_extension_utils_rocm.h :L1-L20](../../../../OSS/sglang/python/sglang/kernels/aot/include/pytorch_extension_utils_rocm.h#L1-L20) | .h | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/include/scalar_type.hpp :L17-L41](../../../../OSS/sglang/python/sglang/kernels/aot/include/scalar_type.hpp#L17-L41) | .hpp | Native symbols: ScalarType, NanRepr, _floating_point_max |
| [python/sglang/kernels/aot/include/sgl_kernel/dsa/legacy_radix_topk.cuh :L13-L37](../../../../OSS/sglang/python/sglang/kernels/aot/include/sgl_kernel/dsa/legacy_radix_topk.cuh#L13-L37) | .cuh | Native symbols: coarse_key, exact_key, select |
| [python/sglang/kernels/aot/include/sgl_kernel/quantization/gguf/device_compat.cuh :L1-L17](../../../../OSS/sglang/python/sglang/kernels/aot/include/sgl_kernel/quantization/gguf/device_compat.cuh#L1-L17) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/include/sgl_kernel/quantization/gguf/ggml-common.h :L943-L967](../../../../OSS/sglang/python/sglang/kernels/aot/include/sgl_kernel/quantization/gguf/ggml-common.h#L943-L967) | .h | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/include/sgl_kernel/quantization/gguf/moe_vec.cuh :L38-L62](../../../../OSS/sglang/python/sglang/kernels/aot/include/sgl_kernel/quantization/gguf/moe_vec.cuh#L38-L62) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/include/sgl_kernel/quantization/gguf/quantize_q8_1.cuh :L22-L46](../../../../OSS/sglang/python/sglang/kernels/aot/include/sgl_kernel/quantization/gguf/quantize_q8_1.cuh#L22-L46) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/include/sgl_kernel/quantization/gguf/vecdotq.cuh :L11-L35](../../../../OSS/sglang/python/sglang/kernels/aot/include/sgl_kernel/quantization/gguf/vecdotq.cuh#L11-L35) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/include/sgl_kernel_musa_ops.h :L25-L49](../../../../OSS/sglang/python/sglang/kernels/aot/include/sgl_kernel_musa_ops.h#L25-L49) | .h | Native symbols: batched_rotary_embedding_contiguous, rotary_embedding_contiguous, fused_moe_gemv, musa_fused_gemv, fused_mul_add, musa_top_k_top_p_sampling_from_probs, min_p_sampling_from_p… |
| [python/sglang/kernels/aot/include/sgl_kernel_ops.h :L57-L81](../../../../OSS/sglang/python/sglang/kernels/aot/include/sgl_kernel_ops.h#L57-L81) | .h | Native symbols: all_reduce_reg, all_reduce_unreg, dispose, register_buffer, register_graph_buffers, allocate_meta_buffer, get_meta_buffer_ipc_handle, qr_destroy |
| [python/sglang/kernels/aot/include/sgl_kernel_torch_shim.h :L45-L69](../../../../OSS/sglang/python/sglang/kernels/aot/include/sgl_kernel_torch_shim.h#L45-L69) | .h | Native symbols: pytorch_library_compatible_type, make_pytorch_shim |
| [python/sglang/kernels/aot/include/utils.h :L218-L242](../../../../OSS/sglang/python/sglang/kernels/aot/include/utils.h#L218-L242) | .h | Native symbols: cuda_error, castToFloat, castFromFloat, atomicMaxFloat, warpReduceMax, blockReduceMax |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
