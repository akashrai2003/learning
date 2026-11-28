# UI Chat Components App Misc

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

- [ ] [ui/apps/chat/src/lib/components/app/misc/CodeBlockActions.svelte:L6](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/misc/CodeBlockActions.svelte#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/misc/CodeBlockActions.svelte#L6) — Defines or implements Props at L6.
- [ ] [ui/apps/chat/src/lib/components/app/misc/CollapsibleSection.svelte:L8](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/misc/CollapsibleSection.svelte#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/misc/CollapsibleSection.svelte#L8) — Defines or implements Props at L8, toggle at L45.
- [ ] [ui/apps/chat/src/lib/components/app/misc/ConversationSelection.svelte:L10](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/misc/ConversationSelection.svelte#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/misc/ConversationSelection.svelte#L10) — Defines or implements Props at L10, getInitialSelectedIds at L31.
- [ ] [ui/apps/chat/src/lib/components/app/misc/GroupedList.svelte:L3](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/misc/GroupedList.svelte#L3) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/misc/GroupedList.svelte#L3) — Defines or implements GroupedListGroup at L3, GroupedListUnit at L15.
- [ ] [ui/apps/chat/src/lib/components/app/misc/KeyboardShortcutInfo.svelte:L5](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/misc/KeyboardShortcutInfo.svelte#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/misc/KeyboardShortcutInfo.svelte#L5) — Defines or implements Props at L5.
- [ ] [ui/apps/chat/src/lib/components/app/misc/MenuIcon.svelte:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/misc/MenuIcon.svelte#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/misc/MenuIcon.svelte#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/lib/components/app/misc/ScrollCarousel.svelte:L9](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/misc/ScrollCarousel.svelte#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/misc/ScrollCarousel.svelte#L9) — Defines or implements Props at L9, scrollLeft at L43.
- [ ] [ui/apps/chat/src/lib/components/app/misc/TruncatedText.svelte:L4](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/misc/TruncatedText.svelte#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/misc/TruncatedText.svelte#L4) — Defines or implements Props at L4, checkTruncation at L15.
- [ ] [ui/apps/chat/src/lib/components/app/misc/index.ts:L70](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/misc/index.ts#L70) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/misc/index.ts#L70) — Defines or implements GroupedListGroup at L70.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
