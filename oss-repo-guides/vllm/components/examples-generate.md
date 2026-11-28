# Examples / Generate

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 13

## Component responsibility

This guide groups the tracked files owned by `examples/generate` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`examples/generate/batched_chat_completions_online.py#L28`](../../../../OSS/vllm/examples/generate/batched_chat_completions_online.py#L28) | Examples of batched chat completions via the vLLM OpenAI-compatible API. **Symbols:** `post_batch` (L28), `main` (L34). |
| [`examples/generate/multimodal/audio_language_offline.py#L29`](../../../../OSS/vllm/examples/generate/multimodal/audio_language_offline.py#L29) | This example shows how to use vLLM for running offline inference **Symbols:** `ModelRequestData` (L29), `run_audioflamingo3` (L44), `run_cohere_asr` (L72), `run_gemma3n` (L94), `run_glmasr` (L113), `run_funaudiochat` (L140), `run_granite_speech` (L165), `run_kimi_audio` (L195). |
| [`examples/generate/multimodal/encoder_decoder_multimodal_offline.py#L17`](../../../../OSS/vllm/examples/generate/multimodal/encoder_decoder_multimodal_offline.py#L17) | This example shows how to use vLLM for running offline inference with **Symbols:** `ModelRequestData` (L17), `run_whisper` (L22), `run_fireredasr2` (L57), `parse_args` (L102), `main` (L124). |
| [`examples/generate/multimodal/granite_docling_density_router_online.py#L28`](../../../../OSS/vllm/examples/generate/multimodal/granite_docling_density_router_online.py#L28) | Convert document pages with Granite Docling, choosing the connector route of **Symbols:** `DensityRouter` (L28), `__init__` (L36), `__call__` (L46), `convert_page` (L59), `parse_args` (L86), `main` (L100). |
| [`examples/generate/multimodal/mistral-small_offline.py#L59`](../../../../OSS/vllm/examples/generate/multimodal/mistral-small_offline.py#L59) | Python implementation module: run_simple_demo, run_advanced_demo, parse_args, main. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `run_simple_demo` (L59), `run_advanced_demo` (L97), `parse_args` (L151), `main` (L177). |
| [`examples/generate/multimodal/openai_chat_completion_client_for_multimodal.py#L44`](../../../../OSS/vllm/examples/generate/multimodal/openai_chat_completion_client_for_multimodal.py#L44) | An example showing how to use vLLM to serve multimodal models **Symbols:** `encode_base64_content_from_url` (L44), `encode_base64_content_from_file` (L53), `run_text_only` (L63), `run_single_image` (L75), `run_multi_image` (L174), `run_video` (L203), `run_audio` (L251), `run_multi_audio` (L331). |
| [`examples/generate/multimodal/qwen2_5_omni/README.md#L1`](../../../../OSS/vllm/examples/generate/multimodal/qwen2_5_omni/README.md#L1) | python examples/generate/multimodal/qwen2_5_omni/only_thinker.py \ |
| [`examples/generate/multimodal/qwen2_5_omni/only_thinker.py#L17`](../../../../OSS/vllm/examples/generate/multimodal/qwen2_5_omni/only_thinker.py#L17) | This example shows how to use vLLM for running offline inference **Symbols:** `QueryResult` (L17), `get_mixed_modalities_query` (L33), `get_use_audio_in_video_query` (L61), `get_multi_audios_query` (L89), `get_multi_images_query` (L114), `main` (L147), `parse_args` (L170). |
| [`examples/generate/multimodal/qwen3_omni/only_thinker.py#L17`](../../../../OSS/vllm/examples/generate/multimodal/qwen3_omni/only_thinker.py#L17) | This example shows how to use vLLM for running offline inference **Symbols:** `QueryResult` (L17), `get_mixed_modalities_query` (L33), `get_use_audio_in_video_query` (L61), `get_multi_audios_query` (L89), `get_multi_images_query` (L114), `main` (L147), `parse_args` (L172). |
| [`examples/generate/multimodal/vision_language_multi_image_offline.py#L39`](../../../../OSS/vllm/examples/generate/multimodal/vision_language_multi_image_offline.py#L39) | This example shows how to use vLLM for running offline inference with **Symbols:** `ModelRequestData` (L39), `load_aria` (L54), `load_bee` (L75), `load_command_a_vision` (L110), `load_deepseek_vl2` (L146), `load_deepseek_ocr` (L169), `load_exaone4_5` (L200), `load_gemma3` (L234). |
| [`examples/generate/multimodal/vision_language_offline.py#L29`](../../../../OSS/vllm/examples/generate/multimodal/vision_language_offline.py#L29) | This example shows how to use vLLM for running offline inference with **Symbols:** `ModelRequestData` (L29), `run_aria` (L44), `run_bee` (L75), `run_bagel` (L101), `run_blip2` (L127), `run_command_a_vision` (L144), `run_deepseek_vl2` (L168), `run_deepseek_ocr` (L191). |
| [`examples/generate/qwen_1m_offline.py#L11`](../../../../OSS/vllm/examples/generate/qwen_1m_offline.py#L11) | Python implementation module: load_prompt, process_requests, initialize_engine, main. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `load_prompt` (L11), `process_requests` (L28), `initialize_engine` (L51), `main` (L63). |
| [`examples/generate/trace_replay_offline.py#L46`](../../../../OSS/vllm/examples/generate/trace_replay_offline.py#L46) | Trace-replay with vLLM offline inference. **Symbols:** `build_llm` (L46), `run_normal_generation` (L62), `run_trace_replay` (L81), `run_demo` (L119), `parse_args` (L135), `main` (L188). |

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

**Coverage ledger:** 13 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
