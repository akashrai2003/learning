# UI Library Huggingface Src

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

- [ ] [ui/lib/huggingface/src/client.ts:L37](../../../../OSS/llama.cpp/ui/lib/huggingface/src/client.ts#L37) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/client.ts#L37) — Defines or implements createRandomString at L37, createCodeChallenge at L42.
- [ ] [ui/lib/huggingface/src/constants.ts:L1](../../../../OSS/llama.cpp/ui/lib/huggingface/src/constants.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/constants.ts#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/lib/huggingface/src/enums.ts:L2](../../../../OSS/llama.cpp/ui/lib/huggingface/src/enums.ts#L2) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/enums.ts#L2) — Defines or implements HfOAuthFlowMode at L2, HfOAuthGrantType at L9.
- [ ] [ui/lib/huggingface/src/errors.ts:L7](../../../../OSS/llama.cpp/ui/lib/huggingface/src/errors.ts#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/errors.ts#L7) — Defines or implements HfNotWritableError at L7, constructor at L10.
- [ ] [ui/lib/huggingface/src/hub.ts:L45](../../../../OSS/llama.cpp/ui/lib/huggingface/src/hub.ts#L45) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/hub.ts#L45) — Defines or implements headers at L45, timeoutFor at L56.
- [ ] [ui/lib/huggingface/src/index.ts:L1](../../../../OSS/llama.cpp/ui/lib/huggingface/src/index.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/index.ts#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/lib/huggingface/src/messages.ts:L18](../../../../OSS/llama.cpp/ui/lib/huggingface/src/messages.ts#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/messages.ts#L18) — Defines or implements HfAction at L18.
- [ ] [ui/lib/huggingface/src/sign-in.ts:L48](../../../../OSS/llama.cpp/ui/lib/huggingface/src/sign-in.ts#L48) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/sign-in.ts#L48) — Defines or implements HfOAuthSignIn at L48, constructor at L52.
- [ ] [ui/lib/huggingface/src/storage.ts:L6](../../../../OSS/llama.cpp/ui/lib/huggingface/src/storage.ts#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/storage.ts#L6) — Defines or implements readStorage at L6, writeStorage at L15.
- [ ] [ui/lib/huggingface/src/svelte/HfAccountPanel.svelte:L17](../../../../OSS/llama.cpp/ui/lib/huggingface/src/svelte/HfAccountPanel.svelte#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/svelte/HfAccountPanel.svelte#L17) — Defines or implements Props at L17, handleSignInWithHf at L32.
- [ ] [ui/lib/huggingface/src/svelte/HfChoiceTile.svelte:L5](../../../../OSS/llama.cpp/ui/lib/huggingface/src/svelte/HfChoiceTile.svelte#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/svelte/HfChoiceTile.svelte#L5) — Defines or implements Props at L5.
- [ ] [ui/lib/huggingface/src/svelte/HfLogo.svelte:L4](../../../../OSS/llama.cpp/ui/lib/huggingface/src/svelte/HfLogo.svelte#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/svelte/HfLogo.svelte#L4) — Defines or implements Props at L4.
- [ ] [ui/lib/huggingface/src/svelte/HfShareDialog.svelte:L36](../../../../OSS/llama.cpp/ui/lib/huggingface/src/svelte/HfShareDialog.svelte#L36) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/svelte/HfShareDialog.svelte#L36) — Defines or implements Props at L36, handlePickNew at L141.
- [ ] [ui/lib/huggingface/src/svelte/HfTracePreview.svelte:L6](../../../../OSS/llama.cpp/ui/lib/huggingface/src/svelte/HfTracePreview.svelte#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/svelte/HfTracePreview.svelte#L6) — Defines or implements Props at L6.
- [ ] [ui/lib/huggingface/src/svelte/account.svelte.ts:L35](../../../../OSS/llama.cpp/ui/lib/huggingface/src/svelte/account.svelte.ts#L35) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/svelte/account.svelte.ts#L35) — Defines or implements readSharedDatasets at L35, HfAccount at L48.
- [ ] [ui/lib/huggingface/src/svelte/assets/hf-logo.svg:L1](../../../../OSS/llama.cpp/ui/lib/huggingface/src/svelte/assets/hf-logo.svg#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/svelte/assets/hf-logo.svg#L1) — Static visual asset referenced by the adjacent application or documentation.
- [ ] [ui/lib/huggingface/src/svelte/index.ts:L1](../../../../OSS/llama.cpp/ui/lib/huggingface/src/svelte/index.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/svelte/index.ts#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/lib/huggingface/src/types.ts:L4](../../../../OSS/llama.cpp/ui/lib/huggingface/src/types.ts#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/types.ts#L4) — Defines or implements HfOAuthTokens at L4, HfOAuthPendingFlow at L14.
- [ ] [ui/lib/huggingface/src/util.ts:L6](../../../../OSS/llama.cpp/ui/lib/huggingface/src/util.ts#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/huggingface/src/util.ts#L6) — Defines or implements errorMessage at L6, bytesToBase64 at L11.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
