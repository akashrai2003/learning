# UI Chat Components App Settings Settingschat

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

- [ ] [ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChat.svelte:L30](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChat.svelte#L30) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChat.svelte#L30) — Defines or implements Props at L30, scrollToTop at L47.
- [ ] [ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatFields.svelte:L25](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatFields.svelte#L25) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatFields.svelte#L25) — Defines or implements Props at L25.
- [ ] [ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatFieldsInset.svelte:L26](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatFieldsInset.svelte#L26) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatFieldsInset.svelte#L26) — Defines or implements Props at L26, Block at L41.
- [ ] [ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatImportDropZone.svelte:L13](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatImportDropZone.svelte#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatImportDropZone.svelte#L13) — Defines or implements importFiles at L13, handleDragEnter at L22.
- [ ] [ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatImportExportSection.svelte:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatImportExportSection.svelte#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatImportExportSection.svelte#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatImportExportTab.svelte:L21](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatImportExportTab.svelte#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatImportExportTab.svelte#L21) — Defines or implements Props at L21, handleExport at L76.
- [ ] [ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatParameterSourceIndicator.svelte:L5](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatParameterSourceIndicator.svelte#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatParameterSourceIndicator.svelte#L5) — Defines or implements Props at L5.
- [ ] [ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatToolsTab.svelte:L22](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatToolsTab.svelte#L22) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatToolsTab.svelte#L22) — Defines or implements toggleExpanded at L22.
- [ ] [ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatVoiceTab.svelte:L13](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatVoiceTab.svelte#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/components/app/settings/SettingsChat/SettingsChatVoiceTab.svelte#L13) — Defines or implements Microphone at L13, Props at L32.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
