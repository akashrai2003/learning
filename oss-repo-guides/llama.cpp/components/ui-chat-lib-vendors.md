# UI Chat Lib Vendors

This UI module connects components, state, services, and tests into an inference application. Trace one user action from component event through a service/protocol call, streamed response, and state update; matching tests define visible behavior.

**Scope:** 13 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [ui/apps/chat/src/lib/vendors/big-integer/BigInteger.js:L12](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/vendors/big-integer/BigInteger.js#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/vendors/big-integer/BigInteger.js#L12) — Defines or implements Integer at L12, BigInteger at L18.
- [ ] [ui/apps/chat/src/lib/vendors/big-integer/LICENSE:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/vendors/big-integer/LICENSE#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/vendors/big-integer/LICENSE#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [ui/apps/chat/src/lib/vendors/decimal.js/LICENCE.md:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/vendors/decimal.js/LICENCE.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/vendors/decimal.js/LICENCE.md#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [ui/apps/chat/src/lib/vendors/decimal.js/decimal.js:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/vendors/decimal.js/decimal.js#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/vendors/decimal.js/decimal.js#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/lib/vendors/nerdamer-prime/Algebra.js:L115](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/vendors/nerdamer-prime/Algebra.js#L115) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/vendors/nerdamer-prime/Algebra.js#L115) — Defines or implements Polynomial at L115, parse at L203.
- [ ] [ui/apps/chat/src/lib/vendors/nerdamer-prime/Calculus.js:L142](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/vendors/nerdamer-prime/Calculus.js#L142) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/vendors/nerdamer-prime/Calculus.js#L142) — Defines or implements hasPowerGroupSOrCB at L142, NoIntegralFound at L147.
- [ ] [ui/apps/chat/src/lib/vendors/nerdamer-prime/Extra.js:L100](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/vendors/nerdamer-prime/Extra.js#L100) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/vendors/nerdamer-prime/Extra.js#L100) — Defines or implements hasPowerGroupSOrCB at L100, transform at L145.
- [ ] [ui/apps/chat/src/lib/vendors/nerdamer-prime/LICENSE:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/vendors/nerdamer-prime/LICENSE#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/vendors/nerdamer-prime/LICENSE#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [ui/apps/chat/src/lib/vendors/nerdamer-prime/Solve.js:L188](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/vendors/nerdamer-prime/Solve.js#L188) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/vendors/nerdamer-prime/Solve.js#L188) — Defines or implements Equation at L188, toString at L204.
- [ ] [ui/apps/chat/src/lib/vendors/nerdamer-prime/all.js:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/vendors/nerdamer-prime/all.js#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/vendors/nerdamer-prime/all.js#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/lib/vendors/nerdamer-prime/constants.js:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/vendors/nerdamer-prime/constants.js#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/vendors/nerdamer-prime/constants.js#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/apps/chat/src/lib/vendors/nerdamer-prime/nerdamer.core.js:L343](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/vendors/nerdamer-prime/nerdamer.core.js#L343) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/vendors/nerdamer-prime/nerdamer.core.js#L343) — Defines or implements settings at L343, EXPRESSIONS at L349.
- [ ] [ui/apps/chat/src/lib/vendors/package.json:L1](../../../../OSS/llama.cpp/ui/apps/chat/src/lib/vendors/package.json#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/apps/chat/src/lib/vendors/package.json#L1) — Configuration or structured metadata consumed by the named build, test, UI, or runtime workflow.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
