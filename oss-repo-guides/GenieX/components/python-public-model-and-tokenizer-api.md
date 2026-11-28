# Python Public Model And Tokenizer Api

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 9

## Responsibility and boundaries

Factories and model objects provide the Python API while owning runtime selection, templates, token conversion, generation, and close semantics.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`bindings/python/geniex/__init__.py:L1-L19`](../../../../OSS/GenieX/bindings/python/geniex/__init__.py#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`bindings/python/geniex/__init__.py:L1-L19`](../../../../OSS/GenieX/bindings/python/geniex/__init__.py#L1-L19) | .py file, 47 lines; inspect its callers and package contract. |
| [`bindings/python/geniex/_progress.py:L19-L39`](../../../../OSS/GenieX/bindings/python/geniex/_progress.py#L19-L39) | Declarations: class _TqdmProgress (L21); def default_progress_printer (L51) — Return a ``tqdm.auto``-backed progress callback.; def resolve (L56) — Normalize the ``progress`` argument shared by public factories.; def finish (L70) — Call ``printer.finish()`` if present; safe on arbitrary callables. |
| [`bindings/python/geniex/_version.py:L1-L4`](../../../../OSS/GenieX/bindings/python/geniex/_version.py#L1-L4) | .py file, 4 lines; inspect its callers and package contract. |
| [`bindings/python/geniex/auto.py:L51-L71`](../../../../OSS/GenieX/bindings/python/geniex/auto.py#L51-L71) | Declarations: def _resolve_power_mode (L53) — Maps a user-facing power-mode alias to the geniex_PowerMode value the; def _apply_plugin_hint (L66) — Bind a bare alias to the manifest's plugin so ``device_map='npu'`` on ; def resolve_device_map (L83) — Resolve a ``device_map`` string to ``(runtime, compute_unit, ngl_overr; def _call_sdk (L128); def _resolve_local_anchor (L142); def _resolve_model_sources (L156); … 10 more |
| [`bindings/python/geniex/chat_template.py:L10-L30`](../../../../OSS/GenieX/bindings/python/geniex/chat_template.py#L10-L30) | Declarations: class GrammarTrigger (L12) — A token, word, or pattern that activates a lazy chat grammar.; class ChatTemplateGrammar (L21) — Owned copy of grammar metadata returned by chat-template application.; class ChatTemplateOutput (L33) — Formatted prompt plus optional sampler grammar metadata. |
| [`bindings/python/geniex/cli.py:L37-L57`](../../../../OSS/GenieX/bindings/python/geniex/cli.py#L37-L57) | Declarations: def _force_utf8_streams (L39); def _parse_media (L57) — Strip media paths from ``prompt`` and return ``(prompt, images, audios; def _ensure_downloaded (L80); def _run_turn (L159); def _chat_loop (L229); def _resolve_log_level (L271) — Pick the effective log level from CLI flags. None = leave defaults alo; … 13 more |
| [`bindings/python/geniex/model_manager.py:L60-L80`](../../../../OSS/GenieX/bindings/python/geniex/model_manager.py#L60-L80) | Declarations: class FileProgress (L62) — Per-file download progress.; class ModelPaths (L71) — Resolved absolute paths for a cached model.; class ModelDetail (L84) — Full metadata for one cached model.; class ChipsetInfo (L96) — One chipset Qualcomm AI Hub publishes assets for.; class HubModel (L104) — One Qualcomm AI Hub model geniex can run (qairt / NPU).; class PrecisionCandidate (L113) — One precision advertised by a hub for a model.; … 24 more |
| [`bindings/python/geniex/modeling.py:L42-L62`](../../../../OSS/GenieX/bindings/python/geniex/modeling.py#L42-L62) | Declarations: def _enc (L44); def _decode_utf8 (L48); def _tool_fields (L55) — Extract the OpenAI tool-calling fields of one message as chat-message; def _decode_optional_utf8 (L87); def _copy_chat_template_grammar (L91); def _free_chat_template_grammar (L117); … 7 more |
| [`bindings/python/geniex/tokenizer.py:L13-L33`](../../../../OSS/GenieX/bindings/python/geniex/tokenizer.py#L13-L33) | Declarations: class ModelTokenizer (L15) — Transformers-compatible facade for ``apply_chat_template`` on a loaded |

## From `from_pretrained` to the native handle

The public factory coordinates the user-facing policy; it does not load model weights itself. Begin in [`AutoModelForCausalLM.from_pretrained`](../../../../OSS/GenieX/bindings/python/geniex/auto.py#L380-L470). It ensures the SDK runtime, resolves the input name or path, obtains model/projector/tokenizer paths, applies a cached model's plugin hint, resolves a user `device_map`, builds a C model config, and decides whether to construct an LLM or VLM wrapper. The `paths.runtime` hint matters: a bare device alias is bound to the plugin recorded in the model manifest, preventing alias defaults from silently selecting the wrong backend.

[`_resolve_model_sources`](../../../../OSS/GenieX/bindings/python/geniex/auto.py#L142-L220) has three distinct paths. A local path is passed through directly, optionally registered into the cache when `model_name` is supplied. A previously cached model resolves immediately through the manifest. Otherwise `ensure_cached` asks the Rust model manager to resolve a source, fetch the selected model files, and return stable paths. The factory then uses the resolved bundle metadata, multimodal projector, or cached model type to decide if it returns `GenieXLLM` or `GenieXVLM`; see [`_is_vlm`](../../../../OSS/GenieX/bindings/python/geniex/auto.py#L330-L347). This is a routing decision based on available metadata, so when debugging a misclassified model record which of those signals existed.

The last step constructs a ctypes create structure and calls `geniex_llm_create` or `geniex_vlm_create`. The resulting Python object wraps a native opaque handle; it does not own or duplicate the model files. Keep the factory, FFI, SDK dispatch, and backend creation layers distinct when tracing load failures. The matching native path is in the [SDK dispatch guide](sdk-llm-vlm-dispatch.md).

## Chat formatting, generation, and memory

`ModelTokenizer` is intentionally a formatting facade, not a Python tokenizer. [`apply_chat_template`](../../../../OSS/GenieX/bindings/python/geniex/tokenizer.py#L15-L89) serializes tool definitions, resolves the thinking-mode default, and delegates to the loaded model's native chat-template method. It rejects `tokenize=True`: tokenization happens inside the selected C++ plugin. When grammar metadata is requested, [`GenieXLLM._apply_chat_template`](../../../../OSS/GenieX/bindings/python/geniex/modeling.py#L284-L327) copies the returned native grammar into Python objects before freeing the C allocations in a `finally` block. That copy-then-free sequence is an important ownership boundary.

[`GenieXLLM.generate`](../../../../OSS/GenieX/bindings/python/geniex/modeling.py#L329-L411) validates that the caller supplied text or a non-empty, correctly shaped embedding array, converts sampler and generation options into C structures, then chooses blocking or streaming execution. The blocking path holds the ctypes callback and input structures until C returns, copies the returned text/profile into Python values, frees the C text, and maps context-length termination to a distinct profile reason. The streaming path uses a worker thread and a `TextIteratorStreamer`; follow callback ownership through thread completion rather than treating chunks as independent requests.

The native model handle owns backend and KV state. [`close`](../../../../OSS/GenieX/bindings/python/geniex/modeling.py#L524-L541) destroys it idempotently and is also called by context-manager exit and best-effort finalization. Prefer `with` or explicit `close()` for predictable cleanup; garbage collection timing is not a model-lifetime policy. The public wrapper also exposes reset and KV-cache persistence methods, which should be studied as state changes on the existing handle rather than creation of new model objects.

## A practical trace and tests

1. Read the [`from_pretrained` path](../../../../OSS/GenieX/bindings/python/geniex/auto.py#L380-L470) and write down every value that changes from `model_name_or_path` into the native create struct.
2. Follow `model.tokenizer.apply_chat_template(...)` through the native ABI and mark each allocation that is copied and freed.
3. Follow one blocking generation call into [`geniex_llm_generate`](../../../../OSS/GenieX/sdk/src/llm.cpp#L123-L164), then compare streaming with [`TextIteratorStreamer`](../../../../OSS/GenieX/bindings/python/geniex/generation/streamer.py#L1-L80).
4. Inspect the nearest unit coverage: `bindings/python/tests/unit/test_modeling_decode.py`, `test_streamer.py`, `test_chat_template_grammar.py`, and `test_ensure_cached.py`. Each test family owns a different contract: output decoding, event/callback lifecycle, template grammar copying, or the source-cache handoff.

When extending this API, preserve the split between model-source resolution, runtime/device policy, native handle behavior, and presentation objects. A new convenience parameter should have one canonical owner and a traced route into the matching C struct or an explicit reason it never crosses the ABI.

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
