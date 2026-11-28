# Src / Program / Generate

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 4

## Responsibility and boundaries

Related repository files under `src/program/generate`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/program/generate/adapter.cpp:L37`](../../../../OSS/basalt/src/program/generate/adapter.cpp#L37) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/generate/adapter.cpp#L37) | CLI/program implementation with entry points `basalt::program::generate` (L37), `cli` (L42), `profile_key` (L45), `fatal_start_error` (L67). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/generate/configure.cpp:L15`](../../../../OSS/basalt/src/program/generate/configure.cpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/generate/configure.cpp#L15) | CLI/program implementation with entry points `basalt::program::generate` (L15), `cli` (L17), `run` (L19), `run_session_model` (L31). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/generate/run.hpp:L3`](../../../../OSS/basalt/src/program/generate/run.hpp#L3) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/generate/run.hpp#L3) | CLI/program implementation with entry points `basalt::program::generate` (L3), `run` (L5). Trace parsing, refusal/error paths and model hand-off. |
| [`src/program/generate/session_model.hpp:L6`](../../../../OSS/basalt/src/program/generate/session_model.hpp#L6) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/program/generate/session_model.hpp#L6) | CLI/program implementation with entry points `basalt::program::generate` (L6), `run_session_model` (L9). Trace parsing, refusal/error paths and model hand-off. |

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

**Coverage ledger:** 4 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
