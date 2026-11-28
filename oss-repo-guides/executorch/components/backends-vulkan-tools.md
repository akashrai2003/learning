# Backends / Vulkan / Tools

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 22

## Component responsibility

This study unit covers `backends/vulkan/tools` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/vulkan/tools/gpuinfo/BUCK#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/tools/gpuinfo/config.json#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/vulkan/tools/gpuinfo/glsl/buf_bandwidth.glsl#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/glsl/buf_bandwidth.glsl#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/tools/gpuinfo/glsl/buf_bandwidth.yaml#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/glsl/buf_bandwidth.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/vulkan/tools/gpuinfo/glsl/buf_cacheline_size.glsl#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/glsl/buf_cacheline_size.glsl#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/tools/gpuinfo/glsl/buf_cacheline_size.yaml#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/glsl/buf_cacheline_size.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/vulkan/tools/gpuinfo/glsl/reg_count.glsl#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/glsl/reg_count.glsl#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/tools/gpuinfo/glsl/reg_count.yaml#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/glsl/reg_count.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/vulkan/tools/gpuinfo/glsl/tex_bandwidth.glsl#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/glsl/tex_bandwidth.glsl#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/tools/gpuinfo/glsl/tex_bandwidth.yaml#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/glsl/tex_bandwidth.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/vulkan/tools/gpuinfo/glsl/tex_cacheline_concurr.glsl#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/glsl/tex_cacheline_concurr.glsl#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/tools/gpuinfo/glsl/tex_cacheline_concurr.yaml#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/glsl/tex_cacheline_concurr.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/vulkan/tools/gpuinfo/glsl/warp_size.glsl#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/glsl/warp_size.glsl#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/tools/gpuinfo/glsl/warp_size.yaml#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/glsl/warp_size.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/vulkan/tools/gpuinfo/include/app.h#L20`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/include/app.h#L20) | C/C++/CUDA implementation or interface: App, App. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `App` (L20), `App` (L20). |
| [`backends/vulkan/tools/gpuinfo/include/architecture.h#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/include/architecture.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/tools/gpuinfo/include/buffers.h#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/include/buffers.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/tools/gpuinfo/include/stats.h#L42`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/include/stats.h#L42) | C/C++/CUDA implementation or interface: AvgStats, AvgStats, NTapAvgStats, NTapAvgStats, DtJumpFinder. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `AvgStats` (L42), `AvgStats` (L42), `NTapAvgStats` (L62), `NTapAvgStats` (L62), `DtJumpFinder` (L91). |
| [`backends/vulkan/tools/gpuinfo/include/textures.h#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/include/textures.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/tools/gpuinfo/include/utils.h#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/include/utils.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/tools/gpuinfo/src/main.cpp#L1`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/src/main.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/tools/gpuinfo/targets.bzl#L6`](../../../../OSS/executorch/backends/vulkan/tools/gpuinfo/targets.bzl#L6) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L6). |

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

**Coverage ledger:** 22 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
