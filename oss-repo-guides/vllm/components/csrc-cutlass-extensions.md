# Csrc / Cutlass Extensions

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 13

## Component responsibility

This guide groups the tracked files owned by `csrc/cutlass_extensions` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`csrc/cutlass_extensions/common.hpp#L1`](../../../../OSS/vllm/csrc/cutlass_extensions/common.hpp#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/cutlass_extensions/cute_utils.cuh#L1`](../../../../OSS/vllm/csrc/cutlass_extensions/cute_utils.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/cutlass_extensions/epilogue/broadcast_load_epilogue_array_c3x.hpp#L68`](../../../../OSS/vllm/csrc/cutlass_extensions/epilogue/broadcast_load_epilogue_array_c3x.hpp#L68) | Native/CUDA source or interface: CtaTileShapeMNK, Element, StrideMNL, CtaTileShapeMNK, Element, StrideMNL. Pair declarations, dispatch, build source registration, and correctness tests. **Symbols:** `CtaTileShapeMNK` (L68), `Element` (L69), `StrideMNL` (L70), `CtaTileShapeMNK` (L284), `Element` (L285), `StrideMNL` (L286). |
| [`csrc/cutlass_extensions/epilogue/broadcast_load_epilogue_c2x.hpp#L64`](../../../../OSS/vllm/csrc/cutlass_extensions/epilogue/broadcast_load_epilogue_c2x.hpp#L64) | Native/CUDA source or interface: ThreadMap, Element, StrideMNL, ThreadMap, Element, StrideMNL. Pair declarations, dispatch, build source registration, and correctness tests. **Symbols:** `ThreadMap` (L64), `Element` (L65), `StrideMNL` (L66), `ThreadMap` (L215), `Element` (L216), `StrideMNL` (L217), `ThreadMap` (L365), `Element` (L366). |
| [`csrc/cutlass_extensions/epilogue/broadcast_load_epilogue_c3x.hpp#L68`](../../../../OSS/vllm/csrc/cutlass_extensions/epilogue/broadcast_load_epilogue_c3x.hpp#L68) | Native/CUDA source or interface: CtaTileShapeMNK, Element, StrideMNL, CtaTileShapeMNK, Element, StrideMNL. Pair declarations, dispatch, build source registration, and correctness tests. **Symbols:** `CtaTileShapeMNK` (L68), `Element` (L69), `StrideMNL` (L70), `CtaTileShapeMNK` (L280), `Element` (L281), `StrideMNL` (L282). |
| [`csrc/cutlass_extensions/epilogue/scaled_mm_epilogues_c2x.hpp#L1`](../../../../OSS/vllm/csrc/cutlass_extensions/epilogue/scaled_mm_epilogues_c2x.hpp#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/cutlass_extensions/epilogue/scaled_mm_epilogues_c3x.hpp#L1`](../../../../OSS/vllm/csrc/cutlass_extensions/epilogue/scaled_mm_epilogues_c3x.hpp#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/cutlass_extensions/torch_utils.hpp#L1`](../../../../OSS/vllm/csrc/cutlass_extensions/torch_utils.hpp#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/cutlass_extensions/vllm_collective_builder.cuh#L20`](../../../../OSS/vllm/csrc/cutlass_extensions/vllm_collective_builder.cuh#L20) | Native/CUDA source or interface: GmemLayoutA, ClusterShape_MNK, KernelScheduleType, ElementAccumulator, StageCountType. Pair declarations, dispatch, build source registration, and correctness tests. **Symbols:** `GmemLayoutA` (L20), `ClusterShape_MNK` (L22), `KernelScheduleType` (L23), `ElementAccumulator` (L31), `StageCountType` (L32). |
| [`csrc/cutlass_extensions/vllm_custom_types.cuh#L1`](../../../../OSS/vllm/csrc/cutlass_extensions/vllm_custom_types.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |
| [`csrc/cutlass_extensions/vllm_cutlass_library_extension.py#L21`](../../../../OSS/vllm/csrc/cutlass_extensions/vllm_cutlass_library_extension.py#L21) | Python implementation module: VLLMDataType, MixedInputKernelScheduleType. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `VLLMDataType` (L21), `MixedInputKernelScheduleType` (L26). |
| [`csrc/cutlass_extensions/vllm_numeric_conversion.cuh#L23`](../../../../OSS/vllm/csrc/cutlass_extensions/vllm_numeric_conversion.cuh#L23) | Native/CUDA source or interface: Enable. Pair declarations, dispatch, build source registration, and correctness tests. **Symbols:** `Enable` (L23). |
| [`csrc/cutlass_extensions/vllm_type_utils.cuh#L1`](../../../../OSS/vllm/csrc/cutlass_extensions/vllm_type_utils.cuh#L1) | Native/CUDA source or interface. Pair declarations, dispatch, build source registration, and correctness tests. |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 13 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 40 — CUTLASS and CuTe](../../../originals/inference-engineering-curriculum/modules/40-cutlass-and-cute.md)

### Combined weekly plans
- [Week 20: GEMM, tiling and fusion](../../../weeks/week-20.md)
