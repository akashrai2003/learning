# JIT kernels: csrc/attention

**Scope:** python/sglang/kernels/jit/csrc/attention · **Tracked files:** 11 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/attention/fixup_zero_kv.cuh :L22-L46](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/attention/fixup_zero_kv.cuh#L22-L46) | .cuh | Native symbols: vec_zero_fill, vec_neginf_fill, fixup_zero_kv_rows_kernel, fixup_zero_kv_rows |
| [python/sglang/kernels/jit/csrc/attention/fused_fp8_qkv_kv_cache.cuh :L13-L37](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/attention/fused_fp8_qkv_kv_cache.cuh#L13-L37) | .cuh | Native symbols: FusedQkvParams, FusedFp8QkvKvCache, fused_fp8_qkv_kv_cache_kernel |
| [python/sglang/kernels/jit/csrc/attention/kda_fused_decode.cuh :L196-L220](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/attention/kda_fused_decode.cuh#L196-L220) | .cuh | Native symbols: Sum2, KdaFusedDecodeKernel, __launch_bounds__, select_kda_fused_decode_k3_kernel |
| [python/sglang/kernels/jit/csrc/attention/kda_packed_decode.cuh :L32-L56](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/attention/kda_packed_decode.cuh#L32-L56) | .cuh | Native symbols: KdaPackedDecodeParams, KdaPackedDecodeKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/attention/kda_prefill.cu :L356-L380](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/attention/kda_prefill.cu#L356-L380) | .cu | Native symbols: class, K1Smem, ChainSmem, VlPiece, K1SmemTF, K1SmemTFRaw, Workspace, Route |
| [python/sglang/kernels/jit/csrc/attention/kda_verify_gfx950.cuh :L33-L57](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/attention/kda_verify_gfx950.cuh#L33-L57) | .cuh | Native symbols: KdaVerifyParams, KdaVerifyGfx950Kernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/attention/qk_norm_rope.cuh :L14-L38](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/attention/qk_norm_rope.cuh#L14-L38) | .cuh | Native symbols: qk_norm_rope_kernel, qk_norm_rope |
| [python/sglang/kernels/jit/csrc/attention/qsa_indexer.cuh :L161-L185](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/attention/qsa_indexer.cuh#L161-L185) | .cuh | Native symbols: QsaIndexQPrepParams, QsaIndexKCompressParams, __launch_bounds__, qsa_index_q_prep, qsa_index_k_compress |
| [python/sglang/kernels/jit/csrc/attention/sparse_mla_decode_gfx950.cuh :L61-L85](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/attention/sparse_mla_decode_gfx950.cuh#L61-L85) | .cuh | Native symbols: Traits16mx8_32nx1, Kargs, SparseMlaDecodeGfx950Kernel, ceil_div, load_k_mxscl_from_fp32, sched_compute_qk, make_layout_q_nope, make_layout_q_rope |
| [python/sglang/kernels/jit/csrc/attention/sparse_mla_prefill_gfx950.cuh :L46-L70](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/attention/sparse_mla_prefill_gfx950.cuh#L46-L70) | .cuh | Native symbols: Params, SparseMlaPrefillGfx950Kernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/attention/topk_page_table_transform.cuh :L19-L43](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/attention/topk_page_table_transform.cuh#L19-L43) | .cuh | Native symbols: TopkPageTableTransformParams, TopkPageTableTransformKernel, topk_page_table_transform_kernel |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
