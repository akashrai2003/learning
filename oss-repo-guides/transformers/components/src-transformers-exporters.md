# Src / Transformers / Exporters

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 23

## Component responsibility

This package/module participates in the Transformers runtime. Read the file map from entry point to helper, record input/output types, optional dependencies and state ownership, then find its closest tests and public callers.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`src/transformers/exporters/__init__.py`#L1](../../../../OSS/transformers/src/transformers/exporters/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/exporters/auto.py`#L39](../../../../OSS/transformers/src/transformers/exporters/auto.py#L39) | Auto exporter factory for HuggingFace exporters.; key declarations: ExportBackend, register_backend, _backend_for, _resolve_class, get_exporter_class, get_runner_class, AutoExportConfig, AutoHfExporter **Declarations:** `ExportBackend` (L39), `register_backend` (L61), `_backend_for` (L75), `_resolve_class` (L83), `get_exporter_class` (L88), `get_runner_class` (L93), `AutoExportConfig` (L101), `AutoHfExporter` (L112). |
| [`src/transformers/exporters/base.py`#L61](../../../../OSS/transformers/src/transformers/exporters/base.py#L61) | Abstract base class for all Transformers exporters.; key declarations: ExportedComponent, ExportedModel, HfExporter **Declarations:** `ExportedComponent` (L61), `ExportedModel` (L68), `HfExporter` (L335). |
| [`src/transformers/exporters/configs.py`#L33](../../../../OSS/transformers/src/transformers/exporters/configs.py#L33) | Identifies the export backend. Stored in [`ExportConfigMixin`] for serialisation round-trips.; key declarations: ExportFormat, ExportConfigMixin, DynamoConfig, OnnxConfig, ExecutorchConfig, OpenVINOConfig **Declarations:** `ExportFormat` (L33), `ExportConfigMixin` (L43), `DynamoConfig` (L92), `OnnxConfig` (L134), `ExecutorchConfig` (L168), `OpenVINOConfig` (L205). |
| [`src/transformers/exporters/exporter_dynamo.py`#L69](../../../../OSS/transformers/src/transformers/exporters/exporter_dynamo.py#L69) | Dynamo exporter.

Wraps `torch.export.export(strict=False)` with helpers that make Transformers
models exportable. The export pipeline uses five sections, in execution order:

1. **Model signature patch** (`patch_forward; key declarations: DynamoExporter, patch_model_config, patch_forward_signature, _patch_sliding_window_layer, _patch_classifier_cast, _patch_sdpa, _patch_is_kernels_available, _reshaped_vision_attention_forward **Declarations:** `DynamoExporter` (L69), `patch_model_config` (L166), `patch_forward_signature` (L186), `_patch_sliding_window_layer` (L233), `_patch_classifier_cast` (L243), `_patch_sdpa` (L249), `_patch_is_kernels_available` (L281), `_reshaped_vision_attention_forward` (L307), `_patch_chunked_vision_attention` (L457), `_class_to_path` (L478), `_path_to_class` (L482), `_maybe_sym_constant` (L486) … 12 more top-level declarations. |
| [`src/transformers/exporters/exporter_executorch.py`#L107](../../../../OSS/transformers/src/transformers/exporters/exporter_executorch.py#L107) | ExecuTorch exporter.

Extends `DynamoExporter` to produce an `ExecutorchProgramManager` for mobile and
edge deployment. The export pipeline runs:

1. **Backend preparation** (`_BACKEND_PREPARE`): move the model to the ta; key declarations: ExecutorchExporter, _get_transform_passes, _get_edge_compile_config, _get_backend_config, _make_contiguous, prepare_for_xnnpack, prepare_for_cuda, prepare_for_mlx **Declarations:** `ExecutorchExporter` (L107), `_get_transform_passes` (L180), `_get_edge_compile_config` (L189), `_get_backend_config` (L219), `_make_contiguous` (L246), `prepare_for_xnnpack` (L260), `prepare_for_cuda` (L278), `prepare_for_mlx` (L297), `_patch_split` (L335), `_patch_chunk` (L365), `_patch_topk` (L382), `_patch_detach` (L404) … 12 more top-level declarations. |
| [`src/transformers/exporters/exporter_onnx.py`#L113](../../../../OSS/transformers/src/transformers/exporters/exporter_onnx.py#L113) | ONNX exporter.

Extends `DynamoExporter` with five extra stages that convert an `ExportedProgram`
into an ONNX model via `torch.onnx.export`:

1. **Torch patches** (`_PATCHES["onnx"]` via `apply_patches("onnx")`): revers; key declarations: OnnxExporter, use_experts_implementation, _name_graph_outputs, _patch_where, _patch_unsqueeze, _patch_sdpa, _patch_rms_norm_forward, _patch_split **Declarations:** `OnnxExporter` (L113), `use_experts_implementation` (L217), `_name_graph_outputs` (L230), `_patch_where` (L252), `_patch_unsqueeze` (L276), `_patch_sdpa` (L290), `_patch_rms_norm_forward` (L326), `_patch_split` (L339), `_patch_randperm` (L361), `_patch_opset13_constant` (L371), `_patch_optimize_ir` (L391), `_patch_chunk` (L411) … 12 more top-level declarations. |
| [`src/transformers/exporters/exporter_openvino.py`#L100](../../../../OSS/transformers/src/transformers/exporters/exporter_openvino.py#L100) | OpenVINO exporter.

Extends [`DynamoExporter`] with the stages that turn an ``ExportedProgram`` into an
``openvino.Model``:

1. **Torch patches** (``apply_patches("openvino")``): reversibly swap ``torch`` ops the OV
   f; key declarations: OpenVINOExporter, _record_runtime_precision, _fix_exported_program, _move_tensors_to_host, _convert_to_openvino, _use_numpy_broadcasts, _lookup_by_port, _port_named **Declarations:** `OpenVINOExporter` (L100), `_record_runtime_precision` (L181), `_fix_exported_program` (L188), `_move_tensors_to_host` (L206), `_convert_to_openvino` (L228), `_use_numpy_broadcasts` (L241), `_lookup_by_port` (L259), `_port_named` (L269), `_leaf_names_by_placeholder` (L274), `_rename_model_ports` (L288), `_fix_non_tensor_inputs` (L326), `patch_16bit_model` (L368) … 12 more top-level declarations. |
| [`src/transformers/exporters/metadata.py`#L33](../../../../OSS/transformers/src/transformers/exporters/metadata.py#L33) | What an exporter records about each graph it exports: precision, traced inputs, and input/output names.; key declarations: _describe_traced_kwarg, _package_versions, ExportMetadata, build_export_metadata, record_output_structure, register_treespec_types, load_treespec **Declarations:** `_describe_traced_kwarg` (L33), `_package_versions` (L47), `ExportMetadata` (L58), `build_export_metadata` (L82), `record_output_structure` (L102), `register_treespec_types` (L113), `load_treespec` (L124). |
| [`src/transformers/exporters/onnxruntime_fusions.py`#L46](../../../../OSS/transformers/src/transformers/exporters/onnxruntime_fusions.py#L46) | Fuses an exported ONNX graph into ONNX Runtime's own ops for one of its providers (`OnnxConfig(ort_fusions=...)`).

onnxscript's ORT fusions (`optimize_for_ort`) do most of it: norms, attention, GELU. `_STEPS` runs them,; key declarations: _producer, _perm, _static_dim, _constant, _initializer, _replace, _add_node, _nodes **Declarations:** `_producer` (L46), `_perm` (L52), `_static_dim` (L56), `_constant` (L67), `_initializer` (L74), `_replace` (L81), `_add_node` (L89), `_nodes` (L97), `_replace_node` (L103), `_swapped_heads` (L110), `_merged_heads` (L117), `_pow` (L127) … 12 more top-level declarations. |
| [`src/transformers/exporters/quantizers/__init__.py`#L1](../../../../OSS/transformers/src/transformers/exporters/quantizers/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/exporters/quantizers/base.py`#L33](../../../../OSS/transformers/src/transformers/exporters/quantizers/base.py#L33) | Base class for the post-training quantizers an export config can carry, and the calibration set they read.; key declarations: ExportQuantizer, CalibrationSet, QuantizationConfigMixin **Declarations:** `ExportQuantizer` (L33), `CalibrationSet` (L89), `QuantizationConfigMixin` (L120). |
| [`src/transformers/exporters/quantizers/quantizer_nncf.py`#L58](../../../../OSS/transformers/src/transformers/exporters/quantizers/quantizer_nncf.py#L58) | NNCF quantization and weight compression of the FX graph or of the converted OpenVINO or ONNX model.; key declarations: NNCFQuantizationConfig, NNCFWeightCompressionConfig, _NNCFQuantizer, NNCFOpenVINOQuantizer, NNCFOnnxQuantizer, NNCFTorchFXQuantizer **Declarations:** `NNCFQuantizationConfig` (L58), `NNCFWeightCompressionConfig` (L76), `_NNCFQuantizer` (L102), `NNCFOpenVINOQuantizer` (L143), `NNCFOnnxQuantizer` (L175), `NNCFTorchFXQuantizer` (L231). |
| [`src/transformers/exporters/quantizers/quantizer_onnxruntime.py`#L41](../../../../OSS/transformers/src/transformers/exporters/quantizers/quantizer_onnxruntime.py#L41) | ONNX Runtime quantization of a converted ONNX model.; key declarations: OnnxRuntimeStaticConfig, OnnxRuntimeDynamicConfig, OnnxRuntimeQuantizer, _load_external_tensor_attributes, _FeedReader **Declarations:** `OnnxRuntimeStaticConfig` (L41), `OnnxRuntimeDynamicConfig` (L62), `OnnxRuntimeQuantizer` (L78), `_load_external_tensor_attributes` (L150), `_FeedReader` (L163). |
| [`src/transformers/exporters/quantizers/quantizer_pt2e.py`#L33](../../../../OSS/transformers/src/transformers/exporters/quantizers/quantizer_pt2e.py#L33) | PyTorch 2 Export (PT2E) quantization of the FX graph, for every export backend.; key declarations: PT2EQuantizer **Declarations:** `PT2EQuantizer` (L33). |
| [`src/transformers/exporters/quantizers/utils.py`#L29](../../../../OSS/transformers/src/transformers/exporters/quantizers/utils.py#L29) | Calibration helpers of the quantizers: per-component calibration inputs, and traced inputs for FX-graph quantizers.; key declarations: capture_calibration_inputs, traced_inputs **Declarations:** `capture_calibration_inputs` (L29), `traced_inputs` (L50). |
| [`src/transformers/exporters/runners/__init__.py`#L1](../../../../OSS/transformers/src/transformers/exporters/runners/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/exporters/runners/base.py`#L29](../../../../OSS/transformers/src/transformers/exporters/runners/base.py#L29) | Running an exported program: `ModelRunner`, one per backend, which [`ExportedModel`] calls.; key declarations: ModelRunner **Declarations:** `ModelRunner` (L29). |
| [`src/transformers/exporters/runners/runner_dynamo.py`#L32](../../../../OSS/transformers/src/transformers/exporters/runners/runner_dynamo.py#L32) | Runs a `torch.export` program through its unlifted module.; key declarations: DynamoModelRunner **Declarations:** `DynamoModelRunner` (L32). |
| [`src/transformers/exporters/runners/runner_executorch.py`#L34](../../../../OSS/transformers/src/transformers/exporters/runners/runner_executorch.py#L34) | Runs an ExecuTorch program in the ExecuTorch runtime.; key declarations: ExecutorchModelRunner **Declarations:** `ExecutorchModelRunner` (L34). |
| [`src/transformers/exporters/runners/runner_onnx.py`#L44](../../../../OSS/transformers/src/transformers/exporters/runners/runner_onnx.py#L44) | Runs an ONNX program in ONNX Runtime.; key declarations: _execution_providers, OnnxModelRunner, _bind_input **Declarations:** `_execution_providers` (L44), `OnnxModelRunner` (L57), `_bind_input` (L195). |
| [`src/transformers/exporters/runners/runner_openvino.py`#L34](../../../../OSS/transformers/src/transformers/exporters/runners/runner_openvino.py#L34) | Runs an OpenVINO model, compiled for a device.; key declarations: _openvino_device_name, _physical_cores, openvino_output_tensor, OpenVINOModelRunner **Declarations:** `_openvino_device_name` (L34), `_physical_cores` (L46), `openvino_output_tensor` (L62), `OpenVINOModelRunner` (L70). |
| [`src/transformers/exporters/utils.py`#L100](../../../../OSS/transformers/src/transformers/exporters/utils.py#L100) | Shared export utilities used by all exporter backends.

Organised into five sections (search for the `# ── Name ──` banners):

- **Patch and fix registries** — backend-keyed `_PATCHES` / `_FX_NODE_FIXES` /
  `_FX_PROGRAM; key declarations: patch_attribute, patch_attributes, apply_patches, register_fx_node_fix, register_fx_program_fix, apply_fx_program_fixes, register_patch, import_dotted_path **Declarations:** `patch_attribute` (L100), `patch_attributes` (L111), `apply_patches` (L124), `register_fx_node_fix` (L135), `register_fx_program_fix` (L145), `apply_fx_program_fixes` (L159), `register_patch` (L165), `import_dotted_path` (L189), `apply_fx_node_fixes` (L214), `_map_leaf_tensors` (L256), `_iter_leaf_tensors` (L280), `check_packages` (L298) … 12 more top-level declarations. |

## Read this component as a system

1. Start from the file that defines the public entry point or main responsibility. Follow imports and callers into the neighboring package instead of reading the list alphabetically.
2. Record the input contract, key state, return/output contract, failure path and external dependencies. For tests, state what regression the assertions would catch.
3. Identify the closest production caller, documentation promise, or CI/test selector. Search adjacent package paths when a file is only a registration, generated artifact, fixture or script.
4. For documentation/assets/configuration, identify the page builder/runtime/test that consumes each file. For generated/vendor/lockfile/binary content, follow its source/provenance rather than treating it as handwritten implementation.

## Questions for the study notebook

- Which layer owns this component’s rule, and which layer consumes its output?
- Which user-visible behavior or test changes if a declaration, config value, or generated file changes?
- What are the important type, shape, serialization, optional-dependency, error and compatibility boundaries?
- Which other component must be read before a safe contribution can be proposed?

**Coverage note:** these 23 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
