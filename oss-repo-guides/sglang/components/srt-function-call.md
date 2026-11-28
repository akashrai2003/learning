# SRT function call

**Scope:** python/sglang/srt/function_call · **Tracked files:** 54 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 54 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/function_call/apertus2509_detector.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/function_call/apertus2509_detector.py#L18-L42) | .py | defines: Apertus2509Detector |
| [python/sglang/srt/function_call/base_format_detector.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/function_call/base_format_detector.py#L35-L59) | .py | defines: BaseFormatDetector |
| [python/sglang/srt/function_call/beam_detector.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/function_call/beam_detector.py#L14-L38) | .py | doc: Beam response-template fallback detector. defines: BeamDetector |
| [python/sglang/srt/function_call/cohere_command4_detector.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/function_call/cohere_command4_detector.py#L21-L45) | .py | defines: CohereCommand4Detector |
| [python/sglang/srt/function_call/core_types.py :L7-L31](../../../../OSS/sglang/python/sglang/srt/function_call/core_types.py#L7-L31) | .py | defines: ToolCallItem, StreamingParseResult, StructureInfo |
| [python/sglang/srt/function_call/deepseekv31_detector.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/function_call/deepseekv31_detector.py#L19-L43) | .py | defines: DeepSeekV31Detector |
| [python/sglang/srt/function_call/deepseekv32_detector.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/function_call/deepseekv32_detector.py#L17-L41) | .py | defines: _reject_json_constant, DeepSeekV32Detector |
| [python/sglang/srt/function_call/deepseekv3_detector.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/function_call/deepseekv3_detector.py#L19-L43) | .py | defines: DeepSeekV3Detector |
| [python/sglang/srt/function_call/deepseekv41_detector.py :L6-L17](../../../../OSS/sglang/python/sglang/srt/function_call/deepseekv41_detector.py#L6-L17) | .py | defines: DeepSeekV41Detector |
| [python/sglang/srt/function_call/deepseekv4_detector.py :L8-L15](../../../../OSS/sglang/python/sglang/srt/function_call/deepseekv4_detector.py#L8-L15) | .py | defines: DeepSeekV4Detector |
| [python/sglang/srt/function_call/dots_detector.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/function_call/dots_detector.py#L27-L51) | .py | defines: DotsToolDetector |
| [python/sglang/srt/function_call/ernie55_detector.py :L44-L68](../../../../OSS/sglang/python/sglang/srt/function_call/ernie55_detector.py#L44-L68) | .py | defines: _lookup_json_pointer, resolve_local_refs, extract_types_from_schema, convert_param_value_with_types, _json_string_body, Ernie5_5Detector |
| [python/sglang/srt/function_call/function_call_parser.py :L74-L98](../../../../OSS/sglang/python/sglang/srt/function_call/function_call_parser.py#L74-L98) | .py | defines: FunctionCallParser |
| [python/sglang/srt/function_call/gemma4_detector.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/function_call/gemma4_detector.py#L21-L45) | .py | defines: _parse_gemma4_value, _parse_gemma4_array, _parse_gemma4_args, _find_matching_brace, Gemma4Detector |
| [python/sglang/srt/function_call/gigachat35_detector.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/function_call/gigachat35_detector.py#L34-L58) | .py | defines: _strip_trailing_markers, _parse_gcml_invoke_body, GigaChat35Detector |
| [python/sglang/srt/function_call/gigachat3_detector.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/function_call/gigachat3_detector.py#L37-L61) | .py | defines: GigaChat3Detector |
| [python/sglang/srt/function_call/gigachat4_detector.py :L12-L26](../../../../OSS/sglang/python/sglang/srt/function_call/gigachat4_detector.py#L12-L26) | .py | defines: GigaChat4Detector |
| [python/sglang/srt/function_call/glm47_moe_detector.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/function_call/glm47_moe_detector.py#L25-L49) | .py | defines: _glm47_native_structural_tag_available, StreamState, _json_type, _json_equal, _matches_discriminators, _argument_types, _get_argument_types, get_argument_type … |
| [python/sglang/srt/function_call/glm4_moe_detector.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/function_call/glm4_moe_detector.py#L29-L53) | .py | defines: StreamState, _argument_allows_null, _resolve_local_ref, _all_valid, _any_valid, _null_validity, _is_json_null, _is_potential_json_null … |
| [python/sglang/srt/function_call/gpt_oss_detector.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/function_call/gpt_oss_detector.py#L19-L43) | .py | defines: GptOssDetector |
| [python/sglang/srt/function_call/granite_toolcall_detector.py :L46-L70](../../../../OSS/sglang/python/sglang/srt/function_call/granite_toolcall_detector.py#L46-L70) | .py | doc: Tool-call detector for Granite 4.2 (``--tool-call-parser granite_toolcall_parser``). defines: GraniteToolCallDetector |
| [python/sglang/srt/function_call/hermes_detector.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/function_call/hermes_detector.py#L17-L41) | .py | defines: HermesDetector |
| [python/sglang/srt/function_call/hunyuan_detector.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/function_call/hunyuan_detector.py#L37-L61) | .py | defines: resolve_hunyuan_tokens, HunyuanDetector |
| [python/sglang/srt/function_call/inkling2_detector.py :L5-L11](../../../../OSS/sglang/python/sglang/srt/function_call/inkling2_detector.py#L5-L11) | .py | defines: Inkling2Detector |
| [python/sglang/srt/function_call/inkling_detector.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/function_call/inkling_detector.py#L28-L52) | .py | defines: _reject_nonfinite_number, InklingDetector |
| [python/sglang/srt/function_call/internlm_detector.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/function_call/internlm_detector.py#L21-L45) | .py | defines: InternlmDetector |
| [python/sglang/srt/function_call/iquest_q1_detector.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/function_call/iquest_q1_detector.py#L13-L37) | .py | defines: IQuestQ1Detector, IQuestQ1JsonToolParser |
| [python/sglang/srt/function_call/json_array_parser.py :L8-L32](../../../../OSS/sglang/python/sglang/srt/function_call/json_array_parser.py#L8-L32) | .py | defines: JsonArrayParser |
| [python/sglang/srt/function_call/k2_v3_detector.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/function_call/k2_v3_detector.py#L27-L51) | .py | doc: Tool-call parsing for the canonical K2 Horizon (K2-v3) IFM format. defines: K2V3Detector |
| [python/sglang/srt/function_call/kimik2_detector.py :L33-L57](../../../../OSS/sglang/python/sglang/srt/function_call/kimik2_detector.py#L33-L57) | .py | defines: _strip_special_tokens, KimiK2Detector |
| [python/sglang/srt/function_call/kimik3_detector.py :L45-L69](../../../../OSS/sglang/python/sglang/srt/function_call/kimik3_detector.py#L45-L69) | .py | defines: _unescape_attr, _parse_attrs, KimiK3Detector |
| [python/sglang/srt/function_call/kimik3_format.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/function_call/kimik3_format.py#L27-L51) | .py | defines: partial_suffix_len, strip_partial_marker_suffix, strip_response_wrappers |
| [python/sglang/srt/function_call/kimik3_structural_tag.py :L87-L111](../../../../OSS/sglang/python/sglang/srt/function_call/kimik3_structural_tag.py#L87-L111) | .py | defines: _escape_attr, _json_type, _matches_json_type, _resolve_local_ref, _schema_types, _with_root_definitions, _is_root_structure_ref, _localize_root_refs … |
| [python/sglang/srt/function_call/lfm2_detector.py :L54-L78](../../../../OSS/sglang/python/sglang/srt/function_call/lfm2_detector.py#L54-L78) | .py | doc: Detector for LFM2 (Liquid Foundation Model 2) function call format. defines: _rename_reserved_kwargs, _restore_reserved_kwarg_names, _is_escaped, _escape_nested_quotes_in_strings, _esc… |
| [python/sglang/srt/function_call/ling3_detector.py :L6-L30](../../../../OSS/sglang/python/sglang/srt/function_call/ling3_detector.py#L6-L30) | .py | defines: Ling3Detector |
| [python/sglang/srt/function_call/llama32_detector.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/function_call/llama32_detector.py#L18-L42) | .py | defines: Llama32Detector |
| [python/sglang/srt/function_call/mimo_detector.py :L33-L57](../../../../OSS/sglang/python/sglang/srt/function_call/mimo_detector.py#L33-L57) | .py | defines: _get_param_type, _convert_param_value, MiMoDetector |
| [python/sglang/srt/function_call/minicpm5_detector.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/function_call/minicpm5_detector.py#L35-L59) | .py | defines: get_argument_type, parse_arguments, MiniCPM5Detector |
| [python/sglang/srt/function_call/minimax_m2.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/function_call/minimax_m2.py#L18-L42) | .py | defines: MinimaxM2Detector |
| [python/sglang/srt/function_call/minimax_m3.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/function_call/minimax_m3.py#L30-L54) | .py | defines: MinimaxM3Detector |
| [python/sglang/srt/function_call/mistral_detector.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/function_call/mistral_detector.py#L18-L42) | .py | defines: MistralDetector |
| [python/sglang/srt/function_call/muse_glimmer_detector.py :L44-L68](../../../../OSS/sglang/python/sglang/srt/function_call/muse_glimmer_detector.py#L44-L68) | .py | defines: _is_tool_channel, _decode_value, _normalize_name, MuseGlimmerDetector |
| [python/sglang/srt/function_call/muse_glimmer_format.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/function_call/muse_glimmer_format.py#L25-L49) | .py | doc: Muse Glimmer wire format, shared by its reasoning and function-call detectors. defines: could_start_header, has_atem_markers, partial_marker_len |
| [python/sglang/srt/function_call/parser_names.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/function_call/parser_names.py#L1-L25) | .py | doc: Tool-call parser names, kept in a dependency-free module. |
| [python/sglang/srt/function_call/poolside_v1_detector.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/function_call/poolside_v1_detector.py#L20-L44) | .py | defines: _ParseState, PoolsideV1Detector |
| [python/sglang/srt/function_call/pythonic_detector.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/function_call/pythonic_detector.py#L20-L44) | .py | defines: PythonicDetector |
| [python/sglang/srt/function_call/qwen25_detector.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/function_call/qwen25_detector.py#L17-L41) | .py | defines: Qwen25Detector |
| [python/sglang/srt/function_call/qwen3_coder_detector.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/function_call/qwen3_coder_detector.py#L23-L47) | .py | defines: Qwen3CoderDetector |
| [python/sglang/srt/function_call/response_template_structural_tag.py :L122-L146](../../../../OSS/sglang/python/sglang/srt/function_call/response_template_structural_tag.py#L122-L146) | .py | doc: Structural tags for tool calls, derived from a response template. defines: _split_group, _literals, _alternatives, _concatenation, _openers, _continuing, _escape, _call_opener … |
| [python/sglang/srt/function_call/spark25_detector.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/function_call/spark25_detector.py#L30-L54) | .py | defines: _Spark2_5ToolCall, _get_param_type, _convert_value, _parse_tool_call_xml, _partial_marker_suffix_length, Spark25Detector |
| [python/sglang/srt/function_call/step3_detector.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/function_call/step3_detector.py#L21-L45) | .py | defines: get_argument_type, parse_arguments, Step3Detector |
| [python/sglang/srt/function_call/trinity_detector.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/function_call/trinity_detector.py#L11-L35) | .py | defines: TrinityDetector |
| [python/sglang/srt/function_call/utils.py :L79-L103](../../../../OSS/sglang/python/sglang/srt/function_call/utils.py#L79-L103) | .py | defines: _matches_type_prefix, _normalize_single_type, _normalize_type_list, without_schema_identifiers, normalize_json_schema_types, _find_common_prefix, _partial_json_loads, _is_complete_… |
| [python/sglang/srt/function_call/xing4_0_detector.py :L47-L71](../../../../OSS/sglang/python/sglang/srt/function_call/xing4_0_detector.py#L47-L71) | .py | doc: Tool call detector for Xing4_0 models. defines: _tool_parameters, _iter_tool_names, _is_string_type, _deserialize, _mapping_arguments, _split_payload, _parse_payload, _partial_suffix_l… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
