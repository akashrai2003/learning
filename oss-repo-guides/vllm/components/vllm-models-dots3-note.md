# Vllm / Models / Dots3 Note

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 14

## Component responsibility

This guide groups the tracked files owned by `vllm/models/dots3_note` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/models/dots3_note/__init__.py#L1`](../../../../OSS/vllm/vllm/models/dots3_note/__init__.py#L1) | Dots3Note model entry point. |
| [`vllm/models/dots3_note/common/__init__.py#L1`](../../../../OSS/vllm/vllm/models/dots3_note/common/__init__.py#L1) | Platform-independent Dots3Note preprocessing. |
| [`vllm/models/dots3_note/common/processor.py#L51`](../../../../OSS/vllm/vllm/models/dots3_note/common/processor.py#L51) | Multimodal preprocessing for Dots3Note checkpoints. **Symbols:** `load_note_config_section` (L51), `Dots3NoteImageProcessor` (L61), `__init__` (L64), `factor` (L80), `_round_by_factor` (L84), `_ceil_by_factor` (L88), `_floor_by_factor` (L92), `resized_size` (L95). |
| [`vllm/models/dots3_note/common/video.py#L33`](../../../../OSS/vllm/vllm/models/dots3_note/common/video.py#L33) | Train-consistent video preprocessing for Dots3Note. **Symbols:** `Dots3NoteVideoPart` (L33), `_token_len` (L38), `_compute_target_size` (L46), `_real_patches_at` (L69), `_frame_hard_cap` (L83), `_solve_degrade` (L93), `usage` (L108), `_audio_tokens` (L149). |
| [`vllm/models/dots3_note/nvidia/__init__.py#L1`](../../../../OSS/vllm/vllm/models/dots3_note/nvidia/__init__.py#L1) | NVIDIA-specific Dots3Note model implementations. |
| [`vllm/models/dots3_note/nvidia/attention.py#L60`](../../../../OSS/vllm/vllm/models/dots3_note/nvidia/attention.py#L60) | Dots3 NOTE sliding-window MLA attention backends for Hopper. **Symbols:** `_gather_swa_kv_kernel` (L60), `_apply_swa_score_mask_kernel` (L130), `Dots3NoteDecodeMetadata` (L178), `_SlidingWindowChunk` (L183), `_SlidingWindowMetadata` (L198), `_build_sliding_window_metadata` (L203), `Dots3NoteFlashAttnPrefillBackend` (L273), `supports_mla_dimensions` (L277). |
| [`vllm/models/dots3_note/nvidia/audio.py#L23`](../../../../OSS/vllm/vllm/models/dots3_note/nvidia/audio.py#L23) | Python implementation module: Dots3NoteAudioConfig, __init__, from_json, conv_temporal_stride, token_stride, chunk_samples. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `Dots3NoteAudioConfig` (L23), `__init__` (L24), `from_json` (L60), `conv_temporal_stride` (L65), `token_stride` (L69), `chunk_samples` (L73), `chunk_mel_frames` (L77), `pad_or_trim` (L81). |
| [`vllm/models/dots3_note/nvidia/audio_encoder.py#L30`](../../../../OSS/vllm/vllm/models/dots3_note/nvidia/audio_encoder.py#L30) | Dots-path speech encoder for inference only (single GPU). **Symbols:** `RMSNorm` (L30), `__init__` (L31), `forward` (L36), `swiglu` (L42), `RotaryEmbedding` (L47), `__init__` (L48), `get_cos_sin` (L86), `rotate_half` (L140). |
| [`vllm/models/dots3_note/nvidia/model.py#L65`](../../../../OSS/vllm/vllm/models/dots3_note/nvidia/model.py#L65) | NVIDIA implementation of the Dots3Note language model. **Symbols:** `_padded_mlp_size` (L65), `_pad_dense_mlp_weight` (L78), `Dots3NoteMoE` (L100), `__init__` (L103), `forward` (L139), `_forward_note_mla` (L159), `Dots3NotePaddedMLAAttention` (L228), `__init__` (L231). |
| [`vllm/models/dots3_note/nvidia/mtp.py#L34`](../../../../OSS/vllm/vllm/models/dots3_note/nvidia/mtp.py#L34) | NVIDIA multi-token predictor for Dots3Note. **Symbols:** `Dots3NoteMultiTokenPredictorLayer` (L34), `__init__` (L35), `forward` (L59), `Dots3NoteMultiTokenPredictor` (L103), `__init__` (L104), `embed_input_ids` (L134), `forward` (L138), `Dots3NoteMTP` (L157). |
| [`vllm/models/dots3_note/nvidia/multimodal.py#L46`](../../../../OSS/vllm/vllm/models/dots3_note/nvidia/multimodal.py#L46) | vLLM composition layer for Dots3Note image and audio encoders. **Symbols:** `_skip_linear_init` (L46), `_noop_reset_parameters` (L50), `Dots3NoteForCausalLM` (L65), `get_placeholder_str` (L81), `__init__` (L90), `_process_image_input` (L173), `_process_audio_input` (L186), `_process_video_input` (L202). |
| [`vllm/models/dots3_note/nvidia/vision.py#L31`](../../../../OSS/vllm/vllm/models/dots3_note/nvidia/vision.py#L31) | MoE FFN with per-expert SwiGLU experts, sigmoid/softmax gating, top-k routing. **Symbols:** `DotsMoEVitConfig` (L31), `__init__` (L34), `DotsSwiGLUFFN` (L115), `__init__` (L116), `forward` (L122), `MoESwiGLUFFN` (L126), `__init__` (L129), `forward` (L157). |
| [`vllm/models/dots3_note/nvidia/vision_attention.py#L36`](../../../../OSS/vllm/vllm/models/dots3_note/nvidia/vision_attention.py#L36) | Shared vision attention stack for Dots dense / MoE ViT encoders. **Symbols:** `rotate_half` (L36), `prepare_rotary_pos_emb_vision` (L45), `apply_rotary_pos_emb_vision` (L54), `VisionRotaryEmbedding` (L68), `__init__` (L76), `_compute_freqs` (L94), `forward` (L100), `VisionRMSNorm` (L113). |
| [`vllm/models/dots3_note/nvidia/vision_moe.py#L25`](../../../../OSS/vllm/vllm/models/dots3_note/nvidia/vision_moe.py#L25) | NOTE vision MoE execution matching the native encoder's FP8 semantics. **Symbols:** `note_vision_fused_moe_fp8` (L25). |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 14 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
