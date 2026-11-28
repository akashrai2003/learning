# Component 098: torch/csrc/jit / direct files, api, backends, codegen, more

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 270 · **Common types:** `.h` 142, `.cpp` 115, `.md` 8, `.mm` 4, `.fbs` 1

## Responsibility and collaboration

The torch tree contains Python APIs, compiler/export/distributed systems and C++ bindings. Public behavior typically crosses into ATen/c10; matching tests and docs define compatibility expectations.

**Exact scope:** `torch/csrc/jit`, `torch/csrc/jit/api`, `torch/csrc/jit/backends`, `torch/csrc/jit/backends/coreml/cpp`, `torch/csrc/jit/backends/coreml/objc`, `torch/csrc/jit/backends/nnapi`, `torch/csrc/jit/backends/xnnpack`, `torch/csrc/jit/backends/xnnpack/compiler`, `torch/csrc/jit/backends/xnnpack/executor`, `torch/csrc/jit/backends/xnnpack/serialization`, `torch/csrc/jit/codegen/cuda`, `torch/csrc/jit/codegen/fuser`, `torch/csrc/jit/codegen/fuser/cpu`, `torch/csrc/jit/codegen/fuser/cuda`, `torch/csrc/jit/codegen/onednn`, `torch/csrc/jit/cuda`; further path groups are listed below. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Native binding and C++ runtime flow:** Trace the Python/native boundary from module or pybind registration through argument conversion, GIL/error handling and native state to ATen/c10 operations. Ownership, refcount/lifetime, exception translation, stream/device state and registration order are observable API behavior. For autograd, follow generated/manual nodes into the engine and gradient accumulation; for compiler/export paths, keep graph capture/serialization boundaries distinct from eager execution. Pair native code with Python-facing tests.

**Scope-specific walk:** JIT API/build/backend files define graph/module compilation interfaces and backend registration. Follow source/module creation into compilation unit and graph representation; then inspect pass and runtime components 099–100 for transformations/execution. TorchScript is a distinct legacy/compiler path from `torch.compile`.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [083](../components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md), [091](../components/091-torch-csrc-autograd-cpu-cuda-dynamo-more.md), [092](../components/092-torch-csrc-direct-files-acc-api.md), [093](../components/093-torch-csrc-lazy-monitor-mps-mtia-more.md), [094](../components/094-torch-csrc-profiler-stable-tensor.md), [095](../components/095-torch-csrc-utils-xpu.md), [036](../components/036-test-cpython-custom-backend-custom-operator-distributions.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md), [034](../components/034-test-cpp.md) and the matching phase in [repo traversal Phase 11](../README.md#phase-11). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`torch/csrc/jit/ir/ir.h` — class/struct T](<../../../../OSS/pytorch/torch/csrc/jit/ir/ir.h#L31>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/csrc/jit/ir/ir.h#L31)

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
| [`torch/csrc/jit/JIT-AUTOCAST.md`](../../../../OSS/pytorch/torch/csrc/jit/JIT-AUTOCAST.md) | Documentation: JIT scripting & Autocast; Overview; Usage; Known limitations; opening: - [Overview](#overview) - [Usage](#usage) - [Known limitations](#known-limitations) - [Diagnostics](#diagnostics) - [Aut… |
| [`torch/csrc/jit/OVERVIEW.md`](../../../../OSS/pytorch/torch/csrc/jit/OVERVIEW.md) | Documentation: JIT Technical Overview; Table of Contents; Core Program Representation; Modules ##; opening: The JIT can run and optimize PyTorch programs separate from the Python interpreter. This overview is o… |
| [`torch/csrc/jit/README.md`](../../../../OSS/pytorch/torch/csrc/jit/README.md) | Documentation: PyTorch JIT; opening: This folder contains (most of) the C++ code for the PyTorch JIT, a language and compiler stack for executing PyTorch mod… |
| [`torch/csrc/jit/api/compilation_unit.h`](../../../../OSS/pytorch/torch/csrc/jit/api/compilation_unit.h) | C/C++ source/header; notable declarations: Def, Property, ClassDef, SugaredValue, Resolver, Self, TORCH_API, FunctionType |
| [`torch/csrc/jit/api/function_impl.cpp`](../../../../OSS/pytorch/torch/csrc/jit/api/function_impl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/api/function_impl.h`](../../../../OSS/pytorch/torch/csrc/jit/api/function_impl.h) | C/C++ source/header; notable declarations: TORCH_API, SpecializationKey |
| [`torch/csrc/jit/api/method.h`](../../../../OSS/pytorch/torch/csrc/jit/api/method.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/api/module.cpp`](../../../../OSS/pytorch/torch/csrc/jit/api/module.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/api/module.h`](../../../../OSS/pytorch/torch/csrc/jit/api/module.h) | C/C++ source/header; notable declarations: Module, slot_list_impl, Named, TORCH_API, NamedPolicy, FusionBehavior, slot_iterator_impl |
| [`torch/csrc/jit/api/module_save.cpp`](../../../../OSS/pytorch/torch/csrc/jit/api/module_save.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/api/object.cpp`](../../../../OSS/pytorch/torch/csrc/jit/api/object.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/api/object.h`](../../../../OSS/pytorch/torch/csrc/jit/api/object.h) | C/C++ source/header; notable declarations: Resolver, ObjectAttributeError, TORCH_API, Property |
| [`torch/csrc/jit/backends/backend.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/backend.h) | C/C++ source/header; notable declarations: backend |
| [`torch/csrc/jit/backends/backend_debug_handler.cpp`](../../../../OSS/pytorch/torch/csrc/jit/backends/backend_debug_handler.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/backend_debug_handler.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/backend_debug_handler.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/backends/backend_debug_info.cpp`](../../../../OSS/pytorch/torch/csrc/jit/backends/backend_debug_info.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/backend_debug_info.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/backend_debug_info.h) | C/C++ source/header; notable declarations: TORCH_API, PyTorchBackendDebugInfoDummy |
| [`torch/csrc/jit/backends/backend_detail.cpp`](../../../../OSS/pytorch/torch/csrc/jit/backends/backend_detail.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/backend_detail.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/backend_detail.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/backend_exception.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/backend_exception.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/backends/backend_init.cpp`](../../../../OSS/pytorch/torch/csrc/jit/backends/backend_init.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/backend_init.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/backend_init.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/backend_interface.cpp`](../../../../OSS/pytorch/torch/csrc/jit/backends/backend_interface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/backend_interface.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/backend_interface.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/backends/backend_preprocess.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/backend_preprocess.h) | C/C++ source/header; notable declarations: backend_preprocess_register |
| [`torch/csrc/jit/backends/backend_resolver.cpp`](../../../../OSS/pytorch/torch/csrc/jit/backends/backend_resolver.cpp) | C/C++ source/header; notable declarations: ClassNamespaceValue, LoweredModuleResolver |
| [`torch/csrc/jit/backends/backend_resolver.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/backend_resolver.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/coreml/cpp/backend.cpp`](../../../../OSS/pytorch/torch/csrc/jit/backends/coreml/cpp/backend.cpp) | C/C++ source/header; notable declarations: CoreMLBackend |
| [`torch/csrc/jit/backends/coreml/cpp/context.cpp`](../../../../OSS/pytorch/torch/csrc/jit/backends/coreml/cpp/context.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/coreml/cpp/context.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/coreml/cpp/context.h) | C/C++ source/header; notable declarations: ContextInterface, BackendRegistrar |
| [`torch/csrc/jit/backends/coreml/cpp/preprocess.cpp`](../../../../OSS/pytorch/torch/csrc/jit/backends/coreml/cpp/preprocess.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/coreml/objc/PTMCoreMLBackend.mm`](../../../../OSS/pytorch/torch/csrc/jit/backends/coreml/objc/PTMCoreMLBackend.mm) | Objective-C++/Metal source/header; notable declarations: CoreMLConfig, CoreMLBackend, PTMCoreMLContext |
| [`torch/csrc/jit/backends/coreml/objc/PTMCoreMLCompiler.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/coreml/objc/PTMCoreMLCompiler.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/coreml/objc/PTMCoreMLCompiler.mm`](../../../../OSS/pytorch/torch/csrc/jit/backends/coreml/objc/PTMCoreMLCompiler.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/coreml/objc/PTMCoreMLExecutor.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/coreml/objc/PTMCoreMLExecutor.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/coreml/objc/PTMCoreMLExecutor.mm`](../../../../OSS/pytorch/torch/csrc/jit/backends/coreml/objc/PTMCoreMLExecutor.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/coreml/objc/PTMCoreMLFeatureProvider.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/coreml/objc/PTMCoreMLFeatureProvider.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/coreml/objc/PTMCoreMLFeatureProvider.mm`](../../../../OSS/pytorch/torch/csrc/jit/backends/coreml/objc/PTMCoreMLFeatureProvider.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/coreml/objc/PTMCoreMLModelWrapper.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/coreml/objc/PTMCoreMLModelWrapper.h) | C/C++ source/header; notable declarations: MLModelWrapper |
| [`torch/csrc/jit/backends/coreml/objc/PTMCoreMLTensorSpec.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/coreml/objc/PTMCoreMLTensorSpec.h) | C/C++ source/header; notable declarations: TensorSpec |
| [`torch/csrc/jit/backends/nnapi/nnapi_backend_lib.cpp`](../../../../OSS/pytorch/torch/csrc/jit/backends/nnapi/nnapi_backend_lib.cpp) | C/C++ source/header; notable declarations: NnapiBackend |
| [`torch/csrc/jit/backends/xnnpack/compiler/xnn_compiler.cpp`](../../../../OSS/pytorch/torch/csrc/jit/backends/xnnpack/compiler/xnn_compiler.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/xnnpack/compiler/xnn_compiler.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/xnnpack/compiler/xnn_compiler.h) | C/C++ source/header; notable declarations: XNNCompiler |
| [`torch/csrc/jit/backends/xnnpack/executor/xnn_executor.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/xnnpack/executor/xnn_executor.h) | C/C++ source/header; notable declarations: XNNExecutor |
| [`torch/csrc/jit/backends/xnnpack/serialization/schema.fbs`](../../../../OSS/pytorch/torch/csrc/jit/backends/xnnpack/serialization/schema.fbs) | .fbs text/data; first record: namespace fb_xnnpack; |
| [`torch/csrc/jit/backends/xnnpack/serialization/serializer.cpp`](../../../../OSS/pytorch/torch/csrc/jit/backends/xnnpack/serialization/serializer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/xnnpack/serialization/serializer.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/xnnpack/serialization/serializer.h) | C/C++ source/header; notable declarations: XNNSerializer |
| [`torch/csrc/jit/backends/xnnpack/xnnpack_backend_lib.cpp`](../../../../OSS/pytorch/torch/csrc/jit/backends/xnnpack/xnnpack_backend_lib.cpp) | C/C++ source/header; notable declarations: XNNModelWrapper, XNNPackBackend |
| [`torch/csrc/jit/backends/xnnpack/xnnpack_backend_preprocess.cpp`](../../../../OSS/pytorch/torch/csrc/jit/backends/xnnpack/xnnpack_backend_preprocess.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/xnnpack/xnnpack_graph_builder.cpp`](../../../../OSS/pytorch/torch/csrc/jit/backends/xnnpack/xnnpack_graph_builder.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/backends/xnnpack/xnnpack_graph_builder.h`](../../../../OSS/pytorch/torch/csrc/jit/backends/xnnpack/xnnpack_graph_builder.h) | C/C++ source/header; notable declarations: XNNGraph |
| [`torch/csrc/jit/codegen/cuda/README.md`](../../../../OSS/pytorch/torch/csrc/jit/codegen/cuda/README.md) | Documentation: NVFuser - A Fusion Code Generator for NVIDIA GPUs; Simple knobs to change fusion behavior; Fusion Debugging; TorchScript Based Debugging; opening: 1. Allow single node fusion `torch._C._jit_set_n… |
| [`torch/csrc/jit/codegen/cuda/interface.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/cuda/interface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/cuda/interface.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/cuda/interface.h) | C/C++ source/header; notable declarations: CudaFuserInterface |
| [`torch/csrc/jit/codegen/fuser/README.md`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/README.md) | Documentation: PyTorch Fuser; Code Organization; opening: The fuser accepts subgraphs wrapped in "fusion nodes" and tries to execute them by just-in-time (JIT) compiling kernels … |
| [`torch/csrc/jit/codegen/fuser/arg_spec.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/arg_spec.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/codegen/fuser/codegen.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/codegen.cpp) | C/C++ source/header; notable declarations: RHSTemplate |
| [`torch/csrc/jit/codegen/fuser/codegen.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/codegen.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/fuser/compiler.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/compiler.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/fuser/compiler.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/compiler.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/codegen/fuser/cpu/fused_kernel.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/cpu/fused_kernel.cpp) | C/C++ source/header; notable declarations: _stati64, CompilerConfig |
| [`torch/csrc/jit/codegen/fuser/cpu/fused_kernel.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/cpu/fused_kernel.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/codegen/fuser/cpu/resource_strings.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/cpu/resource_strings.h) | C/C++ source/header; notable declarations: TensorInfo |
| [`torch/csrc/jit/codegen/fuser/cpu/temp_file.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/cpu/temp_file.h) | C/C++ source/header; notable declarations: TempFile |
| [`torch/csrc/jit/codegen/fuser/cuda/fused_kernel.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/cuda/fused_kernel.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/fuser/cuda/fused_kernel.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/cuda/fused_kernel.h) | C/C++ source/header; notable declarations: TORCH_CUDA_CU_API |
| [`torch/csrc/jit/codegen/fuser/cuda/resource_strings.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/cuda/resource_strings.h) | C/C++ source/header; notable declarations: TensorInfo, Philox, __align__ |
| [`torch/csrc/jit/codegen/fuser/executor.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/executor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/fuser/executor.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/executor.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/fuser/fallback.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/fallback.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/fuser/fallback.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/fallback.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/fuser/fused_kernel.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/fused_kernel.h) | C/C++ source/header; notable declarations: FusedKernel |
| [`torch/csrc/jit/codegen/fuser/interface.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/interface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/fuser/interface.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/interface.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/fuser/kernel_cache.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/kernel_cache.cpp) | C/C++ source/header; notable declarations: KernelCacheImpl |
| [`torch/csrc/jit/codegen/fuser/kernel_cache.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/kernel_cache.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/fuser/kernel_spec.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/kernel_spec.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/codegen/fuser/partition_desc.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/partition_desc.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/codegen/fuser/tensor_desc.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/tensor_desc.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/codegen/fuser/tensor_info.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/fuser/tensor_info.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/codegen/onednn/LlgaTensorImpl.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/LlgaTensorImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/onednn/LlgaTensorImpl.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/LlgaTensorImpl.h) | C/C++ source/header; notable declarations: Engine, Stream, LlgaTensorDesc, TORCH_API |
| [`torch/csrc/jit/codegen/onednn/README.md`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/README.md) | Documentation: Pytorch - oneDNN Graph API Bridge; Graph Optimization; Graph Executor; Tests; opening: Currently, speedup is achieved only for static shapes, although we'd soon add dynamic-shape support. When on… |
| [`torch/csrc/jit/codegen/onednn/decompose_silu.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/decompose_silu.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/onednn/decompose_silu.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/decompose_silu.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/onednn/defer_size_check.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/defer_size_check.cpp) | C/C++ source/header; notable declarations: SizeCheckMover |
| [`torch/csrc/jit/codegen/onednn/defer_size_check.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/defer_size_check.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/onednn/graph_fuser.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/graph_fuser.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/onednn/graph_fuser.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/graph_fuser.h) | C/C++ source/header; notable declarations: WorkBlock, GraphRewriter |
| [`torch/csrc/jit/codegen/onednn/graph_helper.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/graph_helper.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/onednn/graph_helper.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/graph_helper.h) | C/C++ source/header; notable declarations: OpPartitionMap, LlgaGraphHelper, LlgaNodeWrapper |
| [`torch/csrc/jit/codegen/onednn/graph_rewriter.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/graph_rewriter.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/onednn/guard_shape.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/guard_shape.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/onednn/guard_shape.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/guard_shape.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/onednn/interface.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/interface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/onednn/interface.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/interface.h) | C/C++ source/header; notable declarations: C10_EXPORT |
| [`torch/csrc/jit/codegen/onednn/kernel.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/kernel.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/onednn/kernel.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/kernel.h) | C/C++ source/header; notable declarations: LlgaKernel |
| [`torch/csrc/jit/codegen/onednn/layout_propagation.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/layout_propagation.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/onednn/layout_propagation.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/layout_propagation.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/onednn/operator.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/operator.h) | C/C++ source/header; notable declarations: Operator |
| [`torch/csrc/jit/codegen/onednn/prepare_binary.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/prepare_binary.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/onednn/prepare_binary.h`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/prepare_binary.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/codegen/onednn/register_interface.cpp`](../../../../OSS/pytorch/torch/csrc/jit/codegen/onednn/register_interface.cpp) | C/C++ source/header; notable declarations: RegisterInterface |
| [`torch/csrc/jit/cuda/cuda.h`](../../../../OSS/pytorch/torch/csrc/jit/cuda/cuda.h) | C/C++ source/header; notable declarations: CUDAEvent, CUDAStream, cuda |
| [`torch/csrc/jit/docs/serialization.md`](../../../../OSS/pytorch/torch/csrc/jit/docs/serialization.md) | Documentation: TorchScript serialization; Overview; Design Notes; `code/`: How code is serialized; opening: This document explains the TorchScript serialization format, and the anatomy of a call to `torch::jit:… |
| [`torch/csrc/jit/frontend/builtin_functions.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/builtin_functions.cpp) | C/C++ source/header; notable declarations: BuiltinFunctionRegistry |
| [`torch/csrc/jit/frontend/builtin_functions.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/builtin_functions.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/canonicalize_modified_loop.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/canonicalize_modified_loop.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/canonicalize_modified_loop.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/canonicalize_modified_loop.h) | C/C++ source/header; notable declarations: Graph |
| [`torch/csrc/jit/frontend/concrete_module_type.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/concrete_module_type.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/concrete_module_type.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/concrete_module_type.h) | C/C++ source/header; notable declarations: IterableModuleKind, ConcreteModuleType, VISIBILITY_HIDDEN, FunctionAttribute, Attribute, ModuleInfo |
| [`torch/csrc/jit/frontend/convert_to_ssa.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/convert_to_ssa.cpp) | C/C++ source/header; notable declarations: ControlFlowLoadStores, EraseLoadStores, LoopContinuations |
| [`torch/csrc/jit/frontend/convert_to_ssa.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/convert_to_ssa.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/edit_distance.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/edit_distance.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/edit_distance.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/edit_distance.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/error_report.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/error_report.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/error_report.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/error_report.h) | C/C++ source/header; notable declarations: Call, TORCH_API |
| [`torch/csrc/jit/frontend/exit_transforms.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/exit_transforms.cpp) | C/C++ source/header; notable declarations: ExitStatus, Transform, ExitPair, ExitTransformer |
| [`torch/csrc/jit/frontend/exit_transforms.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/exit_transforms.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/function_schema_parser.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/function_schema_parser.cpp) | C/C++ source/header; notable declarations: SchemaParser |
| [`torch/csrc/jit/frontend/function_schema_parser.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/function_schema_parser.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/inline_loop_condition.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/inline_loop_condition.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/inline_loop_condition.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/inline_loop_condition.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/ir_emitter.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/ir_emitter.cpp) | C/C++ source/header; notable declarations: Refinement, RefinementSet, CondValue, NoneStatus, Environment, BitwiseDoubleHash, BitwiseDoubleEq, BitwiseComplexHash |
| [`torch/csrc/jit/frontend/ir_emitter.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/ir_emitter.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/lexer.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/lexer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/lexer.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/lexer.h) | C/C++ source/header; notable declarations: TokenKind, TokenTrie, TORCH_API, Token, Lexer |
| [`torch/csrc/jit/frontend/mini_environment.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/mini_environment.h) | C/C++ source/header; notable declarations: MiniEnvironment |
| [`torch/csrc/jit/frontend/name_mangler.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/name_mangler.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/name_mangler.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/name_mangler.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/frontend/parse_string_literal.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/parse_string_literal.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/parser.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/parser.cpp) | C/C++ source/header; notable declarations: ParserImpl |
| [`torch/csrc/jit/frontend/parser.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/parser.h) | C/C++ source/header; notable declarations: Decl, ParserImpl, Lexer, TORCH_API |
| [`torch/csrc/jit/frontend/parser_constants.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/parser_constants.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/resolver.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/resolver.h) | C/C++ source/header; notable declarations: Resolver, NativeResolver |
| [`torch/csrc/jit/frontend/schema_matching.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/schema_matching.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/schema_matching.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/schema_matching.h) | C/C++ source/header; notable declarations: MatchedSchema |
| [`torch/csrc/jit/frontend/schema_type_parser.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/schema_type_parser.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/schema_type_parser.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/schema_type_parser.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/frontend/script_type_parser.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/script_type_parser.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/script_type_parser.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/script_type_parser.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/frontend/source_range.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/source_range.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/source_range.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/source_range.h) | C/C++ source/header; notable declarations: SourceRangeUnpickler, SourceRange, TORCH_API, IteratorImpl, Iterator, FastRepr, CopiesString, OwnedSourceRange |
| [`torch/csrc/jit/frontend/source_ref.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/source_ref.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/frontend/strtod.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/strtod.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/strtod.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/strtod.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/sugared_value.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/sugared_value.cpp) | C/C++ source/header; notable declarations: NoneValue, EnumClassHash |
| [`torch/csrc/jit/frontend/sugared_value.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/sugared_value.h) | C/C++ source/header; notable declarations: TORCH_API, FunctionValue, MethodValue, SimpleSelf |
| [`torch/csrc/jit/frontend/tracer.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/tracer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/tracer.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/tracer.h) | C/C++ source/header; notable declarations: Node, Value, Graph, Module, TORCH_API, WeakIValueHasher, WeakIValueEq, ArgumentStash |
| [`torch/csrc/jit/frontend/tree.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/tree.h) | C/C++ source/header; notable declarations: Tree, String, Compound, pretty_tree |
| [`torch/csrc/jit/frontend/tree_views.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/tree_views.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/frontend/tree_views.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/tree_views.h) | C/C++ source/header; notable declarations: TreeView, ListIterator, List, Maybe, Ident, Stmt, Expr, Attribute |
| [`torch/csrc/jit/frontend/versioned_symbols.cpp`](../../../../OSS/pytorch/torch/csrc/jit/frontend/versioned_symbols.cpp) | C/C++ source/header; notable declarations: SymbolRange |
| [`torch/csrc/jit/frontend/versioned_symbols.h`](../../../../OSS/pytorch/torch/csrc/jit/frontend/versioned_symbols.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/ir/alias_analysis.cpp`](../../../../OSS/pytorch/torch/csrc/jit/ir/alias_analysis.cpp) | C/C++ source/header; notable declarations: MutableTypePtrHelper, AliasDb |
| [`torch/csrc/jit/ir/alias_analysis.h`](../../../../OSS/pytorch/torch/csrc/jit/ir/alias_analysis.h) | C/C++ source/header; notable declarations: ValueAndMemoryLocationSet, AliasDb, WorkingSet, MoveSide, WriteRegistry |
| [`torch/csrc/jit/ir/attributes.cpp`](../../../../OSS/pytorch/torch/csrc/jit/ir/attributes.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/ir/attributes.h`](../../../../OSS/pytorch/torch/csrc/jit/ir/attributes.h) | C/C++ source/header; notable declarations: AttributeKind, AttributeValue, ScalarAttributeValue, VectorAttributeValue, Graph, TORCH_API, IRAttributeError |
| [`torch/csrc/jit/ir/constants.cpp`](../../../../OSS/pytorch/torch/csrc/jit/ir/constants.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/ir/constants.h`](../../../../OSS/pytorch/torch/csrc/jit/ir/constants.h) | C/C++ source/header; notable declarations: Graph, Value, TORCH_API |
| [`torch/csrc/jit/ir/graph_node_list.h`](../../../../OSS/pytorch/torch/csrc/jit/ir/graph_node_list.h) | C/C++ source/header; notable declarations: generic_graph_node_list, generic_graph_node_list_iterator, Node, iterator_traits |
| [`torch/csrc/jit/ir/graph_utils.cpp`](../../../../OSS/pytorch/torch/csrc/jit/ir/graph_utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/ir/graph_utils.h`](../../../../OSS/pytorch/torch/csrc/jit/ir/graph_utils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/ir/ir.cpp`](../../../../OSS/pytorch/torch/csrc/jit/ir/ir.cpp) | C/C++ source/header; notable declarations: const_value_list_with_types, LintScope, LintImpl |
| [`torch/csrc/jit/ir/ir.h`](../../../../OSS/pytorch/torch/csrc/jit/ir/ir.h) | C/C++ source/header; notable declarations: THPPointer, AliasDb, Function, GraphFunction, MatchedSchema, Graph, Node, Value |
| [`torch/csrc/jit/ir/ir_views.h`](../../../../OSS/pytorch/torch/csrc/jit/ir/ir_views.h) | C/C++ source/header; notable declarations: IfView, LoopView, LoopType |
| [`torch/csrc/jit/ir/irparser.cpp`](../../../../OSS/pytorch/torch/csrc/jit/ir/irparser.cpp) | C/C++ source/header; notable declarations: VarWithType, ParsedLiteral, IRParser |
| [`torch/csrc/jit/ir/irparser.h`](../../../../OSS/pytorch/torch/csrc/jit/ir/irparser.h) | C/C++ source/header; notable declarations: Graph, Value |
| [`torch/csrc/jit/ir/named_value.h`](../../../../OSS/pytorch/torch/csrc/jit/ir/named_value.h) | C/C++ source/header; notable declarations: Value, NamedValue |
| [`torch/csrc/jit/ir/node_hashing.cpp`](../../../../OSS/pytorch/torch/csrc/jit/ir/node_hashing.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/ir/node_hashing.h`](../../../../OSS/pytorch/torch/csrc/jit/ir/node_hashing.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/ir/scope.cpp`](../../../../OSS/pytorch/torch/csrc/jit/ir/scope.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/ir/scope.h`](../../../../OSS/pytorch/torch/csrc/jit/ir/scope.h) | C/C++ source/header; notable declarations: ModuleInstanceInfo, Scope, TORCH_API, Function, InlinedCallStack |
| [`torch/csrc/jit/ir/subgraph_matcher.cpp`](../../../../OSS/pytorch/torch/csrc/jit/ir/subgraph_matcher.cpp) | C/C++ source/header; notable declarations: SubgraphMatcher |
| [`torch/csrc/jit/ir/subgraph_matcher.h`](../../../../OSS/pytorch/torch/csrc/jit/ir/subgraph_matcher.h) | C/C++ source/header; notable declarations: Match |
| [`torch/csrc/jit/ir/type_hashing.cpp`](../../../../OSS/pytorch/torch/csrc/jit/ir/type_hashing.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/ir/type_hashing.h`](../../../../OSS/pytorch/torch/csrc/jit/ir/type_hashing.h) | C/C++ source/header; notable declarations: TORCH_API, EqualType |
| [`torch/csrc/jit/jit_log.cpp`](../../../../OSS/pytorch/torch/csrc/jit/jit_log.cpp) | C/C++ source/header; notable declarations: JitLoggingConfig |
| [`torch/csrc/jit/jit_log.h`](../../../../OSS/pytorch/torch/csrc/jit/jit_log.h) | C/C++ source/header; notable declarations: Node, Graph, JitLoggingLevels |
| [`torch/csrc/jit/jit_opt_limit.cpp`](../../../../OSS/pytorch/torch/csrc/jit/jit_opt_limit.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/jit_opt_limit.h`](../../../../OSS/pytorch/torch/csrc/jit/jit_opt_limit.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/code.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/code.h) | C/C++ source/header; notable declarations: Function, Code |
| [`torch/csrc/jit/mobile/compatibility/backport.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/compatibility/backport.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/compatibility/backport.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/compatibility/backport.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/compatibility/backport_manager.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/compatibility/backport_manager.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/compatibility/backport_manager.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/compatibility/backport_manager.h) | C/C++ source/header; notable declarations: IValue, PyTorchStreamWriter, BackportManager |
| [`torch/csrc/jit/mobile/compatibility/model_compatibility.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/compatibility/model_compatibility.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/compatibility/model_compatibility.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/compatibility/model_compatibility.h) | C/C++ source/header; notable declarations: PyTorchStreamReader, ReadAdapterInterface, ModelCompatibilityInfo, ModelCompatibilityStatus, ModelCompatCheckResult |
| [`torch/csrc/jit/mobile/compatibility/runtime_compatibility.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/compatibility/runtime_compatibility.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/compatibility/runtime_compatibility.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/compatibility/runtime_compatibility.h) | C/C++ source/header; notable declarations: OperatorInfo, RuntimeCompatibilityInfo |
| [`torch/csrc/jit/mobile/debug_info.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/debug_info.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/debug_info.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/debug_info.h) | C/C++ source/header; notable declarations: MobileDebugTable |
| [`torch/csrc/jit/mobile/file_format.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/file_format.h) | C/C++ source/header; notable declarations: FileFormat, stat |
| [`torch/csrc/jit/mobile/flatbuffer_loader.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/flatbuffer_loader.cpp) | C/C++ source/header; notable declarations: FlatbufferLoader |
| [`torch/csrc/jit/mobile/flatbuffer_loader.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/flatbuffer_loader.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/frame.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/frame.h) | C/C++ source/header; notable declarations: Frame |
| [`torch/csrc/jit/mobile/function.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/function.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/function.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/function.h) | C/C++ source/header; notable declarations: OpCode, Instruction, OperatorString, TORCH_API |
| [`torch/csrc/jit/mobile/import.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/import.cpp) | C/C++ source/header; notable declarations: BytecodeDeserializer |
| [`torch/csrc/jit/mobile/import.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/import.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/import_data.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/import_data.cpp) | C/C++ source/header; notable declarations: IValueUnpickler |
| [`torch/csrc/jit/mobile/import_data.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/import_data.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/import_export_common.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/import_export_common.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/interpreter.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/interpreter.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/interpreter.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/interpreter.h) | C/C++ source/header; notable declarations: InterpreterState |
| [`torch/csrc/jit/mobile/method.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/method.h) | C/C++ source/header; notable declarations: Module, TORCH_API |
| [`torch/csrc/jit/mobile/model_tracer/BuildFeatureTracer.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/model_tracer/BuildFeatureTracer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/model_tracer/BuildFeatureTracer.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/model_tracer/BuildFeatureTracer.h) | C/C++ source/header; notable declarations: BuildFeatureTracer |
| [`torch/csrc/jit/mobile/model_tracer/CustomClassTracer.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/model_tracer/CustomClassTracer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/model_tracer/CustomClassTracer.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/model_tracer/CustomClassTracer.h) | C/C++ source/header; notable declarations: CustomClassTracer |
| [`torch/csrc/jit/mobile/model_tracer/KernelDTypeTracer.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/model_tracer/KernelDTypeTracer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/model_tracer/KernelDTypeTracer.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/model_tracer/KernelDTypeTracer.h) | C/C++ source/header; notable declarations: KernelDTypeTracer |
| [`torch/csrc/jit/mobile/model_tracer/MobileModelRunner.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/model_tracer/MobileModelRunner.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/model_tracer/MobileModelRunner.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/model_tracer/MobileModelRunner.h) | C/C++ source/header; notable declarations: MobileModelRunner |
| [`torch/csrc/jit/mobile/model_tracer/OperatorCallTracer.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/model_tracer/OperatorCallTracer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/model_tracer/OperatorCallTracer.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/model_tracer/OperatorCallTracer.h) | C/C++ source/header; notable declarations: OperatorCallTracer |
| [`torch/csrc/jit/mobile/model_tracer/TensorUtils.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/model_tracer/TensorUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/model_tracer/TensorUtils.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/model_tracer/TensorUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/model_tracer/TracerRunner.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/model_tracer/TracerRunner.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/model_tracer/TracerRunner.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/model_tracer/TracerRunner.h) | C/C++ source/header; notable declarations: TracerResult |
| [`torch/csrc/jit/mobile/model_tracer/tracer.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/model_tracer/tracer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/module.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/module.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/module.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/module.h) | C/C++ source/header; notable declarations: CompilationUnit, TORCH_API |
| [`torch/csrc/jit/mobile/nnc/aot_compiler.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/nnc/aot_compiler.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/nnc/aot_compiler.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/nnc/aot_compiler.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/nnc/backend.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/nnc/backend.cpp) | C/C++ source/header; notable declarations: NNCBackend |
| [`torch/csrc/jit/mobile/nnc/context.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/nnc/context.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/nnc/context.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/nnc/context.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/mobile/nnc/registry.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/nnc/registry.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/nnc/registry.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/nnc/registry.h) | C/C++ source/header; notable declarations: TORCH_API, NNCKernel_ |
| [`torch/csrc/jit/mobile/observer.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/observer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/observer.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/observer.h) | C/C++ source/header; notable declarations: MobileDebugInfo, MobileModuleObserver, MobileObserverConfig |
| [`torch/csrc/jit/mobile/parse_bytecode.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/parse_bytecode.cpp) | C/C++ source/header; notable declarations: OpCodeCache |
| [`torch/csrc/jit/mobile/parse_bytecode.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/parse_bytecode.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/parse_operators.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/parse_operators.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/parse_operators.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/parse_operators.h) | C/C++ source/header; notable declarations: MobileModuleLoadOptions |
| [`torch/csrc/jit/mobile/prim_ops_registery.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/prim_ops_registery.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/prim_ops_registery.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/prim_ops_registery.h) | C/C++ source/header; notable declarations: prim_op_fn_register |
| [`torch/csrc/jit/mobile/profiler_edge.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/profiler_edge.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/profiler_edge.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/profiler_edge.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/mobile/promoted_prim_ops.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/promoted_prim_ops.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/promoted_prim_ops.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/promoted_prim_ops.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/quantization.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/quantization.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/quantization.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/quantization.h) | C/C++ source/header; notable declarations: Module, TORCH_API |
| [`torch/csrc/jit/mobile/register_ops_common_utils.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/register_ops_common_utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/register_ops_common_utils.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/register_ops_common_utils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/train/export_data.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/train/export_data.cpp) | C/C++ source/header; notable declarations: IValuePickler |
| [`torch/csrc/jit/mobile/train/export_data.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/train/export_data.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/train/optim/sgd.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/train/optim/sgd.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/train/optim/sgd.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/train/optim/sgd.h) | C/C++ source/header; notable declarations: SGDParamState, TORCH_API |
| [`torch/csrc/jit/mobile/train/random.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/train/random.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/train/random.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/train/random.h) | C/C++ source/header; notable declarations: OutputArchive, InputArchive, TORCH_API |
| [`torch/csrc/jit/mobile/train/sequential.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/train/sequential.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/train/sequential.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/train/sequential.h) | C/C++ source/header; notable declarations: OutputArchive, InputArchive, TORCH_API |
| [`torch/csrc/jit/mobile/type_parser.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/type_parser.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/type_parser.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/type_parser.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`torch/csrc/jit/mobile/upgrader_mobile.cpp`](../../../../OSS/pytorch/torch/csrc/jit/mobile/upgrader_mobile.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/mobile/upgrader_mobile.h`](../../../../OSS/pytorch/torch/csrc/jit/mobile/upgrader_mobile.h) | C/C++ source/header; notable declarations: Instruction, Upgrader, OperatorString, ByteCodeFunctionWithOperator |
| [`torch/csrc/jit/operator_upgraders/README.md`](../../../../OSS/pytorch/torch/csrc/jit/operator_upgraders/README.md) | Documentation: Guidance for Operator Developer; Some examples BC breaking changes; Backward Compatibility Breakage:; The steps to write upgrader:; opening: PyTorch’s operators sometimes require changes for diff… |
| [`torch/csrc/jit/operator_upgraders/upgraders.cpp`](../../../../OSS/pytorch/torch/csrc/jit/operator_upgraders/upgraders.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/operator_upgraders/upgraders.h`](../../../../OSS/pytorch/torch/csrc/jit/operator_upgraders/upgraders.h) | C/C++ source/header; notable declarations: UpgradersMap |
| [`torch/csrc/jit/operator_upgraders/upgraders_entry.cpp`](../../../../OSS/pytorch/torch/csrc/jit/operator_upgraders/upgraders_entry.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/operator_upgraders/upgraders_entry.h`](../../../../OSS/pytorch/torch/csrc/jit/operator_upgraders/upgraders_entry.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/operator_upgraders/utils.cpp`](../../../../OSS/pytorch/torch/csrc/jit/operator_upgraders/utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/operator_upgraders/utils.h`](../../../../OSS/pytorch/torch/csrc/jit/operator_upgraders/utils.h) | C/C++ source/header; notable declarations: UpgraderRange |
| [`torch/csrc/jit/operator_upgraders/version_map.cpp`](../../../../OSS/pytorch/torch/csrc/jit/operator_upgraders/version_map.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/csrc/jit/operator_upgraders/version_map.h`](../../../../OSS/pytorch/torch/csrc/jit/operator_upgraders/version_map.h) | C/C++ source/header; notable declarations: UpgraderEntry |
| [`torch/csrc/jit/resource_guard.h`](../../../../OSS/pytorch/torch/csrc/jit/resource_guard.h) | C/C++ source/header; notable declarations: ResourceGuard |

</details>
