# Backends / Vulkan / Test / External Io

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 4

## Component responsibility

This study unit covers `backends/vulkan/test/external_io` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/vulkan/test/external_io/BUCK#L1`](../../../../OSS/executorch/backends/vulkan/test/external_io/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan/test/external_io/export_models.py#L25`](../../../../OSS/executorch/backends/vulkan/test/external_io/export_models.py#L25) | Test/support file: Affine, forward, Chain, forward, ConvAdd. Read the fixture, assertion and implementation contract together. **Symbols:** `Affine` (L25), `forward` (L26), `Chain` (L30), `forward` (L31), `ConvAdd` (L35), `__init__` (L36), `forward` (L40), `Recurrent` (L44). |
| [`backends/vulkan/test/external_io/external_io_test.cpp#L155`](../../../../OSS/executorch/backends/vulkan/test/external_io/external_io_test.cpp#L155) | Test/support file: AppBuffer, AppBuffer, VkAppBuffer, VkAppBuffer, AHardwareBufferFns. Read the fixture, assertion and implementation contract together. **Symbols:** `AppBuffer` (L155), `AppBuffer` (L155), `VkAppBuffer` (L163), `VkAppBuffer` (L163), `AHardwareBufferFns` (L191), `AHardwareBufferAppBuffer` (L215), `AHardwareBufferAppBuffer` (L215), `VulkanExternalIOTest` (L298). |
| [`backends/vulkan/test/external_io/targets.bzl#L4`](../../../../OSS/executorch/backends/vulkan/test/external_io/targets.bzl#L4) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L4). |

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

**Coverage ledger:** 4 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
