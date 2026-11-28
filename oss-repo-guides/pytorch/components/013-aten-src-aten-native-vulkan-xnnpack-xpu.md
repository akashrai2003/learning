# Component 013: aten/src/ATen/native / vulkan, xnnpack, xpu

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 232 · **Common types:** `.glsl` 116, `.cpp` 70, `.h` 45, `.yaml` 1

## Responsibility and collaboration

ATen defines operator metadata, tensor/core behavior and backend-native execution. It depends on c10 for devices, dispatch keys, ownership and errors; torchgen/tools/autograd generate wrappers from source metadata; tests exercise cross-backend contracts.

**Exact scope:** `aten/src/ATen/native/vulkan`, `aten/src/ATen/native/vulkan/api`, `aten/src/ATen/native/vulkan/glsl`, `aten/src/ATen/native/vulkan/impl`, `aten/src/ATen/native/vulkan/ops`, `aten/src/ATen/native/xnnpack`, `aten/src/ATen/native/xpu`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**ATen operator and backend flow:** For an operator or backend change, follow the operator schema/declaration into torchgen metadata and generated wrappers, then through c10 dispatcher registration and DispatchKeySet selection to the selected ATen implementation. Keep shape/meta behavior and alias/mutation contracts aligned with the backend kernel; compare CPU and device paths when both exist, then read the closest operator/backend tests. This scope participates in that route at the layer named by its exact paths and file hints.

**Scope-specific walk:** Vulkan, XNNPACK and XPU families bridge ATen semantics to mobile/accelerator execution. Read device/runtime registration and operator mapping before shader/library/kernel code; follow input packing, synchronization and result unpacking, then compare backend-specific tests with common native behavior.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [003](../components/003-aten-direct-files-tools.md), [005](../components/005-aten-src-aten-core-cpu.md), [009](../components/009-aten-src-aten-native-cpu-cudnn-hip-kleidiai-more.md), [033](../components/033-repository-root-torchgen.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 4](../README.md#phase-4). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`aten/src/ATen/native/vulkan/ops/Mm.h` — stage_pack_weights()](<../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Mm.h#L17>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/vulkan/ops/Mm.h#L17)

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
| [`aten/src/ATen/native/vulkan/VulkanGuardImpl.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/VulkanGuardImpl.cpp) | C/C++ source/header; notable declarations: VulkanGuardImpl |
| [`aten/src/ATen/native/vulkan/VulkanOpaqueTensorImpl.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/VulkanOpaqueTensorImpl.h) | C/C++ source/header; notable declarations: VulkanOpaqueTensorImpl |
| [`aten/src/ATen/native/vulkan/api/Adapter.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Adapter.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/api/Adapter.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Adapter.h) | C/C++ source/header; notable declarations: PhysicalDevice, DeviceHandle, Adapter, Queue |
| [`aten/src/ATen/native/vulkan/api/Allocator.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Allocator.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/api/Allocator.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Allocator.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/api/Command.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Command.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/api/Command.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Command.h) | C/C++ source/header; notable declarations: CommandBuffer, State, Bound, CommandPoolConfig, CommandPool |
| [`aten/src/ATen/native/vulkan/api/Context.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Context.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/api/Context.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Context.h) | C/C++ source/header; notable declarations: ContextConfig, Context, UniformParamsBuffer, StorageBuffer |
| [`aten/src/ATen/native/vulkan/api/Descriptor.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Descriptor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/api/Descriptor.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Descriptor.h) | C/C++ source/header; notable declarations: DescriptorSet, ResourceBinding, DescriptorSetPile, DescriptorPoolConfig, DescriptorPool |
| [`aten/src/ATen/native/vulkan/api/Exception.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Exception.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/api/Exception.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Exception.h) | C/C++ source/header; notable declarations: SourceLocation, Error |
| [`aten/src/ATen/native/vulkan/api/Pipeline.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Pipeline.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/api/Pipeline.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Pipeline.h) | C/C++ source/header; notable declarations: PipelineBarrier, Stages, PipelineStage, PipelineLayout, ComputePipeline, Descriptor, PipelineLayoutCache, Hasher |
| [`aten/src/ATen/native/vulkan/api/QueryPool.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/QueryPool.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/api/QueryPool.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/QueryPool.h) | C/C++ source/header; notable declarations: QueryPoolConfig, ShaderDuration, QueryPool |
| [`aten/src/ATen/native/vulkan/api/Resource.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Resource.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/api/Resource.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Resource.h) | C/C++ source/header; notable declarations: MemoryAccessType, MemoryBarrier, MemoryAllocation, VulkanBuffer, BufferProperties, Package, MemoryMap, BufferMemoryBarrier |
| [`aten/src/ATen/native/vulkan/api/Runtime.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Runtime.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/api/Runtime.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Runtime.h) | C/C++ source/header; notable declarations: AdapterSelector, RuntimeConfiguration, Runtime |
| [`aten/src/ATen/native/vulkan/api/Shader.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Shader.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/api/Shader.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Shader.h) | C/C++ source/header; notable declarations: ShaderLayout, ShaderInfo, ShaderModule, ShaderLayoutCache, Hasher, ShaderCache |
| [`aten/src/ATen/native/vulkan/api/ShaderRegistry.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/ShaderRegistry.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/api/ShaderRegistry.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/ShaderRegistry.h) | C/C++ source/header; notable declarations: DispatchKey, ShaderRegistry, ShaderRegisterInit |
| [`aten/src/ATen/native/vulkan/api/StringUtil.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/StringUtil.h) | C/C++ source/header; notable declarations: CompileTimeEmptyString, CanonicalizeStrTypes, _str_wrapper |
| [`aten/src/ATen/native/vulkan/api/Tensor.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Tensor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/api/Tensor.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Tensor.h) | C/C++ source/header; notable declarations: LastAccess, vTensorStorage, vTensor, BufferMetadata |
| [`aten/src/ATen/native/vulkan/api/Types.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Types.h) | C/C++ source/header; notable declarations: ScalarType, ScalarTypeToCType, StorageType, GPUMemoryLayout |
| [`aten/src/ATen/native/vulkan/api/Utils.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/Utils.h) | C/C++ source/header; notable declarations: vec |
| [`aten/src/ATen/native/vulkan/api/api.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/api.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/api/vk_api.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/api/vk_api.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/glsl/abs.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/abs.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/abs_.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/abs_.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/adaptive_avg_pool2d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/adaptive_avg_pool2d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/avg_pool2d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/avg_pool2d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/batchnorm.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/batchnorm.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/binary_op_scalar.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/binary_op_scalar.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/binary_op_tensor.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/binary_op_tensor.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/buffer_to_buffer.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/buffer_to_buffer.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/cat_feature.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/cat_feature.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/clamp.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/clamp.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/clamp_.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/clamp_.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/conv1d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/conv1d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/conv2d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/conv2d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/conv2d_dw.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/conv2d_dw.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/conv2d_dw_output_tile.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/conv2d_dw_output_tile.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/conv2d_pw.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/conv2d_pw.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/conv_transpose2d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/conv_transpose2d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/convert_channels_to_height_packed.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/convert_channels_to_height_packed.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/convert_channels_to_width_packed.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/convert_channels_to_width_packed.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/cumsum_batch_height_width.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/cumsum_batch_height_width.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/cumsum_channel.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/cumsum_channel.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/dequantize.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/dequantize.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/extract_texel.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/extract_texel.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/flip.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/flip.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/gelu_tanh.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/gelu_tanh.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/gelu_tanh_.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/gelu_tanh_.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/glu_channel.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/glu_channel.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/glu_channel_mul4.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/glu_channel_mul4.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/hardshrink.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/hardshrink.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/hardshrink_.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/hardshrink_.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/hardsigmoid.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/hardsigmoid.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/hardsigmoid_.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/hardsigmoid_.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/hardswish.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/hardswish.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/hardswish_.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/hardswish_.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/image2d_to_nchw.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/image2d_to_nchw.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/image_to_nchw.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/image_to_nchw.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/image_to_nchw_int32.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/image_to_nchw_int32.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/image_to_nchw_quantized_mul4.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/image_to_nchw_quantized_mul4.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/image_to_nchw_uint.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/image_to_nchw_uint.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/indexing.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/indexing.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/glsl/leaky_relu.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/leaky_relu.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/leaky_relu_.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/leaky_relu_.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/lerp.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/lerp.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/lerp_.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/lerp_.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/lerp_scalar.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/lerp_scalar.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/lerp_scalar_.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/lerp_scalar_.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/log_softmax.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/log_softmax.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/masked_fill.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/masked_fill.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/max_pool2d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/max_pool2d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/mean_dim.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/mean_dim.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/mean_dim_keepdim.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/mean_dim_keepdim.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/mm.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/mm.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/nchw_to_image.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/nchw_to_image.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/nchw_to_image2d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/nchw_to_image2d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/nchw_to_image2d_int32.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/nchw_to_image2d_int32.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/nchw_to_image2d_int8.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/nchw_to_image2d_int8.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/nchw_to_image2d_uint8.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/nchw_to_image2d_uint8.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/nchw_to_image_bool.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/nchw_to_image_bool.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/nchw_to_image_int32.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/nchw_to_image_int32.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/nchw_to_image_int8.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/nchw_to_image_int8.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/nchw_to_image_uint8.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/nchw_to_image_uint8.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/normal_.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/normal_.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/permute_4d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/permute_4d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/pow_scalar_tensor.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/pow_scalar_tensor.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantize_per_tensor_qint32.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantize_per_tensor_qint32.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantize_per_tensor_qint8.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantize_per_tensor_qint8.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantize_per_tensor_quint8.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantize_per_tensor_quint8.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_add.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_add.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_addmm_qint8.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_addmm_qint8.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_addmm_quint8.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_addmm_quint8.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_clamp_qint8.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_clamp_qint8.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_clamp_qint8_.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_clamp_qint8_.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_clamp_quint8.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_clamp_quint8.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_clamp_quint8_.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_clamp_quint8_.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_conv2d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_conv2d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_conv2d_dw.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_conv2d_dw.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_conv2d_pw_2x2.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_conv2d_pw_2x2.glsl) | .glsl text/data; first record: layout(set = 0, binding = 0, rgba8ui) uniform PRECISION restrict writeonly uimage3D uOutput; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_conv_transpose2d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_conv_transpose2d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_div.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_div.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_gelu_tanh_qint8.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_gelu_tanh_qint8.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_gelu_tanh_qint8_.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_gelu_tanh_qint8_.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_gelu_tanh_quint8.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_gelu_tanh_quint8.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_gelu_tanh_quint8_.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_gelu_tanh_quint8_.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_max_pool2d_qint8.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_max_pool2d_qint8.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_max_pool2d_quint8.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_max_pool2d_quint8.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_mm_qint8.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_mm_qint8.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_mm_quint8.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_mm_quint8.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_mul.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_mul.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_sub.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_sub.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/quantized_upsample_nearest2d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/quantized_upsample_nearest2d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/random.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/random.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/glsl/reflection_pad2d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/reflection_pad2d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/replication_pad2d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/replication_pad2d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/select_batch_4d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/select_batch_4d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/select_depth_3d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/select_depth_3d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/select_depth_4d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/select_depth_4d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/select_height_3d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/select_height_3d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/select_height_4d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/select_height_4d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/select_width_3d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/select_width_3d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/select_width_4d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/select_width_4d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/shader_params.yaml`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/shader_params.yaml) | YAML data/config; leading keys: binary_op_scalar, parameter_names_with_default_values, OPERATOR, INPLACE, generate_variant_forall, VALUE, SUFFIX, shader_variants |
| [`aten/src/ATen/native/vulkan/glsl/sigmoid.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/sigmoid.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/sigmoid_.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/sigmoid_.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/slice_4d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/slice_4d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/softmax_batch_height_width.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/softmax_batch_height_width.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/softmax_channel.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/softmax_channel.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/stack_feature.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/stack_feature.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/sum_dim.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/sum_dim.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/sum_dim_keepdim.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/sum_dim_keepdim.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/tanh.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/tanh.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/tanh_.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/tanh_.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/texel_access.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/texel_access.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/glsl/threshold.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/threshold.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/unary_op.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/unary_op.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/uniform_.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/uniform_.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/unsqueeze.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/unsqueeze.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/upsample_bilinear2d_align_false.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/upsample_bilinear2d_align_false.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/upsample_bilinear2d_align_true.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/upsample_bilinear2d_align_true.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/upsample_nearest2d.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/upsample_nearest2d.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/glsl/zero.glsl`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/glsl/zero.glsl) | .glsl text/data; first record: layout(std430) buffer; |
| [`aten/src/ATen/native/vulkan/impl/Arithmetic.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/impl/Arithmetic.cpp) | C/C++ source/header; notable declarations: Params |
| [`aten/src/ATen/native/vulkan/impl/Arithmetic.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/impl/Arithmetic.h) | C/C++ source/header; notable declarations: OpType |
| [`aten/src/ATen/native/vulkan/impl/Common.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/impl/Common.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/impl/Common.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/impl/Common.h) | C/C++ source/header; notable declarations: Dim4D, Dim1D, DimConv2DKernel, DimTConv2DKernel |
| [`aten/src/ATen/native/vulkan/impl/Packing.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/impl/Packing.cpp) | C/C++ source/header; notable declarations: ToFromTextureParams |
| [`aten/src/ATen/native/vulkan/impl/Packing.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/impl/Packing.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/ops/Batchnorm.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Batchnorm.cpp) | C/C++ source/header; notable declarations: Params, aten |
| [`aten/src/ATen/native/vulkan/ops/Batchnorm.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Batchnorm.h) | C/C++ source/header; notable declarations: BatchNormPackedContext, ListArgs |
| [`aten/src/ATen/native/vulkan/ops/BinaryOp.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/BinaryOp.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Clamp.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Clamp.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Clone.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Clone.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Common.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Common.h) | C/C++ source/header; notable declarations: Layout, Activation4D, Filter, TransposedFilter, Parameter, BatchMatrices |
| [`aten/src/ATen/native/vulkan/ops/Concat.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Concat.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Convert.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Convert.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/ops/Convolution.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Convolution.cpp) | C/C++ source/header; notable declarations: Params, QParams, aten |
| [`aten/src/ATen/native/vulkan/ops/Convolution.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Convolution.h) | C/C++ source/header; notable declarations: Conv2dMethod, QParams, Conv2dPackedContext, Unpacked, Packed, Conv2dOpContext, Conv1dPackedContext |
| [`aten/src/ATen/native/vulkan/ops/Copy.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Copy.cpp) | C/C++ source/header; notable declarations: VulkanImpl |
| [`aten/src/ATen/native/vulkan/ops/Copy.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Copy.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/ops/Expand.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Expand.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Factory.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Factory.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Factory.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Factory.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/ops/Flip.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Flip.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Glu.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Glu.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Gru.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Gru.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Gru.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Gru.h) | C/C++ source/header; notable declarations: GruPackedContext, Unpacked, Packed |
| [`aten/src/ATen/native/vulkan/ops/Layernorm.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Layernorm.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Layernorm.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Layernorm.h) | C/C++ source/header; notable declarations: LayernormPackedContext, ListArgs |
| [`aten/src/ATen/native/vulkan/ops/Lerp.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Lerp.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Lstm.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Lstm.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Lstm.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Lstm.h) | C/C++ source/header; notable declarations: LstmPackedContext, Unpacked, Packed |
| [`aten/src/ATen/native/vulkan/ops/MaskedFill.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/MaskedFill.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Mean.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Mean.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Mm.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Mm.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Mm.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Mm.h) | C/C++ source/header; notable declarations: LinearPackedContext, Unpacked, Packed |
| [`aten/src/ATen/native/vulkan/ops/NativeLayerNorm.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/NativeLayerNorm.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Padding.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Padding.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Permute.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Permute.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Pool.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Pool.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/QuantizedFunctions.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/QuantizedFunctions.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/ops/QuantizedTensor.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/QuantizedTensor.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Random.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Random.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Register.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Register.cpp) | C/C++ source/header; notable declarations: vulkan, vulkan_prepack, vulkan_quantized |
| [`aten/src/ATen/native/vulkan/ops/Register.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Register.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/ops/Repeat.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Repeat.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Scalar.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Scalar.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Select.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Select.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Shape.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Shape.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Slice.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Slice.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Softmax.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Softmax.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Stack.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Stack.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Sum.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Sum.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Tile.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Tile.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Transpose.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Transpose.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/UnaryOp.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/UnaryOp.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Unsqueeze.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Unsqueeze.cpp) | C/C++ source/header; notable declarations: Block, aten |
| [`aten/src/ATen/native/vulkan/ops/Upsample.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Upsample.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/Utils.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/ops/Utils.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Utils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/vulkan/ops/Var.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Var.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/VulkanPackedContext.h`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/VulkanPackedContext.h) | C/C++ source/header; notable declarations: VulkanPackedContext |
| [`aten/src/ATen/native/vulkan/ops/Zero.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/Zero.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/vulkan/ops/cumsum.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/vulkan/ops/cumsum.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/native/xnnpack/Activation.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/xnnpack/Activation.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/xnnpack/AveragePooling.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/xnnpack/AveragePooling.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/xnnpack/ChannelShuffle.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/xnnpack/ChannelShuffle.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/xnnpack/Common.h`](../../../../OSS/pytorch/aten/src/ATen/native/xnnpack/Common.h) | C/C++ source/header; notable declarations: Deleter, ContextLinear, ContextConv2D, Layout, Activation4D, ActivationND, Filter, Parameter |
| [`aten/src/ATen/native/xnnpack/Convolution.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/xnnpack/Convolution.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/xnnpack/Convolution.h`](../../../../OSS/pytorch/aten/src/ATen/native/xnnpack/Convolution.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/xnnpack/Engine.h`](../../../../OSS/pytorch/aten/src/ATen/native/xnnpack/Engine.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/xnnpack/Init.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/xnnpack/Init.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/xnnpack/Linear.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/xnnpack/Linear.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/xnnpack/Linear.h`](../../../../OSS/pytorch/aten/src/ATen/native/xnnpack/Linear.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/xnnpack/MaxPooling.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/xnnpack/MaxPooling.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/xnnpack/OpContext.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/xnnpack/OpContext.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/xnnpack/OpContext.h`](../../../../OSS/pytorch/aten/src/ATen/native/xnnpack/OpContext.h) | C/C++ source/header; notable declarations: LinearOpContext, XNNPackLinearOpContext, Conv2dOpContext, TransposeConv2dOpContext, XNNPackConv2dOpContext, XNNPackTransposeConv2dOpContext |
| [`aten/src/ATen/native/xnnpack/Pooling.h`](../../../../OSS/pytorch/aten/src/ATen/native/xnnpack/Pooling.h) | C/C++ source/header; notable declarations: Parameters |
| [`aten/src/ATen/native/xnnpack/RegisterOpContextClass.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/xnnpack/RegisterOpContextClass.cpp) | C/C++ source/header; notable declarations: xnnpack, prepacked |
| [`aten/src/ATen/native/xnnpack/Shim.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/xnnpack/Shim.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/xpu/GroupedBlas.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/xpu/GroupedBlas.cpp) | C/C++ source/header; notable declarations: _scaled_grouped_mm_xpu_v2_out |

</details>
