# Include / Basalt / Models / Deepseek41

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 6

## Responsibility and boundaries

Model-specific code and headers in `include/basalt/models/deepseek41`. Keep architecture-specific tensor names, geometry and state in this area; shared loading/serving consumes the adapter/session contract.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`include/basalt/models/deepseek41/attn.hpp:L20`](../../../../OSS/basalt/include/basalt/models/deepseek41/attn.hpp#L20) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/deepseek41/attn.hpp#L20) | Architecture-owned model implementation/interface with entry points `basalt::models::deepseek41` (L20), `RopeTable` (L38), `make_rope_table` (L44), `rope_table_window` (L48). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/deepseek41/attn_index.hpp:L13`](../../../../OSS/basalt/include/basalt/models/deepseek41/attn_index.hpp#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/deepseek41/attn_index.hpp#L13) | Architecture-owned model implementation/interface with entry points `basalt::models::deepseek41` (L13), `CacheFormat` (L37), `win_row_bytes` (L38), `comp_row_bytes` (L39). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/deepseek41/kernels.hpp:L17`](../../../../OSS/basalt/include/basalt/models/deepseek41/kernels.hpp#L17) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/deepseek41/kernels.hpp#L17) | Architecture-owned model implementation/interface with entry points `basalt::models::deepseek41` (L17), `EngramArgs` (L43), `engram_apply` (L53), `EngramHashParams` (L57). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/deepseek41/prefill_attn.hpp:L6`](../../../../OSS/basalt/include/basalt/models/deepseek41/prefill_attn.hpp#L6) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/deepseek41/prefill_attn.hpp#L6) | Architecture-owned model implementation/interface with entry points `basalt::models::deepseek41` (L6), `sparse_mqa_tc` (L11). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/deepseek41/prefill_index.hpp:L10`](../../../../OSS/basalt/include/basalt/models/deepseek41/prefill_index.hpp#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/deepseek41/prefill_index.hpp#L10) | Architecture-owned model implementation/interface with entry points `basalt::models::deepseek41` (L10), `gemm_bf16` (L13), `window_stage_copy` (L17), `kv_window_stage` (L22). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/deepseek41/vision.hpp:L16`](../../../../OSS/basalt/include/basalt/models/deepseek41/vision.hpp#L16) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/deepseek41/vision.hpp#L16) | Architecture-owned model implementation/interface with entry points `basalt::models::deepseek41` (L16), `VisionPlan` (L22), `n_patches` (L27), `n_tokens` (L28). Trace adapter, pack geometry, session state and shared engine contract. |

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

**Coverage ledger:** 6 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
