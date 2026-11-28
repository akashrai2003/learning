# Component 018: aten/src/ATen/native/quantized/cpu / direct files, kernels

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 65 · **Common types:** `.cpp` 48, `.h` 16, `.md` 1

## Responsibility and collaboration

ATen defines operator metadata, tensor/core behavior and backend-native execution. It depends on c10 for devices, dispatch keys, ownership and errors; torchgen/tools/autograd generate wrappers from source metadata; tests exercise cross-backend contracts.

**Exact scope:** `aten/src/ATen/native/quantized/cpu`, `aten/src/ATen/native/quantized/cpu/kernels`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**ATen operator and backend flow:** For an operator or backend change, follow the operator schema/declaration into torchgen metadata and generated wrappers, then through c10 dispatcher registration and DispatchKeySet selection to the selected ATen implementation. Keep shape/meta behavior and alias/mutation contracts aligned with the backend kernel; compare CPU and device paths when both exist, then read the closest operator/backend tests. This scope participates in that route at the layer named by its exact paths and file hints.

**Scope-specific walk:** These are quantized CPU operator kernels and support routines. Trace quantized tensor metadata into the chosen kernel, account for requantization/saturation/rounding, and compare the reference/common implementation and tests; QNNPACK’s optimized implementations are separately mapped in components 019–020.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [003](../components/003-aten-direct-files-tools.md), [005](../components/005-aten-src-aten-core-cpu.md), [009](../components/009-aten-src-aten-native-cpu-cudnn-hip-kleidiai-more.md), [033](../components/033-repository-root-torchgen.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 4](../README.md#phase-4). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`aten/src/ATen/native/quantized/cpu/qconv.h` — class/struct QConvoneDNN](<../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qconv.h#L8>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/quantized/cpu/qconv.h#L8)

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
| [`aten/src/ATen/native/quantized/cpu/ACLUtils.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/ACLUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/ACLUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/ACLUtils.h) | C/C++ source/header; notable declarations: QuantMatmulCacheKeyIndex, QuantMatmul, DynamicQuantMatmul, StaticQuantMatmul, QuantAdd, PackedLinearWeightsACL |
| [`aten/src/ATen/native/quantized/cpu/AdaptiveAveragePooling.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/AdaptiveAveragePooling.cpp) | C/C++ source/header; notable declarations: qadaptive_avg_pool2d_nhwc_stub, qadaptive_avg_pool3d_ndhwc_stub |
| [`aten/src/ATen/native/quantized/cpu/AveragePool2d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/AveragePool2d.cpp) | C/C++ source/header; notable declarations: qavg_pool2d_nhwc_stub |
| [`aten/src/ATen/native/quantized/cpu/AveragePool3d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/AveragePool3d.cpp) | C/C++ source/header; notable declarations: qavg_pool3d_nhwc_stub |
| [`aten/src/ATen/native/quantized/cpu/BinaryOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/BinaryOps.cpp) | C/C++ source/header; notable declarations: xnn_status, qadd_relu_stub, qadd_stub, qadd_scalar_relu_stub, qadd_scalar_stub, qadd_tensor_cpu_stub, qadd_relu_tensor_cpu_stub, quantized |
| [`aten/src/ATen/native/quantized/cpu/BinaryOps.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/BinaryOps.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/ChannelShuffle.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/ChannelShuffle.cpp) | C/C++ source/header; notable declarations: QChannelShuffle |
| [`aten/src/ATen/native/quantized/cpu/EmbeddingPackedParams.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/EmbeddingPackedParams.h) | C/C++ source/header; notable declarations: EmbeddingPackedParamsBase |
| [`aten/src/ATen/native/quantized/cpu/IntReprQuant.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/IntReprQuant.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/LinearUnpackImpl.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/LinearUnpackImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/MakePerTensorQuantizedTensor.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/MakePerTensorQuantizedTensor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/Normalization.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/Normalization.cpp) | C/C++ source/header; notable declarations: qbatch_norm_stub, qbatch_norm_relu_stub, qbatch_norm_cpu_stub, quantized, onednn |
| [`aten/src/ATen/native/quantized/cpu/OnednnUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/OnednnUtils.h) | C/C++ source/header; notable declarations: CacheKeyIndex, PrimitiveCache, LinearPrimitiveCache, ConvPrimitiveCache, DeconvPrimitiveCache, PostOps, PackedLinearWeightsOnednn, PackedConvWeightsOnednn |
| [`aten/src/ATen/native/quantized/cpu/Pooling.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/Pooling.cpp) | C/C++ source/header; notable declarations: QMaxPool_arr_args, qmaxpool_2d_nhwc_stub, qmaxpool_3d_nthwc_stub, quantized |
| [`aten/src/ATen/native/quantized/cpu/QnnpackUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/QnnpackUtils.h) | C/C++ source/header; notable declarations: QnnpackOperatorDeleter, PackedLinearWeightsQnnp, PackedConvWeightsQnnp, Activation |
| [`aten/src/ATen/native/quantized/cpu/QuantUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/QuantUtils.h) | C/C++ source/header; notable declarations: TensorQuantizationParams |
| [`aten/src/ATen/native/quantized/cpu/QuantizedOps.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/QuantizedOps.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/ReduceOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/ReduceOps.cpp) | C/C++ source/header; notable declarations: qmean_inner_dim_stub, qstd_inner_dim_stub |
| [`aten/src/ATen/native/quantized/cpu/RuyUtils.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/RuyUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/RuyUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/RuyUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/Sorting.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/Sorting.cpp) | C/C++ source/header; notable declarations: qtopk_stub |
| [`aten/src/ATen/native/quantized/cpu/TensorOperators.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/TensorOperators.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/TensorShape.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/TensorShape.cpp) | C/C++ source/header; notable declarations: qcat_nhwc_stub, qcat_relu_nhwc_stub, quantized |
| [`aten/src/ATen/native/quantized/cpu/UpSampleBilinear2d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/UpSampleBilinear2d.cpp) | C/C++ source/header; notable declarations: UpsampleBilinearParamW, qupsample_bilinear2d_nhwc_stub |
| [`aten/src/ATen/native/quantized/cpu/UpSampleNearest2d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/UpSampleNearest2d.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/UpSampleNearest3d.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/UpSampleNearest3d.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/XnnpackUtils.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/XnnpackUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/XnnpackUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/XnnpackUtils.h) | C/C++ source/header; notable declarations: xnn_status |
| [`aten/src/ATen/native/quantized/cpu/conv_serialization.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/conv_serialization.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/fbgemm_utils.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/fbgemm_utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/fbgemm_utils.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/fbgemm_utils.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/native/quantized/cpu/fused_obs_fake_quant.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/fused_obs_fake_quant.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/init_qnnpack.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/init_qnnpack.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/init_qnnpack.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/init_qnnpack.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/kernels/QuantizedOpKernels.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/kernels/QuantizedOpKernels.cpp) | C/C++ source/header; notable declarations: dequantize_tensor_per_channel_affine_stub, dequantize_tensor_per_channel_float_qparams_stub, fake_quant_per_channel_cachemask_stub, qavg_pool2d_nhwc_stub, qavg_pool3d_… |
| [`aten/src/ATen/native/quantized/cpu/kernels/README.md`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/kernels/README.md) | Documentation; opening: The files in this directory are compiled multiple times for different CPU vector instruction sets (e.g. AVX, AVX2). The … |
| [`aten/src/ATen/native/quantized/cpu/qclamp.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qclamp.cpp) | C/C++ source/header; notable declarations: qclamp_stub, qclamp_min_stub, qclamp_max_stub, quantized |
| [`aten/src/ATen/native/quantized/cpu/qconv.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qconv.cpp) | C/C++ source/header; notable declarations: QConvInt8, QConvAddInt8, QConv1dInt8, QConvInt8ForBC, quantized, _quantized, onednn |
| [`aten/src/ATen/native/quantized/cpu/qconv.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qconv.h) | C/C++ source/header; notable declarations: QConvoneDNN |
| [`aten/src/ATen/native/quantized/cpu/qconv_dynamic.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qconv_dynamic.cpp) | C/C++ source/header; notable declarations: QConvDynamicInt8, QConv1dDynamicInt8, quantized |
| [`aten/src/ATen/native/quantized/cpu/qconv_prepack.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qconv_prepack.cpp) | C/C++ source/header; notable declarations: QConvPackWeightInt8, QConv1dPackWeightInt8, QConvPrepackOneDNN, quantized, _quantized, onednn |
| [`aten/src/ATen/native/quantized/cpu/qconv_unpack_impl.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qconv_unpack_impl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/qdropout.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qdropout.cpp) | C/C++ source/header; notable declarations: qdropout_stub, quantized |
| [`aten/src/ATen/native/quantized/cpu/qelu.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qelu.cpp) | C/C++ source/header; notable declarations: qelu_stub, quantized |
| [`aten/src/ATen/native/quantized/cpu/qembeddingbag.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qembeddingbag.cpp) | C/C++ source/header; notable declarations: load_output_neon, store_output_neon, add_bias_neon, KernelCache, QEmbeddingBag, QEmbedding, quantized |
| [`aten/src/ATen/native/quantized/cpu/qembeddingbag.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qembeddingbag.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/qembeddingbag_prepack.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qembeddingbag_prepack.cpp) | C/C++ source/header; notable declarations: QEmbeddingPackWeights, quantized |
| [`aten/src/ATen/native/quantized/cpu/qembeddingbag_prepack.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qembeddingbag_prepack.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cpu/qembeddingbag_unpack.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qembeddingbag_unpack.cpp) | C/C++ source/header; notable declarations: QEmbeddingUnpackWeights, quantized |
| [`aten/src/ATen/native/quantized/cpu/qgelu.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qgelu.cpp) | C/C++ source/header; notable declarations: qgelu_stub |
| [`aten/src/ATen/native/quantized/cpu/qhardsigmoid.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qhardsigmoid.cpp) | C/C++ source/header; notable declarations: qhardsigmoid_stub |
| [`aten/src/ATen/native/quantized/cpu/qhardswish.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qhardswish.cpp) | C/C++ source/header; notable declarations: qhardswish_stub, quantized |
| [`aten/src/ATen/native/quantized/cpu/qlinear.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qlinear.cpp) | C/C++ source/header; notable declarations: QLinearInt8, QLinearLeakyReluInt8, QLinearTanhInt8, QLinearInt8FusedQDQ, QLinearOnednn, quantized, _quantized, onednn |
| [`aten/src/ATen/native/quantized/cpu/qlinear.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qlinear.h) | C/C++ source/header; notable declarations: QLinearOnednn |
| [`aten/src/ATen/native/quantized/cpu/qlinear_dynamic.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qlinear_dynamic.cpp) | C/C++ source/header; notable declarations: QLinearDynamicInt8, QLinearDynamicFp16, QLinearUnpackedDynamicFp16, LinearDynamicFp16Onednn, quantized, _quantized, onednn |
| [`aten/src/ATen/native/quantized/cpu/qlinear_prepack.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qlinear_prepack.cpp) | C/C++ source/header; notable declarations: QLinearPackWeightInt8, QLinearPackWeightFp16, QLinearPackWeightInt8Legacy, QLinearPackWeightFp16Legacy, QLinearPackWeightInt8Onednn, QLinearPackWeightFp16Onednn, quant… |
| [`aten/src/ATen/native/quantized/cpu/qmatmul.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qmatmul.cpp) | C/C++ source/header; notable declarations: quantized |
| [`aten/src/ATen/native/quantized/cpu/qmul.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qmul.cpp) | C/C++ source/header; notable declarations: xnn_status, QMul, QMulOut, QMulScalar, QMulScalar2, QMulScalarOut, QMulScalarTensor, QMulScalarTensorOut |
| [`aten/src/ATen/native/quantized/cpu/qnormalization.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qnormalization.cpp) | C/C++ source/header; notable declarations: quantized_normalize_stub, quantized_groupnorm_nhwc_stub, quantized |
| [`aten/src/ATen/native/quantized/cpu/qrelu.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qrelu.cpp) | C/C++ source/header; notable declarations: QRelu6, QLeakyRelu, QPRelu, qrelu_stub, qrelu_leaky_stub, qprelu_stub, quantized |
| [`aten/src/ATen/native/quantized/cpu/qsigmoid.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qsigmoid.cpp) | C/C++ source/header; notable declarations: QSigmoid, qsigmoid_stub, quantized |
| [`aten/src/ATen/native/quantized/cpu/qsoftmax.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qsoftmax.cpp) | C/C++ source/header; notable declarations: quantized |
| [`aten/src/ATen/native/quantized/cpu/qtanh.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qtanh.cpp) | C/C++ source/header; notable declarations: qtanh_stub |
| [`aten/src/ATen/native/quantized/cpu/qthreshold.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cpu/qthreshold.cpp) | C/C++ source/header; notable declarations: qthreshold_stub, quantized |

</details>
