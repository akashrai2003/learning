# Cmake

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 5

## Responsibility and boundaries

Related repository files under `cmake`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`cmake/arm64.cmake:L1`](../../../../OSS/basalt/cmake/arm64.cmake#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/cmake/arm64.cmake#L1) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`cmake/git_stamp.cmake:L1`](../../../../OSS/basalt/cmake/git_stamp.cmake#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/cmake/git_stamp.cmake#L1) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`cmake/models.cmake:L1`](../../../../OSS/basalt/cmake/models.cmake#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/cmake/models.cmake#L1) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`cmake/platform.cmake:L1`](../../../../OSS/basalt/cmake/platform.cmake#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/cmake/platform.cmake#L1) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`cmake/target_arch.cmake:L1`](../../../../OSS/basalt/cmake/target_arch.cmake#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/cmake/target_arch.cmake#L1) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |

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
