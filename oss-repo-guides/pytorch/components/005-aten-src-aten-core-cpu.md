# Component 005: aten/src/ATen / core, cpu

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 221 · **Common types:** `.h` 161, `.cpp` 57, `.md` 3

## Responsibility and collaboration

ATen defines operator metadata, tensor/core behavior and backend-native execution. It depends on c10 for devices, dispatch keys, ownership and errors; torchgen/tools/autograd generate wrappers from source metadata; tests exercise cross-backend contracts.

**Exact scope:** `aten/src/ATen/core`, `aten/src/ATen/core/boxing`, `aten/src/ATen/core/boxing/impl`, `aten/src/ATen/core/dispatch`, `aten/src/ATen/core/op_registration`, `aten/src/ATen/cpu`, `aten/src/ATen/cpu/vec`, `aten/src/ATen/cpu/vec/sve`, `aten/src/ATen/cpu/vec/vec128`, `aten/src/ATen/cpu/vec/vec128/zarch`, `aten/src/ATen/cpu/vec/vec256`, `aten/src/ATen/cpu/vec/vec256/vsx`, `aten/src/ATen/cpu/vec/vec512`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**ATen operator and backend flow:** For an operator or backend change, follow the operator schema/declaration into torchgen metadata and generated wrappers, then through c10 dispatcher registration and DispatchKeySet selection to the selected ATen implementation. Keep shape/meta behavior and alias/mutation contracts aligned with the backend kernel; compare CPU and device paths when both exist, then read the closest operator/backend tests. This scope participates in that route at the layer named by its exact paths and file hints.

**Scope-specific walk:** `ATen/core` owns Tensor/operator-facing C++ contracts, registration and boxing/dispatch machinery; `cpu/vec` supplies architecture-specific SIMD types. Trace a registered operator through dispatcher selection into a native CPU kernel, then use the vector abstraction only after scalar semantics and dtype/layout requirements are clear.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [003](../components/003-aten-direct-files-tools.md), [009](../components/009-aten-src-aten-native-cpu-cudnn-hip-kleidiai-more.md), [033](../components/033-repository-root-torchgen.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 3](../README.md#phase-3). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`aten/src/ATen/cpu/vml.h` — vrsqrt()](<../../../../OSS/pytorch/aten/src/ATen/cpu/vml.h#L45>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/cpu/vml.h#L45)
- [`aten/src/ATen/core/List_test.cpp` — class/struct T](<../../../../OSS/pytorch/aten/src/ATen/core/List_test.cpp#L11>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/core/List_test.cpp#L11)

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
| [`aten/src/ATen/core/ATenGeneral.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/ATenGeneral.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/ATenGeneral.h`](../../../../OSS/pytorch/aten/src/ATen/core/ATenGeneral.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/ATenOpList.h`](../../../../OSS/pytorch/aten/src/ATen/core/ATenOpList.h) | C/C++ source/header; notable declarations: OperatorName |
| [`aten/src/ATen/core/ATen_fwd.h`](../../../../OSS/pytorch/aten/src/ATen/core/ATen_fwd.h) | C/C++ source/header; notable declarations: List, IListRef, Stream, Scalar, SymInt, SymIntList, Storage, TensorOptions |
| [`aten/src/ATen/core/ATen_pch.h`](../../../../OSS/pytorch/aten/src/ATen/core/ATen_pch.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/Array.h`](../../../../OSS/pytorch/aten/src/ATen/core/Array.h) | C/C++ source/header; notable declarations: Array |
| [`aten/src/ATen/core/BackendSelectFallbackKernel.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/BackendSelectFallbackKernel.cpp) | C/C++ source/header; notable declarations: _ |
| [`aten/src/ATen/core/Backtrace.h`](../../../../OSS/pytorch/aten/src/ATen/core/Backtrace.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/CachingHostAllocator.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/CachingHostAllocator.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/CachingHostAllocator.h`](../../../../OSS/pytorch/aten/src/ATen/core/CachingHostAllocator.h) | C/C++ source/header; notable declarations: HostBlock, alignas, PinnedReserveSegment, TORCH_API, HostBlockPool, HostPrivatePool, CachingHostAllocatorImpl, PendingHostFrees |
| [`aten/src/ATen/core/CheckMemoryFormat.h`](../../../../OSS/pytorch/aten/src/ATen/core/CheckMemoryFormat.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/DeprecatedTypeProperties.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/DeprecatedTypeProperties.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/DeprecatedTypeProperties.h`](../../../../OSS/pytorch/aten/src/ATen/core/DeprecatedTypeProperties.h) | C/C++ source/header; notable declarations: Tensor, TORCH_API |
| [`aten/src/ATen/core/DeprecatedTypePropertiesRegistry.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/DeprecatedTypePropertiesRegistry.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/DeprecatedTypePropertiesRegistry.h`](../../../../OSS/pytorch/aten/src/ATen/core/DeprecatedTypePropertiesRegistry.h) | C/C++ source/header; notable declarations: DeprecatedTypeProperties, TORCH_API |
| [`aten/src/ATen/core/Dict.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/Dict.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/Dict.h`](../../../../OSS/pytorch/aten/src/ATen/core/Dict.h) | C/C++ source/header; notable declarations: IValue, Type, DictKeyHash, DictKeyEqualTo, DictImpl, DictElementTypes, DictEntryRef, DictIterator |
| [`aten/src/ATen/core/Dict_inl.h`](../../../../OSS/pytorch/aten/src/ATen/core/Dict_inl.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/DimVector.h`](../../../../OSS/pytorch/aten/src/ATen/core/DimVector.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/DistributionsHelper.h`](../../../../OSS/pytorch/aten/src/ATen/core/DistributionsHelper.h) | C/C++ source/header; notable declarations: uniform_int_from_to_distribution, uniform_int_full_range_distribution, uniform_int_distribution, uniform_real_distribution, normal_distribution, DiscreteDistributionTy… |
| [`aten/src/ATen/core/Formatting.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/Formatting.cpp) | C/C++ source/header; notable declarations: FormatType, PrintFormat |
| [`aten/src/ATen/core/Formatting.h`](../../../../OSS/pytorch/aten/src/ATen/core/Formatting.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/Generator.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/Generator.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/Generator.h`](../../../../OSS/pytorch/aten/src/ATen/core/Generator.h) | C/C++ source/header; notable declarations: Tensor, TORCH_API |
| [`aten/src/ATen/core/GeneratorForPrivateuseone.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/GeneratorForPrivateuseone.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/GeneratorForPrivateuseone.h`](../../../../OSS/pytorch/aten/src/ATen/core/GeneratorForPrivateuseone.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/core/GraphImplInterface.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/GraphImplInterface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/GraphImplInterface.h`](../../../../OSS/pytorch/aten/src/ATen/core/GraphImplInterface.h) | C/C++ source/header; notable declarations: GraphCaptureMode, TORCH_API |
| [`aten/src/ATen/core/IListRef.h`](../../../../OSS/pytorch/aten/src/ATen/core/IListRef.h) | C/C++ source/header; notable declarations: IListRef, IListRefTag, IListRefTagImpl, IListRefTagImplBase, IListRefIterator |
| [`aten/src/ATen/core/IListRef_inl.h`](../../../../OSS/pytorch/aten/src/ATen/core/IListRef_inl.h) | C/C++ source/header; notable declarations: Tensor, OptionalTensorRef, IListRefTagImplBase, IListRefTagImpl |
| [`aten/src/ATen/core/IListRef_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/IListRef_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/LegacyTypeDispatch.h`](../../../../OSS/pytorch/aten/src/ATen/core/LegacyTypeDispatch.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/core/List.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/List.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/List.h`](../../../../OSS/pytorch/aten/src/ATen/core/List.h) | C/C++ source/header; notable declarations: Tensor, IValue, Type, ListImpl, ListElementConstReferenceTraits, ListElementReference, ListIterator, T |
| [`aten/src/ATen/core/List_inl.h`](../../../../OSS/pytorch/aten/src/ATen/core/List_inl.h) | C/C++ source/header; notable declarations: ListElementFrom |
| [`aten/src/ATen/core/List_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/List_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/MT19937RNGEngine.h`](../../../../OSS/pytorch/aten/src/ATen/core/MT19937RNGEngine.h) | C/C++ source/header; notable declarations: mt19937_data_pod, mt19937_engine |
| [`aten/src/ATen/core/MetaFallbackKernel.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/MetaFallbackKernel.cpp) | C/C++ source/header; notable declarations: _ |
| [`aten/src/ATen/core/NestedIntSymNodeImpl.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/NestedIntSymNodeImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/NestedIntSymNodeImpl.h`](../../../../OSS/pytorch/aten/src/ATen/core/NestedIntSymNodeImpl.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/core/PhiloxRNGEngine.h`](../../../../OSS/pytorch/aten/src/ATen/core/PhiloxRNGEngine.h) | C/C++ source/header; notable declarations: philox_engine |
| [`aten/src/ATen/core/PythonFallbackKernel.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/PythonFallbackKernel.cpp) | C/C++ source/header; notable declarations: StashTLSOnEntryGuard, _ |
| [`aten/src/ATen/core/PythonFallbackKernel.h`](../../../../OSS/pytorch/aten/src/ATen/core/PythonFallbackKernel.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/core/PythonOpRegistrationTrampoline.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/PythonOpRegistrationTrampoline.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/PythonOpRegistrationTrampoline.h`](../../../../OSS/pytorch/aten/src/ATen/core/PythonOpRegistrationTrampoline.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/core/QuantizerBase.h`](../../../../OSS/pytorch/aten/src/ATen/core/QuantizerBase.h) | C/C++ source/header; notable declarations: Tensor, QTensorImpl, Quantizer, TORCH_API |
| [`aten/src/ATen/core/README.md`](../../../../OSS/pytorch/aten/src/ATen/core/README.md) | Documentation: ATen Core; opening: ATen Core --------- |
| [`aten/src/ATen/core/Range.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/Range.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/Range.h`](../../../../OSS/pytorch/aten/src/ATen/core/Range.h) | C/C++ source/header; notable declarations: Range |
| [`aten/src/ATen/core/Reduction.h`](../../../../OSS/pytorch/aten/src/ATen/core/Reduction.h) | C/C++ source/header; notable declarations: Reduction |
| [`aten/src/ATen/core/Scalar.h`](../../../../OSS/pytorch/aten/src/ATen/core/Scalar.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/ScalarType.h`](../../../../OSS/pytorch/aten/src/ATen/core/ScalarType.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/Tensor.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/Tensor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/Tensor.h`](../../../../OSS/pytorch/aten/src/ATen/core/Tensor.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/core/TensorAccessor.h`](../../../../OSS/pytorch/aten/src/ATen/core/TensorAccessor.h) | C/C++ source/header; notable declarations: IndexBoundsCheck |
| [`aten/src/ATen/core/TensorBase.h`](../../../../OSS/pytorch/aten/src/ATen/core/TensorBase.h) | C/C++ source/header; notable declarations: Scalar, Node, Tensor, TensorBase, TORCH_API, unsafe_borrow_t, MaybeOwnedTraits, ExclusivelyOwnedTraits |
| [`aten/src/ATen/core/TorchDispatchUtils.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/TorchDispatchUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/TorchDispatchUtils.h`](../../../../OSS/pytorch/aten/src/ATen/core/TorchDispatchUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/TransformationHelper.h`](../../../../OSS/pytorch/aten/src/ATen/core/TransformationHelper.h) | C/C++ source/header; notable declarations: DistAccumType |
| [`aten/src/ATen/core/UndefinedTensorImpl.h`](../../../../OSS/pytorch/aten/src/ATen/core/UndefinedTensorImpl.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/UnsafeFromTH.h`](../../../../OSS/pytorch/aten/src/ATen/core/UnsafeFromTH.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/VariableFallbackKernel.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/VariableFallbackKernel.cpp) | C/C++ source/header; notable declarations: _ |
| [`aten/src/ATen/core/VariableHooksInterface.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/VariableHooksInterface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/VariableHooksInterface.h`](../../../../OSS/pytorch/aten/src/ATen/core/VariableHooksInterface.h) | C/C++ source/header; notable declarations: Node, TORCH_API |
| [`aten/src/ATen/core/Variadic.h`](../../../../OSS/pytorch/aten/src/ATen/core/Variadic.h) | C/C++ source/header; notable declarations: IterArgs |
| [`aten/src/ATen/core/adaption.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/adaption.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/alias_info.h`](../../../../OSS/pytorch/aten/src/ATen/core/alias_info.h) | C/C++ source/header; notable declarations: AliasInfo, hash |
| [`aten/src/ATen/core/blob.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/blob.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/blob.h`](../../../../OSS/pytorch/aten/src/ATen/core/blob.h) | C/C++ source/header; notable declarations: Tensor, TORCH_API |
| [`aten/src/ATen/core/boxing/BoxedKernel.h`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/BoxedKernel.h) | C/C++ source/header; notable declarations: IValue, OperatorHandle, KernelFunction, TORCH_API |
| [`aten/src/ATen/core/boxing/BoxedKernel_impl.h`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/BoxedKernel_impl.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/boxing/KernelFunction.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/KernelFunction.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/boxing/KernelFunction.h`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/KernelFunction.h) | C/C++ source/header; notable declarations: OperatorHandle, OperatorKernel, KernelFunction, KernelToken, SafeKernelFunction, remove_symint, maybe_keep_symint, fn_remove_symint |
| [`aten/src/ATen/core/boxing/KernelFunction_impl.h`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/KernelFunction_impl.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/boxing/KernelFunction_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/KernelFunction_test.cpp) | C/C++ source/header; notable declarations: unboxed_functor_with_return, unboxed_functor_without_return, unboxed_functor_with_return_factory, unboxed_functor_without_return_factory |
| [`aten/src/ATen/core/boxing/OperatorKernel.h`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/OperatorKernel.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/core/boxing/impl/WrapFunctionIntoFunctor.h`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/impl/WrapFunctionIntoFunctor.h) | C/C++ source/header; notable declarations: WrapFunctionIntoFunctor_, WrapFunctionIntoFunctor |
| [`aten/src/ATen/core/boxing/impl/WrapFunctionIntoRuntimeFunctor.h`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/impl/WrapFunctionIntoRuntimeFunctor.h) | C/C++ source/header; notable declarations: WrapFunctionIntoRuntimeFunctor_ |
| [`aten/src/ATen/core/boxing/impl/boxing.h`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/impl/boxing.h) | C/C++ source/header; notable declarations: is_mutable_tensor_ref, is_tuple_of_mutable_tensor_refs, has_ivalue_to, ivalue_to_helper, BoxedSize, PopResult, BoxedKernelWrapper |
| [`aten/src/ATen/core/boxing/impl/kernel_function_legacy_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/impl/kernel_function_legacy_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/boxing/impl/kernel_function_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/impl/kernel_function_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/boxing/impl/kernel_lambda_legacy_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/impl/kernel_lambda_legacy_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/boxing/impl/kernel_lambda_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/impl/kernel_lambda_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/boxing/impl/kernel_stackbased_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/impl/kernel_stackbased_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/boxing/impl/make_boxed_from_unboxed_functor.h`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/impl/make_boxed_from_unboxed_functor.h) | C/C++ source/header; notable declarations: OperatorHandle, assert_is_valid_input_type, TypeCheckHelper, assert_is_valid_output_type, decay_if_not_tensor, ivalue_to_arg, return_to_ivalue, wrap_kernel_functor_unb… |
| [`aten/src/ATen/core/boxing/impl/make_boxed_from_unboxed_functor_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/impl/make_boxed_from_unboxed_functor_test.cpp) | C/C++ source/header; notable declarations: ErrorKernel, IncrementKernel, DecrementKernel, KernelWithoutOutput, KernelWithZeroOutputs, KernelWithIntOutput, KernelWithTensorOutput, KernelWithTensorListOutput |
| [`aten/src/ATen/core/boxing/impl/test_helpers.h`](../../../../OSS/pytorch/aten/src/ATen/core/boxing/impl/test_helpers.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/builtin_function.h`](../../../../OSS/pytorch/aten/src/ATen/core/builtin_function.h) | C/C++ source/header; notable declarations: BuiltinOpFunction |
| [`aten/src/ATen/core/class_type.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/class_type.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/class_type.h`](../../../../OSS/pytorch/aten/src/ATen/core/class_type.h) | C/C++ source/header; notable declarations: CompilationUnit, Function, FunctionSchema, AttributeKind, TORCH_API, ClassType, Property |
| [`aten/src/ATen/core/custom_class.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/custom_class.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/custom_class.h`](../../../../OSS/pytorch/aten/src/ATen/core/custom_class.h) | C/C++ source/header; notable declarations: ClassType |
| [`aten/src/ATen/core/dispatch/CppSignature.h`](../../../../OSS/pytorch/aten/src/ATen/core/dispatch/CppSignature.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/core/dispatch/CppSignature_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/dispatch/CppSignature_test.cpp) | C/C++ source/header; notable declarations: Functor |
| [`aten/src/ATen/core/dispatch/DispatchKeyExtractor.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/dispatch/DispatchKeyExtractor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/dispatch/DispatchKeyExtractor.h`](../../../../OSS/pytorch/aten/src/ATen/core/dispatch/DispatchKeyExtractor.h) | C/C++ source/header; notable declarations: MultiDispatchKeySet, TORCH_API, CachedTypes |
| [`aten/src/ATen/core/dispatch/Dispatcher.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/dispatch/Dispatcher.cpp) | C/C++ source/header; notable declarations: RegistrationListenerList |
| [`aten/src/ATen/core/dispatch/Dispatcher.h`](../../../../OSS/pytorch/aten/src/ATen/core/dispatch/Dispatcher.h) | C/C++ source/header; notable declarations: DispatchTraceNestingGuard, TORCH_API, TypedOperatorHandle, RegistrationListenerList, SchemaRegistrationHandleRAII, OperatorDef, Guard, CaptureKernelCall |
| [`aten/src/ATen/core/dispatch/ObservedOperators.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/dispatch/ObservedOperators.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/dispatch/ObservedOperators.h`](../../../../OSS/pytorch/aten/src/ATen/core/dispatch/ObservedOperators.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/core/dispatch/OperatorEntry.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/dispatch/OperatorEntry.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/dispatch/OperatorEntry.h`](../../../../OSS/pytorch/aten/src/ATen/core/dispatch/OperatorEntry.h) | C/C++ source/header; notable declarations: Dispatcher, AnnotatedKernel, AnnotatedSchema, TORCH_API, CppSignatureWithDebug |
| [`aten/src/ATen/core/dispatch/OperatorOptions.h`](../../../../OSS/pytorch/aten/src/ATen/core/dispatch/OperatorOptions.h) | C/C++ source/header; notable declarations: AliasAnalysisKind |
| [`aten/src/ATen/core/dispatch/README.md`](../../../../OSS/pytorch/aten/src/ATen/core/dispatch/README.md) | Documentation; opening: This folder contains the c10 dispatcher. This dispatcher is a single point through which we are planning to route all ke… |
| [`aten/src/ATen/core/dispatch/RegistrationHandleRAII.h`](../../../../OSS/pytorch/aten/src/ATen/core/dispatch/RegistrationHandleRAII.h) | C/C++ source/header; notable declarations: RegistrationHandleRAII |
| [`aten/src/ATen/core/dispatch/backend_fallback_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/dispatch/backend_fallback_test.cpp) | C/C++ source/header; notable declarations: GenericWrapperTensorImpl |
| [`aten/src/ATen/core/dynamic_type.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/dynamic_type.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/dynamic_type.h`](../../../../OSS/pytorch/aten/src/ATen/core/dynamic_type.h) | C/C++ source/header; notable declarations: DynamicType, LabeledDynamicType, Arguments, Tag, DynamicTypeTrait, TORCH_API |
| [`aten/src/ATen/core/enum_tag.h`](../../../../OSS/pytorch/aten/src/ATen/core/enum_tag.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/enum_type.h`](../../../../OSS/pytorch/aten/src/ATen/core/enum_type.h) | C/C++ source/header; notable declarations: EnumType, TORCH_API |
| [`aten/src/ATen/core/function.h`](../../../../OSS/pytorch/aten/src/ATen/core/function.h) | C/C++ source/header; notable declarations: FunctionSchema, Graph, Code, RecursiveMethodCallError, TORCH_API |
| [`aten/src/ATen/core/function_schema.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/function_schema.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/function_schema.h`](../../../../OSS/pytorch/aten/src/ATen/core/function_schema.h) | C/C++ source/header; notable declarations: Argument, FunctionSchema, TORCH_API, struct, hash |
| [`aten/src/ATen/core/function_schema_inl.h`](../../../../OSS/pytorch/aten/src/ATen/core/function_schema_inl.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/functional.h`](../../../../OSS/pytorch/aten/src/ATen/core/functional.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/grad_mode.h`](../../../../OSS/pytorch/aten/src/ATen/core/grad_mode.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/interned_strings.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/interned_strings.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/interned_strings.h`](../../../../OSS/pytorch/aten/src/ATen/core/interned_strings.h) | C/C++ source/header; notable declarations: _keys |
| [`aten/src/ATen/core/interned_strings_class.h`](../../../../OSS/pytorch/aten/src/ATen/core/interned_strings_class.h) | C/C++ source/header; notable declarations: TORCH_API, SymbolInfo |
| [`aten/src/ATen/core/ivalue.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/ivalue.cpp) | C/C++ source/header; notable declarations: Ctx |
| [`aten/src/ATen/core/ivalue.h`](../../../../OSS/pytorch/aten/src/ATen/core/ivalue.h) | C/C++ source/header; notable declarations: TORCH_API, Function, CompilationUnit, Module, Dict, List, IListRef, IValue |
| [`aten/src/ATen/core/ivalue_inl.h`](../../../../OSS/pytorch/aten/src/ATen/core/ivalue_inl.h) | C/C++ source/header; notable declarations: Function, CompilationUnit, IValue, ClassType, TupleType, EnumType, InferredType, tagged_capsule |
| [`aten/src/ATen/core/ivalue_to.h`](../../../../OSS/pytorch/aten/src/ATen/core/ivalue_to.h) | C/C++ source/header; notable declarations: Tensor, IValue, ivalue_to_const_ref_overload_return |
| [`aten/src/ATen/core/jit_type.h`](../../../../OSS/pytorch/aten/src/ATen/core/jit_type.h) | C/C++ source/header; notable declarations: Function, Dict, IValue, FunctionSchema, NamedType, AnyType, TORCH_API, SingleElementType |
| [`aten/src/ATen/core/jit_type_base.h`](../../../../OSS/pytorch/aten/src/ATen/core/jit_type_base.h) | C/C++ source/header; notable declarations: TypeKind, Type, SharedType, IsSingletonType, CastReturnType, CastConstReturnType, as_shared_type, TORCH_API |
| [`aten/src/ATen/core/library.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/library.cpp) | C/C++ source/header; notable declarations: _ |
| [`aten/src/ATen/core/op_registration/README.md`](../../../../OSS/pytorch/aten/src/ATen/core/op_registration/README.md) | Documentation: Howto: Writing PyTorch Operators; native_functions.yaml vs custom operators; So when should you **not** use `native_functions.yaml`?; What is the price for using the custom operator API instead o… |
| [`aten/src/ATen/core/op_registration/adaption.h`](../../../../OSS/pytorch/aten/src/ATen/core/op_registration/adaption.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/op_registration/infer_schema.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/op_registration/infer_schema.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/op_registration/infer_schema.h`](../../../../OSS/pytorch/aten/src/ATen/core/op_registration/infer_schema.h) | C/C++ source/header; notable declarations: ArgumentDef, bool_t, createArguments, createReturns, createSingleReturn |
| [`aten/src/ATen/core/op_registration/op_allowlist.h`](../../../../OSS/pytorch/aten/src/ATen/core/op_registration/op_allowlist.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/op_registration/op_allowlist_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/op_registration/op_allowlist_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/op_registration/op_registration.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/op_registration/op_registration.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/op_registration/op_registration.h`](../../../../OSS/pytorch/aten/src/ATen/core/op_registration/op_registration.h) | C/C++ source/header; notable declarations: TORCH_API, KernelRegistrationConfig |
| [`aten/src/ATen/core/op_registration/op_registration_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/op_registration/op_registration_test.cpp) | C/C++ source/header; notable declarations: DummyKernel, MockKernel, DummyKernelWithIntParam, TestModernAPI, TestLegacyAPI, TestModernAndLegacyAPI, ArgTypeTestKernel, testArgTypes |
| [`aten/src/ATen/core/operator_name.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/operator_name.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/operator_name.h`](../../../../OSS/pytorch/aten/src/ATen/core/operator_name.h) | C/C++ source/header; notable declarations: OperatorName, OperatorNameView, hash |
| [`aten/src/ATen/core/qualified_name.h`](../../../../OSS/pytorch/aten/src/ATen/core/qualified_name.h) | C/C++ source/header; notable declarations: QualifiedName, hash |
| [`aten/src/ATen/core/register_symbols.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/register_symbols.cpp) | C/C++ source/header; notable declarations: Entry |
| [`aten/src/ATen/core/rref_interface.h`](../../../../OSS/pytorch/aten/src/ATen/core/rref_interface.h) | C/C++ source/header; notable declarations: Type, C10_EXPORT |
| [`aten/src/ATen/core/stack.h`](../../../../OSS/pytorch/aten/src/ATen/core/stack.h) | C/C++ source/header; notable declarations: Operation, TuplePacker |
| [`aten/src/ATen/core/symbol.h`](../../../../OSS/pytorch/aten/src/ATen/core/symbol.h) | C/C++ source/header; notable declarations: TORCH_API, hash |
| [`aten/src/ATen/core/tensor_type.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/tensor_type.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/type.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/type.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/type_factory.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/type_factory.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/type_factory.h`](../../../../OSS/pytorch/aten/src/ATen/core/type_factory.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/core/type_ptr.h`](../../../../OSS/pytorch/aten/src/ATen/core/type_ptr.h) | C/C++ source/header; notable declarations: SingletonTypePtr |
| [`aten/src/ATen/core/typeid.h`](../../../../OSS/pytorch/aten/src/ATen/core/typeid.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/core/union_type.cpp`](../../../../OSS/pytorch/aten/src/ATen/core/union_type.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/FlushDenormal.cpp`](../../../../OSS/pytorch/aten/src/ATen/cpu/FlushDenormal.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/FlushDenormal.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/FlushDenormal.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/StatelessPhilox4x32.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/StatelessPhilox4x32.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/Utils.cpp`](../../../../OSS/pytorch/aten/src/ATen/cpu/Utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/Utils.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/Utils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/vec/functional.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/functional.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/vec/functional_base.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/functional_base.h) | C/C++ source/header; notable declarations: should_prefer_converting_through_float, VecReduceAllSIMD |
| [`aten/src/ATen/cpu/vec/functional_bfloat16.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/functional_bfloat16.h) | C/C++ source/header; notable declarations: VecScalarType |
| [`aten/src/ATen/cpu/vec/intrinsics.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/intrinsics.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/vec/sve/sve_helper.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/sve/sve_helper.h) | C/C++ source/header; notable declarations: SveVecBool |
| [`aten/src/ATen/cpu/vec/sve/vec_bfloat16.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/sve/vec_bfloat16.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, VecBoolType, Vectorized |
| [`aten/src/ATen/cpu/vec/sve/vec_common_sve.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/sve/vec_common_sve.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/vec/sve/vec_double.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/sve/vec_double.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, VecBoolType, Vectorized |
| [`aten/src/ATen/cpu/vec/sve/vec_float.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/sve/vec_float.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, VecBoolType, Vectorized |
| [`aten/src/ATen/cpu/vec/sve/vec_int.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/sve/vec_int.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, VecBoolType, Vectorized |
| [`aten/src/ATen/cpu/vec/sve/vec_qint.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/sve/vec_qint.h) | C/C++ source/header; notable declarations: VectorizedQuantizedConverter, is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec.h) | C/C++ source/header; notable declarations: VecHoldType |
| [`aten/src/ATen/cpu/vec/vec128/vec128.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec128/vec128.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/vec/vec128/vec128_bfloat16_neon.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec128/vec128_bfloat16_neon.h) | C/C++ source/header; notable declarations: BlendBFloat16Regs, is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec128/vec128_cast_neon.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec128/vec128_cast_neon.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/vec/vec128/vec128_convert.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec128/vec128_convert.h) | C/C++ source/header; notable declarations: VecConvert |
| [`aten/src/ATen/cpu/vec/vec128/vec128_double_neon.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec128/vec128_double_neon.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec128/vec128_float_neon.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec128/vec128_float_neon.h) | C/C++ source/header; notable declarations: BlendRegs, is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec128/vec128_half_neon.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec128/vec128_half_neon.h) | C/C++ source/header; notable declarations: BlendHalfRegs, is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec128/vec128_int_aarch64.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec128/vec128_int_aarch64.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec128/vec128_reduced_precision_common_neon.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec128/vec128_reduced_precision_common_neon.h) | C/C++ source/header; notable declarations: Vectorized16 |
| [`aten/src/ATen/cpu/vec/vec128/vec128_uint_aarch64.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec128/vec128_uint_aarch64.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec128/zarch/vec128_zarch.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec128/zarch/vec128_zarch.h) | C/C++ source/header; notable declarations: VecBinaryType, VecInnerType, is_vec_specialized_for, Vectorized, LoaduHelper, StoreHelper, unpack_type, pack_type |
| [`aten/src/ATen/cpu/vec/vec256/vec256.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vec256.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/vec/vec256/vec256_16bit_float.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vec256_16bit_float.h) | C/C++ source/header; notable declarations: Vectorized16 |
| [`aten/src/ATen/cpu/vec/vec256/vec256_bfloat16.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vec256_bfloat16.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec256/vec256_complex_double.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vec256_complex_double.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec256/vec256_complex_float.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vec256_complex_float.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec256/vec256_convert.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vec256_convert.h) | C/C++ source/header; notable declarations: VecConvert |
| [`aten/src/ATen/cpu/vec/vec256/vec256_double.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vec256_double.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec256/vec256_float.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vec256_float.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec256/vec256_half.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vec256_half.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec256/vec256_int.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vec256_int.h) | C/C++ source/header; notable declarations: Vectorizedi, is_vec_specialized_for, Vectorized, Vectorized8, T |
| [`aten/src/ATen/cpu/vec/vec256/vec256_mask.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vec256_mask.h) | C/C++ source/header; notable declarations: VecMaskLoad, VecMaskCast, VecMaskCheck |
| [`aten/src/ATen/cpu/vec/vec256/vec256_qint.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vec256_qint.h) | C/C++ source/header; notable declarations: Vectorizedqi, is_vec_specialized_for, Vectorized, VectorizedQuantizedConverter |
| [`aten/src/ATen/cpu/vec/vec256/vsx/vec256_bfloat16_vsx.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vsx/vec256_bfloat16_vsx.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/vec/vec256/vsx/vec256_common_vsx.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vsx/vec256_common_vsx.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/vec/vec256/vsx/vec256_complex_double_vsx.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vsx/vec256_complex_double_vsx.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec256/vsx/vec256_complex_float_vsx.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vsx/vec256_complex_float_vsx.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec256/vsx/vec256_double_vsx.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vsx/vec256_double_vsx.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec256/vsx/vec256_float_vsx.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vsx/vec256_float_vsx.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec256/vsx/vec256_int16_vsx.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vsx/vec256_int16_vsx.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec256/vsx/vec256_int32_vsx.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vsx/vec256_int32_vsx.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec256/vsx/vec256_int64_vsx.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vsx/vec256_int64_vsx.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec256/vsx/vec256_mask_vsx.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vsx/vec256_mask_vsx.h) | C/C++ source/header; notable declarations: VecMaskCast |
| [`aten/src/ATen/cpu/vec/vec256/vsx/vec256_qint32_vsx.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vsx/vec256_qint32_vsx.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec256/vsx/vec256_qint8_vsx.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vsx/vec256_qint8_vsx.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec256/vsx/vec256_quint8_vsx.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vsx/vec256_quint8_vsx.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec256/vsx/vsx_helpers.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec256/vsx/vsx_helpers.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/vec/vec512/vec512.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec512/vec512.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/vec/vec512/vec512_bfloat16.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec512/vec512_bfloat16.h) | C/C++ source/header; notable declarations: Vectorized16, is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec512/vec512_complex_double.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec512/vec512_complex_double.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec512/vec512_complex_float.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec512/vec512_complex_float.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec512/vec512_convert.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec512/vec512_convert.h) | C/C++ source/header; notable declarations: VecConvert, VecRoundConvert |
| [`aten/src/ATen/cpu/vec/vec512/vec512_double.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec512/vec512_double.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec512/vec512_float.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec512/vec512_float.h) | C/C++ source/header; notable declarations: is_vec_specialized_for, Vectorized |
| [`aten/src/ATen/cpu/vec/vec512/vec512_float8.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec512/vec512_float8.h) | C/C++ source/header; notable declarations: Vectorizedf8, Vectorized |
| [`aten/src/ATen/cpu/vec/vec512/vec512_int.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec512/vec512_int.h) | C/C++ source/header; notable declarations: Vectorizedi, is_vec_specialized_for, Vectorized, Vectorized8, T |
| [`aten/src/ATen/cpu/vec/vec512/vec512_mask.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec512/vec512_mask.h) | C/C++ source/header; notable declarations: VecMaskLoad, VecMaskCast, VecMaskCheck |
| [`aten/src/ATen/cpu/vec/vec512/vec512_qint.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec512/vec512_qint.h) | C/C++ source/header; notable declarations: Vectorizedqi, is_vec_specialized_for, Vectorized, VectorizedQuantizedConverter |
| [`aten/src/ATen/cpu/vec/vec_base.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec_base.h) | C/C++ source/header; notable declarations: is_floating_point, is_reduced_floating_point, is_8bit_integer, int_of_size, is_vec_specialized_for, VecBoolType, Vectorized, T |
| [`aten/src/ATen/cpu/vec/vec_convert.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec_convert.h) | C/C++ source/header; notable declarations: VecConvert, VecRoundConvert |
| [`aten/src/ATen/cpu/vec/vec_half.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec_half.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/vec/vec_mask.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec_mask.h) | C/C++ source/header; notable declarations: VecMask, VecMaskLoad, VecMaskTo, VecMaskCast, VecMaskCheck |
| [`aten/src/ATen/cpu/vec/vec_n.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec_n.h) | C/C++ source/header; notable declarations: VectorizedN |
| [`aten/src/ATen/cpu/vec/vec_quant.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vec/vec_quant.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cpu/vml.h`](../../../../OSS/pytorch/aten/src/ATen/cpu/vml.h) | C/C++ source/header; follow included declarations and callers |

</details>

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 12 — torch.nn.functional and Dispatch Semantics](../../../originals/pytorch-systems-and-deployment-curriculum/modules/12-torch-nn-functional-and-dispatch-semantics.md)
- [Module 37 — Dispatcher, ATen, and Autograd in C++](../../../originals/pytorch-systems-and-deployment-curriculum/modules/37-dispatcher-aten-and-autograd-in-cpp.md)

### Combined weekly plans
- [Week 02: Tensor shapes, layouts and C++ control flow](../../../weeks/week-02.md)
- [Week 04: Autograd, RAII and the first case study](../../../weeks/week-04.md)
- [Week 18: Custom operators, dispatcher and native build boundaries](../../../weeks/week-18.md)
