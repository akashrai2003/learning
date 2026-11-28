# Registered tests: unit/configs

**Scope:** test/registered/unit/configs · **Tracked files:** 18 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 18 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/configs/test_cohere2_moe_config.py :L18-L42](../../../../OSS/sglang/test/registered/unit/configs/test_cohere2_moe_config.py#L18-L42) | .py | doc: Regression tests for Cohere2MoeConfig import (sgl-project/sglang#28233). defines: TestCohere2MoeConfig |
| [test/registered/unit/configs/test_deepseek_v4_fp4_detect.py :L23-L47](../../../../OSS/sglang/test/registered/unit/configs/test_deepseek_v4_fp4_detect.py#L23-L47) | .py | doc: Unit tests for try_detect_fp4_experts (DeepSeek V4 routed-expert layout). defines: _make_checkpoint, test_unquantized_expert_dtype_detects_not_fp4, test_quantized_expert_dtype_detectio… |
| [test/registered/unit/configs/test_dspark_quantization_config.py :L29-L53](../../../../OSS/sglang/test/registered/unit/configs/test_dspark_quantization_config.py#L29-L53) | .py | doc: Exercise DSpark draft quantization through real local configuration entry points. defines: TestDSparkQuantizationConfig |
| [test/registered/unit/configs/test_embedding_model_spec.py :L23-L47](../../../../OSS/sglang/test/registered/unit/configs/test_embedding_model_spec.py#L23-L47) | .py | defines: TestEmbeddingModelSpec |
| [test/registered/unit/configs/test_ernie55_config.py :L42-L66](../../../../OSS/sglang/test/registered/unit/configs/test_ernie55_config.py#L42-L66) | .py | defines: _config, TestErnie5_5_MoeConfigCompressRatios, TestErnie5_5_MoeConfigRequiredFields, TestErnie5_5DraftConfigs, TestErnie5_5ServerArgOverrides |
| [test/registered/unit/configs/test_inkling_config.py :L19-L43](../../../../OSS/sglang/test/registered/unit/configs/test_inkling_config.py#L19-L43) | .py | doc: Output-only precision must not promote CPU head operands to FP32. defines: TestInklingHeadPrecision |
| [test/registered/unit/configs/test_laguna_config.py :L32-L56](../../../../OSS/sglang/test/registered/unit/configs/test_laguna_config.py#L32-L56) | .py | doc: Regression: SGLang must not double-apply Laguna's YaRN mscale. defines: TestLagunaRopeScaling |
| [test/registered/unit/configs/test_linear_attn_model_registry.py :L19-L43](../../../../OSS/sglang/test/registered/unit/configs/test_linear_attn_model_registry.py#L19-L43) | .py | doc: Unit tests for srt/configs/linear_attn_model_registry.py defines: FakeLinearAttnConfig, FakeVLMWrapperConfig, AnotherConfig, TestLinearAttnModelRegistry |
| [test/registered/unit/configs/test_locate_anything_config.py :L15-L39](../../../../OSS/sglang/test/registered/unit/configs/test_locate_anything_config.py#L15-L39) | .py | doc: Unit tests for ``sglang.srt.configs.locate_anything.LocateAnythingConfig``. defines: TestLocateAnythingConfig |
| [test/registered/unit/configs/test_minicpm_config.py :L35-L59](../../../../OSS/sglang/test/registered/unit/configs/test_minicpm_config.py#L35-L59) | .py | defines: test_minicpm_empty_mixer_types_default_to_full_attention, test_minicpm_sparse_config_uses_nested_fields_only, test_minicpm_short_mixer_pattern_repeats_to_layer_count, test_minicpm_… |
| [test/registered/unit/configs/test_model_config.py :L46-L70](../../../../OSS/sglang/test/registered/unit/configs/test_model_config.py#L46-L70) | .py | doc: Unit tests for model configuration. defines: TestHybridLayerIds, TestEmbeddingGemmaConfig, TestEmbeddingNemotron3Config, TestDraftModelConfig, TestExternalModelConfig, TestReasoningTok… |
| [test/registered/unit/configs/test_model_config_parser_registry.py :L19-L43](../../../../OSS/sglang/test/registered/unit/configs/test_model_config_parser_registry.py#L19-L43) | .py | doc: Unit tests for srt/configs/model_config_parser_registry.py defines: _FakeParser, _AnotherFakeParser, TestModelConfigParserRegistry |
| [test/registered/unit/configs/test_model_config_scaling.py :L12-L36](../../../../OSS/sglang/test/registered/unit/configs/test_model_config_scaling.py#L12-L36) | .py | defines: _mla_scaling, TestMlaMscaleScaling, TestInitMlaScaling |
| [test/registered/unit/configs/test_model_config_shapes.py :L16-L40](../../../../OSS/sglang/test/registered/unit/configs/test_model_config_shapes.py#L16-L40) | .py | defines: _make_text_config, _make_external_mla_config, TestModelConfigShapes |
| [test/registered/unit/configs/test_multimodal_piecewise_cuda_graph.py :L32-L56](../../../../OSS/sglang/test/registered/unit/configs/test_multimodal_piecewise_cuda_graph.py#L32-L56) | .py | doc: Regression tests for multimodal piecewise CUDA graph opt-ins. defines: TestMultimodalPiecewiseCudaGraph |
| [test/registered/unit/configs/test_nano_nemotron_vl_config.py :L18-L42](../../../../OSS/sglang/test/registered/unit/configs/test_nano_nemotron_vl_config.py#L18-L42) | .py | doc: Unit tests for Nano Nemotron VL configuration compatibility. defines: TestNemotronHConfig, TestNemotronHOmniConfig |
| [test/registered/unit/configs/test_quant_config_parsing.py :L18-L42](../../../../OSS/sglang/test/registered/unit/configs/test_quant_config_parsing.py#L18-L42) | .py | defines: TestQuantLogString, TestCPUGPTQDynamicConfig |
| [test/registered/unit/configs/test_zaya_config.py :L12-L36](../../../../OSS/sglang/test/registered/unit/configs/test_zaya_config.py#L12-L36) | .py | doc: Unit tests for ``sglang.srt.configs.zaya.ZayaConfig``. defines: TestZayaConfig |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
