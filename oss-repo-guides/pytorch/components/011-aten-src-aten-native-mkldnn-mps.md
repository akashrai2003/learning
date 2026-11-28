# Component 011: aten/src/ATen/native / mkldnn, mps

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 291 · **Common types:** `.h` 90, `.mm` 78, `.metal` 62, `.cpp` 61

## Responsibility and collaboration

ATen defines operator metadata, tensor/core behavior and backend-native execution. It depends on c10 for devices, dispatch keys, ownership and errors; torchgen/tools/autograd generate wrappers from source metadata; tests exercise cross-backend contracts.

**Exact scope:** `aten/src/ATen/native/mkldnn`, `aten/src/ATen/native/mkldnn/detail`, `aten/src/ATen/native/mkldnn/xpu`, `aten/src/ATen/native/mkldnn/xpu/detail`, `aten/src/ATen/native/mps`, `aten/src/ATen/native/mps/kernels`, `aten/src/ATen/native/mps/operations`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**ATen operator and backend flow:** For an operator or backend change, follow the operator schema/declaration into torchgen metadata and generated wrappers, then through c10 dispatcher registration and DispatchKeySet selection to the selected ATen implementation. Keep shape/meta behavior and alias/mutation contracts aligned with the backend kernel; compare CPU and device paths when both exist, then read the closest operator/backend tests. This scope participates in that route at the layer named by its exact paths and file hints.

**Scope-specific walk:** oneDNN/MKLDNN and MPS adapters map ATen operations to backend-specific implementations or kernels. Trace availability/eligibility checks and tensor conversion/layout handling before the backend call; compare fallbacks and output semantics with common native operators and MPS/MKLDNN tests.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [003](../components/003-aten-direct-files-tools.md), [005](../components/005-aten-src-aten-core-cpu.md), [009](../components/009-aten-src-aten-native-cpu-cudnn-hip-kleidiai-more.md), [033](../components/033-repository-root-torchgen.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 4](../README.md#phase-4). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`aten/src/ATen/native/mps/Copy.h` — mps_copy_()](<../../../../OSS/pytorch/aten/src/ATen/native/mps/Copy.h#L8>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/mps/Copy.h#L8)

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
| [`aten/src/ATen/native/mkldnn/BinaryOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/BinaryOps.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/Common.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/Common.h) | C/C++ source/header; notable declarations: ContextConv |
| [`aten/src/ATen/native/mkldnn/Conv.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/Conv.cpp) | C/C++ source/header; notable declarations: mkldnn |
| [`aten/src/ATen/native/mkldnn/Conv.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/Conv.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/ConvPrepack.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/ConvPrepack.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/ConvPrepack.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/ConvPrepack.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/Copy.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/Copy.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/Gelu.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/Gelu.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/IDeepRegistration.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/IDeepRegistration.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/IDeepRegistration.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/IDeepRegistration.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/Linear.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/Linear.cpp) | C/C++ source/header; notable declarations: mkl, mkldnn |
| [`aten/src/ATen/native/mkldnn/Linear.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/Linear.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/MKLDNNCommon.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/MKLDNNCommon.cpp) | C/C++ source/header; notable declarations: TORCH_API, DenseViewAccess, mkldnn |
| [`aten/src/ATen/native/mkldnn/MKLDNNCommon.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/MKLDNNCommon.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/MKLDNNConversions.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/MKLDNNConversions.cpp) | C/C++ source/header; notable declarations: mkldnn, mkl |
| [`aten/src/ATen/native/mkldnn/Matmul.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/Matmul.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/Matmul.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/Matmul.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/MkldnnTensorMath.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/MkldnnTensorMath.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/Normalization.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/Normalization.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/OpContext.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/OpContext.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/OpContext.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/OpContext.h) | C/C++ source/header; notable declarations: ConvOpContext, MkldnnConvOpContext |
| [`aten/src/ATen/native/mkldnn/Pooling.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/Pooling.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/Prelu.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/Prelu.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/RNN.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/RNN.cpp) | C/C++ source/header; notable declarations: RNNParams |
| [`aten/src/ATen/native/mkldnn/RegisterMkldnnOpContextClass.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/RegisterMkldnnOpContextClass.cpp) | C/C++ source/header; notable declarations: mkldnn, mkldnn_prepacked, mkl |
| [`aten/src/ATen/native/mkldnn/Relu.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/Relu.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/SoftMax.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/SoftMax.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/TensorFactories.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/TensorFactories.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/TensorShape.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/TensorShape.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/TensorShape.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/TensorShape.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/UnaryOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/UnaryOps.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/Utils.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/Utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/Utils.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/Utils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Attr.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Attr.h) | C/C++ source/header; notable declarations: Attr |
| [`aten/src/ATen/native/mkldnn/detail/BatchNorm.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/BatchNorm.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/BatchNorm.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/BatchNorm.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Binary.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Binary.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Binary.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Binary.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Conv.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Conv.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Conv.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Conv.h) | C/C++ source/header; notable declarations: convolution_forward_params |
| [`aten/src/ATen/native/mkldnn/detail/Deconv.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Deconv.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Deconv.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Deconv.h) | C/C++ source/header; notable declarations: deconv_forward_params |
| [`aten/src/ATen/native/mkldnn/detail/DirectCopy.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/DirectCopy.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/DirectCopy.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/DirectCopy.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Eltwise.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Eltwise.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Eltwise.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Eltwise.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/IdeepUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/IdeepUtils.h) | C/C++ source/header; notable declarations: lowp_kind, rnn_kind |
| [`aten/src/ATen/native/mkldnn/detail/InnerProduct.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/InnerProduct.cpp) | C/C++ source/header; notable declarations: inner_product_forward_params |
| [`aten/src/ATen/native/mkldnn/detail/InnerProduct.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/InnerProduct.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/LayerNorm.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/LayerNorm.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/LayerNorm.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/LayerNorm.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Lstm.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Lstm.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Lstm.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Lstm.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Matmul.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Matmul.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Matmul.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Matmul.h) | C/C++ source/header; notable declarations: matmul_forward_dyn_quant_params, matmul_forward_params |
| [`aten/src/ATen/native/mkldnn/detail/Memory.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Memory.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Pooling.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Pooling.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Pooling.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Pooling.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Prelu.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Prelu.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Prelu.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Prelu.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/PrimitiveCache.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/PrimitiveCache.h) | C/C++ source/header; notable declarations: key_t, value_t, lru_cache, node_t, computation_cache |
| [`aten/src/ATen/native/mkldnn/detail/Softmax.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Softmax.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Softmax.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Softmax.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Sum.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Sum.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/detail/Sum.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/detail/Sum.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/xpu/Attention.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/Attention.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/xpu/Blas.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/Blas.cpp) | C/C++ source/header; notable declarations: addmm_out_xpu, mm_out_xpu, bmm_out_xpu, addmm_activation_out_xpu, baddbmm_out_xpu, addmv_out_xpu, aten |
| [`aten/src/ATen/native/mkldnn/xpu/Conv.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/Conv.cpp) | C/C++ source/header; notable declarations: ConvParams, aten, mkldnn |
| [`aten/src/ATen/native/mkldnn/xpu/Conv.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/Conv.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/xpu/FusionUtils.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/FusionUtils.cpp) | C/C++ source/header; notable declarations: dnnl |
| [`aten/src/ATen/native/mkldnn/xpu/FusionUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/FusionUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/xpu/Linear.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/Linear.cpp) | C/C++ source/header; notable declarations: mkldnn |
| [`aten/src/ATen/native/mkldnn/xpu/RNN.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/RNN.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/xpu/ScaledBlas.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/ScaledBlas.cpp) | C/C++ source/header; notable declarations: _scaled_mm_xpu_v2_out |
| [`aten/src/ATen/native/mkldnn/xpu/detail/Attention.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/detail/Attention.cpp) | C/C++ source/header; notable declarations: SDPALogicalParams, TensorID, SDPABackwardLogicalParams |
| [`aten/src/ATen/native/mkldnn/xpu/detail/Attr.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/detail/Attr.h) | C/C++ source/header; notable declarations: PostOpParam, Attr |
| [`aten/src/ATen/native/mkldnn/xpu/detail/Conv.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/detail/Conv.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/xpu/detail/Deconv.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/detail/Deconv.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/xpu/detail/DnnlExt.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/detail/DnnlExt.h) | C/C++ source/header; notable declarations: hash, primitive_ext, joint_dtypes_t, trans_type_t, bias_type_t, onednn_types_mapper, matmul_primitive_cache_t |
| [`aten/src/ATen/native/mkldnn/xpu/detail/GroupedMatmul.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/detail/GroupedMatmul.cpp) | C/C++ source/header; notable declarations: GroupedGemmArgType, GroupedScaleSpec |
| [`aten/src/ATen/native/mkldnn/xpu/detail/LRUCache.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/detail/LRUCache.h) | C/C++ source/header; notable declarations: key_t, value_t, lru_cache |
| [`aten/src/ATen/native/mkldnn/xpu/detail/Matmul.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/detail/Matmul.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/xpu/detail/QConv.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/detail/QConv.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/xpu/detail/QMatmul.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/detail/QMatmul.cpp) | C/C++ source/header; notable declarations: ScaleSpec |
| [`aten/src/ATen/native/mkldnn/xpu/detail/Utils.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/detail/Utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/xpu/detail/Utils.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/detail/Utils.h) | C/C++ source/header; notable declarations: PartitionCache, BitType |
| [`aten/src/ATen/native/mkldnn/xpu/detail/WoQMatmul.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/detail/WoQMatmul.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/xpu/detail/oneDNN.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/detail/oneDNN.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/xpu/detail/oneDNNContext.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/detail/oneDNNContext.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mkldnn/xpu/detail/oneDNNContext.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/detail/oneDNNContext.h) | C/C++ source/header; notable declarations: GpuEngineManager, GpuStreamManager |
| [`aten/src/ATen/native/mkldnn/xpu/qconv.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/qconv.cpp) | C/C++ source/header; notable declarations: onednn |
| [`aten/src/ATen/native/mkldnn/xpu/qconv.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/qconv.h) | C/C++ source/header; notable declarations: QConvoneDNNXPU |
| [`aten/src/ATen/native/mkldnn/xpu/qlinear.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/qlinear.cpp) | C/C++ source/header; notable declarations: onednn |
| [`aten/src/ATen/native/mkldnn/xpu/qlinear.h`](../../../../OSS/pytorch/aten/src/ATen/native/mkldnn/xpu/qlinear.h) | C/C++ source/header; notable declarations: QLinearOnednnXPU |
| [`aten/src/ATen/native/mps/Copy.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/Copy.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/MPSGraphSequoiaOps.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/MPSGraphSequoiaOps.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/MetalShaderLibrary.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/MetalShaderLibrary.h) | C/C++ source/header; notable declarations: Tensor, TensorBase, TensorIteratorBase, has_size_type, MetalKernelFunction, MetalShaderLibrary, DynamicMetalShaderLibrary, PrecompiledMetalShaderLibrary |
| [`aten/src/ATen/native/mps/OperationUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/OperationUtils.h) | C/C++ source/header; notable declarations: MPSScalar, Placeholder, MPSCachedKernel, MPSCachedGraph, MPSUnaryCachedGraph, MPSUnaryGradCachedGraph, MPSBinaryCachedGraph, MPSBinaryGradCachedGraph |
| [`aten/src/ATen/native/mps/OperationUtils.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/OperationUtils.mm) | Objective-C++/Metal source/header; notable declarations: MPSGraphCacheCallback, BundledShaderLibrary |
| [`aten/src/ATen/native/mps/TensorFactory.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mps/TensorFactory.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/TensorFactory.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/TensorFactory.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/Activation.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Activation.h) | C/C++ source/header; notable declarations: ELUParams, ELUBackwardParams, SoftplusParams, HardtanhParams, ThresholdParams |
| [`aten/src/ATen/native/mps/kernels/ActivationKernel.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/ActivationKernel.metal) | Objective-C++/Metal source/header; notable declarations: hardshrink_functor, softshrink_functor, shrink_backward_functor, hardsigmoid_functor, hardsigmoid_backward_functor, hardswish_functor, hardswish_backward… |
| [`aten/src/ATen/native/mps/kernels/Amp.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Amp.metal) | Objective-C++/Metal source/header; notable declarations: AmpNonFiniteCheckAndUnscaleArgs, MetadataArguments |
| [`aten/src/ATen/native/mps/kernels/Assert.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Assert.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/Attention.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Attention.h) | C/C++ source/header; notable declarations: PrefillAttnParams, PrefillAttnMaskParams |
| [`aten/src/ATen/native/mps/kernels/Attention.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Attention.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/BatchNorm.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/BatchNorm.h) | C/C++ source/header; notable declarations: BNStat, BNParam, BNBackwardParam, BatchNormLayout, BatchNormStatsParams |
| [`aten/src/ATen/native/mps/kernels/BinaryKernel.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/BinaryKernel.metal) | Objective-C++/Metal source/header; notable declarations: add_functor, sub_functor, add_alpha_functor, lerp_alpha_functor, fmax_functor, fmin_functor, maximum_functor, minimum_functor |
| [`aten/src/ATen/native/mps/kernels/Bucketization.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Bucketization.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/Cholesky.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Cholesky.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/Col2Im.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Col2Im.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/ConstantKernel.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/ConstantKernel.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/Convolution.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Convolution.h) | C/C++ source/header; notable declarations: ConvWeightPermuteParams, Conv2DParams, Conv3DParams |
| [`aten/src/ATen/native/mps/kernels/Convolution.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Convolution.metal) | Objective-C++/Metal source/header; notable declarations: StaticInt3 |
| [`aten/src/ATen/native/mps/kernels/Copy.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Copy.h) | C/C++ source/header; notable declarations: StridedBlockParams |
| [`aten/src/ATen/native/mps/kernels/Copy.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Copy.metal) | Objective-C++/Metal source/header; notable declarations: copy_identity_functor, copy_conj_functor, copy_neg_functor, copy_conj_neg_functor |
| [`aten/src/ATen/native/mps/kernels/CrossKernel.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/CrossKernel.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/DecodeAttention.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/DecodeAttention.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/Distance.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Distance.h) | C/C++ source/header; notable declarations: CdistBwdParams |
| [`aten/src/ATen/native/mps/kernels/Distance.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Distance.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/Distributions.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Distributions.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/Dropout.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Dropout.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/Eig.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Eig.metal) | Objective-C++/Metal source/header; notable declarations: Givens |
| [`aten/src/ATen/native/mps/kernels/Eigh.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Eigh.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/Embedding.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Embedding.h) | C/C++ source/header; notable declarations: EmbeddingDenseBackwardParams |
| [`aten/src/ATen/native/mps/kernels/Embedding.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Embedding.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/EmbeddingBag.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/EmbeddingBag.h) | C/C++ source/header; notable declarations: EmbeddingBagMode, EmbeddingBagParams, EmbeddingBagBackwardParams, EmbeddingBagPerSampleWeightsBackwardParams |
| [`aten/src/ATen/native/mps/kernels/EmbeddingBag.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/EmbeddingBag.metal) | Objective-C++/Metal source/header; notable declarations: ReductionOpInit, ReductionOp, MaybeApplyPerSampleWeight, MaybeCalcMaxIndex, ReductionOpFinal, MaybeWriteMaxIndex, MaybeDivBagSize |
| [`aten/src/ATen/native/mps/kernels/Eye.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Eye.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/FFT.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/FFT.h) | C/C++ source/header; notable declarations: FFTParams |
| [`aten/src/ATen/native/mps/kernels/FFT.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/FFT.metal) | Objective-C++/Metal source/header; notable declarations: Bufs, I, O, index_t |
| [`aten/src/ATen/native/mps/kernels/FunctionOfAMatrixUtils.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/FunctionOfAMatrixUtils.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/FusedOptimizerOps.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/FusedOptimizerOps.metal) | Objective-C++/Metal source/header; notable declarations: AdamArguments, AdamAmsgradArguments, SgdArguments, SgdMomentumArguments, MetadataArguments, ADAM_MODE |
| [`aten/src/ATen/native/mps/kernels/Gemv.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Gemv.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/GridSampler.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/GridSampler.h) | C/C++ source/header; notable declarations: GridSamplerInterpolation, GridSamplerPadding, GridSamplerParams, GridSamplerBackwardParams |
| [`aten/src/ATen/native/mps/kernels/GridSampler.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/GridSampler.metal) | Objective-C++/Metal source/header; notable declarations: PadZeros, PadBorder, PadReflection, Bilinear2D, Nearest2D, Bicubic2D, Bilinear3D, Nearest3D |
| [`aten/src/ATen/native/mps/kernels/GroupNorm.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/GroupNorm.h) | C/C++ source/header; notable declarations: GroupNormParams |
| [`aten/src/ATen/native/mps/kernels/GroupNorm.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/GroupNorm.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/GroupedMM.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/GroupedMM.h) | C/C++ source/header; notable declarations: GroupedMMParams |
| [`aten/src/ATen/native/mps/kernels/GroupedMM.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/GroupedMM.metal) | Objective-C++/Metal source/header; notable declarations: GroupedMMMode |
| [`aten/src/ATen/native/mps/kernels/HistogramKernel.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/HistogramKernel.metal) | Objective-C++/Metal source/header; notable declarations: BIN_SELECTION_ALGORITHM |
| [`aten/src/ATen/native/mps/kernels/Im2Col.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Im2Col.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/Indexing.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Indexing.h) | C/C++ source/header; notable declarations: IndexReduceParams, IndexSelectParams |
| [`aten/src/ATen/native/mps/kernels/Indexing.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Indexing.metal) | Objective-C++/Metal source/header; notable declarations: IndexAB, IndexReduceOp |
| [`aten/src/ATen/native/mps/kernels/LU.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/LU.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/LinearAlgebra.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/LinearAlgebra.h) | C/C++ source/header; notable declarations: OrgqrParams, UnpackPivotsParams, TriangularSolveParams, GeqrfParams, GemmEpilogue, GemvDims, SvdParams, EighParams |
| [`aten/src/ATen/native/mps/kernels/LossOps.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/LossOps.h) | C/C++ source/header; notable declarations: NLLLossForwardParams, NLLLossBackwardParams, BCELossReduceParams, CTCLossParams, CTCLossBackwardCollectParams |
| [`aten/src/ATen/native/mps/kernels/LossOps.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/LossOps.metal) | Objective-C++/Metal source/header; notable declarations: mse_functor, mse_backward_functor, smooth_l1_functor, huber_functor, smooth_l1_backward_functor, huber_backward_functor, bce_backward_functor |
| [`aten/src/ATen/native/mps/kernels/Matmul.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Matmul.h) | C/C++ source/header; notable declarations: MatmulParams, MatmulTile |
| [`aten/src/ATen/native/mps/kernels/Matmul.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Matmul.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/MppAttention.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/MppAttention.h) | C/C++ source/header; notable declarations: BaseMPPFrag, BaseMPPFragK_Apple8, MPPTile |
| [`aten/src/ATen/native/mps/kernels/NormBackward.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/NormBackward.h) | C/C++ source/header; notable declarations: NormBackwardCoeffs |
| [`aten/src/ATen/native/mps/kernels/Normalization.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Normalization.metal) | Objective-C++/Metal source/header; notable declarations: LayerNormOp |
| [`aten/src/ATen/native/mps/kernels/Pad.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Pad.h) | C/C++ source/header; notable declarations: PadParams, ConstantPadDenseParams, ConstantPadNdParams |
| [`aten/src/ATen/native/mps/kernels/PixelShuffle.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/PixelShuffle.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/PointwiseOps.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/PointwiseOps.metal) | Objective-C++/Metal source/header; notable declarations: addr_functor, addcmul_functor, addcdiv_functor |
| [`aten/src/ATen/native/mps/kernels/Pooling.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Pooling.h) | C/C++ source/header; notable declarations: PoolingParams, PoolingBackwardParams, MaxUnpoolingParams |
| [`aten/src/ATen/native/mps/kernels/Pooling.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Pooling.metal) | Objective-C++/Metal source/header; notable declarations: IterBounds, PoolDimGeom, PoolOffsets, AvgPoolIterBounds, AvgPool2d, MaxPool2d |
| [`aten/src/ATen/native/mps/kernels/PrefillAttention.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/PrefillAttention.h) | C/C++ source/header; notable declarations: pointer_element, BlockLoaderT, MaxOp, SumOp, MulOp, ExpSubOp, DivOp, BaseMMAFrag |
| [`aten/src/ATen/native/mps/kernels/QR.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/QR.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/Quantized.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Quantized.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/RMSNorm.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/RMSNorm.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/RangeFactories.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/RangeFactories.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/ReduceOps.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/ReduceOps.h) | C/C++ source/header; notable declarations: DotParams, NormParams, SegmentReduceParams |
| [`aten/src/ATen/native/mps/kernels/ReduceOps.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/ReduceOps.metal) | Objective-C++/Metal source/header; notable declarations: LoadMode, FinalizeOp, SumOp, ProdOp, IdentityLoad, PredicateLoad, AbsLoad, ValueOp |
| [`aten/src/ATen/native/mps/kernels/RenormKernel.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/RenormKernel.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/Repeat.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Repeat.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/ReplicationPad.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/ReplicationPad.metal) | Objective-C++/Metal source/header; notable declarations: PadBackwardRange, PadPosition |
| [`aten/src/ATen/native/mps/kernels/Rnn.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Rnn.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/Rnn.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Rnn.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/SVD.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/SVD.h) | C/C++ source/header; notable declarations: svd_real |
| [`aten/src/ATen/native/mps/kernels/SVD.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/SVD.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/SamplingHelpers.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/SamplingHelpers.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/ScaledMM.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/ScaledMM.h) | C/C++ source/header; notable declarations: ScaledMMParams, ScaledGroupedMMMode, ScaledGroupedMMParams |
| [`aten/src/ATen/native/mps/kernels/ScaledMM.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/ScaledMM.metal) | Objective-C++/Metal source/header; notable declarations: ScaledMMArgs, nvfp4_format, mxfp8_format, ScaledMMBlockwiseArgs, ScaledMMBlockwiseRowLoader |
| [`aten/src/ATen/native/mps/kernels/ScanKernel.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/ScanKernel.metal) | Objective-C++/Metal source/header; notable declarations: LogAddExp, LogCumSumExpOp, CumProdOp, CumSumOp, ValueIndexPair, CumMinOp, CumMaxOp |
| [`aten/src/ATen/native/mps/kernels/ScatterGather.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/ScatterGather.metal) | Objective-C++/Metal source/header; notable declarations: ScatterReduceOp, ScatterAtomicApply |
| [`aten/src/ATen/native/mps/kernels/Shape.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Shape.h) | C/C++ source/header; notable declarations: CatSharedParams, CatInputParams |
| [`aten/src/ATen/native/mps/kernels/Shape.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Shape.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/Sleep.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Sleep.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/SoftMax.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/SoftMax.h) | C/C++ source/header; notable declarations: SoftmaxParams |
| [`aten/src/ATen/native/mps/kernels/SoftMax.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/SoftMax.metal) | Objective-C++/Metal source/header; notable declarations: SoftmaxOp, LogSoftmaxBackwardOp, SoftmaxBackwardOp |
| [`aten/src/ATen/native/mps/kernels/Sort.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Sort.metal) | Objective-C++/Metal source/header; notable declarations: MedianSelectState |
| [`aten/src/ATen/native/mps/kernels/SortMerge.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/SortMerge.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/SortRadix.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/SortRadix.h) | C/C++ source/header; notable declarations: radix_bits |
| [`aten/src/ATen/native/mps/kernels/SortTopK.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/SortTopK.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/SpecialOps.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/SpecialOps.metal) | Objective-C++/Metal source/header; notable declarations: bessel_y0_forward_functor, bessel_y1_forward_functor, entr_functor |
| [`aten/src/ATen/native/mps/kernels/TensorCompare.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/TensorCompare.h) | C/C++ source/header; notable declarations: ClampScalarParams |
| [`aten/src/ATen/native/mps/kernels/TensorCompare.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/TensorCompare.metal) | Objective-C++/Metal source/header; notable declarations: clamp_functor, clamp_scalar_functor, clamp_min_scalar_functor, clamp_max_scalar_functor, where_functor, isposinf_functor, isneginf_functor |
| [`aten/src/ATen/native/mps/kernels/TriangularOps.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/TriangularOps.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/TriangularSolve.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/TriangularSolve.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/UnaryKernel.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/UnaryKernel.h) | C/C++ source/header; notable declarations: NanToNumParams |
| [`aten/src/ATen/native/mps/kernels/UnaryKernel.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/UnaryKernel.metal) | Objective-C++/Metal source/header; notable declarations: angle_functor, exp_functor, expm1_functor, sigmoid_functor, logit_functor, abs_functor, sign_functor, sgn_functor |
| [`aten/src/ATen/native/mps/kernels/UnfoldBackward.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/UnfoldBackward.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/Unique.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/Unique.metal) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/kernels/UpSample.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/UpSample.h) | C/C++ source/header; notable declarations: UpsampleParams |
| [`aten/src/ATen/native/mps/kernels/UpSample.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/UpSample.metal) | Objective-C++/Metal source/header; notable declarations: linear_return_type, LinearSource, NearestSource, BilinearFunctor, BicubicFunctor |
| [`aten/src/ATen/native/mps/kernels/WeightNorm.metal`](../../../../OSS/pytorch/aten/src/ATen/native/mps/kernels/WeightNorm.metal) | Objective-C++/Metal source/header; notable declarations: WeightNormOp |
| [`aten/src/ATen/native/mps/operations/Activation.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Activation.mm) | Objective-C++/Metal source/header; notable declarations: gelu_out_mps, gelu_backward_out_mps |
| [`aten/src/ATen/native/mps/operations/ActivationKernel.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/ActivationKernel.mm) | Objective-C++/Metal source/header; notable declarations: glu_out_mps, hardshrink_stub, softshrink_stub, shrink_backward_stub, hardsigmoid_stub, hardsigmoid_backward_stub, hardswish_stub, hardswish_backward_stub |
| [`aten/src/ATen/native/mps/operations/Amp.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Amp.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/Assert.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Assert.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/Attention.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Attention.mm) | Objective-C++/Metal source/header; notable declarations: _fused_sdp_choice_stub |
| [`aten/src/ATen/native/mps/operations/BinaryKernel.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/BinaryKernel.mm) | Objective-C++/Metal source/header; notable declarations: add_stub, atan2_stub, fmax_stub, fmin_stub, maximum_stub, minimum_stub, copysign_stub, nextafter_stub |
| [`aten/src/ATen/native/mps/operations/BinaryOps.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/BinaryOps.mm) | Objective-C++/Metal source/header; notable declarations: add_out_mps, pow_Scalar_out_mps |
| [`aten/src/ATen/native/mps/operations/Blas.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Blas.mm) | Objective-C++/Metal source/header; notable declarations: addmv_out_mps |
| [`aten/src/ATen/native/mps/operations/Bucketization.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Bucketization.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/Cholesky.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Cholesky.mm) | Objective-C++/Metal source/header; notable declarations: cholesky_stub, cholesky_inverse_stub |
| [`aten/src/ATen/native/mps/operations/Col2Im.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Col2Im.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/ConstantOps.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/ConstantOps.mm) | Objective-C++/Metal source/header; notable declarations: fill_stub |
| [`aten/src/ATen/native/mps/operations/Convolution.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Convolution.mm) | Objective-C++/Metal source/header; notable declarations: Conv3dMppSpecialization, Conv1dKernel, CachedGraph |
| [`aten/src/ATen/native/mps/operations/ConvolutionHeuristics.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/ConvolutionHeuristics.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/ConvolutionHeuristics.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/ConvolutionHeuristics.h) | C/C++ source/header; notable declarations: Conv3dMppTile, Conv3dSimdTile |
| [`aten/src/ATen/native/mps/operations/Copy.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Copy.mm) | Objective-C++/Metal source/header; notable declarations: conj_physical_stub |
| [`aten/src/ATen/native/mps/operations/CrossKernel.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/CrossKernel.mm) | Objective-C++/Metal source/header; notable declarations: cross_stub |
| [`aten/src/ATen/native/mps/operations/Distance.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Distance.mm) | Objective-C++/Metal source/header; notable declarations: cdist_stub, cdist_backward_stub |
| [`aten/src/ATen/native/mps/operations/Distributions.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Distributions.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/Dropout.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Dropout.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/Eig.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Eig.mm) | Objective-C++/Metal source/header; notable declarations: linalg_eig_stub |
| [`aten/src/ATen/native/mps/operations/Eigh.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Eigh.mm) | Objective-C++/Metal source/header; notable declarations: linalg_eigh_stub |
| [`aten/src/ATen/native/mps/operations/Embedding.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Embedding.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/EmbeddingBag.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/EmbeddingBag.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/Equal.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Equal.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/Eye.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Eye.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/FastFourierTransform.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/FastFourierTransform.mm) | Objective-C++/Metal source/header; notable declarations: Table, Dim, Batch, Pass |
| [`aten/src/ATen/native/mps/operations/FunctionOfAMatrixUtils.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/FunctionOfAMatrixUtils.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/FusedAdamAmsgradKernelImpl.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/FusedAdamAmsgradKernelImpl.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/FusedAdamAmsgradKernelImpl.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/FusedAdamAmsgradKernelImpl.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/FusedAdamKernel.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/FusedAdamKernel.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/FusedAdamKernelImpl.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/FusedAdamKernelImpl.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/FusedAdamKernelImpl.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/FusedAdamKernelImpl.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/FusedAdamWAmsgradKernelImpl.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/FusedAdamWAmsgradKernelImpl.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/FusedAdamWAmsgradKernelImpl.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/FusedAdamWAmsgradKernelImpl.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/FusedAdamWKernel.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/FusedAdamWKernel.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/FusedAdamWKernelImpl.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/FusedAdamWKernelImpl.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/FusedAdamWKernelImpl.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/FusedAdamWKernelImpl.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/FusedSgdKernel.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/FusedSgdKernel.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/GemmHeuristics.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/GemmHeuristics.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/GemmHeuristics.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/GemmHeuristics.h) | C/C++ source/header; notable declarations: GemvKernel, GemvConfig, GemvTuning, GemvPolicy |
| [`aten/src/ATen/native/mps/operations/GridSampler.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/GridSampler.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/GroupNorm.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/GroupNorm.mm) | Objective-C++/Metal source/header; notable declarations: GroupNormKernel, GroupNormBackwardKernel |
| [`aten/src/ATen/native/mps/operations/GroupedMM.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/GroupedMM.mm) | Objective-C++/Metal source/header; notable declarations: GroupedMMKernel |
| [`aten/src/ATen/native/mps/operations/HistogramKernel.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/HistogramKernel.mm) | Objective-C++/Metal source/header; notable declarations: BIN_SELECTION_ALGORITHM, histogramdd_stub, histogramdd_linear_stub, histogram_select_outer_bin_edges_stub |
| [`aten/src/ATen/native/mps/operations/Im2Col.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Im2Col.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/Indexing.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Indexing.mm) | Objective-C++/Metal source/header; notable declarations: index_copy_out_mps, index_add_mps_out, index_reduce_mps_out, index_stub, index_fill_stub, index_put_stub, flip_stub, put_stub |
| [`aten/src/ATen/native/mps/operations/LU.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/LU.mm) | Objective-C++/Metal source/header; notable declarations: _linalg_solve_ex_out_mps, linalg_lu_factor_ex_out_mps, linalg_inv_ex_out_mps, unpack_pivots_stub |
| [`aten/src/ATen/native/mps/operations/Linear.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Linear.mm) | Objective-C++/Metal source/header; notable declarations: CachedGraph |
| [`aten/src/ATen/native/mps/operations/LossOps.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/LossOps.mm) | Objective-C++/Metal source/header; notable declarations: nll_loss_backward_out_mps, nll_loss_forward_out_mps, huber_stub, mse_stub, mse_backward_stub, smooth_l1_stub |
| [`aten/src/ATen/native/mps/operations/Matmul.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Matmul.mm) | Objective-C++/Metal source/header; notable declarations: ResolvedMatrix, GemvLaunch, LinearAlgebraOpType, CachedGraph, mm_out_mps, addmm_out_mps, bmm_out_mps, baddbmm_out_mps |
| [`aten/src/ATen/native/mps/operations/MatmulUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/MatmulUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/MultiTensorApply.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/MultiTensorApply.h) | C/C++ source/header; notable declarations: MetadataArguments, FusedAdamEncodingFunctor, FusedSgdEncodingFunctor |
| [`aten/src/ATen/native/mps/operations/NormBackwardHeuristics.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/NormBackwardHeuristics.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/NormBackwardHeuristics.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/NormBackwardHeuristics.h) | C/C++ source/header; notable declarations: NormRowKernel, NormRowConfig, NormColumnConfig |
| [`aten/src/ATen/native/mps/operations/Normalization.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Normalization.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/Pad.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Pad.mm) | Objective-C++/Metal source/header; notable declarations: reflection_pad1d_out_mps, reflection_pad1d_backward_out_mps, replication_pad1d_out_mps, replication_pad1d_backward_out_mps, replication_pad2d_out_mps, re… |
| [`aten/src/ATen/native/mps/operations/PixelShuffle.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/PixelShuffle.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/PointwiseOps.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/PointwiseOps.mm) | Objective-C++/Metal source/header; notable declarations: addcmul_stub, addcdiv_stub, addr_stub |
| [`aten/src/ATen/native/mps/operations/Pooling.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Pooling.mm) | Objective-C++/Metal source/header; notable declarations: max_pool2d_with_indices_out_mps, max_pool2d_with_indices_backward_out_mps, adaptive_max_pool2d_out_mps, adaptive_max_pool2d_backward_out_mps, avg_pool2d_… |
| [`aten/src/ATen/native/mps/operations/QR.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/QR.mm) | Objective-C++/Metal source/header; notable declarations: orgqr_stub, geqrf_stub |
| [`aten/src/ATen/native/mps/operations/Quantized.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Quantized.mm) | Objective-C++/Metal source/header; notable declarations: CachedGraph |
| [`aten/src/ATen/native/mps/operations/RMSNorm.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/RMSNorm.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/RangeFactories.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/RangeFactories.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/RecordStream.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/RecordStream.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/ReduceOps.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/ReduceOps.mm) | Objective-C++/Metal source/header; notable declarations: MPSReductionType, ReductionKernel, ReductionLayout, ReductionPlan, MetalType, ReductionOp, ReductionPartials, max_out_mps |
| [`aten/src/ATen/native/mps/operations/RenormKernel.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/RenormKernel.mm) | Objective-C++/Metal source/header; notable declarations: renorm_out_mps |
| [`aten/src/ATen/native/mps/operations/Repeat.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Repeat.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/RnnOps.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/RnnOps.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/SVD.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/SVD.mm) | Objective-C++/Metal source/header; notable declarations: svd_stub, lstsq_stub |
| [`aten/src/ATen/native/mps/operations/Scalar.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Scalar.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/ScaledMM.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/ScaledMM.mm) | Objective-C++/Metal source/header; notable declarations: _scaled_mm_mps_v2_out, _scaled_grouped_mm_mps_v2_out |
| [`aten/src/ATen/native/mps/operations/ScanKernel.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/ScanKernel.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/ScanKernel.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/ScanKernel.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/ScatterGather.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/ScatterGather.mm) | Objective-C++/Metal source/header; notable declarations: gather_out, gather_stub, scatter_stub, scatter_fill_stub, scatter_add_stub, scatter_reduce_stub, scatter_scalar_reduce_stub, scatter_reduce_two_stub |
| [`aten/src/ATen/native/mps/operations/SegmentReduce.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/SegmentReduce.mm) | Objective-C++/Metal source/header; notable declarations: _segment_reduce_lengths_stub, _segment_reduce_offsets_stub |
| [`aten/src/ATen/native/mps/operations/Shape.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Shape.mm) | Objective-C++/Metal source/header; notable declarations: cat_out_mps |
| [`aten/src/ATen/native/mps/operations/Sleep.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Sleep.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/SoftMax.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/SoftMax.mm) | Objective-C++/Metal source/header; notable declarations: softmax_mps_out, log_softmax_mps_out, log_softmax_backward_mps_out, softmax_backward_mps_out |
| [`aten/src/ATen/native/mps/operations/Sort.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Sort.mm) | Objective-C++/Metal source/header; notable declarations: TopKParams, sort_stable_out_mps, topk_out_mps |
| [`aten/src/ATen/native/mps/operations/SpecialOps.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/SpecialOps.mm) | Objective-C++/Metal source/header; notable declarations: i0_stub, special_airy_ai_stub, special_i0e_stub, special_i1_stub, special_i1e_stub, special_bessel_j0_stub, special_bessel_j1_stub, special_modified_bess… |
| [`aten/src/ATen/native/mps/operations/SummaryOps.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/SummaryOps.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/TensorCompare.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/TensorCompare.mm) | Objective-C++/Metal source/header; notable declarations: isin_Tensor_Tensor_out_mps, isin_Scalar_Tensor_out_mps, where_kernel, isneginf_stub, isposinf_stub, clamp_stub, clamp_scalar_stub, clamp_min_scalar_stub |
| [`aten/src/ATen/native/mps/operations/TriangularOps.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/TriangularOps.mm) | Objective-C++/Metal source/header; notable declarations: triu_mps_out, tril_mps_out |
| [`aten/src/ATen/native/mps/operations/TriangularSolve.h`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/TriangularSolve.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/TriangularSolve.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/TriangularSolve.mm) | Objective-C++/Metal source/header; notable declarations: triangular_solve_mps_out |
| [`aten/src/ATen/native/mps/operations/UnaryKernel.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/UnaryKernel.mm) | Objective-C++/Metal source/header; notable declarations: NAME, frexp_stub, logical_not_stub, signbit_stub, logit_stub, special_erfcx_stub, round_decimals_stub, pow_tensor_scalar_stub |
| [`aten/src/ATen/native/mps/operations/UnaryOps.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/UnaryOps.mm) | Objective-C++/Metal source/header; notable declarations: MPSCumulativeOpType, cumsum_out_mps, cumprod_out_mps |
| [`aten/src/ATen/native/mps/operations/UnfoldBackward.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/UnfoldBackward.mm) | Objective-C++/Metal source/header; notable declarations: unfold_backward_stub |
| [`aten/src/ATen/native/mps/operations/Unique.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/Unique.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/native/mps/operations/UpSample.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/UpSample.mm) | Objective-C++/Metal source/header; notable declarations: upsample_nearest1d_out_mps, upsample_nearest1d_backward_out_mps, _upsample_nearest_exact1d_out_mps, _upsample_nearest_exact1d_backward_out_mps, upsample_… |
| [`aten/src/ATen/native/mps/operations/WeightNorm.mm`](../../../../OSS/pytorch/aten/src/ATen/native/mps/operations/WeightNorm.mm) | Objective-C++/Metal source/header; follow included declarations and callers |

</details>
