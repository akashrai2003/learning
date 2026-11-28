# Component 010: aten/src/ATen/native / direct files, ao_sparse

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 254 · **Common types:** `.cpp` 143, `.h` 106, `.yaml` 3, `.md` 1, `[no extension]` 1

## Responsibility and collaboration

ATen defines operator metadata, tensor/core behavior and backend-native execution. It depends on c10 for devices, dispatch keys, ownership and errors; torchgen/tools/autograd generate wrappers from source metadata; tests exercise cross-backend contracts.

**Exact scope:** `aten/src/ATen/native`, `aten/src/ATen/native/ao_sparse`, `aten/src/ATen/native/ao_sparse/quantized/cpu`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**ATen operator and backend flow:** For an operator or backend change, follow the operator schema/declaration into torchgen metadata and generated wrappers, then through c10 dispatcher registration and DispatchKeySet selection to the selected ATen implementation. Keep shape/meta behavior and alias/mutation contracts aligned with the backend kernel; compare CPU and device paths when both exist, then read the closest operator/backend tests. This scope participates in that route at the layer named by its exact paths and file hints.

**Scope-specific walk:** This scope contains shared native operator implementations plus sparse/quantized-adjacent functionality. Common native code establishes operator semantics; backend-specific work is delegated into components 009, 011–013 and 017–020. Follow the schema/dispatch route, then check sparse layout and mutation/alias cases in tests.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [003](../components/003-aten-direct-files-tools.md), [005](../components/005-aten-src-aten-core-cpu.md), [009](../components/009-aten-src-aten-native-cpu-cudnn-hip-kleidiai-more.md), [033](../components/033-repository-root-torchgen.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 4](../README.md#phase-4). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`aten/src/ATen/native/Pow.h` — class/struct Scalar](<../../../../OSS/pytorch/aten/src/ATen/native/Pow.h#L6>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/Pow.h#L6)
- [`aten/src/ATen/native/TestOps.cpp` — _test_optional_intlist()](<../../../../OSS/pytorch/aten/src/ATen/native/TestOps.cpp#L32>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/TestOps.cpp#L32)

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
| [`aten/src/ATen/native/Activation.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Activation.cpp) | C/C++ source/header; notable declarations: elu_out, elu_backward_out, silu_out, silu_backward_out, mish_out, softplus_out, softplus_backward_out, leaky_relu_out |
| [`aten/src/ATen/native/Activation.h`](../../../../OSS/pytorch/aten/src/ATen/native/Activation.h) | C/C++ source/header; notable declarations: Scalar, TensorIterator, TensorIteratorBase, TensorBase |
| [`aten/src/ATen/native/AdaptiveAveragePooling.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/AdaptiveAveragePooling.cpp) | C/C++ source/header; notable declarations: adaptive_avg_pool2d_kernel, adaptive_avg_pool2d_backward_kernel |
| [`aten/src/ATen/native/AdaptiveAveragePooling3d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/AdaptiveAveragePooling3d.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/AdaptiveMaxPooling2d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/AdaptiveMaxPooling2d.cpp) | C/C++ source/header; notable declarations: adaptive_max_pool2d_out_cpu, adaptive_max_pool2d_backward_out_cpu, adaptive_max_pool2d_kernel, adaptive_max_pool2d_backward_kernel |
| [`aten/src/ATen/native/AdaptiveMaxPooling3d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/AdaptiveMaxPooling3d.cpp) | C/C++ source/header; notable declarations: adaptive_max_pool3d_out_cpu, adaptive_max_pool3d_backward_out_cpu |
| [`aten/src/ATen/native/AdaptivePooling.h`](../../../../OSS/pytorch/aten/src/ATen/native/AdaptivePooling.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/AffineGridGenerator.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/AffineGridGenerator.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/AmpKernels.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/AmpKernels.cpp) | C/C++ source/header; notable declarations: _amp_foreach_non_finite_check_and_unscale_cpu_stub, _amp_update_scale_cpu_stub |
| [`aten/src/ATen/native/AmpKernels.h`](../../../../OSS/pytorch/aten/src/ATen/native/AmpKernels.h) | C/C++ source/header; notable declarations: Tensor |
| [`aten/src/ATen/native/AutogradComposite.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/AutogradComposite.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/AveragePool2d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/AveragePool2d.cpp) | C/C++ source/header; notable declarations: avg_pool2d_out_cpu, avg_pool2d_backward_out_cpu, avg_pool2d_kernel, avg_pool2d_backward_kernel |
| [`aten/src/ATen/native/AveragePool3d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/AveragePool3d.cpp) | C/C++ source/header; notable declarations: avg_pool3d_out_cpu, avg_pool3d_backward_out_cpu |
| [`aten/src/ATen/native/BatchLinearAlgebra.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/BatchLinearAlgebra.cpp) | C/C++ source/header; notable declarations: linalg_inv_ex_out, linalg_cholesky_ex_out, _linalg_solve_ex_out, linalg_lu_factor_ex_out, linalg_lu_out, lu_unpack_out, linalg_lu_solve_out, triangular_solve_out |
| [`aten/src/ATen/native/BatchLinearAlgebra.h`](../../../../OSS/pytorch/aten/src/ATen/native/BatchLinearAlgebra.h) | C/C++ source/header; notable declarations: Tensor, TensorIterator, TransposeType, LapackLstsqDriverType, lapackLstsq_impl |
| [`aten/src/ATen/native/BatchLinearAlgebraKernel.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/BatchLinearAlgebraKernel.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/BinaryOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/BinaryOps.cpp) | C/C++ source/header; notable declarations: sub_out, mul_out, div_out, div_out_mode, logit_backward_out, sigmoid_backward_out, special_xlog1py_out, special_zeta_out |
| [`aten/src/ATen/native/BinaryOps.h`](../../../../OSS/pytorch/aten/src/ATen/native/BinaryOps.h) | C/C++ source/header; notable declarations: TensorIterator, TensorIteratorBase |
| [`aten/src/ATen/native/Blas.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Blas.cpp) | C/C++ source/header; notable declarations: addmv_out_cpu |
| [`aten/src/ATen/native/BlasKernel.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/BlasKernel.cpp) | C/C++ source/header; notable declarations: vdot_op, fp16_gemv_trans_stub, bf16_gemv_trans_stub, fp16_dot_stub, bf16_dot_stub |
| [`aten/src/ATen/native/Bucketization.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Bucketization.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/BucketizationUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/BucketizationUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/CPUBlas.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/CPUBlas.cpp) | C/C++ source/header; notable declarations: BrgemmKey, PackKey, UnsafeUkernelKeyHasher, KernelCache, GemmHelper, Brgemm, Pack, gemm_stub |
| [`aten/src/ATen/native/CPUBlas.h`](../../../../OSS/pytorch/aten/src/ATen/native/CPUBlas.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/CPUFallback.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/CPUFallback.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/CPUFallback.h`](../../../../OSS/pytorch/aten/src/ATen/native/CPUFallback.h) | C/C++ source/header; notable declarations: _call_fallback_fn |
| [`aten/src/ATen/native/CanUse32BitIndexMath.h`](../../../../OSS/pytorch/aten/src/ATen/native/CanUse32BitIndexMath.h) | C/C++ source/header; notable declarations: TensorBase |
| [`aten/src/ATen/native/ChanelShuffle.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ChanelShuffle.cpp) | C/C++ source/header; notable declarations: channel_shuffle_kernel |
| [`aten/src/ATen/native/Col2Im.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Col2Im.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/ComparisonUtils.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ComparisonUtils.cpp) | C/C++ source/header; notable declarations: Tensor |
| [`aten/src/ATen/native/ComplexHelper.h`](../../../../OSS/pytorch/aten/src/ATen/native/ComplexHelper.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/CompositeRandomAccessor.h`](../../../../OSS/pytorch/aten/src/ATen/native/CompositeRandomAccessor.h) | C/C++ source/header; notable declarations: TupleInfoCPU |
| [`aten/src/ATen/native/CompositeRandomAccessorCommon.h`](../../../../OSS/pytorch/aten/src/ATen/native/CompositeRandomAccessorCommon.h) | C/C++ source/header; notable declarations: operator_brackets_proxy, references_holder, CompositeRandomAccessor |
| [`aten/src/ATen/native/Constraints.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Constraints.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/ConvUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/ConvUtils.h) | C/C++ source/header; notable declarations: ConvBackend |
| [`aten/src/ATen/native/Convolution.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Convolution.cpp) | C/C++ source/header; notable declarations: ConvParams, conv_depthwise2d_backward_stub, conv_depthwise3d_backward_stub, cudnn_convolution_backward_stub, cudnn_convolution_transpose_backward_stub, slow_conv_trans… |
| [`aten/src/ATen/native/ConvolutionMM2d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ConvolutionMM2d.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/ConvolutionMM3d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ConvolutionMM3d.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/ConvolutionMM3d.h`](../../../../OSS/pytorch/aten/src/ATen/native/ConvolutionMM3d.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/ConvolutionTBC.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ConvolutionTBC.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Copy.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Copy.cpp) | C/C++ source/header; notable declarations: copy_stub |
| [`aten/src/ATen/native/Copy.h`](../../../../OSS/pytorch/aten/src/ATen/native/Copy.h) | C/C++ source/header; notable declarations: Tensor, TensorIterator, TensorBase |
| [`aten/src/ATen/native/Correlation.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Correlation.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Cross.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Cross.cpp) | C/C++ source/header; notable declarations: linalg_cross_out, cross_stub |
| [`aten/src/ATen/native/Cross.h`](../../../../OSS/pytorch/aten/src/ATen/native/Cross.h) | C/C++ source/header; notable declarations: Tensor |
| [`aten/src/ATen/native/DilatedConvolutionUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/DilatedConvolutionUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/DilatedMaxPool2d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/DilatedMaxPool2d.cpp) | C/C++ source/header; notable declarations: max_pool2d_with_indices_out_cpu, max_pool2d_with_indices_backward_out_cpu, max_pool2d_kernel, max_pool2d_backward_kernel |
| [`aten/src/ATen/native/DilatedMaxPool3d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/DilatedMaxPool3d.cpp) | C/C++ source/header; notable declarations: max_pool3d_kernel, max_pool3d_backward_kernel |
| [`aten/src/ATen/native/DispatchStub.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/DispatchStub.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/DispatchStub.h`](../../../../OSS/pytorch/aten/src/ATen/native/DispatchStub.h) | C/C++ source/header; notable declarations: CPUCapability, ErrorType, DispatchStub, TORCH_API, RegisterCUDADispatch, RegisterXPUDispatch, RegisterHPUDispatch, RegisterMPSDispatch |
| [`aten/src/ATen/native/Distance.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Distance.cpp) | C/C++ source/header; notable declarations: pdist_forward_stub, pdist_backward_stub, cdist_stub, cdist_backward_stub |
| [`aten/src/ATen/native/Distance.h`](../../../../OSS/pytorch/aten/src/ATen/native/Distance.h) | C/C++ source/header; notable declarations: Tensor |
| [`aten/src/ATen/native/DistributionTemplates.h`](../../../../OSS/pytorch/aten/src/ATen/native/DistributionTemplates.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Distributions.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Distributions.cpp) | C/C++ source/header; notable declarations: BernoulliStub, LogNormalStub, CauchyStub, ExponentialStub, GeometricStub, UniformStub, UniformMeta, NormalStub |
| [`aten/src/ATen/native/Distributions.h`](../../../../OSS/pytorch/aten/src/ATen/native/Distributions.h) | C/C++ source/header; notable declarations: BaseSampler |
| [`aten/src/ATen/native/Dropout.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Dropout.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/ElementwiseRefMeta.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ElementwiseRefMeta.cpp) | C/C++ source/header; notable declarations: MetaDesc |
| [`aten/src/ATen/native/ElementwiseRefMeta.h`](../../../../OSS/pytorch/aten/src/ATen/native/ElementwiseRefMeta.h) | C/C++ source/header; notable declarations: ELEMENTWISE_TYPE_PROMOTION_KIND |
| [`aten/src/ATen/native/Embedding.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Embedding.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/EmbeddingBag.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/EmbeddingBag.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/EmbeddingBag.h`](../../../../OSS/pytorch/aten/src/ATen/native/EmbeddingBag.h) | C/C++ source/header; notable declarations: EmbeddingBagMode, _CallbackAndBlockSize, _EmbeddingBagKernelCacheImpl, _EmbeddingBagKernelCache |
| [`aten/src/ATen/native/Fill.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Fill.cpp) | C/C++ source/header; notable declarations: fill_stub |
| [`aten/src/ATen/native/Fill.h`](../../../../OSS/pytorch/aten/src/ATen/native/Fill.h) | C/C++ source/header; notable declarations: Scalar, Tensor, TensorIterator |
| [`aten/src/ATen/native/ForeachOpsKernels.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ForeachOpsKernels.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/ForeachUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/ForeachUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/FractionalMaxPool2d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/FractionalMaxPool2d.cpp) | C/C++ source/header; notable declarations: fractional_max_pool2d_out_cpu, fractional_max_pool2d_backward_cpu |
| [`aten/src/ATen/native/FractionalMaxPool3d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/FractionalMaxPool3d.cpp) | C/C++ source/header; notable declarations: fractional_max_pool3d_out_cpu |
| [`aten/src/ATen/native/FractionalMaxPooling.h`](../../../../OSS/pytorch/aten/src/ATen/native/FractionalMaxPooling.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/FunctionOfAMatrixUtils.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/FunctionOfAMatrixUtils.cpp) | C/C++ source/header; notable declarations: _compute_linear_combination_stub |
| [`aten/src/ATen/native/FunctionOfAMatrixUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/FunctionOfAMatrixUtils.h) | C/C++ source/header; notable declarations: TensorIterator |
| [`aten/src/ATen/native/FusedAdagrad.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/FusedAdagrad.cpp) | C/C++ source/header; notable declarations: fused_adagrad_stub |
| [`aten/src/ATen/native/FusedAdagrad.h`](../../../../OSS/pytorch/aten/src/ATen/native/FusedAdagrad.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/FusedAdam.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/FusedAdam.cpp) | C/C++ source/header; notable declarations: fused_adam_stub |
| [`aten/src/ATen/native/FusedAdam.h`](../../../../OSS/pytorch/aten/src/ATen/native/FusedAdam.h) | C/C++ source/header; notable declarations: ADAM_MODE |
| [`aten/src/ATen/native/FusedSGD.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/FusedSGD.cpp) | C/C++ source/header; notable declarations: fused_sgd_stub |
| [`aten/src/ATen/native/FusedSGD.h`](../../../../OSS/pytorch/aten/src/ATen/native/FusedSGD.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/GatedLinearUnit.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/GatedLinearUnit.cpp) | C/C++ source/header; notable declarations: glu_out, glu_stub, glu_backward_stub, glu_jvp_stub |
| [`aten/src/ATen/native/Gelu.h`](../../../../OSS/pytorch/aten/src/ATen/native/Gelu.h) | C/C++ source/header; notable declarations: GeluType |
| [`aten/src/ATen/native/GridSampler.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/GridSampler.cpp) | C/C++ source/header; notable declarations: grid_sampler_2d_cpu_kernel, grid_sampler_2d_backward_cpu_kernel |
| [`aten/src/ATen/native/GridSampler.h`](../../../../OSS/pytorch/aten/src/ATen/native/GridSampler.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/GridSamplerUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/GridSamplerUtils.h) | C/C++ source/header; notable declarations: GridSamplerInterpolation, GridSamplerPadding |
| [`aten/src/ATen/native/GroupedMMUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/GroupedMMUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Histogram.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Histogram.cpp) | C/C++ source/header; notable declarations: histogramdd_stub, histogramdd_linear_stub, histogram_select_outer_bin_edges_stub |
| [`aten/src/ATen/native/Histogram.h`](../../../../OSS/pytorch/aten/src/ATen/native/Histogram.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Im2Col.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Im2Col.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/IndexKernel.h`](../../../../OSS/pytorch/aten/src/ATen/native/IndexKernel.h) | C/C++ source/header; notable declarations: Tensor, TensorBase, TensorIterator, TensorIteratorBase, Scalar |
| [`aten/src/ATen/native/IndexingUtils.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/IndexingUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/IndexingUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/IndexingUtils.h) | C/C++ source/header; notable declarations: AdvancedIndex |
| [`aten/src/ATen/native/Integration.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Integration.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Itertools.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Itertools.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/LegacyBatching.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/LegacyBatching.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Lerp.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Lerp.cpp) | C/C++ source/header; notable declarations: lerp_Tensor, lerp_Scalar, lerp_kernel_scalar_weight, lerp_kernel_tensor_weight |
| [`aten/src/ATen/native/Lerp.h`](../../../../OSS/pytorch/aten/src/ATen/native/Lerp.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Linear.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Linear.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/LinearAlgebra.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/LinearAlgebra.cpp) | C/C++ source/header; notable declarations: KronImpl, _linalg_det_out, _linalg_slogdet_out, addmm_out_cpu, addmm_activation_out_cpu, mm_out_cpu, baddbmm_out_cpu, bmm_out_cpu |
| [`aten/src/ATen/native/LinearAlgebra.h`](../../../../OSS/pytorch/aten/src/ATen/native/LinearAlgebra.h) | C/C++ source/header; notable declarations: Scalar, TensorIterator |
| [`aten/src/ATen/native/LinearAlgebraUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/LinearAlgebraUtils.h) | C/C++ source/header; notable declarations: BroadcastLinearIndices |
| [`aten/src/ATen/native/Loss.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Loss.cpp) | C/C++ source/header; notable declarations: smooth_l1_loss_out, mse_loss_out, smooth_l1_stub, smooth_l1_backward_stub, huber_stub, huber_backward_stub, mse_stub, mse_backward_stub |
| [`aten/src/ATen/native/LossCTC.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/LossCTC.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/LossMulti.h`](../../../../OSS/pytorch/aten/src/ATen/native/LossMulti.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/LossMultiLabelMargin.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/LossMultiLabelMargin.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/LossMultiMargin.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/LossMultiMargin.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/LossNLL.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/LossNLL.cpp) | C/C++ source/header; notable declarations: nll_loss_forward_out_cpu, nll_loss_backward_out_cpu |
| [`aten/src/ATen/native/LossNLL2d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/LossNLL2d.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Math.h`](../../../../OSS/pytorch/aten/src/ATen/native/Math.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/MathBitFallThroughLists.h`](../../../../OSS/pytorch/aten/src/ATen/native/MathBitFallThroughLists.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/MathBitsFallback.h`](../../../../OSS/pytorch/aten/src/ATen/native/MathBitsFallback.h) | C/C++ source/header; notable declarations: MathOpFallback |
| [`aten/src/ATen/native/MaxPooling.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/MaxPooling.cpp) | C/C++ source/header; notable declarations: max_pool1d_stub |
| [`aten/src/ATen/native/MaxPooling.h`](../../../../OSS/pytorch/aten/src/ATen/native/MaxPooling.h) | C/C++ source/header; notable declarations: PoolingParams1D |
| [`aten/src/ATen/native/MaxUnpooling.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/MaxUnpooling.cpp) | C/C++ source/header; notable declarations: max_unpool2d_kernel, max_unpool3d_kernel |
| [`aten/src/ATen/native/Memory.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Memory.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/MetaTensor.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/MetaTensor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/NNPACK.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/NNPACK.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/NaiveConvolutionTranspose2d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/NaiveConvolutionTranspose2d.cpp) | C/C++ source/header; notable declarations: slow_conv_transpose2d_structured_cpu |
| [`aten/src/ATen/native/NaiveConvolutionTranspose3d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/NaiveConvolutionTranspose3d.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/NaiveDilatedConvolution.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/NaiveDilatedConvolution.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/NegateFallback.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/NegateFallback.cpp) | C/C++ source/header; notable declarations: NegFallback, _, aten |
| [`aten/src/ATen/native/NonEmptyUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/NonEmptyUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/NonSymbolicBC.h`](../../../../OSS/pytorch/aten/src/ATen/native/NonSymbolicBC.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Normalization.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Normalization.cpp) | C/C++ source/header; notable declarations: InvStd, Var, renorm_out, batch_norm_cpu_stub, batch_norm_cpu_collect_stats_stub, batch_norm_cpu_backward_stub, renorm_scale_factor_stub |
| [`aten/src/ATen/native/Normalization.h`](../../../../OSS/pytorch/aten/src/ATen/native/Normalization.h) | C/C++ source/header; notable declarations: BatchNormBackend |
| [`aten/src/ATen/native/Onehot.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Onehot.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/PackedSequence.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/PackedSequence.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/PadNd.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/PadNd.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Padding.h`](../../../../OSS/pytorch/aten/src/ATen/native/Padding.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/PhiloxStatelessRNG.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/PhiloxStatelessRNG.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/PhiloxStatelessRNG.h`](../../../../OSS/pytorch/aten/src/ATen/native/PhiloxStatelessRNG.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/PixelShuffle.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/PixelShuffle.cpp) | C/C++ source/header; notable declarations: pixel_shuffle_kernel, pixel_unshuffle_kernel |
| [`aten/src/ATen/native/PixelShuffle.h`](../../../../OSS/pytorch/aten/src/ATen/native/PixelShuffle.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/PointwiseOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/PointwiseOps.cpp) | C/C++ source/header; notable declarations: addcmul_out, addcdiv_out, addcmul_stub, addcdiv_stub |
| [`aten/src/ATen/native/PointwiseOps.h`](../../../../OSS/pytorch/aten/src/ATen/native/PointwiseOps.h) | C/C++ source/header; notable declarations: Scalar, TensorIterator, TensorIteratorBase |
| [`aten/src/ATen/native/Pool.h`](../../../../OSS/pytorch/aten/src/ATen/native/Pool.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Pooling.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Pooling.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/PoolingChecks.h`](../../../../OSS/pytorch/aten/src/ATen/native/PoolingChecks.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Pow.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Pow.cpp) | C/C++ source/header; notable declarations: pow_Tensor_Tensor_out, pow_Tensor_Scalar_out, pow_Scalar_out, pow_tensor_tensor_stub, pow_tensor_scalar_stub |
| [`aten/src/ATen/native/Pow.h`](../../../../OSS/pytorch/aten/src/ATen/native/Pow.h) | C/C++ source/header; notable declarations: Scalar, TensorIterator, TensorIteratorBase |
| [`aten/src/ATen/native/QuantizedLinear.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/QuantizedLinear.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/README.md`](../../../../OSS/pytorch/aten/src/ATen/native/README.md) | Documentation: Registering a function in `native_functions.yaml`; `func`; `variants`; `annotations`; opening: ATen "native" functions are the modern mechanism for adding operators and functions to ATen. Native … |
| [`aten/src/ATen/native/RNN.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/RNN.cpp) | C/C++ source/header; notable declarations: miopen_rnn_probe_result, tanh_f, relu_f, PackedSequence, CellParamsBase, CellParams, QuantizedCellParams, QuantizedCellParamsDynamic |
| [`aten/src/ATen/native/RNN.h`](../../../../OSS/pytorch/aten/src/ATen/native/RNN.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/RangeFactories.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/RangeFactories.cpp) | C/C++ source/header; notable declarations: arange_stub, linspace_stub |
| [`aten/src/ATen/native/RangeFactories.h`](../../../../OSS/pytorch/aten/src/ATen/native/RangeFactories.h) | C/C++ source/header; notable declarations: TensorIterator |
| [`aten/src/ATen/native/RangeUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/RangeUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/ReduceAllOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ReduceAllOps.cpp) | C/C++ source/header; notable declarations: min_all_stub, max_all_stub |
| [`aten/src/ATen/native/ReduceAllOps.h`](../../../../OSS/pytorch/aten/src/ATen/native/ReduceAllOps.h) | C/C++ source/header; notable declarations: Tensor |
| [`aten/src/ATen/native/ReduceOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ReduceOps.cpp) | C/C++ source/header; notable declarations: HashMode, aminmax_out, cumsum_out, cumprod_out, sum_out, prod_out, mean_out, norm_out |
| [`aten/src/ATen/native/ReduceOps.h`](../../../../OSS/pytorch/aten/src/ATen/native/ReduceOps.h) | C/C++ source/header; notable declarations: Scalar, TensorIterator, Tensor |
| [`aten/src/ATen/native/ReduceOpsUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/ReduceOpsUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/ReductionType.h`](../../../../OSS/pytorch/aten/src/ATen/native/ReductionType.h) | C/C++ source/header; notable declarations: ReductionType |
| [`aten/src/ATen/native/ReflectionPad.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ReflectionPad.cpp) | C/C++ source/header; notable declarations: reflection_pad1d_out_cpu, reflection_pad1d_backward_out_cpu, reflection_pad3d_out_cpu, reflection_pad3d_backward_out_cpu, reflection_pad1d_kernel, reflection_pad1d_bac… |
| [`aten/src/ATen/native/Repeat.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Repeat.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Repeat.h`](../../../../OSS/pytorch/aten/src/ATen/native/Repeat.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/ReplicationPadding.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ReplicationPadding.cpp) | C/C++ source/header; notable declarations: replication_pad1d_out_cpu, replication_pad1d_backward_out_cpu, replication_pad2d_out_cpu, replication_pad3d_out_cpu, replication_pad1d_kernel, replication_pad1d_backwa… |
| [`aten/src/ATen/native/Resize.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Resize.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Resize.h`](../../../../OSS/pytorch/aten/src/ATen/native/Resize.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/ResizeCommon.h`](../../../../OSS/pytorch/aten/src/ATen/native/ResizeCommon.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/RowwisePrune.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/RowwisePrune.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Scalar.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Scalar.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/ScaledBlas.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ScaledBlas.cpp) | C/C++ source/header; notable declarations: _scaled_mm_cpu_v2_out |
| [`aten/src/ATen/native/ScaledBlasUtils.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ScaledBlasUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/ScaledBlasUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/ScaledBlasUtils.h) | C/C++ source/header; notable declarations: ScaledGemmImplementation |
| [`aten/src/ATen/native/ScatterGatherChecks.h`](../../../../OSS/pytorch/aten/src/ATen/native/ScatterGatherChecks.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/SegmentReduce.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/SegmentReduce.cpp) | C/C++ source/header; notable declarations: _segment_reduce_lengths_stub, _segment_reduce_offsets_stub, _segment_reduce_lengths_backward_stub, _segment_reduce_offsets_backward_stub |
| [`aten/src/ATen/native/SegmentReduce.h`](../../../../OSS/pytorch/aten/src/ATen/native/SegmentReduce.h) | C/C++ source/header; notable declarations: Tensor |
| [`aten/src/ATen/native/ShallowCopyData.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ShallowCopyData.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/SharedReduceOps.h`](../../../../OSS/pytorch/aten/src/ATen/native/SharedReduceOps.h) | C/C++ source/header; notable declarations: WelfordData, WelfordOps, MeanOps, AbsMinOps, AbsMaxOps, NormOps, NormZeroOps, NormOneOps |
| [`aten/src/ATen/native/SobolEngineOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/SobolEngineOps.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/SobolEngineOpsUtils.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/SobolEngineOpsUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/SobolEngineOpsUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/SobolEngineOpsUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/SoftMax.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/SoftMax.cpp) | C/C++ source/header; notable declarations: softmax_cpu_out, log_softmax_cpu_out, softmax_backward_cpu_out, log_softmax_backward_cpu_out, softmax_lastdim_kernel, log_softmax_lastdim_kernel, softmax_backward_last… |
| [`aten/src/ATen/native/Sorting.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Sorting.cpp) | C/C++ source/header; notable declarations: topk_out_cpu, sort_stable_out, sort_stub, topk_stub |
| [`aten/src/ATen/native/Sorting.h`](../../../../OSS/pytorch/aten/src/ATen/native/Sorting.h) | C/C++ source/header; notable declarations: TensorBase, QUANTILE_INTERPOLATION_MODE |
| [`aten/src/ATen/native/SortingUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/SortingUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/SparseTensorUtils.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/SparseTensorUtils.cpp) | C/C++ source/header; notable declarations: flatten_indices_stub |
| [`aten/src/ATen/native/SparseTensorUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/SparseTensorUtils.h) | C/C++ source/header; notable declarations: TensorGeometryHolder |
| [`aten/src/ATen/native/SpectralOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/SpectralOps.cpp) | C/C++ source/header; notable declarations: ShapeAndDims, fft_fill_with_conjugate_symmetry_stub |
| [`aten/src/ATen/native/SpectralOpsUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/SpectralOpsUtils.h) | C/C++ source/header; notable declarations: fft_norm_mode |
| [`aten/src/ATen/native/StridedRandomAccessor.h`](../../../../OSS/pytorch/aten/src/ATen/native/StridedRandomAccessor.h) | C/C++ source/header; notable declarations: DefaultPtrTraits, RestrictPtrTraits, ConstStridedRandomAccessor, StridedRandomAccessor |
| [`aten/src/ATen/native/SummaryOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/SummaryOps.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/TensorAdvancedIndexing.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/TensorAdvancedIndexing.cpp) | C/C++ source/header; notable declarations: index_out, index_copy_out, index_add_cpu_out, index_reduce_cpu_out, gather_out, scatter_src_out, scatter_value_out, scatter_reduce_out |
| [`aten/src/ATen/native/TensorAdvancedIndexing.h`](../../../../OSS/pytorch/aten/src/ATen/native/TensorAdvancedIndexing.h) | C/C++ source/header; notable declarations: TensorIterator |
| [`aten/src/ATen/native/TensorAdvancedIndexingUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/TensorAdvancedIndexingUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/TensorCompare.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/TensorCompare.cpp) | C/C++ source/header; notable declarations: max_out, min_out, clamp_out, clamp_Tensor_out, clamp_max_out, clamp_max_Tensor_out, clamp_min_out, clamp_min_Tensor_out |
| [`aten/src/ATen/native/TensorCompare.h`](../../../../OSS/pytorch/aten/src/ATen/native/TensorCompare.h) | C/C++ source/header; notable declarations: Scalar, Tensor, TensorIterator, TensorIteratorBase, ClampLimits |
| [`aten/src/ATen/native/TensorConversions.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/TensorConversions.cpp) | C/C++ source/header; notable declarations: _convert_indices_from_coo_to_csr_structured_cpu, _convert_indices_from_csr_to_coo_structured_cpu |
| [`aten/src/ATen/native/TensorConversions.h`](../../../../OSS/pytorch/aten/src/ATen/native/TensorConversions.h) | C/C++ source/header; notable declarations: Tensor |
| [`aten/src/ATen/native/TensorDimApply.h`](../../../../OSS/pytorch/aten/src/ATen/native/TensorDimApply.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/TensorFactories.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/TensorFactories.cpp) | C/C++ source/header; notable declarations: complex_stub, polar_stub, kaiser_window_stub |
| [`aten/src/ATen/native/TensorFactories.h`](../../../../OSS/pytorch/aten/src/ATen/native/TensorFactories.h) | C/C++ source/header; notable declarations: ZeroTensorAllocator |
| [`aten/src/ATen/native/TensorIterator.h`](../../../../OSS/pytorch/aten/src/ATen/native/TensorIterator.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/TensorIteratorDynamicCasting.h`](../../../../OSS/pytorch/aten/src/ATen/native/TensorIteratorDynamicCasting.h) | C/C++ source/header; notable declarations: needs_dynamic_casting |
| [`aten/src/ATen/native/TensorIteratorReduce.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/TensorIteratorReduce.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/TensorProperties.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/TensorProperties.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/TensorProperties.h`](../../../../OSS/pytorch/aten/src/ATen/native/TensorProperties.h) | C/C++ source/header; notable declarations: TensorBase |
| [`aten/src/ATen/native/TensorShape.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/TensorShape.cpp) | C/C++ source/header; notable declarations: TransposeDim, InferUnsqueezeGeometryResult, cat_out_cpu, cat_serial_stub, stack_serial_stub |
| [`aten/src/ATen/native/TensorShape.h`](../../../../OSS/pytorch/aten/src/ATen/native/TensorShape.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/TensorTransformations.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/TensorTransformations.cpp) | C/C++ source/header; notable declarations: flip_stub |
| [`aten/src/ATen/native/TensorTransformations.h`](../../../../OSS/pytorch/aten/src/ATen/native/TensorTransformations.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/TestOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/TestOps.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/TopKImpl.h`](../../../../OSS/pytorch/aten/src/ATen/native/TopKImpl.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/TransposeType.h`](../../../../OSS/pytorch/aten/src/ATen/native/TransposeType.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/TriangularOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/TriangularOps.cpp) | C/C++ source/header; notable declarations: UpperTriangle, LowerTriangle, tril_cpu, triu_cpu |
| [`aten/src/ATen/native/TriangularOpsUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/TriangularOpsUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/TunableOp.h`](../../../../OSS/pytorch/aten/src/ATen/native/TunableOp.h) | C/C++ source/header; notable declarations: Stats, FixedSizeStack |
| [`aten/src/ATen/native/TypeProperties.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/TypeProperties.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/TypeProperties.h`](../../../../OSS/pytorch/aten/src/ATen/native/TypeProperties.h) | C/C++ source/header; notable declarations: ResultTypeState |
| [`aten/src/ATen/native/UnaryOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/UnaryOps.cpp) | C/C++ source/header; notable declarations: func_out, round_decimals_out, polygamma_out, signbit_out, sgn_out, abs_stub, angle_stub, conj_physical_stub |
| [`aten/src/ATen/native/UnaryOps.h`](../../../../OSS/pytorch/aten/src/ATen/native/UnaryOps.h) | C/C++ source/header; notable declarations: Tensor, TensorBase, TensorIteratorBase |
| [`aten/src/ATen/native/Unfold2d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Unfold2d.cpp) | C/C++ source/header; notable declarations: unfolded2d_copy_stub, unfolded2d_acc_stub |
| [`aten/src/ATen/native/Unfold2d.h`](../../../../OSS/pytorch/aten/src/ATen/native/Unfold2d.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Unfold3d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Unfold3d.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Unfold3d.h`](../../../../OSS/pytorch/aten/src/ATen/native/Unfold3d.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/UnfoldBackward.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/UnfoldBackward.cpp) | C/C++ source/header; notable declarations: unfold_backward_stub |
| [`aten/src/ATen/native/UnfoldBackward.h`](../../../../OSS/pytorch/aten/src/ATen/native/UnfoldBackward.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/Unique.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/Unique.cpp) | C/C++ source/header; notable declarations: IsUnique |
| [`aten/src/ATen/native/UpSample.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/UpSample.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/UpSample.h`](../../../../OSS/pytorch/aten/src/ATen/native/UpSample.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/UpSampleBicubic2d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/UpSampleBicubic2d.cpp) | C/C++ source/header; notable declarations: upsample_bicubic2d_out_cpu, upsample_bicubic2d_backward_out_cpu, _upsample_bicubic2d_aa_out_cpu, _upsample_bicubic2d_aa_backward_out_cpu, upsample_bicubic2d_kernel, _u… |
| [`aten/src/ATen/native/UpSampleBilinear2d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/UpSampleBilinear2d.cpp) | C/C++ source/header; notable declarations: upsample_bilinear2d_out_cpu, upsample_bilinear2d_backward_out_cpu, _upsample_bilinear2d_aa_out_cpu, _upsample_bilinear2d_aa_backward_out_cpu, upsample_bilinear2d_kerne… |
| [`aten/src/ATen/native/UpSampleInterArea2d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/UpSampleInterArea2d.cpp) | C/C++ source/header; notable declarations: _upsample_inter_area2d_out_cpu, _upsample_inter_area2d_kernel |
| [`aten/src/ATen/native/UpSampleLanczos2d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/UpSampleLanczos2d.cpp) | C/C++ source/header; notable declarations: _upsample_lanczos2d_aa_out_cpu, _upsample_lanczos2d_aa_backward_out_cpu, _upsample_lanczos2d_aa_kernel, _upsample_lanczos2d_aa_backward_kernel |
| [`aten/src/ATen/native/UpSampleLinear1d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/UpSampleLinear1d.cpp) | C/C++ source/header; notable declarations: upsample_linear1d_out_cpu, upsample_linear1d_backward_out_cpu, upsample_linear1d_kernel, upsample_linear1d_backward_kernel |
| [`aten/src/ATen/native/UpSampleNearest1d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/UpSampleNearest1d.cpp) | C/C++ source/header; notable declarations: upsample_nearest1d_out_cpu, _upsample_nearest_exact1d_out_cpu, upsample_nearest1d_backward_out_cpu, _upsample_nearest_exact1d_backward_out_cpu, upsample_nearest1d_kern… |
| [`aten/src/ATen/native/UpSampleNearest2d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/UpSampleNearest2d.cpp) | C/C++ source/header; notable declarations: upsample_nearest2d_out_cpu, _upsample_nearest_exact2d_out_cpu, upsample_nearest2d_backward_out_cpu, _upsample_nearest_exact2d_backward_out_cpu, upsample_nearest2d_kern… |
| [`aten/src/ATen/native/UpSampleNearest3d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/UpSampleNearest3d.cpp) | C/C++ source/header; notable declarations: upsample_nearest3d_out_cpu, _upsample_nearest_exact3d_out_cpu, upsample_nearest3d_backward_out_cpu, _upsample_nearest_exact3d_backward_out_cpu, upsample_nearest3d_kern… |
| [`aten/src/ATen/native/UpSampleTrilinear3d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/UpSampleTrilinear3d.cpp) | C/C++ source/header; notable declarations: upsample_trilinear3d_out_cpu, upsample_trilinear3d_backward_out_cpu, upsample_trilinear3d_kernel, upsample_trilinear3d_backward_kernel |
| [`aten/src/ATen/native/VariableMethodStubs.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/VariableMethodStubs.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/WeightNorm.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/WeightNorm.cpp) | C/C++ source/header; notable declarations: weight_norm_stub, weight_norm_backward_stub |
| [`aten/src/ATen/native/ao_sparse/README`](../../../../OSS/pytorch/aten/src/ATen/native/ao_sparse/README) | extensionless text/data; first record: For C++ implementation, there are no plans to migrate quantization kernels. For sparsity, we plan to follow the structure below: |
| [`aten/src/ATen/native/ao_sparse/library.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ao_sparse/library.cpp) | C/C++ source/header; notable declarations: sparse |
| [`aten/src/ATen/native/ao_sparse/quantized/cpu/fbgemm_utils.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ao_sparse/quantized/cpu/fbgemm_utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/ao_sparse/quantized/cpu/fbgemm_utils.h`](../../../../OSS/pytorch/aten/src/ATen/native/ao_sparse/quantized/cpu/fbgemm_utils.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/native/ao_sparse/quantized/cpu/packed_params.h`](../../../../OSS/pytorch/aten/src/ATen/native/ao_sparse/quantized/cpu/packed_params.h) | C/C++ source/header; notable declarations: LinearPackedParamsBase |
| [`aten/src/ATen/native/ao_sparse/quantized/cpu/qlinear.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ao_sparse/quantized/cpu/qlinear.cpp) | C/C++ source/header; notable declarations: QLinearInt8, sparse |
| [`aten/src/ATen/native/ao_sparse/quantized/cpu/qlinear_deserialize.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ao_sparse/quantized/cpu/qlinear_deserialize.cpp) | C/C++ source/header; notable declarations: UnsignedIndicesTypeTrait |
| [`aten/src/ATen/native/ao_sparse/quantized/cpu/qlinear_dynamic.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ao_sparse/quantized/cpu/qlinear_dynamic.cpp) | C/C++ source/header; notable declarations: QLinearDynamicInt8, sparse |
| [`aten/src/ATen/native/ao_sparse/quantized/cpu/qlinear_prepack.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ao_sparse/quantized/cpu/qlinear_prepack.cpp) | C/C++ source/header; notable declarations: QLinearPackWeightInt8, sparse |
| [`aten/src/ATen/native/ao_sparse/quantized/cpu/qlinear_serialize.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ao_sparse/quantized/cpu/qlinear_serialize.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/ao_sparse/quantized/cpu/qlinear_unpack.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/ao_sparse/quantized/cpu/qlinear_unpack.cpp) | C/C++ source/header; notable declarations: QLinearUnpackWeightInt8, sparse |
| [`aten/src/ATen/native/ao_sparse/quantized/cpu/qnnpack_utils.h`](../../../../OSS/pytorch/aten/src/ATen/native/ao_sparse/quantized/cpu/qnnpack_utils.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/native/batch_norm.h`](../../../../OSS/pytorch/aten/src/ATen/native/batch_norm.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/group_norm.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/group_norm.cpp) | C/C++ source/header; notable declarations: GroupNormKernel, GroupNormBackwardKernel |
| [`aten/src/ATen/native/group_norm.h`](../../../../OSS/pytorch/aten/src/ATen/native/group_norm.h) | C/C++ source/header; notable declarations: Tensor |
| [`aten/src/ATen/native/im2col.h`](../../../../OSS/pytorch/aten/src/ATen/native/im2col.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/im2col_shape_check.h`](../../../../OSS/pytorch/aten/src/ATen/native/im2col_shape_check.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/layer_norm.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/layer_norm.cpp) | C/C++ source/header; notable declarations: LayerNormKernel, LayerNormBackwardKernel |
| [`aten/src/ATen/native/layer_norm.h`](../../../../OSS/pytorch/aten/src/ATen/native/layer_norm.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/native_functions.yaml`](../../../../OSS/pytorch/aten/src/ATen/native/native_functions.yaml) | YAML data/config; leading keys: func, variants, manual_cpp_binding, dispatch, CompositeExplicitAutograd, autogen, CPU, CUDA |
| [`aten/src/ATen/native/prim_native_functions.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/prim_native_functions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/tags.yaml`](../../../../OSS/pytorch/aten/src/ATen/native/tags.yaml) | YAML data/config; leading keys: tag, desc |
| [`aten/src/ATen/native/ts_native_functions.yaml`](../../../../OSS/pytorch/aten/src/ATen/native/ts_native_functions.yaml) | YAML data/config; leading keys: backend, cpp_namespace, full_codegen, ir_gen, supported, symint, autograd, non_native |
| [`aten/src/ATen/native/verbose_wrapper.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/verbose_wrapper.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/verbose_wrapper.h`](../../../../OSS/pytorch/aten/src/ATen/native/verbose_wrapper.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vol2col.h`](../../../../OSS/pytorch/aten/src/ATen/native/vol2col.h) | C/C++ source/header; follow included declarations and callers |

</details>

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 04 — Tensor Math and Numerical Contracts](../../../originals/pytorch-systems-and-deployment-curriculum/modules/04-tensor-math-and-numerical-contracts.md)
- [Module 08 — Shapes, Indexing, Broadcasting, and einsum](../../../originals/pytorch-systems-and-deployment-curriculum/modules/08-shapes-indexing-broadcasting-and-einsum.md)

### Combined weekly plans
- [Week 02: Tensor shapes, layouts and C++ control flow](../../../weeks/week-02.md)
- [Week 03: Numerical reasoning, pointers and ownership](../../../weeks/week-03.md)
