# Backends / Arm / Test / Tester

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 8

## Component responsibility

This study unit covers `backends/arm/test/tester` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/arm/test/tester/__init__.py#L1`](../../../../OSS/executorch/backends/arm/test/tester/__init__.py#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/arm/test/tester/analyze_output_utils.py#L24`](../../../../OSS/executorch/backends/arm/test/tester/analyze_output_utils.py#L24) | Test/support file: _ensure_tensor, _print_channels, _print_elements, print_error_diffs, dump_error_output. Read the fixture, assertion and implementation contract together. **Symbols:** `_ensure_tensor` (L24), `_print_channels` (L32), `_print_elements` (L91), `print_error_diffs` (L128), `dump_error_output` (L300), `calculate_rel_frobenius_and_cosine_similarity` (L345), `compare_rel_frobenius_and_cosine_similarity` (L363). |
| [`backends/arm/test/tester/arm_tester.py#L113`](../../../../OSS/executorch/backends/arm/test/tester/arm_tester.py#L113) | Test/support file: _adjust_tosa_aarch64_atol, _dump_lowered_modules_artifact, _get_default_edge_compile_config, Partition, dump_artifact. Read the fixture, assertion and implementation contract together. **Symbols:** `_adjust_tosa_aarch64_atol` (L113), `_dump_lowered_modules_artifact` (L127), `_get_default_edge_compile_config` (L170), `Partition` (L176), `dump_artifact` (L177), `ToEdgeTransformAndLower` (L189), `__init__` (L190), `dump_artifact` (L209). |
| [`backends/arm/test/tester/pte_diff_utils.py#L33`](../../../../OSS/executorch/backends/arm/test/tester/pte_diff_utils.py#L33) | Test/support file: _format_size, _numeric_values_close, _tensor_bytes, _tensor_payload_within_tolerance, _referenced_backend_delegate_payloads. Read the fixture, assertion and implementation contract together. **Symbols:** `_format_size` (L33), `_numeric_values_close` (L41), `_tensor_bytes` (L65), `_tensor_payload_within_tolerance` (L82), `_referenced_backend_delegate_payloads` (L130), `pte_diff_within_tolerance` (L148), `_tosa_delegate_payloads` (L262), `_tosa_op_names` (L278). |
| [`backends/arm/test/tester/quantize.py#L20`](../../../../OSS/executorch/backends/arm/test/tester/quantize.py#L20) | Test/support file: ArmQuantize, supports_dynamic_shapes, __init__, run. Read the fixture, assertion and implementation contract together. **Symbols:** `ArmQuantize` (L20), `supports_dynamic_shapes` (L21), `__init__` (L24), `run` (L46). |
| [`backends/arm/test/tester/serialize.py#L30`](../../../../OSS/executorch/backends/arm/test/tester/serialize.py#L30) | Test/support file: Serialize, __init__, run, run_artifact. Read the fixture, assertion and implementation contract together. **Symbols:** `Serialize` (L30), `__init__` (L31), `run` (L57), `run_artifact` (L62). |
| [`backends/arm/test/tester/test_pipeline.py#L84`](../../../../OSS/executorch/backends/arm/test/tester/test_pipeline.py#L84) | Test/support file: _has_quantizable_inputs, PipelineStage, __init__, __call__, update. Read the fixture, assertion and implementation contract together. **Symbols:** `_has_quantizable_inputs` (L84), `PipelineStage` (L91), `__init__` (L94), `__call__` (L101), `update` (L108), `BasePipeline` (L116), `_normalize_ops` (L138), `__init__` (L145). |
| [`backends/arm/test/tester/test_quantize.py#L16`](../../../../OSS/executorch/backends/arm/test/tester/test_quantize.py#L16) | Test/support file: Add, forward, _quantize, test_arm_quantize_preserves_dynamic_input_shape, test_arm_quantize_preserves_shared_dynamic_input_shape. Read the fixture, assertion and implementation contract together. **Symbols:** `Add` (L16), `forward` (L17), `_quantize` (L21), `test_arm_quantize_preserves_dynamic_input_shape` (L39), `test_arm_quantize_preserves_shared_dynamic_input_shape` (L52). |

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

**Coverage ledger:** 8 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
