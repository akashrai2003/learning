# JIT kernels: csrc/minimax

**Scope:** python/sglang/kernels/jit/csrc/minimax · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/minimax/fused_gemma_qknorm_rope.cuh :L26-L50](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/minimax/fused_gemma_qknorm_rope.cuh#L26-L50) | .cuh | Native symbols: FusedGemmaQKNormParams, FusedTrait, fused_gemma_qknorm_rope_kernel, qknorm_rope_impl, fused_gemma_qknorm_rope, fused_gemma_qknorm_rope_fp8 |
| [python/sglang/kernels/jit/csrc/minimax/fused_store_kv_index.cuh :L13-L37](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/minimax/fused_store_kv_index.cuh#L13-L37) | .cuh | Native symbols: StoreKVIndexParams, StoreTrait, store_kv_index_kernel, store_kv_index |
| [python/sglang/kernels/jit/csrc/minimax/minimax_decode_topk.cuh :L38-L62](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/minimax/minimax_decode_topk.cuh#L38-L62) | .cuh | Native symbols: TopKTraitImpl, Smem, minimax_decode_topk_block_kernel, minimax_decode_topk_page_table_kernel, minimax_decode_topk, minimax_decode_topk_page_table |
| [python/sglang/kernels/jit/csrc/minimax/msa_v1/attn/dequant.cuh :L111-L135](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/minimax/msa_v1/attn/dequant.cuh#L111-L135) | .cuh | Native symbols: __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/minimax/nvfp4_store_kv_index.cuh :L36-L60](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/minimax/nvfp4_store_kv_index.cuh#L36-L60) | .cuh | Native symbols: Nvfp4Branch, Nvfp4StoreParams, Nvfp4StoreTrait, nvfp4_store_kv_index_kernel, nvfp4_store_kv_index |
| [python/sglang/kernels/jit/csrc/minimax/per_token_quant_ue8m0.cuh :L28-L52](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/minimax/per_token_quant_ue8m0.cuh#L28-L52) | .cuh | Native symbols: PerTokenQuantUe8m0ScatterParams, __launch_bounds__, per_token_quant_ue8m0_scatter |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
