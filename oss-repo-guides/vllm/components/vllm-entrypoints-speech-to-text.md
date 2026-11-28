# Vllm / Entrypoints / Speech To Text

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 20

## Component responsibility

This guide groups the tracked files owned by `vllm/entrypoints/speech_to_text` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/entrypoints/speech_to_text/__init__.py#L1`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/entrypoints/speech_to_text/base/__init__.py`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/base/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/entrypoints/speech_to_text/base/protocol.py#L1`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/base/protocol.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/entrypoints/speech_to_text/base/serving.py#L82`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/base/serving.py#L82) | Space to insert between ASR text chunks for streaming and non-streaming join. **Symbols:** `asr_inter_chunk_separator` (L82), `SpeechToTextBaseServing` (L93), `__init__` (L97), `model_cls` (L157), `shutdown` (L163), `_decode_and_chunk_speech` (L166), `_detect_language` (L216), `_preprocess_speech_to_text` (L270). |
| [`vllm/entrypoints/speech_to_text/base/utils.py#L18`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/base/utils.py#L18) | Shared utilities for speech-to-text API routes. **Symbols:** `read_upload_with_limit` (L18). |
| [`vllm/entrypoints/speech_to_text/factories.py#L21`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/factories.py#L21) | Python implementation module: register_speech_to_text_api_routers, init_speech_to_text_state. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `register_speech_to_text_api_routers` (L21), `init_speech_to_text_state` (L40). |
| [`vllm/entrypoints/speech_to_text/realtime/__init__.py#L1`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/realtime/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/entrypoints/speech_to_text/realtime/api_router.py#L18`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/realtime/api_router.py#L18) | WebSocket endpoint for realtime audio transcription. **Symbols:** `realtime_endpoint` (L18). |
| [`vllm/entrypoints/speech_to_text/realtime/connection.py#L35`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/realtime/connection.py#L35) | Manages WebSocket lifecycle and state for realtime transcription. **Symbols:** `RealtimeConnection` (L35), `__init__` (L46), `handle_connection` (L59), `_check_model` (L87), `handle_event` (L98), `audio_stream_generator` (L165), `start_generation` (L173), `_run_generation` (L193). |
| [`vllm/entrypoints/speech_to_text/realtime/metrics.py#L40`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/realtime/metrics.py#L40) | ASGI middleware for WebSocket Prometheus metrics. **Symbols:** `WebSocketMetricsMiddleware` (L40), `__init__` (L51), `__call__` (L54), `_handle_websocket` (L60), `send_wrapper` (L65). |
| [`vllm/entrypoints/speech_to_text/realtime/protocol.py#L15`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/realtime/protocol.py#L15) | Append audio chunk to buffer. **Symbols:** `InputAudioBufferAppend` (L15), `InputAudioBufferCommit` (L22), `SessionUpdate` (L30), `SessionCreated` (L37), `TranscriptionDelta` (L45), `TranscriptionDone` (L52), `ErrorEvent` (L60). |
| [`vllm/entrypoints/speech_to_text/realtime/serving.py#L23`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/realtime/serving.py#L23) | Realtime audio transcription service via WebSocket streaming. **Symbols:** `OpenAIServingRealtime` (L23), `__init__` (L30), `model_cls` (L48), `transcribe_realtime` (L55). |
| [`vllm/entrypoints/speech_to_text/transcription/__init__.py`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/transcription/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/entrypoints/speech_to_text/transcription/api_router.py#L30`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/transcription/api_router.py#L30) | Python implementation module: _DiarizedStreamingResponse, __init__, __call__, transcription, create_transcriptions. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `_DiarizedStreamingResponse` (L30), `__init__` (L31), `__call__` (L35), `transcription` (L44), `create_transcriptions` (L59). |
| [`vllm/entrypoints/speech_to_text/transcription/protocol.py#L37`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/transcription/protocol.py#L37) | A speaker-attributed transcription segment. **Symbols:** `TranscriptionResponseStreamChoice` (L37), `TranscriptionStreamResponse` (L43), `TranscriptionRequest` (L52), `build_stt_params` (L195), `to_beam_search_params` (L214), `to_sampling_params` (L238), `validate_transcription_request` (L290), `TranscriptionUsageAudio` (L327). |
| [`vllm/entrypoints/speech_to_text/transcription/serving.py#L34`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/transcription/serving.py#L34) | Handles transcription requests. **Symbols:** `OpenAIServingTranscription` (L34), `__init__` (L37), `create_transcription` (L55), `transcription_stream_generator` (L90), `diarized_stream_generator` (L113), `events_for_delta` (L128). |
| [`vllm/entrypoints/speech_to_text/translation/__init__.py`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/translation/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/entrypoints/speech_to_text/translation/api_router.py#L27`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/translation/api_router.py#L27) | Python implementation module: translation, create_translations. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `translation` (L27), `create_translations` (L42). |
| [`vllm/entrypoints/speech_to_text/translation/protocol.py#L37`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/translation/protocol.py#L37) | Python implementation module: TranslationResponseStreamChoice, TranslationStreamResponse, TranslationRequest, build_stt_params, to_beam_search_params, to_sampling_params. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `TranslationResponseStreamChoice` (L37), `TranslationStreamResponse` (L43), `TranslationRequest` (L52), `build_stt_params` (L184), `to_beam_search_params` (L202), `to_sampling_params` (L226), `validate_stream_options` (L276), `TranslationResponse` (L311). |
| [`vllm/entrypoints/speech_to_text/translation/serving.py#L27`](../../../../OSS/vllm/vllm/entrypoints/speech_to_text/translation/serving.py#L27) | Handles translation requests. **Symbols:** `OpenAIServingTranslation` (L27), `__init__` (L30), `create_translation` (L48), `translation_stream_generator` (L76). |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 20 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
