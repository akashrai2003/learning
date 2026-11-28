# Tools / Port

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 1

## Responsibility and boundaries

Developer/conversion/benchmark/diagnostic utilities in `tools/port`. Trace inputs, outputs and the engine component served by each utility.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`tools/port/extract_ggml_neon.py:L32`](../../../../OSS/basalt/tools/port/extract_ggml_neon.py#L32) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/port/extract_ggml_neon.py#L32) | Python tool/script with entry points `evaluate` (L32) — (value, rewritten): value True/False when the known macros decide it, else None with the known terms removed., `unifdef` (L58), `chunks` (L115) — Top-level pieces: (name or None, [lines]); a function runs from its signature to the '}' in column 0., `main` (L136). Trace callers, input validation and matching tests. |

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

**Coverage ledger:** 1 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
