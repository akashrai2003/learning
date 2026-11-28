# Component 017: aten/src/ATen/native/quantized / direct files, cuda, cudnn

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 38 · **Common types:** `.cpp` 21, `.h` 9, `.cu` 7, `.md` 1

## Responsibility and collaboration

ATen defines operator metadata, tensor/core behavior and backend-native execution. It depends on c10 for devices, dispatch keys, ownership and errors; torchgen/tools/autograd generate wrappers from source metadata; tests exercise cross-backend contracts.

**Exact scope:** `aten/src/ATen/native/quantized`, `aten/src/ATen/native/quantized/cuda`, `aten/src/ATen/native/quantized/cudnn`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**ATen operator and backend flow:** For an operator or backend change, follow the operator schema/declaration into torchgen metadata and generated wrappers, then through c10 dispatcher registration and DispatchKeySet selection to the selected ATen implementation. Keep shape/meta behavior and alias/mutation contracts aligned with the backend kernel; compare CPU and device paths when both exist, then read the closest operator/backend tests. This scope participates in that route at the layer named by its exact paths and file hints.

**Scope-specific walk:** Quantized operator files define quantizer/tensor semantics and backend adapters. Follow scale/zero-point and dtype invariants through the operator implementation, then inspect CPU kernels/QNNPACK (components 018–020) and quantization tests before changing arithmetic.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [003](../components/003-aten-direct-files-tools.md), [005](../components/005-aten-src-aten-core-cpu.md), [009](../components/009-aten-src-aten-native-cpu-cudnn-hip-kleidiai-more.md), [033](../components/033-repository-root-torchgen.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 4](../README.md#phase-4). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`aten/src/ATen/native/quantized/Copy.h` — quantized_copy_from_float_()](<../../../../OSS/pytorch/aten/src/ATen/native/quantized/Copy.h#L7>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/quantized/Copy.h#L7)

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
| [`aten/src/ATen/native/quantized/AffineQuantizer.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/AffineQuantizer.cpp) | C/C++ source/header; notable declarations: quantize_tensor_per_tensor_affine_stub, quantize_tensor_per_channel_affine_stub, quantize_tensor_per_channel_float_qparams_stub, dequantize_tensor_per_tensor_affine_st… |
| [`aten/src/ATen/native/quantized/AffineQuantizer.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/AffineQuantizer.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/AffineQuantizerBase.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/AffineQuantizerBase.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/AffineQuantizerBase.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/AffineQuantizerBase.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/ConvUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/ConvUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/Copy.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/Copy.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/Copy.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/Copy.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/FakeQuantAffine.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/FakeQuantAffine.h) | C/C++ source/header; notable declarations: TensorIterator |
| [`aten/src/ATen/native/quantized/FakeQuantPerChannelAffine.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/FakeQuantPerChannelAffine.cpp) | C/C++ source/header; notable declarations: fake_quant_per_channel_cachemask_stub, fake_quant_grad_learnable_channel_stub |
| [`aten/src/ATen/native/quantized/FakeQuantPerTensorAffine.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/FakeQuantPerTensorAffine.cpp) | C/C++ source/header; notable declarations: fake_quant_tensor_cachemask_stub, fake_quant_grad_learnable_tensor_stub, fake_quant_tensor_cachemask_tensor_qparams_stub |
| [`aten/src/ATen/native/quantized/IndexKernel.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/IndexKernel.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/PackedParams.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/PackedParams.h) | C/C++ source/header; notable declarations: LinearPackedParamsBase, ConvPackedParamsBase |
| [`aten/src/ATen/native/quantized/QTensor.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/QTensor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/README.md`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/README.md) | Documentation: Implementing native quantized ops; Step 0. Implement the quantized function; Step 1. Define the schema; Step 2. Register the implementation; opening: The quantized folder holds the implementation… |
| [`aten/src/ATen/native/quantized/TensorAdvancedIndexing.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/TensorAdvancedIndexing.cpp) | C/C++ source/header; notable declarations: masked_fill_kernel_quantized_stub, index_put_kernel_quantized_stub, index_put_with_sort_quantized_stub |
| [`aten/src/ATen/native/quantized/TensorCompare.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/TensorCompare.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/TensorFactories.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/TensorFactories.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cuda/Activation.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cuda/Activation.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cuda/Activation.cu`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cuda/Activation.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cuda/AffineQuantizer.cu`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cuda/AffineQuantizer.cu) | CUDA source/header; notable declarations: quantize_tensor_per_tensor_affine_stub, dequantize_tensor_per_tensor_affine_stub, quantize_tensor_per_channel_affine_stub, dequantize_tensor_per_channel_affine_stub, qu… |
| [`aten/src/ATen/native/quantized/cuda/EmbeddingBag.cu`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cuda/EmbeddingBag.cu) | CUDA source/header; notable declarations: quantized |
| [`aten/src/ATen/native/quantized/cuda/FakeQuantizeCore.cu`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cuda/FakeQuantizeCore.cu) | CUDA source/header; notable declarations: fake_quant_tensor_cachemask_stub, fake_quant_tensor_cachemask_tensor_qparams_stub, fake_quant_grad_learnable_tensor_stub, fake_quant_per_channel_cachemask_stub, fake_qu… |
| [`aten/src/ATen/native/quantized/cuda/FusedObsFakeQuant.cu`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cuda/FusedObsFakeQuant.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cuda/IntReprQuant.cu`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cuda/IntReprQuant.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cuda/MakePerTensorQuantizedTensor.cu`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cuda/MakePerTensorQuantizedTensor.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cudnn/BinaryOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cudnn/BinaryOps.cpp) | C/C++ source/header; notable declarations: AddParams, CacheKey, quantized |
| [`aten/src/ATen/native/quantized/cudnn/Conv.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cudnn/Conv.cpp) | C/C++ source/header; notable declarations: CacheKey, QConv1dInt8, QConvInt8, quantized |
| [`aten/src/ATen/native/quantized/cudnn/ConvPrepack.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cudnn/ConvPrepack.cpp) | C/C++ source/header; notable declarations: QConvPackWeightInt8Cudnn, QConv1dPackWeightInt8Cudnn, quantized |
| [`aten/src/ATen/native/quantized/cudnn/ConvUnpackImpl.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cudnn/ConvUnpackImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cudnn/Linear.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cudnn/Linear.cpp) | C/C++ source/header; notable declarations: LinearParams, CacheKey, QLinearInt8, quantized |
| [`aten/src/ATen/native/quantized/cudnn/LinearPrepack.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cudnn/LinearPrepack.cpp) | C/C++ source/header; notable declarations: QLinearPackWeightInt8Cudnn, quantized |
| [`aten/src/ATen/native/quantized/cudnn/LinearUnpackImpl.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cudnn/LinearUnpackImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/cudnn/Pooling.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cudnn/Pooling.cpp) | C/C++ source/header; notable declarations: QMaxPool_arr_args, quantized |
| [`aten/src/ATen/native/quantized/cudnn/utils.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/cudnn/utils.h) | C/C++ source/header; notable declarations: PackedLinearWeightCudnn, PackedConvWeightCudnn |
| [`aten/src/ATen/native/quantized/library.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/library.cpp) | C/C++ source/header; notable declarations: quantized, _quantized, onednn |
| [`aten/src/ATen/native/quantized/library.h`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/library.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/quantized/qconv_unpack.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/qconv_unpack.cpp) | C/C++ source/header; notable declarations: QConvUnpackWeightsInt8, QConv1dUnpackWeightsInt8, QConvStride, QConvPadding, QConvOutputPadding, QConvDilation, QConvGroups, QConvTranspose |
| [`aten/src/ATen/native/quantized/qlinear_unpack.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/quantized/qlinear_unpack.cpp) | C/C++ source/header; notable declarations: QLinearUnpackWeightInt8, QLinearUnpackWeightFp16, QLinearUnpackWeightInt8Legacy, QLinearUnpackWeightFp16Legacy, quantized |

</details>
