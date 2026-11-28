# Component 004: aten/src / direct files, THC

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 4 · **Common types:** `.cuh` 2, `.md` 1, `.txt` 1

## Responsibility and collaboration

ATen defines operator metadata, tensor/core behavior and backend-native execution. It depends on c10 for devices, dispatch keys, ownership and errors; torchgen/tools/autograd generate wrappers from source metadata; tests exercise cross-backend contracts.

**Exact scope:** `aten/src`, `aten/src/THC`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**ATen operator and backend flow:** For an operator or backend change, follow the operator schema/declaration into torchgen metadata and generated wrappers, then through c10 dispatcher registration and DispatchKeySet selection to the selected ATen implementation. Keep shape/meta behavior and alias/mutation contracts aligned with the backend kernel; compare CPU and device paths when both exist, then read the closest operator/backend tests. This scope participates in that route at the layer named by its exact paths and file hints.

**Scope-specific walk:** `aten/src/README.md` gives the layer map; the THC files are legacy CUDA helper/device utilities. Use these as orientation and compatibility context, then compare the modern ATen CUDA implementation/runtime areas in components 006 and 015–016 before assuming a THC path is active.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [003](../components/003-aten-direct-files-tools.md), [005](../components/005-aten-src-aten-core-cpu.md), [009](../components/009-aten-src-aten-native-cpu-cudnn-hip-kleidiai-more.md), [033](../components/033-repository-root-torchgen.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 3](../README.md#phase-3). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`aten/src/THC/THCAtomics.cuh` — file start](<../../../../OSS/pytorch/aten/src/THC/THCAtomics.cuh#L1>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/THC/THCAtomics.cuh#L1)

## Traversal method

1. Start with this scope's public headers, entry points, schemas, configuration and README files, identified by their path and role hints below.
2. For each source file, record inputs, owned state, side effects, errors and outward dependencies. For each test, identify setup, oracle, assertion and cleanup. For each fixture, find its consumer.
3. Follow each dependency into its owner component guide. Read the entire file when studying; do not infer full behavior from a filename or a symbol list.
4. Mark a file *deep-read* only after reviewing it in full and following its relevant callers/tests. Hints below are generated from full-file AST/declaration/heading/config scans; they are indexes, not claims that every line has been semantically reviewed.

## File-level coverage ledger

<details>
<summary>Expand the complete file list for this component</summary>

| Tracked file | Role hint from full-file scan |
|---|---|
| [`aten/src/README.md`](../../../../OSS/pytorch/aten/src/README.md) | Documentation: Reference counting; Examples; Tips; opening: This directory contains the low-level tensor libraries for PyTorch, as well as the new ATen C++ bindings. |
| [`aten/src/THC/CMakeLists.txt`](../../../../OSS/pytorch/aten/src/THC/CMakeLists.txt) | Documentation; opening: set(ATen_CUDA_INCLUDE ${ATen_CUDA_INCLUDE} "${CMAKE_CURRENT_SOURCE_DIR}" PARENT_SCOPE) |
| [`aten/src/THC/THCAtomics.cuh`](../../../../OSS/pytorch/aten/src/THC/THCAtomics.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/THC/THCDeviceUtils.cuh`](../../../../OSS/pytorch/aten/src/THC/THCDeviceUtils.cuh) | CUDA source/header; follow included declarations and callers |

</details>
