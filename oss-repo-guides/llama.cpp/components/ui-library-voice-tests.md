# UI Library Voice Tests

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

- [ ] [ui/lib/voice/tests/audio-context.test.ts:L7](../../../../OSS/llama.cpp/ui/lib/voice/tests/audio-context.test.ts#L7) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/tests/audio-context.test.ts#L7) — Defines or implements FakeAudioContext at L7.
- [ ] [ui/lib/voice/tests/audio.test.ts:L17](../../../../OSS/llama.cpp/ui/lib/voice/tests/audio.test.ts#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/tests/audio.test.ts#L17) — Defines or implements sine at L17.
- [ ] [ui/lib/voice/tests/dictation-span.test.ts:L1](../../../../OSS/llama.cpp/ui/lib/voice/tests/dictation-span.test.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/tests/dictation-span.test.ts#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [ui/lib/voice/tests/dictation.test.ts:L9](../../../../OSS/llama.cpp/ui/lib/voice/tests/dictation.test.ts#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/tests/dictation.test.ts#L9) — Defines or implements field at L9, Promise at L103.
- [ ] [ui/lib/voice/tests/gain.test.ts:L20](../../../../OSS/llama.cpp/ui/lib/voice/tests/gain.test.ts#L20) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/tests/gain.test.ts#L20) — Defines or implements tone at L20, room at L31.
- [ ] [ui/lib/voice/tests/pauses.test.ts:L10](../../../../OSS/llama.cpp/ui/lib/voice/tests/pauses.test.ts#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/tests/pauses.test.ts#L10) — Defines or implements hold at L10.
- [ ] [ui/lib/voice/tests/realtime.test.ts:L11](../../../../OSS/llama.cpp/ui/lib/voice/tests/realtime.test.ts#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/tests/realtime.test.ts#L11) — Defines or implements FakeWebSocket at L11, close at L19.
- [ ] [ui/lib/voice/tests/session.test.ts:L10](../../../../OSS/llama.cpp/ui/lib/voice/tests/session.test.ts#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/tests/session.test.ts#L10) — Defines or implements FakeWebSocket at L10, close at L18.
- [ ] [ui/lib/voice/tests/speech-detector.test.ts:L11](../../../../OSS/llama.cpp/ui/lib/voice/tests/speech-detector.test.ts#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/tests/speech-detector.test.ts#L11) — Defines or implements hold at L11.
- [ ] [ui/lib/voice/tests/transcribe.test.ts:L9](../../../../OSS/llama.cpp/ui/lib/voice/tests/transcribe.test.ts#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/tests/transcribe.test.ts#L9) — Defines or implements contextWith at L9, Response at L21.
- [ ] [ui/lib/voice/tests/transcript.test.ts:L1](../../../../OSS/llama.cpp/ui/lib/voice/tests/transcript.test.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/tests/transcript.test.ts#L1) — Test or fixture material for the neighboring runtime; inspect assertions and expected data to learn its contract.
- [ ] [ui/lib/voice/tests/warm-microphone.test.ts:L9](../../../../OSS/llama.cpp/ui/lib/voice/tests/warm-microphone.test.ts#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/tests/warm-microphone.test.ts#L9) — Defines or implements FakeTrack at L9, fakeStream at L14.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
