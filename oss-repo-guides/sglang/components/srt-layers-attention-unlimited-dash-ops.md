# SRT layers: attention / unlimited dash ops

**Scope:** python/sglang/srt/layers/attention/unlimited_dash_ops · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Walk model call → RadixAttention → backend registry/selector → metadata preparation → selected backend → kernel wrapper. Compare prefill/decode and eager/CUDA-graph paths; metadata ownership must match KV page layout and the kernel’s shape/dtype contract. Backend-specific tests establish device qualifications.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/attention/unlimited_dash_ops/__init__.py](../../../../OSS/sglang/python/sglang/srt/layers/attention/unlimited_dash_ops/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/layers/attention/unlimited_dash_ops/dash_router.py :L9-L33](../../../../OSS/sglang/python/sglang/srt/layers/attention/unlimited_dash_ops/dash_router.py#L9-L33) | .py | doc: checkpoint parameters consumed by DASH routing kernels defines: DashRouterConfig, _sched_slot, _per_layer, router_from_sparse_config |
| [python/sglang/srt/layers/attention/unlimited_dash_ops/dash_stage0.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/layers/attention/unlimited_dash_ops/dash_stage0.py#L15-L39) | .py | doc: DASH Stage-0 summarization for ``head_cls`` checkpoints. defines: resolve_stage0, _summary_keys |
| [python/sglang/srt/layers/attention/unlimited_dash_ops/decode_meta.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/layers/attention/unlimited_dash_ops/decode_meta.py#L26-L50) | .py | doc: Backend adapters feeding DASH decode-metadata kernels from runtime state. defines: decode_meta_fused, decode_allow_fused, cos_sin_2d_fused |
| [python/sglang/srt/layers/attention/unlimited_dash_ops/page2d_rope.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/layers/attention/unlimited_dash_ops/page2d_rope.py#L22-L46) | .py | doc: Two-axis ``(tok_pos, page_pos)`` RoPE with streaming coordinates. defines: page_capacity, PageRope2D, PageCoordState, _marker_and_prompt_pages, _page_of_tokens, _rank_in_bucket |
| [python/sglang/srt/layers/attention/unlimited_dash_ops/page_state.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/layers/attention/unlimited_dash_ops/page_state.py#L21-L45) | .py | doc: Page-aware image-bucket constraints for incremental inference. defines: image_token_mask, _stable, BatchLayout, generated_mask, PageIsolationState |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
