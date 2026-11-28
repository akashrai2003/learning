# Registered tests: openai server

**Scope:** test/registered/openai_server · **Tracked files:** 11 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/openai_server/basic/test_http2_server.py :L34-L58](../../../../OSS/sglang/test/registered/openai_server/basic/test_http2_server.py#L34-L58) | .py | doc: Test HTTP/2 server (Granian) with basic OpenAI-compatible endpoints. defines: TestHTTP2Server, TestHTTP2ServerMultiTokenizer |
| [test/registered/openai_server/basic/test_openai_completion_rust.py :L24-L48](../../../../OSS/sglang/test/registered/openai_server/basic/test_openai_completion_rust.py#L24-L48) | .py | defines: TestOpenAICompletionRustParity |
| [test/registered/openai_server/basic/test_openai_server.py :L38-L62](../../../../OSS/sglang/test/registered/openai_server/basic/test_openai_server.py#L38-L62) | .py | doc: python3 -m unittest openai_server.basic.test_openai_server.TestOpenAIServer.test_completion defines: TestOpenAIServer, TestOpenAICompletionWithRust, TestOpenAIChatWithRust, TestOpenAIS… |
| [test/registered/openai_server/basic/test_serving_transcription.py :L33-L57](../../../../OSS/sglang/test/registered/openai_server/basic/test_serving_transcription.py#L33-L57) | .py | doc: Test the OpenAI-compatible /v1/audio/transcriptions endpoint with Whisper. defines: download_audio_bytes, long_audio_wav_bytes, TestServingTranscription |
| [test/registered/openai_server/features/test_openai_server_hidden_states.py :L27-L51](../../../../OSS/sglang/test/registered/openai_server/features/test_openai_server_hidden_states.py#L27-L51) | .py | defines: BaseTestOpenAIServerWithHiddenStates, TestOpenAIServerWithHiddenStatesEnabled, TestOpenAIServerWithHiddenStatesEnabledAndCUDAGraphDisabled, TestOpenAIServerWithEAGLEAndHiddenStates… |
| [test/registered/openai_server/function_call/test_anthropic_tool_use.py :L84-L108](../../../../OSS/sglang/test/registered/openai_server/function_call/test_anthropic_tool_use.py#L84-L108) | .py | doc: Tests for Anthropic-compatible tool use via the /v1/messages endpoint. defines: TestAnthropicToolUse |
| [test/registered/openai_server/function_call/test_openai_function_calling.py :L31-L55](../../../../OSS/sglang/test/registered/openai_server/function_call/test_openai_function_calling.py#L31-L55) | .py | defines: _model_path, _server_args, TestOpenAIServerFunctionCalling, TestOpenAIPythonicFunctionCalling, TestOpenAIFunctionCallingWithRust, TestOpenAIPythonicFunctionCallingWithRust |
| [test/registered/openai_server/validation/test_large_max_new_tokens.py :L34-L58](../../../../OSS/sglang/test/registered/openai_server/validation/test_large_max_new_tokens.py#L34-L58) | .py | doc: python3 -m unittest openai_server.validation.test_large_max_new_tokens.TestLargeMaxNewTokens.test_chat_completion defines: TestLargeMaxNewTokens |
| [test/registered/openai_server/validation/test_malformed_requests.py :L69-L93](../../../../OSS/sglang/test/registered/openai_server/validation/test_malformed_requests.py#L69-L93) | .py | doc: Malformed requests to /v1/completions, /v1/chat/completions and /generate get a defines: Case, _is_model, _accepted_kinds, _metadata, _annotated_constraints, _declares_values, _bound_c… |
| [test/registered/openai_server/validation/test_matched_stop.py :L22-L40](../../../../OSS/sglang/test/registered/openai_server/validation/test_matched_stop.py#L22-L40) | .py | defines: TestMatchedStop |
| [test/registered/openai_server/validation/test_request_length_validation.py :L20-L44](../../../../OSS/sglang/test/registered/openai_server/validation/test_request_length_validation.py#L20-L44) | .py | defines: TestRequestLengthValidation |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
