# Tests / Model

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 7

## Responsibility and boundaries

Regression tests/fixtures in `tests/model`. Pair each fixture and assertion with the production invariant it protects.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`tests/model/adapter_builtin_test.cpp:L15`](../../../../OSS/basalt/tests/model/adapter_builtin_test.cpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/model/adapter_builtin_test.cpp#L15) | Regression test/support source with entry points `main` (L15), `args` (L89). Pair its setup/assertions with the production path. |
| [`tests/model/adapter_registry_test.cpp:L12`](../../../../OSS/basalt/tests/model/adapter_registry_test.cpp#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/model/adapter_registry_test.cpp#L12) | Regression test/support source with entry points `check` (L12), `main` (L18), `g` (L41). Pair its setup/assertions with the production path. |
| [`tests/model/batch_graph_memory_test.cu:L11`](../../../../OSS/basalt/tests/model/batch_graph_memory_test.cu#L11) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/model/batch_graph_memory_test.cu#L11) | Regression test/support source with entry points `check` (L11), `touch` (L18), `Fake` (L20), `decode_window` (L23). Pair its setup/assertions with the production path. |
| [`tests/model/batch_window_test.cpp:L11`](../../../../OSS/basalt/tests/model/batch_window_test.cpp#L11) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/model/batch_window_test.cpp#L11) | Regression test/support source with entry points `check` (L11), `main` (L17), `bk` (L20), `lru` (L46). Pair its setup/assertions with the production path. |
| [`tests/model/gpu_check_test.cpp:L22`](../../../../OSS/basalt/tests/model/gpu_check_test.cpp#L22) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/model/gpu_check_test.cpp#L22) | Regression test/support source with entry points `make` (L22), `main` (L33). Pair its setup/assertions with the production path. |
| [`tests/model/meta_adapters.hpp:L12`](../../../../OSS/basalt/tests/model/meta_adapters.hpp#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/model/meta_adapters.hpp#L12) | Regression test/support source with entry points `basalt::test` (L12), `MetaAdapter` (L14), `arch` (L19), `validate` (L20). Pair its setup/assertions with the production path. |
| [`tests/model/multi_gpu_test.cpp:L32`](../../../../OSS/basalt/tests/model/multi_gpu_test.cpp#L32) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/model/multi_gpu_test.cpp#L32) | Regression test/support source with entry points `two` (L32), `near` (L52), `FakePeer` (L55), `peer_card` (L61). Pair its setup/assertions with the production path. |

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

**Coverage ledger:** 7 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
