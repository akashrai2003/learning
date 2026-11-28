# Component 039: test / functorch, fx, higher_order_ops, hw_classification_testdata, more

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 270 · **Common types:** `.py` 242, `.cpp` 6, `.pt` 4, `.txt` 2, `.xml` 2, `.md` 2, `[no extension]` 1, `.test_neg_view_jiterator_2inputs_2outputs_cuda_float64` 1

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `test/functorch`, `test/functorch/dim`, `test/fx`, `test/higher_order_ops`, `test/hw_classification_testdata`, `test/inductor_skips`, `test/jit`, `test/jit_hooks`, `test/junit_xml_testdata`, `test/junit_xml_testdata/expected`, `test/lazy`, `test/metal`, `test/mobile`, `test/mobile/nnc`, `test/nn`, `test/nn/attention`; further path groups are listed below. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Python behavior-test flow:** Follow the test runner and shared TestCase/parameterization helpers into setup, operation under test, oracle/assertion and cleanup. Device/dtype/layout decorators expand a single test into a behavior matrix; fixtures and skip/expected-failure files alter collection semantics, so inspect their loader before interpreting a green run. Use the source component and closest neighboring backend/compiler tests to explain the tested contract.

**Scope-specific walk:** Functorch, FX and higher-order-op tests specify graph transform semantics. Follow the test through make_fx/transform APIs into FX graph construction, decomposition or higher-order op handling; compare eager/autograd results and corresponding frontend code in components 080–082.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [037](../components/037-test-direct-files-ao-autograd-backends-more.md), [038](../components/038-test-dynamo-error-messages-expect-export-more.md), [040](../components/040-test-quantization-scripts-spincli-strobelight-more.md), [087](../components/087-torch-testing-utils.md) and the matching phase in [repo traversal Phase 10](../README.md#phase-10). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`test/fx/named_tup.py` — class MyNamedTup](<../../../../OSS/pytorch/test/fx/named_tup.py#L6>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/fx/named_tup.py#L6)
- [`test/nn/test_init.py` — class TestNNInit](<../../../../OSS/pytorch/test/nn/test_init.py#L52>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/nn/test_init.py#L52)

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
| [`test/functorch/attn_ft.py`](../../../../OSS/pytorch/test/functorch/attn_ft.py) | Python module; top-level: Linear, BertSelfAttention |
| [`test/functorch/attn_positional.py`](../../../../OSS/pytorch/test/functorch/attn_positional.py) | Python module; top-level: BertSelfAttention |
| [`test/functorch/common_utils.py`](../../../../OSS/pytorch/test/functorch/common_utils.py) | Python module; top-level: IS_FBCODE, loop, loop2, is_valid_inplace_sample_input, memoize, get_bdim_choices, get_bdim_choices_batch_norm |
| [`test/functorch/dim/test_getsetitem.py`](../../../../OSS/pytorch/test/functorch/dim/test_getsetitem.py) | Python module; top-level: TestGetSetItem |
| [`test/functorch/dim/test_split.py`](../../../../OSS/pytorch/test/functorch/dim/test_split.py) | Python module; top-level: TestSplit, TestSplitDevice |
| [`test/functorch/discover_coverage.py`](../../../../OSS/pytorch/test/functorch/discover_coverage.py) | Python module; top-level: all_overridable, public_docs, get_public_overridable_apis, denylist, get_method_only_ops_we_care_about, get_public_overridable_ops, get_public_overridable_outplace_ops |
| [`test/functorch/functorch_additional_op_db.py`](../../../../OSS/pytorch/test/functorch/functorch_additional_op_db.py) | Python module; top-level: additional_op_db, sample_inputs_conv2d, sample_inputs_embedding, sample_inputs_mse_loss, sample_inputs_getitem, sample_inputs_aten_index_put, sample_inputs_index_put |
| [`test/functorch/test_ac.py`](../../../../OSS/pytorch/test/functorch/test_ac.py) | Python module; top-level: compile_with_ac, get_act_mem, get_bw_flops, create_pair, get_mem_and_flops, MemoryBudgetTestDevice |
| [`test/functorch/test_ac_knapsack.py`](../../../../OSS/pytorch/test/functorch/test_ac_knapsack.py) | Python module; top-level: TestGraphInfoProvider, TestKnapsackEvaluator, TestActivationCheckpointingKnapsack, TestMinimumCut |
| [`test/functorch/test_ac_logging.py`](../../../../OSS/pytorch/test/functorch/test_ac_logging.py) | Python module; top-level: TestAcLogging |
| [`test/functorch/test_aot_joint_with_descriptors.py`](../../../../OSS/pytorch/test/functorch/test_aot_joint_with_descriptors.py) | Python module; top-level: graph_capture, TestAOTJointWithDescriptors, TestAOTJointWithDescriptorsDevice |
| [`test/functorch/test_aotdispatch.py`](../../../../OSS/pytorch/test/functorch/test_aotdispatch.py) | Python module; top-level: USE_TORCHVISION, USE_NETWORKX, amax_to_scale, _pack_fp8_with_scale_wrap, _unpack_fp8_with_scale_wrap, _pack_fp8_wrap, _unpack_fp8_wrap |
| [`test/functorch/test_codegen_backward_epilogue.py`](../../../../OSS/pytorch/test/functorch/test_codegen_backward_epilogue.py) | Python module; top-level: TestCodegenBackwardEpilogue; Tests for codegen'd backward epilogue subclass wrapping. |
| [`test/functorch/test_codegen_backward_prologue.py`](../../../../OSS/pytorch/test/functorch/test_codegen_backward_prologue.py) | Python module; top-level: TestCodegenBackwardPrologue; Tests for codegen'ing backward non-tangent subclass unwrapping. |
| [`test/functorch/test_codegen_debug_assert.py`](../../../../OSS/pytorch/test/functorch/test_codegen_debug_assert.py) | Python module; top-level: TestCodegenDebugAssert; Tests for codegen'ing DebugAssertWrapper. |
| [`test/functorch/test_codegen_dedup.py`](../../../../OSS/pytorch/test/functorch/test_codegen_dedup.py) | Python module; top-level: _nop_compiler, TestCodegenDedup; Tests for codegen'ing AOTDedupeWrapper. |
| [`test/functorch/test_codegen_mutation_epilogue.py`](../../../../OSS/pytorch/test/functorch/test_codegen_mutation_epilogue.py) | Python module; top-level: TestCodegenMutationEpilogue; Tests for codegen'ing the mutation epilogue in _create_runtime_wrapper. |
| [`test/functorch/test_codegen_output_alias.py`](../../../../OSS/pytorch/test/functorch/test_codegen_output_alias.py) | Python module; top-level: TestCodegenOutputAlias; Tests for codegen'ing the output alias regeneration in _create_runtime_wrapper. |
| [`test/functorch/test_codegen_runtime_wrapper.py`](../../../../OSS/pytorch/test/functorch/test_codegen_runtime_wrapper.py) | Python module; top-level: TestCodegenRuntimeWrapper; Tests for codegen'ing the RuntimeWrapper orchestration in aot_autograd. |
| [`test/functorch/test_compile_to_python.py`](../../../../OSS/pytorch/test/functorch/test_compile_to_python.py) | Python module; top-level: _capture, _flat_inputs, _SENTINEL_INNER_CALL, _make_holder, _NewObjEx, _Pointwise, _ViewAlias |
| [`test/functorch/test_control_flow.py`](../../../../OSS/pytorch/test/functorch/test_control_flow.py) | Python module; top-level: check_cudagraphs_not_skipped, _check_compile_cudagraph_backend, _check_compile_many_backends_with_cudagraph, _check_compile_any_backend_with_cudagraph, to_fun, from_fun, to_fun_old |
| [`test/functorch/test_control_flow_cuda_initialization.py`](../../../../OSS/pytorch/test/functorch/test_control_flow_cuda_initialization.py) | Python module; top-level: TestControlFlowInCUDAGraphInitialization |
| [`test/functorch/test_dims.py`](../../../../OSS/pytorch/test/functorch/test_dims.py) | Python module; top-level: measure_perf, measure, triu, TestBase, TestMin, TestMinDevice, TestMinFunctorchOnly |
| [`test/functorch/test_eager_transforms.py`](../../../../OSS/pytorch/test/functorch/test_eager_transforms.py) | Python module; top-level: USE_TORCHVISION, _assert_functorch_wrapper_repr, _assert_leaf_tensor_repr, VmapTearDownMixin, TestSliceArgnums, _get_weights_and_functional_call, _get_weights_and_functional_call_with_… |
| [`test/functorch/test_leaf_function.py`](../../../../OSS/pytorch/test/functorch/test_leaf_function.py) | Python module; top-level: extract_graph, TestLeafFunctionMakeFx, TestLeafFunctionAotFunction, TestLeafFunctionEagerForward, TestLeafFunctionEscapedGradients, TestLeafFunctionMakeFxAndCompile, TestLeafFunctionDy… |
| [`test/functorch/test_logging.py`](../../../../OSS/pytorch/test/functorch/test_logging.py) | Python module; top-level: TestAOTLogging |
| [`test/functorch/test_memory_efficient_fusion.py`](../../../../OSS/pytorch/test/functorch/test_memory_efficient_fusion.py) | Python module; top-level: _num_args, gelu_bias, swish, mish, hard_sigmoid, hard_swish, hard_mish |
| [`test/functorch/test_minifier.py`](../../../../OSS/pytorch/test/functorch/test_minifier.py) | Python module; top-level: TestMinifier |
| [`test/functorch/test_ops.py`](../../../../OSS/pytorch/test/functorch/test_ops.py) | Python module; top-level: aten, _autograd_grad, diff_arg, normalize_op_input_output2, normalize_op_input_output3, normalize_op_input_output, ref_vjp |
| [`test/functorch/test_parsing.py`](../../../../OSS/pytorch/test/functorch/test_parsing.py) | Python module; top-level: mock_anonymous_axis_eq, TestAnonymousAxis, TestParsedExpression, TestParsingUtils, MaliciousRepr, TestValidateRearrangeExpressions; Adapted from https://github.com/arogozhnikov/einops/… |
| [`test/functorch/test_rearrange.py`](../../../../OSS/pytorch/test/functorch/test_rearrange.py) | Python module; top-level: identity_patterns, equivalent_rearrange_patterns, TestRearrange, TestRearrangeTorchFuncExport; Adapted from https://github.com/arogozhnikov/einops/blob/230ac1526c1f42c9e1f7373912c7f804… |
| [`test/functorch/test_source_emit.py`](../../../../OSS/pytorch/test/functorch/test_source_emit.py) | Python module; top-level: _emit, _roundtrip, _Color, _IColor, _Flag, _MyList, _Point |
| [`test/functorch/test_subclass_codegen.py`](../../../../OSS/pytorch/test/functorch/test_subclass_codegen.py) | Python module; top-level: _TestSubclassMeta, TestSubclassCodegen |
| [`test/functorch/test_vmap.py`](../../../../OSS/pytorch/test/functorch/test_vmap.py) | Python module; top-level: get_platform_specific_sdpa, PLATFORM_SPECIFIC_SDPA, FALLBACK_REGEX, EnableVmapFallbackWarnings, TestVmapAPI, TestVmapAPIDevice, slice_inputs |
| [`test/functorch/test_vmap_registrations.py`](../../../../OSS/pytorch/test/functorch/test_vmap_registrations.py) | Python module; top-level: xfail_functorch_batched, xfail_functorch_batched_decomposition, xfail_not_implemented, dispatch_registrations, CompositeImplicitAutogradRegistrations, FuncTorchBatchedRegistrations, Fu… |
| [`test/functorch/xfail_suggester.py`](../../../../OSS/pytorch/test/functorch/xfail_suggester.py) | Python module; top-level: failed, p, get_failed_test, base_names, failed_tests, failed_tests, failed_tests |
| [`test/fx/lazy_wrap_helper.py`](../../../../OSS/pytorch/test/fx/lazy_wrap_helper.py) | Python module; top-level: Scale, scaled, double |
| [`test/fx/named_tup.py`](../../../../OSS/pytorch/test/fx/named_tup.py) | Python module; top-level: MyNamedTup |
| [`test/fx/quantization.py`](../../../../OSS/pytorch/test/fx/quantization.py) | Python module; top-level: _minmax_scale_zeropoint, MinMaxObserver, NoObserver, _DEFAULT_QUANTIZATION_PATTERNS, register_pattern, Add, Relu; **This file is EXPERIMENTAL and is mostly used for testing purposes! |
| [`test/fx/test_common_passes.py`](../../../../OSS/pytorch/test/fx/test_common_passes.py) | Python module; top-level: FactoryFunctionCall, TorchTensorCall, TakeList, ReturnList, Mutation, MutationInput, MutationFactory |
| [`test/fx/test_cse_pass.py`](../../../../OSS/pytorch/test/fx/test_cse_pass.py) | Python module; top-level: banned_ops, P_default, check, TestCSEPass |
| [`test/fx/test_dce_pass.py`](../../../../OSS/pytorch/test/fx/test_dce_pass.py) | Python module; top-level: TestDCE |
| [`test/fx/test_dynamism.py`](../../../../OSS/pytorch/test/fx/test_dynamism.py) | Python module; top-level: TestDynamism |
| [`test/fx/test_future.py`](../../../../OSS/pytorch/test/fx/test_future.py) | Python module; top-level: A, M1, M2, M3, M4, x, ref |
| [`test/fx/test_fx_const_fold.py`](../../../../OSS/pytorch/test/fx/test_fx_const_fold.py) | Python module; top-level: TestConstFold |
| [`test/fx/test_fx_node_hook.py`](../../../../OSS/pytorch/test/fx/test_fx_node_hook.py) | Python module; top-level: TestFXNodeHook |
| [`test/fx/test_fx_param_shape_control_flow.py`](../../../../OSS/pytorch/test/fx/test_fx_param_shape_control_flow.py) | Python module; top-level: MyModuleBase, MyModuleParamShape, MyModuleParamSize, MyModuleParamDim, MyModuleParamNDim, MyModuleParamNumEl, MyModuleParamNElement |
| [`test/fx/test_fx_split.py`](../../../../OSS/pytorch/test/fx/test_fx_split.py) | Python module; top-level: DummyDataClass, wrapped_add, TestFXSplit, TestSplitByTags, TestSplitOutputType |
| [`test/fx/test_fx_split_node_finder.py`](../../../../OSS/pytorch/test/fx/test_fx_split_node_finder.py) | Python module; top-level: sup_f, TestFxSplitNodeFinder |
| [`test/fx/test_fx_traceback.py`](../../../../OSS/pytorch/test/fx/test_fx_traceback.py) | Python module; top-level: CREATE_STR, TestFXNodeSource |
| [`test/fx/test_fx_xform_observer.py`](../../../../OSS/pytorch/test/fx/test_fx_xform_observer.py) | Python module; top-level: TestGraphTransformObserver |
| [`test/fx/test_gradual_type.py`](../../../../OSS/pytorch/test/fx/test_gradual_type.py) | Python module; top-level: skipIfNoTorchVision, conv3x3, AnnotationsTest, TypeCheckerTest |
| [`test/fx/test_graph_pickler.py`](../../../../OSS/pytorch/test/fx/test_graph_pickler.py) | Python module; top-level: dill, HAS_DILL, pytorch_test_dir, test_failures, make_test_cls, GraphPicklerCommonTemplate, TestGraphPickler |
| [`test/fx/test_lazy_graph_module.py`](../../../../OSS/pytorch/test/fx/test_lazy_graph_module.py) | Python module; top-level: TestLazyGraphModule |
| [`test/fx/test_matcher_utils.py`](../../../../OSS/pytorch/test/fx/test_matcher_utils.py) | Python module; top-level: pytorch_test_dir, WrapperModule, TestMatcher |
| [`test/fx/test_net_min_base.py`](../../../../OSS/pytorch/test/fx/test_net_min_base.py) | Python module; top-level: TestNetMinBaseBlock |
| [`test/fx/test_opaque_infrastructure.py`](../../../../OSS/pytorch/test/fx/test_opaque_infrastructure.py) | Python module; top-level: OpaqueCounter, WrapperWithOpaque, TestOpaqueInfrastructure |
| [`test/fx/test_partitioner_order.py`](../../../../OSS/pytorch/test/fx/test_partitioner_order.py) | Python module; top-level: DummyDevOperatorSupport, DummyPartitioner, AddModule, TestPartitionerOrder |
| [`test/fx/test_pass_infra.py`](../../../../OSS/pytorch/test/fx/test_pass_infra.py) | Python module; top-level: ReplaceAddWithMulPass, replace_mul_with_div_pass, ReplaceDivWithSubPass, replace_sub_with_add_pass, AddModule, TestPassManager |
| [`test/fx/test_source_matcher_utils.py`](../../../../OSS/pytorch/test/fx/test_source_matcher_utils.py) | Python module; top-level: pytorch_test_dir, _get_node_names, TestSourceMatcher |
| [`test/fx/test_subgraph_rewriter.py`](../../../../OSS/pytorch/test/fx/test_subgraph_rewriter.py) | Python module; top-level: pytorch_test_dir, wrapped_gemm_bias_mul, wrapped_gemm_bias_mul_with_c, wrapped_cat, TestSubgraphRewriter |
| [`test/fx/test_z3_gradual_types.py`](../../../../OSS/pytorch/test/fx/test_z3_gradual_types.py) | Python module; top-level: skipIfNoTorchVision, TorchDynamoUseCases, HFOperations, ComposeOperationsGradualTypes, GradualTypes, TestSingleOperation, ConstraintGeneration |
| [`test/higher_order_ops/test_debug_log.py`](../../../../OSS/pytorch/test/higher_order_ops/test_debug_log.py) | Python module; top-level: TestDebugGradLog; Tests for torch.utils.debug_log.debug_grad_log. |
| [`test/higher_order_ops/test_inline_asm_elementwise.py`](../../../../OSS/pytorch/test/higher_order_ops/test_inline_asm_elementwise.py) | Python module; top-level: TRUE16_ARCH, AsmTestCase, _get_asm_config, TEST_CASES, TEST_CASE_NAMES, TestInlineAsmElementwise, TestInlineAsmElementwiseErrors; Tests for inline_asm_elementwise higher-order operator… |
| [`test/higher_order_ops/test_invoke_quant.py`](../../../../OSS/pytorch/test/higher_order_ops/test_invoke_quant.py) | Python module; top-level: invoke_quant_tracer, TestInvokeQuant, TestInvokeQuantEager, TestInvokeQuantAotEager, TestInvokeQuantInductor |
| [`test/higher_order_ops/test_invoke_subgraph.py`](../../../../OSS/pytorch/test/higher_order_ops/test_invoke_subgraph.py) | Python module; top-level: nested_compile_region, _aot_eager_with_runtime_epilogue, TestInvokeSubgraph, TestInvokeSubgraphCompile, _reuse_test_global, TestInvokeSubgraphCompileDevice, TestInvokeSubgraphCompileCU… |
| [`test/higher_order_ops/test_local_map.py`](../../../../OSS/pytorch/test/higher_order_ops/test_local_map.py) | Python module; top-level: nested_compile_region, enable_local_map_wrapping, ap_style_initial_capture, get_skip_reasons, MyTransform, context_parallel_attention, save_scalar_muls |
| [`test/higher_order_ops/test_print.py`](../../../../OSS/pytorch/test/higher_order_ops/test_print.py) | Python module; top-level: TestHopPrint, TestHopPrintDTensor |
| [`test/higher_order_ops/test_with_effects.py`](../../../../OSS/pytorch/test/higher_order_ops/test_with_effects.py) | Python module; top-level: extract_graph, get_fw_bw_graph, make_inputs_non_leaves, TestWithEffects, TestWithEffectsDevice |
| [`test/hw_classification_testdata/hw_classification_suite.py`](../../../../OSS/pytorch/test/hw_classification_testdata/hw_classification_suite.py) | Python module; top-level: GenericTest, CpuTest, CudaTest, UnclassifiedTest; One test class per kind of label, for TestHardwareClassifications in test_testing.py, which runs this file with PYTORCH_TEST_EXCLUDE_H… |
| [`test/inductor_skips/.gitkeep`](../../../../OSS/pytorch/test/inductor_skips/.gitkeep) | Empty or comment-only extensionless file; retained for build, tooling, or test structure. |
| [`test/inductor_skips/TestMathBitsCUDA.test_neg_view_jiterator_2inputs_2outputs_cuda_float64`](../../../../OSS/pytorch/test/inductor_skips/TestMathBitsCUDA.test_neg_view_jiterator_2inputs_2outputs_cuda_float64) | Empty or comment-only .test_neg_view_jiterator_2inputs_2outputs_cuda_float64 file; retained for build, tooling, or test structure. |
| [`test/inductor_skips/TestMathBitsCUDA.test_neg_view_jiterator_4inputs_with_extra_args_cuda_float64`](../../../../OSS/pytorch/test/inductor_skips/TestMathBitsCUDA.test_neg_view_jiterator_4inputs_with_extra_args_cuda_float64) | Empty or comment-only .test_neg_view_jiterator_4inputs_with_extra_args_cuda_float64 file; retained for build, tooling, or test structure. |
| [`test/inductor_skips/TestMathBitsCUDA.test_neg_view_jiterator_binary_cuda_float64`](../../../../OSS/pytorch/test/inductor_skips/TestMathBitsCUDA.test_neg_view_jiterator_binary_cuda_float64) | Empty or comment-only .test_neg_view_jiterator_binary_cuda_float64 file; retained for build, tooling, or test structure. |
| [`test/inductor_skips/TestMathBitsCUDA.test_neg_view_jiterator_binary_return_by_ref_cuda_float64`](../../../../OSS/pytorch/test/inductor_skips/TestMathBitsCUDA.test_neg_view_jiterator_binary_return_by_ref_cuda_float64) | Empty or comment-only .test_neg_view_jiterator_binary_return_by_ref_cuda_float64 file; retained for build, tooling, or test structure. |
| [`test/inductor_skips/TestMathBitsCUDA.test_neg_view_jiterator_unary_cuda_float64`](../../../../OSS/pytorch/test/inductor_skips/TestMathBitsCUDA.test_neg_view_jiterator_unary_cuda_float64) | Empty or comment-only .test_neg_view_jiterator_unary_cuda_float64 file; retained for build, tooling, or test structure. |
| [`test/jit/test_hooks_modules.py`](../../../../OSS/pytorch/test/jit/test_hooks_modules.py) | Python module; top-level: SubmoduleNoForwardInputs, ModuleNoForwardInputs, SubmoduleForwardSingleInput, ModuleForwardSingleInput, ModuleDirectforwardSubmodCall, SuboduleForwardMultipleInputs, ModuleForwardMulti… |
| [`test/jit_hooks/CMakeLists.txt`](../../../../OSS/pytorch/test/jit_hooks/CMakeLists.txt) | Documentation: Basic CMake setup; CI reuses these build artifacts across runners that may have different; absolute workspace paths; emit $ORIGIN-relative RUNPATH so the binary finds; its sibling .so wherever th… |
| [`test/jit_hooks/model.py`](../../../../OSS/pytorch/test/jit_hooks/model.py) | Python module; top-level: pytorch_test_dir, main |
| [`test/jit_hooks/test_jit_hooks.cpp`](../../../../OSS/pytorch/test/jit_hooks/test_jit_hooks.cpp) | C/C++ source/header; notable declarations: HooksTestCase |
| [`test/junit_xml_testdata/expected/pytest.xml`](../../../../OSS/pytorch/test/junit_xml_testdata/expected/pytest.xml) | .xml text/data; first record: &lt;!-- generated by test/test_testing.py --&gt; |
| [`test/junit_xml_testdata/expected/pytest_sanitized.xml`](../../../../OSS/pytorch/test/junit_xml_testdata/expected/pytest_sanitized.xml) | .xml text/data; first record: &lt;!-- generated by test/test_testing.py --&gt; |
| [`test/junit_xml_testdata/pytest_suite.py`](../../../../OSS/pytorch/test/junit_xml_testdata/pytest_suite.py) | Python module; top-level: _ATTEMPTS, broken_setup, broken_teardown, TestJunitOutcomes; Every junit outcome the pytest path emits, including the &lt;rerun&gt; elements that test/conftest.py's LogXMLReruns adds. |
| [`test/lazy/__init__.py`](../../../../OSS/pytorch/test/lazy/__init__.py) | Python module |
| [`test/lazy/test_bindings.py`](../../../../OSS/pytorch/test/lazy/test_bindings.py) | Python module; top-level: test_metrics |
| [`test/lazy/test_debug_util.py`](../../../../OSS/pytorch/test/lazy/test_debug_util.py) | Python module; top-level: DebugUtilTest |
| [`test/lazy/test_extract_compiled_graph.py`](../../../../OSS/pytorch/test/lazy/test_extract_compiled_graph.py) | Python module; top-level: ModuleConstScale, ModuleSub, ModuleAddcmul, ModuleReturnMulti, ModuleReturnDupTensor, ModuleInplaceUpdate, force_fallback_ctx_mgr |
| [`test/lazy/test_functionalization.py`](../../../../OSS/pytorch/test/lazy/test_functionalization.py) | Python module; top-level: NODE_TYPE_PATTERN, LazyFuncionalizationTest |
| [`test/lazy/test_generator.py`](../../../../OSS/pytorch/test/lazy/test_generator.py) | Python module; top-level: LazyGeneratorTest |
| [`test/lazy/test_meta_kernel.py`](../../../../OSS/pytorch/test/lazy/test_meta_kernel.py) | Python module; top-level: TestMetaKernel |
| [`test/lazy/test_reuse_ir.py`](../../../../OSS/pytorch/test/lazy/test_reuse_ir.py) | Python module; top-level: TestLazyReuseIrDevice |
| [`test/lazy/test_step_closures.py`](../../../../OSS/pytorch/test/lazy/test_step_closures.py) | Python module; top-level: ClosuresTest |
| [`test/lazy/test_ts_opinfo.py`](../../../../OSS/pytorch/test/lazy/test_ts_opinfo.py) | Python module; top-level: remove_suffixes, init_lists, clone_move, TestLazyTensorDevice, TestLazyOpInfoDevice, TestLazyDynamicOpsDevice |
| [`test/metal/test_kernels.metal`](../../../../OSS/pytorch/test/metal/test_kernels.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`test/metal/test_kernels.metallib`](../../../../OSS/pytorch/test/metal/test_kernels.metallib) | Binary asset/fixture (.metallib, 6,941 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/mobile/nnc/CMakeLists.txt`](../../../../OSS/pytorch/test/mobile/nnc/CMakeLists.txt) | Documentation; opening: set(MOBILE_NNC_TEST_ROOT ${TORCH_ROOT}/test/mobile/nnc) |
| [`test/mobile/nnc/test_context.cpp`](../../../../OSS/pytorch/test/mobile/nnc/test_context.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/mobile/nnc/test_nnc_backend.cpp`](../../../../OSS/pytorch/test/mobile/nnc/test_nnc_backend.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/mobile/nnc/test_registry.cpp`](../../../../OSS/pytorch/test/mobile/nnc/test_registry.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/mobile/test_bytecode.py`](../../../../OSS/pytorch/test/mobile/test_bytecode.py) | Python module; top-level: pytorch_test_dir, SCRIPT_MODULE_V4_BYTECODE_PKL, SCRIPT_MODULE_V5_BYTECODE_PKL, SCRIPT_MODULE_V6_BYTECODE_PKL, SCRIPT_MODULE_BYTECODE_PKL, MINIMUM_TO_VERSION, testVariousModelVersions |
| [`test/mobile/test_upgrader_bytecode_table_example.cpp`](../../../../OSS/pytorch/test/mobile/test_upgrader_bytecode_table_example.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/mobile/test_upgrader_codegen.py`](../../../../OSS/pytorch/test/mobile/test_upgrader_codegen.py) | Python module; top-level: pytorch_caffe2_dir, TestLiteScriptModule |
| [`test/nn/attention/__init__.py`](../../../../OSS/pytorch/test/nn/attention/__init__.py) | Python module |
| [`test/nn/attention/_fa_test_common.py`](../../../../OSS/pytorch/test/nn/attention/_fa_test_common.py) | Python module; top-level: SdpaShape, cuda_kernel_profiler, flash_vs_math, DummyHandle, FlashAttentionTestMixin; Common test utilities for Flash Attention (FA3, FA4) tests. |
| [`test/nn/attention/test_cudnn.py`](../../../../OSS/pytorch/test/nn/attention/test_cudnn.py) | Python module; top-level: _SHAPE, _NO_CUDNN_ATTENTION, _PROVIDER, _cudnn_python_available, _requires_cudnn_python, _varlen_cudnn_supported, _varlen_inputs |
| [`test/nn/attention/test_fa3.py`](../../../../OSS/pytorch/test/nn/attention/test_fa3.py) | Python module; top-level: _fa3_dependencies_available, TestFlashAttentionFA3 |
| [`test/nn/attention/test_fa4.py`](../../../../OSS/pytorch/test/nn/attention/test_fa4.py) | Python module; top-level: _fa4_dependencies_available, TestFlashAttentionFA4 |
| [`test/nn/attention/test_open_registry.py`](../../../../OSS/pytorch/test/nn/attention/test_open_registry.py) | Python module; top-level: FakeHandle, TestFlashAttentionRegistry |
| [`test/nn/test_convolution.py`](../../../../OSS/pytorch/test/nn/test_convolution.py) | Python module; top-level: AMPERE_OR_ROCM, _get_cudnn_version, TestConvolutionNN, TestConvolutionNNDevice, TestConvolutionNNCPU, TestConvolutionNNCUDA |
| [`test/nn/test_dropout.py`](../../../../OSS/pytorch/test/nn/test_dropout.py) | Python module; top-level: TestDropoutNN, TestDropoutNNDeviceType, TestDropoutNNCUDA |
| [`test/nn/test_embedding.py`](../../../../OSS/pytorch/test/nn/test_embedding.py) | Python module; top-level: TestEmbeddingNN, TestEmbeddingNNDeviceType, TestEmbeddingNNCudaOnly |
| [`test/nn/test_init.py`](../../../../OSS/pytorch/test/nn/test_init.py) | Python module; top-level: ALL_INIT_FNS, TestNNInit, TestNNInitDevice |
| [`test/nn/test_lazy_modules.py`](../../../../OSS/pytorch/test/nn/test_lazy_modules.py) | Python module; top-level: LazyModule, TestLazyModules, TestLazyModulesDevice |
| [`test/nn/test_load_state_dict.py`](../../../../OSS/pytorch/test/nn/test_load_state_dict.py) | Python module; top-level: TestLoadStateDict, load_torch_function_handler, MyLoadTensor, MyLoadTensor2, MyBrokenLoadTensor, MyWrapperLoadTensor, TestLoadStateDictSwap |
| [`test/nn/test_module_hooks.py`](../../../../OSS/pytorch/test/nn/test_module_hooks.py) | Python module; top-level: Net, ToyNamedTuple, ToyModel, forward_hook, forward_pre_hook, full_backward_hook, full_backward_pre_hook |
| [`test/nn/test_multihead_attention.py`](../../../../OSS/pytorch/test/nn/test_multihead_attention.py) | Python module; top-level: TestMultiheadAttentionNN, TestMultiheadAttentionNNDeviceType |
| [`test/nn/test_packed_sequence.py`](../../../../OSS/pytorch/test/nn/test_packed_sequence.py) | Python module; top-level: _PackedSequenceTestMixin, PackedSequenceTest, PackedSequenceTestDevice, PackedSequenceTestCUDA |
| [`test/nn/test_parametrization.py`](../../../../OSS/pytorch/test/nn/test_parametrization.py) | Python module; top-level: TestNNParametrization, TestNNParametrizationDevice |
| [`test/nn/test_pooling.py`](../../../../OSS/pytorch/test/nn/test_pooling.py) | Python module; top-level: TestAvgPool, TestAvgPoolDevice, TestPoolingNN, TestPoolingNNDevice, TestPoolingNNCudaOnly, TestPoolingNNMpsOnly |
| [`test/nn/test_pruning.py`](../../../../OSS/pytorch/test/nn/test_pruning.py) | Python module; top-level: TestPruningNN |
| [`test/onnx/assets/grace_hopper_517x606.jpg`](../../../../OSS/pytorch/test/onnx/assets/grace_hopper_517x606.jpg) | Binary asset/fixture (.jpg, 73,746 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/onnx/assets/rgb_pytorch.png`](../../../../OSS/pytorch/test/onnx/assets/rgb_pytorch.png) | Binary asset/fixture (.png, 575 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/onnx/autograd_helper.py`](../../../../OSS/pytorch/test/onnx/autograd_helper.py) | Python module; top-level: CustomFunction |
| [`test/onnx/exporter/README.md`](../../../../OSS/pytorch/test/onnx/exporter/README.md) | Documentation; opening: Directory for all ExportedProgram exporter logic. |
| [`test/onnx/exporter/test_api.py`](../../../../OSS/pytorch/test/onnx/exporter/test_api.py) | Python module; top-level: SampleModel, SampleModelTwoInputs, SampleModelReduction, SampleModelForDynamicShapes, NestedModelForDynamicShapes, SampleModelForDimOne, TestExportAPIDynamo; Simple API tests for the O… |
| [`test/onnx/exporter/test_building.py`](../../../../OSS/pytorch/test/onnx/exporter/test_building.py) | Python module; top-level: TestOpRecorder; Unit tests for the _building module. |
| [`test/onnx/exporter/test_capture_strategies.py`](../../../../OSS/pytorch/test/onnx/exporter/test_capture_strategies.py) | Python module; top-level: ExportStrategiesTest; Unit tests for the _capture_strategies module. |
| [`test/onnx/exporter/test_core.py`](../../../../OSS/pytorch/test/onnx/exporter/test_core.py) | Python module; top-level: TorchTensorTest, TorchTensorToFileTest; Unit tests for the _core module. |
| [`test/onnx/exporter/test_dynamic_shapes.py`](../../../../OSS/pytorch/test/onnx/exporter/test_dynamic_shapes.py) | Python module; top-level: SampleModelForDynamicShapes, NestedModelForDynamicShapes, SingnatureOnlyLlamaModel, TestDynamicShapes; Unit tests for the _dynamic_shapes module. |
| [`test/onnx/exporter/test_exportable_module.py`](../../../../OSS/pytorch/test/onnx/exporter/test_exportable_module.py) | Python module; top-level: SimpleExportableModel, ExportableModelWithKwargs, ExportableModelWithDynamicShapes, ExportableModelWithNames, ExportableModelMultipleOutputs, TestExportableModule; Unit tests for Expor… |
| [`test/onnx/exporter/test_hf_models_e2e.py`](../../../../OSS/pytorch/test/onnx/exporter/test_hf_models_e2e.py) | Python module; top-level: DynamoExporterHfModelsTest, _prepare_llm_model_gptj_to_test; Unit LLM tests for the onnx dynamo exporter. |
| [`test/onnx/exporter/test_input_observer.py`](../../../../OSS/pytorch/test/onnx/exporter/test_input_observer.py) | Python module; top-level: TestInputObserver |
| [`test/onnx/exporter/test_ir_passes.py`](../../../../OSS/pytorch/test/onnx/exporter/test_ir_passes.py) | Python module; top-level: ONNXIRPassesTest; Unit tests for the _ir_passes module. |
| [`test/onnx/exporter/test_onnx_program.py`](../../../../OSS/pytorch/test/onnx/exporter/test_onnx_program.py) | Python module; top-level: ONNXProgramRenameAxesTest; Unit tests for the ONNXProgram class. |
| [`test/onnx/exporter/test_small_models_e2e.py`](../../../../OSS/pytorch/test/onnx/exporter/test_small_models_e2e.py) | Python module; top-level: _WithExport, DynamoExporterTest, DynamoExporterNewOpsetsTest; Unit tests for the onnx dynamo exporter. |
| [`test/onnx/exporter/test_tensors.py`](../../../../OSS/pytorch/test/onnx/exporter/test_tensors.py) | Python module; top-level: SymbolicTensorTest; Unit tests for the _tensors module. |
| [`test/onnx/exporter/test_verification.py`](../../../../OSS/pytorch/test/onnx/exporter/test_verification.py) | Python module; top-level: VerificationInfoTest, VerificationInterpreterTest, VerificationFunctionsTest; Test the verification module. |
| [`test/onnx/internal/test_registration.py`](../../../../OSS/pytorch/test/onnx/internal/test_registration.py) | Python module; top-level: TestGlobalHelpers, TestOverrideDict, TestRegistrationDecorators; Unit tests for the internal registration wrapper module. |
| [`test/onnx/model_defs/__init__.py`](../../../../OSS/pytorch/test/onnx/model_defs/__init__.py) | Python module |
| [`test/onnx/model_defs/dcgan.py`](../../../../OSS/pytorch/test/onnx/model_defs/dcgan.py) | Python module; top-level: bsz, imgsz, nz, ngf, ndf, nc, weights_init |
| [`test/onnx/model_defs/emb_seq.py`](../../../../OSS/pytorch/test/onnx/model_defs/emb_seq.py) | Python module; top-level: EmbeddingNetwork1, EmbeddingNetwork2 |
| [`test/onnx/model_defs/lstm_flattening_result.py`](../../../../OSS/pytorch/test/onnx/model_defs/lstm_flattening_result.py) | Python module; top-level: LstmFlatteningResult, LstmFlatteningResultWithSeqLength, LstmFlatteningResultWithoutSeqLength |
| [`test/onnx/model_defs/mnist.py`](../../../../OSS/pytorch/test/onnx/model_defs/mnist.py) | Python module; top-level: MNIST |
| [`test/onnx/model_defs/op_test.py`](../../../../OSS/pytorch/test/onnx/model_defs/op_test.py) | Python module; top-level: DummyNet, ConcatNet, PermuteNet, PReluNet, FakeQuantNet |
| [`test/onnx/model_defs/rnn_model_with_packed_sequence.py`](../../../../OSS/pytorch/test/onnx/model_defs/rnn_model_with_packed_sequence.py) | Python module; top-level: RnnModelWithPackedSequence, RnnModelWithPackedSequenceWithoutState, RnnModelWithPackedSequenceWithState |
| [`test/onnx/model_defs/squeezenet.py`](../../../../OSS/pytorch/test/onnx/model_defs/squeezenet.py) | Python module; top-level: Fire, SqueezeNet |
| [`test/onnx/model_defs/srresnet.py`](../../../../OSS/pytorch/test/onnx/model_defs/srresnet.py) | Python module; top-level: _initialize_orthogonal, ResidualBlock, UpscaleBlock, SRResNet |
| [`test/onnx/model_defs/super_resolution.py`](../../../../OSS/pytorch/test/onnx/model_defs/super_resolution.py) | Python module; top-level: SuperResolutionNet |
| [`test/onnx/model_defs/word_language_model.py`](../../../../OSS/pytorch/test/onnx/model_defs/word_language_model.py) | Python module; top-level: RNNModel, RNNModelWithTensorHidden, RNNModelWithTupleHidden |
| [`test/onnx/onnx_test_common.py`](../../../../OSS/pytorch/test/onnx/onnx_test_common.py) | Python module; top-level: _NumericType, _InputArgsType, _OutputsType, run_ort, BOOL_TYPES, INT_TYPES, QINT_TYPES |
| [`test/onnx/ops/test_ops.py`](../../../../OSS/pytorch/test/onnx/ops/test_ops.py) | Python module; top-level: SchemaTest, SymbolicOpsTest, NativeOnnxOpsTest; Test torch.onnx.ops. |
| [`test/onnx/pytorch_test_common.py`](../../../../OSS/pytorch/test/onnx/pytorch_test_common.py) | Python module; top-level: pytorch_test_dir, BATCH_SIZE, RNN_BATCH_SIZE, RNN_SEQUENCE_LENGTH, RNN_INPUT_SIZE, RNN_HIDDEN_SIZE, TorchModelType |
| [`test/onnx/test_fx_type_promotion.py`](../../../../OSS/pytorch/test/onnx/test_fx_type_promotion.py) | Python module; top-level: IGNORED_OPS, TestGeneratedTypePromotionRuleSet, TestFindCompatibleOpOverload, TestTypePromotionONNXExport |
| [`test/onnx/test_lazy_import.py`](../../../../OSS/pytorch/test/onnx/test_lazy_import.py) | Python module; top-level: TestLazyONNXPackages |
| [`test/onnx/test_symbolic_helper.py`](../../../../OSS/pytorch/test/onnx/test_symbolic_helper.py) | Python module; top-level: TestHelperFunctions; Unit tests on `torch.onnx.symbolic_helper`. |
| [`test/onnx/torchlib/README.md`](../../../../OSS/pytorch/test/onnx/torchlib/README.md) | Documentation: Test op correctness by comparing with PyTorch results using OpInfo; Usage; All; To run tests on a specific operator (e.g. torch.ceil):; opening: `OpInfo` is PyTorch's standard mechanism for compo… |
| [`test/onnx/torchlib/error_reproduction.py`](../../../../OSS/pytorch/test/onnx/torchlib/error_reproduction.py) | Python module; top-level: _REPRODUCTION_TEMPLATE, _ISSUE_MARKDOWN_TEMPLATE, _MISMATCH_MARKDOWN_TEMPLATE, create_reproduction_report, create_mismatch_report, save_error_report; Error reproduction utilities for o… |
| [`test/onnx/torchlib/ops_test_common.py`](../../../../OSS/pytorch/test/onnx/torchlib/ops_test_common.py) | Python module; top-level: T, BOOL_TYPES, INT_TYPES, FLOAT_TYPES, TEST_OPSET_VERSION, IS_MACOS, IS_WINDOWS; Common utils for testing operators. |
| [`test/onnx/torchlib/ops_test_data.py`](../../../../OSS/pytorch/test/onnx/torchlib/ops_test_data.py) | Python module; top-level: OPS_DB, TorchLibOpInfo, _amin_amax_input_wrangler, _avg_pool_input_wrangler, _cross_entropy_input_wrangler, _dropout_input_wrangler, _einsum_input_wrangler; Test op correctness by comp… |
| [`test/onnx/torchlib/test_ops.py`](../../../../OSS/pytorch/test/onnx/torchlib/test_ops.py) | Python module; top-level: TESTED_DTYPES, COMPLEX_TYPES, dtypes_except, _should_skip_xfail_test_sample, TestFunctionValidity, run_test_output_match, TestOutputConsistencyFullGraph; Test op correctness by compari… |
| [`test/optim/test_lrscheduler.py`](../../../../OSS/pytorch/test/optim/test_lrscheduler.py) | Python module; top-level: load_tests, TestLRScheduler |
| [`test/optim/test_optim.py`](../../../../OSS/pytorch/test/optim/test_optim.py) | Python module; top-level: load_tests, _diff_fn, _multistep_backprop_diff_hyperparams_fn, TestDifferentiableOptimizer |
| [`test/optim/test_stateless.py`](../../../../OSS/pytorch/test/optim/test_stateless.py) | Python module; top-level: load_tests, ChainedLinear, TestSwapInOptimizerParamsAndState |
| [`test/optim/test_swa_utils.py`](../../../../OSS/pytorch/test/optim/test_swa_utils.py) | Python module; top-level: SWATestDNN, SWATestCNN, TestSWAUtilsGeneric, TestSWAUtils |
| [`test/package/__init__.py`](../../../../OSS/pytorch/test/package/__init__.py) | Python module |
| [`test/package/common.py`](../../../../OSS/pytorch/test/package/common.py) | Python module; top-level: PackageTestCase |
| [`test/package/generate_bc_packages.py`](../../../../OSS/pytorch/test/package/generate_bc_packages.py) | Python module; top-level: packaging_directory, generate_bc_packages |
| [`test/package/module_a.py`](../../../../OSS/pytorch/test/package/module_a.py) | Python module; top-level: result |
| [`test/package/module_a_remapped_path.py`](../../../../OSS/pytorch/test/package/module_a_remapped_path.py) | Python module; top-level: result |
| [`test/package/package_a/__init__.py`](../../../../OSS/pytorch/test/package/package_a/__init__.py) | Python module; top-level: result, PackageAObject |
| [`test/package/package_a/long_name.py`](../../../../OSS/pytorch/test/package/package_a/long_name.py) | Python module; top-level: add_function, function_with_a_long_name_256charsplus_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx… |
| [`test/package/package_a/std_sys_module_hacks.py`](../../../../OSS/pytorch/test/package/package_a/std_sys_module_hacks.py) | Python module; top-level: Module |
| [`test/package/package_a/std_sys_module_hacks_3_13.py`](../../../../OSS/pytorch/test/package/package_a/std_sys_module_hacks_3_13.py) | Python module; top-level: Module |
| [`test/package/package_a/subpackage.py`](../../../../OSS/pytorch/test/package/package_a/subpackage.py) | Python module; top-level: result, PackageASubpackageObject, leaf_function |
| [`test/package/package_a/test_all_leaf_modules_tracer.py`](../../../../OSS/pytorch/test/package/package_a/test_all_leaf_modules_tracer.py) | Python module; top-level: TestAllLeafModulesTracer |
| [`test/package/package_a/test_module.py`](../../../../OSS/pytorch/test/package/package_a/test_module.py) | Python module; top-level: ModWithSubmod, ModWithTensor, ModWithSubmodAndTensor, ModWithTwoSubmodsAndTensor, ModWithMultipleSubmods, SimpleTest, a_non_torch_leaf |
| [`test/package/package_a/test_nn_module.py`](../../../../OSS/pytorch/test/package/package_a/test_nn_module.py) | Python module; top-level: TestNnModule |
| [`test/package/package_a/use_dunder_package.py`](../../../../OSS/pytorch/test/package/package_a/use_dunder_package.py) | Python module |
| [`test/package/package_a/use_torch_package_importer.py`](../../../../OSS/pytorch/test/package/package_a/use_torch_package_importer.py) | Python module |
| [`test/package/package_b/__init__.py`](../../../../OSS/pytorch/test/package/package_b/__init__.py) | Python module; top-level: result, PackageBObject |
| [`test/package/package_b/subpackage_0/__init__.py`](../../../../OSS/pytorch/test/package/package_b/subpackage_0/__init__.py) | Python module; top-level: result |
| [`test/package/package_b/subpackage_0/subsubpackage_0/__init__.py`](../../../../OSS/pytorch/test/package/package_b/subpackage_0/subsubpackage_0/__init__.py) | Python module; top-level: result, PackageBSubsubpackage0Object_0 |
| [`test/package/package_b/subpackage_1.py`](../../../../OSS/pytorch/test/package/package_b/subpackage_1.py) | Python module; top-level: result, PackageBSubpackage1Object_0 |
| [`test/package/package_b/subpackage_2.py`](../../../../OSS/pytorch/test/package/package_b/subpackage_2.py) | Python module; top-level: result, PackageBSubpackage2Object_0, dynamic_import_test |
| [`test/package/package_bc/test_fx_module.pt`](../../../../OSS/pytorch/test/package/package_bc/test_fx_module.pt) | Binary asset/fixture (.pt, 262,573 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/package/package_bc/test_nn_module.pt`](../../../../OSS/pytorch/test/package/package_bc/test_nn_module.pt) | Binary asset/fixture (.pt, 261,494 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/package/package_bc/test_torchscript_module.pt`](../../../../OSS/pytorch/test/package/package_bc/test_torchscript_module.pt) | Binary asset/fixture (.pt, 292,713 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/package/package_c/__init__.py`](../../../../OSS/pytorch/test/package/package_c/__init__.py) | Python module; top-level: result, PackageCObject |
| [`test/package/package_c/test_module.py`](../../../../OSS/pytorch/test/package/package_c/test_module.py) | Python module; top-level: a_non_torch_leaf |
| [`test/package/package_d/__init__.py`](../../../../OSS/pytorch/test/package/package_d/__init__.py) | Python module |
| [`test/package/package_d/imports_directly.py`](../../../../OSS/pytorch/test/package/package_d/imports_directly.py) | Python module; top-level: ImportsDirectlyFromSubSubPackage |
| [`test/package/package_d/imports_indirectly.py`](../../../../OSS/pytorch/test/package/package_d/imports_indirectly.py) | Python module; top-level: ImportsIndirectlyFromSubPackage |
| [`test/package/package_d/subpackage_0/__init__.py`](../../../../OSS/pytorch/test/package/package_d/subpackage_0/__init__.py) | Python module |
| [`test/package/package_d/subpackage_0/subsubpackage_0/__init__.py`](../../../../OSS/pytorch/test/package/package_d/subpackage_0/subsubpackage_0/__init__.py) | Python module; top-level: important_string |
| [`test/package/package_e/test_nn_module.pt`](../../../../OSS/pytorch/test/package/package_e/test_nn_module.pt) | Binary asset/fixture (.pt, 261,703 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/package/test_analyze.py`](../../../../OSS/pytorch/test/package/test_analyze.py) | Python module; top-level: TestAnalyze |
| [`test/package/test_dependency_api.py`](../../../../OSS/pytorch/test/package/test_dependency_api.py) | Python module; top-level: TestDependencyAPI |
| [`test/package/test_dependency_hooks.py`](../../../../OSS/pytorch/test/package/test_dependency_hooks.py) | Python module; top-level: TestDependencyHooks |
| [`test/package/test_digraph.py`](../../../../OSS/pytorch/test/package/test_digraph.py) | Python module; top-level: TestDiGraph |
| [`test/package/test_directory_reader.py`](../../../../OSS/pytorch/test/package/test_directory_reader.py) | Python module; top-level: skipIfNoTorchVision, packaging_directory, DirectoryReaderTest |
| [`test/package/test_glob_group.py`](../../../../OSS/pytorch/test/package/test_glob_group.py) | Python module; top-level: TestGlobGroup |
| [`test/package/test_importer.py`](../../../../OSS/pytorch/test/package/test_importer.py) | Python module; top-level: TestImporter |
| [`test/package/test_load_bc_packages.py`](../../../../OSS/pytorch/test/package/test_load_bc_packages.py) | Python module; top-level: packaging_directory, TestLoadBCPackages |
| [`test/package/test_mangling.py`](../../../../OSS/pytorch/test/package/test_mangling.py) | Python module; top-level: TestMangling |
| [`test/package/test_misc.py`](../../../../OSS/pytorch/test/package/test_misc.py) | Python module; top-level: TestMisc |
| [`test/package/test_model.py`](../../../../OSS/pytorch/test/package/test_model.py) | Python module; top-level: skipIfNoTorchVision, ModelTest |
| [`test/package/test_package_fx.py`](../../../../OSS/pytorch/test/package/test_package_fx.py) | Python module; top-level: TestPackageFX |
| [`test/package/test_package_script.py`](../../../../OSS/pytorch/test/package/test_package_script.py) | Python module; top-level: skipIfNoTorchVision, TestPackageScript |
| [`test/package/test_repackage.py`](../../../../OSS/pytorch/test/package/test_repackage.py) | Python module; top-level: TestRepackage |
| [`test/package/test_resources.py`](../../../../OSS/pytorch/test/package/test_resources.py) | Python module; top-level: TestResources |
| [`test/package/test_save_load.py`](../../../../OSS/pytorch/test/package/test_save_load.py) | Python module; top-level: packaging_directory, TestSaveLoad |
| [`test/package/test_trace_dep/__init__.py`](../../../../OSS/pytorch/test/package/test_trace_dep/__init__.py) | Python module; top-level: SumMod |
| [`test/profiler/global_profiler_exit.py`](../../../../OSS/pytorch/test/profiler/global_profiler_exit.py) | Python module |
| [`test/profiler/test_cpp_thread.cpp`](../../../../OSS/pytorch/test/profiler/test_cpp_thread.cpp) | C/C++ source/header; notable declarations: ProfilerEventHandler, ProfilerEventHandlerTrampoline |
| [`test/profiler/test_cpp_thread.py`](../../../../OSS/pytorch/test/profiler/test_cpp_thread.py) | Python module; top-level: KinetoProfiler, IterationCount, ActivateIteration, blueprint, PythonProfilerEventHandler, CppThreadTest |
| [`test/profiler/test_cpp_thread_lib.pyi`](../../../../OSS/pytorch/test/profiler/test_cpp_thread_lib.pyi) | Empty or comment-only .pyi file; retained for build, tooling, or test structure. |
| [`test/profiler/test_cupti_pm_sampling.py`](../../../../OSS/pytorch/test/profiler/test_cupti_pm_sampling.py) | Python module; top-level: _TEST_METRICS, TEST_CUPTI_PM_SAMPLING, TestPmSamplingWindowSizingCUDA; Tests for CUPTI PM sampling (``torch.profiler._cuspy.pm_sampling``). |
| [`test/profiler/test_cupti_python.py`](../../../../OSS/pytorch/test/profiler/test_cupti_python.py) | Python module; top-level: TestPyLibCuptiHes, TestPyLibCuptiCUDA |
| [`test/profiler/test_cuspy.py`](../../../../OSS/pytorch/test/profiler/test_cuspy.py) | Python module; top-level: _isolated, _pb_varint, _pb_fields, _pftrace_packets, _pftrace_render_stage_extra, TestCuspyRecordsCUDA, TestCuspyHes; Tests for Cuspy and its v2/user-defined-record codec. |
| [`test/profiler/test_cuspy_decoder.py`](../../../../OSS/pytorch/test/profiler/test_cuspy_decoder.py) | Python module; top-level: _FieldLayout, _RecordLayout, _CompleteInfo, TestCuspyDecoder, TestCuspyDecoderCUDA |
| [`test/profiler/test_cuspy_node_timer.py`](../../../../OSS/pytorch/test/profiler/test_cuspy_node_timer.py) | Python module; top-level: _capture_relu_graph, TestCuspyNodeTimerCUDA, TestNodeTimerBucketNameCUDA; Tests for ``NodeTimerObserver`` -- the minimal always-on per-graph-node timing consumer of Cuspy. |
| [`test/profiler/test_execution_trace.py`](../../../../OSS/pytorch/test/profiler/test_execution_trace.py) | Python module; top-level: Json, _TestExecutionTraceBase, TestExecutionTrace, TestExecutionTraceGeneric |
| [`test/profiler/test_kineto.py`](../../../../OSS/pytorch/test/profiler/test_kineto.py) | Python module; top-level: SimpleKinetoInitializationTest |
| [`test/profiler/test_kineto_registration.py`](../../../../OSS/pytorch/test/profiler/test_kineto_registration.py) | Python module; top-level: RUNTIME_ACTIVITY_TYPES, TestKinetoRegistration |
| [`test/profiler/test_memory_profiler.py`](../../../../OSS/pytorch/test/profiler/test_memory_profiler.py) | Python module; top-level: profile, _lookup_tensor_categories, TestMemoryProfiler, ScaleLayer, LazyLinear, RecordInputOutputDispatchMode, TestIdentifyGradients |
| [`test/profiler/test_memory_viz.js`](../../../../OSS/pytorch/test/profiler/test_memory_viz.js) | .js text/data; first record: 'use strict'; |
| [`test/profiler/test_profiler.py`](../../../../OSS/pytorch/test/profiler/test_profiler.py) | Python module; top-level: get_profiler_activities, TestProfilerCUDA, TestProfilerAtExitCUDA, TestProfilerITT, TestProfiler, SimpleNet, MockNode |
| [`test/profiler/test_profiler_tree.py`](../../../../OSS/pytorch/test/profiler/test_profiler_tree.py) | Python module; top-level: PRUNE_ALL, KEEP_ELLIPSES, KEEP_NAME_AND_ELLIPSES, IGNORE, PRUNE_FUNCTIONS, PRUNE_PATTERN, XPU_D2D_COPY |
| [`test/profiler/test_python_tracer.py`](../../../../OSS/pytorch/test/profiler/test_python_tracer.py) | Python module; top-level: TestPythonTracer |
| [`test/profiler/test_record_function.py`](../../../../OSS/pytorch/test/profiler/test_record_function.py) | Python module; top-level: Json, TestRecordFunction |
| [`test/profiler/test_torch_tidy.py`](../../../../OSS/pytorch/test/profiler/test_torch_tidy.py) | Python module; top-level: Json, find_node_with_name, find_node_with_regex, SimpleNet, TestTorchTidyProfiler |
| [`test/profiler/test_trace_validator.py`](../../../../OSS/pytorch/test/profiler/test_trace_validator.py) | Python module; top-level: _DEVICE_TYPE_TO_ACTIVITY, _activity_for_device_type, _sync_device, _Bottleneck, _make_layer, _resnet50, _profile_resnet_payload |
| [`test/profiler/test_xpu_profiler.py`](../../../../OSS/pytorch/test/profiler/test_xpu_profiler.py) | Python module; top-level: Verbose, find_ac2g_flow_finishes_off_device, XpuProfilerTest |
| [`test/profiler/test_xpu_scope_profiler.py`](../../../../OSS/pytorch/test/profiler/test_xpu_scope_profiler.py) | Python module; top-level: Verbose, XpuScopeProfilerTest |
| [`test/prune_skips_testdata/pytest_suite.py`](../../../../OSS/pytorch/test/prune_skips_testdata/pytest_suite.py) | Python module; top-level: TestPruneFixture, TestSetupDependentSkip, TestCustomDispatch, TestOverriddenSetup, TestPruneFixtureDevice, test_pytest_mark, skip_dynamic |
| [`test/prune_skips_testdata/shard_probe.py`](../../../../OSS/pytorch/test/prune_skips_testdata/shard_probe.py) | Python module; top-level: pytest_addoption, pytest_configure, pytest_collection_modifyitems, pytest_collection_finish; Observe the real sharder input for TestPruneSkipsAtCollection. |
| [`test/python_native/test_aot_manifest.py`](../../../../OSS/pytorch/test/python_native/test_aot_manifest.py) | Python module; top-level: DECLARATION, ManifestFixture, TestCovers, TestGetCoverage, TestEmbeddedCoverage, TestAotContextSwitch, TestEmbedDetection; Tests for the native-AOT runtime layer in torch/_native: cove… |
| [`test/python_native/test_cutedsl_smoketest.py`](../../../../OSS/pytorch/test/python_native/test_cutedsl_smoketest.py) | Python module; top-level: _build_elementwise_add, _build_sgemm, _build_cta_norm, TestCuteDSLSmoketestCUDA, TestCuteDSLReadOnlyWrapperCUDA |
| [`test/python_native/test_decomp.py`](../../../../OSS/pytorch/test/python_native/test_decomp.py) | Python module; top-level: _always_true, _always_false, _make_fill_impl, TestNativeDecompTable; Tests for native_decomp_table and related compile/export decomposition machinery exposed by torch._native.registry. |
| [`test/python_native/test_dsl_registry.py`](../../../../OSS/pytorch/test/python_native/test_dsl_registry.py) | Python module; top-level: TestDSLRegistry |
| [`test/python_native/test_flydsl_cache.py`](../../../../OSS/pytorch/test/python_native/test_flydsl_cache.py) | Python module; top-level: TestFlyDSLCache |
| [`test/python_native/test_flydsl_rmsnorm_fwd.py`](../../../../OSS/pytorch/test/python_native/test_flydsl_rmsnorm_fwd.py) | Python module; top-level: EPS, DISPATCH_M, DISPATCH_N, DISPATCH_DTYPE, BACKWARD_DTYPES, KERNEL_PATH_NS, BAND_MINIMUMS |
| [`test/python_native/test_flydsl_utils.py`](../../../../OSS/pytorch/test/python_native/test_flydsl_utils.py) | Python module; top-level: _QUERY_RAISES, TestFlyDSLArchResolution, TestFlyDSLSharedPredicates, TestFlyDSLVersionGate |
| [`test/python_native/test_hw_caps.py`](../../../../OSS/pytorch/test/python_native/test_hw_caps.py) | Python module; top-level: TestHWCaps |
| [`test/python_native/test_inner_tree_order.py`](../../../../OSS/pytorch/test/python_native/test_inner_tree_order.py) | Python module; top-level: _order_on, _GOLDEN, _golden_input, _sha, _trait_key, TestInnerTreeOrder |
| [`test/python_native/test_instrumentation.py`](../../../../OSS/pytorch/test/python_native/test_instrumentation.py) | Python module; top-level: _HAS_CUDA, HAS_TLPARSE, requires_tlparse, _CacheInfo, _FakeJITFunction, _FakeJitCache, _FakeHelionBoundKernel |
| [`test/python_native/test_kernel_coltile.py`](../../../../OSS/pytorch/test/python_native/test_kernel_coltile.py) | Python module; top-level: TestKernelColTile, TestColTileHost |
| [`test/python_native/test_kernel_general.py`](../../../../OSS/pytorch/test/python_native/test_kernel_general.py) | Python module; top-level: TestKernelGeneral |
| [`test/python_native/test_kernel_rowtile.py`](../../../../OSS/pytorch/test/python_native/test_kernel_rowtile.py) | Python module; top-level: TestKernelRowTile |
| [`test/python_native/test_kernel_xcta.py`](../../../../OSS/pytorch/test/python_native/test_kernel_xcta.py) | Python module; top-level: TestKernelXcta |
| [`test/python_native/test_lce_fused_grad_logits_kernel.py`](../../../../OSS/pytorch/test/python_native/test_lce_fused_grad_logits_kernel.py) | Python module; top-level: _reference, _outputs, _inputs, TestFusedGradLogitsKernel |
| [`test/python_native/test_linear_cross_entropy_override.py`](../../../../OSS/pytorch/test/python_native/test_linear_cross_entropy_override.py) | Python module; top-level: _OP_SYMBOLS, _needs_kernel, _compact_options, _problem, _loss_and_grads, TestLinearCrossEntropyOverride |
| [`test/python_native/test_native_aot.py`](../../../../OSS/pytorch/test/python_native/test_native_aot.py) | Python module; top-level: skipIfNoJitTopk, GRID_N, GRID_K, M, JIT_ONLY_REGISTER, _PROBE, _runs_dsl; End-to-end tests for native-AOT kernels on aten::topk @ CUDA. |
| [`test/python_native/test_native_aot_bmm.py`](../../../../OSS/pytorch/test/python_native/test_native_aot_bmm.py) | Python module; top-level: _ran_aot, _load_covered_axes, _reference, _jit_masked, TestNativeAotBmmOuter, TestNativeAotBmmOut, TestNativeAotBmmDeclaration; End-to-end tests for the native-AOT bmm outer-product ke… |
| [`test/python_native/test_native_dsl_ops.py`](../../../../OSS/pytorch/test/python_native/test_native_dsl_ops.py) | Python module; top-level: _subprocess_lastline, _WHEEL_DISTRIBUTIONS, _MODULE_ORIGIN, _triton_installed, _triton_provided_by, _FileHash, _InstalledFile |
| [`test/python_native/test_native_utils.py`](../../../../OSS/pytorch/test/python_native/test_native_utils.py) | Python module; top-level: TestNativeUtils |
| [`test/python_native/test_override_declarations.py`](../../../../OSS/pytorch/test/python_native/test_override_declarations.py) | Python module; top-level: _declaring_modules, TestOverrideDeclarations |
| [`test/python_native/test_quack_vendor.py`](../../../../OSS/pytorch/test/python_native/test_quack_vendor.py) | Python module; top-level: REPO_ROOT, VENDOR_SCRIPT, FLEX_GEMM_PATCHES, FLEX_GEMM_PATCH_CLASSES, TestQuackVendor, TestQuackCache, TestQuackFlexGemmPatches |
| [`test/python_native/test_registry.py`](../../../../OSS/pytorch/test/python_native/test_registry.py) | Python module; top-level: _CowStateWrapperTensor, TestRegistry, _restore_override_libs, TestRegistryRuntime, TestRegistryNonAtenNamespace |
| [`test/python_native/test_rmsnorm_cutedsl.py`](../../../../OSS/pytorch/test/python_native/test_rmsnorm_cutedsl.py) | Python module; top-level: jit_only, _TOLERANCES, TestRmsNormCapability, TestRmsNormJit |
| [`test/python_native/test_sum_cutedsl.py`](../../../../OSS/pytorch/test/python_native/test_sum_cutedsl.py) | Python module; top-level: TestSumCuteDSLOverride |
| [`test/python_native/test_sum_inner_tree_plan.py`](../../../../OSS/pytorch/test/python_native/test_sum_inner_tree_plan.py) | Python module; top-level: TestInnerTreePlan |
| [`test/python_native/test_tensor_utils.py`](../../../../OSS/pytorch/test/python_native/test_tensor_utils.py) | Python module; top-level: TestTensorPreparation |
| [`test/python_native/test_tile_datapath.py`](../../../../OSS/pytorch/test/python_native/test_tile_datapath.py) | Python module; top-level: TestTileDatapath |
| [`test/python_native/test_topk_cutedsl.py`](../../../../OSS/pytorch/test/python_native/test_topk_cutedsl.py) | Python module; top-level: _RADIX_KS, _REGISTER_KS, _SUPPORTED_KS, _radix_min_n_for_k, _test_n, TestCuTeDSLTopK |
| [`test/python_native/test_topk_cutedsl_eligibility.py`](../../../../OSS/pytorch/test/python_native/test_topk_cutedsl_eligibility.py) | Python module; top-level: TestCuTeDSLTopKEligibility |
| [`test/python_native/test_topk_flydsl.py`](../../../../OSS/pytorch/test/python_native/test_topk_flydsl.py) | Python module; top-level: _REGISTER_KS, _RADIX_PADDING_KS, _GATE_MAX_N_KS, _gate_n_bounds, _test_n, _test_n_max, _special_cols |
| [`test/python_native/test_topk_radix_kernel.py`](../../../../OSS/pytorch/test/python_native/test_topk_radix_kernel.py) | Python module; top-level: TestRadixKernelBuilder, TestRadixKernelParams; Tests for the topk radix kernel's compile parameters and AOT builder. |
| [`test/python_native/test_torch_backends.py`](../../../../OSS/pytorch/test/python_native/test_torch_backends.py) | Python module; top-level: RegistryTestMixin, TestTorchBackendsPythonNative, TestTorchBackendsPythonNativeIntegration |
| [`test/python_native/test_traits.py`](../../../../OSS/pytorch/test/python_native/test_traits.py) | Python module; top-level: TestTraitProtocol |

</details>
