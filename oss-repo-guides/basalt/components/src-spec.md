# Src / Spec

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 3

## Responsibility and boundaries

Related repository files under `src/spec`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/spec/controller.cpp:L6`](../../../../OSS/basalt/src/spec/controller.cpp#L6) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/spec/controller.cpp#L6) | C/C++ declaration or implementation with entry points `basalt::spec` (L6), `CostModel::step_ms` (L8), `Controller::expected` (L27), `Controller::choose` (L36). Read callers and nearest tests to recover its full contract. |
| [`src/spec/draft_policy.cpp:L6`](../../../../OSS/basalt/src/spec/draft_policy.cpp#L6) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/spec/draft_policy.cpp#L6) | C/C++ declaration or implementation with entry points `basalt::spec` (L6), `DraftPolicy::bucket` (L44), `DraftPolicy::unmeasured` (L49), `DraftPolicy::chance_bin` (L51). Read callers and nearest tests to recover its full contract. |
| [`src/spec/suffix_drafter.cpp:L7`](../../../../OSS/basalt/src/spec/suffix_drafter.cpp#L7) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/spec/suffix_drafter.cpp#L7) | C/C++ declaration or implementation with entry points `basalt::spec` (L7), `mix` (L10), `SuffixDrafter::reset` (L28), `SuffixDrafter::grow` (L36). Read callers and nearest tests to recover its full contract. |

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
