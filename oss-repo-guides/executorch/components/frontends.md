# Frontends

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 17

## Component responsibility

This study unit covers `frontends` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`frontends/__init__.py`](../../../../OSS/executorch/frontends/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`frontends/fused_quant/BUCK#L1`](../../../../OSS/executorch/frontends/fused_quant/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`frontends/fused_quant/README.md#L225`](../../../../OSS/executorch/frontends/fused_quant/README.md#L225) | Documentation contract or workflow; connect its guidance to the implementation, example and test. **Symbols:** `get_my_backend_recipe` (L225), `edge_passes` (L228). |
| [`frontends/fused_quant/__init__.py#L1`](../../../../OSS/executorch/frontends/fused_quant/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`frontends/fused_quant/colorer.py#L19`](../../../../OSS/executorch/frontends/fused_quant/colorer.py#L19) | Whether a backend has claimed this node. **Symbols:** `is_colored` (L19), `ColorerBase` (L28), `__init__` (L64), `can_lower` (L69), `call` (L78), `ReleaseClaims` (L91), `call` (L105). |
| [`frontends/fused_quant/quantizer/__init__.py#L1`](../../../../OSS/executorch/frontends/fused_quant/quantizer/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`frontends/fused_quant/quantizer/quantizer.py#L43`](../../../../OSS/executorch/frontends/fused_quant/quantizer/quantizer.py#L43) | A torchao Quantizer that also fuses. **Symbols:** `annotate_input_qspec_map` (L43), `annotate_output_qspec` (L51), `QuantizerBase` (L57), `validate` (L60), `annotate` (L64), `fuse` (L69), `preserved_ops` (L75), `OpQuantizer` (L80). |
| [`frontends/fused_quant/quick_start.py#L29`](../../../../OSS/executorch/frontends/fused_quant/quick_start.py#L29) | Quantize a small model for the portable kernels with the fused_quant recipe. **Symbols:** `ConvNet` (L29), `__init__` (L30), `forward` (L35), `weight_spec` (L48), `main` (L65). |
| [`frontends/fused_quant/recipe.py#L28`](../../../../OSS/executorch/frontends/fused_quant/recipe.py#L28) | The prepared model's own buffers, without the observers' statistics. **Symbols:** `_model_buffers` (L28), `_BufferRestore` (L42), `__init__` (L45), `save` (L48), `restore` (L54), `get_fused_quant_quantization_recipe` (L62), `get_fused_quant_aten_transform_passes` (L85), `fuse` (L91). |
| [`frontends/fused_quant/targets.bzl#L5`](../../../../OSS/executorch/frontends/fused_quant/targets.bzl#L5) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L5). |
| [`frontends/fused_quant/test/BUCK#L1`](../../../../OSS/executorch/frontends/fused_quant/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`frontends/fused_quant/test/__init__.py#L1`](../../../../OSS/executorch/frontends/fused_quant/test/__init__.py#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`frontends/fused_quant/test/targets.bzl#L3`](../../../../OSS/executorch/frontends/fused_quant/test/targets.bzl#L3) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L3). |
| [`frontends/fused_quant/test/test_colorer.py#L35`](../../../../OSS/executorch/frontends/fused_quant/test/test_colorer.py#L35) | Test/support file: _build_relu_add_program, _tagged, _build_two_relu_program, _fused_quant_targets, ReluOnlyColorer. Read the fixture, assertion and implementation contract together. **Symbols:** `_build_relu_add_program` (L35), `_tagged` (L62), `_build_two_relu_program` (L70), `_fused_quant_targets` (L95), `ReluOnlyColorer` (L104), `__init__` (L105), `can_lower` (L108), `SecondReluColorer` (L112). |
| [`frontends/fused_quant/test/test_quantizer.py#L30`](../../../../OSS/executorch/frontends/fused_quant/test/test_quantizer.py#L30) | Test/support file: _qconfig, _core_quantizer, _quantize, _Unary, __init__. Read the fixture, assertion and implementation contract together. **Symbols:** `_qconfig` (L30), `_core_quantizer` (L55), `_quantize` (L63), `_Unary` (L75), `__init__` (L76), `forward` (L80), `_Binary` (L84), `__init__` (L85). |
| [`frontends/fused_quant/test/test_quick_start.py#L14`](../../../../OSS/executorch/frontends/fused_quant/test/test_quick_start.py#L14) | Test/support file: QuickStartTest, test_saves_a_program_that_tracks_the_float_model. Read the fixture, assertion and implementation contract together. **Symbols:** `QuickStartTest` (L14), `test_saves_a_program_that_tracks_the_float_model` (L15). |
| [`frontends/fused_quant/test/test_recipe.py#L52`](../../../../OSS/executorch/frontends/fused_quant/test/test_recipe.py#L52) | Test/support file: ConvReluLinear, __init__, forward, CallCounter, __init__. Read the fixture, assertion and implementation contract together. **Symbols:** `ConvReluLinear` (L52), `__init__` (L53), `forward` (L59), `CallCounter` (L64), `__init__` (L67), `forward` (L72), `SoftmaxAttention` (L77), `forward` (L80). |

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

**Coverage ledger:** 17 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
