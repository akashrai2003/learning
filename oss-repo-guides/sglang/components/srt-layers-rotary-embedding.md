# SRT layers: rotary embedding

**Scope:** python/sglang/srt/layers/rotary_embedding · **Tracked files:** 8 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/rotary_embedding/__init__.py :L1-L21](../../../../OSS/sglang/python/sglang/srt/layers/rotary_embedding/__init__.py#L1-L21) | .py | doc: Rotary Positional Embeddings - public API (drop-in replacement for rotary_embedding.py). |
| [python/sglang/srt/layers/rotary_embedding/bailing_mrope.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/layers/rotary_embedding/bailing_mrope.py#L18-L42) | .py | defines: BailingMRotaryEmbedding |
| [python/sglang/srt/layers/rotary_embedding/base.py :L90-L114](../../../../OSS/sglang/python/sglang/srt/layers/rotary_embedding/base.py#L90-L114) | .py | doc: RotaryEmbedding base class + LinearScalingRotaryEmbedding. defines: RotaryEmbedding, LinearScalingRotaryEmbedding |
| [python/sglang/srt/layers/rotary_embedding/factory.py :L36-L60](../../../../OSS/sglang/python/sglang/srt/layers/rotary_embedding/factory.py#L36-L60) | .py | doc: Factory functions: get_rope, get_rope_cpu, get_rope_wrapper. defines: _get_rope_param, _bailing_yarn_kwargs, _keeps_sglang_rope_modules, _get_live_rope_cache_entry, get_rope, get_rope_… |
| [python/sglang/srt/layers/rotary_embedding/mrope.py :L48-L72](../../../../OSS/sglang/python/sglang/srt/layers/rotary_embedding/mrope.py#L48-L72) | .py | doc: MRotaryEmbedding, YaRNScalingMRotaryEmbedding, Ernie4_5_VLRotaryEmbedding, defines: apply_interleaved_rope, MRotaryEmbedding, YaRNScalingMRotaryEmbedding, Ernie4_5_VLRotaryEmbedding |
| [python/sglang/srt/layers/rotary_embedding/rope_variant.py :L48-L72](../../../../OSS/sglang/python/sglang/srt/layers/rotary_embedding/rope_variant.py#L48-L72) | .py | doc: RoPE scaling variants: Phi3LongRoPE, FourierRoPE, DeepseekScaling, Llama3, defines: Phi3LongRoPEScaledRotaryEmbedding, FourierRotaryEmbedding, DeepseekScalingRotaryEmbedding, Llama3Rot… |
| [python/sglang/srt/layers/rotary_embedding/utils.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/layers/rotary_embedding/utils.py#L17-L41) | .py | doc: Primitive rotary embedding ops: _rotate_neox, _rotate_gptj, _apply_rotary_emb, defines: rotary_embedding_cpu, apply_rotary_pos_emb_cpu, rotate_neox, rotate_gptj, apply_rotary_emb, rota… |
| [python/sglang/srt/layers/rotary_embedding/yarn.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/layers/rotary_embedding/yarn.py#L15-L39) | .py | doc: YaRNScalingRotaryEmbedding + YaRN helper functions. defines: yarn_find_correction_dim, yarn_find_correction_range, yarn_linear_ramp_mask, yarn_get_mscale_simple, yarn_get_mscale, _exte… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
