# SRT layers: attention / swa mla fallback

**Scope:** python/sglang/srt/layers/attention/swa_mla_fallback · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Walk model call → RadixAttention → backend registry/selector → metadata preparation → selected backend → kernel wrapper. Compare prefill/decode and eager/CUDA-graph paths; metadata ownership must match KV page layout and the kernel’s shape/dtype contract. Backend-specific tests establish device qualifications.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/attention/swa_mla_fallback/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/srt/layers/attention/swa_mla_fallback/__init__.py#L1-L1) | .py | doc: Fallback operations for sliding-window MLA attention paths. |
| [python/sglang/srt/layers/attention/swa_mla_fallback/forward.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/layers/attention/swa_mla_fallback/forward.py#L16-L40) | .py | defines: forward_dense_kvlora_swa_torch_fallback |
| [python/sglang/srt/layers/attention/swa_mla_fallback/ops.py :L9-L33](../../../../OSS/sglang/python/sglang/srt/layers/attention/swa_mla_fallback/ops.py#L9-L33) | .py | defines: _gather_page64_kv_latent_kernel, gather_page64_kv_latent, _apply_swa_score_mask_kernel, apply_swa_score_mask |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
