# Diffusion runtime: layers/kvcache

**Scope:** python/sglang/multimodal_gen/runtime/layers/kvcache · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/layers/kvcache/__init__.py :L1-L13](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/kvcache/__init__.py#L1-L13) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/runtime/layers/kvcache/causal_attention_cache.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/kvcache/causal_attention_cache.py#L9-L33) | .py | defines: CausalAttentionKVView, CausalSelfAttentionKVCache, CrossAttentionKVCache |
| [python/sglang/multimodal_gen/runtime/layers/kvcache/nomas_segment_cache.py :L22-L46](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/kvcache/nomas_segment_cache.py#L22-L46) | .py | doc: Nomas segment KV cache and the attention plan that reads it. defines: NomasCache, _flex_kernel, _block_mask_builder, NomasAttentionPlan |
| [python/sglang/multimodal_gen/runtime/layers/kvcache/qvg_packed_cache.py :L42-L66](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/kvcache/qvg_packed_cache.py#L42-L66) | .py | doc: Quant-VideoGen KV cache with PRQ-packed storage for completed chunks. defines: _qvg_functions, _Segment, _packed_nbytes, QVGPackedCausalKVCache |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
