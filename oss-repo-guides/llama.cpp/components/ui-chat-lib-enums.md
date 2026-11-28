# UI Chat Lib Enums

This UI module connects components, state, services, and tests into an inference application. Trace one user action from component event through a service/protocol call, streamed response, and state update; matching tests define visible behavior.

**Scope:** 19 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [ui/apps/chat/src/lib/enums/agentic.enums.ts:L4](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/agentic.enums.ts#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/agentic.enums.ts#L4) — Defines or implements ToolCallType at L4, AgenticSectionType at L11.
- [ ] [ui/apps/chat/src/lib/enums/attachment.enums.ts:L4](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/attachment.enums.ts#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/attachment.enums.ts#L4) — Defines or implements AttachmentType at L4, AttachmentMenuItemId at L19.
- [ ] [ui/apps/chat/src/lib/enums/boolean-string.enums.ts:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/boolean-string.enums.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/boolean-string.enums.ts#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/lib/enums/chat.enums.ts:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/chat.enums.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/chat.enums.ts#L1) — Defines or implements ChatMessageStatsView at L1, ChatMessageStatisticsMode at L8.
- [ ] [ui/apps/chat/src/lib/enums/conversation-import.enums.ts:L6](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/conversation-import.enums.ts#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/conversation-import.enums.ts#L6) — Defines or implements SessionRecordType at L6, DataExportScope at L12.
- [ ] [ui/apps/chat/src/lib/enums/files.enums.ts:L7](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/files.enums.ts#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/files.enums.ts#L7) — Defines or implements FileTypeCategory at L7, SpecialFileType at L18.
- [ ] [ui/apps/chat/src/lib/enums/huggingface.enums.ts:L10](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/huggingface.enums.ts#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/huggingface.enums.ts#L10) — Defines or implements HfModelSort at L10, SidecarForm at L25.
- [ ] [ui/apps/chat/src/lib/enums/index.ts:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/index.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/index.ts#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/lib/enums/keyboard.enums.ts:L4](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/keyboard.enums.ts#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/keyboard.enums.ts#L4) — Defines or implements KeyboardKey at L4.
- [ ] [ui/apps/chat/src/lib/enums/llama-server.enums.ts:L4](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/llama-server.enums.ts#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/llama-server.enums.ts#L4) — Defines or implements ServerRole at L4, ServerModelStatus at L15.
- [ ] [ui/apps/chat/src/lib/enums/mcp.enums.ts:L4](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/mcp.enums.ts#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/mcp.enums.ts#L4) — Defines or implements MCPConnectionPhase at L4, MCPLogLevel at L19.
- [ ] [ui/apps/chat/src/lib/enums/model.enums.ts:L7](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/model.enums.ts#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/model.enums.ts#L7) — Defines or implements ModelAuxSidecar at L7, ModelSelectableFileKind at L18.
- [ ] [ui/apps/chat/src/lib/enums/reasoning-effort.enums.ts:L5](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/reasoning-effort.enums.ts#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/reasoning-effort.enums.ts#L5) — Defines or implements ReasoningEffort at L5.
- [ ] [ui/apps/chat/src/lib/enums/settings.enums.ts:L4](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/settings.enums.ts#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/settings.enums.ts#L4) — Defines or implements ParameterSource at L4, SyncableParameterType at L12.
- [ ] [ui/apps/chat/src/lib/enums/sheet.enums.ts:L2](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/sheet.enums.ts#L2) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/sheet.enums.ts#L2) — Defines or implements AddSheetPage at L2, ModelsSheetPage at L9.
- [ ] [ui/apps/chat/src/lib/enums/splash.enums.ts:L4](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/splash.enums.ts#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/splash.enums.ts#L4) — Defines or implements SplashOrientation at L4.
- [ ] [ui/apps/chat/src/lib/enums/tools.enums.ts:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/tools.enums.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/tools.enums.ts#L1) — Defines or implements ToolSource at L1, ToolPermissionDecision at L8.
- [ ] [ui/apps/chat/src/lib/enums/ui.enums.ts:L6](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/ui.enums.ts#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/ui.enums.ts#L6) — Defines or implements ScrollCarouselVariant at L6, SidebarAction at L14.
- [ ] [ui/apps/chat/src/lib/enums/voice.enums.ts:L2](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/enums/voice.enums.ts#L2) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/enums/voice.enums.ts#L2) — Defines or implements ChatFormVoiceState at L2, VoiceInputMode at L10.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
