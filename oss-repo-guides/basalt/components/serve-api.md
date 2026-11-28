# Serve / API

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 10

## Responsibility and boundaries

Python server subsystem in `serve/api`. Trace request parsing, service/model state, engine protocol, stream/cancel behavior and API errors.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`serve/api/__init__.py:L1`](../../../../OSS/basalt/serve/api/__init__.py#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/api/__init__.py#L1) | Python server implementation. Trace callers, input validation and matching tests. |
| [`serve/api/anthropic.py:L13`](../../../../OSS/basalt/serve/api/anthropic.py#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/api/anthropic.py#L13) | Python server implementation with entry points `anthropic_events` (L13), `anthropic_collect` (L111), `start` (L17), `close` (L33). Trace callers, input validation and matching tests. |
| [`serve/api/documents.py:L48`](../../../../OSS/basalt/serve/api/documents.py#L48) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/api/documents.py#L48) | Python server implementation with entry points `is_document` (L48), `has_document` (L52), `expand_documents` (L56) — `content` with each document part replaced by its text and image items, in place. A document beside other, `sources` (L74) — While a request is turned into messages: a document named by URL or path is read under `allowed`, the policy. Trace callers, input validation and matching tests. |
| [`serve/api/grammar.py:L18`](../../../../OSS/basalt/serve/api/grammar.py#L18) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/api/grammar.py#L18) | Python server implementation with entry points `_strict` (L18) — True when a tool list (any API shape, namespaces included) or a schema spec has strict: true., `_as_function` (L27) — A tool in the OpenAI function-object shape., `grammar_spec` (L33) — The `grammar` value for a request, or None. `tools`: the tools offered (None when there are none or, `unenforced` (L60) — True when response_format asks for JSON output but the request would get no grammar key.. Trace callers,… |
| [`serve/api/logit_bias.py:L11`](../../../../OSS/basalt/serve/api/logit_bias.py#L11) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/api/logit_bias.py#L11) | Python server implementation with entry points `normalize` (L11) — The request's `logit_bias` as {token id: bias}; ValueError naming the problem otherwise.  Biases are -100..100, `engine_key` (L36) — The engine protocol's ` logit_bias=id:value,...` (sorted by id), or nothing.  Only a map with integer ids, as, `checked` (L44) — The request's bias, refused when this engine cannot apply it.  The engine reports its vocabulary size as. Trace callers, input validation and matchi… |
| [`serve/api/logprobs.py:L13`](../../../../OSS/basalt/serve/api/logprobs.py#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/api/logprobs.py#L13) | Python server implementation with entry points `Token` (L13) — A pick's id, with the engine's P line for it (`lp`: (logprob, [(id, logprob), ...]))., `checked` (L18) — The alternatives a Chat Completions request asks for (0..20), or None for no logprobs; ValueError if bad., `engine_key` (L31) — The engine protocol's ` logprobs=K`, or nothing., `parse_line` (L36) — `<id> <lp> [<id>:<lp> ...]` (a P line after its tag, a BP line after its slot); None if malformed.. Trace call… |
| [`serve/api/logs.py:L7`](../../../../OSS/basalt/serve/api/logs.py#L7) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/api/logs.py#L7) | Python server implementation with entry points `stream_logs` (L7). Trace callers, input validation and matching tests. |
| [`serve/api/openai.py:L13`](../../../../OSS/basalt/serve/api/openai.py#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/api/openai.py#L13) | Python server implementation with entry points `checked_return_progress` (L13) — llama.cpp's `return_progress`: true sends `prompt_progress` with the chunks of the prompt read; ValueError, `openai_chunks` (L22), `_is_json` (L123), `openai_collect` (L131). Trace callers, input validation and matching tests. |
| [`serve/api/responses.py:L31`](../../../../OSS/basalt/serve/api/responses.py#L31) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/api/responses.py#L31) | Python server implementation with entry points `ResponsesError` (L31) — A request error in the Responses format: {"error": {"message", "type", "param", "code"}}., `error_body` (L42), `new_id` (L46), `_content` (L51) — A message's (or a tool output's) content -> the template's form: a string, or text and image parts.. Trace callers, input validation and matching tests. |
| [`serve/api/structured.py:L5`](../../../../OSS/basalt/serve/api/structured.py#L5) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/api/structured.py#L5) | Python server implementation with entry points `check_format` (L5) — True for a JSON response format (json_object or json_schema), False for plain text. ValueError for a request, `anthropic_format` (L42) — The chat path's response_format for an Anthropic request's `output_config.format` (or the older top-level, `check_refs` (L29). Trace callers, input validation and matching tests. |

## Study path

1. Write the input/output and state/resource this component owns.
2. Trace one representative call through the next owner; include failures, cancellation, buffer lifetime and async completion.
3. Pair implementation with the nearest tests/fixtures and build target. For CUDA, record the reference, model geometry, parity result and benchmark required by the contributor guide.
4. Return to the [repository traversal](../README.md) and connect this component to model load, prompt/prefill, decode, sampling and response.

## Questions to answer

- Which invariants does this component promise to its caller?
- Who owns each buffer, model state, stream, cache entry or protocol message before and after the call?
- What happens for unsupported geometry/device, missing memory, malformed input, cancellation or partial failure?
- Which regression check protects the contract, and which end-to-end quality/performance check would be needed for a numerical or speed change?

**Coverage ledger:** 10 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
