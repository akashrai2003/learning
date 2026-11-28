# Include / Basalt / Prefill

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 9

## Responsibility and boundaries

Related repository files under `include/basalt/prefill`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`include/basalt/prefill/chunk_plan.hpp:L10`](../../../../OSS/basalt/include/basalt/prefill/chunk_plan.hpp#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/prefill/chunk_plan.hpp#L10) | C/C++ declaration or implementation with entry points `basalt::prefill` (L10), `split_draft_room` (L15), `grid_chunk` (L22), `std::min` (L24). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/prefill/cpu_split.hpp:L8`](../../../../OSS/basalt/include/basalt/prefill/cpu_split.hpp#L8) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/prefill/cpu_split.hpp#L8) | C/C++ declaration or implementation with entry points `basalt::prefill` (L8), `CpuBusRates` (L12), `cpu_take` (L21). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/prefill/fp4_dense.hpp:L22`](../../../../OSS/basalt/include/basalt/prefill/fp4_dense.hpp#L22) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/prefill/fp4_dense.hpp#L22) | C/C++ declaration or implementation with entry points `basalt::prefill::fp4_dense` (L22), `act_bytes` (L26), `quantize` (L30), `quantize_amax` (L34). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/prefill/fp8_gemm.hpp:L10`](../../../../OSS/basalt/include/basalt/prefill/fp8_gemm.hpp#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/prefill/fp8_gemm.hpp#L10) | C/C++ declaration or implementation with entry points `basalt::prefill::fp8` (L10), `act_bytes` (L14), `act_scales` (L16), `quantize` (L19). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/prefill/moe_fp4.hpp:L11`](../../../../OSS/basalt/include/basalt/prefill/moe_fp4.hpp#L11) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/prefill/moe_fp4.hpp#L11) | C/C++ declaration or implementation with entry points `basalt::prefill::fp4` (L11), `a4_bytes` (L18), `scale_count` (L20), `plan` (L24). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/prefill/moe_mmq.hpp:L11`](../../../../OSS/basalt/include/basalt/prefill/moe_mmq.hpp#L11) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/prefill/moe_mmq.hpp#L11) | C/C++ declaration or implementation with entry points `basalt::prefill::mmq` (L11), `built` (L14), `supported` (L16), `fits` (L20). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/prefill/moe_mxfp8.hpp:L10`](../../../../OSS/basalt/include/basalt/prefill/moe_mxfp8.hpp#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/prefill/moe_mxfp8.hpp#L10) | C/C++ declaration or implementation with entry points `basalt::prefill::mxfp8` (L10), `act_bytes` (L16), `plan_blocks` (L19), `max_blocks` (L20). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/prefill/peer_share.hpp:L19`](../../../../OSS/basalt/include/basalt/prefill/peer_share.hpp#L19) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/prefill/peer_share.hpp#L19) | C/C++ declaration or implementation with entry points `basalt::prefill` (L19), `PeerShare` (L21), `Dims` (L25), `peer_bytes` (L38). Read callers and nearest tests to recover its full contract. |
| [`include/basalt/prefill/q8_gemm.hpp:L12`](../../../../OSS/basalt/include/basalt/prefill/q8_gemm.hpp#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/prefill/q8_gemm.hpp#L12) | C/C++ declaration or implementation with entry points `basalt::prefill::q8` (L12), `act_scale_ld` (L15), `scale_plane_ld` (L18), `act_bytes` (L22). Read callers and nearest tests to recover its full contract. |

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
