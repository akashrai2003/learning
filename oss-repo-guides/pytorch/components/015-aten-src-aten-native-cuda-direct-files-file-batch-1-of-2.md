# Component 015: aten/src/ATen/native/cuda / direct files (file batch 1 of 2)

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 300 · **Common types:** `.cu` 211, `.cuh` 37, `.h` 30, `.cpp` 22

## Responsibility and collaboration

ATen defines operator metadata, tensor/core behavior and backend-native execution. It depends on c10 for devices, dispatch keys, ownership and errors; torchgen/tools/autograd generate wrappers from source metadata; tests exercise cross-backend contracts.

**Exact scope:** `aten/src/ATen/native/cuda`. This is file batch 1 of 2 from a larger flat family. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**ATen operator and backend flow:** For an operator or backend change, follow the operator schema/declaration into torchgen metadata and generated wrappers, then through c10 dispatcher registration and DispatchKeySet selection to the selected ATen implementation. Keep shape/meta behavior and alias/mutation contracts aligned with the backend kernel; compare CPU and device paths when both exist, then read the closest operator/backend tests. This scope participates in that route at the layer named by its exact paths and file hints.

**Scope-specific walk:** This first file shard contains most direct CUDA native operator files. Select one operation, follow its native declaration and launch/configuration into the CUDA kernel, then compare with its CPU/common implementation and operator tests. The split at component 016 is only inventory pagination.

This page is one ledger shard of the larger family named in its title; the batch boundary is for path inventory only, not a claim of a separate architectural subsystem. Neighboring routes: [003](../components/003-aten-direct-files-tools.md), [005](../components/005-aten-src-aten-core-cpu.md), [009](../components/009-aten-src-aten-native-cpu-cudnn-hip-kleidiai-more.md), [033](../components/033-repository-root-torchgen.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 4](../README.md#phase-4). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`aten/src/ATen/native/cuda/Copy.h` — class/struct TensorIteratorBase](<../../../../OSS/pytorch/aten/src/ATen/native/cuda/Copy.h#L4>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/cuda/Copy.h#L4)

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
| [`aten/src/ATen/native/cuda/AbsKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/AbsKernel.cu) | CUDA source/header; notable declarations: AbsFunctor, abs_stub |
| [`aten/src/ATen/native/cuda/Activation.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Activation.cpp) | C/C++ source/header; notable declarations: gelu_out_cuda, gelu_backward_out_cuda |
| [`aten/src/ATen/native/cuda/Activation.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Activation.h) | C/C++ source/header; notable declarations: TensorIteratorBase, TensorBase |
| [`aten/src/ATen/native/cuda/ActivationEluKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ActivationEluKernel.cu) | CUDA source/header; notable declarations: elu_stub, elu_backward_stub |
| [`aten/src/ATen/native/cuda/ActivationGeluKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ActivationGeluKernel.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/ActivationGluKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ActivationGluKernel.cu) | CUDA source/header; notable declarations: glu_stub, glu_jvp_stub |
| [`aten/src/ATen/native/cuda/ActivationHardshrinkKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ActivationHardshrinkKernel.cu) | CUDA source/header; notable declarations: hardshrink_stub |
| [`aten/src/ATen/native/cuda/ActivationHardsigmoidKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ActivationHardsigmoidKernel.cu) | CUDA source/header; notable declarations: hardsigmoid_stub, hardsigmoid_backward_stub |
| [`aten/src/ATen/native/cuda/ActivationHardswishKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ActivationHardswishKernel.cu) | CUDA source/header; notable declarations: hardswish_stub, hardswish_backward_stub |
| [`aten/src/ATen/native/cuda/ActivationHardtanhKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ActivationHardtanhKernel.cu) | CUDA source/header; notable declarations: hardtanh_backward_stub |
| [`aten/src/ATen/native/cuda/ActivationLeakyReluKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ActivationLeakyReluKernel.cu) | CUDA source/header; notable declarations: leaky_relu_stub, leaky_relu_backward_stub |
| [`aten/src/ATen/native/cuda/ActivationLogSigmoidKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ActivationLogSigmoidKernel.cu) | CUDA source/header; notable declarations: log_sigmoid_backward_stub |
| [`aten/src/ATen/native/cuda/ActivationMishKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ActivationMishKernel.cu) | CUDA source/header; notable declarations: mish_stub, mish_backward_stub |
| [`aten/src/ATen/native/cuda/ActivationPreluKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ActivationPreluKernel.cu) | CUDA source/header; notable declarations: prelu_stub, prelu_backward_stub |
| [`aten/src/ATen/native/cuda/ActivationSiluKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ActivationSiluKernel.cu) | CUDA source/header; notable declarations: silu_stub, silu_backward_stub |
| [`aten/src/ATen/native/cuda/ActivationSoftplusKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ActivationSoftplusKernel.cu) | CUDA source/header; notable declarations: softplus_stub, softplus_backward_stub |
| [`aten/src/ATen/native/cuda/ActivationSoftshrinkKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ActivationSoftshrinkKernel.cu) | CUDA source/header; notable declarations: softshrink_stub, shrink_backward_stub |
| [`aten/src/ATen/native/cuda/ActivationThresholdKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ActivationThresholdKernel.cu) | CUDA source/header; notable declarations: threshold_stub |
| [`aten/src/ATen/native/cuda/AdaptiveAveragePooling.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/AdaptiveAveragePooling.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/AdaptiveAveragePooling3d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/AdaptiveAveragePooling3d.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/AdaptiveMaxPooling2d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/AdaptiveMaxPooling2d.cu) | CUDA source/header; notable declarations: adaptive_max_pool2d_out_cuda, adaptive_max_pool2d_backward_out_cuda |
| [`aten/src/ATen/native/cuda/AdaptiveMaxPooling3d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/AdaptiveMaxPooling3d.cu) | CUDA source/header; notable declarations: adaptive_max_pool3d_out_cuda, adaptive_max_pool3d_backward_out_cuda |
| [`aten/src/ATen/native/cuda/AmpKernels.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/AmpKernels.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/AveragePool2d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/AveragePool2d.cu) | CUDA source/header; notable declarations: avg_pool2d_out_cuda, avg_pool2d_backward_out_cuda |
| [`aten/src/ATen/native/cuda/AveragePool3d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/AveragePool3d.cu) | CUDA source/header; notable declarations: avg_pool3d_out_cuda, avg_pool3d_backward_out_cuda |
| [`aten/src/ATen/native/cuda/BatchLinearAlgebraEig.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/BatchLinearAlgebraEig.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/BinaryBitwiseOpsKernels.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/BinaryBitwiseOpsKernels.cu) | CUDA source/header; notable declarations: BitwiseAndFunctor, BitwiseOrFunctor, BitwiseXorFunctor, bitwise_and_stub, bitwise_or_stub, bitwise_xor_stub |
| [`aten/src/ATen/native/cuda/BinaryDivFloorKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/BinaryDivFloorKernel.cu) | CUDA source/header; notable declarations: div_floor_stub |
| [`aten/src/ATen/native/cuda/BinaryDivTrueKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/BinaryDivTrueKernel.cu) | CUDA source/header; notable declarations: div_true_stub |
| [`aten/src/ATen/native/cuda/BinaryDivTruncKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/BinaryDivTruncKernel.cu) | CUDA source/header; notable declarations: div_trunc_stub |
| [`aten/src/ATen/native/cuda/BinaryGeometricKernels.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/BinaryGeometricKernels.cu) | CUDA source/header; notable declarations: atan2_stub, hypot_stub |
| [`aten/src/ATen/native/cuda/BinaryInternal.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/BinaryInternal.h) | C/C++ source/header; notable declarations: DivFunctor, MulFunctor |
| [`aten/src/ATen/native/cuda/BinaryLogicalOpsKernels.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/BinaryLogicalOpsKernels.cu) | CUDA source/header; notable declarations: logical_and_stub, logical_or_stub, logical_xor_stub |
| [`aten/src/ATen/native/cuda/BinaryMiscBackwardOpsKernels.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/BinaryMiscBackwardOpsKernels.cu) | CUDA source/header; notable declarations: sigmoid_backward_stub, logit_backward_stub, tanh_backward_stub |
| [`aten/src/ATen/native/cuda/BinaryMiscOpsKernels.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/BinaryMiscOpsKernels.cu) | CUDA source/header; notable declarations: smooth_l1_stub, huber_stub, mse_stub, xlogy_stub, xlog1py_stub, ldexp_stub |
| [`aten/src/ATen/native/cuda/BinaryMulKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/BinaryMulKernel.cu) | CUDA source/header; notable declarations: mul_stub |
| [`aten/src/ATen/native/cuda/BinaryRemainderKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/BinaryRemainderKernel.cu) | CUDA source/header; notable declarations: remainder_stub, fmod_stub |
| [`aten/src/ATen/native/cuda/BinaryShiftOpsKernels.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/BinaryShiftOpsKernels.cu) | CUDA source/header; notable declarations: lshift_stub, rshift_stub |
| [`aten/src/ATen/native/cuda/Blas.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Blas.cpp) | C/C++ source/header; notable declarations: Activation, addmm_out_cuda, addmm_activation_out_cuda, mm_out_cuda, baddbmm_out_cuda, bmm_out_cuda, addmv_out_cuda |
| [`aten/src/ATen/native/cuda/Bucketization.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Bucketization.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/CUDAJitLoops.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/CUDAJitLoops.cuh) | CUDA source/header; notable declarations: JittedVecKernelCache, JittedKernelVariantCache |
| [`aten/src/ATen/native/cuda/CUDALoops.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/CUDALoops.cuh) | CUDA source/header; notable declarations: ShiftedTrivialOffsetCalculator, check_binary_functor_types_for_specialization, type_specialized_kernel_launcher, type_specialized_broadcast_kernel_launcher |
| [`aten/src/ATen/native/cuda/CUDAScalar.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/CUDAScalar.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/Col2Im.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Col2Im.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/CompareEQKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/CompareEQKernel.cu) | CUDA source/header; notable declarations: EqOpType, CompareEqFunctor, eq_stub, ne_stub |
| [`aten/src/ATen/native/cuda/CompareKernels.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/CompareKernels.cu) | CUDA source/header; notable declarations: OpType, CompareFunctor, ge_stub, gt_stub, le_stub, lt_stub |
| [`aten/src/ATen/native/cuda/ComplexKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ComplexKernel.cu) | CUDA source/header; notable declarations: complex_stub, polar_stub |
| [`aten/src/ATen/native/cuda/CompositeRandomAccessor.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/CompositeRandomAccessor.h) | C/C++ source/header; notable declarations: TupleInfoCPU |
| [`aten/src/ATen/native/cuda/ConvolutionMM2d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ConvolutionMM2d.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/Copy.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Copy.cu) | CUDA source/header; notable declarations: ConvertToFloat8E4M3fnOp, ConvertFloatToFloat8E5M2Op, TransposeTilePad, TransposeSliceOffsets, TransposeCopyArgs, copy_stub |
| [`aten/src/ATen/native/cuda/Copy.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Copy.h) | C/C++ source/header; notable declarations: TensorIteratorBase |
| [`aten/src/ATen/native/cuda/CopysignKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/CopysignKernel.cu) | CUDA source/header; notable declarations: copysign_stub |
| [`aten/src/ATen/native/cuda/CrossKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/CrossKernel.cu) | CUDA source/header; notable declarations: cross_stub |
| [`aten/src/ATen/native/cuda/CuFFTPlanCache.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/CuFFTPlanCache.h) | C/C++ source/header; notable declarations: CuFFTTransformType, CuFFTParams, CuFFTHandle, CuFFTDataLayout, CuFFTConfig, CuFFTParamsLRUCache |
| [`aten/src/ATen/native/cuda/CuFFTUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/CuFFTUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/CublasGroupedArgs.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/CublasGroupedArgs.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/CublasGroupedArgs.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/CublasGroupedArgs.h) | C/C++ source/header; notable declarations: cublasGroupedArgs |
| [`aten/src/ATen/native/cuda/CublasGroupedScaleUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/CublasGroupedScaleUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/CumminmaxKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/CumminmaxKernel.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/CumprodKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/CumprodKernel.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/CumsumKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/CumsumKernel.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/DepthwiseConv2d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/DepthwiseConv2d.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/DepthwiseConv3d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/DepthwiseConv3d.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/DeviceAddCmulCdiv.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/DeviceAddCmulCdiv.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/DeviceSqrt.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/DeviceSqrt.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/DilatedMaxPool2d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/DilatedMaxPool2d.cu) | CUDA source/header; notable declarations: max_pool2d_with_indices_out_cuda, max_pool2d_with_indices_backward_out_cuda |
| [`aten/src/ATen/native/cuda/DilatedMaxPool3d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/DilatedMaxPool3d.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/DistanceKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/DistanceKernel.cu) | CUDA source/header; notable declarations: dists, zero, one, lt_two, two, p, inf, DistReduceOp |
| [`aten/src/ATen/native/cuda/DistributionBernoulli.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/DistributionBernoulli.cu) | CUDA source/header; notable declarations: bernoulli_tensor_stub, bernoulli_scalar_stub |
| [`aten/src/ATen/native/cuda/DistributionCauchyKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/DistributionCauchyKernel.cu) | CUDA source/header; notable declarations: cauchy_stub |
| [`aten/src/ATen/native/cuda/DistributionExponentialKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/DistributionExponentialKernel.cu) | CUDA source/header; notable declarations: exponential_stub |
| [`aten/src/ATen/native/cuda/DistributionGeometricKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/DistributionGeometricKernel.cu) | CUDA source/header; notable declarations: geometric_stub |
| [`aten/src/ATen/native/cuda/DistributionLogNormalKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/DistributionLogNormalKernel.cu) | CUDA source/header; notable declarations: log_normal_stub |
| [`aten/src/ATen/native/cuda/DistributionNormal.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/DistributionNormal.cu) | CUDA source/header; notable declarations: normal_stub |
| [`aten/src/ATen/native/cuda/DistributionRandomKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/DistributionRandomKernel.cu) | CUDA source/header; notable declarations: random_from_to_stub, random_stub, random_full_64_bits_range_stub |
| [`aten/src/ATen/native/cuda/DistributionTemplates.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/DistributionTemplates.h) | C/C++ source/header; notable declarations: RandomFromToKernel, RandomKernel, NormalKernel, UniformKernel, LogNormalKernel, GeometricKernel, ExponentialKernel, CauchyKernel |
| [`aten/src/ATen/native/cuda/DistributionUniform.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/DistributionUniform.cu) | CUDA source/header; notable declarations: uniform_stub |
| [`aten/src/ATen/native/cuda/Distributions.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Distributions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/Distributions.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Distributions.cu) | CUDA source/header; notable declarations: curand_uniform_wrapper |
| [`aten/src/ATen/native/cuda/Distributions.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Distributions.h) | C/C++ source/header; notable declarations: CUDAGeneratorImpl, TensorIteratorBase, TensorBase |
| [`aten/src/ATen/native/cuda/Dropout.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Dropout.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/Embedding.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Embedding.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/EmbeddingBackwardKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/EmbeddingBackwardKernel.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/EmbeddingBackwardKernel.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/EmbeddingBackwardKernel.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/EmbeddingBag.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/EmbeddingBag.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/Equal.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Equal.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/FillKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/FillKernel.cu) | CUDA source/header; notable declarations: FillFunctor, fill_stub |
| [`aten/src/ATen/native/cuda/FlattenIndicesKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/FlattenIndicesKernel.cu) | CUDA source/header; notable declarations: CUDAKernelLauncher |
| [`aten/src/ATen/native/cuda/ForeachBinaryOpList.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ForeachBinaryOpList.cu) | CUDA source/header; notable declarations: BinaryOpListAlphaMixedFunctor, Copy, CopyFunctor |
| [`aten/src/ATen/native/cuda/ForeachBinaryOpScalar.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ForeachBinaryOpScalar.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/ForeachBinaryOpScalarList.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ForeachBinaryOpScalarList.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/ForeachBinaryOpScalarTensor.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ForeachBinaryOpScalarTensor.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/ForeachFunctors.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ForeachFunctors.cuh) | CUDA source/header; notable declarations: BinaryOpScalarFunctor, BinaryOpScalarListFunctor, BinaryOpListAlphaFunctor, BinaryOpScalarTensorFunctor, ZeroFunctor, UnaryOpFunctor, PointwiseOpScalarFunctor, Pointwis… |
| [`aten/src/ATen/native/cuda/ForeachMinMaxFunctors.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ForeachMinMaxFunctors.cuh) | CUDA source/header; notable declarations: minimum, maximum |
| [`aten/src/ATen/native/cuda/ForeachPointwiseOp.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ForeachPointwiseOp.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/ForeachReduceOp.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ForeachReduceOp.cu) | CUDA source/header; notable declarations: NormType, TensorListAddresses, ForeachReductionChunks, LpMaxFunctor, LpNormFunctor, ForeachNormDispatchName |
| [`aten/src/ATen/native/cuda/ForeachTernaryOp.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ForeachTernaryOp.cu) | CUDA source/header; notable declarations: LerpFunctor |
| [`aten/src/ATen/native/cuda/ForeachUnaryOp.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ForeachUnaryOp.cu) | CUDA source/header; notable declarations: functor_name, Sigmoid, Round, Trunc, Reciprocal, Sign, Rsqrt, Abs |
| [`aten/src/ATen/native/cuda/FractionalMaxPool2d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/FractionalMaxPool2d.cu) | CUDA source/header; notable declarations: fractional_max_pool2d_out_cuda, fractional_max_pool2d_backward_cuda |
| [`aten/src/ATen/native/cuda/FractionalMaxPool3d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/FractionalMaxPool3d.cu) | CUDA source/header; notable declarations: fractional_max_pool3d_out_cuda |
| [`aten/src/ATen/native/cuda/FunctionOfAMatrixUtilsKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/FunctionOfAMatrixUtilsKernel.cu) | CUDA source/header; notable declarations: _compute_linear_combination_stub |
| [`aten/src/ATen/native/cuda/FusedAdagradKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/FusedAdagradKernel.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/FusedAdamKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/FusedAdamKernel.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/FusedAdamWKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/FusedAdamWKernel.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/FusedSgdKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/FusedSgdKernel.cu) | CUDA source/header; notable declarations: FusedSgdMathFunctor |
| [`aten/src/ATen/native/cuda/GcdLcmKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/GcdLcmKernel.cu) | CUDA source/header; notable declarations: gcd_stub, lcm_stub |
| [`aten/src/ATen/native/cuda/Gfx942Tf32Rounding.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Gfx942Tf32Rounding.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/Gfx942Tf32Rounding.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Gfx942Tf32Rounding.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/GridSampler.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/GridSampler.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/GridSampler.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/GridSampler.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/GridSampler.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/GridSampler.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/GridSampler.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/GridSampler.h) | C/C++ source/header; notable declarations: TensorBase |
| [`aten/src/ATen/native/cuda/GroupMM.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/GroupMM.cu) | CUDA source/header; notable declarations: Schedule |
| [`aten/src/ATen/native/cuda/GroupMM.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/GroupMM.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/GroupMMCommon.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/GroupMMCommon.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/GroupedBlas.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/GroupedBlas.cpp) | C/C++ source/header; notable declarations: GroupedMMKernel, _scaled_grouped_mm_cuda_v2_out |
| [`aten/src/ATen/native/cuda/IGammaKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/IGammaKernel.cu) | CUDA source/header; notable declarations: CalcIgamma, igamma_stub, igammac_stub |
| [`aten/src/ATen/native/cuda/Im2Col.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Im2Col.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/IndexKernel.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/IndexKernel.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/IndexKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/IndexKernel.cu) | CUDA source/header; notable declarations: index_stub, index_fill_stub, index_copy_stub, index_put_stub, put_stub, take_stub, flip_stub |
| [`aten/src/ATen/native/cuda/IndexKernel.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/IndexKernel.h) | C/C++ source/header; notable declarations: TensorIteratorBase, TensorBase |
| [`aten/src/ATen/native/cuda/IndexKernelUtils.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/IndexKernelUtils.cu) | CUDA source/header; notable declarations: ScatterMinOp, ScatterMaxOp, ScatterAddOp, ScatterCopyOp |
| [`aten/src/ATen/native/cuda/IndexKernelUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/IndexKernelUtils.h) | C/C++ source/header; notable declarations: ScatterAddOp, ScatterCopyOp, ScatterMinOp, ScatterMaxOp |
| [`aten/src/ATen/native/cuda/Indexing.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Indexing.cu) | CUDA source/header; notable declarations: IndexAddSortedCompactMode, ReduceMultiply, ReduceAdd, ReduceMinimum, ReduceMaximum, index_copy_cuda_out, index_add_cuda_out, index_reduce_cuda_out |
| [`aten/src/ATen/native/cuda/JitLoops.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/JitLoops.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/KernelUtils.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/KernelUtils.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/LaunchUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/LaunchUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/Lerp.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Lerp.cu) | CUDA source/header; notable declarations: lerp_kernel_tensor_weight, lerp_kernel_scalar_weight |
| [`aten/src/ATen/native/cuda/LinearAlgebra.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/LinearAlgebra.cu) | CUDA source/header; notable declarations: unpack_pivots_stub, addr_stub |
| [`aten/src/ATen/native/cuda/LinearAlgebraStubs.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/LinearAlgebraStubs.cpp) | C/C++ source/header; notable declarations: MagmaInitializer |
| [`aten/src/ATen/native/cuda/LogAddExpKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/LogAddExpKernel.cu) | CUDA source/header; notable declarations: logaddexp_stub, logaddexp2_stub |
| [`aten/src/ATen/native/cuda/LogcumsumexpKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/LogcumsumexpKernel.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/Loops.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Loops.cuh) | CUDA source/header; notable declarations: AUnaryFunctor, BUnaryFunctor, BinaryFunctor |
| [`aten/src/ATen/native/cuda/Loss.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Loss.cu) | CUDA source/header; notable declarations: nll_loss_forward_out_cuda, nll_loss_backward_out_cuda |
| [`aten/src/ATen/native/cuda/LossCTC.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/LossCTC.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/Math.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Math.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/MaxMinElementwiseKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/MaxMinElementwiseKernel.cu) | CUDA source/header; notable declarations: maximum_stub, minimum_stub, fmax_stub, fmin_stub |
| [`aten/src/ATen/native/cuda/MaxUnpooling.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/MaxUnpooling.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/MemoryAccess.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/MemoryAccess.cuh) | CUDA source/header; notable declarations: static_unroll, vectorized_load_helper, vectorized_templated_load_helper, unroll_load_helper, multi_outputs_store_helper, LoadWithoutCast, LoadWithCast, StoreWithoutCast |
| [`aten/src/ATen/native/cuda/MiscUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/MiscUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/MixedDtypesLinear.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/MixedDtypesLinear.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/MultiLabelMarginCriterion.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/MultiLabelMarginCriterion.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/MultiMarginLoss.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/MultiMarginLoss.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/MultiTensorApply.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/MultiTensorApply.cuh) | CUDA source/header; notable declarations: TensorListMetadata, TensorListScalarListMetadata, FusedOptimizerTensorListMetadata |
| [`aten/src/ATen/native/cuda/MultinomialKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/MultinomialKernel.cu) | CUDA source/header; notable declarations: multinomial_with_replacement_stub |
| [`aten/src/ATen/native/cuda/NLLLoss2d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/NLLLoss2d.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/NaiveConvolutionTranspose2d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/NaiveConvolutionTranspose2d.cu) | CUDA source/header; notable declarations: slow_conv_transpose2d_structured_cuda |
| [`aten/src/ATen/native/cuda/NaiveConvolutionTranspose3d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/NaiveConvolutionTranspose3d.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/NaiveDilatedConvolution.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/NaiveDilatedConvolution.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/Nonzero.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Nonzero.cu) | CUDA source/header; notable declarations: NonZeroOp, TensorDims |
| [`aten/src/ATen/native/cuda/Normalization.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Normalization.cu) | CUDA source/header; notable declarations: Impl |
| [`aten/src/ATen/native/cuda/Normalization.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Normalization.cuh) | CUDA source/header; notable declarations: Float2, GradOp, SumReduceOp, InvStd, Var |
| [`aten/src/ATen/native/cuda/PersistentSoftmax.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/PersistentSoftmax.cuh) | CUDA source/header; notable declarations: Add, Max |
| [`aten/src/ATen/native/cuda/PhiloxDistribution.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/PhiloxDistribution.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/PhiloxKeySplit.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/PhiloxKeySplit.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/PointwiseOpsKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/PointwiseOpsKernel.cu) | CUDA source/header; notable declarations: addcdiv_stub, addcmul_stub, smooth_l1_backward_stub, huber_backward_stub, mse_backward_stub |
| [`aten/src/ATen/native/cuda/Pow.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Pow.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/PowKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/PowKernel.cu) | CUDA source/header; notable declarations: pow_tensor_tensor_stub, pow_tensor_scalar_stub |
| [`aten/src/ATen/native/cuda/QuantizeTensor.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/QuantizeTensor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/RNN.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/RNN.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/Randperm.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Randperm.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/Randperm.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Randperm.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/RangeFactories.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/RangeFactories.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/RecordStream.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/RecordStream.cu) | CUDA source/header; notable declarations: c10 |
| [`aten/src/ATen/native/cuda/Reduce.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Reduce.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/Reduce.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Reduce.cuh) | CUDA source/header; notable declarations: mnt_wrapper, ReduceConfig, func_wrapper_t, ReduceJitOp, ReduceOp, AccumulationBuffer |
| [`aten/src/ATen/native/cuda/ReduceAMinMaxKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ReduceAMinMaxKernel.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/ReduceArgMaxKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ReduceArgMaxKernel.cu) | CUDA source/header; notable declarations: argmax_stub |
| [`aten/src/ATen/native/cuda/ReduceArgMinKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ReduceArgMinKernel.cu) | CUDA source/header; notable declarations: argmin_stub |
| [`aten/src/ATen/native/cuda/ReduceLogicKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ReduceLogicKernel.cu) | CUDA source/header; notable declarations: and_stub, or_stub |
| [`aten/src/ATen/native/cuda/ReduceMaxValuesKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ReduceMaxValuesKernel.cu) | CUDA source/header; notable declarations: MaxNanFunctor, max_values_stub |
| [`aten/src/ATen/native/cuda/ReduceMinValuesKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ReduceMinValuesKernel.cu) | CUDA source/header; notable declarations: MinNanFunctor, min_values_stub |
| [`aten/src/ATen/native/cuda/ReduceMomentKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ReduceMomentKernel.cu) | CUDA source/header; notable declarations: std_var_stub, mean_stub |
| [`aten/src/ATen/native/cuda/ReduceNormKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ReduceNormKernel.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/ReduceOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ReduceOps.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/ReduceOps.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ReduceOps.h) | C/C++ source/header; notable declarations: TensorIterator, Scalar |
| [`aten/src/ATen/native/cuda/ReduceSumProdKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ReduceSumProdKernel.cu) | CUDA source/header; notable declarations: sum_functor, nansum_functor, nansum_functor_complex, prod_functor, xor_sum_functor, sum_stub, nansum_stub, prod_stub |
| [`aten/src/ATen/native/cuda/ReflectionPad.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ReflectionPad.cu) | CUDA source/header; notable declarations: reflection_pad1d_out_cuda, reflection_pad1d_backward_out_cuda, reflection_pad3d_out_cuda, reflection_pad3d_backward_out_cuda |
| [`aten/src/ATen/native/cuda/RenormKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/RenormKernel.cu) | CUDA source/header; notable declarations: renorm_scale_factor_stub |
| [`aten/src/ATen/native/cuda/Repeat.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Repeat.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/ReplicationPadding.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ReplicationPadding.cu) | CUDA source/header; notable declarations: replication_pad1d_out_cuda, replication_pad1d_backward_out_cuda, replication_pad2d_out_cuda, replication_pad3d_out_cuda |
| [`aten/src/ATen/native/cuda/Resize.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Resize.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/Resize.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Resize.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/RowwiseScaledMM.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/RowwiseScaledMM.cu) | CUDA source/header; notable declarations: Schedule |
| [`aten/src/ATen/native/cuda/RowwiseScaledMM.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/RowwiseScaledMM.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/RreluWithNoise.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/RreluWithNoise.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/ScaledBlas.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ScaledBlas.cpp) | C/C++ source/header; notable declarations: cublasCommonArgs, ScaledGemmEpilogue, _scaled_mm_cuda_v2_out, _scaled_addmm_cuda_out |
| [`aten/src/ATen/native/cuda/ScaledBlasDeviceUtils.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ScaledBlasDeviceUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/ScaledBlasDeviceUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ScaledBlasDeviceUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/ScaledGroupMM.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ScaledGroupMM.cu) | CUDA source/header; notable declarations: Schedule |
| [`aten/src/ATen/native/cuda/ScaledGroupMM.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ScaledGroupMM.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/ScanKernels.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ScanKernels.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/ScanKernels.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ScanKernels.h) | C/C++ source/header; notable declarations: TensorBase |
| [`aten/src/ATen/native/cuda/ScanUtils.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ScanUtils.cuh) | CUDA source/header; notable declarations: BinaryFunction, Traits, alignas, Strategy, Plan |
| [`aten/src/ATen/native/cuda/ScatterGatherKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ScatterGatherKernel.cu) | CUDA source/header; notable declarations: ReduceMultiply, ReduceAdd, ReduceMean, ReduceMinimum, ReduceMaximum, TensorAssign, _cuda_scatter_gather_internal_kernel, cuda_scatter_gather_base_kernel |
| [`aten/src/ATen/native/cuda/SegmentReduce.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/SegmentReduce.cu) | CUDA source/header; notable declarations: CustomMax, CustomSum, CustomProd, CustomMin, _segment_reduce_lengths_stub, _segment_reduce_offsets_stub, _segment_reduce_lengths_backward_stub, _segment_reduce_offsets_… |
| [`aten/src/ATen/native/cuda/Shape.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Shape.cu) | CUDA source/header; notable declarations: CatArrIndexToOffset, TensorSizeStride, CatArrInputTensorMetadata, cat_out_cuda |
| [`aten/src/ATen/native/cuda/SoftMax.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/SoftMax.cu) | CUDA source/header; notable declarations: LogSoftMaxForwardEpilogue, LogSoftMaxBackwardEpilogue, SoftMaxForwardEpilogue, SoftMaxBackwardEpilogue, SoftMaxForwardWithMulEpilogue, Add, Max, MaxFloat |
| [`aten/src/ATen/native/cuda/Sort.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Sort.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/Sort.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Sort.cu) | CUDA source/header; notable declarations: SmallBitonicSort, WarpMergeSort, MediumRadixSort |
| [`aten/src/ATen/native/cuda/Sort.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Sort.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/SortImpl.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/SortImpl.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/SortStable.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/SortStable.cu) | CUDA source/header; notable declarations: offset_t |
| [`aten/src/ATen/native/cuda/SortStable.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/SortStable.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/SortUtils.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/SortUtils.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/Sorting.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Sorting.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/Sorting.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Sorting.cu) | CUDA source/header; notable declarations: KthValueLauncher, MedianLauncher |
| [`aten/src/ATen/native/cuda/Sorting.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Sorting.h) | C/C++ source/header; notable declarations: TensorBase |
| [`aten/src/ATen/native/cuda/SortingCommon.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/SortingCommon.cuh) | CUDA source/header; notable declarations: GTOp, LTOp, SliceComp, GlobalIndexToPerSliceIndex |
| [`aten/src/ATen/native/cuda/SortingRadixSelect.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/SortingRadixSelect.cuh) | CUDA source/header; notable declarations: TopKTypeConfig, RegKey |
| [`aten/src/ATen/native/cuda/SparseBinaryOpIntersectionKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/SparseBinaryOpIntersectionKernel.cu) | CUDA source/header; notable declarations: CUDAKernelLauncher, MulOp, RhsProjOp, LhsProjOp, CUDAValueSelectionIntersectionKernel |
| [`aten/src/ATen/native/cuda/SparseMM.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/SparseMM.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/SpectralOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/SpectralOps.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/SpectralOps.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/SpectralOps.cu) | CUDA source/header; notable declarations: HermitianSymmetryOffsetCalculator, fft_fill_with_conjugate_symmetry_stub |
| [`aten/src/ATen/native/cuda/StepKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/StepKernel.cu) | CUDA source/header; notable declarations: nextafter_stub, heaviside_stub |
| [`aten/src/ATen/native/cuda/SummaryOps.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/SummaryOps.cu) | CUDA source/header; notable declarations: CUDAHistogramMemoryType |
| [`aten/src/ATen/native/cuda/TensorCompare.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/TensorCompare.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/TensorCompare.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/TensorCompare.cu) | CUDA source/header; notable declarations: Msg, where_kernel, isposinf_stub, isneginf_stub, clamp_stub, clamp_scalar_stub, clamp_min_scalar_stub, clamp_max_scalar_stub |
| [`aten/src/ATen/native/cuda/TensorFactories.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/TensorFactories.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/TensorModeKernel.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/TensorModeKernel.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/TensorModeKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/TensorModeKernel.cu) | CUDA source/header; notable declarations: ModeImpl, EqualsMode |
| [`aten/src/ATen/native/cuda/TensorModeKernel.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/TensorModeKernel.cuh) | CUDA source/header; notable declarations: ModeUnsignedBoolPair, ModeUnsignedPair, MaxOp, MaxIndexOp |
| [`aten/src/ATen/native/cuda/TensorModeKernel.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/TensorModeKernel.h) | C/C++ source/header; notable declarations: TensorBase |
| [`aten/src/ATen/native/cuda/TensorShape.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/TensorShape.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/TensorShapeCUDA.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/TensorShapeCUDA.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/TensorTopK.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/TensorTopK.cpp) | C/C++ source/header; notable declarations: topk_out_cuda |
| [`aten/src/ATen/native/cuda/TensorTopK.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/TensorTopK.cu) | CUDA source/header; notable declarations: AddOp, BlockIdxToKey |
| [`aten/src/ATen/native/cuda/TensorTopK.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/TensorTopK.h) | C/C++ source/header; notable declarations: TensorBase |
| [`aten/src/ATen/native/cuda/TensorTransformations.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/TensorTransformations.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/TmaScatterKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/TmaScatterKernel.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/TriangularOps.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/TriangularOps.cu) | CUDA source/header; notable declarations: tril_cuda, triu_cuda |
| [`aten/src/ATen/native/cuda/UnaryComplexKernels.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryComplexKernels.cu) | CUDA source/header; notable declarations: angle_stub, conj_physical_stub |
| [`aten/src/ATen/native/cuda/UnaryFractionKernels.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryFractionKernels.cu) | CUDA source/header; notable declarations: ceil_stub, frac_stub, floor_stub, reciprocal_stub, round_stub, round_decimals_stub, trunc_stub |
| [`aten/src/ATen/native/cuda/UnaryGammaKernels.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryGammaKernels.cu) | CUDA source/header; notable declarations: digamma_stub, polygamma_stub, lgamma_stub |
| [`aten/src/ATen/native/cuda/UnaryGeometricAcosKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryGeometricAcosKernel.cu) | CUDA source/header; notable declarations: acos_stub |
| [`aten/src/ATen/native/cuda/UnaryGeometricAcoshKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryGeometricAcoshKernel.cu) | CUDA source/header; notable declarations: acosh_stub |
| [`aten/src/ATen/native/cuda/UnaryGeometricAsinKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryGeometricAsinKernel.cu) | CUDA source/header; notable declarations: asin_stub |
| [`aten/src/ATen/native/cuda/UnaryGeometricAsinhKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryGeometricAsinhKernel.cu) | CUDA source/header; notable declarations: asinh_stub |
| [`aten/src/ATen/native/cuda/UnaryGeometricAtanKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryGeometricAtanKernel.cu) | CUDA source/header; notable declarations: atan_stub |
| [`aten/src/ATen/native/cuda/UnaryGeometricAtanhKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryGeometricAtanhKernel.cu) | CUDA source/header; notable declarations: atanh_stub |
| [`aten/src/ATen/native/cuda/UnaryGeometricCosKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryGeometricCosKernel.cu) | CUDA source/header; notable declarations: cos_stub |
| [`aten/src/ATen/native/cuda/UnaryGeometricCoshKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryGeometricCoshKernel.cu) | CUDA source/header; notable declarations: cosh_stub |
| [`aten/src/ATen/native/cuda/UnaryGeometricSinKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryGeometricSinKernel.cu) | CUDA source/header; notable declarations: sin_stub |
| [`aten/src/ATen/native/cuda/UnaryGeometricSinhKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryGeometricSinhKernel.cu) | CUDA source/header; notable declarations: sinh_stub |
| [`aten/src/ATen/native/cuda/UnaryGeometricTanKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryGeometricTanKernel.cu) | CUDA source/header; notable declarations: tan_stub |
| [`aten/src/ATen/native/cuda/UnaryGeometricTanhKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryGeometricTanhKernel.cu) | CUDA source/header; notable declarations: tanh_stub |
| [`aten/src/ATen/native/cuda/UnaryLogKernels.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryLogKernels.cu) | CUDA source/header; notable declarations: log_stub, log10_stub, log2_stub, log1p_stub |
| [`aten/src/ATen/native/cuda/UnaryOpsKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnaryOpsKernel.cu) | CUDA source/header; notable declarations: bitwise_not_stub, exp_stub, expm1_stub, rsqrt_stub, sqrt_stub, nan_to_num_stub, frexp_stub |
| [`aten/src/ATen/native/cuda/UnarySignKernels.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnarySignKernels.cu) | CUDA source/header; notable declarations: logical_not_stub, neg_stub, sign_stub, signbit_stub, sgn_stub |
| [`aten/src/ATen/native/cuda/UnarySpecialOpsKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnarySpecialOpsKernel.cu) | CUDA source/header; notable declarations: exp2_stub, i0_stub, special_i0e_stub, special_i1_stub, special_i1e_stub, sigmoid_stub, sinc_stub, logit_stub |
| [`aten/src/ATen/native/cuda/UnfoldBackwardKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UnfoldBackwardKernel.cu) | CUDA source/header; notable declarations: unfold_backward_stub |
| [`aten/src/ATen/native/cuda/Unique.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/Unique.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/UniqueCub.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UniqueCub.cu) | CUDA source/header; notable declarations: LoadBoolOp, UniqueCub, MapNumberOfTrueValues |
| [`aten/src/ATen/native/cuda/UniqueCub.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UniqueCub.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/UpSample.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UpSample.cuh) | CUDA source/header; notable declarations: BilinearFilterFunctor, BicubicFilterFunctor |
| [`aten/src/ATen/native/cuda/UpSampleBicubic2d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UpSampleBicubic2d.cu) | CUDA source/header; notable declarations: upsample_bicubic2d_out_cuda, upsample_bicubic2d_backward_out_cuda |
| [`aten/src/ATen/native/cuda/UpSampleBilinear2d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UpSampleBilinear2d.cu) | CUDA source/header; notable declarations: upsample_bilinear2d_out_cuda, upsample_bilinear2d_backward_out_cuda, _upsample_bilinear2d_aa_out_cuda, _upsample_bilinear2d_aa_backward_out_cuda, _upsample_bicubic2d_aa… |
| [`aten/src/ATen/native/cuda/UpSampleLinear1d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UpSampleLinear1d.cu) | CUDA source/header; notable declarations: upsample_linear1d_out_cuda, upsample_linear1d_backward_out_cuda |
| [`aten/src/ATen/native/cuda/UpSampleNearest1d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UpSampleNearest1d.cu) | CUDA source/header; notable declarations: upsample_nearest1d_out_cuda, _upsample_nearest_exact1d_out_cuda, upsample_nearest1d_backward_out_cuda, _upsample_nearest_exact1d_backward_out_cuda |
| [`aten/src/ATen/native/cuda/UpSampleNearest2d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UpSampleNearest2d.cu) | CUDA source/header; notable declarations: upsample_nearest2d_out_cuda, _upsample_nearest_exact2d_out_cuda, upsample_nearest2d_backward_out_cuda, _upsample_nearest_exact2d_backward_out_cuda |
| [`aten/src/ATen/native/cuda/UpSampleNearest3d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UpSampleNearest3d.cu) | CUDA source/header; notable declarations: upsample_nearest3d_out_cuda, _upsample_nearest_exact3d_out_cuda, upsample_nearest3d_backward_out_cuda, _upsample_nearest_exact3d_backward_out_cuda |
| [`aten/src/ATen/native/cuda/UpSampleTrilinear3d.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/UpSampleTrilinear3d.cu) | CUDA source/header; notable declarations: upsample_trilinear3d_out_cuda, upsample_trilinear3d_backward_out_cuda |
| [`aten/src/ATen/native/cuda/ValidateCompressedIndicesKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ValidateCompressedIndicesKernel.cu) | CUDA source/header; notable declarations: CUDAKernelLauncher |
| [`aten/src/ATen/native/cuda/WeightNorm.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/WeightNorm.cu) | CUDA source/header; notable declarations: ReduceAdd |
| [`aten/src/ATen/native/cuda/ZetaKernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/ZetaKernel.cu) | CUDA source/header; notable declarations: zeta_stub |
| [`aten/src/ATen/native/cuda/airy_ai.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/airy_ai.cu) | CUDA source/header; notable declarations: special_airy_ai_stub |
| [`aten/src/ATen/native/cuda/bessel_j0.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/bessel_j0.cu) | CUDA source/header; notable declarations: special_bessel_j0_stub |
| [`aten/src/ATen/native/cuda/bessel_j1.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/bessel_j1.cu) | CUDA source/header; notable declarations: special_bessel_j1_stub |
| [`aten/src/ATen/native/cuda/bessel_y0.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/bessel_y0.cu) | CUDA source/header; notable declarations: special_bessel_y0_stub |
| [`aten/src/ATen/native/cuda/bessel_y1.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/bessel_y1.cu) | CUDA source/header; notable declarations: special_bessel_y1_stub |
| [`aten/src/ATen/native/cuda/block_reduce.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/block_reduce.cuh) | CUDA source/header; notable declarations: Block1D, Block2D |
| [`aten/src/ATen/native/cuda/chebyshev_polynomial_t.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/chebyshev_polynomial_t.cu) | CUDA source/header; notable declarations: chebyshev_polynomial_t_stub |
| [`aten/src/ATen/native/cuda/chebyshev_polynomial_u.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/chebyshev_polynomial_u.cu) | CUDA source/header; notable declarations: chebyshev_polynomial_u_stub |
| [`aten/src/ATen/native/cuda/chebyshev_polynomial_v.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/chebyshev_polynomial_v.cu) | CUDA source/header; notable declarations: chebyshev_polynomial_v_stub |
| [`aten/src/ATen/native/cuda/chebyshev_polynomial_w.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/chebyshev_polynomial_w.cu) | CUDA source/header; notable declarations: chebyshev_polynomial_w_stub |
| [`aten/src/ATen/native/cuda/cuBlasCommonArgs.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cuBlasCommonArgs.h) | C/C++ source/header; notable declarations: cublasCommonArgs |
| [`aten/src/ATen/native/cuda/cutlass_common.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_common.cuh) | CUDA source/header; notable declarations: enable_2x_kernel_for_sm89, enable_3x_kernel_for_sm9x, enable_3x_kernel_for_sm10, enable_3x_kernel_for_sm10_or_later |
| [`aten/src/ATen/native/cuda/fused_adagrad_impl.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/fused_adagrad_impl.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/fused_adagrad_impl.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/fused_adagrad_impl.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/fused_adagrad_utils.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/fused_adagrad_utils.cuh) | CUDA source/header; notable declarations: FusedAdagradMathFunctor |
| [`aten/src/ATen/native/cuda/fused_adam_amsgrad_impl.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/fused_adam_amsgrad_impl.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/fused_adam_amsgrad_impl.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/fused_adam_amsgrad_impl.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/fused_adam_impl.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/fused_adam_impl.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/fused_adam_impl.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/fused_adam_impl.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/fused_adam_utils.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/fused_adam_utils.cuh) | CUDA source/header; notable declarations: FusedAdamMathFunctor, FusedAdamMathFunctorMP |
| [`aten/src/ATen/native/cuda/fused_adamw_amsgrad_impl.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/fused_adamw_amsgrad_impl.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/fused_adamw_amsgrad_impl.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/fused_adamw_amsgrad_impl.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/fused_adamw_impl.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/fused_adamw_impl.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/fused_adamw_impl.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/fused_adamw_impl.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/group_norm_kernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/group_norm_kernel.cu) | CUDA source/header; notable declarations: GroupNormKernel, GroupNormBackwardKernel |
| [`aten/src/ATen/native/cuda/hermite_polynomial_h.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/hermite_polynomial_h.cu) | CUDA source/header; notable declarations: hermite_polynomial_h_stub |
| [`aten/src/ATen/native/cuda/hermite_polynomial_he.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/hermite_polynomial_he.cu) | CUDA source/header; notable declarations: hermite_polynomial_he_stub |
| [`aten/src/ATen/native/cuda/im2col.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/im2col.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/int4mm.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/int4mm.cu) | CUDA source/header; notable declarations: __align__, KReductionType, ALayout_RM, BLayout_TC_int4, RocmMmaCdna, RocmMmaGfx12, RocmMmaGfx1250, RocmMmaGfx11 |
| [`aten/src/ATen/native/cuda/int8mm.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/int8mm.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/jit_utils.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/jit_utils.cpp) | C/C++ source/header; notable declarations: __numeric_type, __promote_imp, __promote, ScalarType, Array, alignas, LoadImpl, is_complex |
| [`aten/src/ATen/native/cuda/jit_utils.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/jit_utils.h) | C/C++ source/header; notable declarations: BinaryFuncVariant, NvrtcFunction, KernelDescriptor, delayed_false |
| [`aten/src/ATen/native/cuda/laguerre_polynomial_l.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/laguerre_polynomial_l.cu) | CUDA source/header; notable declarations: laguerre_polynomial_l_stub |
| [`aten/src/ATen/native/cuda/layer_norm_kernel.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/layer_norm_kernel.cu) | CUDA source/header; notable declarations: alignas, WelfordDataLN, LayerNormKernel, LayerNormBackwardKernel |
| [`aten/src/ATen/native/cuda/legendre_polynomial_p.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/legendre_polynomial_p.cu) | CUDA source/header; notable declarations: legendre_polynomial_p_stub |

</details>
