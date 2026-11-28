# Src / Prefill

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 7

## Responsibility and boundaries

Related repository files under `src/prefill`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/prefill/fp4_dense.cu:L32`](../../../../OSS/basalt/src/prefill/fp4_dense.cu#L32) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/fp4_dense.cu#L32) | CUDA device implementation/helper with entry points `basalt::prefill::fp4_dense` (L32), `ck` (L47), `smem_addr` (L56), `mbar_init` (L58). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/fp8_gemm.cu:L33`](../../../../OSS/basalt/src/prefill/fp8_gemm.cu#L33) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/fp8_gemm.cu#L33) | CUDA device implementation/helper with entry points `basalt::prefill::fp8` (L33), `ck` (L51), `alignas` (L62), `Seg` (L68). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/moe_fp4.cu:L18`](../../../../OSS/basalt/src/prefill/moe_fp4.cu#L18) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/moe_fp4.cu#L18) | CUDA device implementation/helper with entry points `basalt::prefill::fp4` (L18), `stages` (L32), `smem_bytes` (L33), `ck` (L36). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/moe_mmq.cu:L13`](../../../../OSS/basalt/src/prefill/moe_mmq.cu#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/moe_mmq.cu#L13) | CUDA device implementation/helper with entry points `basalt::prefill::mmq` (L13), `ck` (L16), `pad512` (L23), `copy16_kernel` (L26). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/moe_mxfp8.cu:L13`](../../../../OSS/basalt/src/prefill/moe_mxfp8.cu#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/moe_mxfp8.cu#L13) | CUDA device implementation/helper with entry points `basalt::prefill::mxfp8` (L13), `ck` (L31), `scale_off` (L39), `smem_addr` (L41). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/prefill/peer_share.cpp:L32`](../../../../OSS/basalt/src/prefill/peer_share.cpp#L32) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/peer_share.cpp#L32) | C/C++ declaration or implementation with entry points `basalt::prefill` (L32), `max_launches` (L39), `cut_groups` (L45), `PeerShare::Impl` (L55). Read callers and nearest tests to recover its full contract. |
| [`src/prefill/q8_gemm.cu:L18`](../../../../OSS/basalt/src/prefill/q8_gemm.cu#L18) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/prefill/q8_gemm.cu#L18) | CUDA device implementation/helper with entry points `basalt::prefill::q8` (L18), `smem_bytes` (L25), `ck` (L29), `alignas` (L37). Trace its caller, layout, launch geometry, parity reference and benchmark. |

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
