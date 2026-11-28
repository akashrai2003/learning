# SRT parser

**Scope:** python/sglang/srt/parser · **Tracked files:** 23 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 23 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/parser/answer_frame.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/parser/answer_frame.py#L15-L39) | .py | defines: AnswerFrame, _canonical_inkling_auto_tool_schema, _token, InklingAnswerFrame |
| [python/sglang/srt/parser/beam.py :L69-L93](../../../../OSS/sglang/python/sglang/srt/parser/beam.py#L69-L93) | .py | doc: Beam response-template fallback profile. defines: BeamReasoningDetector |
| [python/sglang/srt/parser/chat_parsing/__init__.py :L1-L22](../../../../OSS/sglang/python/sglang/srt/parser/chat_parsing/__init__.py#L1-L22) | .py | doc: Response parsing: convert model-emitted text into the assistant-message |
| [python/sglang/srt/parser/chat_parsing/content_parsers.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/parser/chat_parsing/content_parsers.py#L27-L51) | .py | doc: This file contains the parsers used by chat response parsing. Each parser takes a chunk of captured text defines: _text, _int, _float, _bool, _json, _sub_parse, _json_advance, _json_ta… |
| [python/sglang/srt/parser/chat_parsing/response_parser.py :L38-L62](../../../../OSS/sglang/python/sglang/srt/parser/chat_parsing/response_parser.py#L38-L62) | .py | defines: _schema_types, _json_valued, _coerce, parse_response, ResponseParser |
| [python/sglang/srt/parser/chat_parsing/response_templates.py :L33-L57](../../../../OSS/sglang/python/sglang/srt/parser/chat_parsing/response_templates.py#L33-L57) | .py | doc: Template loading and validation for response_template dicts. defines: ResponseTemplateField, ResponseTemplate, _compile_anchor, _validate_template_shape, _build_field, load_response_te… |
| [python/sglang/srt/parser/code_completion_parser.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/parser/code_completion_parser.py#L27-L51) | .py | doc: Completion templates. defines: FimPosition, CompletionTemplate, register_completion_template, completion_template_exists, set_completion_template, generate_completion_prompt_from_reque… |
| [python/sglang/srt/parser/conversation.py :L42-L66](../../../../OSS/sglang/python/sglang/srt/parser/conversation.py#L42-L66) | .py | doc: Conversation chat templates. defines: read_system_prompt_from_file, SeparatorStyle, Conversation, register_conv_template, register_conv_template_matching_function, get_conv_template_by… |
| [python/sglang/srt/parser/deepseek_recipe_output.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/parser/deepseek_recipe_output.py#L27-L51) | .py | doc: Token-level output parsing for DeepSeek-V4 / V4.1 through deepseek-recipe's defines: RecipeToolCallDelta, RecipeOutputDelta, RecipeToolCall, whole_tool_calls, DeepSeekRecipeOutputParse… |
| [python/sglang/srt/parser/deepseek_recipe_renderer.py :L46-L70](../../../../OSS/sglang/python/sglang/srt/parser/deepseek_recipe_renderer.py#L46-L70) | .py | doc: DeepSeek-V4 / V4.1 prompts through deepseek-recipe, plus the SGLang extensions defines: load_deepseek_recipe, parse_effort_budget, pre_normalize, loaded_tools, _replaced, _with_host_se… |
| [python/sglang/srt/parser/glm53_chat_template.py :L53-L77](../../../../OSS/sglang/python/sglang/srt/parser/glm53_chat_template.py#L53-L77) | .py | doc: Python version of the GLM-5.3 and GLM-5.3-Flash chat templates. defines: _get, _first, _string, _is_iterable, _render_media, _visible_text, _unwrap_tool, _tool_to_json … |
| [python/sglang/srt/parser/harmony_parser.py :L7-L31](../../../../OSS/sglang/python/sglang/srt/parser/harmony_parser.py#L7-L31) | .py | defines: Event, Token, prefix_hold, iter_tokens, CanonicalStrategy, TextStrategy, HarmonyParser |
| [python/sglang/srt/parser/hunyuan_reasoning.py :L7-L31](../../../../OSS/sglang/python/sglang/srt/parser/hunyuan_reasoning.py#L7-L31) | .py | defines: uses_hunyuan_reasoning_effort, normalize_hunyuan_reasoning_effort |
| [python/sglang/srt/parser/inkling_output.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/parser/inkling_output.py#L27-L51) | .py | defines: InklingToolCall, InklingOutputDelta, InklingOutputParser, native_byte_ids, _DeltaBuilder |
| [python/sglang/srt/parser/inkling_renderer.py :L52-L76](../../../../OSS/sglang/python/sglang/srt/parser/inkling_renderer.py#L52-L76) | .py | defines: load_tml_renderers, check_served_tokenizer, render_inkling_messages, check_tool_call_author_name_mode, _drop_assistant_names, _unname_tool_calls, _write_tool_call_header_names, ren… |
| [python/sglang/srt/parser/inkling_tokenizer.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/parser/inkling_tokenizer.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/parser/jinja_template_utils.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/parser/jinja_template_utils.py#L30-L54) | .py | doc: Template utilities for Jinja template processing. defines: _is_var_access, _is_attr_access, _is_var_or_elems_access, _try_extract_ast, detect_jinja_template_content_format, jinja_templ… |
| [python/sglang/srt/parser/python_chat_template.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/parser/python_chat_template.py#L30-L54) | .py | doc: Chat templates rendered in Python instead of the checkpoint's Jinja template. defines: PythonChatTemplate, get_python_chat_template, may_replace_jinja_template, resolve_python_chat_tem… |
| [python/sglang/srt/parser/reasoning_parser.py :L54-L78](../../../../OSS/sglang/python/sglang/srt/parser/reasoning_parser.py#L54-L78) | .py | defines: StreamingParseResult, BaseReasoningFormatDetector, DeepSeekR1Detector, GigaChat4Detector, IQuestQ1ReasoningDetector, Qwen3Detector, Ernie5_5ReasoningDetector, KimiDetector … |
| [python/sglang/srt/parser/reasoning_parser_names.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/parser/reasoning_parser_names.py#L1-L25) | .py | doc: Reasoning parser names, kept in a dependency-free module (see |
| [python/sglang/srt/parser/response_template.py :L73-L97](../../../../OSS/sglang/python/sglang/srt/parser/response_template.py#L73-L97) | .py | doc: SGLang serving adapters for checkpoint-defined `response_template` grammars. defines: _ServingTemplates, validate_response_template_for_serving, _derive_serving_templates, _derive_serv… |
| [python/sglang/srt/parser/template_detection.py :L40-L64](../../../../OSS/sglang/python/sglang/srt/parser/template_detection.py#L40-L64) | .py | doc: Template detection utilities for auto-detecting reasoning and tool-call parsers. defines: TemplateDetectionContext, DetectionRule, ReasoningToggleConfig, _GenerationTagExtension, _has_… |
| [python/sglang/srt/parser/template_manager.py :L64-L88](../../../../OSS/sglang/python/sglang/srt/parser/template_manager.py#L64-L88) | .py | doc: Centralized template management for chat templates and completion templates. defines: TemplateManager |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
