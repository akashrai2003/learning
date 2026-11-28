# Backends / Arm / Test / Runtime

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 7

## Component responsibility

This study unit covers `backends/arm/test/runtime` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/arm/test/runtime/_vgf_runtime_test_utils.py#L58`](../../../../OSS/executorch/backends/arm/test/runtime/_vgf_runtime_test_utils.py#L58) | Test/support file: runtime_available, ensure_vgf_runtime, ensure_glslc, _model_converter_supports_vgf_tests, xfail_if_model_converter_below_minimum_version. Read the fixture, assertion and implementation contract together. **Symbols:** `runtime_available` (L58), `ensure_vgf_runtime` (L64), `ensure_glslc` (L69), `_model_converter_supports_vgf_tests` (L75), `xfail_if_model_converter_below_minimum_version` (L103), `find_single_vgf_json` (L108), `find_single_vgf_file` (L119), `_require_vgf_dump_executable` (L130). |
| [`backends/arm/test/runtime/test_vgf_aliasing_runtime.py#L26`](../../../../OSS/executorch/backends/arm/test/runtime/test_vgf_aliasing_runtime.py#L26) | Test/support file: _ThreesModule, forward, _SamplerGraphConsumer, forward, _GraphSamplerGraphConsumer. Read the fixture, assertion and implementation contract together. **Symbols:** `_ThreesModule` (L26), `forward` (L27), `_SamplerGraphConsumer` (L32), `forward` (L33), `_GraphSamplerGraphConsumer` (L44), `forward` (L45), `test_tensor_buffer_alias_group_executes_correctly` (L60), `test_tensor_image_alias_group_executes_correctly` (L80). |
| [`backends/arm/test/runtime/test_vgf_combinations_runtime.py#L28`](../../../../OSS/executorch/backends/arm/test/runtime/test_vgf_combinations_runtime.py#L28) | Test/support file: _has_alias_pair, _has_alias_relations, _ComputeComputeThrees, forward, _GraphComputeComputeThrees. Read the fixture, assertion and implementation contract together. **Symbols:** `_has_alias_pair` (L28), `_has_alias_relations` (L36), `_ComputeComputeThrees` (L42), `forward` (L43), `_GraphComputeComputeThrees` (L48), `forward` (L49), `_ComputeGraphGraphThrees` (L55), `forward` (L56). |
| [`backends/arm/test/runtime/test_vgf_multi_segment_runtime.py#L27`](../../../../OSS/executorch/backends/arm/test/runtime/test_vgf_multi_segment_runtime.py#L27) | Test/support file: _GraphThenShader, forward, _ShaderThenGraph, forward, _GraphShaderGraph. Read the fixture, assertion and implementation contract together. **Symbols:** `_GraphThenShader` (L27), `forward` (L28), `_ShaderThenGraph` (L38), `forward` (L39), `_GraphShaderGraph` (L46), `forward` (L47), `_ShaderGraphShader` (L55), `forward` (L56). |
| [`backends/arm/test/runtime/test_vgf_runtime_test_utils.py#L18`](../../../../OSS/executorch/backends/arm/test/runtime/test_vgf_runtime_test_utils.py#L18) | Test/support file: _make_executable, test_vgf_dump_is_resolved_next_to_model_converter, test_load_vgf_json_does_not_select_vgf_dump_from_path, fake_run, test_load_vgf_json_rejects_missing_sibling_vgf_dump. Read the fixture, assertion and implementation contract together. **Symbols:** `_make_executable` (L18), `test_vgf_dump_is_resolved_next_to_model_converter` (L23), `test_load_vgf_json_does_not_select_vgf_dump_from_path` (L45), `fake_run` (L77), `test_load_vgf_json_rejects_missing_sibling_vgf_dump` (L102). |
| [`backends/arm/test/runtime/test_vgf_sampler_image_runtime.py#L26`](../../../../OSS/executorch/backends/arm/test/runtime/test_vgf_sampler_image_runtime.py#L26) | Test/support file: _IdentitySampler, forward, _GraphConsumerSampler, forward, test_sampled_image_to_tensor_identity_read. Read the fixture, assertion and implementation contract together. **Symbols:** `_IdentitySampler` (L26), `forward` (L27), `_GraphConsumerSampler` (L37), `forward` (L38), `test_sampled_image_to_tensor_identity_read` (L52), `test_sampled_image_exact_texel_center_reads` (L63), `test_sampled_image_linear_interpolation_probe` (L74), `test_storage_image_output_can_round_trip_to_graph_tensor` (L84). |
| [`backends/arm/test/runtime/test_vgf_tensor_buffer_runtime.py#L29`](../../../../OSS/executorch/backends/arm/test/runtime/test_vgf_tensor_buffer_runtime.py#L29) | Test/support file: _IdentityGridSample, forward, _GraphToShader, forward, _ShaderToGraph. Read the fixture, assertion and implementation contract together. **Symbols:** `_IdentityGridSample` (L29), `forward` (L30), `_GraphToShader` (L40), `forward` (L41), `_ShaderToGraph` (L51), `forward` (L52), `_EndToEnd` (L59), `forward` (L60). |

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
