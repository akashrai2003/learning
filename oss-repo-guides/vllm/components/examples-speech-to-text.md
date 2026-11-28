# Examples / Speech To Text

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 4

## Component responsibility

This guide groups the tracked files owned by `examples/speech_to_text` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`examples/speech_to_text/openai/openai_transcription_client.py#L28`](../../../../OSS/vllm/examples/speech_to_text/openai/openai_transcription_client.py#L28) | This script demonstrates how to use the vLLM API server to perform audio **Symbols:** `sync_openai` (L28), `stream_openai_response` (L63), `stream_api_response` (L96), `main` (L134). |
| [`examples/speech_to_text/openai/openai_translation_client.py#L12`](../../../../OSS/vllm/examples/speech_to_text/openai/openai_translation_client.py#L12) | Python implementation module: sync_openai, stream_openai_response, main. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `sync_openai` (L12), `stream_openai_response` (L29), `main` (L61). |
| [`examples/speech_to_text/realtime/openai_realtime_client.py#L35`](../../../../OSS/vllm/examples/speech_to_text/realtime/openai_realtime_client.py#L35) | This script demonstrates how to use the vLLM Realtime WebSocket API to perform **Symbols:** `audio_to_pcm16_base64` (L35), `realtime_transcribe` (L45), `main` (L105). |
| [`examples/speech_to_text/realtime/openai_realtime_microphone_client.py#L39`](../../../../OSS/vllm/examples/speech_to_text/realtime/openai_realtime_microphone_client.py#L39) | Minimal Gradio demo for real-time speech transcription using the vLLM Realtime API. **Symbols:** `websocket_handler` (L39), `send_audio` (L53), `receive_transcription` (L67), `start_websocket` (L77), `start_recording` (L89), `stop_recording` (L98), `process_audio` (L105). |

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

**Coverage ledger:** 4 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
