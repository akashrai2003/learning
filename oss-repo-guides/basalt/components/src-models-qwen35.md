# Src / Models / Qwen35

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 3

## Responsibility and boundaries

Model-specific code and headers in `src/models/qwen35`. Keep architecture-specific tensor names, geometry and state in this area; shared loading/serving consumes the adapter/session contract.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/models/qwen35/adapter.cpp:L28`](../../../../OSS/basalt/src/models/qwen35/adapter.cpp#L28) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/qwen35/adapter.cpp#L28) | Architecture-owned model implementation/interface with entry points `basalt::models::qwen35` (L28), `block_meta` (L32), `weight_bytes` (L61), `on_card` (L64). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/qwen35/adapter.hpp:L8`](../../../../OSS/basalt/src/models/qwen35/adapter.hpp#L8) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/qwen35/adapter.hpp#L8) | Architecture-owned model implementation/interface with entry points `basalt::models::qwen35` (L8), `make_adapter` (L9). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/qwen35/meta.hpp:L12`](../../../../OSS/basalt/src/models/qwen35/meta.hpp#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/qwen35/meta.hpp#L12) | Architecture-owned model implementation/interface with entry points `basalt::models::qwen35` (L12), `linear_type_error` (L17), `key` (L31), `key_u` (L32). Trace adapter, pack geometry, session state and shared engine contract. |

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

**Coverage ledger:** 3 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
