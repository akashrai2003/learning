# SGLang router: src/protocol

**Scope:** sgl-router/src/protocol · **Tracked files:** 10 · **Revision:** 0d311f2508d8

Gateway and KV-indexer code discover engines and apply health, admission, cache-aware and routing policy; router selects an engine but does not execute model kernels.

## How the files collaborate

The router entrypoint constructs configuration, discovery and server state; handlers apply admission/auth/health, choose a policy, call an engine client and stream or aggregate its response. Follow cancellation and unhealthy-engine behavior. The router selects an SRT endpoint; it does not own model weights or GPU kernels.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [sgl-router/src/protocol/anthropic/mod.rs :L5-L29](../../../../OSS/sglang/sgl-router/src/protocol/anthropic/mod.rs#L5-L29) | .rs | Rust declarations: request, response, stream, usage_from_chat, stop_reason, error_type, error_body, wrap_error_body, tool_input, tests |
| [sgl-router/src/protocol/anthropic/request.rs :L10-L34](../../../../OSS/sglang/sgl-router/src/protocol/anthropic/request.rs#L10-L34) | .rs | Rust declarations: EchoContext, Converted, to_chat, thinking_enabled, system_text, system_turn_text, Turn, merge_turns, convert_user, tool_result_contents |
| [sgl-router/src/protocol/anthropic/response.rs :L10-L34](../../../../OSS/sglang/sgl-router/src/protocol/anthropic/response.rs#L10-L34) | .rs | Rust declarations: chat_to_message, tests, echo, thinking_text_and_usage, tool_use_and_truncation |
| [sgl-router/src/protocol/anthropic/stream.rs :L14-L38](../../../../OSS/sglang/sgl-router/src/protocol/anthropic/stream.rs#L14-L38) | .rs | Rust declarations: Kind, MessagesStream, new, handle_line, ensure_started, text, tool_call, flush_held, open_block, delta |
| [sgl-router/src/protocol/mod.rs :L5-L29](../../../../OSS/sglang/sgl-router/src/protocol/mod.rs#L5-L29) | .rs | Rust declarations: anthropic, responses, sse, scrub_message, new_id, openai_error_type, upstream_error, tests, scrubs_5xx_and_tracebacks, upstream_error_shapes |
| [sgl-router/src/protocol/responses/mod.rs :L5-L29](../../../../OSS/sglang/sgl-router/src/protocol/responses/mod.rs#L5-L29) | .rs | Rust declarations: request, response, stream, now_secs, usage_from_chat, Finish, from_chat, status, item_status, event |
| [sgl-router/src/protocol/responses/request.rs :L14-L38](../../../../OSS/sglang/sgl-router/src/protocol/responses/request.rs#L14-L38) | .rs | Rust declarations: EchoContext, ToolRef, ToolMap, flat_name, Converted, to_chat, reject_unsupported, include_encrypted_reasoning, PendingAssistant, is_empty |
| [sgl-router/src/protocol/responses/response.rs :L14-L38](../../../../OSS/sglang/sgl-router/src/protocol/responses/response.rs#L14-L38) | .rs | Rust declarations: chat_to_response, tests, echo, text_reply, truncated_inside_reasoning_has_no_message_item, tool_calls_become_function_call_items, codex_tool_calls_map_back, only_the_last… |
| [sgl-router/src/protocol/responses/stream.rs :L17-L41](../../../../OSS/sglang/sgl-router/src/protocol/responses/stream.rs#L17-L41) | .rs | Rust declarations: Open, Call, Held, ResponsesStream, new, handle_line, ensure_started, next_index, hold, flush_held |
| [sgl-router/src/protocol/sse.rs :L13-L37](../../../../OSS/sglang/sgl-router/src/protocol/sse.rs#L13-L37) | .rs | Rust declarations: SseTransducer, feed, finish, fail, is_terminal, transduce_body, LineBuffer, push, flush, Data |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
