# Include / Basalt / Models / Qwen4Exp / Decode

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 11

## Responsibility and boundaries

Model-specific code and headers in `include/basalt/models/qwen4exp/decode`. Keep architecture-specific tensor names, geometry and state in this area; shared loading/serving consumes the adapter/session contract.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`include/basalt/models/qwen4exp/decode/conversation_snapshot.hpp:L11`](../../../../OSS/basalt/include/basalt/models/qwen4exp/decode/conversation_snapshot.hpp#L11) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/qwen4exp/decode/conversation_snapshot.hpp#L11) | Architecture-owned model implementation/interface with entry points `basalt::core` (L11), `conversation_kv_bytes` (L15), `conversation_kv_save` (L19), `conversation_kv_capture_bytes` (L22). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/qwen4exp/decode/expert_dispatch.hpp:L9`](../../../../OSS/basalt/include/basalt/models/qwen4exp/decode/expert_dispatch.hpp#L9) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/qwen4exp/decode/expert_dispatch.hpp#L9) | Architecture-owned model implementation/interface with entry points `basalt::core` (L9), `PeerExperts` (L11), `ExpertDispatch` (L14), `hits_ready` (L94). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/qwen4exp/decode/gdn_head_split.hpp:L15`](../../../../OSS/basalt/include/basalt/models/qwen4exp/decode/gdn_head_split.hpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/qwen4exp/decode/gdn_head_split.hpp#L15) | Architecture-owned model implementation/interface with entry points `basalt::core` (L15), `GdnHeadSlice` (L17), `rep` (L20), `nv` (L21). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/qwen4exp/decode/kv_arena.hpp:L14`](../../../../OSS/basalt/include/basalt/models/qwen4exp/decode/kv_arena.hpp#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/qwen4exp/decode/kv_arena.hpp#L14) | Architecture-owned model implementation/interface with entry points `basalt::core` (L14), `KvArena` (L16), `open` (L27), `set_contents` (L31). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/qwen4exp/decode/layer.hpp:L48`](../../../../OSS/basalt/include/basalt/models/qwen4exp/decode/layer.hpp#L48) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/qwen4exp/decode/layer.hpp#L48) | Architecture-owned model implementation/interface with entry points `basalt::core` (L48), `KvArena` (L50), `GdnBuffers` (L54), `gdn_buffers_bytes` (L83). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/qwen4exp/decode/layout.hpp:L23`](../../../../OSS/basalt/include/basalt/models/qwen4exp/decode/layout.hpp#L23) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/qwen4exp/decode/layout.hpp#L23) | Architecture-owned model implementation/interface with entry points `basalt::core` (L23), `ModelGeometry` (L27), `hc_dim` (L55), `n_qsa_layers` (L57). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/qwen4exp/decode/mtp.hpp:L34`](../../../../OSS/basalt/include/basalt/models/qwen4exp/decode/mtp.hpp#L34) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/qwen4exp/decode/mtp.hpp#L34) | Architecture-owned model implementation/interface with entry points `basalt::core` (L34), `LoadPlan` (L35), `NativeHead` (L37), `ConversationKv` (L38). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/qwen4exp/decode/native_dense.hpp:L8`](../../../../OSS/basalt/include/basalt/models/qwen4exp/decode/native_dense.hpp#L8) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/qwen4exp/decode/native_dense.hpp#L8) | Architecture-owned model implementation/interface with entry points `basalt::core` (L8), `LoadPlan` (L9), `WeightTable` (L10), `PackFiles` (L11). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/qwen4exp/decode/native_head.hpp:L8`](../../../../OSS/basalt/include/basalt/models/qwen4exp/decode/native_head.hpp#L8) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/qwen4exp/decode/native_head.hpp#L8) | Architecture-owned model implementation/interface with entry points `basalt::core` (L8), `LoadPlan` (L9), `NativeHead` (L16), `load` (L24). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/qwen4exp/decode/session.hpp:L28`](../../../../OSS/basalt/include/basalt/models/qwen4exp/decode/session.hpp#L28) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/qwen4exp/decode/session.hpp#L28) | Architecture-owned model implementation/interface with entry points `basalt::core` (L28), `SessionState` (L32), `qsa_primary` (L64), `session_bytes` (L98). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/qwen4exp/decode/verify.hpp:L44`](../../../../OSS/basalt/include/basalt/models/qwen4exp/decode/verify.hpp#L44) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/qwen4exp/decode/verify.hpp#L44) | Architecture-owned model implementation/interface with entry points `basalt::kernels::cpu` (L44), `basalt::kernels` (L45), `basalt::core` (L47), `LoadPlan` (L48). Trace adapter, pack geometry, session state and shared engine contract. |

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

**Coverage ledger:** 11 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
