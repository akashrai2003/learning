# UI Chat Components App Mcp

This UI module connects components, state, services, and tests into an inference application. Trace one user action from component event through a service/protocol call, streamed response, and state update; matching tests define visible behavior.

**Scope:** 11 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [ui/apps/chat/src/lib/components/app/mcp/McpActiveServersAvatars.svelte:L8](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/mcp/McpActiveServersAvatars.svelte#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/mcp/McpActiveServersAvatars.svelte#L8) — Defines or implements Props at L8.
- [ ] [ui/apps/chat/src/lib/components/app/mcp/McpCapabilitiesBadges.svelte:L14](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/mcp/McpCapabilitiesBadges.svelte#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/mcp/McpCapabilitiesBadges.svelte#L14) — Defines or implements Props at L14.
- [ ] [ui/apps/chat/src/lib/components/app/mcp/McpConnectionLogs.svelte:L7](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/mcp/McpConnectionLogs.svelte#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/mcp/McpConnectionLogs.svelte#L7) — Defines or implements Props at L7, formatLogDetails at L18.
- [ ] [ui/apps/chat/src/lib/components/app/mcp/McpLogo.svelte:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/mcp/McpLogo.svelte#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/mcp/McpLogo.svelte#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/lib/components/app/mcp/McpResourcePreview.svelte:L17](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/mcp/McpResourcePreview.svelte#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/mcp/McpResourcePreview.svelte#L17) — Defines or implements Props at L17, loadContent at L45.
- [ ] [ui/apps/chat/src/lib/components/app/mcp/McpResourceTemplateForm.svelte:L15](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/mcp/McpResourceTemplateForm.svelte#L15) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/mcp/McpResourceTemplateForm.svelte#L15) — Defines or implements Props at L15, handleArgInput at L72.
- [ ] [ui/apps/chat/src/lib/components/app/mcp/McpServerCardSkeleton.svelte:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/mcp/McpServerCardSkeleton.svelte#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/mcp/McpServerCardSkeleton.svelte#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/lib/components/app/mcp/McpServerForm.svelte:L11](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/mcp/McpServerForm.svelte#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/mcp/McpServerForm.svelte#L11) — Defines or implements Props at L11, updateHeaderPairs at L108.
- [ ] [ui/apps/chat/src/lib/components/app/mcp/McpServerIdentity.svelte:L9](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/mcp/McpServerIdentity.svelte#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/mcp/McpServerIdentity.svelte#L9) — Defines or implements Props at L9.
- [ ] [ui/apps/chat/src/lib/components/app/mcp/McpServerInfo.svelte:L5](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/mcp/McpServerInfo.svelte#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/mcp/McpServerInfo.svelte#L5) — Defines or implements Props at L5.
- [ ] [ui/apps/chat/src/lib/components/app/mcp/index.ts:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/mcp/index.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/mcp/index.ts#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
