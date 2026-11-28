# SRT layers: attention / minicpm

**Scope:** python/sglang/srt/layers/attention/minicpm · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Walk model call → RadixAttention → backend registry/selector → metadata preparation → selected backend → kernel wrapper. Compare prefill/decode and eager/CUDA-graph paths; metadata ownership must match KV page layout and the kernel’s shape/dtype contract. Backend-specific tests establish device qualifications.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/attention/minicpm/__init__.py](../../../../OSS/sglang/python/sglang/srt/layers/attention/minicpm/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/layers/attention/minicpm/attention_adapter.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/layers/attention/minicpm/attention_adapter.py#L20-L44) | .py | defines: MiniCPMFlashAttentionAdapter, MiniCPMFlashInferAdapter |
| [python/sglang/srt/layers/attention/minicpm/backend.py :L48-L72](../../../../OSS/sglang/python/sglang/srt/layers/attention/minicpm/backend.py#L48-L72) | .py | defines: _transpose_head_group_layout, _copy_dense_page_table, _gather_compressed_keys, _copy_dense_page_tables, MiniCPMSparseBackend |
| [python/sglang/srt/layers/attention/minicpm/cache.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/layers/attention/minicpm/cache.py#L15-L39) | .py | defines: MiniCPMCompressedCache, attach_compressed_cache |
| [python/sglang/srt/layers/attention/minicpm/fuse_kernel.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/layers/attention/minicpm/fuse_kernel.py#L16-L40) | .py | defines: _fused_attn_pooling_online_topk |
| [python/sglang/srt/layers/attention/minicpm/sparse_kernels.py :L7-L31](../../../../OSS/sglang/python/sglang/srt/layers/attention/minicpm/sparse_kernels.py#L7-L31) | .py | defines: compress_k_complete_kernel_new |
| [python/sglang/srt/layers/attention/minicpm/sparse_utils.py :L32-L56](../../../../OSS/sglang/python/sglang/srt/layers/attention/minicpm/sparse_utils.py#L32-L56) | .py | doc: Sparse attention utilities for MiniCPM models. defines: batched_gather, compress_k_core_new, get_compress_k_v2, allocate_and_compress_keys, compressed_attention, compressed_attention_t… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
