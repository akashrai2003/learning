# UI Chat Tests Unit 02

This UI module connects components, state, services, and tests into an inference application. Trace one user action from component event through a service/protocol call, streamed response, and state update; matching tests define visible behavior.

**Scope:** 17 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [ui/apps/chat/tests/unit/settings-tool-call-in-progress.test.ts:L15](../../../../OSS/llama.cpp/ui/apps/chat/tests/unit/settings-tool-call-in-progress.test.ts#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/tests/unit/settings-tool-call-in-progress.test.ts#L15) — Defines or implements displayField at L15.
- [ ] [ui/apps/chat/tests/unit/sse.test.ts:L4](../../../../OSS/llama.cpp/ui/apps/chat/tests/unit/sse.test.ts#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/tests/unit/sse.test.ts#L4) — Defines or implements makeSseResponse at L4, await at L18.
- [ ] [ui/apps/chat/tests/unit/storybook-sections.test.ts:L12](../../../../OSS/llama.cpp/ui/apps/chat/tests/unit/storybook-sections.test.ts#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/tests/unit/storybook-sections.test.ts#L12) — Defines or implements Order at L12, sections at L15.
- [ ] [ui/apps/chat/tests/unit/stream-discovery.test.ts:L5](../../../../OSS/llama.cpp/ui/apps/chat/tests/unit/stream-discovery.test.ts#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/tests/unit/stream-discovery.test.ts#L5) — Defines or implements makeSession at L5.
- [ ] [ui/apps/chat/tests/unit/stream-finish.test.ts:L5](../../../../OSS/llama.cpp/ui/apps/chat/tests/unit/stream-finish.test.ts#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/tests/unit/stream-finish.test.ts#L5) — Defines or implements answer at L5.
- [ ] [ui/apps/chat/tests/unit/stream-resume.test.ts:L10](../../../../OSS/llama.cpp/ui/apps/chat/tests/unit/stream-resume.test.ts#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/tests/unit/stream-resume.test.ts#L10) — Defines or implements length at L10.
- [ ] [ui/apps/chat/tests/unit/token-roles.test.ts:L28](../../../../OSS/llama.cpp/ui/apps/chat/tests/unit/token-roles.test.ts#L28) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/tests/unit/token-roles.test.ts#L28) — Defines or implements sources at L28, matches at L38.
- [ ] [ui/apps/chat/tests/unit/tool-call-meta.test.ts:L1](../../../../OSS/llama.cpp/ui/apps/chat/tests/unit/tool-call-meta.test.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/tests/unit/tool-call-meta.test.ts#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [ui/apps/chat/tests/unit/tool-call-phrasing.test.ts:L16](../../../../OSS/llama.cpp/ui/apps/chat/tests/unit/tool-call-phrasing.test.ts#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/tests/unit/tool-call-phrasing.test.ts#L16) — Defines or implements call at L16, line at L32.
- [ ] [ui/apps/chat/tests/unit/tool-call-shown-arg.test.ts:L5](../../../../OSS/llama.cpp/ui/apps/chat/tests/unit/tool-call-shown-arg.test.ts#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/tests/unit/tool-call-shown-arg.test.ts#L5) — Defines or implements config at L5.
- [ ] [ui/apps/chat/tests/unit/tool-calls.test.ts:L30](../../../../OSS/llama.cpp/ui/apps/chat/tests/unit/tool-calls.test.ts#L30) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/tests/unit/tool-calls.test.ts#L30) — Defines or implements makeSection at L30.
- [ ] [ui/apps/chat/tests/unit/tool-result-media.test.ts:L17](../../../../OSS/llama.cpp/ui/apps/chat/tests/unit/tool-result-media.test.ts#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/tests/unit/tool-result-media.test.ts#L17) — Defines or implements toolResult at L17.
- [ ] [ui/apps/chat/tests/unit/uri-template.test.ts:L1](../../../../OSS/llama.cpp/ui/apps/chat/tests/unit/uri-template.test.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/tests/unit/uri-template.test.ts#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [ui/apps/chat/tests/unit/voice-message-send.test.ts:L23](../../../../OSS/llama.cpp/ui/apps/chat/tests/unit/voice-message-send.test.ts#L23) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/tests/unit/voice-message-send.test.ts#L23) — Defines or implements userMessage at L23.
- [ ] [ui/apps/chat/tests/unit/voice-microphone.test.ts:L42](../../../../OSS/llama.cpp/ui/apps/chat/tests/unit/voice-microphone.test.ts#L42) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/tests/unit/voice-microphone.test.ts#L42) — Defines or implements output at L42.
- [ ] [ui/apps/chat/tests/unit/voice-mode.test.ts:L18](../../../../OSS/llama.cpp/ui/apps/chat/tests/unit/voice-mode.test.ts#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/tests/unit/voice-mode.test.ts#L18) — Defines or implements VoiceModeInput at L18, dictationModelFor at L205.
- [ ] [ui/apps/chat/tests/unit/working-directory.test.ts:L1](../../../../OSS/llama.cpp/ui/apps/chat/tests/unit/working-directory.test.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/tests/unit/working-directory.test.ts#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
