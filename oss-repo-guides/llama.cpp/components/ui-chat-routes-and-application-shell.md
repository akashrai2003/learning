# UI Chat Routes And Application Shell

This UI module connects components, state, services, and tests into an inference application. Trace one user action from component event through a service/protocol call, streamed response, and state update; matching tests define visible behavior.

**Scope:** 12 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [ui/apps/chat/src/routes/(chat)/+layout.svelte:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/routes/%28chat%29/%2Blayout.svelte#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/routes/%28chat%29/%2Blayout.svelte#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/routes/(chat)/+page.svelte:L18](../../../../OSS/llama.cpp/ui/apps/chat/src/routes/%28chat%29/%2Bpage.svelte#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/routes/%28chat%29/%2Bpage.svelte#L18) — Defines or implements clearUrlParams at L18, handleUrlParams at L28.
- [ ] [ui/apps/chat/src/routes/(chat)/+page.ts:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/routes/%28chat%29/%2Bpage.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/routes/%28chat%29/%2Bpage.ts#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/routes/(chat)/chat/[id]/+page.svelte:L27](../../../../OSS/llama.cpp/ui/apps/chat/src/routes/%28chat%29/chat/%5Bid%5D/%2Bpage.svelte#L27) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/routes/%28chat%29/chat/%5Bid%5D/%2Bpage.svelte#L27) — Defines or implements clearUrlParams at L27, handleUrlParams at L35.
- [ ] [ui/apps/chat/src/routes/(chat)/chat/[id]/+page.ts:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/routes/%28chat%29/chat/%5Bid%5D/%2Bpage.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/routes/%28chat%29/chat/%5Bid%5D/%2Bpage.ts#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/routes/+error.svelte:L19](../../../../OSS/llama.cpp/ui/apps/chat/src/routes/%2Berror.svelte#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/routes/%2Berror.svelte#L19) — Defines or implements handleRetry at L19.
- [ ] [ui/apps/chat/src/routes/+layout.svelte:L75](../../../../OSS/llama.cpp/ui/apps/chat/src/routes/%2Blayout.svelte#L75) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/routes/%2Blayout.svelte#L75) — Defines or implements updateFavicon at L75, navigateToTab at L91.
- [ ] [ui/apps/chat/src/routes/models/+page.svelte:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/routes/models/%2Bpage.svelte#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/routes/models/%2Bpage.svelte#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/routes/models/+page.ts:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/routes/models/%2Bpage.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/routes/models/%2Bpage.ts#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/routes/search/+page.svelte:L31](../../../../OSS/llama.cpp/ui/apps/chat/src/routes/search/%2Bpage.svelte#L31) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/routes/search/%2Bpage.svelte#L31) — Defines or implements selectConversation at L31, handleStopGeneration at L35.
- [ ] [ui/apps/chat/src/routes/settings/+page.svelte:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/routes/settings/%2Bpage.svelte#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/routes/settings/%2Bpage.svelte#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/routes/settings/+page.ts:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/routes/settings/%2Bpage.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/routes/settings/%2Bpage.ts#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
