# Component 003: aten / direct files, tools

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 4 · **Common types:** `.sh` 2, `.txt` 1, `.sup` 1

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `aten`, `aten/tools`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**ATen operator and backend flow:** For an operator or backend change, follow the operator schema/declaration into torchgen metadata and generated wrappers, then through c10 dispatcher registration and DispatchKeySet selection to the selected ATen implementation. Keep shape/meta behavior and alias/mutation contracts aligned with the backend kernel; compare CPU and device paths when both exist, then read the closest operator/backend tests. This scope participates in that route at the layer named by its exact paths and file hints.

**Scope-specific walk:** The top-level `aten/CMakeLists.txt` wires ATen into the build, while `aten/tools` provides install/test/Valgrind entry points. Read configure/build ownership before runtime implementation; connect this build surface to the core/kernel component guides and C++ test components.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [005](../components/005-aten-src-aten-core-cpu.md), [009](../components/009-aten-src-aten-native-cpu-cudnn-hip-kleidiai-more.md), [033](../components/033-repository-root-torchgen.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 3](../README.md#phase-3). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.

**Line anchors to open first:**

- [`aten/tools/run_tests.sh` — first config/command entry](<../../../../OSS/pytorch/aten/tools/run_tests.sh#L2>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/tools/run_tests.sh#L2)
- [`aten/tools/test_install.sh` — first config/command entry](<../../../../OSS/pytorch/aten/tools/test_install.sh#L2>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/tools/test_install.sh#L2)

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
| [`aten/CMakeLists.txt`](../../../../OSS/pytorch/aten/CMakeLists.txt) | Documentation: Find modules; Find the HIP package, set the HIP paths, load the HIP CMake.; Both CUDA and ROCM are enabled and found. Report an error.; NNPACK has been removed; opening: if(NOT INTERN_BUILD_ATEN_… |
| [`aten/tools/run_tests.sh`](../../../../OSS/pytorch/aten/tools/run_tests.sh) | .sh text/data; first record: set -x |
| [`aten/tools/test_install.sh`](../../../../OSS/pytorch/aten/tools/test_install.sh) | .sh text/data; first record: set -x |
| [`aten/tools/valgrind.sup`](../../../../OSS/pytorch/aten/tools/valgrind.sup) | .sup text/data; first record: { |

</details>
