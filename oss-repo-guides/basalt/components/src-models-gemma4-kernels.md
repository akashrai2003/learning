# Src / Models / Gemma4 / Kernels

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 5

## Responsibility and boundaries

Model-specific code and headers in `src/models/gemma4/kernels`. Keep architecture-specific tensor names, geometry and state in this area; shared loading/serving consumes the adapter/session contract.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/models/gemma4/kernels/attn.cu:L20`](../../../../OSS/basalt/src/models/gemma4/kernels/attn.cu#L20) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/gemma4/kernels/attn.cu#L20) | CUDA device implementation/helper with entry points `basalt::models::gemma4` (L20), `bk` (L23), `check` (L25), `std::runtime_error` (L27). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/models/gemma4/kernels/attn_mma.cu:L28`](../../../../OSS/basalt/src/models/gemma4/kernels/attn_mma.cu#L28) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/gemma4/kernels/attn_mma.cu#L28) | CUDA device implementation/helper with entry points `basalt::models::gemma4` (L28), `bk` (L31), `MmaArgs` (L36), `check` (L49). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/models/gemma4/kernels/attn_split.cuh:L12`](../../../../OSS/basalt/src/models/gemma4/kernels/attn_split.cuh#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/gemma4/kernels/attn_split.cuh#L12) | CUDA device implementation/helper with entry points `basalt::models::gemma4` (L12), `Split` (L18), `chunk_len` (L23), `chunk_bound` (L28). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/models/gemma4/kernels/glue.cu:L15`](../../../../OSS/basalt/src/models/gemma4/kernels/glue.cu#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/gemma4/kernels/glue.cu#L15) | CUDA device implementation/helper with entry points `basalt::models::gemma4` (L15), `bk` (L18), `check` (L23), `std::runtime_error` (L25). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/models/gemma4/kernels/kernels_parity.cpp:L29`](../../../../OSS/basalt/src/models/gemma4/kernels/kernels_parity.cpp#L29) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/gemma4/kernels/kernels_parity.cpp#L29) | Architecture-owned model implementation/interface with entry points `expect` (L29), `dev` (L35), `host` (L42), `h` (L43). Trace adapter, pack geometry, session state and shared engine contract. |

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

**Coverage ledger:** 5 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
