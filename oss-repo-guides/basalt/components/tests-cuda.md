# Tests / CUDA

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 4

## Responsibility and boundaries

Regression tests/fixtures in `tests/cuda`. Pair each fixture and assertion with the production invariant it protects.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`tests/cuda/prefill_cpu_share_test.cpp:L34`](../../../../OSS/basalt/tests/cuda/prefill_cpu_share_test.cpp#L34) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/cuda/prefill_cpu_share_test.cpp#L34) | Regression test/support source with entry points `mmq` (L34), `ck` (L38), `Dev` (L42), `as` (L48). Pair its setup/assertions with the production path. |
| [`tests/cuda/prefill_mmq_iq1s_test.cpp:L23`](../../../../OSS/basalt/tests/cuda/prefill_mmq_iq1s_test.cpp#L23) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/cuda/prefill_mmq_iq1s_test.cpp#L23) | Regression test/support source with entry points `mmq` (L23), `kg` (L24), `ck` (L26), `Dev` (L30). Pair its setup/assertions with the production path. |
| [`tests/cuda/prefill_mmq_mxfp4_test.cpp:L37`](../../../../OSS/basalt/tests/cuda/prefill_mmq_mxfp4_test.cpp#L37) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/cuda/prefill_mmq_mxfp4_test.cpp#L37) | Regression test/support source with entry points `mmq` (L37), `Gate` (L44), `name` (L51), `ck` (L54). Pair its setup/assertions with the production path. |
| [`tests/cuda/prefill_mmq_nvfp4_test.cpp:L38`](../../../../OSS/basalt/tests/cuda/prefill_mmq_nvfp4_test.cpp#L38) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/cuda/prefill_mmq_nvfp4_test.cpp#L38) | Regression test/support source with entry points `mmq` (L38), `ck` (L44), `Dev` (L48), `as` (L54). Pair its setup/assertions with the production path. |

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
