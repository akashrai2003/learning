# Diffusion runtime: models/encoders

**Scope:** python/sglang/multimodal_gen/runtime/models/encoders · **Tracked files:** 26 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 26 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/models/encoders/base.py :L35-L59](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/base.py#L35-L59) | .py | defines: get_attention_head_partition, get_folding_tp_group, _encoder_dims, _encoder_dims_divide, encoder_folding_worthwhile, group_has_measured_topology, encoder_dp_capable, encoder_dp_wor… |
| [python/sglang/multimodal_gen/runtime/models/encoders/clip.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/clip.py#L31-L55) | .py | doc: Minimal implementation of CLIPVisionModel intended to be only used defines: _srt_clip_param_name, CLIPTextTransformer, CLIPTextModel, CLIPTextModelWithProjection, CLIPVisionTransformer… |
| [python/sglang/multimodal_gen/runtime/models/encoders/flux3_text_encoder.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/flux3_text_encoder.py#L31-L55) | .py | doc: FLUX 3 text context: stacked Qwen3-VL-4B hidden states. defines: parse_weight_spec, _quantize_linears_to_weight_only_fp8, Flux3TextEncoder |
| [python/sglang/multimodal_gen/runtime/models/encoders/gemma2.py :L49-L73](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/gemma2.py#L49-L73) | .py | defines: Gemma2RMSNorm, Gemma2MLP, Gemma2Attention, Gemma2DecoderLayer, Gemma2Model |
| [python/sglang/multimodal_gen/runtime/models/encoders/gemma_3.py :L38-L62](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/gemma_3.py#L38-L62) | .py | defines: get_attention_sliding_window_size, _load_with_shard_id, Gemma3RMSNorm, Gemma3MLP, _rotate_half, Gemma3Attention, Gemma3DecoderLayer, Gemma3MultiModalProjector … |
| [python/sglang/multimodal_gen/runtime/models/encoders/gemma_4_unified.py :L48-L72](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/gemma_4_unified.py#L48-L72) | .py | doc: Gemma-4-Unified text encoder (LTX-2.5). defines: Gemma4UnifiedRMSNorm, _rope_inv_freq, _rotate_half, _apply_rotary, _repeat_kv, Gemma4UnifiedAttention, Gemma4UnifiedMLP, Gemma4UnifiedD… |
| [python/sglang/multimodal_gen/runtime/models/encoders/hunyuan3d.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/hunyuan3d.py#L20-L44) | .py | defines: get_1d_sincos_pos_embed_from_grid, _remap_legacy_dinov2_keys, ImageEncoder, CLIPImageEncoder, DinoImageEncoder, DinoImageEncoderMV, build_image_encoder, DualImageEncoder … |
| [python/sglang/multimodal_gen/runtime/models/encoders/hunyuan_image3.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/hunyuan_image3.py#L10-L34) | .py | defines: _PerImageSDPA, HunyuanImage3VisionModel |
| [python/sglang/multimodal_gen/runtime/models/encoders/ideogram.py :L25-L49](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/ideogram.py#L25-L49) | .py | defines: IdeogramQwen3VLTextEncoder |
| [python/sglang/multimodal_gen/runtime/models/encoders/llama.py :L62-L86](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/llama.py#L62-L86) | .py | doc: Inference-only LLaMA model compatible with HuggingFace weights. defines: LlamaMLP, LlamaAttention, LlamaDecoderLayer, LlamaModel |
| [python/sglang/multimodal_gen/runtime/models/encoders/ming_image.py :L40-L64](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/ming_image.py#L40-L64) | .py | doc: Ming's Bailing multimodal encoder and non-causal query connector. defines: ming_position_ids, MingAttention, MingRouter, MingMLP, MingExperts, MingEncoderBlock, MingImageEncoder |
| [python/sglang/multimodal_gen/runtime/models/encoders/minimax_h3_qwen3vl.py :L49-L73](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/minimax_h3_qwen3vl.py#L49-L73) | .py | doc: Native, TP-foldable Qwen3-VL conditioning encoder for MiniMax H3. defines: _map_checkpoint_name, _is_unconsumed_checkpoint_weight, _FrozenLinear, MiniMaxH3ConditioningProjection, MiniM… |
| [python/sglang/multimodal_gen/runtime/models/encoders/mistral_3.py :L79-L103](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/mistral_3.py#L79-L103) | .py | defines: _tp_world_size, _linear_output, _make_column_linear, _make_row_linear, _can_use_unmasked_causal_attention, _get_llama_4_attn_scale, MistralAttention, MistralTPMLP … |
| [python/sglang/multimodal_gen/runtime/models/encoders/praxis_text_encoder.py :L30-L54](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/praxis_text_encoder.py#L30-L54) | .py | doc: Qwen3.5-2B as the frozen text encoder of Praxis-1. defines: _language_weights, PraxisTextEncoder |
| [python/sglang/multimodal_gen/runtime/models/encoders/qwen2_5vl.py :L89-L113](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/qwen2_5vl.py#L89-L113) | .py | defines: _apply_repetition_penalty, _select_next_token, _tp_world_size, _linear_output, _make_column_linear, _make_row_linear, Qwen2_5_VLAttention, Qwen2_5_VLDecoderLayer … |
| [python/sglang/multimodal_gen/runtime/models/encoders/qwen2_5vl_vision.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/qwen2_5vl_vision.py#L28-L52) | .py | doc: Native Qwen2.5-VL vision encoder. defines: Qwen2_5VLVisionRotaryEmbedding, Qwen2_5VLVisionBlock, _vision_position_ids, _vision_window_index, Qwen2_5VLVisionTransformer |
| [python/sglang/multimodal_gen/runtime/models/encoders/qwen3.py :L55-L79](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/qwen3.py#L55-L79) | .py | defines: _ReplayLengths, _fp32_cos_sin_cache, _apply_neox_rope, Qwen3MLP, Qwen3Attention, Qwen3DecoderLayer, EncoderGraphs, Qwen3ForCausalLM |
| [python/sglang/multimodal_gen/runtime/models/encoders/qwen3_5.py :L26-L50](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/qwen3_5.py#L26-L50) | .py | defines: _chunk_gated_delta_rule, Qwen3_5Linear, Qwen3_5RMSNorm, Qwen3_5RMSNormGated, Qwen3_5GatedDeltaNet, Qwen3_5Attention, Qwen3_5DecoderLayer, Qwen3_5TextModel … |
| [python/sglang/multimodal_gen/runtime/models/encoders/qwen3vl.py :L73-L97](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/qwen3vl.py#L73-L97) | .py | defines: _make_text_rms_norm, Qwen3VLQuantizedLinear, Qwen3VLColumnParallelLinear, Qwen3VLRowParallelLinear, _tp_world_size, _make_text_linear, _make_text_row_linear, _gather_tensor_paralle… |
| [python/sglang/multimodal_gen/runtime/models/encoders/qwen3vl_vision.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/qwen3vl_vision.py#L27-L51) | .py | doc: Native Qwen3-VL vision encoder. defines: Qwen3VLVisionOutput, Qwen3VLVisionRotaryEmbedding, Qwen3VLVisionBlock, _vision_position_ids, _vision_bilinear_indices_and_weights, _vision_cu_s… |
| [python/sglang/multimodal_gen/runtime/models/encoders/qwen_vl.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/qwen_vl.py#L8-L32) | .py | defines: QwenVLModelBase |
| [python/sglang/multimodal_gen/runtime/models/encoders/qwen_vl_rope.py :L13-L37](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/qwen_vl_rope.py#L13-L37) | .py | doc: Shared SRT rotary embedding adapter for Qwen-VL text encoders. defines: build_qwen_vl_text_rope, apply_qwen_vl_text_rope |
| [python/sglang/multimodal_gen/runtime/models/encoders/qwen_vl_vision.py :L25-L49](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/qwen_vl_vision.py#L25-L49) | .py | doc: Shared Qwen-VL vision attention for multimodal generation. defines: PackedSequenceMetadata, _rotate_half, _apply_rotary_embedding, QwenVLVisionAttention |
| [python/sglang/multimodal_gen/runtime/models/encoders/t5.py :L53-L77](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/t5.py#L53-L77) | .py | doc: PyTorch T5 & UMT5 model. defines: AttentionType, AttentionMetadata, T5LayerNorm, _t5_layer_norm, T5DenseActDense, T5DenseGatedActDense, T5LayerFF, T5MultiHeadAttention … |
| [python/sglang/multimodal_gen/runtime/models/encoders/text_encoder_graphs.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/text_encoder_graphs.py#L17-L41) | .py | doc: CUDA graph replay of a text encoder's eager forward. defines: TextEncoderGraphs |
| [python/sglang/multimodal_gen/runtime/models/encoders/wan_s2v_audio.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/models/encoders/wan_s2v_audio.py#L23-L47) | .py | defines: get_sample_indices, linear_interpolation, WanS2VAudioEncoder |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
