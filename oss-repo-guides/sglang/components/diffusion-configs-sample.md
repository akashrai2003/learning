# Diffusion configuration: sample

**Scope:** python/sglang/multimodal_gen/configs/sample · **Tracked files:** 55 · **Revision:** 0d311f2508d8

Diffusion configs are consumed by registries/loaders to build model components and pipeline stages; follow config defaults to the actual selected runtime.

## How the files collaborate

Configs are consumed by model/pipeline registries and loaders. Follow a schema/default into its model registration, component constructor and runtime stage; distinguish declarative model metadata from runtime implementation and verify compatibility with config tests.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 55 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/configs/sample/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/__init__.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/configs/sample/action.py :L23-L47](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/action.py#L23-L47) | .py | defines: ActionSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/anima.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/anima.py#L14-L38) | .py | defines: AnimaSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/cosmos3.py :L52-L76](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/cosmos3.py#L52-L76) | .py | doc: Cosmos3 sampling parameters. defines: _parse_request_value, _optional_int_list, Cosmos3SamplingParams |
| [python/sglang/multimodal_gen/configs/sample/cosmos3_multiview.py :L102-L126](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/cosmos3_multiview.py#L102-L126) | .py | doc: Cosmos3 Multiview-AV sampling parameters. defines: MultiviewViewInput, normalize_multiview_aspect_ratio, normalize_multiview_resolution, multiview_canvas, closest_multiview_aspect_rati… |
| [python/sglang/multimodal_gen/configs/sample/cosmos3_sim_auto.py :L33-L57](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/cosmos3_sim_auto.py#L33-L57) | .py | doc: Cosmos3-Nano-Sim-Auto sampling parameters. defines: Cosmos3SimAutoSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/cosmos_dreams.py :L37-L61](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/cosmos_dreams.py#L37-L61) | .py | doc: Cosmos-Dreams sampling parameters. defines: CosmosDreamsSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/cosmos_dreams_transfer.py :L32-L56](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/cosmos_dreams_transfer.py#L32-L56) | .py | doc: Cosmos-Dreams-Transfer sampling parameters. defines: CosmosDreamsTransferSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/diffusers_generic.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/diffusers_generic.py#L16-L40) | .py | doc: Generic sampling parameters for diffusers backend. defines: DiffusersGenericSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/ernie_image.py :L10-L19](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/ernie_image.py#L10-L19) | .py | doc: Sampling parameters for ErnieImage. defines: ErnieImageSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/flux.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/flux.py#L11-L35) | .py | defines: FluxSamplingParams, Flux2SamplingParams, Flux2KleinSamplingParams, Flux2KleinBaseSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/flux3_action.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/flux3_action.py#L9-L33) | .py | defines: Flux3ActionSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/glmimage.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/glmimage.py#L12-L36) | .py | defines: GlmImageSamplingParams, align_glm_image_dimension, align_glm_image_resolution |
| [python/sglang/multimodal_gen/configs/sample/helios.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/helios.py#L8-L32) | .py | defines: HeliosT2VSamplingParams, HeliosMidSamplingParams, HeliosDistilledSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/hidream_o1_image.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/hidream_o1_image.py#L9-L33) | .py | defines: HiDreamO1ImageSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/hunyuan.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/hunyuan.py#L11-L35) | .py | defines: HunyuanSamplingParams, FastHunyuanSamplingParam |
| [python/sglang/multimodal_gen/configs/sample/hunyuan3d.py :L10-L29](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/hunyuan3d.py#L10-L29) | .py | doc: Sampling parameters for Hunyuan3D generation. defines: Hunyuan3DSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/hunyuan_image3.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/hunyuan_image3.py#L21-L45) | .py | defines: HunyuanImage3SamplingParams |
| [python/sglang/multimodal_gen/configs/sample/ideogram.py :L73-L97](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/ideogram.py#L73-L97) | .py | defines: Ideogram4SamplingParams, Ideogram4FastSamplingParams, Ideogram4InstantSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/joy_echo.py :L12-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/joy_echo.py#L12-L34) | .py | defines: JoyEchoSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/joy_image.py :L7-L13](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/joy_image.py#L7-L13) | .py | defines: JoyImageEditSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/kandinsky6.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/kandinsky6.py#L8-L32) | .py | defines: Kandinsky6TI2VASamplingParams, Kandinsky6TI2VADistilledSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/kandinsky6_sr.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/kandinsky6_sr.py#L17-L41) | .py | doc: Sampling parameters of Kandinsky 6 video super-resolution (video -> video). defines: Kandinsky6SRSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/kandinsky6_sr_resolution.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/kandinsky6_sr_resolution.py#L31-L55) | .py | doc: SR resolution validation shared by sampling parameters and output stages. defines: fit_within, resolve_target_hw |
| [python/sglang/multimodal_gen/configs/sample/krea2.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/krea2.py#L16-L40) | .py | defines: Krea2SamplingParams |
| [python/sglang/multimodal_gen/configs/sample/lingbot_video_moe.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/lingbot_video_moe.py#L20-L44) | .py | defines: LingBotVideoMoESamplingParams |
| [python/sglang/multimodal_gen/configs/sample/lingbot_world.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/lingbot_world.py#L11-L35) | .py | defines: LingBotWorldSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/llada_image.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/llada_image.py#L10-L34) | .py | defines: LLaDAImageSamplingParams, LLaDAImageTurboSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/longcat_image.py :L7-L31](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/longcat_image.py#L7-L31) | .py | defines: LongCatImageSamplingParams, LongCatImageEditSamplingParams, LongCatImageEditTurboSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/longlive2.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/longlive2.py#L8-L32) | .py | defines: LongLive2SamplingParams |
| [python/sglang/multimodal_gen/configs/sample/ltx_2.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/ltx_2.py#L9-L33) | .py | defines: LTX2SamplingParams, LTX23SamplingParams, LTX23HQSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/ltx_2_5.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/ltx_2_5.py#L8-L32) | .py | defines: LTX25SamplingParams |
| [python/sglang/multimodal_gen/configs/sample/magi2.py :L51-L75](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/magi2.py#L51-L75) | .py | defines: Magi2SamplingParams |
| [python/sglang/multimodal_gen/configs/sample/ming_image.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/ming_image.py#L9-L33) | .py | defines: MingImageSamplingParams, MingImageLayerSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/minimax_h3.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/minimax_h3.py#L19-L43) | .py | defines: _optional_unit_float, MiniMaxH3SamplingParams, FastH3SamplingParams, FastH3OmniSamplingParams, PikaH3FlexSamplingParams, PiH3SamplingParams |
| [python/sglang/multimodal_gen/configs/sample/minimax_h3_image.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/minimax_h3_image.py#L20-L44) | .py | doc: H3 image request: references (image_path) select edit, none select t2i. defines: MiniMaxH3ImageSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/minimax_h3_vdn.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/minimax_h3_vdn.py#L10-L34) | .py | doc: VDN-H3 sampling params: the 8-NFE grid on the MiniMax-H3 request surface. defines: VDNH3SamplingParams |
| [python/sglang/multimodal_gen/configs/sample/moss_image.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/moss_image.py#L15-L39) | .py | defines: resolve_uncond_skip_layers, MOSSImageSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/mova.py :L8-L32](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/mova.py#L8-L32) | .py | defines: MOVASamplingParams, MOVA_360P_SamplingParams, MOVA_720P_SamplingParams |
| [python/sglang/multimodal_gen/configs/sample/nomas.py :L9-L33](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/nomas.py#L9-L33) | .py | defines: NomasSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/pi05.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/pi05.py#L10-L34) | .py | defines: Pi05SamplingParams |
| [python/sglang/multimodal_gen/configs/sample/praxis.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/praxis.py#L10-L34) | .py | defines: PraxisSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/qwenimage.py :L10-L34](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/qwenimage.py#L10-L34) | .py | defines: QwenImageSamplingParams, QwenImage2512SamplingParams, QwenImageEditPlusSamplingParams, QwenImageLayeredSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/qwenimage21.py :L12-L36](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/qwenimage21.py#L12-L36) | .py | defines: QwenImage21SamplingParams |
| [python/sglang/multimodal_gen/configs/sample/sampling_params.py :L30-L54](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/sampling_params.py#L30-L54) | .py | defines: generate_request_id, validate_frame_interpolation_exp, SkipSoftmaxParams, resolve_skip_softmax_params, normalize_quality, quality_allows, _sanitize_filename, resolve_sequence_shard… |
| [python/sglang/multimodal_gen/configs/sample/sana.py :L11-L27](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/sana.py#L11-L27) | .py | doc: Sampling parameters for SANA image generation (T2I). defines: SanaSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/sana_video.py :L11-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/sana_video.py#L11-L25) | .py | doc: Sampling defaults for SANA-Video 2B 480p. defines: SanaVideoSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/sana_video2.py :L10-L31](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/sana_video2.py#L10-L31) | .py | doc: Sampling defaults for the SANA-Video 2.0 5B checkpoint. defines: SanaVideo2SamplingParams |
| [python/sglang/multimodal_gen/configs/sample/sana_wm.py :L16-L40](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/sana_wm.py#L16-L40) | .py | doc: Sampling parameters for SANA-WM TI2V world model generation. defines: SanaWMSamplingParams |
| [python/sglang/multimodal_gen/configs/sample/sensenova_u1.py :L42-L66](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/sensenova_u1.py#L42-L66) | .py | defines: SenseNovaU1SamplingParams |
| [python/sglang/multimodal_gen/configs/sample/spectrum.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/spectrum.py#L11-L35) | .py | defines: SpectrumParams |
| [python/sglang/multimodal_gen/configs/sample/stablediffusion3.py :L12-L20](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/stablediffusion3.py#L12-L20) | .py | doc: StableDiffusion3 sampling parameters configuration. defines: StableDiffusion3SamplingParams |
| [python/sglang/multimodal_gen/configs/sample/teacache.py :L13-L37](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/teacache.py#L13-L37) | .py | defines: TeaCacheParams |
| [python/sglang/multimodal_gen/configs/sample/wan.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/wan.py#L17-L41) | .py | defines: _wan_1_3b_coefficients, _wan_14b_coefficients, _WanT2VResolutionAlignment, WanT2V_1_3B_SamplingParams, WanT2V_14B_SamplingParams, WanI2V_14B_480P_SamplingParam, WanI2V_14B_720P_Sam… |
| [python/sglang/multimodal_gen/configs/sample/zimage.py :L17-L41](../../../../OSS/sglang/python/sglang/multimodal_gen/configs/sample/zimage.py#L17-L41) | .py | defines: ZImageSamplingParams, ZImageTurboSamplingParams |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
