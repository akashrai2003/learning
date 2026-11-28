# Diffusion configuration: models/dits

**Scope:** python/sglang/multimodal_gen/configs/models/dits · **Tracked files:** 49 · **Revision:** 0d311f2508d8

Diffusion configs are consumed by registries/loaders to build model components and pipeline stages; follow config defaults to the actual selected runtime.

## How the files collaborate

Configs are consumed by model/pipeline registries and loaders. Follow a schema/default into its model registration, component constructor and runtime stage; distinguish declarative model metadata from runtime implementation and verify compatibility with config tests.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 49 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/configs/models/dits/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/__init__.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/configs/models/dits/anima.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/anima.py#L8-L32) | .py | defines: AnimaArchConfig, AnimaDiTConfig |
| [python/sglang/multimodal_gen/configs/models/dits/base.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/base.py#L12-L36) | .py | defines: DiTArchConfig, DiTConfig |
| [python/sglang/multimodal_gen/configs/models/dits/cosmos3_sim_auto.py :L134-L158](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/cosmos3_sim_auto.py#L134-L158) | .py | doc: Cosmos3-Nano-Sim-Auto artifact contract. defines: _fields, _int, _bool, _float, _str, _expect, _t_list, _lidar_patch … |
| [python/sglang/multimodal_gen/configs/models/dits/cosmos3video.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/cosmos3video.py#L9-L33) | .py | doc: Cosmos3 video DiT architecture configuration. defines: _build_cosmos3_param_names_mapping, Cosmos3VideoArchConfig, Cosmos3VideoConfig |
| [python/sglang/multimodal_gen/configs/models/dits/cosmos_dreams.py :L74-L98](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/cosmos_dreams.py#L74-L98) | .py | doc: Cosmos-Dreams schema-v1 causal manifest and conditioning contracts. defines: float32_value, _canonicalize, canonical_sha256, _drop_none, _is_sha256_hex, AffineTransform, ActionNormaliz… |
| [python/sglang/multimodal_gen/configs/models/dits/ernie_image.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/ernie_image.py#L10-L34) | .py | defines: ErnieImageArchConfig, ErnieImageDitConfig |
| [python/sglang/multimodal_gen/configs/models/dits/flux.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/flux.py#L11-L35) | .py | defines: FluxArchConfig, FluxConfig |
| [python/sglang/multimodal_gen/configs/models/dits/flux3.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/flux3.py#L16-L40) | .py | doc: FLUX 3 ``JointSingleSeq`` DiT architecture configuration. defines: Flux3ArchConfig, Flux3DiTConfig |
| [python/sglang/multimodal_gen/configs/models/dits/glmimage.py :L7-L31](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/glmimage.py#L7-L31) | .py | defines: GlmImageArchConfig, GlmImageDitConfig |
| [python/sglang/multimodal_gen/configs/models/dits/helios.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/helios.py#L8-L32) | .py | defines: HeliosArchConfig, HeliosConfig |
| [python/sglang/multimodal_gen/configs/models/dits/hidream_o1_image.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/hidream_o1_image.py#L14-L38) | .py | defines: HiDreamO1ImageArchConfig, HiDreamO1ImageDitConfig |
| [python/sglang/multimodal_gen/configs/models/dits/hunyuan3d.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/hunyuan3d.py#L8-L32) | .py | defines: Hunyuan3DDiTArchConfig, Hunyuan3DDiTConfig |
| [python/sglang/multimodal_gen/configs/models/dits/hunyuan_image3.py :L7-L31](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/hunyuan_image3.py#L7-L31) | .py | defines: HunyuanImage3ArchConfig, HunyuanImage3DitConfig |
| [python/sglang/multimodal_gen/configs/models/dits/hunyuanvideo.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/hunyuanvideo.py#L12-L36) | .py | defines: HunyuanVideoArchConfig, HunyuanVideoConfig |
| [python/sglang/multimodal_gen/configs/models/dits/ideogram.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/ideogram.py#L9-L33) | .py | defines: Ideogram4DiTArchConfig, Ideogram4DiTConfig, Ideogram4DistilledDiTConfig |
| [python/sglang/multimodal_gen/configs/models/dits/joy_echo.py :L11-L22](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/joy_echo.py#L11-L22) | .py | defines: JoyEchoArchConfig, JoyEchoConfig |
| [python/sglang/multimodal_gen/configs/models/dits/joy_image.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/joy_image.py#L9-L33) | .py | defines: JoyImageArchConfig, JoyImageDiTConfig |
| [python/sglang/multimodal_gen/configs/models/dits/kandinsky6.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/kandinsky6.py#L12-L36) | .py | doc: Kandinsky 6 joint video/audio checkpoint architecture. defines: Kandinsky6ArchConfig, Kandinsky6VideoAudioConfig |
| [python/sglang/multimodal_gen/configs/models/dits/kandinsky6_sr.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/kandinsky6_sr.py#L23-L47) | .py | doc: SR checkpoint architecture and sampling metadata. defines: Kandinsky6SRArchConfig, Kandinsky6SRDitConfig |
| [python/sglang/multimodal_gen/configs/models/dits/krea2.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/krea2.py#L12-L36) | .py | defines: Krea2ArchConfig, Krea2DitConfig |
| [python/sglang/multimodal_gen/configs/models/dits/lingbot_video_moe.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/lingbot_video_moe.py#L8-L32) | .py | defines: LingBotVideoMoEArchConfig, LingBotVideoMoEConfig |
| [python/sglang/multimodal_gen/configs/models/dits/lingbot_world.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/lingbot_world.py#L11-L35) | .py | defines: LingBotWorldArchConfig, LingBotWorldVideoConfig |
| [python/sglang/multimodal_gen/configs/models/dits/llada_image.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/llada_image.py#L10-L34) | .py | defines: editing_rope_rows, LLaDAImageArchConfig, LLaDAImageDitConfig |
| [python/sglang/multimodal_gen/configs/models/dits/longcat_image.py :L7-L28](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/longcat_image.py#L7-L28) | .py | defines: LongCatImageArchConfig, LongCatImageDitConfig |
| [python/sglang/multimodal_gen/configs/models/dits/longlive2.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/longlive2.py#L14-L38) | .py | defines: LongLive2ArchConfig, LongLive2VideoConfig |
| [python/sglang/multimodal_gen/configs/models/dits/ltx_2.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/ltx_2.py#L8-L32) | .py | defines: LTX2RopeType, LTX2ArchConfig, LTX2Config |
| [python/sglang/multimodal_gen/configs/models/dits/ltx_2_5.py :L26-L50](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/ltx_2_5.py#L26-L50) | .py | defines: LTX25ArchConfig, LTX25Config |
| [python/sglang/multimodal_gen/configs/models/dits/magi2.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/magi2.py#L16-L40) | .py | defines: Magi2PreviewArchConfig, Magi2PreviewConfig, Magi2RefinerArchConfig, Magi2RefinerConfig |
| [python/sglang/multimodal_gen/configs/models/dits/ming_image.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/ming_image.py#L11-L35) | .py | defines: MingImageArchConfig, MingImageDitConfig |
| [python/sglang/multimodal_gen/configs/models/dits/minimax_h3.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/minimax_h3.py#L14-L38) | .py | defines: MiniMaxH3DiTArchConfig, MiniMaxH3DiTConfig |
| [python/sglang/multimodal_gen/configs/models/dits/minimax_h3_vdn.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/minimax_h3_vdn.py#L14-L38) | .py | doc: VDN-H3 hybrid attention architecture config (window softmax + linear branch). defines: VDNHybridAttentionArchConfig |
| [python/sglang/multimodal_gen/configs/models/dits/moss_image.py :L9-L27](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/moss_image.py#L9-L27) | .py | defines: MOSSImageArchConfig, MOSSImageDiTConfig |
| [python/sglang/multimodal_gen/configs/models/dits/mova_audio.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/mova_audio.py#L10-L34) | .py | defines: MOVAAudioArchConfig, MOVAAudioConfig |
| [python/sglang/multimodal_gen/configs/models/dits/mova_video.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/mova_video.py#L10-L34) | .py | defines: MOVAVideoArchConfig, MOVAVideoConfig |
| [python/sglang/multimodal_gen/configs/models/dits/nomas.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/nomas.py#L8-L32) | .py | defines: NomasArchConfig, NomasConfig |
| [python/sglang/multimodal_gen/configs/models/dits/praxis.py :L13-L37](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/praxis.py#L13-L37) | .py | defines: PraxisArchConfig, _require_supported, PraxisDiTConfig |
| [python/sglang/multimodal_gen/configs/models/dits/qwenimage.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/qwenimage.py#L11-L35) | .py | defines: QwenImageArchConfig, QwenImageEditPlus_2511_ArchConfig, QwenImageDitConfig, QwenImageEditPlus_2511_DitConfig |
| [python/sglang/multimodal_gen/configs/models/dits/qwenimage21.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/qwenimage21.py#L8-L32) | .py | defines: QwenImage21ArchConfig, QwenImage21DitConfig |
| [python/sglang/multimodal_gen/configs/models/dits/sana.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/sana.py#L21-L45) | .py | defines: SanaArchConfig, SanaConfig |
| [python/sglang/multimodal_gen/configs/models/dits/sana_video.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/sana_video.py#L10-L34) | .py | doc: Architecture configuration for the SANA-Video 3D transformer. defines: SanaVideoArchConfig, SanaVideoConfig |
| [python/sglang/multimodal_gen/configs/models/dits/sana_video2.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/sana_video2.py#L9-L33) | .py | defines: SanaVideo2ArchConfig, SanaVideo2Config |
| [python/sglang/multimodal_gen/configs/models/dits/sana_wm.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/sana_wm.py#L9-L33) | .py | defines: SanaWMArchConfig, SanaWMConfig |
| [python/sglang/multimodal_gen/configs/models/dits/sana_wm_refiner.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/sana_wm_refiner.py#L9-L33) | .py | defines: SanaWMRefinerArchConfig, SanaWMRefinerConfig |
| [python/sglang/multimodal_gen/configs/models/dits/stablediffusion3.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/stablediffusion3.py#L10-L34) | .py | doc: StableDiffusion3 Transformer model configuration defines: StableDiffusion3TransformerArchConfig, StableDiffusion3TransformerConfig |
| [python/sglang/multimodal_gen/configs/models/dits/wan_animate_2.py :L59-L83](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/wan_animate_2.py#L59-L83) | .py | defines: WanAnimate2ArchConfig, WanAnimate2Config, WanAnimate2DistilledArchConfig, WanAnimate2DistilledConfig |
| [python/sglang/multimodal_gen/configs/models/dits/wan_s2v.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/wan_s2v.py#L9-L33) | .py | defines: WanS2VArchConfig, WanS2VConfig |
| [python/sglang/multimodal_gen/configs/models/dits/wanvideo.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/wanvideo.py#L10-L34) | .py | defines: WanVideoArchConfig, WanVideoConfig |
| [python/sglang/multimodal_gen/configs/models/dits/zimage.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/dits/zimage.py#L11-L35) | .py | defines: ZImageArchConfig, ZImageDitConfig |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
