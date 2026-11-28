# Tools Server Entry And Model Lifecycle

The server combines HTTP/protocol handling with queued generation tasks, slots, model/context lifecycle, token streaming, and cancellation. Read routes alongside task state and server tests. A request is complete only when prompt formatting, decode, response framing, and cancellation behavior agree.

**Scope:** 28 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Src Context Decode And Memory](src-context-decode-and-memory.md), [Src Tokenizer Sampler And Grammar](src-tokenizer-sampler-and-grammar.md), [Common Core Arguments Chat And Io](common-core-arguments-chat-and-io.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [tools/server/CMakeLists.txt:L1](../../../../OSS/llama.cpp/tools/server/CMakeLists.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/CMakeLists.txt#L1) — Defines or implements include_directories at L1, set at L5.
- [ ] [tools/server/README-dev.md:L1](../../../../OSS/llama.cpp/tools/server/README-dev.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/README-dev.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [tools/server/README.md:L861](../../../../OSS/llama.cpp/tools/server/README.md#L861) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/README.md#L861) — Defines or implements bytes at L861, print at L1458.
- [ ] [tools/server/main.cpp:L3](../../../../OSS/llama.cpp/tools/server/main.cpp#L3) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/main.cpp#L3) — Defines or implements main at L3.
- [ ] [tools/server/server-chat.cpp:L6](../../../../OSS/llama.cpp/tools/server/server-chat.cpp#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-chat.cpp#L6) — Defines or implements server_chat_convert_responses_tools at L6, server_chat_convert_responses_to_chatcmpl at L32.
- [ ] [tools/server/server-chat.h:L1](../../../../OSS/llama.cpp/tools/server/server-chat.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-chat.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [tools/server/server-common.cpp:L58](../../../../OSS/llama.cpp/tools/server/server-common.cpp#L58) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-common.cpp#L58) — Defines or implements get_server_exec_path at L58, format_error_response at L99.
- [ ] [tools/server/server-common.h:L46](../../../../OSS/llama.cpp/tools/server/server-common.h#L46) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-common.h#L46) — Defines or implements json_value at L46, error_type at L61.
- [ ] [tools/server/server-connect.cpp:L35](../../../../OSS/llama.cpp/tools/server/server-connect.cpp#L35) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-connect.cpp#L35) — Defines or implements gen_share_code at L35, format_share_code at L47.
- [ ] [tools/server/server-connect.h:L10](../../../../OSS/llama.cpp/tools/server/server-connect.h#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-connect.h#L10) — Defines or implements common_subproc at L10, server_connect at L14.
- [ ] [tools/server/server-cors-proxy.h:L16](../../../../OSS/llama.cpp/tools/server/server-cors-proxy.h#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-cors-proxy.h#L16) — Defines or implements proxy_header_to_lower at L16, proxy_request at L23.
- [ ] [tools/server/server-decision.cpp:L10](../../../../OSS/llama.cpp/tools/server/server-decision.cpp#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-decision.cpp#L10) — Defines or implements decision_question_type_name at L10, decision_meta_str at L29.
- [ ] [tools/server/server-decision.h:L15](../../../../OSS/llama.cpp/tools/server/server-decision.h#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-decision.h#L15) — Defines or implements server_decision_question_type at L15, server_decision_option at L21.
- [ ] [tools/server/server-mcp.cpp:L66](../../../../OSS/llama.cpp/tools/server/server-mcp.cpp#L66) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-mcp.cpp#L66) — Defines or implements pollfd at L66, rpc_error_message at L184.
- [ ] [tools/server/server-mcp.h:L19](../../../../OSS/llama.cpp/tools/server/server-mcp.h#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-mcp.h#L19) — Defines or implements server_mcp_server_config at L19, server_mcp_tool_def at L33.
- [ ] [tools/server/server-models-sched.cpp:L1](../../../../OSS/llama.cpp/tools/server/server-models-sched.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-models-sched.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [tools/server/server-models-sched.h:L16](../../../../OSS/llama.cpp/tools/server/server-models-sched.h#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-models-sched.h#L16) — Defines or implements server_models at L16, server_model_memory at L19.
- [ ] [tools/server/server-models.cpp:L43](../../../../OSS/llama.cpp/tools/server/server-models.cpp#L43) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-models.cpp#L43) — Defines or implements request_child_exit at L43, server_monitor at L52.
- [ ] [tools/server/server-models.h:L35](../../../../OSS/llama.cpp/tools/server/server-models.h#L35) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-models.h#L35) — Defines or implements server_model_status at L35, server_model_source at L46.
- [ ] [tools/server/server-realtime.cpp:L37](../../../../OSS/llama.cpp/tools/server/server-realtime.cpp#L37) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-realtime.cpp#L37) — Defines or implements parse_output_modalities at L37, parse_max_output_tokens at L66.
- [ ] [tools/server/server-realtime.h:L17](../../../../OSS/llama.cpp/tools/server/server-realtime.h#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-realtime.h#L17) — Defines or implements server_context_meta at L17, common_params at L18.
- [ ] [tools/server/server-schema.cpp:L13](../../../../OSS/llama.cpp/tools/server/server-schema.cpp#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-schema.cpp#L13) — Defines or implements make_llama_cmpl_schema at L13, add at L19.
- [ ] [tools/server/server-schema.h:L18](../../../../OSS/llama.cpp/tools/server/server-schema.h#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-schema.h#L18) — Defines or implements field_eval_context at L18, field at L27.
- [ ] [tools/server/server-stream.cpp:L11](../../../../OSS/llama.cpp/tools/server/server-stream.cpp#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-stream.cpp#L11) — Defines or implements stream_read_status at L11, now_seconds at L22.
- [ ] [tools/server/server-stream.h:L14](../../../../OSS/llama.cpp/tools/server/server-stream.h#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-stream.h#L14) — Defines or implements stream_session at L14, stream_pipe at L20.
- [ ] [tools/server/server-tools.cpp:L44](../../../../OSS/llama.cpp/tools/server/server-tools.cpp#L44) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-tools.cpp#L44) — Defines or implements legacy_oem_code_page at L44, console_output_to_utf8 at L61.
- [ ] [tools/server/server-tools.h:L12](../../../../OSS/llama.cpp/tools/server/server-tools.h#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-tools.h#L12) — Defines or implements server_tool at L12, type at L21.
- [ ] [tools/server/server.cpp:L32](../../../../OSS/llama.cpp/tools/server/server.cpp#L32) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server.cpp#L32) — Defines or implements signal_handler at L32, server_run_opts at L44.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
