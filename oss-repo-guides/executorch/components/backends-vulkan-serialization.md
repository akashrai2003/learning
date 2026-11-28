# Backends / Vulkan / Serialization

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 6

## Component responsibility

This study unit covers `backends/vulkan/serialization` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/vulkan/serialization/BUCK#L1`](../../../../OSS/executorch/backends/vulkan/serialization/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/serialization/schema.fbs#L1`](../../../../OSS/executorch/backends/vulkan/serialization/schema.fbs#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/serialization/targets.bzl#L3`](../../../../OSS/executorch/backends/vulkan/serialization/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`backends/vulkan/serialization/vulkan_graph_builder.py#L47`](../../../../OSS/executorch/backends/vulkan/serialization/vulkan_graph_builder.py#L47) | Python module: VkGraphBuilder, __init__, get_constant, get_param_tensor, maybe_add_constant_tensor, create_node_value. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `VkGraphBuilder` (L47), `__init__` (L48), `get_constant` (L104), `get_param_tensor` (L122), `maybe_add_constant_tensor` (L144), `create_node_value` (L198), `create_null_value` (L232), `get_or_create_scalar_value` (L237). |
| [`backends/vulkan/serialization/vulkan_graph_schema.py#L19`](../../../../OSS/executorch/backends/vulkan/serialization/vulkan_graph_schema.py#L19) | Please refer to fbcode/caffe2/executorch/backends/vulkan/serialization/schema/schema.fbs for the schema definitions **Symbols:** `OperatorCall` (L19), `VkDataType` (L25), `VkStorageType` (L37), `__str__` (L43), `VkMemoryLayout` (L47), `__str__` (L59), `VkTensor` (L64), `Null` (L75). |
| [`backends/vulkan/serialization/vulkan_graph_serialize.py#L54`](../../../../OSS/executorch/backends/vulkan/serialization/vulkan_graph_serialize.py#L54) | Apply ``sub`` to everything in ``text`` that is not a JSON string. **Symbols:** `_rewrite_outside_strings` (L54), `_python_json_to_flatc_json` (L70), `replace` (L75), `_flatc_json_to_python_json` (L90), `convert_to_flatbuffer` (L99), `flatbuffer_to_vk_graph` (L119), `extract_vk_flatbuffer` (L141), `VulkanDelegateHeader` (L151). |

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

**Coverage ledger:** 6 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
