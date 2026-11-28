# SRT layers: attention / minimax sparse

**Scope:** python/sglang/srt/layers/attention/minimax_sparse · **Tracked files:** 8 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Walk model call → RadixAttention → backend registry/selector → metadata preparation → selected backend → kernel wrapper. Compare prefill/decode and eager/CUDA-graph paths; metadata ownership must match KV page layout and the kernel’s shape/dtype contract. Backend-specific tests establish device qualifications.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/attention/minimax_sparse/__init__.py :L52-L76](../../../../OSS/sglang/python/sglang/srt/layers/attention/minimax_sparse/__init__.py#L52-L76) | .py | doc: MiniMax sparse attention subpackage. defines: __getattr__, build_minimax_attn_backend |
| [python/sglang/srt/layers/attention/minimax_sparse/base.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/layers/attention/minimax_sparse/base.py#L31-L55) | .py | doc: Common base class and factory dispatch for MiniMax sparse attention backends. defines: MiniMaxSparseBaseBackend, resolve_minimax_sparse_backend_cls, create_minimax_sparse_backend |
| [python/sglang/srt/layers/attention/minimax_sparse/bf16_backend.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/layers/attention/minimax_sparse/bf16_backend.py#L29-L53) | .py | doc: CUDA BF16 / FP8 MiniMax sparse attention backend (Triton + SM100 MSA). defines: MiniMaxBF16SparseAttnBackend |
| [python/sglang/srt/layers/attention/minimax_sparse/hybrid_backend.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/layers/attention/minimax_sparse/hybrid_backend.py#L17-L41) | .py | doc: Hybrid dense + sparse attention wrapper for MiniMax sparse models. defines: MiniMaxHybridAttnBackend |
| [python/sglang/srt/layers/attention/minimax_sparse/metadata.py :L12-L25](../../../../OSS/sglang/python/sglang/srt/layers/attention/minimax_sparse/metadata.py#L12-L25) | .py | doc: Shared forward metadata and quantization helpers for MiniMax sparse attention. defines: _quant_q_fp8, MiniMaxSparseForwardMetadata |
| [python/sglang/srt/layers/attention/minimax_sparse/msa_v1_backend.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/layers/attention/minimax_sparse/msa_v1_backend.py#L30-L54) | .py | doc: MSA-v1 NVFP4 (M3 / M3.1, 128-token block) sparse attention backend. defines: MiniMaxMSAV1AttnBackend |
| [python/sglang/srt/layers/attention/minimax_sparse/npu_backend.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/layers/attention/minimax_sparse/npu_backend.py#L34-L58) | .py | doc: Ascend NPU MiniMax sparse attention backend (BNSD Triton + native AscendC/FIA). defines: _native_indexer_enabled, _native_attn_enabled, _kv_cache_to_bnsd, _idx_cache_to_bnsd, MiniMaxNP… |
| [python/sglang/srt/layers/attention/minimax_sparse/rocm_backend.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/layers/attention/minimax_sparse/rocm_backend.py#L21-L45) | .py | doc: ROCm MiniMax sparse attention backend (packed NVFP4 KV + grouped verify + top-k reuse). defines: init_sparse_backend, nvfp4_layer_caches, verify_num_draft, dense_metadata_unused, MiniM… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
