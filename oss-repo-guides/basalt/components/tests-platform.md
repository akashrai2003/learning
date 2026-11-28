# Tests / Platform

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 12

## Responsibility and boundaries

Regression tests/fixtures in `tests/platform`. Pair each fixture and assertion with the production invariant it protects.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`tests/platform/affinity_linux_test.cpp:L23`](../../../../OSS/basalt/tests/platform/affinity_linux_test.cpp#L23) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/platform/affinity_linux_test.cpp#L23) | Regression test/support source with entry points `cpu` (L23), `DynamicCpuSet` (L25), `get` (L39), `bytes` (L41). Pair its setup/assertions with the production path. |
| [`tests/platform/compiler_test.cpp:L16`](../../../../OSS/basalt/tests/platform/compiler_test.cpp#L16) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/platform/compiler_test.cpp#L16) | Regression test/support source with entry points `check` (L16), `main` (L22), `f` (L73). Pair its setup/assertions with the production path. |
| [`tests/platform/cpu_test.cpp:L13`](../../../../OSS/basalt/tests/platform/cpu_test.cpp#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/platform/cpu_test.cpp#L13) | Regression test/support source with entry points `check` (L13), `main` (L19). Pair its setup/assertions with the production path. |
| [`tests/platform/direct_file_async.cpp:L24`](../../../../OSS/basalt/tests/platform/direct_file_async.cpp#L24) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/platform/direct_file_async.cpp#L24) | Regression test/support source with entry points `check` (L24), `FileCloser` (L25), `call_ok` (L29), `temp_path` (L36). Pair its setup/assertions with the production path. |
| [`tests/platform/file_write_test.cpp:L22`](../../../../OSS/basalt/tests/platform/file_write_test.cpp#L22) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/platform/file_write_test.cpp#L22) | Regression test/support source with entry points `check` (L22), `mode_of` (L29), `stat` (L30), `find` (L35). Pair its setup/assertions with the production path. |
| [`tests/platform/mapped_file_large_test.cpp:L14`](../../../../OSS/basalt/tests/platform/mapped_file_large_test.cpp#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/platform/mapped_file_large_test.cpp#L14) | Regression test/support source with entry points `check` (L14), `main` (L20). Pair its setup/assertions with the production path. |
| [`tests/platform/mapped_file_test.cpp:L18`](../../../../OSS/basalt/tests/platform/mapped_file_test.cpp#L18) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/platform/mapped_file_test.cpp#L18) | Regression test/support source with entry points `check` (L18), `byte_at` (L23), `main` (L27), `buf` (L37). Pair its setup/assertions with the production path. |
| [`tests/platform/memory_test.cpp:L29`](../../../../OSS/basalt/tests/platform/memory_test.cpp#L29) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/platform/memory_test.cpp#L29) | Regression test/support source with entry points `gib` (L29), `file_cache_keeps_cases` (L32), `Case` (L34), `ram_reserve_cases` (L63). Pair its setup/assertions with the production path. |
| [`tests/platform/path_utf8_test.cpp:L33`](../../../../OSS/basalt/tests/platform/path_utf8_test.cpp#L33) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/platform/path_utf8_test.cpp#L33) | Regression test/support source with entry points `check` (L33), `esc` (L39), `slashes` (L51), `tail` (L58). Pair its setup/assertions with the production path. |
| [`tests/platform/process_pipe_test.cpp:L22`](../../../../OSS/basalt/tests/platform/process_pipe_test.cpp#L22) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/platform/process_pipe_test.cpp#L22) | Regression test/support source with entry points `check` (L22), `child_echo` (L27), `read_line` (L40), `main` (L48). Pair its setup/assertions with the production path. |
| [`tests/platform/region_test.cpp:L12`](../../../../OSS/basalt/tests/platform/region_test.cpp#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/platform/region_test.cpp#L12) | Regression test/support source with entry points `check` (L12), `main` (L18). Pair its setup/assertions with the production path. |
| [`tests/platform/system_test.cpp:L18`](../../../../OSS/basalt/tests/platform/system_test.cpp#L18) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/platform/system_test.cpp#L18) | Regression test/support source with entry points `check` (L18), `main` (L24), `f` (L38). Pair its setup/assertions with the production path. |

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

**Coverage ledger:** 12 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
