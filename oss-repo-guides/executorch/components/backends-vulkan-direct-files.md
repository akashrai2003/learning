# Backends / Vulkan Direct Files

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 9

## Component responsibility

This study unit covers `backends/vulkan` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/vulkan/BUCK#L1`](../../../../OSS/executorch/backends/vulkan/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/vulkan/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/vulkan/README.md#L1`](../../../../OSS/executorch/backends/vulkan/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`backends/vulkan/__init__.py#L1`](../../../../OSS/executorch/backends/vulkan/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/vulkan/custom_ops_lib.py#L21`](../../../../OSS/executorch/backends/vulkan/custom_ops_lib.py#L21) | Reverses the packing performed in quantized_linear.pack_4bit_weight_tensor **Symbols:** `prepack_impl` (L21), `conv_with_clamp_impl` (L35), `conv_with_clamp_out_impl` (L77), `conv2d_with_epilogue_impl` (L118), `grid_priors_impl` (L177), `grid_priors_out_impl` (L201), `linear_qcs4w` (L222), `unpack_4bit_weight_tensor` (L269). |
| [`backends/vulkan/op_registry.py#L24`](../../../../OSS/executorch/backends/vulkan/op_registry.py#L24) | Only support copy.default when it's a no-op (same dtype and shape). **Symbols:** `allow_node` (L24), `OpFeatures` (L28), `__init__` (L59), `check_dtypes` (L106), `make_op_repsets` (L117), `update_features` (L141), `features_decorator` (L142), `update_features_impl` (L143). |
| [`backends/vulkan/targets.bzl#L7`](../../../../OSS/executorch/backends/vulkan/targets.bzl#L7) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `get_vulkan_compiler_flags` (L7), `get_vulkan_preprocessor_flags` (L22), `get_labels` (L84), `get_platforms` (L90), `vulkan_spv_shader_lib` (L93), `define_common_targets` (L159). |
| [`backends/vulkan/utils.py#L76`](../../../../OSS/executorch/backends/vulkan/utils.py#L76) | Wrapper around a list of DtypeSet with broadcasting semantics. **Symbols:** `DtypeSetList` (L76), `__init__` (L82), `__len__` (L87), `__getitem__` (L90), `is_empty` (L98), `any_constrained` (L101), `is_torch_op_node` (L114), `is_dequant_node` (L126). |
| [`backends/vulkan/vulkan_preprocess.py#L64`](../../../../OSS/executorch/backends/vulkan/vulkan_preprocess.py#L64) | Python module: _any_op, allowed_op_types, apply_passes, _parse_external_constants_max_data_bytes, parse_compile_spec, VulkanBackend. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `_any_op` (L64), `allowed_op_types` (L68), `apply_passes` (L73), `_parse_external_constants_max_data_bytes` (L98), `parse_compile_spec` (L109), `VulkanBackend` (L155), `preprocess` (L158). |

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

**Coverage ledger:** 9 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
