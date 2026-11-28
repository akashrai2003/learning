# Diffusion runtime: pipelines

**Scope:** python/sglang/multimodal_gen/runtime/pipelines · **Tracked files:** 58 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 58 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/pipelines/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/__init__.py#L1-L1) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/runtime/pipelines/anima_pipeline.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/anima_pipeline.py#L17-L41) | .py | defines: AnimaPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/cosmos3_pipeline.py :L29-L53](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/cosmos3_pipeline.py#L29-L53) | .py | doc: Cosmos3 video diffusion pipeline. defines: Cosmos3Pipeline, Cosmos3OmniDiffusersPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/cosmos3_simulation.py :L82-L106](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/cosmos3_simulation.py#L82-L106) | .py | doc: Cosmos3 causal simulation and multiview pipelines. defines: CosmosDreamsPipeline, Cosmos3NanoSimBimanualPipeline, CosmosDreamsRealtimePipeline, Cosmos3NanoSimTransferPipeline, Cosmos3M… |
| [python/sglang/multimodal_gen/runtime/pipelines/diffusers_pipeline.py :L53-L77](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/diffusers_pipeline.py#L53-L77) | .py | doc: Diffusers backend pipeline wrapper. defines: DiffusersExecutionStage, DiffusersPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/ernie_image.py :L29-L53](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/ernie_image.py#L29-L53) | .py | doc: ErnieImage text-to-image pipeline. defines: ErnieImagePipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/flux.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/flux.py#L21-L45) | .py | defines: prepare_mu, FluxPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/flux3_action.py :L58-L82](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/flux3_action.py#L58-L82) | .py | doc: FLUX 3 Action robot policy pipeline (``black-forest-labs/flux-3-action-*``). defines: _resolve_file, Flux3ActionPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/flux3_image.py :L49-L73](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/flux3_image.py#L49-L73) | .py | doc: Served FLUX.3 Image Klein package pipeline. defines: Flux3ImagePipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/flux3_image_package.py :L53-L77](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/flux3_image_package.py#L53-L77) | .py | doc: Resolver for FLUX.3 image (Klein) packages, local or on the Hugging Face Hub. defines: Flux3ImagePackageError, Flux3ImageDiTPackageConfig, Flux3ImageTextEncoderPackageConfig, Flux3Imag… |
| [python/sglang/multimodal_gen/runtime/pipelines/flux3_image_weights.py :L24-L48](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/flux3_image_weights.py#L24-L48) | .py | doc: FLUX.3 package configuration and DiT loading. defines: flux3_image_dit_config_from_package, resolve_flux3_image_dit_quant_config, build_flux3_image_fp8r_quant_config, build_flux3_image… |
| [python/sglang/multimodal_gen/runtime/pipelines/flux_2.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/flux_2.py#L16-L40) | .py | defines: compute_empirical_mu, Flux2Pipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/flux_2_klein.py :L4-L8](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/flux_2_klein.py#L4-L8) | .py | defines: Flux2KleinPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/flux_2_nvfp4.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/flux_2_nvfp4.py#L20-L44) | .py | defines: Flux2Nvfp4ModelResolution, _resolve_flux2_base_model_path, _find_mixed_safetensors, _resolve_nvfp4_transformer_weights_path, resolve_flux2_nvfp4_model, Flux2NvfpPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/glm_image.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/glm_image.py#L15-L39) | .py | defines: GlmImageDenoiserDecodingStage, GlmImageDenoiserPreparationStage, GlmImagePipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/helios_pipeline.py :L25-L49](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/helios_pipeline.py#L25-L49) | .py | doc: Helios video diffusion pipeline implementation. defines: HeliosPipeline, HeliosPyramidPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/hidream_o1_image.py :L56-L80](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/hidream_o1_image.py#L56-L80) | .py | doc: HiDream-O1-Image text-to-image pipeline. defines: HiDreamO1ImagePipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/hunyuan3d_pipeline.py :L72-L96](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/hunyuan3d_pipeline.py#L72-L96) | .py | doc: Hunyuan3D image-to-mesh pipeline implementation. defines: Hunyuan3D2Pipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/hunyuan_image3.py :L66-L90](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/hunyuan_image3.py#L66-L90) | .py | defines: _module_memory_gb, HunyuanImage3Pipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/hunyuan_pipeline.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/hunyuan_pipeline.py#L21-L45) | .py | doc: Hunyuan video diffusion pipeline implementation. defines: HunyuanVideoPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/ideogram.py :L56-L80](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/ideogram.py#L56-L80) | .py | defines: Ideogram4Nvfp4ModelResolution, _resolve_ideogram4_base_model_path, _resolve_ideogram4_distilled_components_path, _resolve_ideogram4_unconditional_transformer_weights_path, _resolve… |
| [python/sglang/multimodal_gen/runtime/pipelines/joy_echo_pipeline.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/joy_echo_pipeline.py#L27-L51) | .py | defines: JoyEchoPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/joy_image.py :L8-L30](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/joy_image.py#L8-L30) | .py | defines: JoyImageEditPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/kandinsky6_pipeline.py :L36-L60](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/kandinsky6_pipeline.py#L36-L60) | .py | doc: Joint video/audio generation with optional image conditioning. defines: Kandinsky6TI2VAPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/kandinsky6_sr_pipeline.py :L29-L53](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/kandinsky6_sr_pipeline.py#L29-L53) | .py | doc: Kandinsky 6 video SR: prepare, encode/upscale, denoise, decode and blend. defines: Kandinsky6SRPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/krea2.py :L32-L56](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/krea2.py#L32-L56) | .py | doc: Krea-2 text-to-image pipeline (native diffusers layout). defines: Krea2Pipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/lingbot_video_moe.py :L30-L54](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/lingbot_video_moe.py#L30-L54) | .py | defines: _flow_shift_kwarg, LingBotVideoPipeline, LingBotVideoRefinerPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/lingbot_world_causal_dmd_pipeline.py :L34-L58](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/lingbot_world_causal_dmd_pipeline.py#L34-L58) | .py | doc: LingBot-World realtime causal DMD pipeline. defines: LingBotWorldCausalDMDPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/llada_image.py :L34-L58](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/llada_image.py#L34-L58) | .py | defines: LLaDAImageLatentPreparationStage, LLaDAImagePipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/longcat_image.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/longcat_image.py#L21-L45) | .py | doc: LongCat-Image pipelines (T2I and Edit) for SGLang. defines: _prepare_mu, LongCatImagePipeline, LongCatImageEditPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/longlive2_pipeline.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/longlive2_pipeline.py#L20-L44) | .py | defines: LongLive2Pipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/ltx_2_pipeline.py :L68-L92](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/ltx_2_pipeline.py#L68-L92) | .py | defines: _resolve_ltx2_two_stage_component_paths, calculate_ltx2_shift, prepare_ltx2_mu, build_official_ltx2_sigmas, LTX2SigmaPreparationStage, _add_ltx2_front_stages, _add_ltx2_stage1_gene… |
| [python/sglang/multimodal_gen/runtime/pipelines/magi2.py :L52-L76](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/magi2.py#L52-L76) | .py | defines: Magi2Pipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/ming_image_pipeline.py :L22-L46](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/ming_image_pipeline.py#L22-L46) | .py | defines: prepare_mu, MingImagePipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/minimax_h3_pipeline.py :L61-L85](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/minimax_h3_pipeline.py#L61-L85) | .py | defines: MiniMaxH3Pipeline, FastH3Pipeline, PikaH3FlexPipeline, PiH3Pipeline, MiniMaxH3ImagePipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/minimax_h3_vdn_pipeline.py :L7-L16](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/minimax_h3_vdn_pipeline.py#L7-L16) | .py | defines: VDNH3Pipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/moss_image.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/moss_image.py#L20-L44) | .py | defines: MOSSImagePipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/mova_pipeline.py :L29-L53](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/mova_pipeline.py#L29-L53) | .py | doc: MOVA pipeline integration (native SGLang pipeline). defines: MOVAPipeline, MOVAPipelineAlias |
| [python/sglang/multimodal_gen/runtime/pipelines/nomas_pipeline.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/nomas_pipeline.py#L20-L44) | .py | doc: Nomas T2V pipeline: offline requests and realtime sessions over the standard stages. defines: NomasPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/pi05.py :L30-L54](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/pi05.py#L30-L54) | .py | defines: Pi05Pipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/praxis.py :L50-L74](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/praxis.py#L50-L74) | .py | doc: Praxis-1 robot policy pipeline: (``runwayml/praxis-1-*``) defines: _component_dir, PraxisPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/qwen_image.py :L33-L57](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/qwen_image.py#L33-L57) | .py | defines: prepare_mu, QwenImagePipeline, QwenImageEditPipeline, QwenImageEditPlusPipeline, prepare_mu_layered, QwenImageLayeredPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/qwen_image21.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/qwen_image21.py#L23-L47) | .py | defines: QwenImage21Pipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/sana.py :L25-L49](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/sana.py#L25-L49) | .py | defines: SanaPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/sana_video.py :L41-L65](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/sana_video.py#L41-L65) | .py | doc: SANA-Video text-to-video pipeline. defines: select_sana_video_prompt_window, SanaVideoTextEncodingStage, SanaVideoPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/sana_video2.py :L29-L53](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/sana_video2.py#L29-L53) | .py | doc: Native SANA-Video 2.0 loading and T2V/TI2V pipeline. defines: SanaVideo2TransformerLoader, SanaVideo2Pipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/sana_wm_pipeline.py :L48-L72](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/sana_wm_pipeline.py#L48-L72) | .py | defines: SanaWMPipeline, SanaWMTwoStagePipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/sana_wm_realtime_pipeline.py :L40-L64](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/sana_wm_realtime_pipeline.py#L40-L64) | .py | defines: SanaWMRealtimeTextEncodingStage, SanaWMRealtimePipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/sensenova_u1.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/sensenova_u1.py#L31-L55) | .py | defines: SenseNovaU1Pipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/stable_diffusion_3.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/stable_diffusion_3.py#L21-L45) | .py | doc: StableDiffusion3 pipeline implementation. defines: SD3ConditioningStage, StableDiffusion3Pipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/wan_animate_2_pipeline.py :L42-L66](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/wan_animate_2_pipeline.py#L42-L66) | .py | doc: Wan-Animate-2 pipeline. defines: WanAnimate2TransformerLoader, WanAnimate2SchedulerLoader, WanAnimate2Pipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/wan_causal_dmd_pipeline.py :L25-L49](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/wan_causal_dmd_pipeline.py#L25-L49) | .py | doc: Wan causal DMD pipeline implementation. defines: WanCausalDMDPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/wan_dmd_pipeline.py :L29-L53](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/wan_dmd_pipeline.py#L29-L53) | .py | doc: Wan video diffusion pipeline implementation. defines: WanDMDPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/wan_i2v_dmd_pipeline.py :L22-L46](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/wan_i2v_dmd_pipeline.py#L22-L46) | .py | doc: Wan video diffusion pipeline implementation. defines: WanImageToVideoDmdPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/wan_i2v_pipeline.py :L21-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/wan_i2v_pipeline.py#L21-L43) | .py | doc: Wan video diffusion pipeline implementation. defines: WanImageToVideoPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/wan_pipeline.py :L27-L51](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/wan_pipeline.py#L27-L51) | .py | doc: Wan video diffusion pipeline implementation. defines: WanPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/wan_s2v_pipeline.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/wan_s2v_pipeline.py#L17-L41) | .py | doc: Wan2.2 Speech-to-Video pipeline. defines: _prepare_wan_s2v_shift, WanSpeechToVideoPipeline |
| [python/sglang/multimodal_gen/runtime/pipelines/zimage_pipeline.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/pipelines/zimage_pipeline.py#L19-L43) | .py | defines: prepare_mu, ZImagePipeline |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
