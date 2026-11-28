# SRT configs

**Scope:** python/sglang/srt/configs · **Tracked files:** 100 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 100 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/configs/__init__.py](../../../../OSS/sglang/python/sglang/srt/configs/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/configs/afmoe.py :L6-L30](../../../../OSS/sglang/python/sglang/srt/configs/afmoe.py#L6-L30) | .py | defines: AfmoeConfig |
| [python/sglang/srt/configs/all_configs.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/configs/all_configs.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/configs/attention_execution.py :L9-L28](../../../../OSS/sglang/python/sglang/srt/configs/attention_execution.py#L9-L28) | .py | defines: attention_dcp_size |
| [python/sglang/srt/configs/bailing_hybrid.py :L32-L56](../../../../OSS/sglang/python/sglang/srt/configs/bailing_hybrid.py#L32-L56) | .py | doc: BailingHybrid model configuration defines: is_bailing_multi_gate_enabled, HybridLayerType, BailingHybridConfig, BailingMoeV3VLConfig |
| [python/sglang/srt/configs/bailing_moe_v2.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/configs/bailing_moe_v2.py#L19-L43) | .py | defines: BailingMoeV2Config, WhisperEncoderConfig, BailingMM2Config |
| [python/sglang/srt/configs/beam.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/configs/beam.py#L23-L47) | .py | doc: Configuration for native Beam inference. defines: _normalize_rope_parameters, BeamConfig |
| [python/sglang/srt/configs/chatglm.py :L12-L36](../../../../OSS/sglang/python/sglang/srt/configs/chatglm.py#L12-L36) | .py | defines: ChatGLMConfig |
| [python/sglang/srt/configs/cohere2_moe.py :L8-L32](../../../../OSS/sglang/python/sglang/srt/configs/cohere2_moe.py#L8-L32) | .py | doc: Cohere2Moe text config used by the Cohere Command-A Plus checkpoints. defines: Cohere2MoeConfig |
| [python/sglang/srt/configs/cosmos3.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/configs/cosmos3.py#L17-L41) | .py | doc: Configuration for the Cosmos3 Reasoner (understanding tower). defines: Cosmos3Config, _coerce_sub_config, _normalize_edge_rope_parameters, Cosmos3EdgeTextConfig, Cosmos3EdgeVisionConfi… |
| [python/sglang/srt/configs/dbrx.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/configs/dbrx.py#L14-L38) | .py | doc: Dbrx configuration. defines: DbrxAttentionConfig, DbrxFFNConfig, DbrxConfig |
| [python/sglang/srt/configs/deepseek_ocr.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/configs/deepseek_ocr.py#L30-L54) | .py | defines: get_image_size, resize_image, crop_image, pad_image, VLChatProcessorOutput, ImageTransform, find_closest_aspect_ratio, dynamic_preprocess … |
| [python/sglang/srt/configs/deepseek_v4.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/configs/deepseek_v4.py#L13-L37) | .py | defines: try_detect_fp4_experts, DeepSeekV4Config |
| [python/sglang/srt/configs/deepseek_v41.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/configs/deepseek_v41.py#L19-L43) | .py | doc: Translate DeepSeek V4.1 HF configs to the runtime's flat config schema. defines: _config_dict, normalize_deepseek_v41_config, DeepseekV41Config, DeepseekV41TextConfig, DeepseekV41Visio… |
| [python/sglang/srt/configs/deepseekvl2.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/configs/deepseekvl2.py#L15-L39) | .py | defines: select_best_resolution, DictOutput, VLChatProcessorOutput, ImageTransform, DeepseekVLV2Processor, DeepseekVL2VisionEncoderConfig, DeepseekVL2MlpProjectorConfig, DeepseekV2Config … |
| [python/sglang/srt/configs/device_config.py :L10-L20](../../../../OSS/sglang/python/sglang/srt/configs/device_config.py#L10-L20) | .py | defines: DeviceConfig |
| [python/sglang/srt/configs/dots3.py :L9-L33](../../../../OSS/sglang/python/sglang/srt/configs/dots3.py#L9-L33) | .py | defines: DotsNoteOmniTokenizerProxy, Dots3Config |
| [python/sglang/srt/configs/dots_ocr.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/configs/dots_ocr.py#L10-L34) | .py | defines: DotsOCRConfig, DummyVideoProcessor, DotsVLProcessor |
| [python/sglang/srt/configs/dots_vlm.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/configs/dots_vlm.py#L13-L37) | .py | defines: DotsVisionConfig, DotsVLMConfig, DotsVLMProcessor |
| [python/sglang/srt/configs/draft_parallel.py :L12-L32](../../../../OSS/sglang/python/sglang/srt/configs/draft_parallel.py#L12-L32) | .py | defines: DraftTPExecution, DraftParallelSpec, DraftParallelLayout |
| [python/sglang/srt/configs/embedding_model_spec.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/configs/embedding_model_spec.py#L14-L38) | .py | doc: Embedding-model capabilities resolved from model architecture and server intent. defines: EmbeddingTask, PoolingStrategy, BCGPrefillPolicy, EmbeddingExecution, AttentionPattern, BCGEli… |
| [python/sglang/srt/configs/ernie55.py :L79-L103](../../../../OSS/sglang/python/sglang/srt/configs/ernie55.py#L79-L103) | .py | doc: Config for ERNIE 5.5 Flash, a hybrid MLA + HCA mixture-of-experts model. defines: to_dspark_draft_config, to_nextn_draft_config, Ernie5_5_MoeConfig |
| [python/sglang/srt/configs/exaone.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/configs/exaone.py#L23-L47) | .py | doc: EXAONE model configuration defines: ExaoneConfig |
| [python/sglang/srt/configs/falcon_h1.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/configs/falcon_h1.py#L27-L51) | .py | doc: Falcon-H1 model configuration defines: FalconH1Config |
| [python/sglang/srt/configs/flint.py :L8-L32](../../../../OSS/sglang/python/sglang/srt/configs/flint.py#L8-L32) | .py | defines: FlintConfig |
| [python/sglang/srt/configs/gigachat35.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/configs/gigachat35.py#L31-L55) | .py | defines: GigaChat35Config |
| [python/sglang/srt/configs/gigachat4.py :L12-L36](../../../../OSS/sglang/python/sglang/srt/configs/gigachat4.py#L12-L36) | .py | defines: GigaChat4Config |
| [python/sglang/srt/configs/glm5_next.py :L77-L101](../../../../OSS/sglang/python/sglang/srt/configs/glm5_next.py#L77-L101) | .py | defines: Glm5NextTextConfig, Glm5NextVisionConfig, Glm5NextConfig |
| [python/sglang/srt/configs/granitemoehybrid.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/configs/granitemoehybrid.py#L26-L50) | .py | doc: GraniteMoeHybrid model configuration defines: _to_sglang_layer_types, GraniteMoeHybridConfig |
| [python/sglang/srt/configs/hy_v4.py :L4-L28](../../../../OSS/sglang/python/sglang/srt/configs/hy_v4.py#L4-L28) | .py | defines: HYV4Config, HYV4VLVisionConfig |
| [python/sglang/srt/configs/hy_v4_flash.py :L83-L107](../../../../OSS/sglang/python/sglang/srt/configs/hy_v4_flash.py#L83-L107) | .py | doc: Configuration for Hunyuan-4-Flash (``model_type = "hy_v4_flash"``). defines: _normalize_ignored_module, _normalize_quantization_config, HYV4FlashTextConfig, HYV4FlashConfig |
| [python/sglang/srt/configs/hy_v4_vl_processing.py :L48-L72](../../../../OSS/sglang/python/sglang/srt/configs/hy_v4_vl_processing.py#L48-L72) | .py | doc: HYV4 VL image, video and text processors (no transformers release ships them). defines: smart_resize, patchify, HYV4ImageProcessorKwargs, HYV4VLImageProcessor, adaptive_resize, HYV4Vid… |
| [python/sglang/srt/configs/hybrid_arch.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/configs/hybrid_arch.py#L30-L54) | .py | defines: _get_linear_attn_registry_result, hybrid_lightning_config, hybrid_gdn_config, mamba2_config, kimi_linear_config, glm5_next_config, hybrid_kda_config, linear_attn_model_spec … |
| [python/sglang/srt/configs/inkling.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/configs/inkling.py#L17-L41) | .py | defines: InklingModelConfig, InklingAudioConfig, InklingVisionConfig, InklingMMConfig, InklingConvStateShape, InklingStateDType, InklingConvCacheParams |
| [python/sglang/srt/configs/inkling2.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/configs/inkling2.py#L14-L38) | .py | defines: Inkling2LoopConfig, Inkling2ModelConfig, Inkling2MMConfig, Inkling2LoopMMConfig, inkling2_config_from_dict, Inkling2MTPConfig |
| [python/sglang/srt/configs/interns2_mobius.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/configs/interns2_mobius.py#L10-L34) | .py | defines: InternS2MobiusVisionConfig, InternS2MobiusTextConfig, InternS2MobiusConfig |
| [python/sglang/srt/configs/interns2preview.py :L8-L23](../../../../OSS/sglang/python/sglang/srt/configs/interns2preview.py#L8-L23) | .py | defines: InternS2PreviewVisionConfig, InternS2PreviewConfig |
| [python/sglang/srt/configs/internvl.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/configs/internvl.py#L30-L54) | .py | defines: InternLM2Config, InternVisionConfig, InternVLChatConfig, InternLM2Tokenizer |
| [python/sglang/srt/configs/iquest_q1.py :L6-L30](../../../../OSS/sglang/python/sglang/srt/configs/iquest_q1.py#L6-L30) | .py | defines: IQuestQ1Config, IQuestQ1MTPConfig |
| [python/sglang/srt/configs/janus_pro.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/configs/janus_pro.py#L26-L50) | .py | defines: VisionConfig, GenAlignerConfig, GenHeadConfig, AlignerConfig, GenVisionConfig, SigLIPVisionCfg, MultiModalityConfig, VLMImageProcessor … |
| [python/sglang/srt/configs/jet_nemotron.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/configs/jet_nemotron.py#L15-L39) | .py | defines: JetBlockConfig, JetNemotronConfig |
| [python/sglang/srt/configs/jet_vlm.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/configs/jet_vlm.py#L10-L34) | .py | defines: JetVLMConfig |
| [python/sglang/srt/configs/k2_horizon.py :L25-L30](../../../../OSS/sglang/python/sglang/srt/configs/k2_horizon.py#L25-L30) | .py | doc: Native configuration shells for the xLLM and K2 Horizon model families. defines: XllmConfig, K2HorizonConfig |
| [python/sglang/srt/configs/kimi_k25.py :L9-L33](../../../../OSS/sglang/python/sglang/srt/configs/kimi_k25.py#L9-L33) | .py | doc: Kimi K25 Model Configuration. defines: KimiK25VisionConfig, KimiK25Config |
| [python/sglang/srt/configs/kimi_k3.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/configs/kimi_k3.py#L14-L38) | .py | defines: KimiK3VisionConfig, KimiK3Config, KimiK31Config |
| [python/sglang/srt/configs/kimi_linear.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/configs/kimi_linear.py#L10-L34) | .py | defines: KimiLinearConfig |
| [python/sglang/srt/configs/kimi_vl.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/configs/kimi_vl.py#L11-L35) | .py | defines: KimiVLConfig |
| [python/sglang/srt/configs/kimi_vl_moonvit.py :L6-L30](../../../../OSS/sglang/python/sglang/srt/configs/kimi_vl_moonvit.py#L6-L30) | .py | defines: MoonViTConfig |
| [python/sglang/srt/configs/laguna.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/configs/laguna.py#L18-L42) | .py | doc: Laguna (poolside/Laguna-XS.2) model configuration. defines: _first_not_none, normalize_gating, _to_sglang_rope_scaling, LagunaConfig |
| [python/sglang/srt/configs/lfm2.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/configs/lfm2.py#L30-L54) | .py | doc: LFM2 (Liquid Foundation Model 2) configuration defines: Lfm2Config |
| [python/sglang/srt/configs/lfm2_moe.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/configs/lfm2_moe.py#L24-L48) | .py | doc: LFM2-MoE configuration with SGLang hybrid-cache properties. defines: Lfm2MoeConfig |
| [python/sglang/srt/configs/lfm2_vl.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/configs/lfm2_vl.py#L24-L48) | .py | doc: LFM2-VL (Liquid Foundation Model 2 Vision-Language) configuration defines: Lfm2VlConfig |
| [python/sglang/srt/configs/lfm3.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/configs/lfm3.py#L26-L50) | .py | doc: LFM3 (Liquid Foundation Model 3) configuration. defines: Lfm3ServingConfig, Lfm3Config |
| [python/sglang/srt/configs/lfm3_audio.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/configs/lfm3_audio.py#L21-L45) | .py | doc: Configuration for the LFM3 audio-input/text-output serving model. defines: Lfm3AudioConfig |
| [python/sglang/srt/configs/lfm3_omni.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/configs/lfm3_omni.py#L16-L40) | .py | doc: Configuration for the exported LFM3 Omni input-to-text model. defines: Lfm3OmniConfig |
| [python/sglang/srt/configs/lfm3_vl.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/configs/lfm3_vl.py#L21-L45) | .py | doc: LFM3-VL configuration with SGLang's hybrid language-model cache properties. defines: Lfm3VlConfig |
| [python/sglang/srt/configs/linear_attn_model_registry.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/configs/linear_attn_model_registry.py#L30-L54) | .py | doc: Registry for linear attention hybrid models (softmax + linear attention). defines: LinearAttnModelSpec, register_linear_attn_model, get_linear_attn_config, get_linear_attn_spec_by_arch… |
| [python/sglang/srt/configs/load_config.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/configs/load_config.py#L20-L44) | .py | defines: _DefaultLoadGroup, LoadFormat, LoadConfig |
| [python/sglang/srt/configs/locate_anything.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/configs/locate_anything.py#L20-L44) | .py | doc: Config for nvidia/LocateAnything-3B. defines: LocateAnythingConfig |
| [python/sglang/srt/configs/longcat_flash.py :L4-L28](../../../../OSS/sglang/python/sglang/srt/configs/longcat_flash.py#L4-L28) | .py | defines: LongcatFlashConfig |
| [python/sglang/srt/configs/mamba.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/configs/mamba.py#L27-L51) | .py | doc: Mamba (Mamba-1) model configuration for SGLang. defines: _mamba1_cache_params, MambaConfig, FalconMambaConfig |
| [python/sglang/srt/configs/mamba2.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/configs/mamba2.py#L22-L46) | .py | doc: Mamba2 model configuration for SGLang. defines: Mamba2Config |
| [python/sglang/srt/configs/mamba_utils.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/configs/mamba_utils.py#L29-L53) | .py | doc: Common config utils for mamba2 - NemotronH, FalconH1, Qwen3Next, LFM2, etc. defines: extra_groups_for_head_shards, Mamba2StateDType, mamba2_state_dtype, BaseLinearStateParams, Mamba2St… |
| [python/sglang/srt/configs/minicpm.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/configs/minicpm.py#L18-L42) | .py | defines: MiniCPMHybridConfig |
| [python/sglang/srt/configs/minicpmv4_6.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/configs/minicpmv4_6.py#L23-L47) | .py | doc: Sglang-side ``PretrainedConfig`` classes for MiniCPM-V 4.6. defines: MiniCPMV4_6VisionConfig, _resolve_text_config_class, _build_text_config, MiniCPMV4_6Config |
| [python/sglang/srt/configs/minicpmv4_7.py :L13-L22](../../../../OSS/sglang/python/sglang/srt/configs/minicpmv4_7.py#L13-L22) | .py | defines: MiniCPMV4_7Config |
| [python/sglang/srt/configs/minimax_vl.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/configs/minimax_vl.py#L10-L34) | .py | defines: _coerce_sub_config, MiniMaxVLBaseConfig, MiniMaxM3VLConfig, configure_minimax_m3_dspark |
| [python/sglang/srt/configs/model_config.py :L63-L87](../../../../OSS/sglang/python/sglang/srt/configs/model_config.py#L63-L87) | .py | defines: register_model_config_factory, _quant_config_to_dict, requires_mm_token_modalities, unwrap_modelopt_quantization_config, get_mimo_v2_fused_qkv_expected_tp_size, AttentionArch, Mode… |
| [python/sglang/srt/configs/model_config_parser_registry.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/configs/model_config_parser_registry.py#L20-L44) | .py | doc: Named registry for model-config parsers. defines: ModelConfigParserBase, register_model_config_parser, get_model_config_parser |
| [python/sglang/srt/configs/modelopt_config.py :L7-L30](../../../../OSS/sglang/python/sglang/srt/configs/modelopt_config.py#L7-L30) | .py | defines: ModelOptConfig |
| [python/sglang/srt/configs/moe_model_registry.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/configs/moe_model_registry.py#L15-L39) | .py | doc: Model eligibility, precision and prefill sizing for the DeepEP v2 adapter. defines: _DeepEPv2ModelPolicy, register_deepep_v2_model, _policy_of, model_supports_deepep_v2, model_requires… |
| [python/sglang/srt/configs/muse_glimmer.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/configs/muse_glimmer.py#L28-L52) | .py | defines: MuseGlimmerAssistantConfig, MuseGlimmerVisionConfig, MuseGlimmerConfig, muse_glimmer_config_kwargs_from_hf, muse_glimmer_vision_config_kwargs_from_hf, _f, _i, _mul_sqrt … |
| [python/sglang/srt/configs/muse_glimmer_processing.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/configs/muse_glimmer_processing.py#L35-L59) | .py | defines: get_aspect_ratio_preserving_size, MuseGlimmerImageProcessorKwargs, MuseGlimmerImageProcessor, MuseGlimmerProcessor, _load_image_processor_kwargs |
| [python/sglang/srt/configs/muse_spark.py :L6-L30](../../../../OSS/sglang/python/sglang/srt/configs/muse_spark.py#L6-L30) | .py | doc: Native nested Hugging Face configuration for Muse Spark. defines: MuseSparkTextConfig, MuseSparkVisionConfig, MuseSparkAudioConfig, MuseSparkConfig, should_skip_weight_loading |
| [python/sglang/srt/configs/nanbeige.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/configs/nanbeige.py#L25-L49) | .py | doc: Nanbeige model configuration defines: NanbeigeConfig |
| [python/sglang/srt/configs/nano_nemotron_vl.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/configs/nano_nemotron_vl.py#L25-L49) | .py | defines: float_triplet, NemotronH_Nano_VL_V2_Config, NemotronH_Nano_Omni_Reasoning_V3_Config, NemotronH_Omni_Reasoning_V3_Config |
| [python/sglang/srt/configs/nemotron_h.py :L49-L73](../../../../OSS/sglang/python/sglang/srt/configs/nemotron_h.py#L49-L73) | .py | doc: NemotronH model configuration defines: NemotronHConfig, NemotronHPuzzleConfig |
| [python/sglang/srt/configs/olmo3.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/configs/olmo3.py#L25-L49) | .py | doc: Olmo3 model configuration defines: Olmo3LayerType, Olmo3Config |
| [python/sglang/srt/configs/parakeet.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/configs/parakeet.py#L23-L47) | .py | defines: ParakeetConfig, ExtractorConfig |
| [python/sglang/srt/configs/points_v15_chat.py :L7-L29](../../../../OSS/sglang/python/sglang/srt/configs/points_v15_chat.py#L7-L29) | .py | defines: POINTSV15ChatConfig |
| [python/sglang/srt/configs/quant_utils.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/configs/quant_utils.py#L11-L35) | .py | doc: Read a checkpoint's quantization settings from its HF config files. defines: has_hf_quant_config, get_quantization_config, has_fp8_weights_in_checkpoint |
| [python/sglang/srt/configs/qwen3_5.py :L7-L31](../../../../OSS/sglang/python/sglang/srt/configs/qwen3_5.py#L7-L31) | .py | defines: Qwen3_5VisionConfig, Qwen3_5TextConfig, Qwen3_5Config, Qwen3_5MoeVisionConfig, Qwen3_5MoeTextConfig, Qwen3_5MoeConfig |
| [python/sglang/srt/configs/qwen3_asr.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/configs/qwen3_asr.py#L20-L44) | .py | defines: Qwen3ASRProcessor, Qwen3ASRThinkerConfig, Qwen3ASRConfig |
| [python/sglang/srt/configs/qwen3_next.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/configs/qwen3_next.py#L35-L59) | .py | doc: Qwen3Hybrid model configuration defines: HybridLayerType, Qwen3NextConfig |
| [python/sglang/srt/configs/qwen3_omni.py :L4-L28](../../../../OSS/sglang/python/sglang/srt/configs/qwen3_omni.py#L4-L28) | .py | defines: Qwen3OmniMoeAudioEncoderConfig, Qwen3OmniMoeVisionEncoderConfig, Qwen3OmniMoeTextConfig, Qwen3OmniMoeThinkerConfig |
| [python/sglang/srt/configs/qwen3_vl.py :L4-L28](../../../../OSS/sglang/python/sglang/srt/configs/qwen3_vl.py#L4-L28) | .py | defines: Qwen3VLVisionConfig, Qwen3VLTextConfig, Qwen3VLConfig, Qwen3VLMoeTextConfig, Qwen3VLMoeVisionConfig, Qwen3VLMoeConfig |
| [python/sglang/srt/configs/qwen4_exp.py :L7-L31](../../../../OSS/sglang/python/sglang/srt/configs/qwen4_exp.py#L7-L31) | .py | defines: Qwen4ExpVisionConfig, Qwen4ExpTextConfig, Qwen4ExpConfig |
| [python/sglang/srt/configs/radio.py :L36-L60](../../../../OSS/sglang/python/sglang/srt/configs/radio.py#L36-L60) | .py | doc: Radio vision model configuration defines: RadioConfig |
| [python/sglang/srt/configs/shared_experts.py :L6-L21](../../../../OSS/sglang/python/sglang/srt/configs/shared_experts.py#L6-L21) | .py | doc: Resolved shared-expert layout for one loaded model. defines: SharedExpertsConfig, default_shared_experts_config |
| [python/sglang/srt/configs/spark2_5.py :L6-L30](../../../../OSS/sglang/python/sglang/srt/configs/spark2_5.py#L6-L30) | .py | defines: Spark2_5Config |
| [python/sglang/srt/configs/speculators.py :L7-L31](../../../../OSS/sglang/python/sglang/srt/configs/speculators.py#L7-L31) | .py | doc: Translate the Speculators dense DSpark export into SGLang's config layout. defines: _require_int, _check_alias, normalize_speculators_qwen3_dense_dspark_config |
| [python/sglang/srt/configs/step3_vl.py :L6-L30](../../../../OSS/sglang/python/sglang/srt/configs/step3_vl.py#L6-L30) | .py | defines: Step3VisionEncoderConfig, Step3TextConfig, Step3VLConfig |
| [python/sglang/srt/configs/step3p5.py :L6-L30](../../../../OSS/sglang/python/sglang/srt/configs/step3p5.py#L6-L30) | .py | defines: Step3p5Config |
| [python/sglang/srt/configs/step3p7.py :L6-L30](../../../../OSS/sglang/python/sglang/srt/configs/step3p7.py#L6-L30) | .py | defines: Step3p7VisionEncoderConfig, Step3p7Config |
| [python/sglang/srt/configs/unlimited_ocr.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/configs/unlimited_ocr.py#L34-L58) | .py | doc: Standalone UNLIMITED-OCR configuration and HF processor. defines: merge_mm_processor_kwargs, dynamic_preprocess, _page_cache_key, UnlimitedOCRHFProcessor, _stack_page_crops, UnlimitedL… |
| [python/sglang/srt/configs/unlimited_ocr_v2.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/configs/unlimited_ocr_v2.py#L13-L37) | .py | doc: Document serving policy and CLI declarations for Unlimited-OCR v2. defines: UocrDocumentConfig |
| [python/sglang/srt/configs/update_config.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/configs/update_config.py#L20-L44) | .py | defines: may_get_weight_block_size, get_moe_padding_size, get_num_heads_padding_size, resolve_head_dim, adjust_tp_num_heads_if_necessary, adjust_swa_num_heads_if_necessary, update_intermedi… |
| [python/sglang/srt/configs/utils.py :L12-L27](../../../../OSS/sglang/python/sglang/srt/configs/utils.py#L12-L27) | .py | defines: register_image_processor, register_processor |
| [python/sglang/srt/configs/xing4_0.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/configs/xing4_0.py#L13-L37) | .py | doc: Xing4_0 model configuration. defines: Xing4_0Config |
| [python/sglang/srt/configs/zaya.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/configs/zaya.py#L29-L53) | .py | doc: Configuration class for Zyphra ZAYA1 series models. defines: ZayaConfig, register_zaya_config |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
