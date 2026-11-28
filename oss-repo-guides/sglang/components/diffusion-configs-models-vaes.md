# Diffusion configuration: models/vaes

**Scope:** python/sglang/multimodal_gen/configs/models/vaes · **Tracked files:** 28 · **Revision:** 0d311f2508d8

Diffusion configs are consumed by registries/loaders to build model components and pipeline stages; follow config defaults to the actual selected runtime.

## How the files collaborate

Configs are consumed by model/pipeline registries and loaders. Follow a schema/default into its model registration, component constructor and runtime stage; distinguish declarative model metadata from runtime implementation and verify compatibility with config tests.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 28 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/configs/models/vaes/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/__init__.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/configs/models/vaes/base.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/base.py#L17-L41) | .py | defines: get_channelwise_decode_scale_and_shift, _channelwise_decode_scale_and_shift, is_spatial_shard_parallel_decode_mode, is_auto_parallel_decode_mode, _should_use_auto_spatial_shard_par… |
| [python/sglang/multimodal_gen/configs/models/vaes/dac.py :L11-L30](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/dac.py#L11-L30) | .py | defines: DacVAEArchConfig, DacVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/ernie_image.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/ernie_image.py#L8-L32) | .py | defines: ErnieImageVAEArchConfig, ErnieImageVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/flux.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/flux.py#L8-L32) | .py | defines: FluxVAEArchConfig, Flux2VAEArchConfig, FluxVAEConfig, Flux2VAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/flux3_image.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/flux3_image.py#L14-L38) | .py | doc: Config for the FLUX.3 image VAE (the FLUX.2 packed image autoencoder, defines: Flux3ImageVAEArchConfig, Flux3ImageVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/flux3_video.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/flux3_video.py#L10-L34) | .py | doc: FLUX 3 video VAE (Swin3D neighborhood-attention "ViTNorm") configuration. defines: Flux3VideoVAEArchConfig, Flux3VideoVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/glmimage.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/glmimage.py#L9-L33) | .py | defines: GlmImageVAEArchConfig, GlmImageVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/hunyuan3d.py :L8-L24](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/hunyuan3d.py#L8-L24) | .py | defines: Hunyuan3DVAEArchConfig, Hunyuan3DVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/hunyuan_image3.py :L7-L31](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/hunyuan_image3.py#L7-L31) | .py | defines: HunyuanImage3VAEArchConfig, HunyuanImage3VAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/hunyuanvae.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/hunyuanvae.py#L10-L34) | .py | defines: HunyuanVAEArchConfig, HunyuanVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/kandinsky6_audio.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/kandinsky6_audio.py#L11-L35) | .py | doc: Checkpoint configuration for the bundled MMAudio codec and BigVGAN vocoder. defines: Kandinsky6AudioVAEArchConfig, Kandinsky6AudioVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/kandinsky6_sr.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/kandinsky6_sr.py#L15-L39) | .py | doc: SR causal KVAE config supporting nested and flat checkpoint layouts. defines: Kandinsky6SRVAEArchConfig, Kandinsky6SRVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/longcat_image.py :L7-L24](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/longcat_image.py#L7-L24) | .py | defines: LongCatImageVAEArchConfig, LongCatImageVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/ltx_2_5_video.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/ltx_2_5_video.py#L12-L36) | .py | defines: LTX25VideoVAEArchConfig, LTX25VideoVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/ltx_audio.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/ltx_audio.py#L9-L33) | .py | defines: LTXAudioVAEArchConfig, LTXAudioVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/ltx_video.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/ltx_video.py#L10-L34) | .py | defines: get_ltx_video_decode_scale_and_shift, LTXVideoVAEArchConfig, LTXVideoVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/magi2.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/magi2.py#L12-L36) | .py | defines: Magi2VideoVAEArchConfig, Magi2VideoVAEConfig, Magi2TurboVAEArchConfig, Magi2TurboVAEConfig, Magi2AudioVAEArchConfig, Magi2AudioVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/minimax_h3_audio.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/minimax_h3_audio.py#L11-L35) | .py | defines: MiniMaxH3AudioVAEArchConfig, MiniMaxH3AudioVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/minimax_h3_contract.py :L6-L30](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/minimax_h3_contract.py#L6-L30) | .py | defines: MiniMaxH3LatentStatsConfig, MiniMaxH3VAEContractError, validate_minimax_h3_vae_latent_stats |
| [python/sglang/multimodal_gen/configs/models/vaes/minimax_h3_video.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/minimax_h3_video.py#L27-L51) | .py | defines: MiniMaxH3VideoVAEArchConfig, MiniMaxH3VideoVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/nomas.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/nomas.py#L8-L32) | .py | defines: NomasVAEArchConfig, NomasVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/qwenimage.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/qwenimage.py#L10-L34) | .py | defines: QwenImageVAEArchConfig, QwenImageVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/qwenimage21.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/qwenimage21.py#L8-L32) | .py | defines: QwenImage21VAEArchConfig, QwenImage21VAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/sana.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/sana.py#L18-L42) | .py | defines: SanaVAEArchConfig, SanaVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/stable_diffusion.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/stable_diffusion.py#L10-L34) | .py | doc: Stable Diffusion AutoencoderKL configuration. defines: StableDiffusionVAEArchConfig, StableDiffusionVAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/stablediffusion3.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/stablediffusion3.py#L10-L34) | .py | doc: StableDiffusion3 VAE configuration. defines: StableDiffusion3VAEArchConfig, StableDiffusion3VAEConfig |
| [python/sglang/multimodal_gen/configs/models/vaes/wanvae.py :L13-L37](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/models/vaes/wanvae.py#L13-L37) | .py | defines: WanVAEArchConfig, WanVAEConfig |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
