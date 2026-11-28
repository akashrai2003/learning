# Src / Models / Qwen4Exp / Decode

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 7

## Responsibility and boundaries

Model-specific code and headers in `src/models/qwen4exp/decode`. Keep architecture-specific tensor names, geometry and state in this area; shared loading/serving consumes the adapter/session contract.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/models/qwen4exp/decode/expert_dispatch.cpp:L36`](../../../../OSS/basalt/src/models/qwen4exp/decode/expert_dispatch.cpp#L36) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/qwen4exp/decode/expert_dispatch.cpp#L36) | Architecture-owned model implementation/interface with entry points `basalt::core` (L36), `advise_routed` (L41), `expert_pool_dispatch` (L56), `expert_pool_dispatch_multi` (L84). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/qwen4exp/decode/kv_arena.cpp:L11`](../../../../OSS/basalt/src/models/qwen4exp/decode/kv_arena.cpp#L11) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/qwen4exp/decode/kv_arena.cpp#L11) | Architecture-owned model implementation/interface with entry points `basalt::core` (L11), `KvArena::open` (L15), `KvArena::set_contents` (L46), `KvArena::close` (L50). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/qwen4exp/decode/layer.cpp:L43`](../../../../OSS/basalt/src/models/qwen4exp/decode/layer.cpp#L43) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/qwen4exp/decode/layer.cpp#L43) | Architecture-owned model implementation/interface with entry points `basalt::core` (L43), `q8k_bytes` (L51), `sform_of` (L55), `Planes` (L72). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/qwen4exp/decode/layout.cpp:L6`](../../../../OSS/basalt/src/models/qwen4exp/decode/layout.cpp#L6) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/qwen4exp/decode/layout.cpp#L6) | Architecture-owned model implementation/interface with entry points `basalt::core` (L6), `Want2` (L11), `Want1` (L28), `fail` (L36). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/qwen4exp/decode/native_dense.cpp:L19`](../../../../OSS/basalt/src/models/qwen4exp/decode/native_dense.cpp#L19) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/qwen4exp/decode/native_dense.cpp#L19) | Architecture-owned model implementation/interface with entry points `basalt::core` (L19), `in_range` (L22), `eligible` (L27), `DeviceFree` (L40). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/qwen4exp/decode/native_head.cpp:L19`](../../../../OSS/basalt/src/models/qwen4exp/decode/native_head.cpp#L19) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/qwen4exp/decode/native_head.cpp#L19) | Architecture-owned model implementation/interface with entry points `basalt::core` (L19), `NativeHead::plan_bytes` (L27), `model` (L29), `NativeHead::load` (L46). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/qwen4exp/decode/session.cpp:L26`](../../../../OSS/basalt/src/models/qwen4exp/decode/session.cpp#L26) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/qwen4exp/decode/session.cpp#L26) | Architecture-owned model implementation/interface with entry points `basalt::core` (L26), `align_up` (L31), `gdn_state_floats` (L36), `ple_hist_bytes` (L45). Trace adapter, pack geometry, session state and shared engine contract. |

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
