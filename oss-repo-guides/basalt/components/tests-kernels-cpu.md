# Tests / Kernels / CPU

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 9

## Responsibility and boundaries

Regression tests/fixtures in `tests/kernels/cpu`. Pair each fixture and assertion with the production invariant it protects.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`tests/kernels/cpu/avx_bench.cpp:L34`](../../../../OSS/basalt/tests/kernels/cpu/avx_bench.cpp#L34) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/kernels/cpu/avx_bench.cpp#L34) | Regression test/support source with entry points `cpu` (L34), `Op` (L41), `fill` (L51), `rng` (L52). Pair its setup/assertions with the production path. |
| [`tests/kernels/cpu/cpu_quota_test.cpp:L12`](../../../../OSS/basalt/tests/kernels/cpu/cpu_quota_test.cpp#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/kernels/cpu/cpu_quota_test.cpp#L12) | Regression test/support source with entry points `fs` (L12), `require` (L16), `main` (L23), `cgroup_cpu_quota` (L34). Pair its setup/assertions with the production path. |
| [`tests/kernels/cpu/iq_avx2_test.cpp:L37`](../../../../OSS/basalt/tests/kernels/cpu/iq_avx2_test.cpp#L37) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/kernels/cpu/iq_avx2_test.cpp#L37) | Regression test/support source with entry points `cpu` (L37), `fill` (L44), `rng` (L45), `Stats` (L57). Pair its setup/assertions with the production path. |
| [`tests/kernels/cpu/iq_avx512_test.cpp:L34`](../../../../OSS/basalt/tests/kernels/cpu/iq_avx512_test.cpp#L34) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/kernels/cpu/iq_avx512_test.cpp#L34) | Regression test/support source with entry points `cpu` (L34), `Frozen` (L40), `fill` (L52), `rng` (L53). Pair its setup/assertions with the production path. |
| [`tests/kernels/cpu/mxfp8_cpu_rows_test.cpp:L23`](../../../../OSS/basalt/tests/kernels/cpu/mxfp8_cpu_rows_test.cpp#L23) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/kernels/cpu/mxfp8_cpu_rows_test.cpp#L23) | Regression test/support source with entry points `cpu` (L23), `Isa` (L27), `fill` (L40), `same` (L63). Pair its setup/assertions with the production path. |
| [`tests/kernels/cpu/nvfp4_cpu_rows_test.cpp:L15`](../../../../OSS/basalt/tests/kernels/cpu/nvfp4_cpu_rows_test.cpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/kernels/cpu/nvfp4_cpu_rows_test.cpp#L15) | Regression test/support source with entry points `cpu` (L15), `Mode` (L18), `mode_name` (L20), `run_mode` (L31). Pair its setup/assertions with the production path. |
| [`tests/kernels/cpu/pool_native_test.cpp:L29`](../../../../OSS/basalt/tests/kernels/cpu/pool_native_test.cpp#L29) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/kernels/cpu/pool_native_test.cpp#L29) | Regression test/support source with entry points `cpu` (L29), `fill_nvfp4_blob` (L37), `rng` (L38), `nd` (L39). Pair its setup/assertions with the production path. |
| [`tests/kernels/cpu/pool_stress.cpp:L34`](../../../../OSS/basalt/tests/kernels/cpu/pool_stress.cpp#L34) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/kernels/cpu/pool_stress.cpp#L34) | Regression test/support source with entry points `cpu` (L34), `main` (L38), `out` (L46), `blobs` (L48). Pair its setup/assertions with the production path. |
| [`tests/kernels/cpu/router_dot_parity.cpp:L19`](../../../../OSS/basalt/tests/kernels/cpu/router_dot_parity.cpp#L19) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/tests/kernels/cpu/router_dot_parity.cpp#L19) | Regression test/support source with entry points `cpu` (L19), `main` (L21), `rng` (L23), `nd` (L24). Pair its setup/assertions with the production path. |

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

**Coverage ledger:** 9 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
