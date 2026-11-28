# ExecuTorch component index

Pinned revision: [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28). All 11,570 tracked paths are assigned exactly once across 474 module guides. The file maps are navigational coverage aids; consult the repository overview and module flow notes to understand behavior.

| Module guide | Files | Assigned path span |
|---|---:|---|
| [.Package.Swift](./package-swift.md) | 21 | `.Package.swift/backend_coreml/dummy.swift` … `.Package.swift/kernels_torchao_debug/dummy.swift` |
| [.Ci](./ci.md) | 197 | `.ci/docker/README.md` … `.ci/scripts/zephyr-utils.sh` |
| [.Claude](./claude.md) | 28 | `.claude/backends.md` … `.claude/tokenizers.md` |
| [.Githooks](./githooks.md) | 3 | `.githooks/README.md` … `.githooks/pre-push` |
| [.Github](./github.md) | 116 | `.github/ISSUE_TEMPLATE/bug-report.yml` … `.github/workflows/windows-msvc.yml` |
| [.Wiki](./wiki.md) | 28 | `.wiki/README.md` … `.wiki/troubleshooting/runtime-errors.md` |
| [Backends / Aoti](./backends-aoti.md) | 82 | `backends/aoti/BUCK` … `backends/aoti/utils.h` |
| [Backends / Apple / Coreai](./backends-apple-coreai.md) | 119 | `backends/apple/coreai/.clang-format` … `backends/apple/coreai/test/tester.py` |
| [Backends / Apple / Coreml](./backends-apple-coreml.md) | 156 | `backends/apple/coreml/.clang-format` … `backends/apple/coreml/test/tester.py` |
| [Backends / Apple / Metal](./backends-apple-metal.md) | 40 | `backends/apple/metal/CMakeLists.txt` … `backends/apple/metal/tests/test_modules.py` |
| [Backends / Apple Direct Files](./backends-apple-direct-files.md) | 1 | `backends/apple/__init__.py` … `backends/apple/__init__.py` |
| [Backends / Arm /  Passes](./backends-arm-passes.md) | 199 | `backends/arm/_passes/BUCK` … `backends/arm/_passes/unsqueeze_scalar_placeholders_pass.py` |
| [Backends / Arm / Ao Ext](./backends-arm-ao-ext.md) | 7 | `backends/arm/ao_ext/__init__.py` … `backends/arm/ao_ext/ops/mxfp_linear_op.py` |
| [Backends / Arm / Cmake](./backends-arm-cmake.md) | 6 | `backends/arm/cmake/ArmEthosUPmu.cmake` … `backends/arm/cmake/linker_scripts/Corstone-320.ld` |
| [Backends / Arm / Cmsis Pack](./backends-arm-cmsis-pack.md) | 39 | `backends/arm/cmsis_pack/README.md` … `backends/arm/cmsis_pack/test/validate_pack.py` |
| [Backends / Arm / Common](./backends-arm-common.md) | 7 | `backends/arm/common/__init__.py` … `backends/arm/common/type.py` |
| [Backends / Arm / Debug](./backends-arm-debug.md) | 3 | `backends/arm/debug/BUCK` … `backends/arm/debug/schema.py` |
| [Backends / Arm / Ethosu](./backends-arm-ethosu.md) | 5 | `backends/arm/ethosu/__init__.py` … `backends/arm/ethosu/partitioner.py` |
| [Backends / Arm / Operator Support](./backends-arm-operator-support.md) | 28 | `backends/arm/operator_support/BUCK` … `backends/arm/operator_support/where_support.py` |
| [Backends / Arm / Operators](./backends-arm-operators.md) | 75 | `backends/arm/operators/BUCK` … `backends/arm/operators/simple_node_visitor.py` |
| [Backends / Arm / Public Api Manifests](./backends-arm-public-api-manifests.md) | 3 | `backends/arm/public_api_manifests/api_manifest_1_5.toml` … `backends/arm/public_api_manifests/api_manifest_running.toml` |
| [Backends / Arm / Quantizer](./backends-arm-quantizer.md) | 7 | `backends/arm/quantizer/BUCK` … `backends/arm/quantizer/quantizer_support.py` |
| [Backends / Arm / Recipes](./backends-arm-recipes.md) | 4 | `backends/arm/recipes/BUCK` … `backends/arm/recipes/arm_recipe_types.py` |
| [Backends / Arm / Runtime](./backends-arm-runtime.md) | 43 | `backends/arm/runtime/BUCK` … `backends/arm/runtime/tests/ethos-u/test_runner_size_optimization.sh` |
| [Backends / Arm / Scripts](./backends-arm-scripts.md) | 52 | `backends/arm/scripts/BUCK` … `backends/arm/scripts/vulkan_utils.sh` |
| [Backends / Arm / Test / Assets](./backends-arm-test-assets.md) | 11 | `backends/arm/test/assets/export_ethosu_scratch_test_model.py` … `backends/arm/test/assets/test_threes_image_packed_buffer.glsl` |
| [Backends / Arm / Test / Benchmarks](./backends-arm-test-benchmarks.md) | 1 | `backends/arm/test/benchmarks/sdpa_baseline.py` … `backends/arm/test/benchmarks/sdpa_baseline.py` |
| [Backends / Arm / Test / Ethosu Linux Driver Stub](./backends-arm-test-ethosu-linux-driver-stub.md) | 1 | `backends/arm/test/ethosu_linux_driver_stub/ethosu.hpp` … `backends/arm/test/ethosu_linux_driver_stub/ethosu.hpp` |
| [Backends / Arm / Test / Misc](./backends-arm-test-misc.md) | 105 | `backends/arm/test/misc/BUCK` … `backends/arm/test/misc/tosa_dialect/test_tosa_spec.py` |
| [Backends / Arm / Test / Models](./backends-arm-test-models.md) | 45 | `backends/arm/test/models/DeepSeek_R1_Distill_Qwen/deepseek_r1_distill_qwen_test_config.py` … `backends/arm/test/models/test_w2l_arm.py` |
| [Backends / Arm / Test / Modules](./backends-arm-test-modules.md) | 6 | `backends/arm/test/modules/test_gru.py` … `backends/arm/test/modules/test_static_cache.py` |
| [Backends / Arm / Test / Ops](./backends-arm-test-ops.md) | 171 | `backends/arm/test/ops/mxfp/__init__.py` … `backends/arm/test/ops/test_zeros.py` |
| [Backends / Arm / Test / Passes](./backends-arm-test-passes.md) | 113 | `backends/arm/test/passes/test_arm_op_targeted_pass.py` … `backends/arm/test/passes/test_view_permute_swap.py` |
| [Backends / Arm / Test / Public Api Bc](./backends-arm-test-public-api-bc.md) | 4 | `backends/arm/test/public_api_bc/run_public_api_bc_scenarios.py` … `backends/arm/test/public_api_bc/test_vgf_int_flow.py` |
| [Backends / Arm / Test / Quantizer](./backends-arm-test-quantizer.md) | 12 | `backends/arm/test/quantizer/affine_weights/BUCK` … `backends/arm/test/quantizer/test_vgf_snorm_quantization.py` |
| [Backends / Arm / Test / Recipes](./backends-arm-test-recipes.md) | 1 | `backends/arm/test/recipes/test_arm_recipes.py` … `backends/arm/test/recipes/test_arm_recipes.py` |
| [Backends / Arm / Test / Runtime](./backends-arm-test-runtime.md) | 7 | `backends/arm/test/runtime/_vgf_runtime_test_utils.py` … `backends/arm/test/runtime/test_vgf_tensor_buffer_runtime.py` |
| [Backends / Arm / Test / Tester](./backends-arm-test-tester.md) | 8 | `backends/arm/test/tester/__init__.py` … `backends/arm/test/tester/test_quantize.py` |
| [Backends / Arm / Test Direct Files](./backends-arm-test-direct-files.md) | 31 | `backends/arm/test/.coveragerc` … `backends/arm/test/vgf_zero_copy_test.cpp` |
| [Backends / Arm / Tosa](./backends-arm-tosa.md) | 52 | `backends/arm/tosa/BUCK` … `backends/arm/tosa/utils.py` |
| [Backends / Arm / Util](./backends-arm-util.md) | 2 | `backends/arm/util/_factory.py` … `backends/arm/util/arm_model_evaluator.py` |
| [Backends / Arm / Vgf](./backends-arm-vgf.md) | 31 | `backends/arm/vgf/__init__.py` … `backends/arm/vgf/tosa_custom_sdpa.py` |
| [Backends / Arm Direct Files](./backends-arm-direct-files.md) | 16 | `backends/arm/BUCK` … `backends/arm/requirements-arm-vgf.txt` |
| [Backends / Cadence / Aot](./backends-cadence-aot.md) | 55 | `backends/cadence/aot/BUCK` … `backends/cadence/aot/weight_packing.py` |
| [Backends / Cadence / Common](./backends-cadence-common.md) | 2 | `backends/cadence/common/BUCK` … `backends/cadence/common/xt_macros.h` |
| [Backends / Cadence / Fusion G3](./backends-cadence-fusion-g3.md) | 30 | `backends/cadence/fusion_g3/operators/BUCK` … `backends/cadence/fusion_g3/third-party/nnlib/CMakeLists.txt` |
| [Backends / Cadence / Generic](./backends-cadence-generic.md) | 111 | `backends/cadence/generic/kernels/BUCK` … `backends/cadence/generic/operators/weight_zero_point.h` |
| [Backends / Cadence / Hifi](./backends-cadence-hifi.md) | 124 | `backends/cadence/hifi/kernels/BUCK` … `backends/cadence/hifi/third-party/nnlib/xa_nnlib_matmul_unroll_macros.h` |
| [Backends / Cadence / Runtime](./backends-cadence-runtime.md) | 9 | `backends/cadence/runtime/BUCK` … `backends/cadence/runtime/utils.py` |
| [Backends / Cadence / Utils](./backends-cadence-utils.md) | 6 | `backends/cadence/utils/BUCK` … `backends/cadence/utils/targets.bzl` |
| [Backends / Cadence / Vision](./backends-cadence-vision.md) | 40 | `backends/cadence/vision/kernels/BUCK` … `backends/cadence/vision/third-party/targets.bzl` |
| [Backends / Cadence Direct Files](./backends-cadence-direct-files.md) | 11 | `backends/cadence/.gitignore` … `backends/cadence/install_requirements.sh` |
| [Backends / Cortex M](./backends-cortex-m.md) | 122 | `backends/cortex_m/BUCK` … `backends/cortex_m/utils.py` |
| [Backends / Cpu](./backends-cpu.md) | 42 | `backends/cpu/BUCK` … `backends/cpu/workflows/export.py` |
| [Backends / Cuda / Autotune](./backends-cuda-autotune.md) | 4 | `backends/cuda/autotune/__init__.py` … `backends/cuda/autotune/launch_params.py` |
| [Backends / Cuda / Batching](./backends-cuda-batching.md) | 11 | `backends/cuda/batching/BUCK` … `backends/cuda/batching/test/test_step_plan.cpp` |
| [Backends / Cuda / Benchmarks](./backends-cuda-benchmarks.md) | 5 | `backends/cuda/benchmarks/benchmark_moe.py` … `backends/cuda/benchmarks/gemm/benchmark_linear.py` |
| [Backends / Cuda / Passes](./backends-cuda-passes.md) | 13 | `backends/cuda/passes/__init__.py` … `backends/cuda/passes/tests/test_replace_masked_copy_with_where.py` |
| [Backends / Cuda / Quantize Op Dispatch](./backends-cuda-quantize-op-dispatch.md) | 6 | `backends/cuda/quantize_op_dispatch/__init__.py` … `backends/cuda/quantize_op_dispatch/int8_dispatch.py` |
| [Backends / Cuda / Runtime](./backends-cuda-runtime.md) | 62 | `backends/cuda/runtime/BUCK` … `backends/cuda/runtime/utils.h` |
| [Backends / Cuda / Scripts](./backends-cuda-scripts.md) | 3 | `backends/cuda/scripts/__init__.py` … `backends/cuda/scripts/remap_pte_devices.py` |
| [Backends / Cuda / Tests](./backends-cuda-tests.md) | 62 | `backends/cuda/tests/BUCK` … `backends/cuda/tests/test_triton_sdpa_splitk.py` |
| [Backends / Cuda / Triton](./backends-cuda-triton.md) | 34 | `backends/cuda/triton/__init__.py` … `backends/cuda/triton/routing.py` |
| [Backends / Cuda / Utils](./backends-cuda-utils.md) | 2 | `backends/cuda/utils/__init__.py` … `backends/cuda/utils/cpu_count.py` |
| [Backends / Cuda Direct Files](./backends-cuda-direct-files.md) | 13 | `backends/cuda/BUCK` … `backends/cuda/target_smem.py` |
| [Backends / Espressif](./backends-espressif.md) | 83 | `backends/espressif/CMakeLists.txt` … `backends/espressif/utils/quantization.py` |
| [Backends / Example](./backends-example.md) | 24 | `backends/example/BUCK` … `backends/example/test_example_delegate.py` |
| [Backends / Mediatek](./backends-mediatek.md) | 34 | `backends/mediatek/BUCK` … `backends/mediatek/test_preprocess.py` |
| [Backends / Mlx](./backends-mlx.md) | 142 | `backends/mlx/.gitignore` … `backends/mlx/third-party/mlx` |
| [Backends / Native / Examples](./backends-native-examples.md) | 40 | `backends/native/examples/CMakeLists.txt` … `backends/native/examples/vision/run_classification_ggml_cpu.cpp` |
| [Backends / Native / Extension](./backends-native-extension.md) | 11 | `backends/native/extension/module/BUCK` … `backends/native/extension/module/test/TestData.h` |
| [Backends / Native / Passes](./backends-native-passes.md) | 6 | `backends/native/passes/__init__.py` … `backends/native/passes/replace_copy_with_alias.py` |
| [Backends / Native / Pybindings](./backends-native-pybindings.md) | 7 | `backends/native/pybindings/CMakeLists.txt` … `backends/native/pybindings/test/test_bindings.py` |
| [Backends / Native / Python](./backends-native-python.md) | 10 | `backends/native/python/CMakeLists.txt` … `backends/native/python/wheel_version.py` |
| [Backends / Native / Runtime](./backends-native-runtime.md) | 138 | `backends/native/runtime/BUCK` … `backends/native/runtime/vulkan/targets.bzl` |
| [Backends / Native / Serialization](./backends-native-serialization.md) | 4 | `backends/native/serialization/__init__.py` … `backends/native/serialization/schema.py` |
| [Backends / Native / Test](./backends-native-test.md) | 75 | `backends/native/test/BUCK` … `backends/native/test/utils.py` |
| [Backends / Native / Third Party](./backends-native-third-party.md) | 1 | `backends/native/third-party/llama.cpp` … `backends/native/third-party/llama.cpp` |
| [Backends / Native Direct Files](./backends-native-direct-files.md) | 8 | `backends/native/BUCK` … `backends/native/requirements.txt` |
| [Backends / Nxp / Aten Passes](./backends-nxp-aten-passes.md) | 16 | `backends/nxp/aten_passes/add_batch_size_for_3d_input_pool_2d_ops.py` … `backends/nxp/aten_passes/split_gru_based_on_num_layers.py` |
| [Backends / Nxp / Backend / Ir / Converter](./backends-nxp-backend-ir-converter.md) | 61 | `backends/nxp/backend/ir/converter/__init__.py` … `backends/nxp/backend/ir/converter/tensor_utils.py` |
| [Backends / Nxp / Backend / Ir / Lib](./backends-nxp-backend-ir-lib.md) | 186 | `backends/nxp/backend/ir/lib/LICENSE_APACHE_2.0` … `backends/nxp/backend/ir/lib/tflite/__init__.py` |
| [Backends / Nxp / Backend / Ir / Neutron Ir Post Processing](./backends-nxp-backend-ir-neutron-ir-post-processing.md) | 11 | `backends/nxp/backend/ir/neutron_ir_post_processing/README.md` … `backends/nxp/backend/ir/neutron_ir_post_processing/tensor_rules.py` |
| [Backends / Nxp / Backend / Ir / Tflite Generator](./backends-nxp-backend-ir-tflite-generator.md) | 88 | `backends/nxp/backend/ir/tflite_generator/__init__.py` … `backends/nxp/backend/ir/tflite_generator/tflite_model.py` |
| [Backends / Nxp / Backend / Ir Direct Files](./backends-nxp-backend-ir-direct-files.md) | 3 | `backends/nxp/backend/ir/conversion_config.py` … `backends/nxp/backend/ir/logger.py` |
| [Backends / Nxp / Backend Direct Files](./backends-nxp-backend-direct-files.md) | 11 | `backends/nxp/backend/custom_delegation_options.py` … `backends/nxp/backend/ops_aliases.py` |
| [Backends / Nxp / Edge Passes](./backends-nxp-edge-passes.md) | 7 | `backends/nxp/edge_passes/convert_reshaping_nodes_to_view.py` … `backends/nxp/edge_passes/remove_io_quant_ops_pass.py` |
| [Backends / Nxp / Export](./backends-nxp-export.md) | 1 | `backends/nxp/export/export_utils.py` … `backends/nxp/export/export_utils.py` |
| [Backends / Nxp / Quantizer](./backends-nxp-quantizer.md) | 3 | `backends/nxp/quantizer/neutron_quantizer.py` … `backends/nxp/quantizer/utils.py` |
| [Backends / Nxp / Recipes](./backends-nxp-recipes.md) | 3 | `backends/nxp/recipes/__init__.py` … `backends/nxp/recipes/nxp_recipe_types.py` |
| [Backends / Nxp / Runtime](./backends-nxp-runtime.md) | 5 | `backends/nxp/runtime/BUCK` … `backends/nxp/runtime/targets.bzl` |
| [Backends / Nxp / Tests](./backends-nxp-tests.md) | 121 | `backends/nxp/tests/BUCK` … `backends/nxp/tests/utils.py` |
| [Backends / Nxp Direct Files](./backends-nxp-direct-files.md) | 10 | `backends/nxp/BUCK` … `backends/nxp/run_unittests.sh` |
| [Backends / Openvino](./backends-openvino.md) | 40 | `backends/openvino/CMakeLists.txt` … `backends/openvino/tests/test_runner.py` |
| [Backends / Qualcomm /  Passes](./backends-qualcomm-passes.md) | 83 | `backends/qualcomm/_passes/BUCK` … `backends/qualcomm/_passes/utils.py` |
| [Backends / Qualcomm / Aot](./backends-qualcomm-aot.md) | 17 | `backends/qualcomm/aot/python/BUCK` … `backends/qualcomm/aot/wrappers/targets.bzl` |
| [Backends / Qualcomm / Bc](./backends-qualcomm-bc.md) | 1 | `backends/qualcomm/bc/test_qnn_static_llama_bc.sh` … `backends/qualcomm/bc/test_qnn_static_llama_bc.sh` |
| [Backends / Qualcomm / Builders](./backends-qualcomm-builders.md) | 127 | `backends/qualcomm/builders/BUCK` … `backends/qualcomm/builders/utils.py` |
| [Backends / Qualcomm / Custom Op](./backends-qualcomm-custom-op.md) | 2 | `backends/qualcomm/custom_op/annotator.py` … `backends/qualcomm/custom_op/interface.py` |
| [Backends / Qualcomm / Debugger](./backends-qualcomm-debugger.md) | 8 | `backends/qualcomm/debugger/BUCK` … `backends/qualcomm/debugger/utils.py` |
| [Backends / Qualcomm / Genai Pipeline](./backends-qualcomm-genai-pipeline.md) | 145 | `backends/qualcomm/genai_pipeline/__init__.py` … `backends/qualcomm/genai_pipeline/unquantized_bundles.py` |
| [Backends / Qualcomm / Partition](./backends-qualcomm-partition.md) | 5 | `backends/qualcomm/partition/BUCK` … `backends/qualcomm/partition/utils.py` |
| [Backends / Qualcomm / Python](./backends-qualcomm-python.md) | 1 | `backends/qualcomm/python/.gitignore` … `backends/qualcomm/python/.gitignore` |
| [Backends / Qualcomm / Quantizer](./backends-qualcomm-quantizer.md) | 18 | `backends/qualcomm/quantizer/BUCK` … `backends/qualcomm/quantizer/validators.py` |
| [Backends / Qualcomm / Recipes](./backends-qualcomm-recipes.md) | 4 | `backends/qualcomm/recipes/BUCK` … `backends/qualcomm/recipes/qnn_recipe_types.py` |
| [Backends / Qualcomm / Runtime](./backends-qualcomm-runtime.md) | 118 | `backends/qualcomm/runtime/BUCK` … `backends/qualcomm/runtime/tests/targets.bzl` |
| [Backends / Qualcomm / Scripts](./backends-qualcomm-scripts.md) | 7 | `backends/qualcomm/scripts/build.ps1` … `backends/qualcomm/scripts/sign_library.sh` |
| [Backends / Qualcomm / Serialization](./backends-qualcomm-serialization.md) | 5 | `backends/qualcomm/serialization/BUCK` … `backends/qualcomm/serialization/targets.bzl` |
| [Backends / Qualcomm / Tests](./backends-qualcomm-tests.md) | 65 | `backends/qualcomm/tests/BUCK` … `backends/qualcomm/tests/utils.py` |
| [Backends / Qualcomm / Third Party](./backends-qualcomm-third-party.md) | 1 | `backends/qualcomm/third-party/BUCK` … `backends/qualcomm/third-party/BUCK` |
| [Backends / Qualcomm / Utils](./backends-qualcomm-utils.md) | 7 | `backends/qualcomm/utils/BUCK` … `backends/qualcomm/utils/utils.py` |
| [Backends / Qualcomm Direct Files](./backends-qualcomm-direct-files.md) | 10 | `backends/qualcomm/.coveragerc` … `backends/qualcomm/targets.bzl` |
| [Backends / Samsung /  Passes](./backends-samsung-passes.md) | 20 | `backends/samsung/_passes/__init__.py` … `backends/samsung/_passes/utils.py` |
| [Backends / Samsung / Aot](./backends-samsung-aot.md) | 9 | `backends/samsung/aot/CMakeLists.txt` … `backends/samsung/aot/wrappers/tensor_wrapper.h` |
| [Backends / Samsung / Builders](./backends-samsung-builders.md) | 70 | `backends/samsung/builders/__init__.py` … `backends/samsung/builders/utils.py` |
| [Backends / Samsung / Partition](./backends-samsung-partition.md) | 1 | `backends/samsung/partition/enn_partitioner.py` … `backends/samsung/partition/enn_partitioner.py` |
| [Backends / Samsung / Python](./backends-samsung-python.md) | 1 | `backends/samsung/python/.gitignore` … `backends/samsung/python/.gitignore` |
| [Backends / Samsung / Quantizer](./backends-samsung-quantizer.md) | 6 | `backends/samsung/quantizer/__init__.py` … `backends/samsung/quantizer/quantizer.py` |
| [Backends / Samsung / Runtime](./backends-samsung-runtime.md) | 16 | `backends/samsung/runtime/CMakeLists.txt` … `backends/samsung/runtime/profile.hpp` |
| [Backends / Samsung / Serialization](./backends-samsung-serialization.md) | 3 | `backends/samsung/serialization/compile_options.py` … `backends/samsung/serialization/enn_graph_schema.py` |
| [Backends / Samsung / Test](./backends-samsung-test.md) | 77 | `backends/samsung/test/models/test_deeplab_v3.py` … `backends/samsung/test/utils/utils.py` |
| [Backends / Samsung / Utils](./backends-samsung-utils.md) | 3 | `backends/samsung/utils/constants.py` … `backends/samsung/utils/utils.py` |
| [Backends / Samsung Direct Files](./backends-samsung-direct-files.md) | 4 | `backends/samsung/CMakeLists.txt` … `backends/samsung/enn_preprocess.py` |
| [Backends / Test](./backends-test.md) | 145 | `backends/test/BUCK` … `backends/test/targets.bzl` |
| [Backends / Transforms](./backends-transforms.md) | 150 | `backends/transforms/BUCK` … `backends/transforms/view_copy_to_squeeze_unsqueeze.py` |
| [Backends / Vulkan /  Passes](./backends-vulkan-passes.md) | 14 | `backends/vulkan/_passes/BUCK` … `backends/vulkan/_passes/targets.bzl` |
| [Backends / Vulkan / Cmake](./backends-vulkan-cmake.md) | 1 | `backends/vulkan/cmake/ShaderLibrary.cmake` … `backends/vulkan/cmake/ShaderLibrary.cmake` |
| [Backends / Vulkan / Partitioner](./backends-vulkan-partitioner.md) | 2 | `backends/vulkan/partitioner/BUCK` … `backends/vulkan/partitioner/vulkan_partitioner.py` |
| [Backends / Vulkan / Patterns](./backends-vulkan-patterns.md) | 17 | `backends/vulkan/patterns/BUCK` … `backends/vulkan/patterns/weight_packing_utils.py` |
| [Backends / Vulkan / Quantizer](./backends-vulkan-quantizer.md) | 3 | `backends/vulkan/quantizer/BUCK` … `backends/vulkan/quantizer/vulkan_quantizer_utils.py` |
| [Backends / Vulkan / Runtime / Api](./backends-vulkan-runtime-api.md) | 11 | `backends/vulkan/runtime/api/Context.cpp` … `backends/vulkan/runtime/api/containers/Tensor.h` |
| [Backends / Vulkan / Runtime / Graph / Containers](./backends-vulkan-runtime-graph-containers.md) | 11 | `backends/vulkan/runtime/graph/containers/Constant.cpp` … `backends/vulkan/runtime/graph/containers/Value.h` |
| [Backends / Vulkan / Runtime / Graph / Ops / Glsl / Binary](./backends-vulkan-runtime-graph-ops-glsl-binary.md) | 8 | `backends/vulkan/runtime/graph/ops/glsl/binary/binary.glsl` … `backends/vulkan/runtime/graph/ops/glsl/binary/q8ta/q8ta_binary.yaml` |
| [Backends / Vulkan / Runtime / Graph / Ops / Glsl / Convolution](./backends-vulkan-runtime-graph-ops-glsl-convolution.md) | 89 | `backends/vulkan/runtime/graph/ops/glsl/convolution/conv1d/conv1d.glsl` … `backends/vulkan/runtime/graph/ops/glsl/convolution/conv2d/winograd/pack_weights/pack_conv2d_winograd_weight.yaml` |
| [Backends / Vulkan / Runtime / Graph / Ops / Glsl / Gemm](./backends-vulkan-runtime-graph-ops-glsl-gemm.md) | 94 | `backends/vulkan/runtime/graph/ops/glsl/gemm/coopmat_mm.glsl` … `backends/vulkan/runtime/graph/ops/glsl/gemm/tile_utils/matmul_fp_out_tile_store.glslh` |
| [Backends / Vulkan / Runtime / Graph / Ops / Glsl / Pack Weights](./backends-vulkan-runtime-graph-ops-glsl-pack-weights.md) | 2 | `backends/vulkan/runtime/graph/ops/glsl/pack_weights/pack_int4_linear_weight_transposed_interleaved.glsl` … `backends/vulkan/runtime/graph/ops/glsl/pack_weights/pack_int4_linear_weight_transposed_interleaved.yaml` |
| [Backends / Vulkan / Runtime / Graph / Ops / Glsl / Unary](./backends-vulkan-runtime-graph-ops-glsl-unary.md) | 5 | `backends/vulkan/runtime/graph/ops/glsl/unary/q8ta/q8ta_unary.glsl` … `backends/vulkan/runtime/graph/ops/glsl/unary/unary_op.glslh` |
| [Backends / Vulkan / Runtime / Graph / Ops / Glsl File Family Adamw Update](./backends-vulkan-runtime-graph-ops-glsl-family-adamw-update.md) | 200 | `backends/vulkan/runtime/graph/ops/glsl/adamw_step.glsl` … `backends/vulkan/runtime/graph/ops/glsl/update_concat_offset.yaml` |
| [Backends / Vulkan / Runtime / Graph / Ops / Glsl File Family Upsample Where](./backends-vulkan-runtime-graph-ops-glsl-family-upsample-where.md) | 20 | `backends/vulkan/runtime/graph/ops/glsl/upsample_2d.glsl` … `backends/vulkan/runtime/graph/ops/glsl/where.yaml` |
| [Backends / Vulkan / Runtime / Graph / Ops / Impl](./backends-vulkan-runtime-graph-ops-impl.md) | 166 | `backends/vulkan/runtime/graph/ops/impl/AdamwStep.cpp` … `backends/vulkan/runtime/graph/ops/impl/utils/TensorUtils.h` |
| [Backends / Vulkan / Runtime / Graph / Ops / Utils](./backends-vulkan-runtime-graph-ops-utils.md) | 6 | `backends/vulkan/runtime/graph/ops/utils/BindingUtils.cpp` … `backends/vulkan/runtime/graph/ops/utils/StagingUtils.h` |
| [Backends / Vulkan / Runtime / Graph / Ops Direct Files](./backends-vulkan-runtime-graph-ops-direct-files.md) | 12 | `backends/vulkan/runtime/graph/ops/BlitNode.cpp` … `backends/vulkan/runtime/graph/ops/PrepackNode.h` |
| [Backends / Vulkan / Runtime / Graph Direct Files](./backends-vulkan-runtime-graph-direct-files.md) | 6 | `backends/vulkan/runtime/graph/ComputeGraph.cpp` … `backends/vulkan/runtime/graph/Logging.h` |
| [Backends / Vulkan / Runtime / Utils](./backends-vulkan-runtime-utils.md) | 5 | `backends/vulkan/runtime/utils/MacroUtils.h` … `backends/vulkan/runtime/utils/VecUtils.h` |
| [Backends / Vulkan / Runtime / Vk Api](./backends-vulkan-runtime-vk-api.md) | 37 | `backends/vulkan/runtime/vk_api/Adapter.cpp` … `backends/vulkan/runtime/vk_api/vk_api.h` |
| [Backends / Vulkan / Runtime Direct Files](./backends-vulkan-runtime-direct-files.md) | 10 | `backends/vulkan/runtime/ExternalIO.cpp` … `backends/vulkan/runtime/gen_vulkan_spv.py` |
| [Backends / Vulkan / Serialization](./backends-vulkan-serialization.md) | 6 | `backends/vulkan/serialization/BUCK` … `backends/vulkan/serialization/vulkan_graph_serialize.py` |
| [Backends / Vulkan / Test / Api Abstractions](./backends-vulkan-test-api-abstractions.md) | 5 | `backends/vulkan/test/api_abstractions/BUCK` … `backends/vulkan/test/api_abstractions/targets.bzl` |
| [Backends / Vulkan / Test / Custom Ops](./backends-vulkan-test-custom-ops.md) | 7 | `backends/vulkan/test/custom_ops/BUCK` … `backends/vulkan/test/custom_ops/targets.bzl` |
| [Backends / Vulkan / Test / External Io](./backends-vulkan-test-external-io.md) | 4 | `backends/vulkan/test/external_io/BUCK` … `backends/vulkan/test/external_io/targets.bzl` |
| [Backends / Vulkan / Test / Glsl](./backends-vulkan-test-glsl.md) | 15 | `backends/vulkan/test/glsl/all_shaders.yaml` … `backends/vulkan/test/glsl/test_shader.glsl` |
| [Backends / Vulkan / Test / Op Tests](./backends-vulkan-test-op-tests.md) | 27 | `backends/vulkan/test/op_tests/BUCK` … `backends/vulkan/test/op_tests/utils/test_suite.py` |
| [Backends / Vulkan / Test / Ops / Benchmark V2 / Examples](./backends-vulkan-test-ops-benchmark-v2-examples.md) | 13 | `backends/vulkan/test/ops/benchmark_v2/examples/buffer_shader.json` … `backends/vulkan/test/ops/benchmark_v2/examples/texture_shader_lwg_sweep.json` |
| [Backends / Vulkan / Test / Ops / Benchmark V2 / Framework](./backends-vulkan-test-ops-benchmark-v2-framework.md) | 46 | `backends/vulkan/test/ops/benchmark_v2/framework/CaseCheckRegistry.cpp` … `backends/vulkan/test/ops/benchmark_v2/framework/test/validation_test.cpp` |
| [Backends / Vulkan / Test / Ops / Benchmark V2 / Operators](./backends-vulkan-test-ops-benchmark-v2-operators.md) | 144 | `backends/vulkan/test/ops/benchmark_v2/operators/MigrationReferenceTest.cpp` … `backends/vulkan/test/ops/benchmark_v2/operators/warp/cases/correctness.json` |
| [Backends / Vulkan / Test / Ops / Benchmark V2 Direct Files](./backends-vulkan-test-ops-benchmark-v2-direct-files.md) | 7 | `backends/vulkan/test/ops/benchmark_v2/BUCK` … `backends/vulkan/test/ops/benchmark_v2/targets.bzl` |
| [Backends / Vulkan / Test / Quantizer](./backends-vulkan-test-quantizer.md) | 1 | `backends/vulkan/test/quantizer/test_vulkan_quantizer.py` … `backends/vulkan/test/quantizer/test_vulkan_quantizer.py` |
| [Backends / Vulkan / Test / Scripts](./backends-vulkan-test-scripts.md) | 2 | `backends/vulkan/test/scripts/test_model.sh` … `backends/vulkan/test/scripts/test_op.sh` |
| [Backends / Vulkan / Test / Shared Device](./backends-vulkan-test-shared-device.md) | 3 | `backends/vulkan/test/shared_device/CMakeLists.txt` … `backends/vulkan/test/shared_device/SharedDevicePolicyTest.cpp` |
| [Backends / Vulkan / Test / Spv Codegen](./backends-vulkan-test-spv-codegen.md) | 1 | `backends/vulkan/test/spv_codegen/test_gen_vulkan_spv.py` … `backends/vulkan/test/spv_codegen/test_gen_vulkan_spv.py` |
| [Backends / Vulkan / Test / Utils](./backends-vulkan-test-utils.md) | 2 | `backends/vulkan/test/utils/test_utils.cpp` … `backends/vulkan/test/utils/test_utils.h` |
| [Backends / Vulkan / Test Direct Files](./backends-vulkan-test-direct-files.md) | 17 | `backends/vulkan/test/BUCK` … `backends/vulkan/test/vulkan_compute_api_test.cpp` |
| [Backends / Vulkan / Third Party](./backends-vulkan-third-party.md) | 3 | `backends/vulkan/third-party/Vulkan-Headers` … `backends/vulkan/third-party/volk` |
| [Backends / Vulkan / Tools](./backends-vulkan-tools.md) | 22 | `backends/vulkan/tools/gpuinfo/BUCK` … `backends/vulkan/tools/gpuinfo/targets.bzl` |
| [Backends / Vulkan Direct Files](./backends-vulkan-direct-files.md) | 9 | `backends/vulkan/BUCK` … `backends/vulkan/vulkan_preprocess.py` |
| [Backends / Vulkan Shared](./backends-vulkan-shared.md) | 14 | `backends/vulkan_shared/BUCK` … `backends/vulkan_shared/targets.bzl` |
| [Backends / Webgpu / Partitioner](./backends-webgpu-partitioner.md) | 3 | `backends/webgpu/partitioner/BUCK` … `backends/webgpu/partitioner/partitioner.py` |
| [Backends / Webgpu / Runtime / Ops / Adamw](./backends-webgpu-runtime-ops-adamw.md) | 3 | `backends/webgpu/runtime/ops/adamw/AdamwStep.cpp` … `backends/webgpu/runtime/ops/adamw/adamw_step_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Add](./backends-webgpu-runtime-ops-add.md) | 3 | `backends/webgpu/runtime/ops/add/BinaryOp.cpp` … `backends/webgpu/runtime/ops/add/binary_add_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Addmm](./backends-webgpu-runtime-ops-addmm.md) | 3 | `backends/webgpu/runtime/ops/addmm/Addmm.cpp` … `backends/webgpu/runtime/ops/addmm/addmm_tiled_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Amax](./backends-webgpu-runtime-ops-amax.md) | 1 | `backends/webgpu/runtime/ops/amax/Reduce.cpp` … `backends/webgpu/runtime/ops/amax/Reduce.cpp` |
| [Backends / Webgpu / Runtime / Ops / Amin](./backends-webgpu-runtime-ops-amin.md) | 1 | `backends/webgpu/runtime/ops/amin/Reduce.cpp` … `backends/webgpu/runtime/ops/amin/Reduce.cpp` |
| [Backends / Webgpu / Runtime / Ops / Arange](./backends-webgpu-runtime-ops-arange.md) | 5 | `backends/webgpu/runtime/ops/arange/Arange.cpp` … `backends/webgpu/runtime/ops/arange/arange_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Argmax](./backends-webgpu-runtime-ops-argmax.md) | 3 | `backends/webgpu/runtime/ops/argmax/Reduce.cpp` … `backends/webgpu/runtime/ops/argmax/arg_reduce_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Avg Pool2D](./backends-webgpu-runtime-ops-avg-pool2d.md) | 3 | `backends/webgpu/runtime/ops/avg_pool2d/AvgPool2d.cpp` … `backends/webgpu/runtime/ops/avg_pool2d/avg_pool2d_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Batch Norm](./backends-webgpu-runtime-ops-batch-norm.md) | 3 | `backends/webgpu/runtime/ops/batch_norm/BatchNorm.cpp` … `backends/webgpu/runtime/ops/batch_norm/batch_norm_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Binary](./backends-webgpu-runtime-ops-binary.md) | 2 | `backends/webgpu/runtime/ops/binary/BinaryOp.cpp` … `backends/webgpu/runtime/ops/binary/BinaryOp.h` |
| [Backends / Webgpu / Runtime / Ops / Binary Op](./backends-webgpu-runtime-ops-binary-op.md) | 8 | `backends/webgpu/runtime/ops/binary_op/binary_div_wgsl.h` … `backends/webgpu/runtime/ops/binary_op/binary_sub_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Bitwise Not](./backends-webgpu-runtime-ops-bitwise-not.md) | 3 | `backends/webgpu/runtime/ops/bitwise_not/BitwiseNot.cpp` … `backends/webgpu/runtime/ops/bitwise_not/bitwise_not_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Bmm](./backends-webgpu-runtime-ops-bmm.md) | 5 | `backends/webgpu/runtime/ops/bmm/Bmm.cpp` … `backends/webgpu/runtime/ops/bmm/bmm_vec4_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Boolean Op](./backends-webgpu-runtime-ops-boolean-op.md) | 10 | `backends/webgpu/runtime/ops/boolean_op/BooleanOp.cpp` … `backends/webgpu/runtime/ops/boolean_op/logical_not_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Cat](./backends-webgpu-runtime-ops-cat.md) | 3 | `backends/webgpu/runtime/ops/cat/Cat.cpp` … `backends/webgpu/runtime/ops/cat/cat_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Choose Qparams Affine](./backends-webgpu-runtime-ops-choose-qparams-affine.md) | 3 | `backends/webgpu/runtime/ops/choose_qparams_affine/ChooseQparamsAffine.cpp` … `backends/webgpu/runtime/ops/choose_qparams_affine/choose_qparams_affine_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Compare](./backends-webgpu-runtime-ops-compare.md) | 3 | `backends/webgpu/runtime/ops/compare/Compare.cpp` … `backends/webgpu/runtime/ops/compare/compare_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Constant Pad Nd](./backends-webgpu-runtime-ops-constant-pad-nd.md) | 3 | `backends/webgpu/runtime/ops/constant_pad_nd/ConstantPadNd.cpp` … `backends/webgpu/runtime/ops/constant_pad_nd/constant_pad_nd_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Conv1D Dw](./backends-webgpu-runtime-ops-conv1d-dw.md) | 8 | `backends/webgpu/runtime/ops/conv1d_dw/Conv1dDW.cpp` … `backends/webgpu/runtime/ops/conv1d_dw/conv1d_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Conv With Clamp](./backends-webgpu-runtime-ops-conv-with-clamp.md) | 3 | `backends/webgpu/runtime/ops/conv_with_clamp/ConvWithClamp.cpp` … `backends/webgpu/runtime/ops/conv_with_clamp/conv_with_clamp_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Dequantize](./backends-webgpu-runtime-ops-dequantize.md) | 3 | `backends/webgpu/runtime/ops/dequantize/DequantizePerTensor.cpp` … `backends/webgpu/runtime/ops/dequantize/dequantize_per_tensor_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Dim Order](./backends-webgpu-runtime-ops-dim-order.md) | 1 | `backends/webgpu/runtime/ops/dim_order/DimOrder.cpp` … `backends/webgpu/runtime/ops/dim_order/DimOrder.cpp` |
| [Backends / Webgpu / Runtime / Ops / Div](./backends-webgpu-runtime-ops-div.md) | 1 | `backends/webgpu/runtime/ops/div/BinaryOp.cpp` … `backends/webgpu/runtime/ops/div/BinaryOp.cpp` |
| [Backends / Webgpu / Runtime / Ops / Embedding](./backends-webgpu-runtime-ops-embedding.md) | 3 | `backends/webgpu/runtime/ops/embedding/Embedding.cpp` … `backends/webgpu/runtime/ops/embedding/embedding_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Embedding Q4Gsw](./backends-webgpu-runtime-ops-embedding-q4gsw.md) | 3 | `backends/webgpu/runtime/ops/embedding_q4gsw/EmbeddingQ4gsw.cpp` … `backends/webgpu/runtime/ops/embedding_q4gsw/embedding_q4gsw_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Et Vk Conv2D](./backends-webgpu-runtime-ops-et-vk-conv2d.md) | 14 | `backends/webgpu/runtime/ops/et_vk_conv2d/Conv2d.cpp` … `backends/webgpu/runtime/ops/et_vk_conv2d/conv_transpose2d_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Et Vk Sdpa](./backends-webgpu-runtime-ops-et-vk-sdpa.md) | 7 | `backends/webgpu/runtime/ops/et_vk_sdpa/EtVkSdpa.cpp` … `backends/webgpu/runtime/ops/et_vk_sdpa/et_vk_sdpa_qk_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Expand Copy](./backends-webgpu-runtime-ops-expand-copy.md) | 3 | `backends/webgpu/runtime/ops/expand_copy/ExpandCopy.cpp` … `backends/webgpu/runtime/ops/expand_copy/expand_copy_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Extrema](./backends-webgpu-runtime-ops-extrema.md) | 4 | `backends/webgpu/runtime/ops/extrema/amax_wgsl.h` … `backends/webgpu/runtime/ops/extrema/extrema.yaml` |
| [Backends / Webgpu / Runtime / Ops / Fill](./backends-webgpu-runtime-ops-fill.md) | 3 | `backends/webgpu/runtime/ops/fill/Fill.cpp` … `backends/webgpu/runtime/ops/fill/fill_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Flip](./backends-webgpu-runtime-ops-flip.md) | 3 | `backends/webgpu/runtime/ops/flip/Flip.cpp` … `backends/webgpu/runtime/ops/flip/flip_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Floor Divide](./backends-webgpu-runtime-ops-floor-divide.md) | 1 | `backends/webgpu/runtime/ops/floor_divide/BinaryOp.cpp` … `backends/webgpu/runtime/ops/floor_divide/BinaryOp.cpp` |
| [Backends / Webgpu / Runtime / Ops / Fused Ce](./backends-webgpu-runtime-ops-fused-ce.md) | 3 | `backends/webgpu/runtime/ops/fused_ce/FusedCe.cpp` … `backends/webgpu/runtime/ops/fused_ce/fused_ce_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Gather](./backends-webgpu-runtime-ops-gather.md) | 3 | `backends/webgpu/runtime/ops/gather/Gather.cpp` … `backends/webgpu/runtime/ops/gather/gather_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Gelu](./backends-webgpu-runtime-ops-gelu.md) | 3 | `backends/webgpu/runtime/ops/gelu/Gelu.cpp` … `backends/webgpu/runtime/ops/gelu/gelu_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Grid Priors](./backends-webgpu-runtime-ops-grid-priors.md) | 3 | `backends/webgpu/runtime/ops/grid_priors/GridPriors.cpp` … `backends/webgpu/runtime/ops/grid_priors/grid_priors_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Grid Sampler 2D](./backends-webgpu-runtime-ops-grid-sampler-2d.md) | 3 | `backends/webgpu/runtime/ops/grid_sampler_2d/GridSampler2d.cpp` … `backends/webgpu/runtime/ops/grid_sampler_2d/grid_sampler_2d_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Index](./backends-webgpu-runtime-ops-index.md) | 3 | `backends/webgpu/runtime/ops/index/Index.cpp` … `backends/webgpu/runtime/ops/index/index_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Index Select](./backends-webgpu-runtime-ops-index-select.md) | 3 | `backends/webgpu/runtime/ops/index_select/IndexSelect.cpp` … `backends/webgpu/runtime/ops/index_select/index_select_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Layer Norm](./backends-webgpu-runtime-ops-layer-norm.md) | 3 | `backends/webgpu/runtime/ops/layer_norm/NativeLayerNorm.cpp` … `backends/webgpu/runtime/ops/layer_norm/native_layer_norm_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Leaky Relu](./backends-webgpu-runtime-ops-leaky-relu.md) | 3 | `backends/webgpu/runtime/ops/leaky_relu/LeakyRelu.cpp` … `backends/webgpu/runtime/ops/leaky_relu/leaky_relu_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Linear](./backends-webgpu-runtime-ops-linear.md) | 5 | `backends/webgpu/runtime/ops/linear/Linear.cpp` … `backends/webgpu/runtime/ops/linear/linear_vec4_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Linear Dq8Ca Q4Gsw](./backends-webgpu-runtime-ops-linear-dq8ca-q4gsw.md) | 3 | `backends/webgpu/runtime/ops/linear_dq8ca_q4gsw/LinearDq8caQ4gsw.cpp` … `backends/webgpu/runtime/ops/linear_dq8ca_q4gsw/linear_dq8ca_q4gsw_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Linear Q8Ta Q8Csw](./backends-webgpu-runtime-ops-linear-q8ta-q8csw.md) | 3 | `backends/webgpu/runtime/ops/linear_q8ta_q8csw/LinearQ8taQ8csw.cpp` … `backends/webgpu/runtime/ops/linear_q8ta_q8csw/linear_q8ta_q8csw_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Linear Qcs4W](./backends-webgpu-runtime-ops-linear-qcs4w.md) | 3 | `backends/webgpu/runtime/ops/linear_qcs4w/QuantizedLinearQcs4w.cpp` … `backends/webgpu/runtime/ops/linear_qcs4w/qcs4w_linear_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Log Softmax](./backends-webgpu-runtime-ops-log-softmax.md) | 1 | `backends/webgpu/runtime/ops/log_softmax/LogSoftmax.cpp` … `backends/webgpu/runtime/ops/log_softmax/LogSoftmax.cpp` |
| [Backends / Webgpu / Runtime / Ops / Logical And](./backends-webgpu-runtime-ops-logical-and.md) | 1 | `backends/webgpu/runtime/ops/logical_and/LogicalAnd.cpp` … `backends/webgpu/runtime/ops/logical_and/LogicalAnd.cpp` |
| [Backends / Webgpu / Runtime / Ops / Logical Binary](./backends-webgpu-runtime-ops-logical-binary.md) | 4 | `backends/webgpu/runtime/ops/logical_binary/logical_and_wgsl.h` … `backends/webgpu/runtime/ops/logical_binary/logical_or_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Logical Or](./backends-webgpu-runtime-ops-logical-or.md) | 1 | `backends/webgpu/runtime/ops/logical_or/LogicalOr.cpp` … `backends/webgpu/runtime/ops/logical_or/LogicalOr.cpp` |
| [Backends / Webgpu / Runtime / Ops / Max Pool2D](./backends-webgpu-runtime-ops-max-pool2d.md) | 3 | `backends/webgpu/runtime/ops/max_pool2d/MaxPool2d.cpp` … `backends/webgpu/runtime/ops/max_pool2d/max_pool2d_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Minimum](./backends-webgpu-runtime-ops-minimum.md) | 1 | `backends/webgpu/runtime/ops/minimum/BinaryOp.cpp` … `backends/webgpu/runtime/ops/minimum/BinaryOp.cpp` |
| [Backends / Webgpu / Runtime / Ops / Mm](./backends-webgpu-runtime-ops-mm.md) | 7 | `backends/webgpu/runtime/ops/mm/Mm.cpp` … `backends/webgpu/runtime/ops/mm/mm_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Mul](./backends-webgpu-runtime-ops-mul.md) | 4 | `backends/webgpu/runtime/ops/mul/BinaryOp.cpp` … `backends/webgpu/runtime/ops/mul/silu_mul_fused_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Native Group Norm](./backends-webgpu-runtime-ops-native-group-norm.md) | 5 | `backends/webgpu/runtime/ops/native_group_norm/GroupNorm.cpp` … `backends/webgpu/runtime/ops/native_group_norm/group_norm_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Permute](./backends-webgpu-runtime-ops-permute.md) | 3 | `backends/webgpu/runtime/ops/permute/Permute.cpp` … `backends/webgpu/runtime/ops/permute/permute_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Pixel Shuffle](./backends-webgpu-runtime-ops-pixel-shuffle.md) | 3 | `backends/webgpu/runtime/ops/pixel_shuffle/PixelShuffle.cpp` … `backends/webgpu/runtime/ops/pixel_shuffle/pixel_shuffle_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Pow](./backends-webgpu-runtime-ops-pow.md) | 1 | `backends/webgpu/runtime/ops/pow/BinaryOp.cpp` … `backends/webgpu/runtime/ops/pow/BinaryOp.cpp` |
| [Backends / Webgpu / Runtime / Ops / Prepack](./backends-webgpu-runtime-ops-prepack.md) | 1 | `backends/webgpu/runtime/ops/prepack/Prepack.cpp` … `backends/webgpu/runtime/ops/prepack/Prepack.cpp` |
| [Backends / Webgpu / Runtime / Ops / Q8Ta Add](./backends-webgpu-runtime-ops-q8ta-add.md) | 3 | `backends/webgpu/runtime/ops/q8ta_add/Q8taAdd.cpp` … `backends/webgpu/runtime/ops/q8ta_add/q8ta_add_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Q8Ta Conv2D](./backends-webgpu-runtime-ops-q8ta-conv2d.md) | 3 | `backends/webgpu/runtime/ops/q8ta_conv2d/Q8taConv2d.cpp` … `backends/webgpu/runtime/ops/q8ta_conv2d/q8ta_conv2d_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Q8Ta Conv2D Dw](./backends-webgpu-runtime-ops-q8ta-conv2d-dw.md) | 3 | `backends/webgpu/runtime/ops/q8ta_conv2d_dw/Q8taConv2dDw.cpp` … `backends/webgpu/runtime/ops/q8ta_conv2d_dw/q8ta_conv2d_dw_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Q8Ta Conv2D Pw](./backends-webgpu-runtime-ops-q8ta-conv2d-pw.md) | 3 | `backends/webgpu/runtime/ops/q8ta_conv2d_pw/Q8taConv2dPw.cpp` … `backends/webgpu/runtime/ops/q8ta_conv2d_pw/q8ta_conv2d_pw_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Q8Ta Conv2D Transposed](./backends-webgpu-runtime-ops-q8ta-conv2d-transposed.md) | 3 | `backends/webgpu/runtime/ops/q8ta_conv2d_transposed/Q8taConv2dTransposed.cpp` … `backends/webgpu/runtime/ops/q8ta_conv2d_transposed/q8ta_conv2d_transposed_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Q8Ta Linear](./backends-webgpu-runtime-ops-q8ta-linear.md) | 3 | `backends/webgpu/runtime/ops/q8ta_linear/Q8taLinear.cpp` … `backends/webgpu/runtime/ops/q8ta_linear/q8ta_linear_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Q8Ta Pixel Shuffle](./backends-webgpu-runtime-ops-q8ta-pixel-shuffle.md) | 3 | `backends/webgpu/runtime/ops/q8ta_pixel_shuffle/Q8taPixelShuffle.cpp` … `backends/webgpu/runtime/ops/q8ta_pixel_shuffle/q8ta_pixel_shuffle_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Q8Ta Relu](./backends-webgpu-runtime-ops-q8ta-relu.md) | 3 | `backends/webgpu/runtime/ops/q8ta_relu/Q8taRelu.cpp` … `backends/webgpu/runtime/ops/q8ta_relu/q8ta_relu_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Quantize](./backends-webgpu-runtime-ops-quantize.md) | 3 | `backends/webgpu/runtime/ops/quantize/QuantizePerTensor.cpp` … `backends/webgpu/runtime/ops/quantize/quantize_per_tensor_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Quantized Linear](./backends-webgpu-runtime-ops-quantized-linear.md) | 25 | `backends/webgpu/runtime/ops/quantized_linear/LinearDw.cpp` … `backends/webgpu/runtime/ops/quantized_linear/q4gsw_steel_bk64_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Reduce](./backends-webgpu-runtime-ops-reduce.md) | 3 | `backends/webgpu/runtime/ops/reduce/Reduce.cpp` … `backends/webgpu/runtime/ops/reduce/reduce_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Relu](./backends-webgpu-runtime-ops-relu.md) | 2 | `backends/webgpu/runtime/ops/relu/relu.wgsl` … `backends/webgpu/runtime/ops/relu/relu_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Repeat](./backends-webgpu-runtime-ops-repeat.md) | 3 | `backends/webgpu/runtime/ops/repeat/Repeat.cpp` … `backends/webgpu/runtime/ops/repeat/repeat_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Rms Norm](./backends-webgpu-runtime-ops-rms-norm.md) | 5 | `backends/webgpu/runtime/ops/rms_norm/RmsNorm.cpp` … `backends/webgpu/runtime/ops/rms_norm/rms_norm_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Rope](./backends-webgpu-runtime-ops-rope.md) | 8 | `backends/webgpu/runtime/ops/rope/RotaryEmbedding.cpp` … `backends/webgpu/runtime/ops/rope/rotary_embedding_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Sdpa](./backends-webgpu-runtime-ops-sdpa.md) | 17 | `backends/webgpu/runtime/ops/sdpa/Sdpa.cpp` … `backends/webgpu/runtime/ops/sdpa/streaming_attention_qwen3_q32_k16_causal_bound_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Sdpa Fd Decode](./backends-webgpu-runtime-ops-sdpa-fd-decode.md) | 8 | `backends/webgpu/runtime/ops/sdpa_fd_decode/SdpaFdDecode.cpp` … `backends/webgpu/runtime/ops/sdpa_fd_decode/sdpa_fd_split_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Select](./backends-webgpu-runtime-ops-select.md) | 3 | `backends/webgpu/runtime/ops/select/Select.cpp` … `backends/webgpu/runtime/ops/select/select_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Select As Symint](./backends-webgpu-runtime-ops-select-as-symint.md) | 1 | `backends/webgpu/runtime/ops/select_as_symint/SelectAsSymint.cpp` … `backends/webgpu/runtime/ops/select_as_symint/SelectAsSymint.cpp` |
| [Backends / Webgpu / Runtime / Ops / Sigmoid](./backends-webgpu-runtime-ops-sigmoid.md) | 3 | `backends/webgpu/runtime/ops/sigmoid/UnaryOp.cpp` … `backends/webgpu/runtime/ops/sigmoid/sigmoid_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Slice](./backends-webgpu-runtime-ops-slice.md) | 3 | `backends/webgpu/runtime/ops/slice/Slice.cpp` … `backends/webgpu/runtime/ops/slice/slice_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Softmax](./backends-webgpu-runtime-ops-softmax.md) | 5 | `backends/webgpu/runtime/ops/softmax/Softmax.cpp` … `backends/webgpu/runtime/ops/softmax/softmax_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Split With Sizes](./backends-webgpu-runtime-ops-split-with-sizes.md) | 1 | `backends/webgpu/runtime/ops/split_with_sizes/SplitWithSizes.cpp` … `backends/webgpu/runtime/ops/split_with_sizes/SplitWithSizes.cpp` |
| [Backends / Webgpu / Runtime / Ops / Squeeze](./backends-webgpu-runtime-ops-squeeze.md) | 1 | `backends/webgpu/runtime/ops/squeeze/Squeeze.cpp` … `backends/webgpu/runtime/ops/squeeze/Squeeze.cpp` |
| [Backends / Webgpu / Runtime / Ops / Sub](./backends-webgpu-runtime-ops-sub.md) | 1 | `backends/webgpu/runtime/ops/sub/BinaryOp.cpp` … `backends/webgpu/runtime/ops/sub/BinaryOp.cpp` |
| [Backends / Webgpu / Runtime / Ops / To Copy](./backends-webgpu-runtime-ops-to-copy.md) | 8 | `backends/webgpu/runtime/ops/to_copy/ToCopy.cpp` … `backends/webgpu/runtime/ops/to_copy/to_copy_int_to_float_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Unary](./backends-webgpu-runtime-ops-unary.md) | 26 | `backends/webgpu/runtime/ops/unary/Activations.cpp` … `backends/webgpu/runtime/ops/unary/unary.yaml` |
| [Backends / Webgpu / Runtime / Ops / Unsqueeze](./backends-webgpu-runtime-ops-unsqueeze.md) | 1 | `backends/webgpu/runtime/ops/unsqueeze/Unsqueeze.cpp` … `backends/webgpu/runtime/ops/unsqueeze/Unsqueeze.cpp` |
| [Backends / Webgpu / Runtime / Ops / Update Cache](./backends-webgpu-runtime-ops-update-cache.md) | 5 | `backends/webgpu/runtime/ops/update_cache/UpdateCache.cpp` … `backends/webgpu/runtime/ops/update_cache/update_cache_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Upsample Bilinear2D](./backends-webgpu-runtime-ops-upsample-bilinear2d.md) | 3 | `backends/webgpu/runtime/ops/upsample_bilinear2d/UpsampleBilinear2d.cpp` … `backends/webgpu/runtime/ops/upsample_bilinear2d/upsample_bilinear2d_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / Upsample Nearest2D](./backends-webgpu-runtime-ops-upsample-nearest2d.md) | 3 | `backends/webgpu/runtime/ops/upsample_nearest2d/UpsampleNearest2d.cpp` … `backends/webgpu/runtime/ops/upsample_nearest2d/upsample_nearest2d_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops / View Copy](./backends-webgpu-runtime-ops-view-copy.md) | 2 | `backends/webgpu/runtime/ops/view_copy/ViewCopy.cpp` … `backends/webgpu/runtime/ops/view_copy/view_copy.h` |
| [Backends / Webgpu / Runtime / Ops / Where](./backends-webgpu-runtime-ops-where.md) | 3 | `backends/webgpu/runtime/ops/where/Where.cpp` … `backends/webgpu/runtime/ops/where/where_wgsl.h` |
| [Backends / Webgpu / Runtime / Ops Direct Files](./backends-webgpu-runtime-ops-direct-files.md) | 3 | `backends/webgpu/runtime/ops/OperatorRegistry.cpp` … `backends/webgpu/runtime/ops/TensorMeta.h` |
| [Backends / Webgpu / Runtime / Passes](./backends-webgpu-runtime-passes.md) | 2 | `backends/webgpu/runtime/passes/QkvBk64.cpp` … `backends/webgpu/runtime/passes/QkvBk64.h` |
| [Backends / Webgpu / Runtime Direct Files](./backends-webgpu-runtime-direct-files.md) | 17 | `backends/webgpu/runtime/WebGPUBackend.cpp` … `backends/webgpu/runtime/WebGPUUtils.h` |
| [Backends / Webgpu / Scripts](./backends-webgpu-scripts.md) | 2 | `backends/webgpu/scripts/gen_wgsl_headers.py` … `backends/webgpu/scripts/test_webgpu_native_ci.sh` |
| [Backends / Webgpu / Test](./backends-webgpu-test.md) | 126 | `backends/webgpu/test/BUCK` … `backends/webgpu/test/tester.py` |
| [Backends / Webgpu Direct Files](./backends-webgpu-direct-files.md) | 4 | `backends/webgpu/CMakeLists.txt` … `backends/webgpu/__init__.py` |
| [Backends / Xnnpack /  Passes](./backends-xnnpack-passes.md) | 22 | `backends/xnnpack/_passes/BUCK` … `backends/xnnpack/_passes/xnnpack_pass.py` |
| [Backends / Xnnpack / Cmake](./backends-xnnpack-cmake.md) | 1 | `backends/xnnpack/cmake/Dependencies.cmake` … `backends/xnnpack/cmake/Dependencies.cmake` |
| [Backends / Xnnpack / Operators](./backends-xnnpack-operators.md) | 56 | `backends/xnnpack/operators/BUCK` … `backends/xnnpack/operators/quant_params.py` |
| [Backends / Xnnpack / Partition](./backends-xnnpack-partition.md) | 11 | `backends/xnnpack/partition/BUCK` … `backends/xnnpack/partition/xnnpack_partitioner.py` |
| [Backends / Xnnpack / Quantizer](./backends-xnnpack-quantizer.md) | 3 | `backends/xnnpack/quantizer/BUCK` … `backends/xnnpack/quantizer/xnnpack_quantizer_utils.py` |
| [Backends / Xnnpack / Recipes](./backends-xnnpack-recipes.md) | 4 | `backends/xnnpack/recipes/BUCK` … `backends/xnnpack/recipes/xnnpack_recipe_types.py` |
| [Backends / Xnnpack / Runtime](./backends-xnnpack-runtime.md) | 22 | `backends/xnnpack/runtime/XNNCompiler.cpp` … `backends/xnnpack/runtime/utils/utils.h` |
| [Backends / Xnnpack / Serialization](./backends-xnnpack-serialization.md) | 6 | `backends/xnnpack/serialization/BUCK` … `backends/xnnpack/serialization/xnnpack_graph_serialize.py` |
| [Backends / Xnnpack / Test](./backends-xnnpack-test.md) | 108 | `backends/xnnpack/test/BUCK` … `backends/xnnpack/test/tester/tester.py` |
| [Backends / Xnnpack / Third Party](./backends-xnnpack-third-party.md) | 49 | `backends/xnnpack/third-party/FP16` … `backends/xnnpack/third-party/xnnpack_src_defs.bzl` |
| [Backends / Xnnpack / Utils](./backends-xnnpack-utils.md) | 6 | `backends/xnnpack/utils/BUCK` … `backends/xnnpack/utils/xnnpack_constants.py` |
| [Backends / Xnnpack Direct Files](./backends-xnnpack-direct-files.md) | 7 | `backends/xnnpack/BUCK` … `backends/xnnpack/xnnpack_preprocess.py` |
| [Backends Direct Files](./backends-direct-files.md) | 2 | `backends/__init__.py` … `backends/backends.bzl` |
| [Codegen](./codegen.md) | 53 | `codegen/BUCK` … `codegen/tools/yaml_util.py` |
| [Configurations](./configurations.md) | 3 | `configurations/BUCK` … `configurations/targets.bzl` |
| [Data](./data.md) | 1 | `data/bin/README.md` … `data/bin/README.md` |
| [Desktop](./desktop.md) | 1 | `desktop/README.md` … `desktop/README.md` |
| [Devtools](./devtools.md) | 152 | `devtools/BUCK` … `devtools/visualization/visualization_utils_test.py` |
| [Docs / Source /  Static](./docs-source-static.md) | 96 | `docs/source/_static/example.py` … `docs/source/_static/navbar.css` |
| [Docs / Source / Archive](./docs-source-archive.md) | 1 | `docs/source/archive/backends-cadence-legacy.md` … `docs/source/archive/backends-cadence-legacy.md` |
| [Docs / Source / Backends](./docs-source-backends.md) | 92 | `docs/source/backends/arm-cortex-m/arm-cortex-m-overview.md` … `docs/source/backends/xnnpack/xnnpack-troubleshooting.md` |
| [Docs / Source / Llm](./docs-source-llm.md) | 11 | `docs/source/llm/build-run-llama3-qualcomm-ai-engine-direct-backend.md` … `docs/source/llm/working-with-llms.md` |
| [Docs / Source / Tutorials Source](./docs-source-tutorials-source.md) | 6 | `docs/source/tutorials_source/README.txt` … `docs/source/tutorials_source/template_tutorial.py` |
| [Docs / Source Direct Files](./docs-source-direct-files.md) | 135 | `docs/source/Doxyfile` … `docs/source/zephyr_alif_tutorial.md` |
| [Docs Direct Files](./docs-direct-files.md) | 3 | `docs/.gitignore` … `docs/README.md` |
| [Examples / Apple](./examples-apple.md) | 28 | `examples/apple/coreml/.gitignore` … `examples/apple/coreml/scripts/test_coreml_compute_plan.py` |
| [Examples / Arduino](./examples-arduino.md) | 30 | `examples/arduino/.gitignore` … `examples/arduino/verify_models.py` |
| [Examples / Arm](./examples-arm.md) | 166 | `examples/arm/QAT_example/README.md` … `examples/arm/visualize.py` |
| [Examples / Cadence](./examples-cadence.md) | 15 | `examples/cadence/CMakeLists.txt` … `examples/cadence/operators/test_requantize_op.py` |
| [Examples / Cuda](./examples-cuda.md) | 4 | `examples/cuda/README.md` … `examples/cuda/scripts/export_amd_pointwise.py` |
| [Examples / Demo Apps](./examples-demo-apps.md) | 46 | `examples/demo-apps/react-native/rnllama/.gitignore` … `examples/demo-apps/react-native/rnllama/yarn.lock` |
| [Examples / Devtools](./examples-devtools.md) | 12 | `examples/devtools/CMakeLists.txt` … `examples/devtools/test_example_runner.sh` |
| [Examples / Espressif](./examples-espressif.md) | 79 | `examples/espressif/.gitignore` … `examples/espressif/test_version_stamp.sh` |
| [Examples / Export](./examples-export.md) | 7 | `examples/export/qat_pipeline_split/1_prepare.py` … `examples/export/qat_pipeline_split/run.sh` |
| [Examples / Llm Manual](./examples-llm-manual.md) | 6 | `examples/llm_manual/CMakeLists.txt` … `examples/llm_manual/main.cpp` |
| [Examples / Llm Pte Finetuning](./examples-llm-pte-finetuning.md) | 12 | `examples/llm_pte_finetuning/BUCK` … `examples/llm_pte_finetuning/training_lib.py` |
| [Examples / Llm Server](./examples-llm-server.md) | 80 | `examples/llm_server/README.md` … `examples/llm_server/spec/batching.md` |
| [Examples / Mediatek](./examples-mediatek.md) | 137 | `examples/mediatek/CMakeLists.txt` … `examples/mediatek/shell_scripts/export_whisper.sh` |
| [Examples / Models / Codegen](./examples-models-codegen.md) | 4 | `examples/models/codegen/BUCK` … `examples/models/codegen/convert_weight.py` |
| [Examples / Models / Deeplab V3](./examples-models-deeplab-v3.md) | 3 | `examples/models/deeplab_v3/BUCK` … `examples/models/deeplab_v3/model.py` |
| [Examples / Models / Deepseek R1 Distill Llama 8B](./examples-models-deepseek-r1-distill-llama-8b.md) | 2 | `examples/models/deepseek-r1-distill-llama-8B/README.md` … `examples/models/deepseek-r1-distill-llama-8B/config/deepseek_xnnpack_q8da4w.yaml` |
| [Examples / Models / Deit Tiny](./examples-models-deit-tiny.md) | 2 | `examples/models/deit_tiny/__init__.py` … `examples/models/deit_tiny/model.py` |
| [Examples / Models / Dinov2](./examples-models-dinov2.md) | 8 | `examples/models/dinov2/CMakeLists.txt` … `examples/models/dinov2/main.cpp` |
| [Examples / Models / Edsr](./examples-models-edsr.md) | 3 | `examples/models/edsr/BUCK` … `examples/models/edsr/model.py` |
| [Examples / Models / Efficient Sam](./examples-models-efficient-sam.md) | 10 | `examples/models/efficient_sam/README.md` … `examples/models/efficient_sam/model.py` |
| [Examples / Models / Emformer Rnnt](./examples-models-emformer-rnnt.md) | 3 | `examples/models/emformer_rnnt/BUCK` … `examples/models/emformer_rnnt/model.py` |
| [Examples / Models / Gemma](./examples-models-gemma.md) | 4 | `examples/models/gemma/BUCK` … `examples/models/gemma/convert_weights.py` |
| [Examples / Models / Gemma2](./examples-models-gemma2.md) | 4 | `examples/models/gemma2/BUCK` … `examples/models/gemma2/convert_weights.py` |
| [Examples / Models / Gemma3](./examples-models-gemma3.md) | 9 | `examples/models/gemma3/BUCK` … `examples/models/gemma3/targets.bzl` |
| [Examples / Models / Gemma4](./examples-models-gemma4.md) | 31 | `examples/models/gemma4/BUCK` … `examples/models/gemma4/text_decoder/gemma4_transformer.py` |
| [Examples / Models / Gemma4 31B](./examples-models-gemma4-31b.md) | 35 | `examples/models/gemma4_31b/BUCK` … `examples/models/gemma4_31b/tests/test_recipe.py` |
| [Examples / Models / Glm](./examples-models-glm.md) | 4 | `examples/models/glm/BUCK` … `examples/models/glm/convert_weights.py` |
| [Examples / Models / Granite](./examples-models-granite.md) | 4 | `examples/models/granite/BUCK` … `examples/models/granite/convert_weights.py` |
| [Examples / Models / Granite Speech](./examples-models-granite-speech.md) | 4 | `examples/models/granite_speech/BUCK` … `examples/models/granite_speech/convert_weights.py` |
| [Examples / Models / Inception V3](./examples-models-inception-v3.md) | 3 | `examples/models/inception_v3/BUCK` … `examples/models/inception_v3/model.py` |
| [Examples / Models / Inception V4](./examples-models-inception-v4.md) | 3 | `examples/models/inception_v4/BUCK` … `examples/models/inception_v4/model.py` |
| [Examples / Models / Internvl3](./examples-models-internvl3.md) | 4 | `examples/models/internvl3/1b_config.json` … `examples/models/internvl3/convert_weights.py` |
| [Examples / Models / Lfm2](./examples-models-lfm2.md) | 15 | `examples/models/lfm2/BUCK` … `examples/models/lfm2/test_lfm2_5_mlx.py` |
| [Examples / Models / Llama](./examples-models-llama.md) | 107 | `examples/models/llama/Android3_2_1B_bf16.gif` … `examples/models/llama/tokenizer/tiktoken.py` |
| [Examples / Models / Llama2](./examples-models-llama2.md) | 1 | `examples/models/llama2/README.md` … `examples/models/llama2/README.md` |
| [Examples / Models / Llama3](./examples-models-llama3.md) | 1 | `examples/models/llama3/README.md` … `examples/models/llama3/README.md` |
| [Examples / Models / Llama3 2 Vision](./examples-models-llama3-2-vision.md) | 29 | `examples/models/llama3_2_vision/BUCK` … `examples/models/llama3_2_vision/vision_encoder/test/test_vision_encoder.py` |
| [Examples / Models / Llava](./examples-models-llava.md) | 13 | `examples/models/llava/BUCK` … `examples/models/llava/test/test_pte.py` |
| [Examples / Models / Lstm](./examples-models-lstm.md) | 2 | `examples/models/lstm/__init__.py` … `examples/models/lstm/model.py` |
| [Examples / Models / Mlperf Tiny](./examples-models-mlperf-tiny.md) | 7 | `examples/models/mlperf_tiny/BUCK` … `examples/models/mlperf_tiny/streaming_wakeword.py` |
| [Examples / Models / Mobilebert](./examples-models-mobilebert.md) | 3 | `examples/models/mobilebert/BUCK` … `examples/models/mobilebert/model.py` |
| [Examples / Models / Mobilenet V2](./examples-models-mobilenet-v2.md) | 3 | `examples/models/mobilenet_v2/BUCK` … `examples/models/mobilenet_v2/model.py` |
| [Examples / Models / Mobilenet V3](./examples-models-mobilenet-v3.md) | 3 | `examples/models/mobilenet_v3/BUCK` … `examples/models/mobilenet_v3/model.py` |
| [Examples / Models / Moshi](./examples-models-moshi.md) | 3 | `examples/models/moshi/mimi/BUCK` … `examples/models/moshi/mimi/test_mimi.py` |
| [Examples / Models / Muse Glimmer](./examples-models-muse-glimmer.md) | 117 | `examples/models/muse-glimmer/.gitignore` … `examples/models/muse-glimmer/vision/preprocess.h` |
| [Examples / Models / Nemotron3 Diarization](./examples-models-nemotron3-diarization.md) | 8 | `examples/models/nemotron3_diarization/CMakeLists.txt` … `examples/models/nemotron3_diarization/runner.h` |
| [Examples / Models / Parakeet](./examples-models-parakeet.md) | 18 | `examples/models/parakeet/CMakeLists.txt` … `examples/models/parakeet/types.h` |
| [Examples / Models / Phi 3 Mini](./examples-models-phi-3-mini.md) | 6 | `examples/models/phi-3-mini/BUCK` … `examples/models/phi-3-mini/main.cpp` |
| [Examples / Models / Phi 3 Mini Lora](./examples-models-phi-3-mini-lora.md) | 4 | `examples/models/phi-3-mini-lora/BUCK` … `examples/models/phi-3-mini-lora/install_requirements.sh` |
| [Examples / Models / Phi 4 Mini](./examples-models-phi-4-mini.md) | 7 | `examples/models/phi_4_mini/BUCK` … `examples/models/phi_4_mini/targets.bzl` |
| [Examples / Models / Phonon](./examples-models-phonon.md) | 15 | `examples/models/phonon/CMakeLists.txt` … `examples/models/phonon/tests/test_phonon.py` |
| [Examples / Models / Pocket Tts](./examples-models-pocket-tts.md) | 6 | `examples/models/pocket_tts/NOTICE` … `examples/models/pocket_tts/tests/test_pocket_tts.py` |
| [Examples / Models / Qwen2 5](./examples-models-qwen2-5.md) | 10 | `examples/models/qwen2_5/BUCK` … `examples/models/qwen2_5/targets.bzl` |
| [Examples / Models / Qwen3](./examples-models-qwen3.md) | 11 | `examples/models/qwen3/BUCK` … `examples/models/qwen3/targets.bzl` |
| [Examples / Models / Qwen3 5](./examples-models-qwen3-5.md) | 10 | `examples/models/qwen3_5/BUCK` … `examples/models/qwen3_5/tests/test_convert_weights.py` |
| [Examples / Models / Qwen3 5 Moe](./examples-models-qwen3-5-moe.md) | 25 | `examples/models/qwen3_5_moe/CMakeLists.txt` … `examples/models/qwen3_5_moe/test_turboquant.py` |
| [Examples / Models / Resnet](./examples-models-resnet.md) | 4 | `examples/models/resnet/BUCK` … `examples/models/resnet/targets.bzl` |
| [Examples / Models / Silero Vad](./examples-models-silero-vad.md) | 7 | `examples/models/silero_vad/CMakeLists.txt` … `examples/models/silero_vad/stream_main.cpp` |
| [Examples / Models / Smollm2](./examples-models-smollm2.md) | 5 | `examples/models/smollm2/135M_config.json` … `examples/models/smollm2/convert_weights.py` |
| [Examples / Models / Smollm3](./examples-models-smollm3.md) | 4 | `examples/models/smollm3/3b_config.json` … `examples/models/smollm3/convert_weights.py` |
| [Examples / Models / Smolvlm](./examples-models-smolvlm.md) | 4 | `examples/models/smolvlm/500M_config.json` … `examples/models/smolvlm/convert_weights.py` |
| [Examples / Models / Sortformer](./examples-models-sortformer.md) | 10 | `examples/models/sortformer/CMakeLists.txt` … `examples/models/sortformer/validate_pte.py` |
| [Examples / Models / Spark X2 5](./examples-models-spark-x2-5.md) | 11 | `examples/models/spark_x2_5/BUCK` … `examples/models/spark_x2_5/test_spark_x2_5.py` |
| [Examples / Models / Stable Diffusion](./examples-models-stable-diffusion.md) | 2 | `examples/models/stable_diffusion/__init__.py` … `examples/models/stable_diffusion/model.py` |
| [Examples / Models / Stable Diffusion 3 5 Large](./examples-models-stable-diffusion-3-5-large.md) | 3 | `examples/models/stable_diffusion_3_5_large/__init__.py` … `examples/models/stable_diffusion_3_5_large/model.py` |
| [Examples / Models / Supertonic](./examples-models-supertonic.md) | 47 | `examples/models/supertonic/CMakeLists.txt` … `examples/models/supertonic/tests/test_vocoder.py` |
| [Examples / Models / Test](./examples-models-test.md) | 4 | `examples/models/test/__init__.py` … `examples/models/test/test_streaming_wakeword_export.py` |
| [Examples / Models / Torchvision Vit](./examples-models-torchvision-vit.md) | 3 | `examples/models/torchvision_vit/BUCK` … `examples/models/torchvision_vit/model.py` |
| [Examples / Models / Toy Model](./examples-models-toy-model.md) | 3 | `examples/models/toy_model/BUCK` … `examples/models/toy_model/model.py` |
| [Examples / Models / Voxtral](./examples-models-voxtral.md) | 4 | `examples/models/voxtral/CMakeLists.txt` … `examples/models/voxtral/multimodal.cpp` |
| [Examples / Models / Voxtral Realtime](./examples-models-voxtral-realtime.md) | 12 | `examples/models/voxtral_realtime/CMakeLists.txt` … `examples/models/voxtral_realtime/voxtral_realtime_runner.h` |
| [Examples / Models / Voxtral Tts](./examples-models-voxtral-tts.md) | 13 | `examples/models/voxtral_tts/CMakeLists.txt` … `examples/models/voxtral_tts/wav_writer.h` |
| [Examples / Models / Wav2Letter](./examples-models-wav2letter.md) | 3 | `examples/models/wav2letter/BUCK` … `examples/models/wav2letter/model.py` |
| [Examples / Models / Whisper](./examples-models-whisper.md) | 6 | `examples/models/whisper/CMakeLists.txt` … `examples/models/whisper/model.py` |
| [Examples / Models / Yolo12](./examples-models-yolo12.md) | 1 | `examples/models/yolo12/.gitignore` … `examples/models/yolo12/.gitignore` |
| [Examples / Models / Yolo26](./examples-models-yolo26.md) | 8 | `examples/models/yolo26/CMakeLists.txt` … `examples/models/yolo26/requirements.txt` |
| [Examples / Models Direct Files](./examples-models-direct-files.md) | 6 | `examples/models/BUCK` … `examples/models/muse_glimmer` |
| [Examples / Native](./examples-native.md) | 2 | `examples/native/vision/BUCK` … `examples/native/vision/export.py` |
| [Examples / Nxp](./examples-nxp.md) | 33 | `examples/nxp/README.md` … `examples/nxp/setup.sh` |
| [Examples / Openvino](./examples-openvino.md) | 10 | `examples/openvino/README.md` … `examples/openvino/stable_diffusion/requirements.txt` |
| [Examples / Portable](./examples-portable.md) | 19 | `examples/portable/README.md` … `examples/portable/scripts/test_demo_backend_delegation.sh` |
| [Examples / Qualcomm / Custom Op](./examples-qualcomm-custom-op.md) | 20 | `examples/qualcomm/custom_op/README.md` … `examples/qualcomm/custom_op/example_op_package_lpai/ExampleLpaiOpPackage/src/ops/ExampleCustomOp_inference.c` |
| [Examples / Qualcomm / Direct Executor Runner](./examples-qualcomm-direct-executor-runner.md) | 2 | `examples/qualcomm/direct_executor_runner/CMakeLists.txt` … `examples/qualcomm/direct_executor_runner/qnn_executor_direct_runner.cpp` |
| [Examples / Qualcomm / Executor Runner](./examples-qualcomm-executor-runner.md) | 4 | `examples/qualcomm/executor_runner/BUCK` … `examples/qualcomm/executor_runner/targets.bzl` |
| [Examples / Qualcomm / Oss Scripts](./examples-qualcomm-oss-scripts.md) | 194 | `examples/qualcomm/oss_scripts/README.md` … `examples/qualcomm/oss_scripts/whisper/whisper_model.py` |
| [Examples / Qualcomm / Qaihub Scripts](./examples-qualcomm-qaihub-scripts.md) | 21 | `examples/qualcomm/qaihub_scripts/llama/CMakeLists.txt` … `examples/qualcomm/qaihub_scripts/utils/utils.py` |
| [Examples / Qualcomm / Qnn Htp Test](./examples-qualcomm-qnn-htp-test.md) | 13 | `examples/qualcomm/qnn-htp-test/.gitignore` … `examples/qualcomm/qnn-htp-test/settings.gradle` |
| [Examples / Qualcomm / Scripts](./examples-qualcomm-scripts.md) | 12 | `examples/qualcomm/scripts/README.md` … `examples/qualcomm/scripts/wav2letter.py` |
| [Examples / Qualcomm / Util Scripts](./examples-qualcomm-util-scripts.md) | 8 | `examples/qualcomm/util_scripts/README.md` … `examples/qualcomm/util_scripts/qnn_intermediate_debugger_demo.py` |
| [Examples / Qualcomm Direct Files](./examples-qualcomm-direct-files.md) | 8 | `examples/qualcomm/BUCK` … `examples/qualcomm/utils.py` |
| [Examples / Raspberry Pi](./examples-raspberry-pi.md) | 11 | `examples/raspberry_pi/glibc_compat.c` … `examples/raspberry_pi/setup.sh` |
| [Examples / Riscv](./examples-riscv.md) | 7 | `examples/riscv/README.md` … `examples/riscv/setup.sh` |
| [Examples / Samsung](./examples-samsung.md) | 23 | `examples/samsung/CMakeLists.txt` … `examples/samsung/utils.py` |
| [Examples / Selective Build](./examples-selective-build.md) | 6 | `examples/selective_build/BUCK` … `examples/selective_build/test_selective_build.sh` |
| [Examples / Systemone](./examples-systemone.md) | 10 | `examples/systemone/README.md` … `examples/systemone/kev/model.py` |
| [Examples / Vulkan](./examples-vulkan.md) | 3 | `examples/vulkan/README.md` … `examples/vulkan/export.py` |
| [Examples / Wasm](./examples-wasm.md) | 2 | `examples/wasm/README.md` … `examples/wasm/test_build_wasm.sh` |
| [Examples / Xnnpack](./examples-xnnpack.md) | 11 | `examples/xnnpack/BUCK` … `examples/xnnpack/targets.bzl` |
| [Examples / Zephyr](./examples-zephyr.md) | 2 | `examples/zephyr/generic-no-memory.ld` … `examples/zephyr/x86_64-linux-arm-zephyr-eabi-gcc.cmake` |
| [Examples Direct Files](./examples-direct-files.md) | 2 | `examples/README.md` … `examples/__init__.py` |
| [Exir /  Serialize](./exir-serialize.md) | 71 | `exir/_serialize/BUCK` … `exir/_serialize/test/test_serialize.py` |
| [Exir / Backend](./exir-backend.md) | 49 | `exir/backend/BUCK` … `exir/backend/utils.py` |
| [Exir / Capture](./exir-capture.md) | 5 | `exir/capture/BUCK` … `exir/capture/_unlift.py` |
| [Exir / Dialects](./exir-dialects.md) | 41 | `exir/dialects/BUCK` … `exir/dialects/test/test_exir_dialect_ops.py` |
| [Exir / Emit](./exir-emit.md) | 7 | `exir/emit/BUCK` … `exir/emit/test/test_emit_constants.py` |
| [Exir / Native](./exir-native.md) | 6 | `exir/native/BUCK` … `exir/native/test/test_native.py` |
| [Exir / Operator](./exir-operator.md) | 5 | `exir/operator/BUCK` … `exir/operator/util.py` |
| [Exir / Passes](./exir-passes.md) | 45 | `exir/passes/BUCK` … `exir/passes/weights_to_outputs_pass.py` |
| [Exir / Program](./exir-program.md) | 8 | `exir/program/BUCK` … `exir/program/test/test_program.py` |
| [Exir / Serde](./exir-serde.md) | 7 | `exir/serde/BUCK` … `exir/serde/union.py` |
| [Exir / Tests](./exir-tests.md) | 44 | `exir/tests/BUCK` … `exir/tests/transformer.py` |
| [Exir / Verification](./exir-verification.md) | 8 | `exir/verification/BUCK` … `exir/verification/verifier.py` |
| [Exir Direct Files](./exir-direct-files.md) | 31 | `exir/BUCK` … `exir/wrap.py` |
| [Export](./export.md) | 33 | `export/BUCK` … `export/utils.py` |
| [Extension / Android](./extension-android.md) | 70 | `extension/android/.gitignore` … `extension/android/settings.gradle` |
| [Extension / Apple](./extension-apple.md) | 50 | `extension/apple/.clang-format` … `extension/apple/dump/ExecuTorchDump/__tests__/resources/add.pte` |
| [Extension / Asr](./extension-asr.md) | 8 | `extension/asr/runner/BUCK` … `extension/asr/runner/transducer_runner.h` |
| [Extension / Aten Util](./extension-aten-util.md) | 10 | `extension/aten_util/BUCK` … `extension/aten_util/test/targets.bzl` |
| [Extension / Audio](./extension-audio.md) | 4 | `extension/audio/BUCK` … `extension/audio/targets.bzl` |
| [Extension / Benchmark](./extension-benchmark.md) | 42 | `extension/benchmark/README.md` … `extension/benchmark/apple/Benchmark/default-ios-device-farm-appium-test-spec.yml.j2` |
| [Extension / Cuda](./extension-cuda.md) | 14 | `extension/cuda/BUCK` … `extension/cuda/test/cuda_allocator_exit.cpp` |
| [Extension / Data Loader](./extension-data-loader.md) | 22 | `extension/data_loader/BUCK` … `extension/data_loader/test/targets.bzl` |
| [Extension / Diffusers](./extension-diffusers.md) | 13 | `extension/diffusers/README.md` … `extension/diffusers/test/test_diffusers.py` |
| [Extension / Evalue Util](./extension-evalue-util.md) | 12 | `extension/evalue_util/BUCK` … `extension/evalue_util/test/targets.bzl` |
| [Extension / Export Util](./extension-export-util.md) | 3 | `extension/export_util/BUCK` … `extension/export_util/utils.py` |
| [Extension / Flat Tensor](./extension-flat-tensor.md) | 26 | `extension/flat_tensor/BUCK` … `extension/flat_tensor/test/test_serialize.py` |
| [Extension / Gguf Util](./extension-gguf-util.md) | 6 | `extension/gguf_util/README.md` … `extension/gguf_util/load_gguf.py` |
| [Extension / Image](./extension-image.md) | 23 | `extension/image/BUCK` … `extension/image/test/targets.bzl` |
| [Extension / Kernel Util](./extension-kernel-util.md) | 10 | `extension/kernel_util/BUCK` … `extension/kernel_util/type_list.h` |
| [Extension / Llm / Apple](./extension-llm-apple.md) | 14 | `extension/llm/apple/BUCK` … `extension/llm/apple/ExecuTorchLLM/__tests__/resources/IMG_0005.jpg` |
| [Extension / Llm / Batching](./extension-llm-batching.md) | 31 | `extension/llm/batching/BUCK` … `extension/llm/batching/util/session_table.h` |
| [Extension / Llm / Cache](./extension-llm-cache.md) | 20 | `extension/llm/cache/BUCK` … `extension/llm/cache/update_and_attend.py` |
| [Extension / Llm / Custom Ops](./extension-llm-custom-ops.md) | 79 | `extension/llm/custom_ops/BUCK` … `extension/llm/custom_ops/test_update_cross_attn_cache.py` |
| [Extension / Llm / Export](./extension-llm-export.md) | 36 | `extension/llm/export/BUCK` … `extension/llm/export/test_export_passes.py` |
| [Extension / Llm / Modules](./extension-llm-modules.md) | 14 | `extension/llm/modules/BUCK` … `extension/llm/modules/turboquant/kv_cache.py` |
| [Extension / Llm / Runner](./extension-llm-runner.md) | 54 | `extension/llm/runner/BUCK` … `extension/llm/runner/wav_loader.h` |
| [Extension / Llm / Sampler](./extension-llm-sampler.md) | 11 | `extension/llm/sampler/BUCK` … `extension/llm/sampler/util.h` |
| [Extension / Llm / Serving](./extension-llm-serving.md) | 18 | `extension/llm/serving/BUCK` … `extension/llm/serving/types.h` |
| [Extension / Llm Direct Files](./extension-llm-direct-files.md) | 2 | `extension/llm/README.md` … `extension/llm/tokenizers` |
| [Extension / Memory Allocator](./extension-memory-allocator.md) | 12 | `extension/memory_allocator/BUCK` … `extension/memory_allocator/test/targets.bzl` |
| [Extension / Module](./extension-module.md) | 20 | `extension/module/BUCK` … `extension/module/test/targets.bzl` |
| [Extension / Named Data Map](./extension-named-data-map.md) | 9 | `extension/named_data_map/BUCK` … `extension/named_data_map/test/targets.bzl` |
| [Extension / Parallel](./extension-parallel.md) | 3 | `extension/parallel/BUCK` … `extension/parallel/thread_parallel.h` |
| [Extension / Pybindings](./extension-pybindings.md) | 21 | `extension/pybindings/BUCK` … `extension/pybindings/test/test_pybindings_no_aten.py` |
| [Extension / Pytree](./extension-pytree.md) | 18 | `extension/pytree/BUCK` … `extension/pytree/test/test_pytree.cpp` |
| [Extension / Runner Util](./extension-runner-util.md) | 11 | `extension/runner_util/BUCK` … `extension/runner_util/test/targets.bzl` |
| [Extension / Tensor](./extension-tensor.md) | 16 | `extension/tensor/BUCK` … `extension/tensor/test/tensor_ptr_test.cpp` |
| [Extension / Testing Util](./extension-testing-util.md) | 6 | `extension/testing_util/BUCK` … `extension/testing_util/test/temp_file_test.cpp` |
| [Extension / Threadpool](./extension-threadpool.md) | 15 | `extension/threadpool/BUCK` … `extension/threadpool/threadpool_guard.h` |
| [Extension / Training](./extension-training.md) | 51 | `extension/training/BUCK` … `extension/training/test/training_loop_test.cpp` |
| [Extension / Wasm](./extension-wasm.md) | 19 | `extension/wasm/BUCK` … `extension/wasm/wasm_bindings.cpp` |
| [Frontends](./frontends.md) | 17 | `frontends/__init__.py` … `frontends/fused_quant/test/test_recipe.py` |
| [Kernels / Aten](./kernels-aten.md) | 16 | `kernels/aten/BUCK` … `kernels/aten/test/targets.bzl` |
| [Kernels / Optimized](./kernels-optimized.md) | 54 | `kernels/optimized/BUCK` … `kernels/optimized/vec/functional.h` |
| [Kernels / Portable / Cpu / Pattern](./kernels-portable-cpu-pattern.md) | 9 | `kernels/portable/cpu/pattern/BUCK` … `kernels/portable/cpu/pattern/unary_ufunc_realhbf16.cpp` |
| [Kernels / Portable / Cpu / Test](./kernels-portable-cpu-test.md) | 4 | `kernels/portable/cpu/test/BUCK` … `kernels/portable/cpu/test/vec_ops_test.cpp` |
| [Kernels / Portable / Cpu / Util](./kernels-portable-cpu-util.md) | 58 | `kernels/portable/cpu/util/BUCK` … `kernels/portable/cpu/util/vectorized_math.h` |
| [Kernels / Portable / Cpu Direct Files](./kernels-portable-cpu-direct-files.md) | 185 | `kernels/portable/cpu/BUCK` … `kernels/portable/cpu/vec_ops.h` |
| [Kernels / Portable / Test](./kernels-portable-test.md) | 14 | `kernels/portable/test/BUCK` … `kernels/portable/test/test_grid_sampler_2d_executorch.py` |
| [Kernels / Portable Direct Files](./kernels-portable-direct-files.md) | 9 | `kernels/portable/BUCK` … `kernels/portable/targets.bzl` |
| [Kernels / Prim Ops](./kernels-prim-ops.md) | 12 | `kernels/prim_ops/BUCK` … `kernels/prim_ops/test/prim_ops_test.py` |
| [Kernels / Quantized](./kernels-quantized.md) | 34 | `kernels/quantized/BUCK` … `kernels/quantized/test/test_quant_dequant_per_token.py` |
| [Kernels / Test / Custom Kernel Example](./kernels-test-custom-kernel-example.md) | 7 | `kernels/test/custom_kernel_example/BUCK` … `kernels/test/custom_kernel_example/tests.bzl` |
| [Kernels / Test File Family Binarylogicaloptest Targets](./kernels-test-family-binarylogicaloptest-targets.md) | 200 | `kernels/test/BUCK` … `kernels/test/targets.bzl` |
| [Kernels / Test File Family Test Update](./kernels-test-family-test-update.md) | 6 | `kernels/test/TestUtil.h` … `kernels/test/update_supported_feature_summary.sh` |
| [Kernels Direct Files](./kernels-direct-files.md) | 1 | `kernels/README.md` … `kernels/README.md` |
| [Profiler](./profiler.md) | 5 | `profiler/BUCK` … `profiler/test/test_profiler_e2e.py` |
| [Runtime / Backend](./runtime-backend.md) | 15 | `runtime/backend/BUCK` … `runtime/backend/test/targets.bzl` |
| [Runtime / Core](./runtime-core.md) | 151 | `runtime/core/BUCK` … `runtime/core/version.h.in` |
| [Runtime / Executor](./runtime-executor.md) | 43 | `runtime/executor/BUCK` … `runtime/executor/test/test_backend_with_delegate_mapping.cpp` |
| [Runtime / Kernel](./runtime-kernel.md) | 18 | `runtime/kernel/BUCK` … `runtime/kernel/thread_parallel_interface.h` |
| [Runtime / Platform](./runtime-platform.md) | 36 | `runtime/platform/BUCK` … `runtime/platform/types.h` |
| [Runtime / Test](./runtime-test.md) | 5 | `runtime/test/BUCK` … `runtime/test/test_runtime_xnnpack.py` |
| [Runtime Direct Files](./runtime-direct-files.md) | 4 | `runtime/BUCK` … `runtime/cuda.py` |
| [Schema](./schema.md) | 12 | `schema/BUCK` … `schema/test/test_schema.py` |
| [Scripts](./scripts.md) | 19 | `scripts/__init__.py` … `scripts/test_ios.sh` |
| [Shim Et](./shim-et.md) | 30 | `shim_et/BUCK` … `shim_et/xplat/executorch/third-party/glob_defs.bzl` |
| [Src](./src.md) | 22 | `src/README.md` … `src/executorch/util` |
| [Test](./test.md) | 38 | `test/.gitignore` … `test/utils/targets.bzl` |
| [Third Party](./third-party.md) | 20 | `third-party/CMakeLists.txt` … `third-party/pybind11` |
| [Tools](./tools.md) | 36 | `tools/__init__.py` … `tools/wheel/pip_data_bin_init.py.in` |
| [Util](./util.md) | 6 | `util/BUCK` … `util/targets.bzl` |
| [Website](./website.md) | 114 | `website/et_banner.jpg` … `website/style.css` |
| [Zephyr](./zephyr.md) | 32 | `zephyr/CMakeLists.txt` … `zephyr/samples/mv2-ethosu/src/mv2_input.h` |
| [Repository Root](./repository-root.md) | 45 | `.bandit.yaml` … `version.txt` |

## Coverage semantics

- Source, tests, examples, backend integrations, runtime, docs, CI, build files and assets all appear in the assignment.
- Generated code should be traced to its schema/generator; fixtures and model files to their producer/consumer; vendor folders and git submodules to provenance, license and update policy.
- If the clone revision changes, regenerate path ownership, source anchors and pinned upstream links together.
