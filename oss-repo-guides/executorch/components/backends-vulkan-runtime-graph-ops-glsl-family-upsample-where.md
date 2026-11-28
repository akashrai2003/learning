# Backends / Vulkan / Runtime / Graph / Ops / Glsl File Family Upsample Where

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 20

## Component responsibility

This study unit covers `backends/vulkan/runtime/graph/ops/glsl` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/vulkan/runtime/graph/ops/glsl/upsample_2d.glsl#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/upsample_2d.glsl#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/runtime/graph/ops/glsl/upsample_2d.yaml#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/upsample_2d.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/vulkan/runtime/graph/ops/glsl/var_buffer.glsl#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/var_buffer.glsl#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/runtime/graph/ops/glsl/var_buffer.yaml#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/var_buffer.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/vulkan/runtime/graph/ops/glsl/var_texture3d.glsl#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/var_texture3d.glsl#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/runtime/graph/ops/glsl/var_texture3d.yaml#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/var_texture3d.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/vulkan/runtime/graph/ops/glsl/view_buffer.glsl#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/view_buffer.glsl#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/runtime/graph/ops/glsl/view_buffer.yaml#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/view_buffer.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/vulkan/runtime/graph/ops/glsl/view_convert_buffer.glsl#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/view_convert_buffer.glsl#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/runtime/graph/ops/glsl/view_convert_buffer.yaml#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/view_convert_buffer.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/vulkan/runtime/graph/ops/glsl/view_convert_texture.glsl#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/view_convert_texture.glsl#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/runtime/graph/ops/glsl/view_convert_texture.yaml#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/view_convert_texture.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/vulkan/runtime/graph/ops/glsl/view_texture.glsl#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/view_texture.glsl#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/runtime/graph/ops/glsl/view_texture.yaml#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/view_texture.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/vulkan/runtime/graph/ops/glsl/warp.glsl#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/warp.glsl#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/runtime/graph/ops/glsl/warp.yaml#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/warp.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/vulkan/runtime/graph/ops/glsl/warp_blend.glsl#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/warp_blend.glsl#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/runtime/graph/ops/glsl/warp_blend.yaml#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/warp_blend.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/vulkan/runtime/graph/ops/glsl/where.glsl#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/where.glsl#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/runtime/graph/ops/glsl/where.yaml#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/glsl/where.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |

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

**Coverage ledger:** 20 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
