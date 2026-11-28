# Diffusion configuration: models/encoders

**Scope:** python/sglang/multimodal_gen/configs/models/encoders · **Tracked files:** 20 · **Revision:** 0d311f2508d8

Diffusion configs are consumed by registries/loaders to build model components and pipeline stages; follow config defaults to the actual selected runtime.

## How the files collaborate

Configs are consumed by model/pipeline registries and loaders. Follow a schema/default into its model registration, component constructor and runtime stage; distinguish declarative model metadata from runtime implementation and verify compatibility with config tests.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 20 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/configs/models/encoders/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/__init__.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/configs/models/encoders/base.py :L22-L46](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/base.py#L22-L46) | .py | defines: EncoderArchConfig, TextEncoderArchConfig, ImageEncoderArchConfig, AudioEncoderArchConfig, BaseEncoderOutput, EncoderConfig, TextEncoderConfig, ImageEncoderConfig … |
| [python/sglang/multimodal_gen/configs/models/encoders/clip.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/clip.py#L20-L44) | .py | defines: CLIPTextArchConfig, CLIPVisionArchConfig, CLIPTextConfig, CLIPVisionConfig |
| [python/sglang/multimodal_gen/configs/models/encoders/flux_2.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/flux_2.py#L18-L42) | .py | doc: FLUX.2 Mistral text encoder configuration and prompt formatting. defines: build_flux2_text_messages, Flux2MistralTextArchConfig, Flux2MistralTextConfig |
| [python/sglang/multimodal_gen/configs/models/encoders/gemma2.py :L25-L49](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/gemma2.py#L25-L49) | .py | defines: Gemma2ArchConfig, Gemma2Config |
| [python/sglang/multimodal_gen/configs/models/encoders/gemma_3.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/gemma_3.py#L19-L43) | .py | defines: Gemma3ArchConfig, Gemma3Config |
| [python/sglang/multimodal_gen/configs/models/encoders/gemma_4_unified.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/gemma_4_unified.py#L17-L41) | .py | defines: Gemma4UnifiedArchConfig, Gemma4UnifiedConfig |
| [python/sglang/multimodal_gen/configs/models/encoders/ideogram.py :L12-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/ideogram.py#L12-L34) | .py | defines: Ideogram4TextEncoderConfig |
| [python/sglang/multimodal_gen/configs/models/encoders/kandinsky6_reason1.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/kandinsky6_reason1.py#L21-L45) | .py | doc: Reason1 text encoder, reusing the Qwen2.5-VL runtime without its vision tower. defines: Reason1ArchConfig, Reason1Config |
| [python/sglang/multimodal_gen/configs/models/encoders/llama.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/llama.py#L18-L42) | .py | defines: LlamaArchConfig, LlamaConfig |
| [python/sglang/multimodal_gen/configs/models/encoders/magi2.py :L12-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/magi2.py#L12-L34) | .py | defines: Magi2TextEncoderArchConfig, Magi2TextEncoderConfig |
| [python/sglang/multimodal_gen/configs/models/encoders/ming_image.py :L11-L26](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/ming_image.py#L11-L26) | .py | defines: MingImageEncoderArchConfig, MingImageEncoderConfig |
| [python/sglang/multimodal_gen/configs/models/encoders/minimax_h3_qwen3vl.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/minimax_h3_qwen3vl.py#L15-L39) | .py | doc: Native Qwen3-VL encoder configuration for MiniMax H3. defines: MiniMaxH3Qwen3VLArchConfig, MiniMaxH3Qwen3VLConfig |
| [python/sglang/multimodal_gen/configs/models/encoders/mistral3.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/mistral3.py#L18-L42) | .py | doc: Mistral3 text encoder configuration for SGLang diffusion models. defines: Mistral3EncoderArchConfig, Mistral3EncoderConfig |
| [python/sglang/multimodal_gen/configs/models/encoders/qwen3.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/qwen3.py#L18-L42) | .py | doc: Qwen3 text encoder configuration for SGLang diffusion models. defines: Qwen3TextArchConfig, Qwen3TextConfig |
| [python/sglang/multimodal_gen/configs/models/encoders/qwen3_5.py :L14-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/qwen3_5.py#L14-L34) | .py | defines: Qwen3_5EncoderArchConfig, Qwen3_5EncoderConfig |
| [python/sglang/multimodal_gen/configs/models/encoders/qwen3vl.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/qwen3vl.py#L18-L42) | .py | defines: Qwen3VLArchConfig, Qwen3VLConfig |
| [python/sglang/multimodal_gen/configs/models/encoders/qwen_image.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/qwen_image.py#L18-L42) | .py | defines: QwenImageArchConfig, Qwen2_5VLConfig |
| [python/sglang/multimodal_gen/configs/models/encoders/t5.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/t5.py#L18-L42) | .py | defines: T5ArchConfig, T5Config |
| [python/sglang/multimodal_gen/configs/models/encoders/wan_s2v_audio.py :L11-L23](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/encoders/wan_s2v_audio.py#L11-L23) | .py | defines: WanS2VAudioEncoderArchConfig, WanS2VAudioEncoderConfig |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
