# SRT layers: deep gemm wrapper

**Scope:** python/sglang/srt/layers/deep_gemm_wrapper · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/deep_gemm_wrapper/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/srt/layers/deep_gemm_wrapper/__init__.py#L1-L1) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/layers/deep_gemm_wrapper/compile_utils.py :L59-L83](../../../../OSS/sglang/python/sglang/srt/layers/deep_gemm_wrapper/compile_utils.py#L59-L83) | .py | defines: update_deep_gemm_config, DeepGemmKernelType, _local_rank_compile_lock, _maybe_compile_deep_gemm_one_type_all, _compile_deep_gemm_one_type_all, _BaseWarmupExecutor, _packed_scale_wo… |
| [python/sglang/srt/layers/deep_gemm_wrapper/configurer.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/layers/deep_gemm_wrapper/configurer.py#L17-L41) | .py | defines: _sm120_deep_gemm_apis_available, _compute_enable_deep_gemm, _supports_paged_sparse_mqa_logits |
| [python/sglang/srt/layers/deep_gemm_wrapper/entrypoint.py :L48-L72](../../../../OSS/sglang/python/sglang/srt/layers/deep_gemm_wrapper/entrypoint.py#L48-L72) | .py | defines: grouped_gemm_nt_f8f8bf16_masked, _ensure_cuda, grouped_gemm_nt_bf16_masked, grouped_gemm_nt_f8f8bf16_contig, grouped_gemm_nt_bf16_contig, get_contiguous_layout_alignment, contiguou… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
