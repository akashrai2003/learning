# Serve / Models

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 8

## Responsibility and boundaries

Python server subsystem in `serve/models`. Trace request parsing, service/model state, engine protocol, stream/cancel behavior and API errors.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`serve/models/__init__.py:L8`](../../../../OSS/basalt/serve/models/__init__.py#L8) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/models/__init__.py#L8) | Python server implementation with entry points `Dialect` (L8), `dialect_for` (L67) — The dialect of a model file's architecture; None (no file: the mock engine) is the plain chat-template one., `template_kwargs` (L27) — The frontend's template kwargs as this model's template names them: `preserve_reasoning` (keep earlier, `effort_level` (L36) — The frontend's reasoning level (low, medium, high, max or a number) as this model's template takes it.. Trace callers, input valid… |
| [`serve/models/deepseek41.py:L37`](../../../../OSS/basalt/serve/models/deepseek41.py#L37) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/models/deepseek41.py#L37) | Python server implementation with entry points `DeepseekTemplate` (L37) — Renders messages with DeepSeek's encoder, taking the same keyword arguments as the Jinja template., `_value` (L62), `DeepseekParser` (L71) — Incremental parser of the model's text. `state` is "reasoning", "content" or "call"; text is held back, `DeepSeek41` (L237). Trace callers, input validation and matching tests. |
| [`serve/models/deepseek41_encoding.py:L78`](../../../../OSS/basalt/serve/models/deepseek41_encoding.py#L78) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/models/deepseek41_encoding.py#L78) | Python server implementation with entry points `to_json` (L78) — Serialize a value to JSON string., `tools_from_openai_format` (L86) — Extract function definitions with namespace-qualified names., `_split_tool_name` (L103) — Split a qualified name and validate any explicit namespace., `_tool_name_for_encoding` (L119). Trace callers, input validation and matching tests. |
| [`serve/models/ernie55.py:L53`](../../../../OSS/basalt/serve/models/ernie55.py#L53) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/models/ernie55.py#L53) | Python server implementation with entry points `_json` (L53), `_content_text` (L57), `Ernie55Template` (L69) — Renders conversations in ERNIE 5.5's chat protocol without Jinja, matching `encoding_ernie.py`., `Ernie55Parser` (L192) — Incremental parser of ERNIE 5.5 assistant output.. Trace callers, input validation and matching tests. |
| [`serve/models/gemma4.py:L41`](../../../../OSS/basalt/serve/models/gemma4.py#L41) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/models/gemma4.py#L41) | Python server implementation with entry points `_colon` (L41) — The index of the `:` ending the bare key at `s[i:]`, or None while it may still arrive; a key holds none of th, `_value` (L52) — (value, end) of the value written at `s[i:]`, or None while the text may still grow into one. A bare value end, `Gemma4Parser` (L120) — Incremental parser of the model's text. `state` is "reasoning", "content" or "call"; text is held back while i, `_Renderer` (L356) — The model's tem… |
| [`serve/models/hy4flash.py:L22`](../../../../OSS/basalt/serve/models/hy4flash.py#L22) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/models/hy4flash.py#L22) | Python server implementation with entry points `suffix_of` (L22) — The token suffix a template names (its HYTK variable)., `Tags` (L30) — The template's special tokens for one suffix., `Hy4Parser` (L49) — Incremental parser of the model's text. `state` is "reasoning", "content" or "call"; text is held back while, `Hy4Flash` (L251). Trace callers, input validation and matching tests. |
| [`serve/models/inkling2.py:L35`](../../../../OSS/basalt/serve/models/inkling2.py#L35) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/models/inkling2.py#L35) | Python server implementation with entry points `_Blocks` (L35) — The block structure of the model's text. `state` is "between" (a block may open), "reasoning", "content",, `_open_tag` (L290) — (match, None) when `rest` starts with the tag; (None, MORE) while it may still arrive; (None, NO)., `_skip` (L300) — `pos` moved past the whitespace there., `parse_xml` (L305) — The calls written at the start of `s` (which begins with an opener): ("call", [(name, params)], consumed),… |
| [`serve/models/qwen.py:L10`](../../../../OSS/basalt/serve/models/qwen.py#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/serve/models/qwen.py#L10) | Python server implementation with entry points `Qwen` (L10), `template` (L22), `parser` (L25), `literal_tags` (L28). Trace callers, input validation and matching tests. |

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

**Coverage ledger:** 8 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
