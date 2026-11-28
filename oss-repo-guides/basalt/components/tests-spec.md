# Tests / Spec

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 3

## Responsibility and boundaries

Regression tests/fixtures in `tests/spec`. Pair each fixture and assertion with the production invariant it protects.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`tests/spec/controller_test.cpp:L10`](../../../../OSS/basalt/tests/spec/controller_test.cpp#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/spec/controller_test.cpp#L10) | Regression test/support source with entry points `check` (L10), `name` (L13), `main` (L16), `c2` (L40). Pair its setup/assertions with the production path. |
| [`tests/spec/draft_policy_test.cpp:L29`](../../../../OSS/basalt/tests/spec/draft_policy_test.cpp#L29) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/spec/draft_policy_test.cpp#L29) | Regression test/support source with entry points `check` (L29), `cost` (L33), `ds_cost` (L34), `run` (L37). Pair its setup/assertions with the production path. |
| [`tests/spec/suffix_drafter_test.cpp:L27`](../../../../OSS/basalt/tests/spec/suffix_drafter_test.cpp#L27) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/spec/suffix_drafter_test.cpp#L27) | Regression test/support source with entry points `check` (L27), `read_ids` (L31), `f` (L32), `text` (L33). Pair its setup/assertions with the production path. |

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
