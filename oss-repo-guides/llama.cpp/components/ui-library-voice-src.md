# UI Library Voice Src

This UI module connects components, state, services, and tests into an inference application. Trace one user action from component event through a service/protocol call, streamed response, and state update; matching tests define visible behavior.

**Scope:** 28 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [ui/lib/voice/src/audio-context.ts:L21](../../../../OSS/llama.cpp/ui/lib/voice/src/audio-context.ts#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/audio-context.ts#L21) — Defines or implements createContext at L21, sharedContext at L32.
- [ ] [ui/lib/voice/src/capture.ts:L34](../../../../OSS/llama.cpp/ui/lib/voice/src/capture.ts#L34) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/capture.ts#L34) — Defines or implements CaptureGraph at L34, VoiceCapture at L53.
- [ ] [ui/lib/voice/src/constants.ts:L1](../../../../OSS/llama.cpp/ui/lib/voice/src/constants.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/constants.ts#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/lib/voice/src/dictation-span.ts:L13](../../../../OSS/llama.cpp/ui/lib/voice/src/dictation-span.ts#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/dictation-span.ts#L13) — Defines or implements DictationSpan at L13, constructor at L65.
- [ ] [ui/lib/voice/src/dictation.ts:L4](../../../../OSS/llama.cpp/ui/lib/voice/src/dictation.ts#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/dictation.ts#L4) — Defines or implements DictationTarget at L4, DictationOptions at L13.
- [ ] [ui/lib/voice/src/enums.ts:L4](../../../../OSS/llama.cpp/ui/lib/voice/src/enums.ts#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/enums.ts#L4) — Defines or implements VoiceCaptureState at L4, VoiceRecorderStatus at L12.
- [ ] [ui/lib/voice/src/env.d.ts:L2](../../../../OSS/llama.cpp/ui/lib/voice/src/env.d.ts#L2) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/env.d.ts#L2) — Defines or implements ImportMeta at L2.
- [ ] [ui/lib/voice/src/errors.ts:L4](../../../../OSS/llama.cpp/ui/lib/voice/src/errors.ts#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/errors.ts#L4) — Defines or implements RealtimeError at L4, constructor at L5.
- [ ] [ui/lib/voice/src/gain.ts:L18](../../../../OSS/llama.cpp/ui/lib/voice/src/gain.ts#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/gain.ts#L18) — Defines or implements SpeechGainResult at L18, speechGainFor at L28.
- [ ] [ui/lib/voice/src/http-pieces.ts:L5](../../../../OSS/llama.cpp/ui/lib/voice/src/http-pieces.ts#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/http-pieces.ts#L5) — Defines or implements HttpPieceTranscriberOptions at L5, HttpPieceTranscriber at L20.
- [ ] [ui/lib/voice/src/index.ts:L20](../../../../OSS/llama.cpp/ui/lib/voice/src/index.ts#L20) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/index.ts#L20) — Defines or implements BeginDictationOptions at L20, Dictation at L22.
- [ ] [ui/lib/voice/src/levels.ts:L4](../../../../OSS/llama.cpp/ui/lib/voice/src/levels.ts#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/levels.ts#L4) — Defines or implements rms at L4, rmsToDb at L15.
- [ ] [ui/lib/voice/src/microphone.ts:L24](../../../../OSS/llama.cpp/ui/lib/voice/src/microphone.ts#L24) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/microphone.ts#L24) — Defines or implements Microphone at L24, listMicrophones at L30.
- [ ] [ui/lib/voice/src/pauses.ts:L11](../../../../OSS/llama.cpp/ui/lib/voice/src/pauses.ts#L11) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/pauses.ts#L11) — Defines or implements PauseDetectorOptions at L11, PauseDetector at L26.
- [ ] [ui/lib/voice/src/pcm-tap.ts:L13](../../../../OSS/llama.cpp/ui/lib/voice/src/pcm-tap.ts#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/pcm-tap.ts#L13) — Defines or implements PcmTap at L13, constructor at L14.
- [ ] [ui/lib/voice/src/pcm.ts:L4](../../../../OSS/llama.cpp/ui/lib/voice/src/pcm.ts#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/pcm.ts#L4) — Defines or implements floatToPcm16 at L4, pcm16ToFloat at L17.
- [ ] [ui/lib/voice/src/peaks.ts:L9](../../../../OSS/llama.cpp/ui/lib/voice/src/peaks.ts#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/peaks.ts#L9) — Defines or implements mixToMono at L9, computePeaks at L27.
- [ ] [ui/lib/voice/src/realtime.ts:L20](../../../../OSS/llama.cpp/ui/lib/voice/src/realtime.ts#L20) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/realtime.ts#L20) — Defines or implements Pending at L20, RealtimeServerEvent at L26.
- [ ] [ui/lib/voice/src/session.ts:L20](../../../../OSS/llama.cpp/ui/lib/voice/src/session.ts#L20) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/session.ts#L20) — Defines or implements startVoiceSession at L20, cancel at L160.
- [ ] [ui/lib/voice/src/speech-detector.ts:L13](../../../../OSS/llama.cpp/ui/lib/voice/src/speech-detector.ts#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/speech-detector.ts#L13) — Defines or implements SpeechDetectorOptions at L13, isSpeechLevel at L23.
- [ ] [ui/lib/voice/src/support.ts:L10](../../../../OSS/llama.cpp/ui/lib/voice/src/support.ts#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/support.ts#L10) — Defines or implements isVoiceCaptureSupported at L10, microphoneUnavailableReason at L25.
- [ ] [ui/lib/voice/src/svelte/index.ts:L1](../../../../OSS/llama.cpp/ui/lib/voice/src/svelte/index.ts#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/svelte/index.ts#L1) — UI or tooling source; exported types/components and imports show how it joins the neighboring package.
- [ ] [ui/lib/voice/src/svelte/voice-recorder.svelte.ts:L10](../../../../OSS/llama.cpp/ui/lib/voice/src/svelte/voice-recorder.svelte.ts#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/svelte/voice-recorder.svelte.ts#L10) — Defines or implements VoiceRecorder at L10.
- [ ] [ui/lib/voice/src/transcribe.ts:L20](../../../../OSS/llama.cpp/ui/lib/voice/src/transcribe.ts#L20) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/transcribe.ts#L20) — Defines or implements transcribeClip at L20, readErrorMessage at L67.
- [ ] [ui/lib/voice/src/transcript.ts:L19](../../../../OSS/llama.cpp/ui/lib/voice/src/transcript.ts#L19) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/transcript.ts#L19) — Defines or implements cleanTranscript at L19, segmentsText at L32.
- [ ] [ui/lib/voice/src/types.ts:L6](../../../../OSS/llama.cpp/ui/lib/voice/src/types.ts#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/types.ts#L6) — Defines or implements VoiceClip at L6, VoiceLevelsListener at L16.
- [ ] [ui/lib/voice/src/warm-microphone.ts:L5](../../../../OSS/llama.cpp/ui/lib/voice/src/warm-microphone.ts#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/warm-microphone.ts#L5) — Defines or implements MicrophoneOptions at L5, Warm at L7.
- [ ] [ui/lib/voice/src/wav.ts:L9](../../../../OSS/llama.cpp/ui/lib/voice/src/wav.ts#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ui/lib/voice/src/wav.ts#L9) — Defines or implements encodeWav at L9.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
