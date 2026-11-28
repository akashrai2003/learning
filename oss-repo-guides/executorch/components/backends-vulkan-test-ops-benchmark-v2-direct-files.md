# Backends / Vulkan / Test / Ops / Benchmark V2 Direct Files

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 7

## Component responsibility

This study unit covers `backends/vulkan/test/ops/benchmark_v2` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/vulkan/test/ops/benchmark_v2/BUCK#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/ops/benchmark_v2/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/ops/benchmark_v2/README.md#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/README.md#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/ops/benchmark_v2/build.sh#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/build.sh#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/ops/benchmark_v2/etvk_ops_bench.cpp#L1`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/etvk_ops_bench.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/ops/benchmark_v2/format_json.py#L28`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/format_json.py#L28) | Test/support file: one_line, fits_one_line, format_value, unique_keys, reject_constant. Read the fixture, assertion and implementation contract together. **Symbols:** `one_line` (L28), `fits_one_line` (L34), `format_value` (L40), `unique_keys` (L58), `reject_constant` (L67), `format_file` (L71), `print_lint_message` (L85), `main` (L99). |
| [`backends/vulkan/test/ops/benchmark_v2/targets.bzl#L4`](../../../../OSS/executorch/backends/vulkan/test/ops/benchmark_v2/targets.bzl#L4) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L4). |

## How to learn this module

1. Identify the input contract: model graph, exported program, serialized buffer, runtime value, delegate request, build option, or test fixture.
2. Follow one representative operation through this module. Record data layout, dtype, device, memory ownership, error propagation, and whether control returns to Python, the portable runtime, or a delegated backend.
3. Pair implementation with its closest test and docs. For generated files, locate the generator; for binary/model artifacts, identify the producer and consumer.
4. Compare the local path with the repository-wide diagram in the [traversal guide](../README.md), then write one invariant and one smallest contribution-sized exercise. No build or test is run as part of this guide.

## Questions to answer

- Which layer owns this decision and which layer only executes it?
- What representation crosses the boundary, and who owns/frees each buffer?
- What fallback or error is selected when an operator/backend/target is unsupported?
- Which test demonstrates the behavior on the actual public or runtime path?

**Coverage ledger:** 7 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
