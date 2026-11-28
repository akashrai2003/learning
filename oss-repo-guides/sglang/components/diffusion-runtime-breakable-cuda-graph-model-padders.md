# Diffusion runtime: breakable cuda graph/model padders

**Scope:** python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders · **Tracked files:** 9 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/__init__.py#L1-L1) | .py | doc: Model-specific prompt padders for diffusion breakable CUDA graph. |
| [python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/ideogram.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/ideogram.py#L23-L47) | .py | doc: Ideogram-4 breakable CUDA graph (BCG) prompt padding. defines: is_ideogram_transformer, _dynamic_mask_meta, _first_indicator, _text_and_image_lengths, _pad_total_dim, pad_ideogram_prom… |
| [python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/longcat_image.py :L15-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/longcat_image.py#L15-L35) | .py | doc: LongCat-Image breakable CUDA graph (BCG) prompt handling. defines: is_longcat_image_transformer, keep_longcat_prompt_shape |
| [python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/ming_image.py :L7-L17](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/ming_image.py#L7-L17) | .py | doc: Keep Ming's trained padding registers and RoPE offsets unchanged. defines: is_ming_image, preserve_ming_prompt |
| [python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/minimax_h3.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/minimax_h3.py#L20-L44) | .py | doc: MiniMax H3 breakable CUDA graph packed-prompt padding. defines: H3PackedPrompt, is_minimax_h3_transformer, _position_ids, _replace_position_ids, _single_sequence, supports_live_packed_… |
| [python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/qwen_image.py :L33-L57](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/qwen_image.py#L33-L57) | .py | doc: Qwen-Image breakable CUDA graph (BCG) prompt padding. defines: is_qwen_transformer, pad_qwen_prompt_kwargs |
| [python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/qwen_image21.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/qwen_image21.py#L27-L51) | .py | doc: Qwen-Image 2.1 breakable CUDA graph (BCG) prompt padding. defines: is_qwen_image21_transformer, pad_qwen_image21_prompt_kwargs |
| [python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/sana_video.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/sana_video.py#L19-L43) | .py | doc: SANA-Video breakable CUDA graph (BCG) prompt handling. defines: is_sana_video_transformer, keep_sana_video_prompt_shape |
| [python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/zimage.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders/zimage.py#L17-L41) | .py | doc: Z-Image breakable CUDA graph (BCG) prompt padding. defines: is_zimage_transformer, _first_caption_tensor, _caption_seq_len, _pad_caption, _build_caption_freqs, _pad_caption_freqs, _cap… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
