# Src / Models / Qwen4Exp / Cli

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 7

## Responsibility and boundaries

Model-specific code and headers in `src/models/qwen4exp/cli`. Keep architecture-specific tensor names, geometry and state in this area; shared loading/serving consumes the adapter/session contract.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/models/qwen4exp/cli/control_vectors.cpp:L15`](../../../../OSS/basalt/src/models/qwen4exp/cli/control_vectors.cpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/qwen4exp/cli/control_vectors.cpp#L15) | Architecture-owned model implementation/interface with entry points `basalt::models::qwen4exp::cli` (L15), `load_control_vectors` (L20), `data` (L22), `have` (L23). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/qwen4exp/cli/control_vectors.hpp:L7`](../../../../OSS/basalt/src/models/qwen4exp/cli/control_vectors.hpp#L7) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/qwen4exp/cli/control_vectors.hpp#L7) | Architecture-owned model implementation/interface with entry points `basalt::core` (L7), `ModelGeometry` (L8), `basalt::models::qwen4exp` (L11), `Options` (L12). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/qwen4exp/cli/kv_batch.hpp:L5`](../../../../OSS/basalt/src/models/qwen4exp/cli/kv_batch.hpp#L5) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/qwen4exp/cli/kv_batch.hpp#L5) | Architecture-owned model implementation/interface with entry points `basalt::models::qwen4exp::cli` (L5), `kv_batch_refusal` (L10). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/qwen4exp/cli/options.cpp:L14`](../../../../OSS/basalt/src/models/qwen4exp/cli/options.cpp#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/qwen4exp/cli/options.cpp#L14) | Architecture-owned model implementation/interface with entry points `basalt::models::qwen4exp::cli` (L14), `profile_key` (L16), `shipped_profiles` (L27), `resolve_model_options` (L32). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/qwen4exp/cli/options.hpp:L8`](../../../../OSS/basalt/src/models/qwen4exp/cli/options.hpp#L8) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/qwen4exp/cli/options.hpp#L8) | Architecture-owned model implementation/interface with entry points `basalt::core` (L8), `basalt::models::qwen4exp` (L9), `basalt::kernels` (L10), `basalt::models::qwen4exp::cli` (L12). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/qwen4exp/cli/report.cpp:L13`](../../../../OSS/basalt/src/models/qwen4exp/cli/report.cpp#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/qwen4exp/cli/report.cpp#L13) | Architecture-owned model implementation/interface with entry points `basalt::models::qwen4exp::cli` (L13), `print_routing_dump` (L15), `print_stats` (L20), `print_speculation` (L95). Trace adapter, pack geometry, session state and shared engine contract. |
| [`src/models/qwen4exp/cli/report.hpp:L8`](../../../../OSS/basalt/src/models/qwen4exp/cli/report.hpp#L8) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/models/qwen4exp/cli/report.hpp#L8) | Architecture-owned model implementation/interface with entry points `basalt::models::qwen4exp` (L8), `basalt::models::qwen4exp::engine_local` (L9), `basalt::core` (L10), `ModelGeometry` (L11). Trace adapter, pack geometry, session state and shared engine contract. |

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
