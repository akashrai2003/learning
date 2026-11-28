# Examples / Applications

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 7

## Component responsibility

This guide groups the tracked files owned by `examples/applications` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`examples/applications/api_server/client.py#L20`](../../../../OSS/vllm/examples/applications/api_server/client.py#L20) | Example Python client for `examples/applications/api_server/server.py` **Symbols:** `clear_line` (L20), `post_http_request` (L27), `get_streaming_response` (L42), `get_response` (L52), `parse_args` (L58), `main` (L68). |
| [`examples/applications/api_server/server.py#L39`](../../../../OSS/vllm/examples/applications/api_server/server.py#L39) | NOTE: This API server is used only for demonstrating usage of AsyncEngine **Symbols:** `health` (L39), `generate` (L45), `_generate` (L58), `stream_results` (L69), `build_app` (L96), `init_app` (L103), `run_server` (L124). |
| [`examples/applications/chatbot/gradio_openai_chatbot_webserver.py#L28`](../../../../OSS/vllm/examples/applications/chatbot/gradio_openai_chatbot_webserver.py#L28) | Example for starting a Gradio OpenAI Chatbot Webserver **Symbols:** `predict` (L28), `parse_args` (L58), `build_gradio_interface` (L79), `chat_predict` (L80), `main` (L90). |
| [`examples/applications/chatbot/gradio_webserver.py#L29`](../../../../OSS/vllm/examples/applications/chatbot/gradio_webserver.py#L29) | Example for starting a Gradio Webserver **Symbols:** `http_bot` (L29), `build_demo` (L47), `parse_args` (L58), `main` (L68). |
| [`examples/applications/chatbot/streamlit_openai_chatbot_webserver.py#L63`](../../../../OSS/vllm/examples/applications/chatbot/streamlit_openai_chatbot_webserver.py#L63) | vLLM Chat Assistant - A Streamlit Web Interface. **Symbols:** `create_new_chat_session` (L63), `switch_to_chat_session` (L89), `get_llm_response` (L111), `server_supports_reasoning` (L256). |
| [`examples/applications/rag/retrieval_augmented_generation_with_langchain.py#L54`](../../../../OSS/vllm/examples/applications/rag/retrieval_augmented_generation_with_langchain.py#L54) | Retrieval Augmented Generation (RAG) Implementation with Langchain **Symbols:** `load_and_split_documents` (L54), `init_vectorstore` (L70), `init_llm` (L84), `get_qa_prompt` (L93), `format_docs` (L106), `create_qa_chain` (L111), `get_parser` (L124), `init_config` (L180). |
| [`examples/applications/rag/retrieval_augmented_generation_with_llamaindex.py#L52`](../../../../OSS/vllm/examples/applications/rag/retrieval_augmented_generation_with_llamaindex.py#L52) | RAG (Retrieval Augmented Generation) Implementation with LlamaIndex **Symbols:** `init_config` (L52), `load_documents` (L68), `setup_models` (L73), `setup_vector_store` (L98), `create_index` (L105), `query_document` (L114), `get_parser` (L120), `main` (L178). |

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

**Coverage ledger:** 7 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
