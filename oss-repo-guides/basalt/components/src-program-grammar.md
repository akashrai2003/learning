# Src / Program / Grammar

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 7

## Responsibility and boundaries

Related repository files under `src/program/grammar`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/program/grammar/grammar.cpp:L14`](../../../../OSS/basalt/src/program/grammar/grammar.cpp#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/grammar/grammar.cpp#L14) | CLI/program implementation with entry points `basalt::program::grammar` (L14), `is_digit` (L20), `is_word` (L21), `end_of_seq` (L22). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/grammar/guard.cpp:L13`](../../../../OSS/basalt/src/program/grammar/guard.cpp#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/grammar/guard.cpp#L13) | CLI/program implementation with entry points `basalt::program::grammar` (L13), `char_to_byte` (L22), `set_reply_form` (L39), `reply_form` (L40). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/grammar/json_schema.cpp:L9`](../../../../OSS/basalt/src/program/grammar/json_schema.cpp#L9) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/grammar/json_schema.cpp#L9) | CLI/program implementation with entry points `basalt::program::grammar` (L9), `split` (L15), `Builder` (L28), `std::runtime_error` (L37). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/grammar/json_value.hpp:L15`](../../../../OSS/basalt/src/program/grammar/json_value.hpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/grammar/json_value.hpp#L15) | CLI/program implementation with entry points `basalt::program::grammar` (L15), `JsonValue` (L17), `Type` (L18), `is` (L25). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/grammar/schema.cpp:L13`](../../../../OSS/basalt/src/program/grammar/schema.cpp#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/grammar/schema.cpp#L13) | CLI/program implementation with entry points `basalt::program::grammar` (L13), `literal` (L19), `join` (L21), `read_json` (L27). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/grammar/schema_convert.cpp:L15`](../../../../OSS/basalt/src/program/grammar/schema_convert.cpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/grammar/schema_convert.cpp#L15) | CLI/program implementation with entry points `basalt::program::grammar` (L15), `join` (L19), `repeat` (L28), `split` (L34). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/grammar/schema_internal.hpp:L15`](../../../../OSS/basalt/src/program/grammar/schema_internal.hpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/grammar/schema_internal.hpp#L15) | CLI/program implementation with entry points `basalt::program::grammar` (L15), `SchemaNode` (L17), `SchemaProperty` (L20), `Kind` (L27). Trace parsing, refusal/error paths and model hand-off. |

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

**Coverage ledger:** 7 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
