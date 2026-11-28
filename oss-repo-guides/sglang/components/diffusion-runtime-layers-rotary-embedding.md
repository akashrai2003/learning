# Diffusion runtime: layers/rotary embedding

**Scope:** python/sglang/multimodal_gen/runtime/layers/rotary_embedding · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/layers/rotary_embedding/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/rotary_embedding/__init__.py#L1-L25) | .py | doc: Rotary Positional Embeddings — unified public API (drop-in replacement). |
| [python/sglang/multimodal_gen/runtime/layers/rotary_embedding/base.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/rotary_embedding/base.py#L27-L51) | .py | doc: RotaryEmbedding base class and LinearScalingRotaryEmbedding variant. defines: RotaryEmbedding, LinearScalingRotaryEmbedding |
| [python/sglang/multimodal_gen/runtime/layers/rotary_embedding/factory.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/rotary_embedding/factory.py#L15-L39) | .py | doc: get_rope / get_rotary_pos_embed factory functions and module-level caches. defines: get_rope, get_rotary_pos_embed |
| [python/sglang/multimodal_gen/runtime/layers/rotary_embedding/mrope.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/rotary_embedding/mrope.py#L11-L35) | .py | doc: Multi-axis RoPE: Qwen3VLTextRotaryEmbedding, OneDRotaryEmbedding, NDRotaryEmbedding, FluxPosEmbed. defines: _to_tuple, get_1d_rotary_pos_embed, qwen3_apply_rotary_pos_emb, Qwen3VLTextR… |
| [python/sglang/multimodal_gen/runtime/layers/rotary_embedding/utils.py :L37-L61](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/layers/rotary_embedding/utils.py#L37-L61) | .py | doc: Primitive RoPE ops: rotate helpers and apply_rotary_emb utilities. defines: _build_rope_positions, _shared_rope_positions, rope_positions, _apply_rotary_emb, _apply_rotary_emb_complex,… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
