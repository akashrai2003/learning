# Tests / Exporters

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This test component defines executable behavioral contracts. Read fixtures and shared testers before assertions; connect each test to the production owner, and distinguish fast tiny-config coverage from slow/checkpoint/hardware integration coverage.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`tests/exporters/__init__.py`](../../../../OSS/transformers/tests/exporters/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/exporters/test_export.py`#L652](../../../../OSS/transformers/tests/exporters/test_export.py#L652) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_needs_static_cache` (L652), `disable_hub_kernels` (L670), `_clean_inputs_for_export` (L698), `_run_openvino_model` (L707), `_run_executorch_program` (L752), `_is_executorch_runtime_limit` (L777), `_onnx_optimize_enabled` (L789), `_zero_padded_positions` (L803), `ExportTesterMixin` (L815), `ExportGenerateTesterMixin` (L1120). |
| [`tests/exporters/test_fusions.py`#L67](../../../../OSS/transformers/tests/exporters/test_fusions.py#L67) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_model` (L67), `_ort_fusions` (L97), `_ort_model` (L110), `_padded_inputs` (L119), `_export_for_ort` (L127), `_decode_feeds` (L140), `_run` (L158), `_group_query_attentions` (L166), `OnnxRuntimeFusionTest` (L174), `_decode` (L230), `_compiled_ops` (L242), `OpenVINOFusionTest` (L257). |
| [`tests/exporters/test_hub.py`#L44](../../../../OSS/transformers/tests/exporters/test_hub.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ExportedModelMockedHubTest` (L44), `ExportedModelPushToHubTester` (L93). |
| [`tests/exporters/test_quantization.py`#L59](../../../../OSS/transformers/tests/exporters/test_quantization.py#L59) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_has_quantize_ops` (L59), `_has_dynamic_quant_ops` (L64), `_openvino_op_counts` (L69), `_has_onnx_quantize_ops` (L80), `QuantizationTesterMixin` (L85), `DynamoQuantizationTest` (L240), `OnnxQuantizationTest` (L434), `OpenVINOQuantizationTest` (L623), `ExecutorchQuantizationTest` (L732). |
| [`tests/exporters/test_runtime.py`#L65](../../../../OSS/transformers/tests/exporters/test_runtime.py#L65) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_causal_mask` (L65), `_tiny_model` (L71), `_decompose_static_decode` (L84), `ExportedDecodeRuntimeTest` (L95), `ExportedModelTest` (L261). |
| [`tests/exporters/test_save_load.py`#L47](../../../../OSS/transformers/tests/exporters/test_save_load.py#L47) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SaveLoadTesterMixin` (L47), `DynamoSaveLoadTest` (L66), `OnnxSaveLoadTest` (L81), `ExecutorchSaveLoadTest` (L190), `OpenVINOSaveLoadTest` (L216). |
| [`tests/exporters/test_utils.py`#L79](../../../../OSS/transformers/tests/exporters/test_utils.py#L79) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ExportConfigMixinTest` (L79), `AutoExportConfigTest` (L89), `AutoHfExporterTest` (L106), `_StubConfig` (L136), `_StubExporter` (L140), `RegistrationTest` (L159), `ExportedModelTest` (L190), `_Owner` (L294), `PatchRegistryEdgeCasesTest` (L300), `LeafTensorInvariantsTest` (L351), `DecomposePrefillDecodeGuardTest` (L391). |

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

**Coverage note:** these 8 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
