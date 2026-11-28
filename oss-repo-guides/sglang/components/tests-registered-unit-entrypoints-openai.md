# Registered tests: unit/entrypoints/openai

**Scope:** test/registered/unit/entrypoints/openai · **Tracked files:** 28 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 28 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/entrypoints/openai/test_audio_chunking.py :L32-L56](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_audio_chunking.py#L32-L56) | .py | doc: Unit tests for energy-aware audio chunking (long-audio transcription). defines: _tone_with_silences, _wav_bytes, _decode, TestFindSplitPoint, TestSplitAudioEnergyAware |
| [test/registered/unit/entrypoints/openai/test_chat_prompt_round_trip.py :L22-L46](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_chat_prompt_round_trip.py#L22-L46) | .py | doc: Chat prompts must not go through text on tokenizers that can't round-trip. defines: FakeTokenizer, _server, _messages, TestProbe, TestRenderAndEncode, TestEnginePrompt |
| [test/registered/unit/entrypoints/openai/test_exa_search.py :L20-L44](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_exa_search.py#L20-L44) | .py | defines: ExaClientTestCase, ResponsesNativeWebSearchTestCase, NativeWebSearchIntegrationTestCase, FakeExaClient, FakeContext, HarmonyBrowserToolTestCase |
| [test/registered/unit/entrypoints/openai/test_kimi_token_provenance.py :L13-L37](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_kimi_token_provenance.py#L13-L37) | .py | defines: ledger, ids, test_one_batch_thinking_and_answer_have_distinct_tokens, test_utf8_split_and_repeated_token_positions, test_a_token_can_contribute_to_two_increments, test_markers_in_a… |
| [test/registered/unit/entrypoints/openai/test_matched_stop.py :L9-L33](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_matched_stop.py#L9-L33) | .py | defines: TestRegexPatternMaxLength |
| [test/registered/unit/entrypoints/openai/test_parallel_prompt_encode.py :L69-L93](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_parallel_prompt_encode.py#L69-L93) | .py | doc: Chunked prompt encoding must produce the ids the single encode produces. defines: _safe_backend_json, _tokenizer, _chunk_ids, _fuzz_texts, _EncodeCase, TestSafePipelineIdsAreIdentical,… |
| [test/registered/unit/entrypoints/openai/test_protocol.py :L48-L72](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_protocol.py#L48-L72) | .py | doc: Tests for OpenAI API protocol models defines: TestCompletionRequest, TestChatCompletionRequest, TestAudioContentParts, TestModelSerialization, TestFunctionDeferLoading, TestValidationE… |
| [test/registered/unit/entrypoints/openai/test_responses_custom_tools.py :L37-L61](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_responses_custom_tools.py#L37-L61) | .py | defines: _custom_request, CustomToolAdapterTestCase, CustomToolShimTestCase, CustomToolReplayTestCase, CustomToolStreamTestCase, CustomToolGlm47FormatTestCase, ReasoningEncryptedContentTest… |
| [test/registered/unit/entrypoints/openai/test_responses_namespace_tools.py :L50-L74](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_responses_namespace_tools.py#L50-L74) | .py | defines: _request, _muse_serving, NamespaceToolChatToolsTestCase, NamespaceToolTemplateTestCase, NamespaceToolCallOutputTestCase, NamespaceToolCallReplayTestCase |
| [test/registered/unit/entrypoints/openai/test_responses_namespaces.py :L23-L47](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_responses_namespaces.py#L23-L47) | .py | doc: Namespace request/output contracts, using existing CPU serving fixtures. defines: namespace, flatten, test_ambiguous_or_unsupported_namespace_rejected, test_named_choice_matches_public… |
| [test/registered/unit/entrypoints/openai/test_responses_protocol.py :L18-L42](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_responses_protocol.py#L18-L42) | .py | defines: _in_progress_response, ResponsesRequestTestCase, ResponsesSamplingParamsTestCase, IncludeOutputLogprobsTestCase, ThinkingControlTestCase, ResponsesResponseFromRequestTestCase, Inpu… |
| [test/registered/unit/entrypoints/openai/test_responses_shell.py :L25-L49](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_responses_shell.py#L25-L49) | .py | doc: Beam shell is a client-executed tool, never an inference-host executor. defines: shell_serving, registry, test_shell_uses_bash_command_schema, test_shell_rejects_unsupported_options_an… |
| [test/registered/unit/entrypoints/openai/test_responses_tool_imports.py :L14-L38](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_responses_tool_imports.py#L14-L38) | .py | defines: test_non_shell_tools_import_without_shell_sdk_types |
| [test/registered/unit/entrypoints/openai/test_serving_chat.py :L128-L152](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_serving_chat.py#L128-L152) | .py | doc: Unit-tests for OpenAIServingChat -- rewritten to use only the std-lib 'unittest'. defines: _spec_result, _use_chat_encoding, _MockTokenizerManager, _MockTemplateManager, TestChatTempla… |
| [test/registered/unit/entrypoints/openai/test_serving_completions.py :L30-L54](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_serving_completions.py#L30-L54) | .py | doc: Unit-tests for the refactored completions-serving handler (no pytest). defines: _spec_result, _MockTemplateManager, ServingCompletionTestCase |
| [test/registered/unit/entrypoints/openai/test_serving_decisions.py :L50-L74](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_serving_decisions.py#L50-L74) | .py | doc: Unit tests for /v1/decisions and /v1/systemone: request limits, prompt text, answer labels, and scoring. defines: _question, _request, _by_id, _encoded, _handler, UnknownTokenizer, Pla… |
| [test/registered/unit/entrypoints/openai/test_serving_deepseek_recipe.py :L16-L40](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_serving_deepseek_recipe.py#L16-L40) | .py | defines: _tokenizer_file, _serving, TestAdapterRegistry, TestHandlerRequestSemantics, _function, _crm, _addition, _tool_result … |
| [test/registered/unit/entrypoints/openai/test_serving_embedding.py :L21-L45](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_serving_embedding.py#L21-L45) | .py | doc: Unit tests for the OpenAIServingEmbedding class from serving_embedding.py. defines: _SglKernelMockLoader, _SglKernelMockFinder, _MockTokenizerManager, _MockTemplateManager, ServingEmbe… |
| [test/registered/unit/entrypoints/openai/test_serving_inkling.py :L23-L47](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_serving_inkling.py#L23-L47) | .py | defines: _inkling_serving, InklingReasoningEffortTest, InklingPromptTest, InklingTokenOutputTest |
| [test/registered/unit/entrypoints/openai/test_serving_lora_path.py :L46-L70](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_serving_lora_path.py#L46-L70) | .py | doc: The adapter named by ``model="base:adapter"``, or by an explicit defines: _MockTokenizerManager, _MockTemplateManager, TestServingLoRAPath |
| [test/registered/unit/entrypoints/openai/test_serving_responses.py :L68-L92](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_serving_responses.py#L68-L92) | .py | defines: InputMessageConstructionTestCase, ChatToolForwardingTestCase, ReasoningRequestForwardingTestCase, SkipSpecialTokensForwardingTestCase, ResponseTemplateRequiredToolTestCase, InputIt… |
| [test/registered/unit/entrypoints/openai/test_serving_responses_stream.py :L51-L75](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_serving_responses_stream.py#L51-L75) | .py | defines: NonHarmonyStreamTestCase, HarmonyStreamLifecycleTestCase, MultiToolCallStreamingOrderTestCase |
| [test/registered/unit/entrypoints/openai/test_serving_tokenize.py :L50-L74](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_serving_tokenize.py#L50-L74) | .py | defines: _tokenizer, _ids, _tokenize, TestTokenizeFormattingOptions, TestDetokenize |
| [test/registered/unit/entrypoints/openai/test_serving_transcription.py :L44-L68](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_serving_transcription.py#L44-L68) | .py | doc: Unit tests for OpenAIServingTranscription's streaming fused-autodetect path. defines: _chunk, _MockTokenizerManager, _deltas_from_sse, TestStreamingFusedAutodetect, _MockChunkTokenizer… |
| [test/registered/unit/entrypoints/openai/test_transcription_adapters.py :L43-L67](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_transcription_adapters.py#L43-L67) | .py | doc: Unit tests for the transcription-adapter registry and the ASR/audio adapters. defines: TestTranscriptionAdapterResolution, TestSpeechLMAdapterContract |
| [test/registered/unit/entrypoints/openai/test_usage_processor.py :L10-L34](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_usage_processor.py#L10-L34) | .py | defines: TestUsageProcessor |
| [test/registered/unit/entrypoints/openai/test_whisper_adapter.py :L26-L50](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/test_whisper_adapter.py#L26-L50) | .py | doc: Unit tests for the Whisper transcription adapter. defines: TestWhisperParseFusedOutput, TestWhisperLangTokenCoverage, TestWhisperStripSpecialTokens, TestWhisperBuildFusedAutodetectPara… |
| [test/registered/unit/entrypoints/openai/utils.py :L44-L68](../../../../OSS/sglang/test/registered/unit/entrypoints/openai/utils.py#L44-L68) | .py | doc: Stub CUDA-only deps before importing sglang.srt serving modules. Must defines: MockTokenizerManager, MockTemplateManager, make_serving, collect_stream_events, event_types, event_payloa… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
