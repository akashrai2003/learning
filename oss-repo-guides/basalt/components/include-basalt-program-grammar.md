# Include / Basalt / Program / Grammar

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 5

## Responsibility and boundaries

Related repository files under `include/basalt/program/grammar`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`include/basalt/program/grammar/grammar.hpp:L24`](../../../../OSS/basalt/include/basalt/program/grammar/grammar.hpp#L24) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/program/grammar/grammar.hpp#L24) | C/C++ declaration or implementation with entry points `basalt::program::grammar` (L24), `ElemType` (L29), `Element` (L30), `ParseOptions` (L39). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/program/grammar/guard.hpp:L21`](../../../../OSS/basalt/include/basalt/program/grammar/guard.hpp#L21) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/program/grammar/guard.hpp#L21) | C/C++ declaration or implementation with entry points `basalt::program::grammar` (L21), `PackVocab` (L23), `vocab_from_pack` (L36), `Redraw` (L45). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/program/grammar/reply_form.hpp:L6`](../../../../OSS/basalt/include/basalt/program/grammar/reply_form.hpp#L6) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/program/grammar/reply_form.hpp#L6) | C/C++ declaration or implementation with entry points `basalt::program::grammar` (L6), `ReplyForm` (L14), `set_reply_form` (L20), `reply_form` (L21). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/program/grammar/schema.hpp:L23`](../../../../OSS/basalt/include/basalt/program/grammar/schema.hpp#L23) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/program/grammar/schema.hpp#L23) | C/C++ declaration or implementation with entry points `basalt::program::grammar` (L23), `json_schema_to_gbnf` (L26), `ToolGrammarOptions` (L28), `tool_call_gbnf` (L36). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/program/grammar/tool_form.hpp:L6`](../../../../OSS/basalt/include/basalt/program/grammar/tool_form.hpp#L6) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/program/grammar/tool_form.hpp#L6) | C/C++ declaration or implementation with entry points `basalt::program::grammar` (L6), `ToolForm` (L8), `set_tool_form` (L24), `tool_form` (L25). Read callers and nearest tests to recover its full contract. |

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

**Coverage ledger:** 5 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
