# Src / Dense

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 5

## Responsibility and boundaries

Related repository files under `src/dense`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## Shared dense forward path and session state

The dense stack centralizes Qwen-family model math used by its adapters. `model.cpp` loads packed weights and layer geometry; [`Session`](../../../../OSS/basalt/src/dense/session.cpp#L180-L260) owns per-conversation KV and recurrent state. [`forward.cpp`](../../../../OSS/basalt/src/dense/forward.cpp#L658-L724) stages a window and invokes the layer sequence: attention or GDN state updates, feed-forward projections, residual/norm operations and the output head. Chunked prefill, decode windows, and block-drafter work take different paths later in the file.

Trace tensor shape and dtype from `dense::Weights` through `launch_window`/`forward_batch` and `Session::decode_window`. Record which state is committed only after successful execution; speculative blocks require rollback/commit behavior. Compare shared implementation with the model adapter and numerical/parity tests before attributing a result to a model-level algorithm.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/dense/forward.cpp:L24`](../../../../OSS/basalt/src/dense/forward.cpp#L24) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/dense/forward.cpp#L24) | Shared dense execution/state with entry points `basalt::dense` (L24), `cuda_ok` (L28), `wg` (L35), `on_wg` (L41). Follow prefill/decode, persistent state and model call paths. |
| [`src/dense/internal.hpp:L17`](../../../../OSS/basalt/src/dense/internal.hpp#L17) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/dense/internal.hpp#L17) | Shared dense execution/state with entry points `basalt::vision` (L17), `Mmproj` (L18), `CudaEncoder` (L19), `basalt::dense` (L22). Follow prefill/decode, persistent state and model call paths. |
| [`src/dense/model.cpp:L19`](../../../../OSS/basalt/src/dense/model.cpp#L19) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/dense/model.cpp#L19) | Shared dense execution/state with entry points `basalt::dense` (L19), `Arena::reserve` (L25), `Arena::take_bytes` (L39), `Geometry::gdn_layers` (L46). Follow prefill/decode, persistent state and model call paths. |
| [`src/dense/session.cpp:L18`](../../../../OSS/basalt/src/dense/session.cpp#L18) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/dense/session.cpp#L18) | Shared dense execution/state with entry points `basalt::dense` (L18), `fail` (L24), `init_state` (L30), `cudaStreamSynchronize` (L163). Follow prefill/decode, persistent state and model call paths. |
| [`src/dense/stage.cpp:L27`](../../../../OSS/basalt/src/dense/stage.cpp#L27) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/dense/stage.cpp#L27) | Shared dense execution/state with entry points `basalt::dense` (L27), `Stage` (L31), `open` (L68), `send` (L71). Follow prefill/decode, persistent state and model call paths. |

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
