# SRT layers: attention / wave ops

**Scope:** python/sglang/srt/layers/attention/wave_ops · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Walk model call → RadixAttention → backend registry/selector → metadata preparation → selected backend → kernel wrapper. Compare prefill/decode and eager/CUDA-graph paths; metadata ownership must match KV page layout and the kernel’s shape/dtype contract. Backend-specific tests establish device qualifications.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/attention/wave_ops/decode_attention.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/layers/attention/wave_ops/decode_attention.py#L28-L52) | .py | doc: Memory-efficient attention for decoding. defines: _is_rocm10_or_newer, _needs_triton_fallback, get_wave_kernel, decode_attention_intermediate_arrays_shapes, decode_attention_wave, deco… |
| [python/sglang/srt/layers/attention/wave_ops/extend_attention.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/layers/attention/wave_ops/extend_attention.py#L23-L47) | .py | doc: Memory-efficient attention for prefill. defines: get_wave_kernel, extend_attention_wave |
| [python/sglang/srt/layers/attention/wave_ops/prefill_attention.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/layers/attention/wave_ops/prefill_attention.py#L22-L46) | .py | doc: Memory-efficient attention for prefill. defines: prefill_attention_wave |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
