# Src / Models / Ernie55 / Kernels

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 8

## Responsibility and boundaries

Model-specific code and headers in `src/models/ernie55/kernels`. Keep architecture-specific tensor names, geometry and state in this area; shared loading/serving consumes the adapter/session contract.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/models/ernie55/kernels/dspark.cu:L17`](../../../../OSS/basalt/src/models/ernie55/kernels/dspark.cu#L17) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/ernie55/kernels/dspark.cu#L17) | CUDA device implementation/helper with entry points `basalt::models::ernie55` (L17), `warp_sum` (L24), `warp_argmax` (L30), `rotate_pair` (L42). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/models/ernie55/kernels/dspark_parity.cpp:L19`](../../../../OSS/basalt/src/models/ernie55/kernels/dspark_parity.cpp#L19) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/ernie55/kernels/dspark_parity.cpp#L19) | Architecture-owned model implementation/interface with entry points `check_err` (L19), `test_mhc_stream_mean` (L28), `rng` (L29), `dist` (L30). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/ernie55/kernels/hca.cu:L23`](../../../../OSS/basalt/src/models/ernie55/kernels/hca.cu#L23) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/ernie55/kernels/hca.cu#L23) | CUDA device implementation/helper with entry points `basalt::models::ernie55` (L23), `bk` (L26), `warp_sum` (L32), `warp_max` (L38). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/models/ernie55/kernels/kernels_parity.cpp:L45`](../../../../OSS/basalt/src/models/ernie55/kernels/kernels_parity.cpp#L45) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/ernie55/kernels/kernels_parity.cpp#L45) | Architecture-owned model implementation/interface with entry points `DevBuf` (L45), `upload` (L56), `download` (L58), `zero` (L61). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/ernie55/kernels/mla_dsa.cu:L21`](../../../../OSS/basalt/src/models/ernie55/kernels/mla_dsa.cu#L21) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/ernie55/kernels/mla_dsa.cu#L21) | CUDA device implementation/helper with entry points `basalt::models::ernie55` (L21), `warp_sum` (L32), `warp_max` (L38), `rotate_pair` (L44). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/models/ernie55/kernels/moe_dec.cu:L13`](../../../../OSS/basalt/src/models/ernie55/kernels/moe_dec.cu#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/ernie55/kernels/moe_dec.cu#L13) | CUDA device implementation/helper with entry points `basalt::models::ernie55` (L13), `bk` (L16), `check` (L18), `__launch_bounds__` (L28). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/models/ernie55/kernels/ops.cu:L21`](../../../../OSS/basalt/src/models/ernie55/kernels/ops.cu#L21) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/ernie55/kernels/ops.cu#L21) | CUDA device implementation/helper with entry points `basalt::models::ernie55` (L21), `yarn_corr_dim` (L27), `std::log` (L28), `make_rope_table` (L33). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/models/ernie55/kernels/q8x.cu:L18`](../../../../OSS/basalt/src/models/ernie55/kernels/q8x.cu#L18) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/ernie55/kernels/q8x.cu#L18) | CUDA device implementation/helper with entry points `basalt::models::ernie55` (L18), `bk` (L21), `Q80B` (L23), `Q81B` (L27). Trace its caller, layout, launch geometry, parity reference and benchmark. |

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

**Coverage ledger:** 8 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
