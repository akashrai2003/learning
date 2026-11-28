# Kernel operation wrappers: embeddings

**Scope:** python/sglang/kernels/ops/embeddings · **Tracked files:** 9 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/embeddings/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/kernels/ops/embeddings/__init__.py#L1-L25) | .py | doc: Embedding kernels. |
| [python/sglang/kernels/ops/embeddings/engram_gate.py :L12-L36](../../../../OSS/sglang/python/sglang/kernels/ops/embeddings/engram_gate.py#L12-L36) | .py | doc: Fused FP32 Engram gate with a single final cast to the activation dtype. defines: _engram_gate_kernel, fused_engram_gate |
| [python/sglang/kernels/ops/embeddings/engram_gather.py :L21-L45](../../../../OSS/sglang/python/sglang/kernels/ops/embeddings/engram_gather.py#L21-L45) | .py | doc: Triton gather of DeepSeek-V4.1 engram rows: fp8 e4m3 or packed MXFP4 (E2M1) payload, defines: _dequant_rows, unpack_mxfp4_rows, _engram_gather_kernel, _gather_rows_per_program, engram_… |
| [python/sglang/kernels/ops/embeddings/engram_hash.py :L26-L50](../../../../OSS/sglang/python/sglang/kernels/ops/embeddings/engram_hash.py#L26-L50) | .py | doc: Triton n-gram hash ids for the DeepSeek-V4.1 engram, one launch per forward. defines: _engram_commit_history_kernel, engram_commit_history, _engram_hash_kernel, _launch_hash_kernel, _e… |
| [python/sglang/kernels/ops/embeddings/hy4_flash_engram.py :L22-L46](../../../../OSS/sglang/python/sglang/kernels/ops/embeddings/hy4_flash_engram.py#L22-L46) | .py | doc: Triton kernels for the Hunyuan-4-Flash Engram block. defines: _engram_lookup_kernel, hy4_flash_engram_lookup, _engram_combine_kernel, hy4_flash_engram_combine |
| [python/sglang/kernels/ops/embeddings/inkling2_bilinear_interpolate.py :L6-L30](../../../../OSS/sglang/python/sglang/kernels/ops/embeddings/inkling2_bilinear_interpolate.py#L6-L30) | .py | defines: _linear_indices_and_weights, _bilinear_interpolate_row, bilinear_interpolate_rows_fwd_kernel, bilinear_interpolate_rows |
| [python/sglang/kernels/ops/embeddings/ngram_embedding.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/embeddings/ngram_embedding.py#L14-L38) | .py | defines: _jit_ngram_embedding_module, compute_n_gram_ids, update_token_table |
| [python/sglang/kernels/ops/embeddings/qwen4_ngram.py :L13-L37](../../../../OSS/sglang/python/sglang/kernels/ops/embeddings/qwen4_ngram.py#L13-L37) | .py | defines: _qwen4_ngram_hash_kernel, can_fuse_qwen4_ngram_hash, fused_qwen4_ngram_hash |
| [python/sglang/kernels/ops/embeddings/vocab_parallel_embedding.py :L9-L33](../../../../OSS/sglang/python/sglang/kernels/ops/embeddings/vocab_parallel_embedding.py#L9-L33) | .py | doc: Fused Triton vocabulary-parallel embedding lookup. defines: _vocab_parallel_embedding_kernel, vocab_parallel_embedding |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
