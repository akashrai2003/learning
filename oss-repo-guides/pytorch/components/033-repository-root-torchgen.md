# Component 033: repository root / torchgen

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 89 · **Common types:** `.py` 73, `.sh` 10, `.md` 3, `.oss` 1, `.txt` 1, `.bzl` 1

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `torchgen`, `torchgen/_autoheuristic`, `torchgen/_autoheuristic/mm`, `torchgen/_autoheuristic/pad_mm`, `torchgen/aoti`, `torchgen/api`, `torchgen/api/types`, `torchgen/decompositions`, `torchgen/dest`, `torchgen/fuse`, `torchgen/operator_versions`, `torchgen/selective_build`, `torchgen/shape_functions`, `torchgen/static_runtime`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Schema and code-generation flow:** The generator path is input metadata → parsed/validated model → target-specific API/type rendering → template expansion → generated build-tree source or registration consumed downstream. Learn the schema/model layer before a renderer; inspect the generation call site and a generated output to verify ordering, naming and overload semantics. Edit the source schema/template/generator, not derived build output, and pair changes with generator/unit tests plus affected runtime operator tests.

**Scope-specific walk:** `torchgen` parses schemas and metadata into typed models, then renders C++/Python declarations, registrations and backend glue. Follow `model.py` and schema parsers into API/type renderers and generators, then compare generated consumers in ATen/csrc; test generator output plus the behavior of a representative generated operator.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [005](../components/005-aten-src-aten-core-cpu.md), [009](../components/009-aten-src-aten-native-cpu-cudnn-hip-kleidiai-more.md), [078](../components/078-tools-direct-files-alerts-amd-build-autograd-more.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 3](../README.md#phase-3). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`torchgen/gen.py` — class LineLoader](<../../../../OSS/pytorch/torchgen/gen.py#L141>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torchgen/gen.py#L141)
- [`torchgen/_autoheuristic/pad_mm/test_pad_mm.py` — class TestPadMM](<../../../../OSS/pytorch/torchgen/_autoheuristic/pad_mm/test_pad_mm.py#L13>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torchgen/_autoheuristic/pad_mm/test_pad_mm.py#L13)

## Traversal method

1. Start with this scope's public headers, entry points, schemas, configuration and README files, identified by their path and role hints below.
2. For each source file, record inputs, owned state, side effects, errors and outward dependencies. For each test, identify setup, oracle, assertion and cleanup. For each fixture, find its consumer.
3. Follow each dependency into its owner component guide. Read the entire file when studying; do not infer full behavior from a filename or a symbol list.
4. Mark a file *deep-read* only after reviewing it in full and following its relevant callers/tests. Hints below are generated from full-file AST/declaration/heading/config scans; they are indexes, not claims that every line has been semantically reviewed.

## File-level coverage ledger

<details>
<summary>Expand the complete file list for this component</summary>

| Tracked file | Role hint from full-file scan |
|---|---|
| [`torchgen/BUCK.oss`](../../../../OSS/pytorch/torchgen/BUCK.oss) | .oss text/data; first record: python_library( |
| [`torchgen/__init__.py`](../../../../OSS/pytorch/torchgen/__init__.py) | Python module; torchgen This module contains codegeneration utilities for PyTorch. |
| [`torchgen/_autoheuristic/README.md`](../../../../OSS/pytorch/torchgen/_autoheuristic/README.md) | Documentation: AutoHeuristic; How to use AutoHeuristic; Step 1: Calling the AutoHeuristic constructor; Use case 1: Local autotuning; opening: For an example, see: [upstream reference in source file; use the pinned snapshot link above] |
| [`torchgen/_autoheuristic/ah_tree.py`](../../../../OSS/pytorch/torchgen/_autoheuristic/ah_tree.py) | Python module; top-level: DecisionTreeNode, DecisionTree |
| [`torchgen/_autoheuristic/benchmark_runner.py`](../../../../OSS/pytorch/torchgen/_autoheuristic/benchmark_runner.py) | Python module; top-level: BenchmarkRunner |
| [`torchgen/_autoheuristic/benchmark_utils.py`](../../../../OSS/pytorch/torchgen/_autoheuristic/benchmark_utils.py) | Python module; top-level: transpose_tensors, fits_in_memory, get_mm_tensors, set_precision, get_random_between_pow2 |
| [`torchgen/_autoheuristic/collect_data.sh`](../../../../OSS/pytorch/torchgen/_autoheuristic/collect_data.sh) | .sh text/data; first record: if ! command -v tmux &&gt; /dev/null; then |
| [`torchgen/_autoheuristic/generate_heuristic.sh`](../../../../OSS/pytorch/torchgen/_autoheuristic/generate_heuristic.sh) | .sh text/data; first record: if [ $# -lt 8 ]; then |
| [`torchgen/_autoheuristic/merge_data.py`](../../../../OSS/pytorch/torchgen/_autoheuristic/merge_data.py) | Python module; top-level: merge_txt_files |
| [`torchgen/_autoheuristic/mm/README.md`](../../../../OSS/pytorch/torchgen/_autoheuristic/mm/README.md) | Documentation; opening: If you just want to re-generate existing heuristics with already collected data for mm for A100/H100, run the following … |
| [`torchgen/_autoheuristic/mm/gen_data_mm.py`](../../../../OSS/pytorch/torchgen/_autoheuristic/mm/gen_data_mm.py) | Python module; top-level: BenchmarkRunnerMM |
| [`torchgen/_autoheuristic/mm/gen_heuristic_a100.sh`](../../../../OSS/pytorch/torchgen/_autoheuristic/mm/gen_heuristic_a100.sh) | .sh text/data; first record: dir="a100/" |
| [`torchgen/_autoheuristic/mm/gen_heuristic_h100.sh`](../../../../OSS/pytorch/torchgen/_autoheuristic/mm/gen_heuristic_h100.sh) | .sh text/data; first record: dir="h100/" |
| [`torchgen/_autoheuristic/mm/get_mm_dataset.sh`](../../../../OSS/pytorch/torchgen/_autoheuristic/mm/get_mm_dataset.sh) | .sh text/data; first record: base_url='https://github.com/AlnisM/autoheuristic-datasets/raw/main/' # @lint-ignore |
| [`torchgen/_autoheuristic/mm/train_decision_mm.py`](../../../../OSS/pytorch/torchgen/_autoheuristic/mm/train_decision_mm.py) | Python module; top-level: AHTrainDecisionTreeMM |
| [`torchgen/_autoheuristic/pad_mm/README.md`](../../../../OSS/pytorch/torchgen/_autoheuristic/pad_mm/README.md) | Documentation; opening: If you just want to re-generate existing heuristics with already collected data for pad_mm for A100, run the following s… |
| [`torchgen/_autoheuristic/pad_mm/collect_known_mm_shapes.py`](../../../../OSS/pytorch/torchgen/_autoheuristic/pad_mm/collect_known_mm_shapes.py) | Python module; top-level: is_aligned, extract_mm_shapes_from_loader, filter_unaligned_shapes, collect_known_mm_shapes, main |
| [`torchgen/_autoheuristic/pad_mm/evaluate_pad_mm_heuristics.py`](../../../../OSS/pytorch/torchgen/_autoheuristic/pad_mm/evaluate_pad_mm_heuristics.py) | Python module; top-level: fits_in_memory, set_precision, get_heuristic_decision, benchmark_both_choices, load_shapes_from_csv, get_shared_mem_size, check_shape_passes_precondition |
| [`torchgen/_autoheuristic/pad_mm/gen_data_pad_mm.py`](../../../../OSS/pytorch/torchgen/_autoheuristic/pad_mm/gen_data_pad_mm.py) | Python module; top-level: BenchmarkRunnerPadMM |
| [`torchgen/_autoheuristic/pad_mm/gen_pad_mm_a100.sh`](../../../../OSS/pytorch/torchgen/_autoheuristic/pad_mm/gen_pad_mm_a100.sh) | .sh text/data; first record: data="pad_mm_a100_data.txt" |
| [`torchgen/_autoheuristic/pad_mm/gen_pad_mm_h100.sh`](../../../../OSS/pytorch/torchgen/_autoheuristic/pad_mm/gen_pad_mm_h100.sh) | .sh text/data; first record: data="pad_mm_h100_data.txt" |
| [`torchgen/_autoheuristic/pad_mm/generate_heuristic_pad_mm.sh`](../../../../OSS/pytorch/torchgen/_autoheuristic/pad_mm/generate_heuristic_pad_mm.sh) | .sh text/data; first record: if [ $# -ne 1 ]; then |
| [`torchgen/_autoheuristic/pad_mm/get_padmm_dataset.sh`](../../../../OSS/pytorch/torchgen/_autoheuristic/pad_mm/get_padmm_dataset.sh) | .sh text/data; first record: a100_zip="pad_mm_a100_data.zip" |
| [`torchgen/_autoheuristic/pad_mm/test_pad_mm.py`](../../../../OSS/pytorch/torchgen/_autoheuristic/pad_mm/test_pad_mm.py) | Python module; top-level: TestPadMM |
| [`torchgen/_autoheuristic/pad_mm/train_decision_pad_mm.py`](../../../../OSS/pytorch/torchgen/_autoheuristic/pad_mm/train_decision_pad_mm.py) | Python module; top-level: AHTrainDecisionTreePadMM |
| [`torchgen/_autoheuristic/pad_mm/train_pad_mm.py`](../../../../OSS/pytorch/torchgen/_autoheuristic/pad_mm/train_pad_mm.py) | Python module; top-level: AHTrainPadMM |
| [`torchgen/_autoheuristic/pad_mm/train_regression_pad_mm.py`](../../../../OSS/pytorch/torchgen/_autoheuristic/pad_mm/train_regression_pad_mm.py) | Python module; top-level: AHTrainPadMM |
| [`torchgen/_autoheuristic/requirements.txt`](../../../../OSS/pytorch/torchgen/_autoheuristic/requirements.txt) | Documentation; opening: pandas scikit-learn |
| [`torchgen/_autoheuristic/test.sh`](../../../../OSS/pytorch/torchgen/_autoheuristic/test.sh) | .sh text/data; first record: cd pad_mm |
| [`torchgen/_autoheuristic/test_utils.py`](../../../../OSS/pytorch/torchgen/_autoheuristic/test_utils.py) | Python module; top-level: read_file_to_string, run_bash |
| [`torchgen/_autoheuristic/train.py`](../../../../OSS/pytorch/torchgen/_autoheuristic/train.py) | Python module; top-level: AHTrain |
| [`torchgen/_autoheuristic/train_decision.py`](../../../../OSS/pytorch/torchgen/_autoheuristic/train_decision.py) | Python module; top-level: log, DEBUG, AHTrainDecisionTree, AccuracyMetrics, WrongSpeedupMetrics, RankingMetrics, DefaultComparisonMetrics |
| [`torchgen/_autoheuristic/train_regression.py`](../../../../OSS/pytorch/torchgen/_autoheuristic/train_regression.py) | Python module; top-level: AHTrainRegressionTree |
| [`torchgen/aoti/__init__.py`](../../../../OSS/pytorch/torchgen/aoti/__init__.py) | Python module |
| [`torchgen/aoti/fallback_ops.py`](../../../../OSS/pytorch/torchgen/aoti/fallback_ops.py) | Python module; top-level: inductor_fallback_ops, aten_shimified_ops |
| [`torchgen/api/__init__.py`](../../../../OSS/pytorch/torchgen/api/__init__.py) | Python module |
| [`torchgen/api/autograd.py`](../../../../OSS/pytorch/torchgen/api/autograd.py) | Python module; top-level: SavedAttribute, Derivative, ForwardDerivative, DifferentiabilityInfo, uses_ident, uses_retain_variables, uses_single_grad |
| [`torchgen/api/cpp.py`](../../../../OSS/pytorch/torchgen/api/cpp.py) | Python module; top-level: name, valuetype_type, argumenttype_type, argument_type, returntype_type, return_type, returns_type |
| [`torchgen/api/dispatcher.py`](../../../../OSS/pytorch/torchgen/api/dispatcher.py) | Python module; top-level: name, argumenttype_type, argument_type, returns_type, jit_arguments, argument, arguments |
| [`torchgen/api/functionalization.py`](../../../../OSS/pytorch/torchgen/api/functionalization.py) | Python module; top-level: base_binding, has_symbolic_inputs_binding, mutated_view_binding, out_index_binding, reapply_views_binding, InverseReturnModeT, inverse_return_mode_binding |
| [`torchgen/api/lazy.py`](../../../../OSS/pytorch/torchgen/api/lazy.py) | Python module; top-level: _valueT, getValueT, setValueT, tensorListValueT, process_ir_type, isValueType, isSymIntType |
| [`torchgen/api/meta.py`](../../../../OSS/pytorch/torchgen/api/meta.py) | Python module; top-level: name |
| [`torchgen/api/native.py`](../../../../OSS/pytorch/torchgen/api/native.py) | Python module; top-level: name, argumenttype_type, returns_type, argument_type, argument, arguments |
| [`torchgen/api/python.py`](../../../../OSS/pytorch/torchgen/api/python.py) | Python module; top-level: format_function_signature, PythonReturns, PythonArgument, PythonOutArgument, PythonSignature, PythonSignatureDeprecated, PythonSignatureNativeFunctionPair |
| [`torchgen/api/structured.py`](../../../../OSS/pytorch/torchgen/api/structured.py) | Python module; top-level: argumenttype_type, argument_type, argument, impl_arguments, meta_arguments, out_arguments |
| [`torchgen/api/translate.py`](../../../../OSS/pytorch/torchgen/api/translate.py) | Python module; top-level: options_ctype, out_tensor_ctype, longVec_ctype, longSymVec_ctype, optionalLongVec_ctype, optionalScalar_ctype, optionalTensor_ctype |
| [`torchgen/api/types/__init__.py`](../../../../OSS/pytorch/torchgen/api/types/__init__.py) | Python module |
| [`torchgen/api/types/signatures.py`](../../../../OSS/pytorch/torchgen/api/types/signatures.py) | Python module; top-level: CppSignature, CppSignatureGroup, DispatcherSignature, NativeSignature, ViewInverseSignature, StructuredImplSignature, kernel_signature |
| [`torchgen/api/types/types.py`](../../../../OSS/pytorch/torchgen/api/types/types.py) | Python module; top-level: TENSOR_LIST_LIKE_CTYPES, halfT, complexHalfT, complexFloatT, complexDoubleT, bfloat16T, float8_e5m2T; Where should I add a new type? |
| [`torchgen/api/types/types_base.py`](../../../../OSS/pytorch/torchgen/api/types/types_base.py) | Python module; top-level: SpecialArgName, ArgName, BaseCppType, byteT, charT, shortT, int32T; Where should I add a new type? |
| [`torchgen/api/ufunc.py`](../../../../OSS/pytorch/torchgen/api/ufunc.py) | Python module; top-level: schema_kernel_name, kernel_name, dispatchstub_type, opmath_type, ufunctor_ctor_type, ufunctor_apply_type, ufunc_type |
| [`torchgen/api/unboxing.py`](../../../../OSS/pytorch/torchgen/api/unboxing.py) | Python module; top-level: connector, name, convert_arguments, argumenttype_ivalue_convert, _gen_code_base_type, _gen_code_optional_type, _gen_code_list_type |
| [`torchgen/build.bzl`](../../../../OSS/pytorch/torchgen/build.bzl) | Build/configuration source; key forms: define_targets |
| [`torchgen/code_template.py`](../../../../OSS/pytorch/torchgen/code_template.py) | Python module; top-level: CodeTemplate |
| [`torchgen/context.py`](../../../../OSS/pytorch/torchgen/context.py) | Python module; top-level: F, F2, F3, native_function_manager, with_native_function, with_native_function_and, method_with_native_function |
| [`torchgen/decompositions/gen_jit_decompositions.py`](../../../../OSS/pytorch/torchgen/decompositions/gen_jit_decompositions.py) | Python module; top-level: DECOMP_HEADER, DECOMP_CENTER, DECOMP_END, DECOMPOSITION_UTIL_FILE_NAME, gen_serialized_decompisitions, gen_decomposition_mappings, write_decomposition_util_file |
| [`torchgen/dest/__init__.py`](../../../../OSS/pytorch/torchgen/dest/__init__.py) | Python module |
| [`torchgen/dest/lazy_ir.py`](../../../../OSS/pytorch/torchgen/dest/lazy_ir.py) | Python module; top-level: node_ctor_arg_rvalue_string, node_ctor_inputs, gen_fallback_code, aten_symbol, convert_to_meta_tensors, GenLazyIR, GenTSLazyIR |
| [`torchgen/dest/lazy_ts_lowering.py`](../../../../OSS/pytorch/torchgen/dest/lazy_ts_lowering.py) | Python module; top-level: ts_lowering_body |
| [`torchgen/dest/native_functions.py`](../../../../OSS/pytorch/torchgen/dest/native_functions.py) | Python module; top-level: _CPU_DLL_CUDA_KERNELS, torch_api_key_word_prefix, dll_export_macro_for_kernel, validate_cpu_dll_cuda_kernels, gen_unstructured, gen_structured, compute_native_function_declaration |
| [`torchgen/dest/register_dispatch_key.py`](../../../../OSS/pytorch/torchgen/dest/register_dispatch_key.py) | Python module; top-level: gen_registration_headers, gen_empty_impl_names, gen_create_out_helper, gen_maybe_create_proxy_helper, gen_resize_out_helper, gen_check_inplace_helper, gen_registration_helpers |
| [`torchgen/dest/ufunc.py`](../../../../OSS/pytorch/torchgen/dest/ufunc.py) | Python module; top-level: UfunctorSignature, UfuncSignature, eligible_for_binary_scalar_specialization, compute_ufunc_cuda_functors, BinaryScalarSpecializationConfig, BinaryScalarSpecializationConfigs, compute_… |
| [`torchgen/fuse/gen_patterns.py`](../../../../OSS/pytorch/torchgen/fuse/gen_patterns.py) | Python module |
| [`torchgen/gen.py`](../../../../OSS/pytorch/torchgen/gen.py) | Python module; top-level: T, LineLoader, ParsedYaml, _GLOBAL_PARSE_NATIVE_YAML_CACHE, _GLOBAL_PARSE_TAGS_YAML_CACHE, file_manager_from_dispatch_key, parse_native_yaml_struct |
| [`torchgen/gen_aoti_c_shim.py`](../../../../OSS/pytorch/torchgen/gen_aoti_c_shim.py) | Python module; top-level: base_type_to_c_type, base_type_to_aten_type, base_type_to_callsite_expr, convert_arg_type_and_name, zip_type_and_name, gen_arguments, gen_returns |
| [`torchgen/gen_backend_stubs.py`](../../../../OSS/pytorch/torchgen/gen_backend_stubs.py) | Python module; top-level: ParsedExternalYaml, parse_backend_yaml, error_on_missing_kernels, main, gen_dispatchkey_nativefunc_headers, gen_dispatcher_registrations, run |
| [`torchgen/gen_functionalization_type.py`](../../../../OSS/pytorch/torchgen/gen_functionalization_type.py) | Python module; top-level: MUTABLE_OPS_NOT_USING_FUNCTIONALIZATION, CUMULATIVE_OUT_OPS_PRESERVING_OUT_DTYPE, OUT_OPS_PRESERVING_OUT_STRIDES, GenCompositeViewCopyKernel, return_str, modifies_arguments, wrapper_na… |
| [`torchgen/gen_lazy_tensor.py`](../../../../OSS/pytorch/torchgen/gen_lazy_tensor.py) | Python module; top-level: ParsedExternalYaml, parse_native_functions_keys, validate_shape_inference_header, get_ltc_helper_fns, default_args, main, run_gen_lazy_tensor |
| [`torchgen/gen_schema_utils.py`](../../../../OSS/pytorch/torchgen/gen_schema_utils.py) | Python module; top-level: TypeGen, ReturnGen, ArgumentGen, FunctionSchemaGen |
| [`torchgen/gen_vmap_plumbing.py`](../../../../OSS/pytorch/torchgen/gen_vmap_plumbing.py) | Python module; top-level: is_tensor, is_optional_tensor, is_tensor_list, unwrap_tensor, unwrap_optional_tensor, gen_unwraps, gen_case_where_all_bdims_are_none |
| [`torchgen/local.py`](../../../../OSS/pytorch/torchgen/local.py) | Python module; top-level: Locals, _locals, use_const_ref_for_mutable_tensors, use_ilistref_for_tensor_lists, parametrize |
| [`torchgen/model.py`](../../../../OSS/pytorch/torchgen/model.py) | Python module; top-level: Location, Variant, DEFAULT_KERNEL_NAMESPACE, BACKEND_COMPONENTS, FUNCTIONALITY_KEYS, AUTOGRAD_KEYS, FRAGMENT_NAMESPACES |
| [`torchgen/native_aot.py`](../../../../OSS/pytorch/torchgen/native_aot.py) | Python module; top-level: NativeAotManifest, is_unconditional, parse_native_aot_manifests, _impl_bindings, functional_stub_params, gen_stub_declaration, gen_stub_definition; Discovery and validation of native-A… |
| [`torchgen/native_aot_decl.py`](../../../../OSS/pytorch/torchgen/native_aot_decl.py) | Python module; top-level: AotDeclaration, decl_id_for_op, decl_id, _REQUIRED_CONSTS, _REQUIRED_FNS, _OPTIONAL_FNS, KNOWN_DEVICE_CAPABILITIES; Validating loader and identity helpers for native-AOT declarations. |
| [`torchgen/native_aot_spec_grid.py`](../../../../OSS/pytorch/torchgen/native_aot_spec_grid.py) | Python module; top-level: expand_specs; Spec-grid expansion shared by the AOT export tool and runtime coverage. |
| [`torchgen/native_function_generation.py`](../../../../OSS/pytorch/torchgen/native_function_generation.py) | Python module; top-level: OUT_OPS_THAT_DONT_GET_GROUPED_PROPERLY, MUTABLE_OPS_THAT_CANNOT_GET_AN_OUT_VARIANT, FUNCTIONAL_OPS_THAT_CANNOT_GET_AN_OUT_VARIANT, INPLACE_OPS_THAT_DONT_GET_GROUPED_PROPERLY, pre_group… |
| [`torchgen/operator_versions/__init__.py`](../../../../OSS/pytorch/torchgen/operator_versions/__init__.py) | Python module |
| [`torchgen/operator_versions/gen_mobile_upgraders.py`](../../../../OSS/pytorch/torchgen/operator_versions/gen_mobile_upgraders.py) | Python module; top-level: ByteCode, EXCLUDED_OP_SET, EXCLUE_UPGRADER_SET, ONE_INSTRUCTION, INSTRUCTION_LIST, ONE_CONSTANT, CONSTANT_LIST |
| [`torchgen/operator_versions/gen_mobile_upgraders_constant.py`](../../../../OSS/pytorch/torchgen/operator_versions/gen_mobile_upgraders_constant.py) | Python module; top-level: MOBILE_UPGRADERS_HEADER_DESCRIPTION |
| [`torchgen/selective_build/__init__.py`](../../../../OSS/pytorch/torchgen/selective_build/__init__.py) | Python module |
| [`torchgen/selective_build/operator.py`](../../../../OSS/pytorch/torchgen/selective_build/operator.py) | Python module; top-level: SelectiveBuildOperator, merge_debug_info, combine_operators, merge_operator_dicts, strip_operator_overload_name |
| [`torchgen/selective_build/selector.py`](../../../../OSS/pytorch/torchgen/selective_build/selector.py) | Python module; top-level: SelectiveBuilder, merge_kernel_metadata, merge_et_kernel_metadata, combine_selective_builders, op_name_from_native_function |
| [`torchgen/shape_functions/gen_jit_shape_functions.py`](../../../../OSS/pytorch/torchgen/shape_functions/gen_jit_shape_functions.py) | Python module; top-level: file_path, module_name, err_msg, spec, module, bounded_compute_graph_mapping, shape_compute_graph_mapping |
| [`torchgen/static_runtime/__init__.py`](../../../../OSS/pytorch/torchgen/static_runtime/__init__.py) | Python module |
| [`torchgen/static_runtime/config.py`](../../../../OSS/pytorch/torchgen/static_runtime/config.py) | Python module; top-level: func_name_base_str, is_hand_written_ops_, is_hand_written, override_test_values |
| [`torchgen/static_runtime/gen_static_runtime_ops.py`](../../../../OSS/pytorch/torchgen/static_runtime/gen_static_runtime_ops.py) | Python module; top-level: NativeGroupT, group_functions_by_op_name, clang_format, write_cpp, write_test_cpp, main |
| [`torchgen/static_runtime/generator.py`](../../../../OSS/pytorch/torchgen/static_runtime/generator.py) | Python module; top-level: logger, has_alias, BLOCKED_OPS, is_supported, ivalue_type_conversion_method, should_use_int_tensor_ops_, should_use_complex_tensor_ops_ |
| [`torchgen/utils.py`](../../../../OSS/pytorch/torchgen/utils.py) | Python module; top-level: TORCHGEN_ROOT, REPO_ROOT, Target, IDENT_REGEX, split_name_params, T, S |
| [`torchgen/yaml_utils.py`](../../../../OSS/pytorch/torchgen/yaml_utils.py) | Python module; top-level: YamlDumper, YamlLoader |

</details>

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 38 — `native_functions.yaml`, Codegen, and the Operator Lifecycle](../../../originals/pytorch-systems-and-deployment-curriculum/modules/38-native-functions-codegen-and-operator-lifecycle.md)

### Combined weekly plans
- [Week 18: Custom operators, dispatcher and native build boundaries](../../../weeks/week-18.md)
