# UI Library Harness Src

This UI module connects components, state, services, and tests into an inference application. Trace one user action from component event through a service/protocol call, streamed response, and state update; matching tests define visible behavior.

**Scope:** 9 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Tools Server Protocol And Routes](tools-server-protocol-and-routes.md), [Tools Server Task And Slot Runtime](tools-server-task-and-slot-runtime.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [ui/lib/harness/src/abort.ts:L9](../../../../OSS/llama.cpp/ui/lib/harness/src/abort.ts#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/harness/src/abort.ts#L9) — Defines or implements isAbortError at L9.
- [ ] [ui/lib/harness/src/harness.ts:L24](../../../../OSS/llama.cpp/ui/lib/harness/src/harness.ts#L24) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/harness/src/harness.ts#L24) — Defines or implements emptyTotals at L24, addTimings at L28.
- [ ] [ui/lib/harness/src/index.ts:L1](../../../../OSS/llama.cpp/ui/lib/harness/src/index.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/harness/src/index.ts#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/lib/harness/src/openai-client.ts:L7](../../../../OSS/llama.cpp/ui/lib/harness/src/openai-client.ts#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/harness/src/openai-client.ts#L7) — Defines or implements OpenAIClientOptions at L7, ToolCallDelta at L19.
- [ ] [ui/lib/harness/src/trace/args.ts:L8](../../../../OSS/llama.cpp/ui/lib/harness/src/trace/args.ts#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/harness/src/trace/args.ts#L8) — Defines or implements asObject at L8, parsePartialJsonArgs at L20.
- [ ] [ui/lib/harness/src/trace/index.ts:L21](../../../../OSS/llama.cpp/ui/lib/harness/src/trace/index.ts#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/harness/src/trace/index.ts#L21) — Defines or implements TracePhraser at L21, TracePhraserOptions at L22.
- [ ] [ui/lib/harness/src/trace/phrasing.ts:L11](../../../../OSS/llama.cpp/ui/lib/harness/src/trace/phrasing.ts#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/harness/src/trace/phrasing.ts#L11) — Defines or implements ResolvedToolCall at L11, ToolArgField at L12.
- [ ] [ui/lib/harness/src/trace/types.ts:L15](../../../../OSS/llama.cpp/ui/lib/harness/src/trace/types.ts#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/harness/src/trace/types.ts#L15) — Defines or implements TraceStepType at L15, TraceStep at L18.
- [ ] [ui/lib/harness/src/types.ts:L3](../../../../OSS/llama.cpp/ui/lib/harness/src/types.ts#L3) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/harness/src/types.ts#L3) — Defines or implements TextPart at L3, ImagePart at L8.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
