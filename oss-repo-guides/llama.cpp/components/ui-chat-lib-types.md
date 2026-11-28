# UI Chat Lib Types

This UI module connects components, state, services, and tests into an inference application. Trace one user action from component event through a service/protocol call, streamed response, and state update; matching tests define visible behavior.

**Scope:** 18 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [ui/apps/chat/src/lib/types/agentic.d.ts:L24](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/agentic.d.ts#L24) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/agentic.d.ts#L24) — Defines or implements AgenticConfig at L24, AgenticToolCallPayload at L32.
- [ ] [ui/apps/chat/src/lib/types/api.d.ts:L12](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/api.d.ts#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/api.d.ts#L12) — Defines or implements AudioInputFormat at L12, ApiChatCompletionToolFunction at L14.
- [ ] [ui/apps/chat/src/lib/types/chat.d.ts:L17](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/chat.d.ts#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/chat.d.ts#L17) — Defines or implements AttachmentMenuItem at L17, ChatUploadedFile at L36.
- [ ] [ui/apps/chat/src/lib/types/common.d.ts:L15](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/common.d.ts#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/common.d.ts#L15) — Defines or implements KeyValuePair at L15, BinaryDetectionOptions at L23.
- [ ] [ui/apps/chat/src/lib/types/database.d.ts:L10](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/database.d.ts#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/database.d.ts#L10) — Defines or implements McpServerOverride at L10, DatabaseConversation at L15.
- [ ] [ui/apps/chat/src/lib/types/glob.d.ts:L7](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/glob.d.ts#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/glob.d.ts#L7) — Defines or implements GlobEntry at L7, GlobSearchArgs at L15.
- [ ] [ui/apps/chat/src/lib/types/groups.d.ts:L2](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/groups.d.ts#L2) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/groups.d.ts#L2) — Defines or implements Group at L2.
- [ ] [ui/apps/chat/src/lib/types/huggingface.d.ts:L12](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/huggingface.d.ts#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/huggingface.d.ts#L12) — Defines or implements HfModelSearchParams at L12, HfModelInfo at L47.
- [ ] [ui/apps/chat/src/lib/types/index.ts:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/index.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/index.ts#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/lib/types/mcp.d.ts:L19](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/mcp.d.ts#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/mcp.d.ts#L19) — Defines or implements ClientCapabilities at L19, ServerCapabilities at L20.
- [ ] [ui/apps/chat/src/lib/types/models-discover.d.ts:L9](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/models-discover.d.ts#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/models-discover.d.ts#L9) — Defines or implements ModelQuantOption at L9, ModelDownloadEntryState at L16.
- [ ] [ui/apps/chat/src/lib/types/models.d.ts:L10](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/models.d.ts#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/models.d.ts#L10) — Defines or implements ModelCapabilities at L10, ModelOption at L15.
- [ ] [ui/apps/chat/src/lib/types/navigation.d.ts:L7](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/navigation.d.ts#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/navigation.d.ts#L7) — Defines or implements DesktopIconStripItem at L7, MenuAction at L23.
- [ ] [ui/apps/chat/src/lib/types/reasoning.ts:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/reasoning.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/reasoning.ts#L1) — Defines or implements ReasoningEffortLevel at L1.
- [ ] [ui/apps/chat/src/lib/types/search.d.ts:L4](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/search.d.ts#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/search.d.ts#L4) — Defines or implements SearchResult at L4.
- [ ] [ui/apps/chat/src/lib/types/settings.d.ts:L16](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/settings.d.ts#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/settings.d.ts#L16) — Defines or implements SettingsConfigValue at L16, SettingsSectionTitle at L19.
- [ ] [ui/apps/chat/src/lib/types/splash.ts:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/splash.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/splash.ts#L1) — Defines or implements SplashDimensions at L1.
- [ ] [ui/apps/chat/src/lib/types/tools.d.ts:L8](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/types/tools.d.ts#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/types/tools.d.ts#L8) — Defines or implements ToolUiEntry at L8, ToolEntry at L14.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
