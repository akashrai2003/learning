# Component 037: test / direct files, ao, autograd, backends, more

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 192 · **Common types:** `.py` 185, `.json` 4, `.md` 2, `.sh` 1

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `test`, `test/ao/sparsity`, `test/autograd`, `test/backends/xeon`, `test/benchmark_utils`, `test/complex_tensor`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Python behavior-test flow:** Follow the test runner and shared TestCase/parameterization helpers into setup, operation under test, oracle/assertion and cleanup. Device/dtype/layout decorators expand a single test into a behavior matrix; fixtures and skip/expected-failure files alter collection semantics, so inspect their loader before interpreting a green run. Use the source component and closest neighboring backend/compiler tests to explain the tested contract.

**Scope-specific walk:** This broad core test family covers autograd, backends, AO and shared operator behavior. Start from the closest test class and test helper, identify dtype/device/layout parametrization and oracle, then trace into the implementation; use specialized compiler/transform suites in components 038–040 when capture or transforms are involved.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [038](../components/038-test-dynamo-error-messages-expect-export-more.md), [039](../components/039-test-functorch-fx-higher-order-ops-hw-classification-testdata-more.md), [040](../components/040-test-quantization-scripts-spincli-strobelight-more.md), [087](../components/087-torch-testing-utils.md) and the matching phase in [repo traversal Phase 10](../README.md#phase-10). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`test/conftest.py` — pytest_addoption](<../../../../OSS/pytorch/test/conftest.py#L71>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/conftest.py#L71)
- [`test/test_fx.py` — class SimpleTest](<../../../../OSS/pytorch/test/test_fx.py#L117>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/test_fx.py#L117)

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
| [`test/HowToWriteTestsUsingFileCheck.md`](../../../../OSS/pytorch/test/HowToWriteTestsUsingFileCheck.md) | Documentation: How to write tests using FileCheck; What is FileCheck; How does it work; Supported pragmas; opening: FileCheck can be seen as an advanced version of grep. We use it for writing small annotated un… |
| [`test/REVIEW.md`](../../../../OSS/pytorch/test/REVIEW.md) | Documentation: Reviewing test changes under `test/`; When the rules apply; Rule 1: One responsibility per test class; Rule 2: Correct `hw_classification` on every test class; opening: Tests should be decoupled … |
| [`test/allowlist_for_publicAPI.json`](../../../../OSS/pytorch/test/allowlist_for_publicAPI.json) | JSON data/config; inspect entries as data/config |
| [`test/ao/sparsity/test_activation_sparsifier.py`](../../../../OSS/pytorch/test/ao/sparsity/test_activation_sparsifier.py) | Python module; top-level: Model, TestActivationSparsifier |
| [`test/ao/sparsity/test_composability.py`](../../../../OSS/pytorch/test/ao/sparsity/test_composability.py) | Python module; top-level: sparse_defaults, _get_model_and_sparsifier_and_sparse_config, _squash_mask_calibrate_and_convert, _calculate_sparsity, TestComposability, _module_has_activation_post_process, TestFxCom… |
| [`test/ao/sparsity/test_data_scheduler.py`](../../../../OSS/pytorch/test/ao/sparsity/test_data_scheduler.py) | Python module; top-level: ImplementedDataScheduler, TestBaseDataScheduler |
| [`test/ao/sparsity/test_data_sparsifier.py`](../../../../OSS/pytorch/test/ao/sparsity/test_data_sparsifier.py) | Python module; top-level: ImplementedSparsifier, _BaseDataSparsiferTestCase, _NormDataSparsifierTestCase, TestBaseDataSparsifier, TestNormDataSparsifiers, Model, TestQuantizationUtils |
| [`test/ao/sparsity/test_kernels.py`](../../../../OSS/pytorch/test/ao/sparsity/test_kernels.py) | Python module; top-level: logger, TestQuantizedSparseKernels, _sparse_layer_test_helper, SparseQuantizedModel, TestQuantizedSparseLayers |
| [`test/ao/sparsity/test_parametrization.py`](../../../../OSS/pytorch/test/ao/sparsity/test_parametrization.py) | Python module; top-level: ModelUnderTest, TestFakeSparsity |
| [`test/ao/sparsity/test_qlinear_packed_params.py`](../../../../OSS/pytorch/test/ao/sparsity/test_qlinear_packed_params.py) | Python module; top-level: TestQlinearPackedParams |
| [`test/ao/sparsity/test_scheduler.py`](../../../../OSS/pytorch/test/ao/sparsity/test_scheduler.py) | Python module; top-level: ImplementedScheduler, TestScheduler, TestCubicScheduler |
| [`test/ao/sparsity/test_sparsifier.py`](../../../../OSS/pytorch/test/ao/sparsity/test_sparsifier.py) | Python module; top-level: TestBaseSparsifier, TestWeightNormSparsifier, TestNearlyDiagonalSparsifier |
| [`test/ao/sparsity/test_sparsity_utils.py`](../../../../OSS/pytorch/test/ao/sparsity/test_sparsity_utils.py) | Python module; top-level: model_list, TestSparsityUtilFunctions |
| [`test/ao/sparsity/test_structured_sparsifier.py`](../../../../OSS/pytorch/test/ao/sparsity/test_structured_sparsifier.py) | Python module; top-level: SimplePruner, ImplementedPruner, BottomHalfLSTMPruner, TestSaliencyPrunerDevice, TestBaseStructuredSparsifierCPU, TestBaseStructuredSparsifierDevice, SimpleConvFPGM |
| [`test/autograd/test_complex.py`](../../../../OSS/pytorch/test/autograd/test_complex.py) | Python module; top-level: TestAutogradComplex |
| [`test/autograd/test_functional.py`](../../../../OSS/pytorch/test/autograd/test_functional.py) | Python module; top-level: base_ctors_dict, base_ctors, wrap_with_logging_tensor, logging_tensor_ctors_dict, logging_tensor_ctors, base_and_logging_tensor, FIXME_base_and_xfail_logging_tensor |
| [`test/autograd/test_logging.py`](../../../../OSS/pytorch/test/autograd/test_logging.py) | Python module; top-level: TestAutogradLogging |
| [`test/autograd/test_node_lifecycle.py`](../../../../OSS/pytorch/test/autograd/test_node_lifecycle.py) | Python module; top-level: NodeType, HookType, BackwardState, PythonId, PythonMul, PythonExp, PythonSplit; Tests for autograd Node lifecycle management. |
| [`test/backends/xeon/test_launch.py`](../../../../OSS/pytorch/test/backends/xeon/test_launch.py) | Python module; top-level: TestTorchrun |
| [`test/bench_mps_ops.py`](../../../../OSS/pytorch/test/bench_mps_ops.py) | Python module; top-level: bench_unary_op, bench_binary_op, bench_unary, bench_binary, check_eager_vs_compile, bench_reduction, bench_scan |
| [`test/benchmark_utils/callgrind_artifacts.json`](../../../../OSS/pytorch/test/benchmark_utils/callgrind_artifacts.json) | JSON data/config; inspect entries as data/config |
| [`test/benchmark_utils/test_benchmark_utils.py`](../../../../OSS/pytorch/test/benchmark_utils/test_benchmark_utils.py) | Python module; top-level: CALLGRIND_ARTIFACTS, generate_callgrind_artifacts, load_callgrind_artifacts, MyModule, TestBenchmarkUtils |
| [`test/complex_tensor/test_complex_tensor.py`](../../../../OSS/pytorch/test/complex_tensor/test_complex_tensor.py) | Python module; top-level: aten, SKIPS, EXTRA_KWARGS, TestComplexTensor, TestComplexTensorGeneric, TestComplexBwdGradients |
| [`test/complex_tensor/utils.py`](../../../../OSS/pytorch/test/complex_tensor/utils.py) | Python module; top-level: COMPLEX_DTYPES, BINARY_NONLINEAR_CUDA_TOL, Variant, _as_local, _as_complex_dtensor, TRANSFORM_FUNCS, Descriptor |
| [`test/conftest.py`](../../../../OSS/pytorch/test/conftest.py) | Python module; top-level: xml_key, STEPCURRENT_CACHE_DIR, _RERUN_DISABLED_TESTS, pytest_addoption, NodeidFilePlugin, SerialReportPlugin, HardwareClassificationPytestPlugin |
| [`test/minioptest_failures_dict.json`](../../../../OSS/pytorch/test/minioptest_failures_dict.json) | JSON data/config; inspect entries as data/config |
| [`test/mkl_verbose.py`](../../../../OSS/pytorch/test/mkl_verbose.py) | Python module; top-level: run_model |
| [`test/mkldnn_verbose.py`](../../../../OSS/pytorch/test/mkldnn_verbose.py) | Python module; top-level: Module, run_model |
| [`test/pytest_shard_custom.py`](../../../../OSS/pytorch/test/pytest_shard_custom.py) | Python module; top-level: pytest_addoptions, PytestShardPlugin; Custom pytest shard plugin https://github.com/AdamGleave/pytest-shard/blob/64610a08dac6b0511b6d51cf895d0e1040d162ad/pytest_shard/pytest_shard.py#L… |
| [`test/run_doctests.sh`](../../../../OSS/pytorch/test/run_doctests.sh) | .sh text/data; first record: __doc__=" |
| [`test/run_test.py`](../../../../OSS/pytorch/test/run_test.py) | Python module; top-level: REPO_ROOT, HAS_TORCHCI_REPORTS, _HC_CHOICES, HAVE_TEST_SELECTION_TOOLS, TEST_CONFIG, BUILD_ENVIRONMENT, RERUN_DISABLED_TESTS |
| [`test/simulate_nccl_errors.py`](../../../../OSS/pytorch/test/simulate_nccl_errors.py) | Python module; top-level: FORMAT, log, handler, formatter |
| [`test/slow_tests.json`](../../../../OSS/pytorch/test/slow_tests.json) | JSON data/config; inspect entries as data/config |
| [`test/test_accelerator.py`](../../../../OSS/pytorch/test/test_accelerator.py) | Python module; top-level: xfailIfMPS, TestAccelerator |
| [`test/test_ao_sparsity.py`](../../../../OSS/pytorch/test/test_ao_sparsity.py) | Python module |
| [`test/test_appending_byte_serializer.py`](../../../../OSS/pytorch/test/test_appending_byte_serializer.py) | Python module; top-level: TestAppendingByteSerializer |
| [`test/test_as_strided.py`](../../../../OSS/pytorch/test/test_as_strided.py) | Python module; top-level: get_state, enumerate_reachable_states, TestAsStrided |
| [`test/test_autocast.py`](../../../../OSS/pytorch/test/test_autocast.py) | Python module; top-level: TestAutocastCPU, CustomLinear, WeightDTypeCastCounterMode, TestAutocastDevice, TestTorchAutocast, TestTorchAutocastDevice |
| [`test/test_autograd.py`](../../../../OSS/pytorch/test/test_autograd.py) | Python module; top-level: graph_desc, _test_type_conversion_backward, TestAutograd, index_perm_variable, bernoulli_scalar, TestAutogradForwardModeBatchedGrad, TestAutogradForwardMode |
| [`test/test_autograd_fallback.py`](../../../../OSS/pytorch/test/test_autograd_fallback.py) | Python module; top-level: autograd_fallback_mode, TestAutogradFallback |
| [`test/test_autoload.py`](../../../../OSS/pytorch/test/test_autoload.py) | Python module; top-level: TestDeviceBackendAutoload |
| [`test/test_binary_ufuncs.py`](../../../../OSS/pytorch/test/test_binary_ufuncs.py) | Python module; top-level: _unsigned_int_types, TestBinaryUfuncs, TestBinaryUfuncsDevice, TestChebyshevNanPropagationDevice, TestBinaryUfuncsCUDA, tensor_binary_ops, generate_not_implemented_tests |
| [`test/test_bmm_outer_product.py`](../../../../OSS/pytorch/test/test_bmm_outer_product.py) | Python module; top-level: TestBmmOuterProductDevice, TestBmmOuterProduct, TestOuterProductDetection |
| [`test/test_bundled_images.py`](../../../../OSS/pytorch/test/test_bundled_images.py) | Python module; top-level: model_size, save_and_load, bundle_jpeg_image, get_tensor_from_raw_BGR, TestBundledImages |
| [`test/test_ci_sanity_check_fail.py`](../../../../OSS/pytorch/test/test_ci_sanity_check_fail.py) | Python module; top-level: TestCISanityCheck |
| [`test/test_comparison_utils.py`](../../../../OSS/pytorch/test/test_comparison_utils.py) | Python module; top-level: TestComparisonUtils, TestComparisonUtilsDevice |
| [`test/test_compile_benchmark_util.py`](../../../../OSS/pytorch/test/test_compile_benchmark_util.py) | Python module; top-level: TestCompileBenchmarkUtil |
| [`test/test_complex.py`](../../../../OSS/pytorch/test/test_complex.py) | Python module; top-level: TestComplexTensor |
| [`test/test_content_store.py`](../../../../OSS/pytorch/test/test_content_store.py) | Python module; top-level: TestContentStore |
| [`test/test_cow.py`](../../../../OSS/pytorch/test/test_cow.py) | Python module; top-level: TEST_CUDAMALLOCASYNC, _streams, _capture, _replays, _capture_ancestors, TestCOW, TestCOWFallback |
| [`test/test_cpp_extensions_aot.py`](../../../../OSS/pytorch/test/test_cpp_extensions_aot.py) | Python module; top-level: _SIGMOID_ADD_BACKENDS, TestCppExtensionAOT, TestCppExtensionAOTDevice, TestCppExtensionAOTCUDA, TestCppExtensionAOTMPS, TestPybindTypeCasters, TestMAIATensor |
| [`test/test_cpp_extensions_jit.py`](../../../../OSS/pytorch/test/test_cpp_extensions_jit.py) | Python module; top-level: TEST_ROCM, TEST_CUDA, TEST_MPS, IS_WINDOWS, IS_LINUX, BASE_CFLAGS, TestCppExtensionImport |
| [`test/test_cpp_extensions_mtia_backend.py`](../../../../OSS/pytorch/test/test_cpp_extensions_mtia_backend.py) | Python module; top-level: TEST_ROCM, TEST_CUDA, TestCppExtensionMTIABackend |
| [`test/test_cpp_extensions_stream_and_event.py`](../../../../OSS/pytorch/test/test_cpp_extensions_stream_and_event.py) | Python module; top-level: TEST_ROCM, TEST_CUDA, TestCppExtensionStreamAndEvent |
| [`test/test_cpython_diff_sync.py`](../../../../OSS/pytorch/test/test_cpython_diff_sync.py) | Python module; top-level: _load_module, diff_sync, regen, _FAKE_REL, _FAKE_TAG, _FAKE_UPSTREAM, _OUTSIDE_HUNK_LINE; Unit tests for tools/cpython_diff_sync offline sync helpers. |
| [`test/test_cuda.py`](../../../../OSS/pytorch/test/test_cuda.py) | Python module; top-level: requiresCppContext, load_tests, skipIfNoTorchVision, TEST_CUDAMALLOCASYNC, TEST_CUDA_NATIVE_ALLOCATOR, TEST_LARGE_TENSOR, TEST_MEDIUM_TENSOR |
| [`test/test_cuda_compatibility.py`](../../../../OSS/pytorch/test/test_cuda_compatibility.py) | Python module; top-level: TestCodeCompatibleWithDevice, TestCheckCapability |
| [`test/test_cuda_expandable_segments.py`](../../../../OSS/pytorch/test/test_cuda_expandable_segments.py) | Python module; top-level: _PRIOR_ALLOC_CONF, REPO_ROOT |
| [`test/test_cuda_graph_debug.py`](../../../../OSS/pytorch/test/test_cuda_graph_debug.py) | Python module; top-level: _warmup_op, _capture_graph, TestCUDAGraphDebugInputs, TestCUDAGraphDebugBacktraces, TestCUDAGraphDebugExternalOps |
| [`test/test_cuda_graph_utils.py`](../../../../OSS/pytorch/test/test_cuda_graph_utils.py) | Python module; top-level: _memset_params, _add_child_graph_node, _add_conditional_node, _NESTED_NODE_ADDERS, TestMarkKernels, TestGetGraphData, TestGraphPythonStacks; Tests for CUDA graph utilities: kernel anno… |
| [`test/test_cuda_nvml_based_avail.py`](../../../../OSS/pytorch/test/test_cuda_nvml_based_avail.py) | Python module; top-level: TestExtendedCUDAIsAvail, TestVisibleDeviceParses |
| [`test/test_cuda_primary_ctx.py`](../../../../OSS/pytorch/test/test_cuda_primary_ctx.py) | Python module; top-level: TestCudaPrimaryCtx |
| [`test/test_cuda_sanitizer.py`](../../../../OSS/pytorch/test/test_cuda_sanitizer.py) | Python module; top-level: TestArgumentHandler, tensor_id, stream_id, event_id, TestEventHandler, TestMessages |
| [`test/test_custom_ops.py`](../../../../OSS/pytorch/test/test_custom_ops.py) | Python module; top-level: MyList, MyTensor, device_type, requires_compile, AOTAutogradCopyNoIsPinnedWrapperSubclass, CustomOpTestCaseBase, TestCustomOpTesting |
| [`test/test_dataloader.py`](../../../../OSS/pytorch/test/test_dataloader.py) | Python module; top-level: skipIfNoNumpy, load_tests, TEST_CUDA_IPC, TEST_PIN_MEMORY, mp, JOIN_TIMEOUT, supported_multiprocessing_contexts |
| [`test/test_datapipe.py`](../../../../OSS/pytorch/test/test_datapipe.py) | Python module; top-level: dill, HAS_DILL, HAS_PANDAS, skipIfNoDataFrames, skipTyping, T_co, create_temp_dir_and_files |
| [`test/test_decomp.py`](../../../../OSS/pytorch/test/test_decomp.py) | Python module; top-level: aten, overload_to_aten_name, decomposition_names, core_decomposition_names, _decomp_test_ops, _decomp_test_ops_core_autograd, _sdpa_op_info |
| [`test/test_determination.py`](../../../../OSS/pytorch/test/test_determination.py) | Python module; top-level: DummyOptions, DeterminationTest |
| [`test/test_dispatch.py`](../../../../OSS/pytorch/test/test_dispatch.py) | Python module; top-level: Result, dispatch_keys_to_check, extract_dispatch_table_with_keys, TestDispatch, TestPythonDispatcher |
| [`test/test_dlpack.py`](../../../../OSS/pytorch/test/test_dlpack.py) | Python module; top-level: TensorDLPackWrapper, TestTorchDlPack, TestTorchDlPackDevice, TestReadOnlyDLPack |
| [`test/test_dynamic_shapes.py`](../../../../OSS/pytorch/test/test_dynamic_shapes.py) | Python module; top-level: aten, meta_funcs, register_meta, binary_meta, cat_meta, narrow_copy_symint_meta, expand_symint_meta |
| [`test/test_dynamic_spec_make_fx.py`](../../../../OSS/pytorch/test/test_dynamic_spec_make_fx.py) | Python module; top-level: _reset_uid_counter, _user_input_placeholder_vals, _first_tensor_placeholder_shape, _ModX, _ModXYIndep, _ModXN, TestMakeFxDynamicSpec |
| [`test/test_expanded_weights.py`](../../../../OSS/pytorch/test/test_expanded_weights.py) | Python module; top-level: TestExpandedWeightHelperFunction, TestExpandedWeightFunctional, TestExpandedWeightModule, ContextManagerTests, filter_supported_tests, supported_tests, run_op |
| [`test/test_extension_utils.py`](../../../../OSS/pytorch/test/test_extension_utils.py) | Python module; top-level: DummyPrivateUse1Module, TestExtensionUtils |
| [`test/test_fake_tensor.py`](../../../../OSS/pytorch/test/test_fake_tensor.py) | Python module; top-level: aten, XPU_SLOW_CONV2D_SKIP, expectedFailurePropagateRealTensors, _TestFakeTensorHelpers, TestFakeTensor, make_propagate_real_tensors_cls, TestFakeTensorDevice |
| [`test/test_file_check.py`](../../../../OSS/pytorch/test/test_file_check.py) | Python module; top-level: TestFileCheck |
| [`test/test_flop_counter.py`](../../../../OSS/pytorch/test/test_flop_counter.py) | Python module; top-level: skipIfNoTorchVision, FlopCounterMode, get_total_flops, T, TestFlopCounter, TestFlopCounterDevice, TestFlopCounterCUDA |
| [`test/test_foreach.py`](../../../../OSS/pytorch/test/test_foreach.py) | Python module; top-level: _BOOL_SUB_ERR_MSG, RegularFuncWrapper, ForeachFuncWrapper, InplaceForeachVersionBumpCheck, get_transform_func, TestForeachDevice, check_autodiff_sample |
| [`test/test_function_schema.py`](../../../../OSS/pytorch/test/test_function_schema.py) | Python module; top-level: TestFunctionSchema |
| [`test/test_functional_autograd_benchmark.py`](../../../../OSS/pytorch/test/test_functional_autograd_benchmark.py) | Python module; top-level: PYTORCH_COLLECT_COVERAGE, _FunctionalAutogradBenchmarkHarness, TestFunctionalAutogradBenchmark, TestFunctionalAutogradBenchmarkSlow |
| [`test/test_functional_optim.py`](../../../../OSS/pytorch/test/test_functional_optim.py) | Python module; top-level: MyModule, MyDummyFnOptimizer, TestFunctionalOptimParity |
| [`test/test_functionalization.py`](../../../../OSS/pytorch/test/test_functionalization.py) | Python module; top-level: are_aliased, _functionalize, TestFunctionalization, TestCrossRefFunctionalization, TestViewMetaSerialization |
| [`test/test_functionalization_of_rng_ops.py`](../../../../OSS/pytorch/test/test_functionalization_of_rng_ops.py) | Python module; top-level: count_philox_rand, TestFunctionalizationRngOps, NegativeTest |
| [`test/test_futures.py`](../../../../OSS/pytorch/test/test_futures.py) | Python module; top-level: T, add_one, CustomError, TestFuture |
| [`test/test_fx.py`](../../../../OSS/pytorch/test/test_fx.py) | Python module; top-level: skipIfNoTorchVision, SimpleTest, a_non_torch_leaf, fx_int, fx_int_x2, Point, a_lifted_leaf |
| [`test/test_fx_experimental.py`](../../../../OSS/pytorch/test/test_fx_experimental.py) | Python module; top-level: skipIfNoTorchVision, skipIfNoMkldnn, symbolic_trace_with_rewrite, TestFXExperimental, TestNormalizeOperators, TestNormalizeOperatorsGeneric |
| [`test/test_fx_graph_print.py`](../../../../OSS/pytorch/test/test_fx_graph_print.py) | Python module; top-level: TestFxGraphPrint |
| [`test/test_fx_passes.py`](../../../../OSS/pytorch/test/test_fx_passes.py) | Python module; top-level: logger, TestModule, TestDeepModule, TestPartitionFunctions, _nested_tuple_producer, TestNestedGetitemFunctions, MockOperatorSupport |
| [`test/test_fx_reinplace_pass.py`](../../../../OSS/pytorch/test/test_fx_reinplace_pass.py) | Python module; top-level: TestReinplacePass |
| [`test/test_gpu_trace.py`](../../../../OSS/pytorch/test/test_gpu_trace.py) | Python module; top-level: TestGpuTraceDevice, TestGpuTraceCUDA |
| [`test/test_hop_infra.py`](../../../../OSS/pytorch/test/test_hop_infra.py) | Python module; top-level: do_imports, TestHOPInfra, TestCuteDSLHOPHelpers |
| [`test/test_hub.py`](../../../../OSS/pytorch/test/test_hub.py) | Python module; top-level: sum_of_state_dict, SUM_OF_HUB_EXAMPLE, TORCHHUB_EXAMPLE_RELEASE_URL, TestHub |
| [`test/test_import_stats.py`](../../../../OSS/pytorch/test/test_import_stats.py) | Python module; top-level: TestImportTime |
| [`test/test_indexing.py`](../../../../OSS/pytorch/test/test_indexing.py) | Python module; top-level: TestIndexing, TestIndexingDevice, TestIndexingCUDA, NumpyTestsDevice |
| [`test/test_inspect_utils.py`](../../../../OSS/pytorch/test/test_inspect_utils.py) | Python module; top-level: TestFastBind |
| [`test/test_itt.py`](../../../../OSS/pytorch/test/test_itt.py) | Python module; top-level: load_tests, TestItt |
| [`test/test_jiterator.py`](../../../../OSS/pytorch/test/test_jiterator.py) | Python module; top-level: code_string, jitted_fn, ref_fn, TestPythonJiterator |
| [`test/test_kernel_launch_checks.py`](../../../../OSS/pytorch/test/test_kernel_launch_checks.py) | Python module; top-level: AlwaysCheckCudaLaunchTest |
| [`test/test_legacy_vmap.py`](../../../../OSS/pytorch/test/test_legacy_vmap.py) | Python module; top-level: FALLBACK_REGEX, EnableVmapFallbackWarnings, TestVmapAPILegacy, slice_inputs, reference_vmap, TensorFactory, _vmap_test |
| [`test/test_license.py`](../../../../OSS/pytorch/test/test_license.py) | Python module; top-level: REPO_ROOT, site_packages, distinfo, _audit_fixture, TestLicense |
| [`test/test_linalg.py`](../../../../OSS/pytorch/test/test_linalg.py) | Python module; top-level: f8_msg, mx_msg, blaslt_supported_device, tunableop_matmul, get_tunableop_validators, find_tunableop_result, get_tunableop_untuned_filename |
| [`test/test_logging.py`](../../../../OSS/pytorch/test/test_logging.py) | Python module; top-level: LoggingTest |
| [`test/test_masked.py`](../../../../OSS/pytorch/test/test_masked.py) | Python module; top-level: apply_masked_reduction_along_dim, apply_masked_normalization_along_dim, reference_functions, masked_ops, masked_ops_with_references, masked_ops_with_non_strided_support, _tensor_to_str… |
| [`test/test_maskedtensor.py`](../../../../OSS/pytorch/test/test_maskedtensor.py) | Python module; top-level: _compare_mt_t, _compare_mts, _compare_forward_backward, _create_random_mask, _generate_sample_data, _fix_fn_name, TestBasicsDevice |
| [`test/test_matmul_cuda.py`](../../../../OSS/pytorch/test/test_matmul_cuda.py) | Python module; top-level: _IS_SM8X, xfailIfSM100OrLaterNonRTXAndCondition, rocm_group_gemm_ck_env, prefer_cublaslt_grouped_gemm, sm_carveout, _isolated_gfx942_tf32_rounding, _tf32_rounding_outputs |
| [`test/test_meta.py`](../../../../OSS/pytorch/test/test_meta.py) | Python module; top-level: bf16, f64, f32, f16, c32, c64, c128 |
| [`test/test_mkl_verbose.py`](../../../../OSS/pytorch/test/test_mkl_verbose.py) | Python module; top-level: TestMKLVerbose |
| [`test/test_mkldnn.py`](../../../../OSS/pytorch/test/test_mkldnn.py) | Python module; top-level: skipIfNoTorchVision, gradcheck, gradgradcheck, types, TestMkldnn, TestMkldnnDevice |
| [`test/test_mkldnn_verbose.py`](../../../../OSS/pytorch/test/test_mkldnn_verbose.py) | Python module; top-level: TestMKLDNNVerbose |
| [`test/test_model_exports_to_core_aten.py`](../../../../OSS/pytorch/test/test_model_exports_to_core_aten.py) | Python module; top-level: _get_ops_list, TestQuantizePT2EModels |
| [`test/test_module_tracker.py`](../../../../OSS/pytorch/test/test_module_tracker.py) | Python module; top-level: TestModuleTracker |
| [`test/test_modules.py`](../../../../OSS/pytorch/test/test_modules.py) | Python module; top-level: TestModule, TestModuleCPUOnly |
| [`test/test_monitor.py`](../../../../OSS/pytorch/test/test_monitor.py) | Python module; top-level: TestMonitor, TestMonitorTensorboard |
| [`test/test_mps.py`](../../../../OSS/pytorch/test/test_mps.py) | Python module; top-level: test_consistency_op_db, _ref_test_ops, MPS_UNSUPPORTED_TYPES, MPS_DTYPES, TEST_MPS_MEM_LEAK_CHECK, skipMPSMemoryLeakCheckIf, MpsMemoryLeakCheck |
| [`test/test_multigpu.py`](../../../../OSS/pytorch/test/test_multigpu.py) | Python module; top-level: TEST_CUDAMALLOCASYNC, FIFTY_MIL_CYCLES, _get_graph_by_device, TestMultiGPUDevice, TestMultiGPUCudaOnly, TestCudaComm |
| [`test/test_multiprocessing.py`](../../../../OSS/pytorch/test/test_multiprocessing.py) | Python module; top-level: load_tests, TEST_REPEATS, HAS_SHM_FILES, MAX_WAITING_TIME_IN_SECONDS, TEST_CUDA_IPC, TEST_MULTIGPU, SubProcess |
| [`test/test_multiprocessing_spawn.py`](../../../../OSS/pytorch/test/test_multiprocessing_spawn.py) | Python module; top-level: _test_success_func, _test_success_single_arg_func, _test_exception_single_func, _test_exception_all_func, _test_terminate_signal_func, _test_terminate_exit_func, _test_success_first_th… |
| [`test/test_namedtuple_return_api.py`](../../../../OSS/pytorch/test/test_namedtuple_return_api.py) | Python module; top-level: path, aten_native_yaml, all_operators_with_namedtuple_return, all_operators_with_namedtuple_return_skip_list, TestNamedTupleAPI |
| [`test/test_native_functions.py`](../../../../OSS/pytorch/test/test_native_functions.py) | Python module; top-level: FloatListWrapperModule, IntListWrapperModule, TestNativeFunctions |
| [`test/test_native_mha.py`](../../../../OSS/pytorch/test/test_native_mha.py) | Python module; top-level: TestMHADevice |
| [`test/test_nestedtensor.py`](../../../../OSS/pytorch/test/test_nestedtensor.py) | Python module; top-level: _iter_constructors, _recompiles_for_inputs, random_nt_noncontiguous_pair, noncontiguous_to_padded_tensor, random_nt, random_nt_from_dims, random_nt_from_similar |
| [`test/test_nn.py`](../../../../OSS/pytorch/test/test_nn.py) | Python module; top-level: load_tests, _graph_node_names, TestNN, TestFusionEval, TestConstantPadNd, TestAddRelu, dynamo_wrapper_skips |
| [`test/test_numa_binding.py`](../../../../OSS/pytorch/test/test_numa_binding.py) | Python module; top-level: MockDeviceProperties, _real_open, NumaBindingTest |
| [`test/test_numba_integration.py`](../../../../OSS/pytorch/test/test_numba_integration.py) | Python module; top-level: TestNumbaIntegration |
| [`test/test_numpy_interop.py`](../../../../OSS/pytorch/test/test_numpy_interop.py) | Python module; top-level: TestNumPyInterop |
| [`test/test_opaque_obj_v2.py`](../../../../OSS/pytorch/test/test_opaque_obj_v2.py) | Python module; top-level: Color, CustomDescriptor, ColorWithDescriptor, OpaqueQueue, NestedQueue, RNGState, OpaqueMultiplier |
| [`test/test_openmp.py`](../../../../OSS/pytorch/test/test_openmp.py) | Python module; top-level: device, Network, TestOpenMP_ParallelFor |
| [`test/test_ops.py`](../../../../OSS/pytorch/test/test_ops.py) | Python module; top-level: _variant_ops, _ref_test_ops, reduction_dtype_filter, has_reduction_tag, _ops_and_refs_with_no_numpy_ref, aten, meta_consistency_out_dtype_mismatch_xfails |
| [`test/test_ops_fwd_gradients.py`](../../../../OSS/pytorch/test/test_ops_fwd_gradients.py) | Python module; top-level: _gradcheck_ops, _fwd_grad_all, TestFwdGradients |
| [`test/test_ops_gradients.py`](../../../../OSS/pytorch/test/test_ops_gradients.py) | Python module; top-level: _gradcheck_ops, _bwd_grad_all, TestBwdGradients |
| [`test/test_ops_unbacked.py`](../../../../OSS/pytorch/test/test_ops_unbacked.py) | Python module; top-level: apply_skip_decorators, TestOpsUnbacked; Test suite for OpInfo ops with unbacked symints. |
| [`test/test_optim.py`](../../../../OSS/pytorch/test/test_optim.py) | Python module; top-level: FP16_REDUCED_PRECISION, rosenbrock, drosenbrock, _bf16_state_init_hook, TestOptimRenewed, TestOptimizerLoadStateDictContext |
| [`test/test_out_dtype_op.py`](../../../../OSS/pytorch/test/test_out_dtype_op.py) | Python module; top-level: TestOutDtypeOp, TestOutDtypeOpDevice |
| [`test/test_overrides.py`](../../../../OSS/pytorch/test/test_overrides.py) | Python module; top-level: Tensor, foo, bar, baz, quux, HANDLED_FUNCTIONS_DIAGONAL, implements_diagonal |
| [`test/test_package.py`](../../../../OSS/pytorch/test/test_package.py) | Python module |
| [`test/test_per_overload_api.py`](../../../../OSS/pytorch/test/test_per_overload_api.py) | Python module; top-level: TestPerOverloadAPI |
| [`test/test_precompile.py`](../../../../OSS/pytorch/test/test_precompile.py) | Python module; top-level: _GLOBAL_TENSOR, _UnserializableCtxInput, _PRECOMPILE_PUBLIC_MEMBERS, _precompile_pair, _build_multigraph_artifact, _load_pair, _strip_artifact |
| [`test/test_prims.py`](../../../../OSS/pytorch/test/test_prims.py) | Python module; top-level: NVPRIM_ATEN_FALLBACK_WARNING, GET_ISOLATED_GRAPHMODULE_ERROR, TestPrimsDevice, TestPrimsBasic, TestRefs, TestDecomp, TestPrimsPhiloxOnCUDA |
| [`test/test_privateuseone_python_backend.py`](../../../../OSS/pytorch/test/test_privateuseone_python_backend.py) | Python module; top-level: aten, MyDeviceTensor, wrap, unwrap, add, mul, detach |
| [`test/test_proxy_tensor.py`](../../../../OSS/pytorch/test/test_proxy_tensor.py) | Python module; top-level: aten, strip_end, show_guards, process_failures, USE_TORCHVISION, _create_new_input, UnwrapTensor |
| [`test/test_pruning_op.py`](../../../../OSS/pytorch/test/test_pruning_op.py) | Python module; top-level: PruningOpTest |
| [`test/test_public_bindings.py`](../../../../OSS/pytorch/test/test_public_bindings.py) | Python module; top-level: log, TestPublicBindings |
| [`test/test_python_dispatch.py`](../../../../OSS/pytorch/test/test_python_dispatch.py) | Python module; top-level: _identity, _TraceableWrapperSubclassTestBase, _StaticUnflattenWrapper, _ClassmethodUnflattenWrapper, TestDispatcherPythonBindings, TestPythonRegistration, TestPythonRegistrationCUDA |
| [`test/test_pytree.py`](../../../../OSS/pytorch/test/test_pytree.py) | Python module; top-level: pytree_modules, parametrize_pytree_module, GlobalPoint, GlobalPair, GlobalDummyType, TestEnum, TestGenericPytree |
| [`test/test_quantization.py`](../../../../OSS/pytorch/test/test_quantization.py) | Python module; top-level: log |
| [`test/test_quantize_tensor.py`](../../../../OSS/pytorch/test/test_quantize_tensor.py) | Python module; top-level: _quantize_mxfp8_reference_inner, _quantize_mxfp8_reference_nd, _MXFP8_IMPLEMENTATIONS, _MXFP8_KWARGS, _MXFP8_NO_SWIZZLE_KWARGS, _get_scale_shape, _make_nd_quantize_input |
| [`test/test_reductions.py`](../../../../OSS/pytorch/test/test_reductions.py) | Python module; top-level: _generate_input, _rand_shape, _reduced_shape, TestReductionsDevice, TestReductionsOnCPU |
| [`test/test_rename_privateuse1_to_existing_device.py`](../../../../OSS/pytorch/test/test_rename_privateuse1_to_existing_device.py) | Python module; top-level: DummyPrivateUse1Module, TestRenamePrivateuseoneToExistingBackend |
| [`test/test_reuse_old_whl.py`](../../../../OSS/pytorch/test/test_reuse_old_whl.py) | Python module; top-level: ok_changed_file, TestReuseOldWhl |
| [`test/test_rounded_conversion.py`](../../../../OSS/pytorch/test/test_rounded_conversion.py) | Python module; top-level: FLOAT8_DTYPES, UNSIGNED_DTYPES, NO_MANTISSA_DTYPES, NARROWING, PAIRS, _pair_name, _finite_magnitudes |
| [`test/test_scaled_matmul_cuda.py`](../../../../OSS/pytorch/test/test_scaled_matmul_cuda.py) | Python module; top-level: _IS_CUDA_SM8X, f8_msg, f8_grouped_msg, mx_skip_msg, mxfp8_grouped_mm_skip_msg, cublaslt_fp32_block_skip_msg, cublaslt_grouped_mm_skip_msg |
| [`test/test_scatter_gather_ops.py`](../../../../OSS/pytorch/test/test_scatter_gather_ops.py) | Python module; top-level: TestScatterGather, TestScatterGatherDevice, _expanded_idx, _make_override_triple, _naive_scatter_add, _override_tol, _misaligned_view |
| [`test/test_schema_check.py`](../../../../OSS/pytorch/test/test_schema_check.py) | Python module; top-level: pytorch_test_dir, secretly_aliasing, secretly_mutating, output_is_input, custom_lib, custom_lib_cpu, custom_lib_meta |
| [`test/test_segment_reductions.py`](../../../../OSS/pytorch/test/test_segment_reductions.py) | Python module; top-level: reductions, get_default_value, TestSegmentReductions |
| [`test/test_serialization.py`](../../../../OSS/pytorch/test/test_serialization.py) | Python module; top-level: dill, HAS_DILL_AT_LEAST_0_3_1, can_retrieve_source, FilelikeMock, ClassAMock, ClassBMock, up_size |
| [`test/test_set_default_mobile_cpu_allocator.py`](../../../../OSS/pytorch/test/test_set_default_mobile_cpu_allocator.py) | Python module; top-level: TestSetDefaultMobileCPUAllocator |
| [`test/test_shape_ops.py`](../../../../OSS/pytorch/test/test_shape_ops.py) | Python module; top-level: _generate_input, TestShapeOps, TestShapeOpsCPUOnly |
| [`test/test_sort_and_select.py`](../../../../OSS/pytorch/test/test_sort_and_select.py) | Python module; top-level: TestSortAndSelect, TestSortAndSelectDevice, TestSortAndSelectCUDA |
| [`test/test_sparse.py`](../../../../OSS/pytorch/test/test_sparse.py) | Python module; top-level: _op_supports_any_sparse, reduction_ops_with_sparse_support, binary_ufuncs_with_sparse_support, like_fns_with_sparse_support, hub_sparse_mm_inputs, check_sparse_mm_deterministic, determ… |
| [`test/test_sparse_csr.py`](../../../../OSS/pytorch/test/test_sparse_csr.py) | Python module; top-level: load_tests, no_mkl_sparse, _check_cusparse_spgemm_available, _sparse_csr_ops, _sparse_compressed_ops, binary_functions_with_dense_output, binary_ops_with_dense_output |
| [`test/test_sparse_semi_structured.py`](../../../../OSS/pytorch/test/test_sparse_semi_structured.py) | Python module; top-level: SEMI_STRUCTURED_SUPPORTED_BACKENDS, _IS_SM8X, _IS_SM9X, _IS_HIPSPARSELT_AVAILABLE, _IS_HIPSPARSELT_DEVICE_SUPPORTED, inference_dtypes, training_dtypes |
| [`test/test_spectral_ops.py`](../../../../OSS/pytorch/test/test_spectral_ops.py) | Python module; top-level: has_scipy_fft, REFERENCE_NORM_MODES, _complex_stft, _hermitian_conj, _complex_istft, _stft_reference, skip_helper_for_fft |
| [`test/test_stateless.py`](../../../../OSS/pytorch/test/test_stateless.py) | Python module; top-level: MockModule, MockTiedModule, _run_call_with_mock_module, TestStatelessFunctionalAPI, TestStatelessFunctionalAPIDevice, TestStatelessDeprecation, TestPythonOptimizeMode |
| [`test/test_stateless_rng.py`](../../../../OSS/pytorch/test/test_stateless_rng.py) | Python module; top-level: all_floating_dtypes, all_int_dtypes, int_limits, int_bits, elems_per_call, check_offset_shift, check_offset_overflow |
| [`test/test_stream.py`](../../../../OSS/pytorch/test/test_stream.py) | Python module; top-level: TestStream |
| [`test/test_subclass.py`](../../../../OSS/pytorch/test/test_subclass.py) | Python module; top-level: parametrize_tensor_cls, TestSubclass |
| [`test/test_sympy_utils.py`](../../../../OSS/pytorch/test/test_sympy_utils.py) | Python module; top-level: UNARY_OPS, BINARY_OPS, BITWISE_OPS, UNARY_BOOL_OPS, BINARY_BOOL_OPS, COMPARE_OPS, CONSTANTS |
| [`test/test_tensor_creation_ops.py`](../../../../OSS/pytorch/test/test_tensor_creation_ops.py) | Python module; top-level: _generate_input, _rand_shape, _float_to_int_conversion_helper, TestTensorCreation, TestTensorCreationGeneric, TestTensorCreationCudaOnly, TestRandomTensorCreation |
| [`test/test_tensor_iterator.py`](../../../../OSS/pytorch/test/test_tensor_iterator.py) | Python module; top-level: TestTensorIteratorBuild, TestTensorIteratorDevice |
| [`test/test_tensorboard.py`](../../../../OSS/pytorch/test/test_tensorboard.py) | Python module; top-level: TEST_TENSORBOARD, HAS_TORCHVISION, skipIfNoTorchVision, TEST_MATPLOTLIB, skipIfNoMatplotlib, tensor_N, BaseTestCase |
| [`test/test_testing.py`](../../../../OSS/pytorch/test/test_testing.py) | Python module; top-level: TestTesting, TestFrameworkUtils, _JUNIT_TESTDATA, _REGENERATE_JUNIT_GOLDENS, _HW_CLASSIFICATION_TESTDATA, _FIXTURE_CHILD_ENV, _fixture_child_versions |
| [`test/test_throughput_benchmark.py`](../../../../OSS/pytorch/test/test_throughput_benchmark.py) | Python module; top-level: TwoLayerNetModule, TestThroughputBenchmark |
| [`test/test_torch.py`](../../../../OSS/pytorch/test/test_torch.py) | Python module; top-level: load_tests, AMPERE_OR_ROCM, TEST_CUDAMALLOCASYNC, is_cuda_sm86, NONDETERMINISTIC_ALERT_DEVICES, _test_gather_backward_one_dim, _copy_uses_tiled_transpose |
| [`test/test_torch_config_hash_determinism.py`](../../../../OSS/pytorch/test/test_torch_config_hash_determinism.py) | Python module; top-level: PATH_PATTERN, USERNAME, HOSTNAME, TestConfigModule |
| [`test/test_torchfuzz_repros.py`](../../../../OSS/pytorch/test/test_torchfuzz_repros.py) | Python module; top-level: TestFuzzerCompileIssues; Fuzzer-discovered eager/compile divergence test cases. |
| [`test/test_transformers.py`](../../../../OSS/pytorch/test/test_transformers.py) | Python module; top-level: SdpaShape, Tolerances, use_deterministic_algorithims, default_atol, default_rtol, isSM8XDevice, isSM90Device |
| [`test/test_triton_utils.py`](../../../../OSS/pytorch/test/test_triton_utils.py) | Python module; top-level: TestTritonUtils, TestTritonUtilsCUDA |
| [`test/test_tsan.py`](../../../../OSS/pytorch/test/test_tsan.py) | Python module; top-level: TestTSan |
| [`test/test_type_hints.py`](../../../../OSS/pytorch/test/test_type_hints.py) | Python module; top-level: get_examples_from_docstring, get_all_examples, TestTypeHints |
| [`test/test_type_info.py`](../../../../OSS/pytorch/test/test_type_info.py) | Python module; top-level: load_tests, TestDTypeInfo |
| [`test/test_type_promotion.py`](../../../../OSS/pytorch/test/test_type_promotion.py) | Python module; top-level: load_tests, float_double_default_dtype, TestTypePromotionDevice, TestTypePromotion |
| [`test/test_typing.py`](../../../../OSS/pytorch/test/test_typing.py) | Python module; top-level: DATA_DIR, REVEAL_DIR, PASS_DIR, FAIL_DIR, MYPY_INI, CACHE_DIR, _key_func |
| [`test/test_unary_ufuncs.py`](../../../../OSS/pytorch/test/test_unary_ufuncs.py) | Python module; top-level: unary_ufuncs, reference_filtered_ops, TestUnaryUfuncs, TestUnaryUfuncsCpuOnly, TestUnaryUfuncsCUDADevice |
| [`test/test_utils.py`](../../../../OSS/pytorch/test/test_utils.py) | Python module; top-level: load_tests, RandomDatasetMock, TestCheckpoint, TestCheckpointDeviceType, TestDataLoaderUtils, test_dir, TestCollectEnv |
| [`test/test_utils_config_module.py`](../../../../OSS/pytorch/test/test_utils_config_module.py) | Python module; top-level: TestConfigModule, TestConfigImplications |
| [`test/test_utils_filelock.py`](../../../../OSS/pytorch/test/test_utils_filelock.py) | Python module; top-level: TestFileLock |
| [`test/test_varlen_attention.py`](../../../../OSS/pytorch/test/test_varlen_attention.py) | Python module; top-level: use_fa3, use_fa4, _use_backend, _skip_cudnn_varlen_unsupported, _check_cudnn_varlen_supported, _make_causal_varlen_inputs, _use_cudnn_varlen |
| [`test/test_view_ops.py`](../../../../OSS/pytorch/test/test_view_ops.py) | Python module; top-level: _generate_input, _rand_shape, _make_tensor, TestViewOps, TestOldViewOps, TestOldViewOpsDeviceType |
| [`test/test_weak.py`](../../../../OSS/pytorch/test/test_weak.py) | Python module; top-level: C, WeakTest, WeakKeyDictionaryTestCase, WeakKeyDictionaryScriptObjectTestCase |
| [`test/test_xnnpack_integration.py`](../../../../OSS/pytorch/test/test_xnnpack_integration.py) | Python module; top-level: TestXNNPACKOps |
| [`test/test_xpu.py`](../../../../OSS/pytorch/test/test_xpu.py) | Python module; top-level: TEST_MULTIXPU, HAS_PYZES, cpu_device, xpu_device, any_common_cpu_xpu_one, _xpu_computation_op_list, _xpu_tensor_factory_op_list |
| [`test/test_xpu_expandable_segments.py`](../../../../OSS/pytorch/test/test_xpu_expandable_segments.py) | Python module; top-level: REPO_ROOT |

</details>

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Capstone 06 — Upstream-Quality Contribution](../../../originals/inference-engineering-curriculum/projects/06-upstream-contribution.md)
- [Module 60 — PyTorch Testing, CI, and Triage](../../../originals/pytorch-systems-and-deployment-curriculum/modules/60-pytorch-testing-ci-and-triage.md)
- [Project 06 — Upstream-Ready Contribution](../../../originals/pytorch-systems-and-deployment-curriculum/projects/06-upstream-ready-contribution.md)

### Combined weekly plans
- [Week 05: Checkpoints, CMake and model-state discipline](../../../weeks/week-05.md)
- [Week 10: Quality evaluation and a stronger serving report](../../../weeks/week-10.md)
- [Week 25: A production runtime: vLLM as the default](../../../weeks/week-25.md)
- [Week 35: One upstream-quality contribution](../../../weeks/week-35.md)
- [Week 36: Buffer 3 — deployment and contribution repairs](../../../weeks/week-36.md)
- [Week 38: Portfolio, interviews and systems explanations](../../../weeks/week-38.md)
