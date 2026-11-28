# Backends / Samsung / Quantizer

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 6

## Component responsibility

This study unit covers `backends/samsung/quantizer` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/samsung/quantizer/__init__.py#L1`](../../../../OSS/executorch/backends/samsung/quantizer/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/samsung/quantizer/annotator.py#L36`](../../../../OSS/executorch/backends/samsung/quantizer/annotator.py#L36) | Python module: register_annotator, decorator, annotate, _is_annotated, _is_fake_tensor, _is_float_tensor. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `register_annotator` (L36), `decorator` (L37), `annotate` (L44), `_is_annotated` (L58), `_is_fake_tensor` (L69), `_is_float_tensor` (L78), `_mark_nodes_as_annotated` (L90), `annotate_placeholder` (L98). |
| [`backends/samsung/quantizer/custom_annotation.py#L31`](../../../../OSS/executorch/backends/samsung/quantizer/custom_annotation.py#L31) | Annotate a 2-input op with per-input activation qspecs. **Symbols:** `annotate_2in1out_for_mul` (L31), `annotate_2_binary_inputs` (L36), `annotate_2in1out_wo_SharedQuant` (L91), `annotate_cat` (L97), `annotate_index_put` (L130), `annotate_1in1out` (L141), `annotate_from_index_put_to_matmul_input` (L161), `annotate_conv2d` (L187). |
| [`backends/samsung/quantizer/observers.py#L14`](../../../../OSS/executorch/backends/samsung/quantizer/observers.py#L14) | Clipping min/max range as MSE of weights, for SpinQuant + A16W4 only, because **Symbols:** `PerChannelClippingObserver` (L14), `__init__` (L23), `reset_min_max_vals` (L52), `mse_per_ch` (L56), `reshape_as_ch_axis` (L64), `cal_loss` (L70), `optim_range` (L82), `forward` (L99). |
| [`backends/samsung/quantizer/qconfig.py#L25`](../../../../OSS/executorch/backends/samsung/quantizer/qconfig.py#L25) | Python module: Precision, QuantizationConfig, get_quant_config, _get_activation_qspec, _get_weight_qspec, get_a8w8_enn_quant_config. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `Precision` (L25), `QuantizationConfig` (L32), `get_quant_config` (L39), `_get_activation_qspec` (L68), `_get_weight_qspec` (L97), `get_a8w8_enn_quant_config` (L152), `get_a16w4_enn_quant_config` (L176), `get_a16w8_enn_quant_config` (L207). |
| [`backends/samsung/quantizer/quantizer.py#L20`](../../../../OSS/executorch/backends/samsung/quantizer/quantizer.py#L20) | Python module: EnnQuantizer, __init__, setup_precision, transform_for_annotation, setup_quant_params, annotate. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `EnnQuantizer` (L20), `__init__` (L22), `setup_precision` (L32), `transform_for_annotation` (L36), `setup_quant_params` (L39), `annotate` (L54), `_annotate` (L59), `add_custom_quant_annotations` (L69). |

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
