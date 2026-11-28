# Tests / Prefill

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 3

## Responsibility and boundaries

Regression tests/fixtures in `tests/prefill`. Pair each fixture and assertion with the production invariant it protects.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`tests/prefill/chunk_plan_test.cpp:L16`](../../../../OSS/basalt/tests/prefill/chunk_plan_test.cpp#L16) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/prefill/chunk_plan_test.cpp#L16) | Regression test/support source with entry points `main` (L16), `split_draft_room` (L20), `deep` (L26). Pair its setup/assertions with the production path. |
| [`tests/prefill/peer_share_parity.cu:L25`](../../../../OSS/basalt/tests/prefill/peer_share_parity.cu#L25) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/prefill/peer_share_parity.cu#L25) | Regression test/support source with entry points `mmq` (L25), `ck` (L30), `Geo` (L34), `make_blob` (L46). Pair its setup/assertions with the production path. |
| [`tests/prefill/peer_take_test.cpp:L18`](../../../../OSS/basalt/tests/prefill/peer_take_test.cpp#L18) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/prefill/peer_take_test.cpp#L18) | Regression test/support source with entry points `main` (L18), `rows` (L37). Pair its setup/assertions with the production path. |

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

**Coverage ledger:** 3 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
