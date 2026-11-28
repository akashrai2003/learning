# UI Chat Components App Models Modelsselector

This UI module connects components, state, services, and tests into an inference application. Trace one user action from component event through a service/protocol call, streamed response, and state update; matching tests define visible behavior.

**Scope:** 10 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelector.svelte:L33](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelector.svelte#L33) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelector.svelte#L33) — Defines or implements Props at L33, moveHighlight at L147.
- [ ] [ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorDownloadItem.svelte:L12](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorDownloadItem.svelte#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorDownloadItem.svelte#L12) — Defines or implements Props at L12.
- [ ] [ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorDropdown.svelte:L24](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorDropdown.svelte#L24) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorDropdown.svelte#L24) — Defines or implements Props at L24, draftSidecarLabel at L76.
- [ ] [ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorList.svelte:L19](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorList.svelte#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorList.svelte#L19) — Defines or implements GroupedModelOptions at L19, ModelFamilyGroup at L21.
- [ ] [ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorOption.svelte:L17](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorOption.svelte#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorOption.svelte#L17) — Defines or implements Props at L17.
- [ ] [ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorReasoning.svelte:L19](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorReasoning.svelte#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorReasoning.svelte#L19) — Defines or implements Props at L19.
- [ ] [ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorReasoningBadge.svelte:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorReasoningBadge.svelte#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorReasoningBadge.svelte#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorSheet.svelte:L48](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorSheet.svelte#L48) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorSheet.svelte#L48) — Defines or implements GroupedModelOptions at L48, ModelItem at L50.
- [ ] [ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorTriggerIcon.svelte:L6](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorTriggerIcon.svelte#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/models/ModelsSelector/ModelsSelectorTriggerIcon.svelte#L6) — Defines or implements Props at L6.
- [ ] [ui/apps/chat/src/lib/components/app/models/ModelsSelector/index.ts:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/models/ModelsSelector/index.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/models/ModelsSelector/index.ts#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
