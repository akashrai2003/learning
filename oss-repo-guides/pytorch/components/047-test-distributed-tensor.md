# Component 047: test/distributed / tensor

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 47 · **Common types:** `.py` 46, `.md` 1

## Responsibility and collaboration

This is executable contract or test support. Pair each implementation test with the matching `torch/`, `aten/`, `c10/` or `torch/csrc/` owner. Fixtures and skip/expected-failure records describe coverage constraints; they are not kernels.

**Exact scope:** `test/distributed/tensor`, `test/distributed/tensor/debug`, `test/distributed/tensor/experimental`, `test/distributed/tensor/parallel`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Distributed test flow:** Trace rank/process setup → rendezvous and process-group construction → collective/sharding API → synchronization/teardown. A failure can originate in test orchestration, timeout/error propagation, backend capability or collective ordering; check all ranks and cleanup paths. Pair the test with the Python frontend and native c10d/RPC owner components, and keep backend-specific assumptions explicit.

**Scope-specific walk:** DTensor tests focus on global shape/placement semantics and local shard values. Trace DeviceMesh and Placement construction into redistribution/dispatch, then verify local and global results across mesh dimensions; use the Python implementation in components 101–102 and native ProcessGroup path in 096.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [046](../components/046-test-distributed-direct-files-composable-pycute-shard-more.md), [096](../components/096-torch-csrc-distributed-direct-files-autograd-c10d-fsdp.md), [097](../components/097-torch-csrc-distributed-rpc.md), [101](../components/101-torch-distributed-direct-files-backends-composable-hooks-more.md), [102](../components/102-torch-distributed-optim-pipelining-rpc-tensor.md) and the matching phase in [repo traversal Phase 10](../README.md#phase-10). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`test/distributed/tensor/__init__.py` — file start](<../../../../OSS/pytorch/test/distributed/tensor/__init__.py#L1>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/distributed/tensor/__init__.py#L1)
- [`test/distributed/tensor/test_api.py` — class DTensorAPITest](<../../../../OSS/pytorch/test/distributed/tensor/test_api.py#L47>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/distributed/tensor/test_api.py#L47)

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
| [`test/distributed/tensor/README.md`](../../../../OSS/pytorch/test/distributed/tensor/README.md) | Documentation: Run distributed tensor tests:; opening: from root, run (either CPU or GPU) |
| [`test/distributed/tensor/__init__.py`](../../../../OSS/pytorch/test/distributed/tensor/__init__.py) | Python module |
| [`test/distributed/tensor/debug/test_comm_mode.py`](../../../../OSS/pytorch/test/distributed/tensor/debug/test_comm_mode.py) | Python module; top-level: c10d_functional, c10d_ops, device_type, TestCommMode, TestCommModeModuleReuse |
| [`test/distributed/tensor/debug/test_comm_mode_features.py`](../../../../OSS/pytorch/test/distributed/tensor/debug/test_comm_mode_features.py) | Python module; top-level: c10d_functional, TestCommModeFeatures |
| [`test/distributed/tensor/debug/test_debug_mode.py`](../../../../OSS/pytorch/test/distributed/tensor/debug/test_debug_mode.py) | Python module; top-level: device_type, TestDebugModeLogSerialization, TestDTensorDebugMode, TestDebugModeUtils, TestDTensorDebugModeNCCLBackend |
| [`test/distributed/tensor/debug/test_op_coverage.py`](../../../../OSS/pytorch/test/distributed/tensor/debug/test_op_coverage.py) | Python module; top-level: SimpleMLP, TestOpCoverage |
| [`test/distributed/tensor/experimental/test_local_map.py`](../../../../OSS/pytorch/test/distributed/tensor/experimental/test_local_map.py) | Python module; top-level: funcol_py, row_wise, col_wise, replicate, equal_allgather_forward, mm_all_gather_forward, mm_forward |
| [`test/distributed/tensor/experimental/test_register_sharding.py`](../../../../OSS/pytorch/test/distributed/tensor/experimental/test_register_sharding.py) | Python module; top-level: aten, TestRegisterSharding |
| [`test/distributed/tensor/experimental/test_tp_transform.py`](../../../../OSS/pytorch/test/distributed/tensor/experimental/test_tp_transform.py) | Python module; top-level: MLPListModule, DummyModel, TensorParallelTest |
| [`test/distributed/tensor/parallel/__init__.py`](../../../../OSS/pytorch/test/distributed/tensor/parallel/__init__.py) | Python module |
| [`test/distributed/tensor/parallel/test_micro_pipeline_tp.py`](../../../../OSS/pytorch/test/distributed/tensor/parallel/test_micro_pipeline_tp.py) | Python module; top-level: device_type, _make_post_grad_fx, _fp8_all_gather, MicroPipelineTPTest, MicroPipelineTP4GPUTest |
| [`test/distributed/tensor/parallel/test_parallelize_api.py`](../../../../OSS/pytorch/test/distributed/tensor/parallel/test_parallelize_api.py) | Python module; top-level: DummyModule, TensorParallelAPITests, TensorParallelAPITestsWithLocalTensor |
| [`test/distributed/tensor/parallel/test_tp_examples.py`](../../../../OSS/pytorch/test/distributed/tensor/parallel/test_tp_examples.py) | Python module; top-level: c10d_functional, ExpCommCounts, DistTensorParallelExampleTest, DistTensorParallelExampleTestWithLocalTensor |
| [`test/distributed/tensor/parallel/test_tp_random_state.py`](../../../../OSS/pytorch/test/distributed/tensor/parallel/test_tp_random_state.py) | Python module; top-level: TensorParallelRandomStateTests, TensorParallelRandomStateTestsWithLocalTensor |
| [`test/distributed/tensor/parallel/test_tp_style.py`](../../../../OSS/pytorch/test/distributed/tensor/parallel/test_tp_style.py) | Python module; top-level: c10d_functional, TensorParallelStyleTest, SequenceParallelStyleTest, TensorParallelStyleTestWithLocalTensor, SequenceParallelStyleTestWithLocalTensor |
| [`test/distributed/tensor/test_api.py`](../../../../OSS/pytorch/test/distributed/tensor/test_api.py) | Python module; top-level: MyModel, c10d_ops, DTensorAPITest, DTensorAPITestWithLocalTensor |
| [`test/distributed/tensor/test_attention.py`](../../../../OSS/pytorch/test/distributed/tensor/test_attention.py) | Python module; top-level: c10d_functional, backends, rotater_enum_to_str, SDPAWrapper, RingAttentionTest, compiled_flex_attention, causal_mask |
| [`test/distributed/tensor/test_common_rules.py`](../../../../OSS/pytorch/test/distributed/tensor/test_common_rules.py) | Python module; top-level: aten, CommonRulesTest |
| [`test/distributed/tensor/test_compile_on_one_rank.py`](../../../../OSS/pytorch/test/distributed/tensor/test_compile_on_one_rank.py) | Python module; top-level: device_type, device_module, extract_graph, CaptureGraphs, device_operands, TestCompileOnOneRank, _factory_from_input_device |
| [`test/distributed/tensor/test_convolution_ops.py`](../../../../OSS/pytorch/test/distributed/tensor/test_convolution_ops.py) | Python module; top-level: ITER_TIME, LR, _conv_fn, DistConvolutionOpsTest, DistConvolutionCompileTest, DistConvolutionOpsTestWithLocalTensor, DistConvolutionCompileTestWithLocalTensor |
| [`test/distributed/tensor/test_decompositions.py`](../../../../OSS/pytorch/test/distributed/tensor/test_decompositions.py) | Python module; top-level: TestDecompSharding, TestDecompShardingWithComms |
| [`test/distributed/tensor/test_dtensor.py`](../../../../OSS/pytorch/test/distributed/tensor/test_dtensor.py) | Python module; top-level: c10d_functional, DummyMLP, DTensorTest, DTensorTestWithLocalTensor, DTensorSubclassTest, DTensorMeshTest, DTensorMeshTestWithLocalTensor |
| [`test/distributed/tensor/test_dtensor_compile.py`](../../../../OSS/pytorch/test/distributed/tensor/test_dtensor_compile.py) | Python module; top-level: dev_type, PytreeTuple, SimpleModel, extract_graph, fw_graph_cell, bw_graph_cell, fw_compiler |
| [`test/distributed/tensor/test_dtensor_dispatch_overhead.py`](../../../../OSS/pytorch/test/distributed/tensor/test_dtensor_dispatch_overhead.py) | Python module; top-level: logger, TimeCaptureMode, DistOpDispatchOverHead |
| [`test/distributed/tensor/test_dtensor_export.py`](../../../../OSS/pytorch/test/distributed/tensor/test_dtensor_export.py) | Python module; top-level: SimpleModel, EinsumModel, SimpleModelDynamicShapes, SimpleModelAnnotated, FlexAttentionModel, strict_export_and_aot_export_joint_with_descriptors, graph_capture_and_aot_export_joint_wi… |
| [`test/distributed/tensor/test_dtensor_logging.py`](../../../../OSS/pytorch/test/distributed/tensor/test_dtensor_logging.py) | Python module; top-level: TestDTensorLogging |
| [`test/distributed/tensor/test_dtensor_ops.py`](../../../../OSS/pytorch/test/distributed/tensor/test_dtensor_ops.py) | Python module; top-level: repurpose_ops, dtensor_fails, dtensor_multi_threaded_fails, dtensor_compiled_fails, dtensor_numeric_only_fails, dtensor_fails_no_strategy, skip_bw |
| [`test/distributed/tensor/test_dtensor_testbase.py`](../../../../OSS/pytorch/test/distributed/tensor/test_dtensor_testbase.py) | Python module; top-level: DTensorContinuousTestBaseTest, DTensorTestBaseUtilCPUTest |
| [`test/distributed/tensor/test_dynamic.py`](../../../../OSS/pytorch/test/distributed/tensor/test_dynamic.py) | Python module; top-level: TestDynamic, TestDynamicWithLocalTensor |
| [`test/distributed/tensor/test_embedding_ops.py`](../../../../OSS/pytorch/test/distributed/tensor/test_embedding_ops.py) | Python module; top-level: funcol, TestEmbeddingOp, TestEmbeddingOpWithLocalTensor |
| [`test/distributed/tensor/test_experimental_ops.py`](../../../../OSS/pytorch/test/distributed/tensor/test_experimental_ops.py) | Python module; top-level: ITER_TIME, LR, DistOtherOpsTest, DistOtherOpsTestWithLocalTensor |
| [`test/distributed/tensor/test_init.py`](../../../../OSS/pytorch/test/distributed/tensor/test_init.py) | Python module; top-level: DTensorInitOpsTest, DTensorConstructorTest, DTensorConstructorTestWithLocalTensor |
| [`test/distributed/tensor/test_math_ops.py`](../../../../OSS/pytorch/test/distributed/tensor/test_math_ops.py) | Python module; top-level: funcol, F, POOL_BACKWARD_FNS, aten, _max_pool_idx, _adaptive_max_pool_idx, POOL_BACKWARD_PARTIAL_FNS |
| [`test/distributed/tensor/test_matrix_ops.py`](../../../../OSS/pytorch/test/distributed/tensor/test_matrix_ops.py) | Python module; top-level: funcol, scale_for_fp8, DistMatrixOpsTest, DistMatrixOpsTestWithLocalTensor |
| [`test/distributed/tensor/test_op_schema.py`](../../../../OSS/pytorch/test/distributed/tensor/test_op_schema.py) | Python module; top-level: TestOpSchema |
| [`test/distributed/tensor/test_op_strategy.py`](../../../../OSS/pytorch/test/distributed/tensor/test_op_strategy.py) | Python module; top-level: extract_tensor_meta, TestEinsumDims, TestEinsumStrategies, TestCostModel, TestReductionStrategy, numpy_sin, setup_context |
| [`test/distributed/tensor/test_optimizers.py`](../../../../OSS/pytorch/test/distributed/tensor/test_optimizers.py) | Python module; top-level: shard_fn, input_fn, output_fn, TestDTensorOptimizer, TestDTensorOptimizerWithLocalTensor |
| [`test/distributed/tensor/test_placement_types.py`](../../../../OSS/pytorch/test/distributed/tensor/test_placement_types.py) | Python module; top-level: PlacementTypesTestCase |
| [`test/distributed/tensor/test_pointwise_ops.py`](../../../../OSS/pytorch/test/distributed/tensor/test_pointwise_ops.py) | Python module; top-level: no_op, deepcopy_convert_to_dtensor, deepcopy_convert_from_dtensor, DistElementwiseOpsTest, TestPointwiseRuleValidation, DistElementwiseOpsTestWithLocalTensor, DistPartialNaNInfTest |
| [`test/distributed/tensor/test_random_ops.py`](../../../../OSS/pytorch/test/distributed/tensor/test_random_ops.py) | Python module; top-level: get_generator_seed_for_device_type, DistTensorRandomInitTest, DistTensorRandomOpTest, DistTensorRandomOpCompileTest, DistTensorRandomOpsTest3D, DistTensorRandomInitTestWithLocalTensor,… |
| [`test/distributed/tensor/test_redistribute.py`](../../../../OSS/pytorch/test/distributed/tensor/test_redistribute.py) | Python module; top-level: funcol, RedistributeTest, MultiDimRedistributeTest, DistributeWithDeviceOrderTest, DistributeWithStridedShardTest, TransformInfoTest, OptimizeFlattenedReductionsTest |
| [`test/distributed/tensor/test_single_dim_strategy.py`](../../../../OSS/pytorch/test/distributed/tensor/test_single_dim_strategy.py) | Python module; top-level: _get_mm_metas, _get_mm_specs, TestExpandPlaceholder, TestDijkstraExpandSingleDimStrategy, dummy_add, _dummy_add_fake, dummy_check |
| [`test/distributed/tensor/test_strategy_validation.py`](../../../../OSS/pytorch/test/distributed/tensor/test_strategy_validation.py) | Python module; top-level: TestPlacementUtilities, TestPlacementNormalization, TestInputPlacements, TestExtractTensors, TestValidateCombination, TestCreatePartialInput, TestPartialCombinationValidity; Tests for … |
| [`test/distributed/tensor/test_tensor_ops.py`](../../../../OSS/pytorch/test/distributed/tensor/test_tensor_ops.py) | Python module; top-level: DistTensorOpsTest, DistBucketizeTest, DistToCopyTest, DistArgMaxArgMinTest, DistArgMaxArgMinTestWithLocalTensor, DistTensorOpsTestWithLocalTensor, optional_clamp_op |
| [`test/distributed/tensor/test_utils.py`](../../../../OSS/pytorch/test/distributed/tensor/test_utils.py) | Python module; top-level: c10d_functional, _gather_chunks, SS, S, R, LocalTest, UtilTest |
| [`test/distributed/tensor/test_view_ops.py`](../../../../OSS/pytorch/test/distributed/tensor/test_view_ops.py) | Python module; top-level: TestViewOps, TestViewOpsWithLocalTensor |
| [`test/distributed/tensor/test_xla_integration.py`](../../../../OSS/pytorch/test/distributed/tensor/test_xla_integration.py) | Python module; top-level: with_xla, DTensorXLAIntegrationTest |

</details>
