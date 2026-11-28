# Model helpers: dots3 common

**Scope:** python/sglang/srt/models/dots3_common · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Shared model-family helpers; read each helper with its importers, checkpoint conventions, and architecture tests.

## How the files collaborate

Model adapters are selected from model configuration/registry, load checkpoint-specific names and tensor layouts, then compose shared layers and return logits/features through ModelRunner. Pick one architecture and follow config → weight mapping → forward → attention/cache → output head; compare neighboring model tests for the contract that is shared.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/models/dots3_common/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/srt/models/dots3_common/__init__.py#L1-L1) | .py | doc: Shared implementation modules for Dots3 models. |
| [python/sglang/srt/models/dots3_common/dots_omni_audio.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/models/dots3_common/dots_omni_audio.py#L35-L59) | .py | doc: Dots-path speech encoder for inference only (single GPU). defines: DotsWhisperConfig, RMSNorm, swiglu, RotaryEmbedding, apply_rotary_pos_emb, WhisperAttention, WhisperEncoderLayer, Dot… |
| [python/sglang/srt/models/dots3_common/dots_omni_towers.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/models/dots3_common/dots_omni_towers.py#L25-L49) | .py | doc: In-process vision/audio towers for dots.note.omni. defines: _read_json, load_omni_component_config, DotsNoteOmniVisionEncoder, DotsNoteOmniAudioEncoder, DotsNoteOmniImagePreprocessor, … |
| [python/sglang/srt/models/dots3_common/dots_omni_vision.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/models/dots3_common/dots_omni_vision.py#L17-L41) | .py | defines: VisionRotaryEmbedding, VisionAttention, DotsMoEVitConfig, DotsSwiGLUFFN, _ceil_to_multiple, _per_block_cast_to_fp8_padded, MoESwiGLUFFN, MoESwiGLUFFNFP8 … |
| [python/sglang/srt/models/dots3_common/fp8.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/models/dots3_common/fp8.py#L16-L40) | .py | doc: Dots-specific FP8 helpers for absorbed MLA batched matmuls. defines: _per_token_group_quant_einsum_fp8, per_token_group_quant_einsum_fp8 |
| [python/sglang/srt/models/dots3_common/modeling.py :L144-L168](../../../../OSS/sglang/python/sglang/srt/models/dots3_common/modeling.py#L144-L168) | .py | doc: Inference implementation for dots.note.omni. defines: _require_cuda, _SupportsWeightLoader, _get_scale_block_n, _get_param_weight_loader, Dots3AttnForwardMethod, Dots3MLP, Dots3MoEGate… |
| [python/sglang/srt/models/dots3_common/nextn.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/models/dots3_common/nextn.py#L35-L59) | .py | doc: Inference-only full-sharing Dots3 MTP / NextN draft model. defines: Dots3MTPHead, Dot3NoteModelNextN, Dots3NoteForCausalLMNextN |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
