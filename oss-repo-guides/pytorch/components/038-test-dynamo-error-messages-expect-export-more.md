# Component 038: test / dynamo, error_messages, expect, export, more

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 265 · **Common types:** `.py` 207, `.expect` 58

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `test/dynamo`, `test/dynamo/mock_modules`, `test/error_messages`, `test/expect`, `test/export`, `test/forward_backward_compatibility`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Python behavior-test flow:** Follow the test runner and shared TestCase/parameterization helpers into setup, operation under test, oracle/assertion and cleanup. Device/dtype/layout decorators expand a single test into a behavior matrix; fixtures and skip/expected-failure files alter collection semantics, so inspect their loader before interpreting a green run. Use the source component and closest neighboring backend/compiler tests to explain the tested contract.

**Scope-specific walk:** Dynamo/export tests exercise Python frame capture, graph breaks/guards, exported program behavior and failure diagnostics. Trace test input → capture/export entry → graph assertions/serialization → runtime result; use matching implementation in components 080/082/083/089–090 and skip/failure registry shards 048–073.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [037](../components/037-test-direct-files-ao-autograd-backends-more.md), [039](../components/039-test-functorch-fx-higher-order-ops-hw-classification-testdata-more.md), [040](../components/040-test-quantization-scripts-spincli-strobelight-more.md), [087](../components/087-torch-testing-utils.md) and the matching phase in [repo traversal Phase 10](../README.md#phase-10). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`test/dynamo/utils.py` — install_guard_manager_testing_hook](<../../../../OSS/pytorch/test/dynamo/utils.py#L60>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/dynamo/utils.py#L60)
- [`test/dynamo/test_id.py` — class IdTests](<../../../../OSS/pytorch/test/dynamo/test_id.py#L14>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/dynamo/test_id.py#L14)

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
| [`test/dynamo/__init__.py`](../../../../OSS/pytorch/test/dynamo/__init__.py) | Python module |
| [`test/dynamo/_test_compiler_bisector_run_helper.py`](../../../../OSS/pytorch/test/dynamo/_test_compiler_bisector_run_helper.py) | Python module; top-level: aten, bad_exp_decomp, patch_exp_decomp, vq, test_fn |
| [`test/dynamo/_test_nested_graph_breaks_helper.py`](../../../../OSS/pytorch/test/dynamo/_test_nested_graph_breaks_helper.py) | Python module; top-level: global1, reset_state, fn, _MODULE_CONST, fn_with_module_global, HELPER_CONSTANT, closure_with_graph_break |
| [`test/dynamo/_triton_extra_import_kernel.py`](../../../../OSS/pytorch/test/dynamo/_triton_extra_import_kernel.py) | Python module; top-level: triton_kernel_with_extra_import |
| [`test/dynamo/imports_non_circular_repro.py`](../../../../OSS/pytorch/test/dynamo/imports_non_circular_repro.py) | Python module; top-level: TestImports; This file is aimed at providing a simple testcase to reproduce (PyTorch repository reference in source file) This means that we cannot rely on torch.dynamo before impor… |
| [`test/dynamo/mock_delete_global_pep562.py`](../../../../OSS/pytorch/test/dynamo/mock_delete_global_pep562.py) | Python module; top-level: __getattr__, create_delete_missing_value_fn |
| [`test/dynamo/mock_modules/__init__.py`](../../../../OSS/pytorch/test/dynamo/mock_modules/__init__.py) | Python module |
| [`test/dynamo/mock_modules/mock_module1.py`](../../../../OSS/pytorch/test/dynamo/mock_modules/mock_module1.py) | Python module; top-level: method1 |
| [`test/dynamo/mock_modules/mock_module2.py`](../../../../OSS/pytorch/test/dynamo/mock_modules/mock_module2.py) | Python module; top-level: Class1, method1 |
| [`test/dynamo/mock_modules/mock_module3.py`](../../../../OSS/pytorch/test/dynamo/mock_modules/mock_module3.py) | Python module; top-level: method1 |
| [`test/dynamo/mock_store_global_crossfile_inline.py`](../../../../OSS/pytorch/test/dynamo/mock_store_global_crossfile_inline.py) | Python module; top-level: global_flag, delete_value, set_flag_true, set_flag_false, delete_value_fn, read_delete_value_fn, store_then_delete_missing_fn |
| [`test/dynamo/test_activation_checkpointing.py`](../../../../OSS/pytorch/test/dynamo/test_activation_checkpointing.py) | Python module; top-level: device_type, requires_distributed, checkpoint_wrapper, _grad, count_ops, collect_fwd_graph_outputs, _InvalidContext |
| [`test/dynamo/test_activation_offloading.py`](../../../../OSS/pytorch/test/dynamo/test_activation_offloading.py) | Python module; top-level: networkx, extract_graph, get_fw_bw_graph, ActivationOffloadingTests, DefaultPartitionerActivationOffloadingTests |
| [`test/dynamo/test_after_aot.py`](../../../../OSS/pytorch/test/dynamo/test_after_aot.py) | Python module; top-level: strip_trailing_whitespace, _make_test_graph, TestAfterAot, TupleOut, TestAfterAotAccelerator, TestWrapCompilerDebugSync |
| [`test/dynamo/test_aot_autograd.py`](../../../../OSS/pytorch/test/dynamo/test_aot_autograd.py) | Python module; top-level: maybe_dupe_op, is_dynamic_shape_test, aten, lib, AotAutogradFallbackTests, AotAutogradFallbackTestsDevice |
| [`test/dynamo/test_aot_autograd_cache.py`](../../../../OSS/pytorch/test/dynamo/test_aot_autograd_cache.py) | Python module; top-level: ACC_TYPE, HAS_ACCELERATOR, _acc_supports_bf16, ACC_SUPPORTS_BF16, device_type, CustomPreGradPassRemoveIdentMuls, CustomPreGradPassRemoveIdentMulsNoUUID |
| [`test/dynamo/test_aot_compile.py`](../../../../OSS/pytorch/test/dynamo/test_aot_compile.py) | Python module; top-level: MY_LAMBDA, EPS, AOT_TEST_TYPEVAR, _MINTED_PREFIXES, _aot_pep695_generic, aot_eager_regional_inductor, SingleCondModel |
| [`test/dynamo/test_autograd_function.py`](../../../../OSS/pytorch/test/dynamo/test_autograd_function.py) | Python module; top-level: device_type, CustomFunc1, CustomFunc3, Module1, Module2, Module3, Module4 |
| [`test/dynamo/test_backends.py`](../../../../OSS/pytorch/test/dynamo/test_backends.py) | Python module; top-level: Seq, Conv_Bn_Relu, TestOptimizations, NormalizeIRTests, MPSSupportedTest, TestExplainWithBackend, TestCustomBackendAPI |
| [`test/dynamo/test_backward_higher_order_ops.py`](../../../../OSS/pytorch/test/dynamo/test_backward_higher_order_ops.py) | Python module; top-level: _multiply, _multiply_invoke, BackwardHigherOrderOpTests |
| [`test/dynamo/test_base_hop.py`](../../../../OSS/pytorch/test/dynamo/test_base_hop.py) | Python module; top-level: normalize_graph, InvokeQuantTest, invoke_quant_test, BaseHOPTest |
| [`test/dynamo/test_base_output.py`](../../../../OSS/pytorch/test/dynamo/test_base_output.py) | Python module; top-level: maybe_skip, TestBaseOutput |
| [`test/dynamo/test_benchmark_runner.py`](../../../../OSS/pytorch/test/dynamo/test_benchmark_runner.py) | Python module; top-level: REPO_ROOT, requires_distributed, BenchmarkRunnerTests |
| [`test/dynamo/test_buffers_override.py`](../../../../OSS/pytorch/test/dynamo/test_buffers_override.py) | Python module; top-level: TestBuffersOverride |
| [`test/dynamo/test_bytearray.py`](../../../../OSS/pytorch/test/dynamo/test_bytearray.py) | Python module; top-level: _rosetta, Indexable, BrokenIterable, ByteArrayTest; Tests for ByteArrayVariable: bytearray support in Dynamo. |
| [`test/dynamo/test_bytecode_debugger.py`](../../../../OSS/pytorch/test/dynamo/test_bytecode_debugger.py) | Python module; top-level: InteractiveDebugSession, TestBytecodeDebugger; Tests for torch._dynamo.bytecode_debugger |
| [`test/dynamo/test_bytecode_utils.py`](../../../../OSS/pytorch/test/dynamo/test_bytecode_utils.py) | Python module; top-level: coalesced_co_lines, BytecodeTests, BytecodeHookTests |
| [`test/dynamo/test_call_protocol.py`](../../../../OSS/pytorch/test/dynamo/test_call_protocol.py) | Python module; top-level: _NOT_CALLABLE_OBJECT, _A_MODULE, _NoCall, _WithCall, _WithCallChild, _WithUntraceableCall, TpCallTests; Tests for tp_call: callable() (PyCallable_Check) and the __call__ slot. |
| [`test/dynamo/test_callback.py`](../../../../OSS/pytorch/test/dynamo/test_callback.py) | Python module; top-level: device_type, CallbackTests |
| [`test/dynamo/test_check_type_id.py`](../../../../OSS/pytorch/test/dynamo/test_check_type_id.py) | Python module; top-level: TestCheckTypeId; Test for TYPE_MATCH guard and ___check_type_id function. |
| [`test/dynamo/test_compile.py`](../../../../OSS/pytorch/test/dynamo/test_compile.py) | Python module; top-level: ToyModel, InPlaceCompilationTests, PublicTorchCompilerTests, FullgraphTests |
| [`test/dynamo/test_compiler_bisector.py`](../../../../OSS/pytorch/test/dynamo/test_compiler_bisector.py) | Python module; top-level: aten, f32, i64, i32, TestCompilerBisector, TestCompilerBisectorDevice, TestCompilerBisectorCuda |
| [`test/dynamo/test_complex.py`](../../../../OSS/pytorch/test/dynamo/test_complex.py) | Python module; top-level: ComplexDynamoTestCase, sample_function, ComplexTests |
| [`test/dynamo/test_comprehensions.py`](../../../../OSS/pytorch/test/dynamo/test_comprehensions.py) | Python module; top-level: count_op, ComprehensionTests, NestedGraphBreakTests; Tests for comprehension graph break handling In Python 3.12+, comprehensions are inlined into the parent function's bytecode rather… |
| [`test/dynamo/test_comptime.py`](../../../../OSS/pytorch/test/dynamo/test_comptime.py) | Python module; top-level: FILE, SELF, ComptimeTests |
| [`test/dynamo/test_config.py`](../../../../OSS/pytorch/test/dynamo/test_config.py) | Python module; top-level: ConfigTests |
| [`test/dynamo/test_constant_variable_tables.py`](../../../../OSS/pytorch/test/dynamo/test_constant_variable_tables.py) | Python module; top-level: _name, ConstantVariableTableTests; Tests for the per-type tp_methods / tp_getset / tp_members of ConstantVariable. |
| [`test/dynamo/test_contains_protocol.py`](../../../../OSS/pytorch/test/dynamo/test_contains_protocol.py) | Python module; top-level: WithContains, WithIterNoContains, WithGetitemNoContains, WithContainsAndIter, ListIterWrapper, ListGetitemWrapper, DictIterWrapper; Tests for the `in` operator and __contains__ protoco… |
| [`test/dynamo/test_contextvars.py`](../../../../OSS/pytorch/test/dynamo/test_contextvars.py) | Python module; top-level: TestContextVars |
| [`test/dynamo/test_ctx_manager.py`](../../../../OSS/pytorch/test/dynamo/test_ctx_manager.py) | Python module; top-level: device_type, _variable, _variable1, z_glb, k_glb, set_default_dtype, Boom |
| [`test/dynamo/test_cudagraphs.py`](../../../../OSS/pytorch/test/dynamo/test_cudagraphs.py) | Python module; top-level: composed, assert_aot_autograd_counter, patch_all, N_ITERS, TestAotCudagraphs |
| [`test/dynamo/test_cudagraphs_expandable_segments.py`](../../../../OSS/pytorch/test/dynamo/test_cudagraphs_expandable_segments.py) | Python module; top-level: pytorch_test_dir, REPO_ROOT |
| [`test/dynamo/test_debug_utils.py`](../../../../OSS/pytorch/test/dynamo/test_debug_utils.py) | Python module; top-level: f32, i64, i32, TestDebugUtils, TestDeviceSystemInfoComment, TestDebugUtilsDevice, TestDebugUtilsCUDAOnly |
| [`test/dynamo/test_decorators.py`](../../../../OSS/pytorch/test/dynamo/test_decorators.py) | Python module; top-level: my_custom_function, tensor_constant_result, CodelessCallPartial, DecoratorTests |
| [`test/dynamo/test_deque_reconstruct.py`](../../../../OSS/pytorch/test/dynamo/test_deque_reconstruct.py) | Python module; top-level: TestDequeReconstruct |
| [`test/dynamo/test_deviceguard.py`](../../../../OSS/pytorch/test/dynamo/test_deviceguard.py) | Python module; top-level: TestDeviceGuard, TestDeviceGuardWithInterface |
| [`test/dynamo/test_dicts.py`](../../../../OSS/pytorch/test/dynamo/test_dicts.py) | Python module; top-level: _BadCmpExc, _BadCmp, SimpleDict, DummyUserDict, FakeMapping, DictTests, DictGuardTests |
| [`test/dynamo/test_dynamic_shapes.py`](../../../../OSS/pytorch/test/dynamo/test_dynamic_shapes.py) | Python module; top-level: test_classes, make_dynamic_cls, tests |
| [`test/dynamo/test_dynamic_spec.py`](../../../../OSS/pytorch/test/dynamo/test_dynamic_spec.py) | Python module; top-level: _reset_uid_counter, _tensor_placeholder_shape, _tensor_placeholders, TestShapeVarConstruction, TestIntVarConstruction, TestIntVarArithmetic, TestTensorSpecConstruction |
| [`test/dynamo/test_dynamo_decompositions.py`](../../../../OSS/pytorch/test/dynamo/test_dynamo_decompositions.py) | Python module; top-level: TestDynamoDecompositions, TestDynamoDecompositionsNumerics, TestDynamoDecompositionsCUDAOnly |
| [`test/dynamo/test_dynamo_ops.py`](../../../../OSS/pytorch/test/dynamo/test_dynamo_ops.py) | Python module; top-level: test_inplace_ops_propagate_requires_grad_metadata_skips, TestTensorMetaProp; Tests for operator behavior during Dynamo tracing. |
| [`test/dynamo/test_dynamo_profiler.py`](../../../../OSS/pytorch/test/dynamo/test_dynamo_profiler.py) | Python module; top-level: DynamoProfilerTests; Tests for the Dynamo Profiler functionality. |
| [`test/dynamo/test_einops.py`](../../../../OSS/pytorch/test/dynamo/test_einops.py) | Python module; top-level: HAS_EINOPS, einops_version_sanitized, HAS_EINOPS_PACK, TestEinops |
| [`test/dynamo/test_enum.py`](../../../../OSS/pytorch/test/dynamo/test_enum.py) | Python module; top-level: _MIXIN_ENUM_CASES, _COMPARISON_OPS, EnumTests |
| [`test/dynamo/test_error_messages.py`](../../../../OSS/pytorch/test/dynamo/test_error_messages.py) | Python module; top-level: GenericCtxMgr, WarningOnceLogger, warning_once_logger, ErrorMessagesTest, ErrorMessagesAcceleratorTest |
| [`test/dynamo/test_exc.py`](../../../../OSS/pytorch/test/dynamo/test_exc.py) | Python module; top-level: _source_location_capture, _capture_y_source_location, _format_multiline_source_location, ExcTests |
| [`test/dynamo/test_exception_contract.py`](../../../../OSS/pytorch/test/dynamo/test_exception_contract.py) | Python module; top-level: OPS, TestIndexErrorContract, TestConstantFoldedExceptionContract; Tests that torch.compile preserves the IndexError exception contract for out-of-range dimension/index arguments, match… |
| [`test/dynamo/test_exceptions.py`](../../../../OSS/pytorch/test/dynamo/test_exceptions.py) | Python module; top-level: CustomException, CustomExceptionMeta, CustomExceptionWithInstanceCheck, CustomExceptionWithArgs, MyException, WRITABLE_BASE_EXCEPTION_ATTRS, exception_attr_value |
| [`test/dynamo/test_exitstack.py`](../../../../OSS/pytorch/test/dynamo/test_exitstack.py) | Python module; top-level: set_default_dtype, TestExitStack |
| [`test/dynamo/test_export.py`](../../../../OSS/pytorch/test/dynamo/test_export.py) | Python module; top-level: dynamo_assume_constant_result_global_function, ExportTests, ExportTestsSubprocess, ExportTestsDevice; PYTEST_DONT_REWRITE (prevents pytest from rewriting assertions, which interferes w… |
| [`test/dynamo/test_export_mutations.py`](../../../../OSS/pytorch/test/dynamo/test_export_mutations.py) | Python module; top-level: MutationExportTests |
| [`test/dynamo/test_fake_distributed.py`](../../../../OSS/pytorch/test/dynamo/test_fake_distributed.py) | Python module; top-level: normalize_graph, TestFakeDistributed, TestFakeDistributedP2P, TestFakeDistributedP2PSubgroup |
| [`test/dynamo/test_flat_apply.py`](../../../../OSS/pytorch/test/dynamo/test_flat_apply.py) | Python module; top-level: distance, Norm, Point, InputData, InputInvalid, OutputData, OutputInvalid |
| [`test/dynamo/test_frame_init.py`](../../../../OSS/pytorch/test/dynamo/test_frame_init.py) | Python module; top-level: target_with_varkwargs, varkwargs_code1, varkwargs_code2, target_with_varargs, varargs_code1, varargs_code2, invalidate |
| [`test/dynamo/test_free_threading.py`](../../../../OSS/pytorch/test/dynamo/test_free_threading.py) | Python module; top-level: NTHREADS, ITERS, TIMEOUT, all_stacks, run_threads, run_threads_with_reset, hot_fn; Concurrent use of torch.compile from several threads. |
| [`test/dynamo/test_functions.py`](../../../../OSS/pytorch/test/dynamo/test_functions.py) | Python module; top-level: T, d, e, flag, CustomDictSubclass, clip01, constant3 |
| [`test/dynamo/test_fwd_loss_bwd.py`](../../../../OSS/pytorch/test/dynamo/test_fwd_loss_bwd.py) | Python module; top-level: TestForwardLossBackward |
| [`test/dynamo/test_fx_annotate.py`](../../../../OSS/pytorch/test/dynamo/test_fx_annotate.py) | Python module; top-level: checkpoint_wrapper, AnnotateTests, AnnotateTestsDevice |
| [`test/dynamo/test_fx_graph_runnable.py`](../../../../OSS/pytorch/test/dynamo/test_fx_graph_runnable.py) | Python module; top-level: FxGraphRunnableArtifactFilter, StructuredTracePayloadFormatter, trace_log, ToyModel, FxGraphRunnableTestBase, FxGraphRunnableTest, FxGraphRunnableTritonTest |
| [`test/dynamo/test_fx_passes_pre_grad.py`](../../../../OSS/pytorch/test/dynamo/test_fx_passes_pre_grad.py) | Python module; top-level: FxPassesPreGradTests |
| [`test/dynamo/test_generator.py`](../../../../OSS/pytorch/test/dynamo/test_generator.py) | Python module; top-level: GeneratorTestsBase, GeneratorTests, TestGeneratorSend, TestGeneratorClose, TestGeneratorThrow, TestGeneratorPEP, TestGeneratorCoroutine |
| [`test/dynamo/test_getitem.py`](../../../../OSS/pytorch/test/dynamo/test_getitem.py) | Python module; top-level: GetItemTests, SetDelItemTests, GetItemAcceleratorTests; Tests for generic_getitem: CPython PyObject_GetItem dispatch in Dynamo. |
| [`test/dynamo/test_global.py`](../../../../OSS/pytorch/test/dynamo/test_global.py) | Python module; top-level: Pair, Foo, g_counter, g_list, g_dict, g_object, g_tensor |
| [`test/dynamo/test_graph_deduplication.py`](../../../../OSS/pytorch/test/dynamo/test_graph_deduplication.py) | Python module; top-level: graph_str, GraphDededuplicationTests |
| [`test/dynamo/test_graph_region_tracker.py`](../../../../OSS/pytorch/test/dynamo/test_graph_region_tracker.py) | Python module; top-level: GraphRegionTrackerTests |
| [`test/dynamo/test_guard_exclusion.py`](../../../../OSS/pytorch/test/dynamo/test_guard_exclusion.py) | Python module; top-level: GraphTracker, TestGuardExclusion |
| [`test/dynamo/test_guard_manager.py`](../../../../OSS/pytorch/test/dynamo/test_guard_manager.py) | Python module; top-level: RootGuardManager, DictGuardManager, GetAttrGuardAccessor, GetItemGuardAccessor, TypeGuardAccessor, OBJECT_ALIASING, install_object_aliasing_guard |
| [`test/dynamo/test_guard_serialization.py`](../../../../OSS/pytorch/test/dynamo/test_guard_serialization.py) | Python module; top-level: _FrameState, GlobalModule, GlobalNestedModule, global_func, keep_defaults, keep_kwdefaults, keep_attribute |
| [`test/dynamo/test_higher_order_ops.py`](../../../../OSS/pytorch/test/dynamo/test_higher_order_ops.py) | Python module; top-level: device_type, count_ops, Obj, MyModule, global_obj, global_module, global_var |
| [`test/dynamo/test_hooks.py`](../../../../OSS/pytorch/test/dynamo/test_hooks.py) | Python module; top-level: compiler_fn, global_hook_0, global_hook_1, global_hook_2, h0, ClassWithVal, HooksTests |
| [`test/dynamo/test_id.py`](../../../../OSS/pytorch/test/dynamo/test_id.py) | Python module; top-level: IdTests |
| [`test/dynamo/test_inline_and_install.py`](../../../../OSS/pytorch/test/dynamo/test_inline_and_install.py) | Python module; top-level: test_classes, make_dynamic_cls, tests |
| [`test/dynamo/test_input_attr_tracking.py`](../../../../OSS/pytorch/test/dynamo/test_input_attr_tracking.py) | Python module; top-level: TestInputAttrTracking |
| [`test/dynamo/test_install_free_tensors.py`](../../../../OSS/pytorch/test/dynamo/test_install_free_tensors.py) | Python module; top-level: compile_and_extract_graph, get_num_input_nodes, SimpleLinearModule, ResBlock, InstallParamsAsGraphAttrTests, InstallParamsWhenExport |
| [`test/dynamo/test_interop.py`](../../../../OSS/pytorch/test/dynamo/test_interop.py) | Python module; top-level: device_type, fn, InteropTests |
| [`test/dynamo/test_iterators.py`](../../../../OSS/pytorch/test/dynamo/test_iterators.py) | Python module; top-level: CustomIterable, CustomIterator, SequenceClass, CustomList, CustomDict, CustomSet, CustomSetDefaultIter |
| [`test/dynamo/test_lazy_constant.py`](../../../../OSS/pytorch/test/dynamo/test_lazy_constant.py) | Python module; top-level: _constant_vt_capture, _StrSubclass, _IntSubclass, _FloatSubclass, _GLOBAL_STR_SUBCLASS, _GLOBAL_INT_SUBCLASS, _capture_constant_vt |
| [`test/dynamo/test_len_protocol.py`](../../../../OSS/pytorch/test/dynamo/test_len_protocol.py) | Python module; top-level: _BaseSequenceLen, TestListLen, TestTupleLen, _BaseMappingLen, TestDictLen, TestOrderedDictLen, TestDefaultDictLen; Comprehensive tests for len() builtin and __len__() method protocol i… |
| [`test/dynamo/test_list.py`](../../../../OSS/pytorch/test/dynamo/test_list.py) | Python module; top-level: lst, AlwaysEqualForListRemove, NeverEqualForListRemove, DequeSubclassForRemove, IndexForListPop, IntEnumForListPop, CmpKeyForListSort |
| [`test/dynamo/test_logging.py`](../../../../OSS/pytorch/test/dynamo/test_logging.py) | Python module; top-level: requires_gpu, requires_distributed, device_type, munge_shape_guards, munge_global_state_json, LOG_PREFIX_PATTERNS, normalize_log_line |
| [`test/dynamo/test_mapping_ops.py`](../../../../OSS/pytorch/test/dynamo/test_mapping_ops.py) | Python module; top-level: WithSetitemViaMapping, _DictSubclassParam, _make_defaultdict, _MAPPING_TYPES, TestMpAssSubscript; Tests for mapping protocol operations (mp_*) in PyTorch Dynamo. |
| [`test/dynamo/test_metrics_context.py`](../../../../OSS/pytorch/test/dynamo/test_metrics_context.py) | Python module; top-level: TestMetricsContext |
| [`test/dynamo/test_minifier.py`](../../../../OSS/pytorch/test/dynamo/test_minifier.py) | Python module; top-level: MinifierTests, MinifierTestsDevice, TestDynamoMinifierBackend, TestAutocastDeviceDetection, ReproGenerationTests |
| [`test/dynamo/test_misc.py`](../../../../OSS/pytorch/test/dynamo/test_misc.py) | Python module; top-level: pytree_modules, parametrize_pytree_module, MyTuple, T, TPFLAGS_MAPPING, GLOBAL_INT, global_check_message |
| [`test/dynamo/test_model_output.py`](../../../../OSS/pytorch/test/dynamo/test_model_output.py) | Python module; top-level: maybe_skip, TestHFPretrained, TestModelOutput, TestModelOutputBert |
| [`test/dynamo/test_modes.py`](../../../../OSS/pytorch/test/dynamo/test_modes.py) | Python module; top-level: device_type, TestMode, HopDetectionError, TestModeRaises, TorchDispatchModeTests, TorchFunctionModeTests, InvokeSubgraphBackendTests |
| [`test/dynamo/test_modules.py`](../../../../OSS/pytorch/test/dynamo/test_modules.py) | Python module; top-level: _variable, _variable1, update_global, BasicModule, FnMember, FnMemberCmp, SubmoduleExample |
| [`test/dynamo/test_nb_and.py`](../../../../OSS/pytorch/test/dynamo/test_nb_and.py) | Python module; top-level: TestNbAnd; Tests for nb_and (&) operator in PyTorch Dynamo. |
| [`test/dynamo/test_nb_bool.py`](../../../../OSS/pytorch/test/dynamo/test_nb_bool.py) | Python module; top-level: _Color, NbBoolTests; Tests for nb_bool / generic_is_true: bool() via PyObject_IsTrue in Dynamo. |
| [`test/dynamo/test_nb_divmod.py`](../../../../OSS/pytorch/test/dynamo/test_nb_divmod.py) | Python module; top-level: TestNbDivmod |
| [`test/dynamo/test_nb_float.py`](../../../../OSS/pytorch/test/dynamo/test_nb_float.py) | Python module; top-level: NbFloatTests; Tests for nb_float_impl: unified __float__ / float() protocol in Dynamo. |
| [`test/dynamo/test_nb_floordiv.py`](../../../../OSS/pytorch/test/dynamo/test_nb_floordiv.py) | Python module; top-level: TestNbFloorDivide |
| [`test/dynamo/test_nb_index.py`](../../../../OSS/pytorch/test/dynamo/test_nb_index.py) | Python module; top-level: NbIndexTests; Tests for nb_index_impl: unified __index__ / operator.index protocol in Dynamo. |
| [`test/dynamo/test_nb_int.py`](../../../../OSS/pytorch/test/dynamo/test_nb_int.py) | Python module; top-level: NbIntTests; Tests for nb_int_impl: unified __int__ / int() protocol in Dynamo. |
| [`test/dynamo/test_nb_matrix_multiply.py`](../../../../OSS/pytorch/test/dynamo/test_nb_matrix_multiply.py) | Python module; top-level: UserDefinedClassWithMatMul, LeftMatMulClass, RightMatMulClass, TestNbMatrixMultiply |
| [`test/dynamo/test_nb_multiply.py`](../../../../OSS/pytorch/test/dynamo/test_nb_multiply.py) | Python module; top-level: UserDefinedClassWithMul, LeftMulClass, RightMulClass, _IntSubWithMul, _BaseWithMul, _SubWithMul, _InheritedSub; Tests for the * and *= operators in PyTorch Dynamo (nb_multiply slot). |
| [`test/dynamo/test_nb_operators.py`](../../../../OSS/pytorch/test/dynamo/test_nb_operators.py) | Python module; top-level: UserDefinedDict, UserDefinedClassWithOr, LeftOrClass, RightOrClass, MyDict, MySet, NonDict; Tests for nb_or (\|, or), nb_subtract (-), nb_add (+) operators in PyTorch Dynamo. |
| [`test/dynamo/test_nb_power.py`](../../../../OSS/pytorch/test/dynamo/test_nb_power.py) | Python module; top-level: TestNbPower |
| [`test/dynamo/test_nb_remainder.py`](../../../../OSS/pytorch/test/dynamo/test_nb_remainder.py) | Python module; top-level: TestNbRemainder |
| [`test/dynamo/test_nb_shift.py`](../../../../OSS/pytorch/test/dynamo/test_nb_shift.py) | Python module; top-level: TestNbLshift, TestNbRshift |
| [`test/dynamo/test_nb_truediv.py`](../../../../OSS/pytorch/test/dynamo/test_nb_truediv.py) | Python module; top-level: TestNbTrueDivide |
| [`test/dynamo/test_nb_unary.py`](../../../../OSS/pytorch/test/dynamo/test_nb_unary.py) | Python module; top-level: UNARY_OPS, ALL_UNARY_OPS, NbUnaryTests; Tests for nb unary: unary ops via PyNumber_slot. |
| [`test/dynamo/test_nb_xor.py`](../../../../OSS/pytorch/test/dynamo/test_nb_xor.py) | Python module; top-level: TestNbXor; Tests for nb_xor (^) operator in PyTorch Dynamo. |
| [`test/dynamo/test_nested_graph_breaks.py`](../../../../OSS/pytorch/test/dynamo/test_nested_graph_breaks.py) | Python module; top-level: CustomizedCtxManager, GraphBreakingIterator, GraphBreakingIterable, GraphBreakingInt, NestedGraphBreakTests |
| [`test/dynamo/test_nested_graph_breaks_wrapped.py`](../../../../OSS/pytorch/test/dynamo/test_nested_graph_breaks_wrapped.py) | Python module; top-level: test_classes, make_nested_cls, tests, test, NestedGraphBreaksDecoratorTests, NestedGraphBreaksDefaultsTests, NestedGraphBreaksFunctionTests |
| [`test/dynamo/test_nops.py`](../../../../OSS/pytorch/test/dynamo/test_nops.py) | Python module; top-level: c, fn1, fn2, fn3, with_debug_nops, NopTests |
| [`test/dynamo/test_optimizers.py`](../../../../OSS/pytorch/test/dynamo/test_optimizers.py) | Python module; top-level: MyOptimizer, End2EndTests; PYTEST_DONT_REWRITE (prevents pytest from rewriting assertions, which interferes with test_adam in OptimizerTests) |
| [`test/dynamo/test_package.py`](../../../../OSS/pytorch/test/dynamo/test_package.py) | Python module; top-level: _requires_triton_for_inductor, _requires_triton_for_accelerator, import_from_path, hooked_forward, doubling_pack, identity_unpack, INLINEABLE_HOOKS |
| [`test/dynamo/test_pgo.py`](../../../../OSS/pytorch/test/dynamo/test_pgo.py) | Python module; top-level: PgoTest |
| [`test/dynamo/test_polyfills.py`](../../../../OSS/pytorch/test/dynamo/test_polyfills.py) | Python module; top-level: TestGroupTensorsByDeviceAndDtype |
| [`test/dynamo/test_pre_dispatch.py`](../../../../OSS/pytorch/test/dynamo/test_pre_dispatch.py) | Python module; top-level: PreDispatchTests |
| [`test/dynamo/test_precompile_context.py`](../../../../OSS/pytorch/test/dynamo/test_precompile_context.py) | Python module; top-level: PrecompileContextTests |
| [`test/dynamo/test_precompile_package.py`](../../../../OSS/pytorch/test/dynamo/test_precompile_package.py) | Python module; top-level: _user_op, _act, _relu, _act, _sigmoid, _RAW_DESCRIPTOR_TARGET, _RAW_DESCRIPTOR_VALUES |
| [`test/dynamo/test_profiler.py`](../../../../OSS/pytorch/test/dynamo/test_profiler.py) | Python module; top-level: DynamoProfilerTests |
| [`test/dynamo/test_pycode.py`](../../../../OSS/pytorch/test/dynamo/test_pycode.py) | Python module; top-level: SimpleLinearModule, TestPycode |
| [`test/dynamo/test_python_autograd.py`](../../../../OSS/pytorch/test/dynamo/test_python_autograd.py) | Python module; top-level: _name, fresh_name, Variable, TapeEntry, gradient_tape, reset_tape, grad |
| [`test/dynamo/test_python_dispatcher.py`](../../../../OSS/pytorch/test/dynamo/test_python_dispatcher.py) | Python module; top-level: PythonDispatcherTests, PythonDispatcherTestsDevice |
| [`test/dynamo/test_recompile_ux.py`](../../../../OSS/pytorch/test/dynamo/test_recompile_ux.py) | Python module; top-level: device_type, RecompileUxTests, RecompileLimitKwargTests, _count_graphs, _count_sin_graphs, _count_add_graphs, IsolateRecompilesTests |
| [`test/dynamo/test_recompiles.py`](../../../../OSS/pytorch/test/dynamo/test_recompiles.py) | Python module; top-level: RecompileTests, FloatGuardBitwiseTests |
| [`test/dynamo/test_reconstruct.py`](../../../../OSS/pytorch/test/dynamo/test_reconstruct.py) | Python module; top-level: _filter_instructions, _force_tensor_descriptor_support, ReconstructTest |
| [`test/dynamo/test_regional_inductor.py`](../../../../OSS/pytorch/test/dynamo/test_regional_inductor.py) | Python module; top-level: device_type, aot_eager_regional_inductor, RegionalInductorTests, RegionalInductorInvokeSubgraphTests, TestRegionalOutputCode, RegionalInductorPartitionTests |
| [`test/dynamo/test_regional_inductor_config.py`](../../../../OSS/pytorch/test/dynamo/test_regional_inductor_config.py) | Python module; top-level: NestedRegionInductorConfigTests |
| [`test/dynamo/test_reorder_logs.py`](../../../../OSS/pytorch/test/dynamo/test_reorder_logs.py) | Python module; top-level: logger, logger_test, CustomLogger, _previous_logger_class, f_info, f_isEnabledFor, f_warning_once |
| [`test/dynamo/test_repr_protocol.py`](../../../../OSS/pytorch/test/dynamo/test_repr_protocol.py) | Python module; top-level: _Color, _OpaqueReprDescriptorObject, _Slotted, _SetSubclass, _FrozenSetSubclass, _ListSubclass, _DictSubclass; Tests for tp_repr / generic_repr: repr() via PyObject_Repr in Dynamo. |
| [`test/dynamo/test_repros.py`](../../../../OSS/pytorch/test/dynamo/test_repros.py) | Python module; top-level: _orig_module_call, lib, _GLOBAL_CPU_TENSOR, HAS_MSGSPEC, HAS_OMEGACONF, exists, maybe; PYTEST_DONT_REWRITE (prevents pytest from rewriting assertions, which interferes with test_rewrit… |
| [`test/dynamo/test_resume.py`](../../../../OSS/pytorch/test/dynamo/test_resume.py) | Python module; top-level: fn_creator, ResumeFunctionTests |
| [`test/dynamo/test_sdpa.py`](../../../../OSS/pytorch/test/dynamo/test_sdpa.py) | Python module; top-level: TestSDPA |
| [`test/dynamo/test_sentinel.py`](../../../../OSS/pytorch/test/dynamo/test_sentinel.py) | Python module; top-level: SentinelTests |
| [`test/dynamo/test_sequence_ops.py`](../../../../OSS/pytorch/test/dynamo/test_sequence_ops.py) | Python module; top-level: UserDefinedList, UserDefinedTuple, UserDefinedDeque, UserDefinedDequeCustomInit, UserDefinedDequeMaxlenInit, UserDefinedSequence, IndexLike; Tests for sequence protocol operations (sq_… |
| [`test/dynamo/test_sets.py`](../../../../OSS/pytorch/test/dynamo/test_sets.py) | Python module; top-level: SetSubclass, FrozenstSubclass, BadCmp, _BaseSetTests, CustomSetTests, CustomNewSetTests, MiscTests |
| [`test/dynamo/test_side_effect_replay_registry.py`](../../../../OSS/pytorch/test/dynamo/test_side_effect_replay_registry.py) | Python module; top-level: SideEffectReplayRegistryTests |
| [`test/dynamo/test_skip_guard_eval_unsafe.py`](../../../../OSS/pytorch/test/dynamo/test_skip_guard_eval_unsafe.py) | Python module; top-level: my_custom_function, RunDiffGuardTests |
| [`test/dynamo/test_skip_non_tensor.py`](../../../../OSS/pytorch/test/dynamo/test_skip_non_tensor.py) | Python module; top-level: _variable, _variable_2, user_function, user_generator, MyModule, SkipNonTensorTests |
| [`test/dynamo/test_sources.py`](../../../../OSS/pytorch/test/dynamo/test_sources.py) | Python module; top-level: CausalLMOutputWithPast, SourceTests |
| [`test/dynamo/test_str_protocol.py`](../../../../OSS/pytorch/test/dynamo/test_str_protocol.py) | Python module; top-level: _OpaqueStrDescriptorObject, TpStrTests, TpStrUserDefinedTests, TpStrExceptionTests, FStringGraphBreakTests, FStringMutationTests; Tests for tp_str / generic_str behavior in Dynamo. |
| [`test/dynamo/test_streams.py`](../../../../OSS/pytorch/test/dynamo/test_streams.py) | Python module; top-level: remove_file_comment, print_graph, strip_annotation_desc, compile_and_get_synchronize_device_args, TestStreamsGeneric, TestStreams, TestStreamsCUDASpecific |
| [`test/dynamo/test_structured_trace.py`](../../../../OSS/pytorch/test/dynamo/test_structured_trace.py) | Python module; top-level: device_type, HAS_TLPARSE, requires_tlparse, requires_distributed, example_fn, example_training_fn, dynamo_error_fn |
| [`test/dynamo/test_subclasses.py`](../../../../OSS/pytorch/test/dynamo/test_subclasses.py) | Python module; top-level: nontraceable_subclass, _check_recompiles, get_jagged_tensor, get_view_test_cases, VIEW_TEST_CASES, compile_full_eager, BaseTorchFunction |
| [`test/dynamo/test_subgraphs.py`](../../../../OSS/pytorch/test/dynamo/test_subgraphs.py) | Python module; top-level: globalmod, indirectly_unsupported, SubGraphTests |
| [`test/dynamo/test_test_case.py`](../../../../OSS/pytorch/test/dynamo/test_test_case.py) | Python module; top-level: TestCaseTests |
| [`test/dynamo/test_torchrec.py`](../../../../OSS/pytorch/test/dynamo/test_torchrec.py) | Python module; top-level: BucketizeMod, TorchRecTests |
| [`test/dynamo/test_tp_getattro.py`](../../../../OSS/pytorch/test/dynamo/test_tp_getattro.py) | Python module; top-level: TpGetattroTests; Tests for tp_getattro_impl: unified attribute access protocol in Dynamo. |
| [`test/dynamo/test_tp_hash.py`](../../../../OSS/pytorch/test/dynamo/test_tp_hash.py) | Python module; top-level: TpHashTests; Tests for tp_hash_impl: unified hash() / __hash__ protocol in Dynamo. |
| [`test/dynamo/test_tp_richcompare.py`](../../../../OSS/pytorch/test/dynamo/test_tp_richcompare.py) | Python module; top-level: _OpaqueVal, TpRichcompareTests, TestEventComparisonDevice; Tests for tp_richcompare_impl: unified comparison protocol in Dynamo. |
| [`test/dynamo/test_tp_setattro.py`](../../../../OSS/pytorch/test/dynamo/test_tp_setattro.py) | Python module; top-level: _Plain, _CustomSetattr, _WithProperty, _ReadOnlyProperty, _Cached, _Descriptor, _WithDescriptor; Tests for tp_setattro: setattr()/delattr(), STORE_ATTR/DELETE_ATTR and the __setattr__/… |
| [`test/dynamo/test_tp_slots.py`](../../../../OSS/pytorch/test/dynamo/test_tp_slots.py) | Python module; top-level: TestTypeSlots; Tests for CPython type slot detection in Dynamo. |
| [`test/dynamo/test_trace_rules.py`](../../../../OSS/pytorch/test/dynamo/test_trace_rules.py) | Python module; top-level: ignored_c_binding_in_graph_function_names, dump_allowed_torch_name_rule_map, AllowedObjects, gen_allowed_objs_and_ids, TraceRuleTests, TestModuleSurviveSkipFiles, SingleOpCompileTests |
| [`test/dynamo/test_tree_map.py`](../../../../OSS/pytorch/test/dynamo/test_tree_map.py) | Python module; top-level: _tensor_leaf, _combine_leaves, _tuple_is_leaf, pytree_modules, optree, _require_optree, parametrize_pytree_module |
| [`test/dynamo/test_unittest.py`](../../../../OSS/pytorch/test/dynamo/test_unittest.py) | Python module; top-level: TestUnittest |
| [`test/dynamo/test_unspec.py`](../../../../OSS/pytorch/test/dynamo/test_unspec.py) | Python module; top-level: _EXPECTED_TIME_FUNCTION_NAMES, _TIME_FUNCTION_TEST_CASES, UNSPEC_CONFIG, UnspecTests, UnspecTestsDevice |
| [`test/dynamo/test_user_defined_object.py`](../../../../OSS/pytorch/test/dynamo/test_user_defined_object.py) | Python module; top-level: SlotsOnly, SlotsAndDict, FrozenSlots, SlotsAndSetattr, SlotsAndDictAndSetattr, SlotsBase, SlotsDerived |
| [`test/dynamo/test_utils.py`](../../../../OSS/pytorch/test/dynamo/test_utils.py) | Python module; top-level: _IS_WINDOWS, TestUtils, TestModel, TestDynamoTimed, TestTimedSync, TestInductorConfigParsingForLogging, TestFunctorchConfigParsingForLogging |
| [`test/dynamo/test_verify_correctness.py`](../../../../OSS/pytorch/test/dynamo/test_verify_correctness.py) | Python module; top-level: Seq, Conv_Bn_Relu, toy_example, transform, TestVerifyCorrectness |
| [`test/dynamo/test_view.py`](../../../../OSS/pytorch/test/dynamo/test_view.py) | Python module; top-level: ViewTests |
| [`test/dynamo/test_wrap_inductor_compiled_regions.py`](../../../../OSS/pytorch/test/dynamo/test_wrap_inductor_compiled_regions.py) | Python module; top-level: count_ops, TestWrapInductorCompiledRegions, TestWrapInductorCompiledRegionsCPU |
| [`test/dynamo/utils.py`](../../../../OSS/pytorch/test/dynamo/utils.py) | Python module; top-level: g_tensor_export, tensor_for_import_testing, inner_func, outer_func, module_code, add, break_it |
| [`test/error_messages/storage.py`](../../../../OSS/pytorch/test/error_messages/storage.py) | Python module; top-level: check_error, assign |
| [`test/expect/HasDecompTest.test_aten_core_operators.expect`](../../../../OSS/pytorch/test/expect/HasDecompTest.test_aten_core_operators.expect) | .expect text/data; first record: aten::__ilshift__.Scalar |
| [`test/expect/HasDecompTest.test_has_decomposition.expect`](../../../../OSS/pytorch/test/expect/HasDecompTest.test_has_decomposition.expect) | .expect text/data; first record: aten::__lshift__.Scalar |
| [`test/expect/TestAutograd.test_function-x_grad_desc.expect`](../../../../OSS/pytorch/test/expect/TestAutograd.test_function-x_grad_desc.expect) | .expect text/data; first record: CopyBackwards(None, AddBackward0(ExpandBackward0(AccumulateGrad()), MulBackward0(ExpandBackward0(AccumulateGrad()), AccumulateGrad()))) |
| [`test/expect/TestAutograd.test_function-y_grad_desc.expect`](../../../../OSS/pytorch/test/expect/TestAutograd.test_function-y_grad_desc.expect) | .expect text/data; first record: CopyBackwards(None, AddBackward0(MulBackward0(ExpandBackward0(AccumulateGrad()), None), MulBackward0(ExpandBackward0(AccumulateGrad()), AccumulateGrad()))) |
| [`test/expect/TestFXAPIBackwardCompatibility.test_class_member_back_compat-fx_backcompat_class_members.expect`](../../../../OSS/pytorch/test/expect/TestFXAPIBackwardCompatibility.test_class_member_back_compat-fx_backcompat_class_members.expect) | .expect text/data; first record: torch.fx._symbolic_trace.ProxyableClassMeta [] |
| [`test/expect/TestFXAPIBackwardCompatibility.test_function_back_compat-fx_backcompat_function_signatures.expect`](../../../../OSS/pytorch/test/expect/TestFXAPIBackwardCompatibility.test_function_back_compat-fx_backcompat_function_signatures.expect) | .expect text/data; first record: torch.fx._symbolic_trace.Tracer.__init__(self, autowrap_modules: Tuple[types.ModuleType, ...] = (&lt;module math&gt;,), autowrap_functions: Tuple[Callable[..., Any], ...] = (,),… |
| [`test/expect/TestPytorchExportModes.test_aten_fallback.expect`](../../../../OSS/pytorch/test/expect/TestPytorchExportModes.test_aten_fallback.expect) | .expect text/data; first record: ModelProto { |
| [`test/expect/TestPytorchExportModes.test_onnx_aten.expect`](../../../../OSS/pytorch/test/expect/TestPytorchExportModes.test_onnx_aten.expect) | .expect text/data; first record: ModelProto { |
| [`test/expect/TestSparseCPU.test_print_coalesced_cpu_float64.expect`](../../../../OSS/pytorch/test/expect/TestSparseCPU.test_print_coalesced_cpu_float64.expect) | .expect text/data; first record: tensor(indices=tensor([], size=(0, 2)), |
| [`test/expect/TestSparseCPU.test_print_uncoalesced_cpu_float64.expect`](../../../../OSS/pytorch/test/expect/TestSparseCPU.test_print_uncoalesced_cpu_float64.expect) | .expect text/data; first record: tensor(indices=tensor([], size=(0, 2)), |
| [`test/expect/TestSparseCUDA.test_print_coalesced_cuda_float64.expect`](../../../../OSS/pytorch/test/expect/TestSparseCUDA.test_print_coalesced_cuda_float64.expect) | .expect text/data; first record: tensor(indices=tensor([], size=(0, 2)), |
| [`test/expect/TestSparseCUDA.test_print_uncoalesced_cuda_float64.expect`](../../../../OSS/pytorch/test/expect/TestSparseCUDA.test_print_uncoalesced_cuda_float64.expect) | .expect text/data; first record: tensor(indices=tensor([], size=(0, 2)), |
| [`test/expect/TestSparseCompressedDeviceCPU.test_print_SparseBSC_cpu.expect`](../../../../OSS/pytorch/test/expect/TestSparseCompressedDeviceCPU.test_print_SparseBSC_cpu.expect) | .expect text/data; first record: tensor(ccol_indices=tensor([[[0, 1, 2, 3], |
| [`test/expect/TestSparseCompressedDeviceCPU.test_print_SparseBSR_cpu.expect`](../../../../OSS/pytorch/test/expect/TestSparseCompressedDeviceCPU.test_print_SparseBSR_cpu.expect) | .expect text/data; first record: tensor(crow_indices=tensor([[[0, 3], |
| [`test/expect/TestSparseCompressedDeviceCPU.test_print_SparseCSC_cpu.expect`](../../../../OSS/pytorch/test/expect/TestSparseCompressedDeviceCPU.test_print_SparseCSC_cpu.expect) | .expect text/data; first record: tensor(ccol_indices=tensor([[[0, 2, 3, 4], |
| [`test/expect/TestSparseCompressedDeviceCPU.test_print_SparseCSR_cpu.expect`](../../../../OSS/pytorch/test/expect/TestSparseCompressedDeviceCPU.test_print_SparseCSR_cpu.expect) | .expect text/data; first record: tensor(crow_indices=tensor([[[0, 2, 4], |
| [`test/expect/TestSparseCompressedDeviceCUDA.test_print_SparseBSC_cuda.expect`](../../../../OSS/pytorch/test/expect/TestSparseCompressedDeviceCUDA.test_print_SparseBSC_cuda.expect) | .expect text/data; first record: tensor(ccol_indices=tensor([[[0, 1, 2, 3], |
| [`test/expect/TestSparseCompressedDeviceCUDA.test_print_SparseBSR_cuda.expect`](../../../../OSS/pytorch/test/expect/TestSparseCompressedDeviceCUDA.test_print_SparseBSR_cuda.expect) | .expect text/data; first record: tensor(crow_indices=tensor([[[0, 3], |
| [`test/expect/TestSparseCompressedDeviceCUDA.test_print_SparseCSC_cuda.expect`](../../../../OSS/pytorch/test/expect/TestSparseCompressedDeviceCUDA.test_print_SparseCSC_cuda.expect) | .expect text/data; first record: tensor(ccol_indices=tensor([[[0, 2, 3, 4], |
| [`test/expect/TestSparseCompressedDeviceCUDA.test_print_SparseCSR_cuda.expect`](../../../../OSS/pytorch/test/expect/TestSparseCompressedDeviceCUDA.test_print_SparseCSR_cuda.expect) | .expect text/data; first record: tensor(crow_indices=tensor([[[0, 2, 4], |
| [`test/expect/TestSparseCompressedDeviceXPU.test_print_SparseBSC_xpu.expect`](../../../../OSS/pytorch/test/expect/TestSparseCompressedDeviceXPU.test_print_SparseBSC_xpu.expect) | .expect text/data; first record: tensor(ccol_indices=tensor([[[0, 1, 2, 3], |
| [`test/expect/TestSparseCompressedDeviceXPU.test_print_SparseBSR_xpu.expect`](../../../../OSS/pytorch/test/expect/TestSparseCompressedDeviceXPU.test_print_SparseBSR_xpu.expect) | .expect text/data; first record: tensor(crow_indices=tensor([[[0, 3], |
| [`test/expect/TestSparseCompressedDeviceXPU.test_print_SparseCSC_xpu.expect`](../../../../OSS/pytorch/test/expect/TestSparseCompressedDeviceXPU.test_print_SparseCSC_xpu.expect) | .expect text/data; first record: tensor(ccol_indices=tensor([[[0, 2, 3, 4], |
| [`test/expect/TestSparseCompressedDeviceXPU.test_print_SparseCSR_xpu.expect`](../../../../OSS/pytorch/test/expect/TestSparseCompressedDeviceXPU.test_print_SparseCSR_xpu.expect) | .expect text/data; first record: tensor(crow_indices=tensor([[[0, 2, 4], |
| [`test/expect/TestSparseMPS.test_print_coalesced_mps_float32.expect`](../../../../OSS/pytorch/test/expect/TestSparseMPS.test_print_coalesced_mps_float32.expect) | .expect text/data; first record: tensor(indices=tensor([], size=(0, 2)), |
| [`test/expect/TestSparseMPS.test_print_uncoalesced_mps_float32.expect`](../../../../OSS/pytorch/test/expect/TestSparseMPS.test_print_uncoalesced_mps_float32.expect) | .expect text/data; first record: tensor(indices=tensor([], size=(0, 2)), |
| [`test/expect/TestSparseMeta.test_print_meta_SparseBSC_float64.expect`](../../../../OSS/pytorch/test/expect/TestSparseMeta.test_print_meta_SparseBSC_float64.expect) | .expect text/data; first record: tensor(ccol_indices=tensor(..., size=(3,)), |
| [`test/expect/TestSparseMeta.test_print_meta_SparseBSR_float64.expect`](../../../../OSS/pytorch/test/expect/TestSparseMeta.test_print_meta_SparseBSR_float64.expect) | .expect text/data; first record: tensor(crow_indices=tensor(..., size=(3,)), |
| [`test/expect/TestSparseMeta.test_print_meta_SparseCOO_float64.expect`](../../../../OSS/pytorch/test/expect/TestSparseMeta.test_print_meta_SparseCOO_float64.expect) | .expect text/data; first record: tensor(indices=tensor(..., size=(2, 0)), |
| [`test/expect/TestSparseMeta.test_print_meta_SparseCSC_float64.expect`](../../../../OSS/pytorch/test/expect/TestSparseMeta.test_print_meta_SparseCSC_float64.expect) | .expect text/data; first record: tensor(ccol_indices=tensor(..., size=(7,)), |
| [`test/expect/TestSparseMeta.test_print_meta_SparseCSR_float64.expect`](../../../../OSS/pytorch/test/expect/TestSparseMeta.test_print_meta_SparseCSR_float64.expect) | .expect text/data; first record: tensor(crow_indices=tensor(..., size=(5,)), |
| [`test/expect/TestSparseXPU.test_print_coalesced_xpu_float64.expect`](../../../../OSS/pytorch/test/expect/TestSparseXPU.test_print_coalesced_xpu_float64.expect) | .expect text/data; first record: tensor(indices=tensor([], size=(0, 2)), |
| [`test/expect/TestSparseXPU.test_print_uncoalesced_xpu_float64.expect`](../../../../OSS/pytorch/test/expect/TestSparseXPU.test_print_uncoalesced_xpu_float64.expect) | .expect text/data; first record: tensor(indices=tensor([], size=(0, 2)), |
| [`test/expect/TestTensorBoard.test_audio.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_audio.expect) | .expect text/data; first record: value { |
| [`test/expect/TestTensorBoard.test_caffe2_simple_cnnmodel.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_caffe2_simple_cnnmodel.expect) | .expect text/data; first record: node { |
| [`test/expect/TestTensorBoard.test_caffe2_simple_model.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_caffe2_simple_model.expect) | .expect text/data; first record: node { |
| [`test/expect/TestTensorBoard.test_histogram_auto.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_histogram_auto.expect) | .expect text/data; first record: value { |
| [`test/expect/TestTensorBoard.test_histogram_doane.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_histogram_doane.expect) | .expect text/data; first record: value { |
| [`test/expect/TestTensorBoard.test_histogram_fd.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_histogram_fd.expect) | .expect text/data; first record: value { |
| [`test/expect/TestTensorBoard.test_hparams_bool.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_hparams_bool.expect) | .expect text/data; first record: (value { |
| [`test/expect/TestTensorBoard.test_hparams_number.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_hparams_number.expect) | .expect text/data; first record: (value { |
| [`test/expect/TestTensorBoard.test_hparams_string.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_hparams_string.expect) | .expect text/data; first record: (value { |
| [`test/expect/TestTensorBoard.test_image_with_3_channel_batched.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_image_with_3_channel_batched.expect) | .expect text/data; first record: value { |
| [`test/expect/TestTensorBoard.test_image_with_boxes.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_image_with_boxes.expect) | .expect text/data; first record: value { |
| [`test/expect/TestTensorBoard.test_image_with_one_channel.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_image_with_one_channel.expect) | .expect text/data; first record: value { |
| [`test/expect/TestTensorBoard.test_image_with_one_channel_batched.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_image_with_one_channel_batched.expect) | .expect text/data; first record: value { |
| [`test/expect/TestTensorBoard.test_image_without_channel.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_image_without_channel.expect) | .expect text/data; first record: value { |
| [`test/expect/TestTensorBoard.test_mesh.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_mesh.expect) | .expect text/data; first record: value { |
| [`test/expect/TestTensorBoard.test_nested_nn_squential.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_nested_nn_squential.expect) | .expect text/data; first record: node { |
| [`test/expect/TestTensorBoard.test_pr_curve.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_pr_curve.expect) | .expect text/data; first record: value { |
| [`test/expect/TestTensorBoard.test_pr_curve_raw.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_pr_curve_raw.expect) | .expect text/data; first record: value { |
| [`test/expect/TestTensorBoard.test_pytorch_graph.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_pytorch_graph.expect) | .expect text/data; first record: node { |
| [`test/expect/TestTensorBoard.test_scalar_new_style.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_scalar_new_style.expect) | .expect text/data; first record: value { |
| [`test/expect/TestTensorBoard.test_text.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_text.expect) | .expect text/data; first record: value { |
| [`test/expect/TestTensorBoard.test_video.expect`](../../../../OSS/pytorch/test/expect/TestTensorBoard.test_video.expect) | .expect text/data; first record: value { |
| [`test/expect/TestTorch.test_is_nonzero-empty.expect`](../../../../OSS/pytorch/test/expect/TestTorch.test_is_nonzero-empty.expect) | .expect text/data; first record: Boolean value of Tensor with no values is ambiguous |
| [`test/expect/TestTorch.test_is_nonzero-multiple.expect`](../../../../OSS/pytorch/test/expect/TestTorch.test_is_nonzero-multiple.expect) | .expect text/data; first record: Boolean value of Tensor with more than one value is ambiguous |
| [`test/expect/TestTorch.test_print-non_contiguous.expect`](../../../../OSS/pytorch/test/expect/TestTorch.test_print-non_contiguous.expect) | .expect text/data; first record: tensor([[[1., 1., 1., ..., 1., 1., 1.], |
| [`test/expect/__init__.py`](../../../../OSS/pytorch/test/expect/__init__.py) | Python module |
| [`test/export/__init__.py`](../../../../OSS/pytorch/test/export/__init__.py) | Python module |
| [`test/export/random_dag.py`](../../../../OSS/pytorch/test/export/random_dag.py) | Python module; top-level: random_dag, Block, TestGenerator, NNModuleGenerator, Unflatten, ConstantUnflatten, BufferUnflatten |
| [`test/export/test_converter.py`](../../../../OSS/pytorch/test/export/test_converter.py) | Python module; top-level: requires_prepacked_linear, _ConverterTestMixin, TestConverter, TestConverterDevice |
| [`test/export/test_cpp_serdes.py`](../../../../OSS/pytorch/test/export/test_cpp_serdes.py) | Python module; top-level: test_classes, mocked_cpp_serdes_export, make_dynamic_cls, tests |
| [`test/export/test_db.py`](../../../../OSS/pytorch/test/export/test_db.py) | Python module; top-level: ExampleTests |
| [`test/export/test_draft_export.py`](../../../../OSS/pytorch/test/export/test_draft_export.py) | Python module; top-level: TestDraftExport, TestDraftExportDevice |
| [`test/export/test_dynamic_shapes.py`](../../../../OSS/pytorch/test/export/test_dynamic_shapes.py) | Python module; top-level: TestDimHint |
| [`test/export/test_dynamic_spec_export.py`](../../../../OSS/pytorch/test/export/test_dynamic_spec_export.py) | Python module; top-level: _reset_uid_counter, _user_input_placeholders, _first_tensor_placeholder_shape, _placeholder_dim0_sym_names, _has_assert_scalar, _ModX, _ModXPlus |
| [`test/export/test_experimental.py`](../../../../OSS/pytorch/test/export/test_experimental.py) | Python module; top-level: GLOBAL_LIST, _register_blockmask_pytree, GlobalContext, TestExperiment, TestExperimentDevice |
| [`test/export/test_export.py`](../../../../OSS/pytorch/test/export/test_export.py) | Python module; top-level: device_type, returns_tensor_symint_impl, foo_impl, foo_abstract, foo_mutated, foo_functional, foo_unbacked |
| [`test/export/test_export_logging.py`](../../../../OSS/pytorch/test/export/test_export_logging.py) | Python module; top-level: TestExportLogging |
| [`test/export/test_export_opinfo.py`](../../../../OSS/pytorch/test/export/test_export_opinfo.py) | Python module; top-level: export_failures, fake_export_failures, fake_export_no_gpu_failures, fake_export_failures_cuda, fake_export_failures_xpu, fake_decomposition_failures, _test_export_helper |
| [`test/export/test_export_strict.py`](../../../../OSS/pytorch/test/export/test_export_strict.py) | Python module; top-level: test_classes, mocked_strict_export, make_dynamic_cls, tests |
| [`test/export/test_export_training_ir_to_run_decomp.py`](../../../../OSS/pytorch/test/export/test_export_training_ir_to_run_decomp.py) | Python module; top-level: test_classes, mocked_training_ir_to_run_decomp_export_strict, mocked_training_ir_to_run_decomp_export_non_strict, make_dynamic_cls, tests |
| [`test/export/test_functionalized_assertions.py`](../../../../OSS/pytorch/test/export/test_functionalized_assertions.py) | Python module; top-level: TestFuntionalAssertions |
| [`test/export/test_hop.py`](../../../../OSS/pytorch/test/export/test_hop.py) | Python module; top-level: hop_tests, hop_export_failures, TestHOPDevice |
| [`test/export/test_lift_unlift.py`](../../../../OSS/pytorch/test/export/test_lift_unlift.py) | Python module; top-level: GraphBuilder, TestLift, ConstantAttrMapTest |
| [`test/export/test_nativert.py`](../../../../OSS/pytorch/test/export/test_nativert.py) | Python module; top-level: test_classes, _use_real_inputs, _is_supported_types, run_with_nativert, mocked_nativert_export_strict, mocked_nativert_export_nonstrict, make_dynamic_cls |
| [`test/export/test_opinfo_schema.py`](../../../../OSS/pytorch/test/export/test_opinfo_schema.py) | Python module; top-level: SchemaArgument, SchemaArgType, SchemaInfo, test_classes, PreDispatchSchemaCheckMode, TestOpInfo |
| [`test/export/test_package.py`](../../../../OSS/pytorch/test/export/test_package.py) | Python module; top-level: TestPackage, TestAOTIPackageStreamAffinity, TestAOTIPackageDeviceValidation |
| [`test/export/test_pass_infra.py`](../../../../OSS/pytorch/test/export/test_pass_infra.py) | Python module; top-level: TestPassInfra |
| [`test/export/test_passes.py`](../../../../OSS/pytorch/test/export/test_passes.py) | Python module; top-level: count_call_function, _AddOperatorSupport, _AtenAddOperatorSupport, _to_partition_names, _get_output_names, ModelsWithScriptObjectAttr, _set_grad_enabled_tests; PYTEST_DONT_REWRITE (pre… |
| [`test/export/test_retraceability.py`](../../../../OSS/pytorch/test/export/test_retraceability.py) | Python module; top-level: test_classes, _dynamic_shapes_for_retrace, _export_args_kwargs, mocked_retraceability_export_strict, mocked_retraceability_export_non_strict, make_dynamic_cls, tests |
| [`test/export/test_schema.py`](../../../../OSS/pytorch/test/export/test_schema.py) | Python module; top-level: TestSchema |
| [`test/export/test_serdes.py`](../../../../OSS/pytorch/test/export/test_serdes.py) | Python module; top-level: test_classes, mocked_serder_export_strict, mocked_serder_export_non_strict, make_dynamic_cls, tests |
| [`test/export/test_serialize.py`](../../../../OSS/pytorch/test/export/test_serialize.py) | Python module; top-level: _OpaqueConfig, _OpaqueEngine, get_filtered_export_db_tests, TestSerialize, _DeserializeGraphMixin, TestDeserialize, TestDeserializeSymExpr; PYTEST_DONT_REWRITE (prevents pytest from re… |
| [`test/export/test_sparse.py`](../../../../OSS/pytorch/test/export/test_sparse.py) | Python module; top-level: DTYPES, ITYPES, all_sparse_layouts, IdNet, SumNet, EltwiseNet, ToDenseNet |
| [`test/export/test_strict_export_v2.py`](../../../../OSS/pytorch/test/export/test_strict_export_v2.py) | Python module; top-level: test_classes, mocked_strict_export_v2, make_dynamic_cls, tests |
| [`test/export/test_swap.py`](../../../../OSS/pytorch/test/export/test_swap.py) | Python module; top-level: TestSwap |
| [`test/export/test_tools.py`](../../../../OSS/pytorch/test/export/test_tools.py) | Python module; top-level: op_missing_meta, TestExportTools |
| [`test/export/test_torchbind.py`](../../../../OSS/pytorch/test/export/test_torchbind.py) | Python module; top-level: _assertEqualSkipScriptObject, _check_script_obj_equal, _assertEqualScriptObject, TestExportTorchbind, TestCompileTorchbind, TestCompileTorchbindDevice, TestRegisterFakeClass |
| [`test/export/test_tree_utils.py`](../../../../OSS/pytorch/test/export/test_tree_utils.py) | Python module; top-level: TestTreeUtils |
| [`test/export/test_unflatten.py`](../../../../OSS/pytorch/test/export/test_unflatten.py) | Python module; top-level: TestUnflatten |
| [`test/export/test_unflatten_training_ir.py`](../../../../OSS/pytorch/test/export/test_unflatten_training_ir.py) | Python module; top-level: test_classes, mocked_training_ir_export, make_dynamic_cls, tests |
| [`test/export/test_upgrader.py`](../../../../OSS/pytorch/test/export/test_upgrader.py) | Python module; top-level: TestUpgrader |
| [`test/export/test_verifier.py`](../../../../OSS/pytorch/test/export/test_verifier.py) | Python module; top-level: TestVerifier |
| [`test/export/testing.py`](../../../../OSS/pytorch/test/export/testing.py) | Python module; top-level: aten, _COMPOSITE_OPS_THAT_CAN_BE_PRESERVED_TESTING_ONLY, make_test_cls_with_mocked_export, _make_fn_with_mocked_export, expectedFailureTrainingIRToRunDecomp, expectedFailureTrainingIRT… |
| [`test/forward_backward_compatibility/check_forward_backward_compatibility.py`](../../../../OSS/pytorch/test/forward_backward_compatibility/check_forward_backward_compatibility.py) | Python module; top-level: FORMAT, log, handler, formatter, ALLOW_LIST, ALLOW_LIST_COMPILED, allow_listed |
| [`test/forward_backward_compatibility/dump_all_function_schemas.py`](../../../../OSS/pytorch/test/forward_backward_compatibility/dump_all_function_schemas.py) | Python module; top-level: dump |

</details>
