# Tools Server Task And Slot Runtime

The server combines HTTP/protocol handling with queued generation tasks, slots, model/context lifecycle, token streaming, and cancellation. Read routes alongside task state and server tests. A request is complete only when prompt formatting, decode, response framing, and cancellation behavior agree.

**Scope:** 8 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [tools/server/server-context.cpp:L49](../../../../OSS/llama.cpp/tools/server/server-context.cpp#L49) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-context.cpp#L49) — Defines or implements server_output_limits at L49, slot_state at L141.
- [ ] [tools/server/server-context.h:L14](../../../../OSS/llama.cpp/tools/server/server-context.h#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-context.h#L14) — Defines or implements server_context_impl at L14, mtmd_helper_video_decoder at L15.
- [ ] [tools/server/server-queue.cpp:L24](../../../../OSS/llama.cpp/tools/server/server-queue.cpp#L24) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-queue.cpp#L24) — Defines or implements task_resets_idle_timer at L24.
- [ ] [tools/server/server-queue.h:L15](../../../../OSS/llama.cpp/tools/server/server-queue.h#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-queue.h#L15) — Defines or implements server_queue at L15, worker_t at L35.
- [ ] [tools/server/server-slot-sched.cpp:L314](../../../../OSS/llama.cpp/tools/server/server-slot-sched.cpp#L314) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-slot-sched.cpp#L314) — Defines or implements get_free_slot_infos at L314.
- [ ] [tools/server/server-slot-sched.h:L13](../../../../OSS/llama.cpp/tools/server/server-slot-sched.h#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-slot-sched.h#L13) — Defines or implements server_prompt_reuse at L13, server_prompt at L21.
- [ ] [tools/server/server-task.cpp:L152](../../../../OSS/llama.cpp/tools/server/server-task.cpp#L152) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-task.cpp#L152) — Defines or implements chat_session at L152, chat_msg at L153.
- [ ] [tools/server/server-task.h:L16](../../../../OSS/llama.cpp/tools/server/server-task.h#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/server-task.h#L16) — Defines or implements server_task_type at L16, task_response_type at L38.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
