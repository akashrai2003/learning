# Src / Artifact

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 2

## Responsibility and boundaries

Related repository files under `src/artifact`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## Model file parsing and runtime tensor views

The artifact layer reads serialized metadata and quantized tensor records into geometry and views that model adapters consume. [`gguf_reader.cpp`](../../../../OSS/basalt/src/artifact/gguf_reader.cpp#L1-L140) owns metadata/tensor extent parsing and validation; `dequant.cpp` converts packed representation for load paths. The model adapter then checks architecture-specific tensor names and shapes in its `src/models/<arch>/pack.cpp`.

Keep file-format correctness separate from model layer semantics and kernel numerical behavior. A useful trace follows one GGUF field/tensor from the parser through a model pack check into a load plan, then tests malformed/missing/wrong-shape input at the layer that owns the refusal.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/artifact/dequant.cpp:L6`](../../../../OSS/basalt/src/artifact/dequant.cpp#L6) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/artifact/dequant.cpp#L6) | Model artifact parsing/conversion with entry points `main` (L6), `g` (L12), `std::runtime_error` (L18). Trace format validation and model adapter consumers. |
| [`src/artifact/gguf_reader.cpp:L9`](../../../../OSS/basalt/src/artifact/gguf_reader.cpp#L9) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/artifact/gguf_reader.cpp#L9) | Model artifact parsing/conversion with entry points `main` (L9), `g` (L17). Trace format validation and model adapter consumers. |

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

**Coverage ledger:** 2 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
