# Src / Model

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 9

## Responsibility and boundaries

Related repository files under `src/model`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## Model selection and load lifecycle

[`adapter_for`](../../../../OSS/basalt/src/model/registry.cpp#L73-L88) reads `general.architecture` from GGUF metadata, locates a registered `ModelAdapter`, and validates the model. Build registration is generated from `BASALT_MODELS` in `cmake/models.cmake` and [`register_builtin_models`](../../../../OSS/basalt/src/models/builtin.cpp#L7-L20). A known architecture omitted from this build is a different error from an unknown architecture.

The adapter contract is [`adapter.hpp`](../../../../OSS/basalt/include/basalt/model/adapter.hpp#L315-L380). Each model's `plan` declares resource allocations and file reads; [`ModelAdapter::start`](../../../../OSS/basalt/src/model/start.cpp#L15-L60) places all planned ranges before calling `attach`. This order matters when memory left after weights sizes a cache or expert tier. Shared core code performs reads and transfers; model code decides what it needs and implements the hooks.

For one architecture, trace `adapter.cpp` → `pack.cpp` → `model.cpp` → `session.cpp`, then compare the shared call sites in `src/model/`. The adapter sets supported modes and validation; pack code interprets tensor geometry; model code plans/attaches resources; session code owns inference state. Keep those contracts separate when reviewing a model-specific contribution.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`src/model/batch_check.cpp:L7`](../../../../OSS/basalt/src/model/batch_check.cpp#L7) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/model/batch_check.cpp#L7) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::model` (L7), `Win` (L11), `req` (L14), `check_batch` (L26). Follow model hooks and shared call sites. |
| [`src/model/gpu_check.cpp:L9`](../../../../OSS/basalt/src/model/gpu_check.cpp#L9) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/model/gpu_check.cpp#L9) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::model` (L9), `argmax` (L15), `record_gpu_trace` (L24), `write_gpu_trace` (L56). Follow model hooks and shared call sites. |
| [`src/model/multi_gpu.cpp:L8`](../../../../OSS/basalt/src/model/multi_gpu.cpp#L8) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/model/multi_gpu.cpp#L8) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::model` (L8), `normalized` (L12), `out` (L19), `share_text` (L25). Follow model hooks and shared call sites. |
| [`src/model/peer_hooks.cpp:L9`](../../../../OSS/basalt/src/model/peer_hooks.cpp#L9) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/model/peer_hooks.cpp#L9) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::model` (L9), `deal_peers` (L11), `peer_part` (L72). Follow model hooks and shared call sites. |
| [`src/model/registry.cpp:L10`](../../../../OSS/basalt/src/model/registry.cpp#L10) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/model/registry.cpp#L10) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::model` (L10), `ModelAdapter::make_options` (L12), `ModelAdapter::planned_spec` (L16), `table` (L19). Follow model hooks and shared call sites. |
| [`src/model/rope_flags.cpp:L12`](../../../../OSS/basalt/src/model/rope_flags.cpp#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/model/rope_flags.cpp#L12) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::model` (L12), `parse_rope_flag` (L14), `rope_flag_words` (L28), `check_rope_flags` (L42). Follow model hooks and shared call sites. |
| [`src/model/route_flags.cpp:L11`](../../../../OSS/basalt/src/model/route_flags.cpp#L11) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/model/route_flags.cpp#L11) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::model` (L11), `parse_route_flag` (L16), `finish_route_flags` (L53). Follow model hooks and shared call sites. |
| [`src/model/split_hooks.cpp:L7`](../../../../OSS/basalt/src/model/split_hooks.cpp#L7) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/model/split_hooks.cpp#L7) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::model` (L7), `SplitHooks::split_open` (L9), `split_place` (L28), `SplitHooks::split_report` (L31). Follow model hooks and shared call sites. |
| [`src/model/start.cpp:L13`](../../../../OSS/basalt/src/model/start.cpp#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/src/model/start.cpp#L13) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::model` (L13), `ModelAdapter::start` (L15), `GpuLeftRunningExit` (L27). Follow model hooks and shared call sites. |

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

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 45 — Distributed Inference Parallelism](../../../originals/inference-engineering-curriculum/modules/45-distributed-inference-parallelism.md)

### Combined weekly plans
- [Week 26: Distributed fundamentals on available hardware](../../../weeks/week-26.md)
- [Week 38: Portfolio, interviews and systems explanations](../../../weeks/week-38.md)
