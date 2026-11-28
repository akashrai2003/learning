# Include / Basalt / Model

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 11

## Responsibility and boundaries

Related repository files under `include/basalt/model`; use the path table to trace each file into its caller, consumer and nearest check.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## Model extension contract

These headers define the seam that keeps model-specific behavior out of shared loading and serving. `ModelAdapter` validates files/configuration, creates a `LoadedModel`, reports GPU/batch modes, and can opt into a custom serving program. `LoadedModel` plans resource placement, attaches after file reads, and creates sessions. Multi-GPU hooks describe what a model can divide; shared code applies the peer/split contract.

Start at `adapter.hpp`, then follow a concrete implementation under `src/models/<arch>/` and shared call sites under `src/model/`. Check which layer owns architecture names, device placement, per-request state, output rows and cleanup before changing a virtual method.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`include/basalt/model/adapter.hpp:L26`](../../../../OSS/basalt/include/basalt/model/adapter.hpp#L26) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/model/adapter.hpp#L26) | Shared adapter/loading/multi-GPU boundary with entry points `basalt` (L26), `GgufFile` (L27), `basalt::core` (L29), `ConversationKv` (L30). Follow model hooks and shared call sites. |
| [`include/basalt/model/batch_check.hpp:L12`](../../../../OSS/basalt/include/basalt/model/batch_check.hpp#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/model/batch_check.hpp#L12) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::model` (L12), `BatchCheck` (L14), `check_batch` (L26). Follow model hooks and shared call sites. |
| [`include/basalt/model/batch_driver.hpp:L23`](../../../../OSS/basalt/include/basalt/model/batch_driver.hpp#L23) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/model/batch_driver.hpp#L23) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::model` (L23), `BatchSession` (L25), `BatchView` (L30), `BatchShared` (L41). Follow model hooks and shared call sites. |
| [`include/basalt/model/batch_window.hpp:L14`](../../../../OSS/basalt/include/basalt/model/batch_window.hpp#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/model/batch_window.hpp#L14) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::model` (L14), `BatchWindow` (L17), `Seg` (L18), `build` (L30). Follow model hooks and shared call sites. |
| [`include/basalt/model/flags.hpp:L8`](../../../../OSS/basalt/include/basalt/model/flags.hpp#L8) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/model/flags.hpp#L8) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::model` (L8), `FlagArgs` (L10), `next` (L14), `peek` (L22). Follow model hooks and shared call sites. |
| [`include/basalt/model/gpu_check.hpp:L13`](../../../../OSS/basalt/include/basalt/model/gpu_check.hpp#L13) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/model/gpu_check.hpp#L13) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::model` (L13), `GpuTrace` (L16), `steps` (L20), `record_gpu_trace` (L28). Follow model hooks and shared call sites. |
| [`include/basalt/model/multi_gpu.hpp:L15`](../../../../OSS/basalt/include/basalt/model/multi_gpu.hpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/model/multi_gpu.hpp#L15) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::model` (L15), `GpuCards` (L18), `Card` (L19), `peers` (L32). Follow model hooks and shared call sites. |
| [`include/basalt/model/peer_hooks.hpp:L16`](../../../../OSS/basalt/include/basalt/model/peer_hooks.hpp#L16) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/model/peer_hooks.hpp#L16) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::model` (L16), `PeerDeal` (L19), `PeerSpec` (L27), `PeerPlacement` (L40). Follow model hooks and shared call sites. |
| [`include/basalt/model/rope_flags.hpp:L16`](../../../../OSS/basalt/include/basalt/model/rope_flags.hpp#L16) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/model/rope_flags.hpp#L16) | Shared adapter/loading/multi-GPU boundary with entry points `basalt` (L16), `GgufFile` (L17), `basalt::model` (L20), `FlagArgs` (L22). Follow model hooks and shared call sites. |
| [`include/basalt/model/route_flags.hpp:L19`](../../../../OSS/basalt/include/basalt/model/route_flags.hpp#L19) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/model/route_flags.hpp#L19) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::program` (L19), `CommonOptions` (L20), `basalt::model` (L23), `FlagArgs` (L25). Follow model hooks and shared call sites. |
| [`include/basalt/model/split_hooks.hpp:L15`](../../../../OSS/basalt/include/basalt/model/split_hooks.hpp#L15) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/model/split_hooks.hpp#L15) | Shared adapter/loading/multi-GPU boundary with entry points `basalt::model` (L15), `SplitHooks` (L17), `~SplitHooks` (L19), `split_open` (L25). Follow model hooks and shared call sites. |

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

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 34 — Continuous Batching, Chunked Prefill, and Prefix Cache](../../../originals/inference-engineering-curriculum/modules/34-continuous-batching-chunked-prefill-and-prefix-cache.md)

### Combined weekly plans
- [Week 23: Cache allocation and serving schedules](../../../weeks/week-23.md)
- [Week 24: Buffer 2 — consolidate quantization, kernels and serving](../../../weeks/week-24.md)
- [Week 25: A production runtime: vLLM as the default](../../../weeks/week-25.md)
- [Week 34: Integrate the flagship](../../../weeks/week-34.md)
