# Backends / Arm / Quantizer

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 7

## Component responsibility

This study unit covers `backends/arm/quantizer` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/arm/quantizer/BUCK#L1`](../../../../OSS/executorch/backends/arm/quantizer/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/arm/quantizer/__init__.py#L1`](../../../../OSS/executorch/backends/arm/quantizer/__init__.py#L1) | Expose quantizer APIs and load optional quantized kernels. |
| [`backends/arm/quantizer/arm_quantizer.py#L123`](../../../../OSS/executorch/backends/arm/quantizer/arm_quantizer.py#L123) | Temporarily prefer TABLE lowering while preparing a quantized graph. **Symbols:** `_prefer_table_for_quantized_leaky_relu` (L123), `_wrap_vgf_quantization_config` (L150), `get_cond_while_submodules_ao` (L168), `get_symmetric_quantization_config` (L191), `get_vgf_snorm_quantization_config` (L329), `get_uint8_io_quantization_config` (L371), `get_symmetric_a8w4_quantization_config` (L417), `get_symmetric_a16w8_quantization_config` (L426). |
| [`backends/arm/quantizer/arm_quantizer_utils.py#L47`](../../../../OSS/executorch/backends/arm/quantizer/arm_quantizer_utils.py#L47) | Provide utilities for quantization annotations. **Symbols:** `is_annotated` (L47), `is_output_annotated` (L63), `mark_node_as_annotated` (L80), `has_float_output` (L101), `_mark_node_as_quantized` (L108), `_derive_bias_qparams_fn` (L131), `_get_int32_bias_qspec` (L147), `_get_int32_per_channel_bias_qspec` (L157). |
| [`backends/arm/quantizer/quantization_annotator.py#L52`](../../../../OSS/executorch/backends/arm/quantizer/quantization_annotator.py#L52) | Provide quantization annotation logic for Arm backends. **Symbols:** `_is_fused_moving_avg_obs_fake_quant_ctor` (L52), `_QuantProperty` (L59), `_OpQuantProperties` (L68), `__init__` (L79), `_QParams` (L84), `_as_list` (L91), `_adjust_weight_qspec_for_conv_transpose` (L109), `_is_ok_for_quantization` (L193). |
| [`backends/arm/quantizer/quantization_config.py#L30`](../../../../OSS/executorch/backends/arm/quantizer/quantization_config.py#L30) | Provide quantization configuration helpers for the Arm backend. **Symbols:** `_is_canonical_flow_offset_grid_sampler` (L30), `matches_axis` (L114), `QuantizationConfig` (L149), `get_input_act_qspec` (L169), `get_output_act_qspec` (L199), `get_weight_qspec` (L230), `get_bias_qspec` (L256), `_derive_qparams_fn` (L289). |
| [`backends/arm/quantizer/quantizer_support.py#L21`](../../../../OSS/executorch/backends/arm/quantizer/quantizer_support.py#L21) | Returns the cartesian product of the given pattern lists. **Symbols:** `combo_pattern` (L21), `ReluFusedPatternCheck` (L26), `check_pattern` (L28), `check_quantization_config` (L41), `ArithmeticFloatInputsCheck` (L56), `check_pattern` (L58), `PowTensorTensorPositiveBaseCheck` (L74), `check_pattern` (L84). |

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
