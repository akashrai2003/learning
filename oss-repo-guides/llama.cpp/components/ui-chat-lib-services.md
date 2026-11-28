# UI Chat Lib Services

This UI module connects components, state, services, and tests into an inference application. Trace one user action from component event through a service/protocol call, streamed response, and state update; matching tests define visible behavior.

**Scope:** 21 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [ui/apps/chat/src/lib/services/chat.service.ts:L58](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/chat.service.ts#L58) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/chat.service.ts#L58) — Defines or implements ApiMessageConversionOptions at L58, ResumableStreamState at L65.
- [ ] [ui/apps/chat/src/lib/services/conversation-search.service.ts:L12](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/conversation-search.service.ts#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/conversation-search.service.ts#L12) — Defines or implements ConversationSearchSnippet at L12, ConversationContentMatch at L17.
- [ ] [ui/apps/chat/src/lib/services/conversation-transfer.service.ts:L25](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/conversation-transfer.service.ts#L25) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/conversation-transfer.service.ts#L25) — Defines or implements ConversationTransferService at L25.
- [ ] [ui/apps/chat/src/lib/services/database.service.ts:L23](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/database.service.ts#L23) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/database.service.ts#L23) — Defines or implements LlamaUiDatabase at L23, constructor at L28.
- [ ] [ui/apps/chat/src/lib/services/huggingface.service.ts:L93](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/huggingface.service.ts#L93) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/huggingface.service.ts#L93) — Defines or implements HfHttpStatusError at L93, constructor at L96.
- [ ] [ui/apps/chat/src/lib/services/index.ts:L311](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/index.ts#L311) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/index.ts#L311) — Defines or implements ConversationContentMatch at L311.
- [ ] [ui/apps/chat/src/lib/services/mcp.service.ts:L66](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/mcp.service.ts#L66) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/mcp.service.ts#L66) — Defines or implements RequestBodySummary at L66, ToolResultContentItem at L72.
- [ ] [ui/apps/chat/src/lib/services/migration.service.ts:L34](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/migration.service.ts#L34) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/migration.service.ts#L34) — Defines or implements Migration at L34, MigrationState at L43.
- [ ] [ui/apps/chat/src/lib/services/models.service.ts:L26](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/models.service.ts#L26) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/models.service.ts#L26) — Defines or implements ModelsService at L26.
- [ ] [ui/apps/chat/src/lib/services/parameter-sync.service.spec.ts:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/parameter-sync.service.spec.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/parameter-sync.service.spec.ts#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/lib/services/parameter-sync.service.ts:L31](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/parameter-sync.service.ts#L31) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/parameter-sync.service.ts#L31) — Defines or implements ParameterSyncService at L31.
- [ ] [ui/apps/chat/src/lib/services/props.service.ts:L11](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/props.service.ts#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/props.service.ts#L11) — Defines or implements PropsService at L11.
- [ ] [ui/apps/chat/src/lib/services/read-media.service.ts:L24](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/read-media.service.ts#L24) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/read-media.service.ts#L24) — Defines or implements ReadMediaCapabilities at L24, fileExtension at L30.
- [ ] [ui/apps/chat/src/lib/services/router.service.ts:L9](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/router.service.ts#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/router.service.ts#L9) — Defines or implements RouterService at L9.
- [ ] [ui/apps/chat/src/lib/services/sandbox-harness.ts:L27](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/sandbox-harness.ts#L27) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/sandbox-harness.ts#L27) — Defines or implements buildSandboxHarness at L27.
- [ ] [ui/apps/chat/src/lib/services/sandbox-worker.js:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/sandbox-worker.js#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/sandbox-worker.js#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/lib/services/sandbox.service.ts:L30](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/sandbox.service.ts#L30) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/sandbox.service.ts#L30) — Defines or implements getHarness at L30, SandboxReply at L47.
- [ ] [ui/apps/chat/src/lib/services/search-chats.service.ts:L14](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/search-chats.service.ts#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/search-chats.service.ts#L14) — Defines or implements SearchChatsTimeRange at L14, loadConversations at L17.
- [ ] [ui/apps/chat/src/lib/services/settings.service.ts:L15](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/settings.service.ts#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/settings.service.ts#L15) — Defines or implements SettingsService at L15.
- [ ] [ui/apps/chat/src/lib/services/tools.service.ts:L16](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/tools.service.ts#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/tools.service.ts#L16) — Defines or implements ToolsService at L16, ToolStreamEvent at L181.
- [ ] [ui/apps/chat/src/lib/services/voice.service.ts:L4](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/services/voice.service.ts#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/services/voice.service.ts#L4) — Defines or implements VoiceCaptureOptions at L4, VoiceServerContext at L5.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
