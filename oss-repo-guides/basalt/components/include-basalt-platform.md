# Include / Basalt / Platform

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 11

## Responsibility and boundaries

Related repository files under `include/basalt/platform`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`include/basalt/platform/compiler.hpp:L37`](../../../../OSS/basalt/include/basalt/platform/compiler.hpp#L37) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/platform/compiler.hpp#L37) | C/C++ declaration or implementation with entry points `basalt::platform` (L37), `cpuid` (L56), `xgetbv0` (L71), `_xgetbv` (L75). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/platform/cpu.hpp:L11`](../../../../OSS/basalt/include/basalt/platform/cpu.hpp#L11) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/platform/cpu.hpp#L11) | C/C++ declaration or implementation with entry points `basalt::platform` (L11), `CpuAffinity` (L14), `CpuTopology` (L20), `detect_cpu_topology` (L31). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/platform/direct_file.hpp:L16`](../../../../OSS/basalt/include/basalt/platform/direct_file.hpp#L16) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/platform/direct_file.hpp#L16) | C/C++ declaration or implementation with entry points `basalt::platform` (L16), `Completion` (L18), `DirectFile` (L24), `open` (L38). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/platform/dynlib.hpp:L7`](../../../../OSS/basalt/include/basalt/platform/dynlib.hpp#L7) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/platform/dynlib.hpp#L7) | C/C++ declaration or implementation with entry points `basalt::platform` (L7), `DynLib` (L9), `open_nvml` (L24), `open_app` (L30). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/platform/file.hpp:L22`](../../../../OSS/basalt/include/basalt/platform/file.hpp#L22) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/platform/file.hpp#L22) | C/C++ declaration or implementation with entry points `basalt::platform` (L22), `to_wide` (L28), `to_wide_path` (L33), `to_utf8` (L36). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/platform/format_check.hpp:L1`](../../../../OSS/basalt/include/basalt/platform/format_check.hpp#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/platform/format_check.hpp#L1) | C/C++ declaration or implementation. Read callers and nearest tests to recover its full contract. |
| [`include/basalt/platform/mapped_file.hpp:L16`](../../../../OSS/basalt/include/basalt/platform/mapped_file.hpp#L16) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/platform/mapped_file.hpp#L16) | C/C++ declaration or implementation with entry points `basalt::platform` (L16), `MapOptions` (L18), `MappedFile` (L24), `open_ro` (L37). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/platform/memory.hpp:L12`](../../../../OSS/basalt/include/basalt/platform/memory.hpp#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/platform/memory.hpp#L12) | C/C++ declaration or implementation with entry points `basalt::platform` (L12), `LockResult` (L14), `lock_resident` (L25), `unlock_resident` (L28). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/platform/process.hpp:L17`](../../../../OSS/basalt/include/basalt/platform/process.hpp#L17) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/platform/process.hpp#L17) | C/C++ declaration or implementation with entry points `basalt::platform` (L17), `quote_arg` (L23), `Child` (L27), `PipedChild` (L35). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/platform/system.hpp:L13`](../../../../OSS/basalt/include/basalt/platform/system.hpp#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/platform/system.hpp#L13) | C/C++ declaration or implementation with entry points `basalt::platform` (L13), `process_id` (L16), `host_os_name` (L20), `python_interpreter` (L24). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/platform/win.hpp:L1`](../../../../OSS/basalt/include/basalt/platform/win.hpp#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/platform/win.hpp#L1) | C/C++ declaration or implementation. Read callers and nearest tests to recover its full contract. |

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

**Coverage ledger:** 11 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
