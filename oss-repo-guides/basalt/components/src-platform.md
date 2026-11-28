# Src / Platform

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 10

## Responsibility and boundaries

Related repository files under `src/platform`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/platform/affinity_linux.hpp:L11`](../../../../OSS/basalt/src/platform/affinity_linux.hpp#L11) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/platform/affinity_linux.hpp#L11) | C/C++ declaration or implementation with entry points `basalt::platform::detail` (L11), `LinuxCpuSet` (L15), `get_thread_affinity` (L30), `current` (L32). Read callers and nearest tests to recover its full contract. |
| [`src/platform/basalt.exe.manifest:L4`](../../../../OSS/basalt/src/platform/basalt.exe.manifest#L4) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/platform/basalt.exe.manifest#L4) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |
| [`src/platform/cpu.cpp:L27`](../../../../OSS/basalt/src/platform/cpu.cpp#L27) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/platform/cpu.cpp#L27) | C/C++ declaration or implementation with entry points `basalt::platform` (L27), `arm_cpu_name` (L29), `Part` (L30), `in` (L52). Read callers and nearest tests to recover its full contract. |
| [`src/platform/direct_file.cpp:L25`](../../../../OSS/basalt/src/platform/direct_file.cpp#L25) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/platform/direct_file.cpp#L25) | C/C++ declaration or implementation with entry points `basalt::platform` (L25), `now_us` (L27), `DirectFile::alloc_aligned` (L32), `VirtualAlloc` (L36). Read callers and nearest tests to recover its full contract. |
| [`src/platform/dynlib.cpp:L17`](../../../../OSS/basalt/src/platform/dynlib.cpp#L17) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/platform/dynlib.cpp#L17) | C/C++ declaration or implementation with entry points `basalt::platform` (L17), `load_nvsmi` (L24), `DynLib::open_nvml` (L39), `DynLib::open_app` (L49). Read callers and nearest tests to recover its full contract. |
| [`src/platform/file.cpp:L28`](../../../../OSS/basalt/src/platform/file.cpp#L28) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/platform/file.cpp#L28) | C/C++ declaration or implementation with entry points `basalt::platform` (L28), `to_wide` (L33), `w` (L39), `to_wide_path` (L45). Read callers and nearest tests to recover its full contract. |
| [`src/platform/mapped_file.cpp:L14`](../../../../OSS/basalt/src/platform/mapped_file.cpp#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/platform/mapped_file.cpp#L14) | C/C++ declaration or implementation with entry points `basalt::platform` (L14), `MappedFile::open_ro` (L19), `fail` (L31), `MappedFile::reset` (L59). Read callers and nearest tests to recover its full contract. |
| [`src/platform/memory.cpp:L33`](../../../../OSS/basalt/src/platform/memory.cpp#L33) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/platform/memory.cpp#L33) | C/C++ declaration or implementation with entry points `basalt::platform` (L33), `enable_privilege` (L39), `lock_resident` (L53), `unlock_resident` (L125). Read callers and nearest tests to recover its full contract. |
| [`src/platform/process.cpp:L31`](../../../../OSS/basalt/src/platform/process.cpp#L31) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/platform/process.cpp#L31) | C/C++ declaration or implementation with entry points `basalt::platform` (L31), `quote_arg` (L33), `command_line` (L55), `start` (L71). Read callers and nearest tests to recover its full contract. |
| [`src/platform/system.cpp:L26`](../../../../OSS/basalt/src/platform/system.cpp#L26) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/platform/system.cpp#L26) | C/C++ declaration or implementation with entry points `basalt::platform` (L26), `shell_quote` (L30), `quote_arg` (L32), `capture_output` (L45). Read callers and nearest tests to recover its full contract. |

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

**Coverage ledger:** 10 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
