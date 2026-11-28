# UI Chat Components App Content Markdowneditor

This UI module connects components, state, services, and tests into an inference application. Trace one user action from component event through a service/protocol call, streamed response, and state update; matching tests define visible behavior.

**Scope:** 6 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [ui/apps/chat/src/lib/components/app/content/MarkdownEditor/MarkdownEditor.svelte:L8](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/content/MarkdownEditor/MarkdownEditor.svelte#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/content/MarkdownEditor/MarkdownEditor.svelte#L8) — Defines or implements ContentEditableView at L8, MarkdownLivePreviewOptions at L18.
- [ ] [ui/apps/chat/src/lib/components/app/content/MarkdownEditor/markdown-block-widget.ts:L22](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/content/MarkdownEditor/markdown-block-widget.ts#L22) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/content/MarkdownEditor/markdown-block-widget.ts#L22) — Defines or implements MarkdownBlockWidgetOptions at L22, Rendered at L32.
- [ ] [ui/apps/chat/src/lib/components/app/content/MarkdownEditor/markdown-blocks.ts:L7](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/content/MarkdownEditor/markdown-blocks.ts#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/content/MarkdownEditor/markdown-blocks.ts#L7) — Defines or implements MarkdownBlock at L7, blockMargins at L46.
- [ ] [ui/apps/chat/src/lib/components/app/content/MarkdownEditor/markdown-live-preview.ts:L9](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/content/MarkdownEditor/markdown-live-preview.ts#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/content/MarkdownEditor/markdown-live-preview.ts#L9) — Defines or implements MarkdownBlockWidgetOptions at L9, EditorState at L14.
- [ ] [ui/apps/chat/src/lib/components/app/content/MarkdownEditor/markdown-structure.ts:L8](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/content/MarkdownEditor/markdown-structure.ts#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/content/MarkdownEditor/markdown-structure.ts#L8) — Defines or implements hasMarkdownStructure at L8.
- [ ] [ui/apps/chat/src/lib/components/app/content/MarkdownEditor/markdown-syntax.ts:L10](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/content/MarkdownEditor/markdown-syntax.ts#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/content/MarkdownEditor/markdown-syntax.ts#L10) — Defines or implements codeRanges at L10.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
