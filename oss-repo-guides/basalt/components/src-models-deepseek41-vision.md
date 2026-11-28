# Src / Models / Deepseek41 / Vision

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 5

## Responsibility and boundaries

Model-specific code and headers in `src/models/deepseek41/vision`. Keep architecture-specific tensor names, geometry and state in this area; shared loading/serving consumes the adapter/session contract.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/models/deepseek41/vision/encoder.cu:L16`](../../../../OSS/basalt/src/models/deepseek41/vision/encoder.cu#L16) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/deepseek41/vision/encoder.cu#L16) | CUDA device implementation/helper with entry points `basalt::models::deepseek41` (L16), `k_rmsnorm` (L22), `k_qkv` (L42), `k_softmax` (L64). Trace its caller, layout, launch geometry, parity reference and benchmark. |
| [`src/models/deepseek41/vision/parity.cpp:L14`](../../../../OSS/basalt/src/models/deepseek41/vision/parity.cpp#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/deepseek41/vision/parity.cpp#L14) | Architecture-owned model implementation/interface with entry points `main` (L14), `f` (L22), `bytes` (L23), `o` (L41). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/deepseek41/vision/plan.cpp:L9`](../../../../OSS/basalt/src/models/deepseek41/vision/plan.cpp#L9) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/deepseek41/vision/plan.cpp#L9) | Architecture-owned model implementation/interface with entry points `basalt::models::deepseek41` (L9), `align_up` (L13), `block_tokens` (L15), `bf16_round` (L20). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/deepseek41/vision/reserve_test.cpp:L32`](../../../../OSS/basalt/src/models/deepseek41/vision/reserve_test.cpp#L32) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/deepseek41/vision/reserve_test.cpp#L32) | Regression test/support source with entry points `check` (L32), `Gguf` (L38), `put` (L42), `str` (L43). Pair its setup/assertions with the production path. |
| [`src/models/deepseek41/vision/vision.cmake:L1`](../../../../OSS/basalt/src/models/deepseek41/vision/vision.cmake#L1) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/deepseek41/vision/vision.cmake#L1) | Tracked build, asset, fixture or package file. Identify producer/consumer and provenance before treating it as executable source. |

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
