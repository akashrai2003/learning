# Diffusion runtime: loader/comfyui checkpoints

**Scope:** python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints · **Tracked files:** 8 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints/__init__.py#L1-L25) | .py | doc: ComfyUI single-file DiT checkpoints. |
| [python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints/flux.py :L22-L46](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints/flux.py#L22-L46) | .py | doc: ComfyUI Flux checkpoint spec. defines: _build_dit_config, _checkpoint_has_guidance_embeds, _split_sizes, _split_qkv, _swap_halves, _convert_weights |
| [python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints/ltx_2.py :L60-L84](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints/ltx_2.py#L60-L84) | .py | doc: ComfyUI LTX-2.x audio-video (``ltxav``) checkpoint spec. defines: is_comfyui_ltx_dit_key, _read, _build_dit_config, comfyui_ltx_quant_markers, _regular_hadamard, _dequantize, _StoredQu… |
| [python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints/minimax_h3.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints/minimax_h3.py#L19-L43) | .py | doc: ComfyUI MiniMax-H3 checkpoint spec. defines: _build_dit_config, has_vsa_gate, is_reference_checkpoint |
| [python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints/qwen_image.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints/qwen_image.py#L17-L41) | .py | doc: ComfyUI Qwen-Image checkpoint specs (text-to-image and edit). defines: _dit_config_builder |
| [python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints/qwen_image21.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints/qwen_image21.py#L23-L47) | .py | doc: ComfyUI Qwen-Image 2.1 checkpoint spec. defines: _convert_weights, _quant_markers |
| [python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints/spec.py :L56-L80](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints/spec.py#L56-L80) | .py | doc: ComfyUI single-file DiT checkpoints: spec, registry, and load. defines: ComfyUICheckpointSpec, register_comfyui_checkpoint, get_comfyui_checkpoint_spec, get_registered_comfyui_pipeline… |
| [python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints/zimage.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints/zimage.py#L16-L40) | .py | doc: ComfyUI Z-Image (lumina2) checkpoint spec. defines: _build_dit_config, _convert_weights |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
