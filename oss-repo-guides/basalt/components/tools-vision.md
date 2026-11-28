# Tools / Vision

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 2

## Responsibility and boundaries

Developer/conversion/benchmark/diagnostic utilities in `tools/vision`. Trace inputs, outputs and the engine component served by each utility.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`tools/vision/CMakeLists.txt:L1`](../../../../OSS/basalt/tools/vision/CMakeLists.txt#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/vision/CMakeLists.txt#L1) | Build configuration: find the targets, model gates, flags and sources it selects. |
| [`tools/vision/vision.cpp:L48`](../../../../OSS/basalt/tools/vision/vision.cpp#L48) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tools/vision/vision.cpp#L48) | Developer/conversion/benchmark/diagnostic utility with entry points `parse_enc` (L48), `main` (L67), `group` (L187), `f` (L202). Identify its inputs and generated/observed outputs. |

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

**Coverage ledger:** 2 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
