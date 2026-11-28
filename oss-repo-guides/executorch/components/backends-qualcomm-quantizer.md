# Backends / Qualcomm / Quantizer

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 18

## Component responsibility

This study unit covers `backends/qualcomm/quantizer` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

### Quantization is a graph annotation plus a backend contract

[`QnnQuantizer`](../../../../OSS/executorch/backends/qualcomm/quantizer/quantizer.py#L338-L435) describes which module/operator families receive QNN-compatible quantization configs. Its `annotate` and `validate` paths must agree: annotations express observer/fake-quant and scale/zero-point intent; validation rejects graph regions that cannot be represented by the selected QNN mode. `QuantDtype` and `ModuleQConfig` define the quantization types/configuration vocabulary consumed by recipes and quantization passes.

Trace one linear/conv node from model module predicate → qconfig → observer/calibration or PTQ recipe → quantized FX/export graph → QNN partition/compiler. Record weight/activation bit width, signedness, scale granularity, axis, bias behavior and accumulator type. Quantization affects supported partition patterns and kernel numeric behavior; it is not a final cast.

Compare the QNN qconfig with the reference/eager graph and the compiled delegate's output. Use calibration inputs representative of deployment, compare accuracy at the task level, and separately test graph support/serialization. Do not relax tolerance until you can attribute error to the quantization scheme rather than a graph-rewrite or backend issue.

Start with the [QNN partitioner](backends-qualcomm-partition.md) and [runtime](backends-qualcomm-runtime.md). The root [backend route](../README.md#backend-and-quantization-route-qualcomm-qnn-as-a-concrete-example) connects these files to export and `.pte` execution.

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/qualcomm/quantizer/BUCK#L1`](../../../../OSS/executorch/backends/qualcomm/quantizer/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/qualcomm/quantizer/README.md#L48`](../../../../OSS/executorch/backends/qualcomm/quantizer/README.md#L48) | Thank you for contributing to Qualcomm AI Engine Direct delegate for ExecuTorch. Reading and following these guidelines will help you quickly get the essentials of annotating an operator in `QnnQuantizer` to unblock your **Symbols:** `register_annotator` (L48), `_wrap` (L49), `GeneralOpDef` (L80), `annotate` (L82), `validate` (L86), `annotate` (L100), `ptq_per_channel_quant_config` (L113), `Conv2d` (L158). |
| [`backends/qualcomm/quantizer/annotators/__init__.py`](../../../../OSS/executorch/backends/qualcomm/quantizer/annotators/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`backends/qualcomm/quantizer/annotators/htp_rules.py#L64`](../../../../OSS/executorch/backends/qualcomm/quantizer/annotators/htp_rules.py#L64) | Entry point for registry_loader.load_backend_rules("htp"). **Symbols:** `get_rules` (L64), `get_constraint_cache` (L71), `register_annotator` (L75), `_wrap` (L76), `validate_lpbq_support` (L92), `validate_16a16w_support` (L97), `Abs` (L103), `Add` (L111). |
| [`backends/qualcomm/quantizer/annotators/lpai_rules.py#L55`](../../../../OSS/executorch/backends/qualcomm/quantizer/annotators/lpai_rules.py#L55) | Entry point for registry_loader.load_backend_rules("htp"). **Symbols:** `get_rules` (L55), `get_constraint_cache` (L62), `register_annotator` (L66), `_wrap` (L67), `Add` (L87), `annotate` (L89), `Amax` (L94), `Amin` (L99). |
| [`backends/qualcomm/quantizer/backend_opinfo_adapter.py#L26`](../../../../OSS/executorch/backends/qualcomm/quantizer/backend_opinfo_adapter.py#L26) | Looks for the SDK's op info again, once the SDK has been set up. **Symbols:** `add_qnn_python_path` (L26), `_load_backend_opinfo` (L51), `_NoOpBackendOpInfo` (L82), `__init__` (L83), `get_all_supported_ops` (L86), `get_op_info` (L89), `_warn_once_about_the_fallback` (L93), `_get_backend_opinfo_cached` (L104). |
| [`backends/qualcomm/quantizer/conv_bn.py#L85`](../../../../OSS/executorch/backends/qualcomm/quantizer/conv_bn.py#L85) | Partition-level annotation for conv + batchnorm under QAT. **Symbols:** `_sole_user` (L85), `_bn_output` (L89), `_materialize_conv_bias` (L99), `_annotate_partition` (L136), `annotate_conv_bn_partitions` (L174). |
| [`backends/qualcomm/quantizer/custom_annotation.py#L33`](../../../../OSS/executorch/backends/qualcomm/quantizer/custom_annotation.py#L33) | QNN does not support int32 -> signed 16bit quant **Symbols:** `annotate_eurobert` (L33), `annotate_mimi_decoder` (L62), `annotate_kv_8bit` (L94), `annotate_matmul` (L109), `annotate_cat` (L124), `annotate_rms_norm` (L144), `annotate_single_in_single_out` (L162), `annotate_single_in_share_out` (L175). |
| [`backends/qualcomm/quantizer/observers/concat_observer.py#L19`](../../../../OSS/executorch/backends/qualcomm/quantizer/observers/concat_observer.py#L19) | Fetch maximum data range of all tensors to be concatenated **Symbols:** `ConcatObserver` (L19), `__init__` (L24), `__deepcopy__` (L58), `_collect_input_observers` (L75), `forward` (L85), `calculate_qparams` (L111), `ConcatFakeQuantize` (L115), `__init__` (L119). |
| [`backends/qualcomm/quantizer/observers/per_block_param_observer.py#L20`](../../../../OSS/executorch/backends/qualcomm/quantizer/observers/per_block_param_observer.py#L20) | Python module: PerBlockParamObserver, __init__, forward, calculate_qparams, PerBlockParamFakeQuantize, __init__. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `PerBlockParamObserver` (L20), `__init__` (L21), `forward` (L46), `calculate_qparams` (L76), `PerBlockParamFakeQuantize` (L96), `__init__` (L97), `forward` (L125), `calculate_qparams` (L142). |
| [`backends/qualcomm/quantizer/observers/per_channel_param_observer.py#L16`](../../../../OSS/executorch/backends/qualcomm/quantizer/observers/per_channel_param_observer.py#L16) | Minimize quantization loss caused by outlier via linear search. More details can be found at https://arxiv.org/pdf/2209.13325 **Symbols:** `lift_floored_scales` (L16), `PerChannelParamObserverWithLossEvaluation` (L31), `__init__` (L36), `to_ch_axis` (L71), `mse` (L76), `cosine` (L80), `loss_fn` (L86), `line_search` (L98). |
| [`backends/qualcomm/quantizer/qconfig.py#L39`](../../../../OSS/executorch/backends/qualcomm/quantizer/qconfig.py#L39) | Python module: QuantizationConfig, _derived_bias_quant_spec, _derive_bias_qparams_fn, get_fp16a8w_qnn_ptq_config, get_fp16a8w_per_channel_quant_config, get_fp16a8w_qnn_qat_config. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `QuantizationConfig` (L39), `_derived_bias_quant_spec` (L48), `_derive_bias_qparams_fn` (L49), `get_fp16a8w_qnn_ptq_config` (L113), `get_fp16a8w_per_channel_quant_config` (L146), `get_fp16a8w_qnn_qat_config` (L172), `get_fp16a8w_qat_per_channel_quant_config` (L219), `get_8a8w_qnn_ptq_config` (L251). |
| [`backends/qualcomm/quantizer/quant_recipe.py#L31`](../../../../OSS/executorch/backends/qualcomm/quantizer/quant_recipe.py#L31) | Defines the quantization granularity levels: **Symbols:** `extract_node_metadata_mapping` (L31), `QuantGranularity` (L41), `QuantizationStrategy` (L54), `__init__` (L74), `_matches` (L105), `get_quant_config` (L108), `ByNodeTarget` (L148), `__init__` (L157). |
| [`backends/qualcomm/quantizer/quantizer.py#L99`](../../../../OSS/executorch/backends/qualcomm/quantizer/quantizer.py#L99) | bits of activation and bits of weight **Symbols:** `QuantDtype` (L99), `ModuleQConfig` (L230), `__post_init__` (L240), `QnnQuantizer` (L338), `__init__` (L382), `recipe` (L436), `_get_quant_range` (L439), `_get_candidates_with_infinity_args` (L464). |
| [`backends/qualcomm/quantizer/registry_loader.py#L17`](../../../../OSS/executorch/backends/qualcomm/quantizer/registry_loader.py#L17) | Python module: load_backend_rules_and_constraints. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `load_backend_rules_and_constraints` (L17). |
| [`backends/qualcomm/quantizer/rules.py#L30`](../../../../OSS/executorch/backends/qualcomm/quantizer/rules.py#L30) | Given a list of nodes (that represents an operator pattern), **Symbols:** `_mark_nodes_as_annotated` (L30), `_is_annotated` (L37), `_is_float_tensor` (L51), `annotate_in_out_obs_sharing_op` (L64), `annotate_single_in_share_out` (L93), `annotate_single_in` (L119), `annotate_single_in_single_out` (L137), `annotate_binary` (L162). |
| [`backends/qualcomm/quantizer/targets.bzl#L3`](../../../../OSS/executorch/backends/qualcomm/quantizer/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`backends/qualcomm/quantizer/validators.py#L28`](../../../../OSS/executorch/backends/qualcomm/quantizer/validators.py#L28) | Normalized view of QuantConstraintInfo for a single tensor port. **Symbols:** `TensorQuantConstraint` (L28), `PortDatatypeConstraints` (L44), `NormalizedConstraints` (L59), `ConstraintCache` (L70), `__init__` (L71), `get` (L74), `put` (L77), `_get_qnn_datatype` (L81). |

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

**Coverage ledger:** 18 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 58 — ExecuTorch Quantization, Delegates, and Edge Deployment](../../../originals/pytorch-systems-and-deployment-curriculum/modules/58-executorch-quantization-delegates-and-edge.md)

### Combined weekly plans
- [Week 29: ExecuTorch export and a host edge baseline](../../../weeks/week-29.md)
