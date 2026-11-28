# Src / Transformers / Cli

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 16

## Component responsibility

This package/module participates in the Transformers runtime. Read the file map from entry point to helper, record input/output types, optional dependencies and state ownership, then find its closest tests and public callers.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`src/transformers/cli/__init__.py`#L1](../../../../OSS/transformers/src/transformers/cli/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/cli/add_new_model_like.py`#L98](../../../../OSS/transformers/src/transformers/cli/add_new_model_like.py#L98) | Add a new model to the library, based on an existing one.; key declarations: add_new_model_like, ModelInfos, add_content_to_file, add_model_to_auto_mappings, create_doc_file, insert_model_in_doc_toc, create_init_file, find_all_classes_from_file **Declarations:** `add_new_model_like` (L98), `ModelInfos` (L125), `add_content_to_file` (L164), `add_model_to_auto_mappings` (L186), `create_doc_file` (L262), `insert_model_in_doc_toc` (L318), `create_init_file` (L346), `find_all_classes_from_file` (L384), `find_modular_structure` (L400), `create_modular_file` (L425), `create_test_files` (L478), `_add_new_model_like_internal` (L530) … 3 more top-level declarations. |
| [`src/transformers/cli/chat.py`#L105](../../../../OSS/transformers/src/transformers/cli/chat.py#L105) | Return the service root of `base_url`, where the serve management endpoints live.; key declarations: get_service_root_url, RichInterface, Chat, load_generation_config, parse_generate_flags, new_chat_history, save_chat, get_username **Declarations:** `get_service_root_url` (L105), `RichInterface` (L112), `Chat` (L309), `load_generation_config` (L595), `parse_generate_flags` (L607), `new_chat_history` (L668), `save_chat` (L673), `get_username` (L681). |
| [`src/transformers/cli/download.py`#L19](../../../../OSS/transformers/src/transformers/cli/download.py#L19) | Download a model and its tokenizer from the Hub.; key declarations: download **Declarations:** `download` (L19). |
| [`src/transformers/cli/serve.py`#L33](../../../../OSS/transformers/src/transformers/cli/serve.py#L33) | CLI entry point for `transformers serve`.; key declarations: ReasoningMode, Serve **Declarations:** `ReasoningMode` (L33), `Serve` (L39). |
| [`src/transformers/cli/serving/__init__.py`#L1](../../../../OSS/transformers/src/transformers/cli/serving/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/cli/serving/chat_completion.py`#L64](../../../../OSS/transformers/src/transformers/cli/serving/chat_completion.py#L64) | Handler for the /v1/chat/completions endpoint.

Supports streaming (SSE) and non-streaming (JSON) responses.; key declarations: TransformersCompletionCreateParamsStreaming, ChatCompletionHandler **Declarations:** `TransformersCompletionCreateParamsStreaming` (L64), `ChatCompletionHandler` (L93). |
| [`src/transformers/cli/serving/completion.py`#L46](../../../../OSS/transformers/src/transformers/cli/serving/completion.py#L46) | Handler for the /v1/completions endpoint (OpenAI legacy Completions API).

Accepts a freeform text prompt (no chat template) and returns generated text
in choices[].text. Supports streaming and non-streaming modes, and s; key declarations: TransformersTextCompletionCreateParams, CompletionHandler **Declarations:** `TransformersTextCompletionCreateParams` (L46), `CompletionHandler` (L63). |
| [`src/transformers/cli/serving/model_manager.py`#L78](../../../../OSS/transformers/src/transformers/cli/serving/model_manager.py#L78) | The models the server runs (`ModelManager`), each in a process of its own that its `EngineClient` talks to, and how
they load (`ModelLoader`).; key declarations: EngineClient, ModelManager, ModelLoader **Declarations:** `EngineClient` (L78), `ModelManager` (L455), `ModelLoader` (L664). |
| [`src/transformers/cli/serving/response.py`#L79](../../../../OSS/transformers/src/transformers/cli/serving/response.py#L79) | Handler for the /v1/responses endpoint (OpenAI Responses API).

Supports streaming (SSE) and non-streaming (JSON) responses.; key declarations: TransformersResponseCreateParamsStreaming, _ResponseStreamBuilder, ResponseHandler, compute_usage **Declarations:** `TransformersResponseCreateParamsStreaming` (L79), `_ResponseStreamBuilder` (L100), `ResponseHandler` (L375), `compute_usage` (L676). |
| [`src/transformers/cli/serving/server.py`#L44](../../../../OSS/transformers/src/transformers/cli/serving/server.py#L44) | FastAPI app factory.; key declarations: build_server **Declarations:** `build_server` (L44). |
| [`src/transformers/cli/serving/systemone.py`#L40](../../../../OSS/transformers/src/transformers/cli/serving/systemone.py#L40) | Handler for the /v1/systemone endpoint (System One typed decisions, in Jev's request and answer shapes).

Answers typed questions (`choice`, `score`, `noul`) about a `state`, and the images of its `assets`, with a probab; key declarations: SystemOneRequest, SystemOneHandler **Declarations:** `SystemOneRequest` (L40), `SystemOneHandler` (L53). |
| [`src/transformers/cli/serving/transcription.py`#L45](../../../../OSS/transformers/src/transformers/cli/serving/transcription.py#L45) | Handler for the /v1/audio/transcriptions endpoint.; key declarations: TransformersTranscriptionCreateParams, TranscriptionHandler **Declarations:** `TransformersTranscriptionCreateParams` (L45), `TranscriptionHandler` (L60). |
| [`src/transformers/cli/serving/utils.py`#L78](../../../../OSS/transformers/src/transformers/cli/serving/utils.py#L78) | Shared types, constants, and utilities for the serving layer.; key declarations: parse_model_id, canonical_model_id, model_owner, get_gen_models, Modality, prompt_length, set_serve_log_level, set_torch_threads_for_serving **Declarations:** `parse_model_id` (L78), `canonical_model_id` (L95), `model_owner` (L104), `get_gen_models` (L112), `Modality` (L160), `prompt_length` (L169), `set_serve_log_level` (L175), `set_torch_threads_for_serving` (L183), `set_torch_seed` (L192), `run_until_parent_exits` (L199), `freeze_garbage_collector` (L216), `RequestIdMiddleware` (L226) … 12 more top-level declarations. |
| [`src/transformers/cli/system.py`#L45](../../../../OSS/transformers/src/transformers/cli/system.py#L45) | Contains commands to print information about the environment and version.

Usage:
    transformers env
    transformers version; key declarations: env, version, _format_dict **Declarations:** `env` (L45), `version` (L153), `_format_dict` (L158). |
| [`src/transformers/cli/transformers.py`#L35](../../../../OSS/transformers/src/transformers/cli/transformers.py#L35) | Transformers CLI.; key declarations: main **Declarations:** `main` (L35). |

## Read this component as a system

1. Start from the file that defines the public entry point or main responsibility. Follow imports and callers into the neighboring package instead of reading the list alphabetically.
2. Record the input contract, key state, return/output contract, failure path and external dependencies. For tests, state what regression the assertions would catch.
3. Identify the closest production caller, documentation promise, or CI/test selector. Search adjacent package paths when a file is only a registration, generated artifact, fixture or script.
4. For documentation/assets/configuration, identify the page builder/runtime/test that consumes each file. For generated/vendor/lockfile/binary content, follow its source/provenance rather than treating it as handwritten implementation.

## Questions for the study notebook

- Which layer owns this component’s rule, and which layer consumes its output?
- Which user-visible behavior or test changes if a declaration, config value, or generated file changes?
- What are the important type, shape, serialization, optional-dependency, error and compatibility boundaries?
- Which other component must be read before a safe contribution can be proposed?

**Coverage note:** these 16 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
