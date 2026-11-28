# Registered tests: unit/function call

**Scope:** test/registered/unit/function_call · **Tracked files:** 30 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 30 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/function_call/test_deepseekv32_detector.py :L16-L40](../../../../OSS/sglang/test/registered/unit/function_call/test_deepseekv32_detector.py#L16-L40) | .py | doc: Unit tests for DeepSeekV32Detector DSML streaming — no server, no model loading. defines: _wrapped, _invoke, _param, _weather_call, TestDeepSeekV32Streaming |
| [test/registered/unit/function_call/test_deepseekv41_detector.py :L29-L53](../../../../OSS/sglang/test/registered/unit/function_call/test_deepseekv41_detector.py#L29-L53) | .py | doc: Unit tests for DeepSeekV41Detector (spaced DSML tags) -- no server, no model loading. defines: _tools, _render_assistant, TestDeepSeekV41ConstrainedDecoding, TestDeepSeekV41ParameterGr… |
| [test/registered/unit/function_call/test_dots_detector.py :L13-L37](../../../../OSS/sglang/test/registered/unit/function_call/test_dots_detector.py#L13-L37) | .py | defines: _tool, TestDotsToolDetector |
| [test/registered/unit/function_call/test_ernie55_detector.py :L50-L74](../../../../OSS/sglang/test/registered/unit/function_call/test_ernie55_detector.py#L50-L74) | .py | defines: TestErnie5_5ToolCallParser, _block, _invoke, _param, _chunks, _stream, TestErnie5_5ToolCallStreaming |
| [test/registered/unit/function_call/test_function_call_parser.py :L53-L77](../../../../OSS/sglang/test/registered/unit/function_call/test_function_call_parser.py#L53-L77) | .py | defines: _shared_tokenizer, TestInklingDetector, TestPythonicDetector, TestMistralDetector, TestBaseFormatDetector, TestLlama32Detector, TestKimiK2Detector, TestDeepSeekV3Detector … |
| [test/registered/unit/function_call/test_gigachat4_detector.py :L20-L44](../../../../OSS/sglang/test/registered/unit/function_call/test_gigachat4_detector.py#L20-L44) | .py | doc: GCML streaming and non-streaming must agree when generation ends. defines: invoke, TestGigaChat4Detector |
| [test/registered/unit/function_call/test_glm47_schema_types.py :L12-L36](../../../../OSS/sglang/test/registered/unit/function_call/test_glm47_schema_types.py#L12-L36) | .py | defines: TestGlm47SchemaTypes |
| [test/registered/unit/function_call/test_granite_toolcall_detector.py :L16-L40](../../../../OSS/sglang/test/registered/unit/function_call/test_granite_toolcall_detector.py#L16-L40) | .py | doc: Unit tests for GraniteToolCallDetector — no server, no model loading. defines: _call, _assemble, TestGraniteToolCallDetector |
| [test/registered/unit/function_call/test_hermes_detector.py :L13-L37](../../../../OSS/sglang/test/registered/unit/function_call/test_hermes_detector.py#L13-L37) | .py | doc: Unit tests for HermesDetector — no server, no model loading. defines: TestHermesDetector |
| [test/registered/unit/function_call/test_hunyuan_detector.py :L14-L38](../../../../OSS/sglang/test/registered/unit/function_call/test_hunyuan_detector.py#L14-L38) | .py | doc: Unit tests for HunyuanDetector - no server, no model loading. defines: _make_tools, _Hy4Tokenizer, TestHunyuanDetectorHasToolCall, TestHunyuanDetectorDetectAndParse, TestHunyuanDetecto… |
| [test/registered/unit/function_call/test_iquest_q1_detector.py :L19-L43](../../../../OSS/sglang/test/registered/unit/function_call/test_iquest_q1_detector.py#L19-L43) | .py | defines: TestIQuestQ1Detector, TestIQuestQ1NonStreamingServingPath |
| [test/registered/unit/function_call/test_json_schema_constraint.py :L25-L49](../../../../OSS/sglang/test/registered/unit/function_call/test_json_schema_constraint.py#L25-L49) | .py | doc: Tests for JSON schema constraint functionality used by JsonArrayParser defines: TestJsonSchemaConstraint |
| [test/registered/unit/function_call/test_k2_v3_detector.py :L14-L38](../../../../OSS/sglang/test/registered/unit/function_call/test_k2_v3_detector.py#L14-L38) | .py | defines: make_weather_tool, make_reasoning_with_tool_marker, TestK2V3Detector |
| [test/registered/unit/function_call/test_kimik3_structural_tag.py :L42-L66](../../../../OSS/sglang/test/registered/unit/function_call/test_kimik3_structural_tag.py#L42-L66) | .py | defines: _tool, _argument, _call, _tools_section, _grammar, _accepts, _encode_with_close_token, _token_accepts … |
| [test/registered/unit/function_call/test_llama32_detector.py :L13-L37](../../../../OSS/sglang/test/registered/unit/function_call/test_llama32_detector.py#L13-L37) | .py | doc: Unit tests for Llama32Detector — no server, no model loading. defines: TestLlama32Detector |
| [test/registered/unit/function_call/test_minicpm5_detector.py :L14-L38](../../../../OSS/sglang/test/registered/unit/function_call/test_minicpm5_detector.py#L14-L38) | .py | defines: make_tools_weather, make_tools_sum, make_tools_config, make_tools_no_required, test_detect_and_parse_single_call_v3, test_detect_and_parse_cdata_multiline_v3, test_unknown_tool_blo… |
| [test/registered/unit/function_call/test_minimax_m2_detector.py :L16-L40](../../../../OSS/sglang/test/registered/unit/function_call/test_minimax_m2_detector.py#L16-L40) | .py | defines: TestMinimaxM2DetectorStreaming |
| [test/registered/unit/function_call/test_minimax_m3_detector.py :L15-L39](../../../../OSS/sglang/test/registered/unit/function_call/test_minimax_m3_detector.py#L15-L39) | .py | defines: _make_tools, _wire, _segments, _collect_streamed_tool_calls, _stream_segments, _parse_segments, TestMinimaxM3HasToolCall, TestMinimaxM3DetectAndParse … |
| [test/registered/unit/function_call/test_mistral_detector.py :L13-L37](../../../../OSS/sglang/test/registered/unit/function_call/test_mistral_detector.py#L13-L37) | .py | doc: Unit tests for MistralDetector — no server, no model loading. defines: TestMistralDetector |
| [test/registered/unit/function_call/test_muse_glimmer_detector.py :L24-L48](../../../../OSS/sglang/test/registered/unit/function_call/test_muse_glimmer_detector.py#L24-L48) | .py | doc: Unit tests for the Muse Glimmer ATEM tool-call detector — no server, no model loading. defines: atem, TestMuseGlimmerDetector |
| [test/registered/unit/function_call/test_muse_glimmer_format.py :L33-L57](../../../../OSS/sglang/test/registered/unit/function_call/test_muse_glimmer_format.py#L33-L57) | .py | doc: Unit tests for muse_glimmer_format helpers — no server, no model loading. defines: TestHasAtemMarkers, TestPartialMarkerLen, TestCouldStartHeader |
| [test/registered/unit/function_call/test_normalize_json_schema_types.py :L15-L39](../../../../OSS/sglang/test/registered/unit/function_call/test_normalize_json_schema_types.py#L15-L39) | .py | doc: Unit tests for tool-parameter schema alias normalization. defines: TestNormalizeJsonSchemaTypes |
| [test/registered/unit/function_call/test_parallel_tool_calls.py :L30-L54](../../../../OSS/sglang/test/registered/unit/function_call/test_parallel_tool_calls.py#L30-L54) | .py | defines: TestParallelToolCalls |
| [test/registered/unit/function_call/test_poolside_v1_detector.py :L14-L38](../../../../OSS/sglang/test/registered/unit/function_call/test_poolside_v1_detector.py#L14-L38) | .py | doc: Unit tests for PoolsideV1Detector — no server, no model loading. defines: TestPoolsideV1Detector |
| [test/registered/unit/function_call/test_response_template_structural_tag.py :L67-L91](../../../../OSS/sglang/test/registered/unit/function_call/test_response_template_structural_tag.py#L67-L91) | .py | doc: Tests for tool call structural tags derived from response templates. defines: _build, _accepts, TestToolCallStructuralTag, _tool, _call |
| [test/registered/unit/function_call/test_spark25_detector.py :L16-L40](../../../../OSS/sglang/test/registered/unit/function_call/test_spark25_detector.py#L16-L40) | .py | doc: Unit tests for Spark25Detector - no server, no model loading. defines: _xml, _tools, TestSpark25DetectorDetectAndParse, TestSpark25DetectorStreaming |
| [test/registered/unit/function_call/test_streaming_chunk_boundaries.py :L70-L94](../../../../OSS/sglang/test/registered/unit/function_call/test_streaming_chunk_boundaries.py#L70-L94) | .py | doc: Streamed tool calls must not depend on how the output is chunked. defines: Sample, _calls, _json_calls, _dsml, _stream, TestStreamingChunkBoundaries, _make_test |
| [test/registered/unit/function_call/test_structural_tag_excludes.py :L16-L40](../../../../OSS/sglang/test/registered/unit/function_call/test_structural_tag_excludes.py#L16-L40) | .py | doc: Unit tests for strip_structural_tag_excludes — no server, no model loading. defines: _weather_tool, _collect_excludes, TestStripStructuralTagExcludes |
| [test/registered/unit/function_call/test_unknown_tool_name.py :L17-L41](../../../../OSS/sglang/test/registered/unit/function_call/test_unknown_tool_name.py#L17-L41) | .py | defines: DummyDetector, test_unknown_tool_name_dropped_default, test_unknown_tool_name_forwarded, test_internlm_forwards_unknown_tool_and_keeps_known_calls |
| [test/registered/unit/function_call/test_xing4_0_detector.py :L19-L43](../../../../OSS/sglang/test/registered/unit/function_call/test_xing4_0_detector.py#L19-L43) | .py | doc: Unit tests for Xing4_0Detector - no server, no model loading. defines: _tag_call, _json_call, _raw_call, _tools, _tools_without_time, _stream, TestXing4_0DetectorNonStream, TestXing4_0… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
