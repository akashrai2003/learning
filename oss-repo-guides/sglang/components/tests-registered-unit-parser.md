# Registered tests: unit/parser

**Scope:** test/registered/unit/parser · **Tracked files:** 19 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 19 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/parser/inkling_tmlv0_golden.json :L1-L25](../../../../OSS/sglang/test/registered/unit/parser/inkling_tmlv0_golden.json#L1-L25) | .json | JSON keys: source, prompts, outputs |
| [test/registered/unit/parser/test_beam_response_template.py :L21-L45](../../../../OSS/sglang/test/registered/unit/parser/test_beam_response_template.py#L21-L45) | .py | doc: Tests for Beam response-template parsing. defines: _tool, _parameter, _continuation_call, _full_call, TestBeamResponseTemplate |
| [test/registered/unit/parser/test_chat_parsing.py :L214-L238](../../../../OSS/sglang/test/registered/unit/parser/test_chat_parsing.py#L214-L238) | .py | doc: Tests for the new declarative response_template parser. defines: ChatResponseTemplateParserTest, _chunk_fixed, _chunk_random, ResponseEventStreamTest, PrefixAndTruncationTest, _set_ala… |
| [test/registered/unit/parser/test_code_completion_parser.py :L24-L48](../../../../OSS/sglang/test/registered/unit/parser/test_code_completion_parser.py#L24-L48) | .py | doc: Unit tests for srt/parser/code_completion_parser.py defines: TestRegisterCompletionTemplate, TestGenerateCompletionPrompt, TestGenerateCompletionPromptFromRequest, TestSetCompletionTem… |
| [test/registered/unit/parser/test_conversation.py :L39-L63](../../../../OSS/sglang/test/registered/unit/parser/test_conversation.py#L39-L63) | .py | doc: Unit tests for srt/parser/conversation.py defines: TestConversationGetPrompt, TestConversationMethods, TestTemplateRegistry, TestGenerateEmbeddingConvs, TestGetFullMultimodalTextPrompt… |
| [test/registered/unit/parser/test_deepseek_recipe_renderer.py :L14-L38](../../../../OSS/sglang/test/registered/unit/parser/test_deepseek_recipe_renderer.py#L14-L38) | .py | defines: _tokenizer_file, TestPreNormalize, TestEffortBudget, TestDeepSeekRecipe |
| [test/registered/unit/parser/test_gigachat4_reasoning_parser.py :L15-L39](../../../../OSS/sglang/test/registered/unit/parser/test_gigachat4_reasoning_parser.py#L15-L39) | .py | doc: GigaChat 4 reasoning, truncation, and terminal-marker parsing. defines: TestGigaChat4ReasoningParser |
| [test/registered/unit/parser/test_glm53_chat_template.py :L243-L267](../../../../OSS/sglang/test/registered/unit/parser/test_glm53_chat_template.py#L243-L267) | .py | doc: GLM-5.3 / GLM-5.3-Flash Python chat templates. defines: _render, _glm53_like_template, _hf_config, _tiny_tokenizer, TestGlm53ChatTemplate, TestPythonChatTemplateSelection, TestTemplate… |
| [test/registered/unit/parser/test_harmony_parser.py :L19-L43](../../../../OSS/sglang/test/registered/unit/parser/test_harmony_parser.py#L19-L43) | .py | doc: Unit tests for srt/parser/harmony_parser.py defines: TestPrefixHold, TestIterTokens, TestCanonicalStrategy, TestTextStrategy, TestHarmonyParser, TestIntegrationScenarios, TestEdgeCases… |
| [test/registered/unit/parser/test_hunyuan_reasoning.py :L26-L43](../../../../OSS/sglang/test/registered/unit/parser/test_hunyuan_reasoning.py#L26-L43) | .py | defines: test_hunyuan_reasoning_effort_normalization |
| [test/registered/unit/parser/test_inkling2_renderer.py :L27-L51](../../../../OSS/sglang/test/registered/unit/parser/test_inkling2_renderer.py#L27-L51) | .py | doc: Chat rendering and response parsing across token boundaries. defines: _ids, _parse, _served_tokenizer, served, serving_context, _inkling2_serving, _message, _call … |
| [test/registered/unit/parser/test_inkling_renderer.py :L34-L58](../../../../OSS/sglang/test/registered/unit/parser/test_inkling_renderer.py#L34-L58) | .py | defines: TestInklingRenderer, _ids, _batch, _stream, TestInklingOutputParser |
| [test/registered/unit/parser/test_iquest_q1_reasoning_parser.py :L13-L37](../../../../OSS/sglang/test/registered/unit/parser/test_iquest_q1_reasoning_parser.py#L13-L37) | .py | defines: TestIQuestQ1ReasoningParser |
| [test/registered/unit/parser/test_jinja_template_utils.py :L18-L42](../../../../OSS/sglang/test/registered/unit/parser/test_jinja_template_utils.py#L18-L42) | .py | doc: Unit tests for srt/parser/jinja_template_utils.py defines: TestTemplateContentFormatDetection |
| [test/registered/unit/parser/test_k2_v3_reasoning_parser.py :L14-L38](../../../../OSS/sglang/test/registered/unit/parser/test_k2_v3_reasoning_parser.py#L14-L38) | .py | defines: TestK2V3ReasoningParser |
| [test/registered/unit/parser/test_kimik3_reasoning_parser.py :L20-L44](../../../../OSS/sglang/test/registered/unit/parser/test_kimik3_reasoning_parser.py#L20-L44) | .py | defines: _stream, _chunks, test_non_stream_reasoning_channels, test_non_stream_tools_channel_passthrough, test_non_stream_recovers_missing_think_separator, test_non_stream_strips_partial_ma… |
| [test/registered/unit/parser/test_reasoning_parser.py :L30-L54](../../../../OSS/sglang/test/registered/unit/parser/test_reasoning_parser.py#L30-L54) | .py | doc: Unit tests for srt/parser/reasoning_parser.py defines: TestBaseReasoningFormatDetector, TestDeepSeekR1Detector, TestQwen3Detector, TestDeepSeekV4Detector, TestInklingDetector, TestKimi… |
| [test/registered/unit/parser/test_response_template.py :L173-L197](../../../../OSS/sglang/test/registered/unit/parser/test_response_template.py#L173-L197) | .py | doc: Tests for checkpoint-driven response-template adapters. defines: _tool, _call_values, _chunks, _collect_tool_stream, TestResponseTemplateLoading, TestGemma4ResponseTemplateParity, Test… |
| [test/registered/unit/parser/test_template_manager.py :L25-L49](../../../../OSS/sglang/test/registered/unit/parser/test_template_manager.py#L25-L49) | .py | defines: _DummyTokenizer, _patch_hf_transformers, _glm53_template, TestTemplateManagerReasoningDetection, TestTemplateDetectionRuleMatrix, TestToolCallParserDetection, _declared, TestResolv… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
