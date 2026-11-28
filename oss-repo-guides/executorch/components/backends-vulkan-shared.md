# Backends / Vulkan Shared

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 14

## Component responsibility

This study unit covers `backends/vulkan_shared` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/vulkan_shared/BUCK#L1`](../../../../OSS/executorch/backends/vulkan_shared/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan_shared/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/vulkan_shared/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan_shared/README.md#L1`](../../../../OSS/executorch/backends/vulkan_shared/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`backends/vulkan_shared/runtime/SharedVulkanDevice.cpp#L1`](../../../../OSS/executorch/backends/vulkan_shared/runtime/SharedVulkanDevice.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan_shared/runtime/SharedVulkanDevice.h#L27`](../../../../OSS/executorch/backends/vulkan_shared/runtime/SharedVulkanDevice.h#L27) | C/C++/CUDA implementation or interface: SharedVulkanDeviceKey, SharedVulkanDeviceFeatures, SharedVulkanDeviceCreateInfo, EXECUTORCH_VULKAN_SHARED_API, EXECUTORCH_VULKAN_SHARED_API. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `SharedVulkanDeviceKey` (L27), `SharedVulkanDeviceFeatures` (L52), `SharedVulkanDeviceCreateInfo` (L81), `EXECUTORCH_VULKAN_SHARED_API` (L93), `EXECUTORCH_VULKAN_SHARED_API` (L93). |
| [`backends/vulkan_shared/runtime/SharedVulkanDeviceRegistry.cpp#L1`](../../../../OSS/executorch/backends/vulkan_shared/runtime/SharedVulkanDeviceRegistry.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan_shared/runtime/SharedVulkanDeviceRegistry.h#L28`](../../../../OSS/executorch/backends/vulkan_shared/runtime/SharedVulkanDeviceRegistry.h#L28) | C/C++/CUDA implementation or interface: EXECUTORCH_VULKAN_SHARED_API, EXECUTORCH_VULKAN_SHARED_API, Entry, KeyHash. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `EXECUTORCH_VULKAN_SHARED_API` (L28), `EXECUTORCH_VULKAN_SHARED_API` (L28), `Entry` (L56), `KeyHash` (L62). |
| [`backends/vulkan_shared/runtime/SharedVulkanRuntimeConfig.cpp#L1`](../../../../OSS/executorch/backends/vulkan_shared/runtime/SharedVulkanRuntimeConfig.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan_shared/runtime/SharedVulkanRuntimeConfig.h#L29`](../../../../OSS/executorch/backends/vulkan_shared/runtime/SharedVulkanRuntimeConfig.h#L29) | C/C++/CUDA implementation or interface: SharedDeviceMode, SharedVulkanRuntimeConfig. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `SharedDeviceMode` (L29), `SharedVulkanRuntimeConfig` (L39). |
| [`backends/vulkan_shared/runtime/export.h#L1`](../../../../OSS/executorch/backends/vulkan_shared/runtime/export.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan_shared/runtime/test/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/vulkan_shared/runtime/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan_shared/runtime/test/SharedVulkanDeviceRegistryTest.cpp#L60`](../../../../OSS/executorch/backends/vulkan_shared/runtime/test/SharedVulkanDeviceRegistryTest.cpp#L60) | Test/support file: RegistryLookupProbeState, RegistryLookupLifetimeAnchor, RegistryLookupLifetimeAnchor, SharedVulkanDeviceRegistryTest, SharedVulkanDeviceRegistryTest. Read the fixture, assertion and implementation contract together. **Symbols:** `RegistryLookupProbeState` (L60), `RegistryLookupLifetimeAnchor` (L66), `RegistryLookupLifetimeAnchor` (L66), `SharedVulkanDeviceRegistryTest` (L105), `SharedVulkanDeviceRegistryTest` (L105). |
| [`backends/vulkan_shared/runtime/test/SharedVulkanRuntimeConfigTest.cpp#L1`](../../../../OSS/executorch/backends/vulkan_shared/runtime/test/SharedVulkanRuntimeConfigTest.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/vulkan_shared/targets.bzl#L4`](../../../../OSS/executorch/backends/vulkan_shared/targets.bzl#L4) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L4). |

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

**Coverage ledger:** 14 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
