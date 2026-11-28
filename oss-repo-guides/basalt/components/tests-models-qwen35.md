# Tests / Models / Qwen35

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 5

## Responsibility and boundaries

Regression tests/fixtures in `tests/models/qwen35`. Pair each fixture and assertion with the production invariant it protects.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`tests/models/qwen35/checkpoint_round_trip.cpp:L22`](../../../../OSS/basalt/tests/models/qwen35/checkpoint_round_trip.cpp#L22) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/models/qwen35/checkpoint_round_trip.cpp#L22) | Regression test/support source with entry points `check` (L22), `greedy` (L28), `save` (L47), `bytes` (L53). Pair its setup/assertions with the production path. |
| [`tests/models/qwen35/linear_types_test.cpp:L10`](../../../../OSS/basalt/tests/models/qwen35/linear_types_test.cpp#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/models/qwen35/linear_types_test.cpp#L10) | Regression test/support source with entry points `check` (L10), `has` (L14), `main` (L17). Pair its setup/assertions with the production path. |
| [`tests/models/qwen35/prompt_split_test.cpp:L23`](../../../../OSS/basalt/tests/models/qwen35/prompt_split_test.cpp#L23) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/models/qwen35/prompt_split_test.cpp#L23) | Regression test/support source with entry points `check` (L23), `greedy` (L32), `save` (L48), `bytes` (L51). Pair its setup/assertions with the production path. |
| [`tests/models/qwen35/split_plan_test.cpp:L19`](../../../../OSS/basalt/tests/models/qwen35/split_plan_test.cpp#L19) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/models/qwen35/split_plan_test.cpp#L19) | Regression test/support source with entry points `check` (L19), `cards` (L33), `spec` (L50), `expect` (L61). Pair its setup/assertions with the production path. |
| [`tests/models/qwen35/split_test.cpp:L26`](../../../../OSS/basalt/tests/models/qwen35/split_test.cpp#L26) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/models/qwen35/split_test.cpp#L26) | Regression test/support source with entry points `check` (L26), `fnv` (L35), `Setup` (L41), `Out` (L49). Pair its setup/assertions with the production path. |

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
