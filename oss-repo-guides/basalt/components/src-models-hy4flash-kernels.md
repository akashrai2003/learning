# Src / Models / Hy4Flash / Kernels

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 4

## Responsibility and boundaries

Model-specific code and headers in `src/models/hy4flash/kernels`. Keep architecture-specific tensor names, geometry and state in this area; shared loading/serving consumes the adapter/session contract.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/models/hy4flash/kernels/indexer.cu:L11`](../../../../OSS/basalt/src/models/hy4flash/kernels/indexer.cu#L11) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/hy4flash/kernels/indexer.cu#L11) | CUDA device implementation/helper with entry points `basalt::models::hy4flash` (L11), `warp_sum` (L14), `rot_pair` (L21), `axis_pos` (L32). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/models/hy4flash/kernels/kernels_parity.cpp:L26`](../../../../OSS/basalt/src/models/hy4flash/kernels/kernels_parity.cpp#L26) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/hy4flash/kernels/kernels_parity.cpp#L26) | Architecture-owned model implementation/interface with entry points `bk` (L26), `rng` (L30), `randn` (L31), `d` (L32). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/hy4flash/kernels/mla.cu:L16`](../../../../OSS/basalt/src/models/hy4flash/kernels/mla.cu#L16) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/hy4flash/kernels/mla.cu#L16) | CUDA device implementation/helper with entry points `basalt::models::hy4flash` (L16), `mqa` (L22), `warp_sum` (L24), `warp_max` (L30). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/models/hy4flash/kernels/ops.cu:L14`](../../../../OSS/basalt/src/models/hy4flash/kernels/ops.cu#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/hy4flash/kernels/ops.cu#L14) | CUDA device implementation/helper with entry points `basalt::models::hy4flash` (L14), `bk` (L16), `warp_sum` (L18), `block_sum` (L26). Trace its caller, layout, launch geometry, parity reference and benchmark. |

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
