# Component 025: c10 / util, xpu

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 185 · **Common types:** `.h` 127, `.cpp` 54, `.txt` 2, `.bzl` 1, `.in` 1

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `c10/util`, `c10/xpu`, `c10/xpu/impl`, `c10/xpu/test`, `c10/xpu/test/impl`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**c10 runtime foundation flow:** Read low-level value, device, dispatch-key, allocator, guard, error and utility contracts before their ATen consumers. A frontend chooses an operation; c10 owns fundamental runtime types and platform abstractions used to represent it; ATen consumes those contracts for tensor/operator behavior. When changing a low-level primitive, test lifetime, error and backend/guard behavior at its c10 tests and an ATen-facing test.

**Scope-specific walk:** `c10/util` is the cross-platform utility layer and `c10/xpu` adds XPU guards/runtime/testing. Track ownership, synchronization, error and portability assumptions through utilities before using them from ATen; use component 024 for core types and component 008/013 for backend-facing tests and operations.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [005](../components/005-aten-src-aten-core-cpu.md), [024](../components/024-c10-direct-files-benchmark-core-cuda-more.md), [034](../components/034-test-cpp.md) and the matching phase in [repo traversal Phase 4](../README.md#phase-4). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`c10/util/env.h` — set_env()](<../../../../OSS/pytorch/c10/util/env.h#L10>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/c10/util/env.h#L10)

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
| [`c10/util/AbortHandler.h`](../../../../OSS/pytorch/c10/util/AbortHandler.h) | C/C++ source/header; notable declarations: AbortHandlerHelper |
| [`c10/util/ApproximateClock.cpp`](../../../../OSS/pytorch/c10/util/ApproximateClock.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/ApproximateClock.h`](../../../../OSS/pytorch/c10/util/ApproximateClock.h) | C/C++ source/header; notable declarations: timespec, C10_API, UnixAndApproximateTimePair |
| [`c10/util/ArrayRef.h`](../../../../OSS/pytorch/c10/util/ArrayRef.h) | C/C++ source/header; notable declarations: ArrayRef |
| [`c10/util/BFloat16-inl.h`](../../../../OSS/pytorch/c10/util/BFloat16-inl.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/BFloat16-math.h`](../../../../OSS/pytorch/c10/util/BFloat16-math.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/BFloat16.h`](../../../../OSS/pytorch/c10/util/BFloat16.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Backtrace.cpp`](../../../../OSS/pytorch/c10/util/Backtrace.cpp) | C/C++ source/header; notable declarations: GetBacktraceImpl, AndroidBacktraceState, _Unwind_Context, FrameInformation, SymbolHelper, LazyBacktrace |
| [`c10/util/Backtrace.h`](../../../../OSS/pytorch/c10/util/Backtrace.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Bfloat16.cpp`](../../../../OSS/pytorch/c10/util/Bfloat16.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Bitset.h`](../../../../OSS/pytorch/c10/util/Bitset.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/C++17.h`](../../../../OSS/pytorch/c10/util/C%2B%2B17.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/CallOnce.h`](../../../../OSS/pytorch/c10/util/CallOnce.h) | C/C++ source/header; notable declarations: once_flag |
| [`c10/util/ConstexprCrc.h`](../../../../OSS/pytorch/c10/util/ConstexprCrc.h) | C/C++ source/header; notable declarations: crc64_t |
| [`c10/util/DeadlockDetection.cpp`](../../../../OSS/pytorch/c10/util/DeadlockDetection.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/DeadlockDetection.h`](../../../../OSS/pytorch/c10/util/DeadlockDetection.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/util/Deprecated.h`](../../../../OSS/pytorch/c10/util/Deprecated.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/DimVector.h`](../../../../OSS/pytorch/c10/util/DimVector.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/DynamicCounter.cpp`](../../../../OSS/pytorch/c10/util/DynamicCounter.cpp) | C/C++ source/header; notable declarations: DynamicCounter |
| [`c10/util/DynamicCounter.h`](../../../../OSS/pytorch/c10/util/DynamicCounter.h) | C/C++ source/header; notable declarations: C10_API, Guard, DynamicCounterBackendIf |
| [`c10/util/Enumerate.h`](../../../../OSS/pytorch/c10/util/Enumerate.h) | C/C++ source/header; notable declarations: MakeConst, Enumerator, Proxy, RangeEnumerator |
| [`c10/util/Exception.cpp`](../../../../OSS/pytorch/c10/util/Exception.cpp) | C/C++ source/header; notable declarations: ThreadWarningHandler |
| [`c10/util/Exception.h`](../../../../OSS/pytorch/c10/util/Exception.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/util/ExclusivelyOwned.h`](../../../../OSS/pytorch/c10/util/ExclusivelyOwned.h) | C/C++ source/header; notable declarations: ExclusivelyOwnedTraits, ExclusivelyOwned |
| [`c10/util/ExclusivelyOwnedTensorTraits.h`](../../../../OSS/pytorch/c10/util/ExclusivelyOwnedTensorTraits.h) | C/C++ source/header; notable declarations: ExclusivelyOwnedTensorTraits |
| [`c10/util/FbcodeMaps.h`](../../../../OSS/pytorch/c10/util/FbcodeMaps.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/FileSystem.h`](../../../../OSS/pytorch/c10/util/FileSystem.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Flags.h`](../../../../OSS/pytorch/c10/util/Flags.h) | C/C++ source/header; notable declarations: C10_API, C10FlagParser_ |
| [`c10/util/Float4_e2m1fn_x2.h`](../../../../OSS/pytorch/c10/util/Float4_e2m1fn_x2.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Float8_e4m3fn-inl.h`](../../../../OSS/pytorch/c10/util/Float8_e4m3fn-inl.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Float8_e4m3fn.cpp`](../../../../OSS/pytorch/c10/util/Float8_e4m3fn.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Float8_e4m3fn.h`](../../../../OSS/pytorch/c10/util/Float8_e4m3fn.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Float8_e4m3fnuz-inl.h`](../../../../OSS/pytorch/c10/util/Float8_e4m3fnuz-inl.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Float8_e4m3fnuz.cpp`](../../../../OSS/pytorch/c10/util/Float8_e4m3fnuz.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Float8_e4m3fnuz.h`](../../../../OSS/pytorch/c10/util/Float8_e4m3fnuz.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Float8_e5m2-inl.h`](../../../../OSS/pytorch/c10/util/Float8_e5m2-inl.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Float8_e5m2.cpp`](../../../../OSS/pytorch/c10/util/Float8_e5m2.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Float8_e5m2.h`](../../../../OSS/pytorch/c10/util/Float8_e5m2.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Float8_e5m2fnuz-inl.h`](../../../../OSS/pytorch/c10/util/Float8_e5m2fnuz-inl.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Float8_e5m2fnuz.cpp`](../../../../OSS/pytorch/c10/util/Float8_e5m2fnuz.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Float8_e5m2fnuz.h`](../../../../OSS/pytorch/c10/util/Float8_e5m2fnuz.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Float8_e5m3fnu.cpp`](../../../../OSS/pytorch/c10/util/Float8_e5m3fnu.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Float8_e5m3fnu.h`](../../../../OSS/pytorch/c10/util/Float8_e5m3fnu.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Float8_e8m0fnu-inl.h`](../../../../OSS/pytorch/c10/util/Float8_e8m0fnu-inl.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Float8_e8m0fnu.cpp`](../../../../OSS/pytorch/c10/util/Float8_e8m0fnu.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Float8_e8m0fnu.h`](../../../../OSS/pytorch/c10/util/Float8_e8m0fnu.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/FunctionRef.h`](../../../../OSS/pytorch/c10/util/FunctionRef.h) | C/C++ source/header; notable declarations: function_ref |
| [`c10/util/Gauge.cpp`](../../../../OSS/pytorch/c10/util/Gauge.cpp) | C/C++ source/header; notable declarations: GaugeImpl |
| [`c10/util/Gauge.h`](../../../../OSS/pytorch/c10/util/Gauge.h) | C/C++ source/header; notable declarations: GaugeImpl, GaugeBackendIf, GaugeBackendFactoryIf, C10_API |
| [`c10/util/Half-inl.h`](../../../../OSS/pytorch/c10/util/Half-inl.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Half.cpp`](../../../../OSS/pytorch/c10/util/Half.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Half.h`](../../../../OSS/pytorch/c10/util/Half.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/IdWrapper.h`](../../../../OSS/pytorch/c10/util/IdWrapper.h) | C/C++ source/header; notable declarations: IdWrapper, hash |
| [`c10/util/IntegerDivider.h`](../../../../OSS/pytorch/c10/util/IntegerDivider.h) | C/C++ source/header; notable declarations: DivMod, IntDivider |
| [`c10/util/IntrusiveList.h`](../../../../OSS/pytorch/c10/util/IntrusiveList.h) | C/C++ source/header; notable declarations: IntrusiveList, IntrusiveListHook, ListIterator |
| [`c10/util/Lazy.h`](../../../../OSS/pytorch/c10/util/Lazy.h) | C/C++ source/header; notable declarations: OptimisticLazy, LazyValue, OptimisticLazyValue, PrecomputedLazyValue |
| [`c10/util/LeftRight.cpp`](../../../../OSS/pytorch/c10/util/LeftRight.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/LeftRight.h`](../../../../OSS/pytorch/c10/util/LeftRight.h) | C/C++ source/header; notable declarations: IncrementRAII, LeftRight, RWSafeLeftRightWrapper |
| [`c10/util/Load.h`](../../../../OSS/pytorch/c10/util/Load.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Logging.cpp`](../../../../OSS/pytorch/c10/util/Logging.cpp) | C/C++ source/header; notable declarations: PyTorchStyleBacktrace, tm, timespec |
| [`c10/util/Logging.h`](../../../../OSS/pytorch/c10/util/Logging.h) | C/C++ source/header; notable declarations: IValue, C10_API, DDPLoggingData |
| [`c10/util/MakeNested.h`](../../../../OSS/pytorch/c10/util/MakeNested.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/MathConstants.cpp`](../../../../OSS/pytorch/c10/util/MathConstants.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/MathConstants.h`](../../../../OSS/pytorch/c10/util/MathConstants.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/MaybeOwned.h`](../../../../OSS/pytorch/c10/util/MaybeOwned.h) | C/C++ source/header; notable declarations: MaybeOwnedTraitsGenericImpl, MaybeOwnedTraits, MaybeOwned |
| [`c10/util/Metaprogramming.h`](../../../../OSS/pytorch/c10/util/Metaprogramming.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/NetworkFlow.cpp`](../../../../OSS/pytorch/c10/util/NetworkFlow.cpp) | C/C++ source/header; notable declarations: DinicFlowGraph, Edge |
| [`c10/util/NetworkFlow.h`](../../../../OSS/pytorch/c10/util/NetworkFlow.h) | C/C++ source/header; notable declarations: C10_API_ENUM, MinCutResult, C10_API, Edge |
| [`c10/util/Optional.cpp`](../../../../OSS/pytorch/c10/util/Optional.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Optional.h`](../../../../OSS/pytorch/c10/util/Optional.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/OptionalArrayRef.h`](../../../../OSS/pytorch/c10/util/OptionalArrayRef.h) | C/C++ source/header; notable declarations: OptionalArrayRef |
| [`c10/util/ParallelGuard.cpp`](../../../../OSS/pytorch/c10/util/ParallelGuard.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/ParallelGuard.h`](../../../../OSS/pytorch/c10/util/ParallelGuard.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/util/Registry.h`](../../../../OSS/pytorch/c10/util/Registry.h) | C/C++ source/header; notable declarations: RegistryPriority, Registry, Registerer |
| [`c10/util/ScopeExit.h`](../../../../OSS/pytorch/c10/util/ScopeExit.h) | C/C++ source/header; notable declarations: scope_exit |
| [`c10/util/Semaphore.h`](../../../../OSS/pytorch/c10/util/Semaphore.h) | C/C++ source/header; notable declarations: Semaphore |
| [`c10/util/SmallBuffer.h`](../../../../OSS/pytorch/c10/util/SmallBuffer.h) | C/C++ source/header; notable declarations: SmallBuffer |
| [`c10/util/SmallVector.cpp`](../../../../OSS/pytorch/c10/util/SmallVector.cpp) | C/C++ source/header; notable declarations: Struct16B, Struct32B |
| [`c10/util/SmallVector.h`](../../../../OSS/pytorch/c10/util/SmallVector.h) | C/C++ source/header; notable declarations: C10_API, SmallVectorAlignmentAndSize, SmallVectorTemplateCommon, ItTy, SmallVectorTemplateBase, SmallVectorImpl, SmallVectorStorage, alignas |
| [`c10/util/StringUtil.cpp`](../../../../OSS/pytorch/c10/util/StringUtil.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/StringUtil.h`](../../../../OSS/pytorch/c10/util/StringUtil.h) | C/C++ source/header; notable declarations: CompileTimeEmptyString, CanonicalizeStrTypes, Streamable, _str_wrapper, C10_API |
| [`c10/util/Synchronized.h`](../../../../OSS/pytorch/c10/util/Synchronized.h) | C/C++ source/header; notable declarations: Synchronized |
| [`c10/util/ThreadLocal.h`](../../../../OSS/pytorch/c10/util/ThreadLocal.h) | C/C++ source/header; notable declarations: ThreadLocal |
| [`c10/util/ThreadLocalDebugInfo.cpp`](../../../../OSS/pytorch/c10/util/ThreadLocalDebugInfo.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/ThreadLocalDebugInfo.h`](../../../../OSS/pytorch/c10/util/ThreadLocalDebugInfo.h) | C/C++ source/header; notable declarations: DebugInfoKind, C10_API |
| [`c10/util/Type.h`](../../../../OSS/pytorch/c10/util/Type.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/TypeCast.h`](../../../../OSS/pytorch/c10/util/TypeCast.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/TypeIndex.h`](../../../../OSS/pytorch/c10/util/TypeIndex.h) | C/C++ source/header; notable declarations: type_index |
| [`c10/util/TypeList.cpp`](../../../../OSS/pytorch/c10/util/TypeList.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/TypeList.h`](../../../../OSS/pytorch/c10/util/TypeList.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/TypeSafeSignMath.h`](../../../../OSS/pytorch/c10/util/TypeSafeSignMath.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/TypeTraits.cpp`](../../../../OSS/pytorch/c10/util/TypeTraits.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/TypeTraits.h`](../../../../OSS/pytorch/c10/util/TypeTraits.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Type_demangle.cpp`](../../../../OSS/pytorch/c10/util/Type_demangle.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Type_no_demangle.cpp`](../../../../OSS/pytorch/c10/util/Type_no_demangle.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Unicode.cpp`](../../../../OSS/pytorch/c10/util/Unicode.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/Unicode.h`](../../../../OSS/pytorch/c10/util/Unicode.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/UniqueVoidPtr.cpp`](../../../../OSS/pytorch/c10/util/UniqueVoidPtr.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/UniqueVoidPtr.h`](../../../../OSS/pytorch/c10/util/UniqueVoidPtr.h) | C/C++ source/header; notable declarations: UniqueVoidPtr |
| [`c10/util/Unroll.h`](../../../../OSS/pytorch/c10/util/Unroll.h) | C/C++ source/header; notable declarations: ForcedUnroll |
| [`c10/util/WaitCounter.cpp`](../../../../OSS/pytorch/c10/util/WaitCounter.cpp) | C/C++ source/header; notable declarations: DynamicBackendWrapper, WaitCounterImpl |
| [`c10/util/WaitCounter.h`](../../../../OSS/pytorch/c10/util/WaitCounter.h) | C/C++ source/header; notable declarations: WaitCounterImpl, WaitCounterBackendIf, WaitCounterBackendFactoryIf, C10_API, WaitGuard |
| [`c10/util/WaitCounterDynamicBackend.h`](../../../../OSS/pytorch/c10/util/WaitCounterDynamicBackend.h) | C/C++ source/header; notable declarations: WaitCounterDynamicBackend |
| [`c10/util/accumulate.h`](../../../../OSS/pytorch/c10/util/accumulate.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/bit_cast.h`](../../../../OSS/pytorch/c10/util/bit_cast.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/bits.h`](../../../../OSS/pytorch/c10/util/bits.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/build.bzl`](../../../../OSS/pytorch/c10/util/build.bzl) | Build/configuration source; key forms: define_targets |
| [`c10/util/complex.h`](../../../../OSS/pytorch/c10/util/complex.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/copysign.h`](../../../../OSS/pytorch/c10/util/copysign.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/env.cpp`](../../../../OSS/pytorch/c10/util/env.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/env.h`](../../../../OSS/pytorch/c10/util/env.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/error.cpp`](../../../../OSS/pytorch/c10/util/error.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/error.h`](../../../../OSS/pytorch/c10/util/error.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/flags_use_gflags.cpp`](../../../../OSS/pytorch/c10/util/flags_use_gflags.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/flags_use_no_gflags.cpp`](../../../../OSS/pytorch/c10/util/flags_use_no_gflags.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/flat_hash_map.h`](../../../../OSS/pytorch/c10/util/flat_hash_map.h) | C/C++ source/header; notable declarations: prime_number_hash_policy, power_of_two_hash_policy, fibonacci_hash_policy, functor_storage, KeyOrValueHasher, KeyOrValueEquality, sherwood_v3_entry, make_void |
| [`c10/util/floating_point_utils.h`](../../../../OSS/pytorch/c10/util/floating_point_utils.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/generic_math.h`](../../../../OSS/pytorch/c10/util/generic_math.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/hash.h`](../../../../OSS/pytorch/c10/util/hash.h) | C/C++ source/header; notable declarations: sha1, hash, tuple_hash |
| [`c10/util/int128.cpp`](../../../../OSS/pytorch/c10/util/int128.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/int128.h`](../../../../OSS/pytorch/c10/util/int128.h) | C/C++ source/header; notable declarations: uint128_pod, uint128, C10_API |
| [`c10/util/intrusive_ptr.cpp`](../../../../OSS/pytorch/c10/util/intrusive_ptr.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/intrusive_ptr.h`](../../../../OSS/pytorch/c10/util/intrusive_ptr.h) | C/C++ source/header; notable declarations: class_, PyObjectPreservation, intrusive_ptr_target, DontIncreaseRefcount, intrusive_target_default_null_type, TargetTraits, C10_API, weak_intrusive_ptr |
| [`c10/util/irange.h`](../../../../OSS/pytorch/c10/util/irange.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/llvmMathExtras.h`](../../../../OSS/pytorch/c10/util/llvmMathExtras.h) | C/C++ source/header; notable declarations: ZeroBehavior, TrailingZerosCounter, LeadingZerosCounter, PopulationCounter, AlignTo, from_value |
| [`c10/util/logging_common.h`](../../../../OSS/pytorch/c10/util/logging_common.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/util/logging_is_google_glog.h`](../../../../OSS/pytorch/c10/util/logging_is_google_glog.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/logging_is_not_google_glog.h`](../../../../OSS/pytorch/c10/util/logging_is_not_google_glog.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/numa.cpp`](../../../../OSS/pytorch/c10/util/numa.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/numa.h`](../../../../OSS/pytorch/c10/util/numa.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/order_preserving_flat_hash_map.h`](../../../../OSS/pytorch/c10/util/order_preserving_flat_hash_map.h) | C/C++ source/header; notable declarations: prime_number_hash_policy, power_of_two_hash_policy, fibonacci_hash_policy, functor_storage, KeyOrValueHasher, KeyOrValueEquality, sherwood_v3_entry, make_void |
| [`c10/util/overflows.h`](../../../../OSS/pytorch/c10/util/overflows.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/overloaded.h`](../../../../OSS/pytorch/c10/util/overloaded.h) | C/C++ source/header; notable declarations: overloaded_t |
| [`c10/util/python_stub.h`](../../../../OSS/pytorch/c10/util/python_stub.h) | C/C++ source/header; notable declarations: _object |
| [`c10/util/qint32.h`](../../../../OSS/pytorch/c10/util/qint32.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/qint8.h`](../../../../OSS/pytorch/c10/util/qint8.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/quint2x4.h`](../../../../OSS/pytorch/c10/util/quint2x4.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/quint4x2.h`](../../../../OSS/pytorch/c10/util/quint4x2.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/quint8.h`](../../../../OSS/pytorch/c10/util/quint8.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/safe_conv.cpp`](../../../../OSS/pytorch/c10/util/safe_conv.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/safe_conv.h`](../../../../OSS/pytorch/c10/util/safe_conv.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/safe_numerics.h`](../../../../OSS/pytorch/c10/util/safe_numerics.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/signal_handler.cpp`](../../../../OSS/pytorch/c10/util/signal_handler.cpp) | C/C++ source/header; notable declarations: sigaction, dirent |
| [`c10/util/signal_handler.h`](../../../../OSS/pytorch/c10/util/signal_handler.h) | C/C++ source/header; notable declarations: C10_API, Action, sigaction, signal_handler |
| [`c10/util/sparse_bitset.h`](../../../../OSS/pytorch/c10/util/sparse_bitset.h) | C/C++ source/header; notable declarations: SparseBitVectorElement, SparseBitVector, SparseBitVectorIterator |
| [`c10/util/ssize.h`](../../../../OSS/pytorch/c10/util/ssize.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/static_tracepoint.h`](../../../../OSS/pytorch/c10/util/static_tracepoint.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/static_tracepoint_elfx86.h`](../../../../OSS/pytorch/c10/util/static_tracepoint_elfx86.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/strides.h`](../../../../OSS/pytorch/c10/util/strides.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/string_utils.h`](../../../../OSS/pytorch/c10/util/string_utils.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/string_view.h`](../../../../OSS/pytorch/c10/util/string_view.h) | C/C++ source/header; notable declarations: TransparentStringHash |
| [`c10/util/strong_type.h`](../../../../OSS/pytorch/c10/util/strong_type.h) | C/C++ source/header; notable declarations: uninitialized_t, default_constructible, modifier, type, is_strong_type, underlying_type, equality, typed_equality |
| [`c10/util/tempfile.cpp`](../../../../OSS/pytorch/c10/util/tempfile.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/tempfile.h`](../../../../OSS/pytorch/c10/util/tempfile.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/util/thread_name.cpp`](../../../../OSS/pytorch/c10/util/thread_name.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/thread_name.h`](../../../../OSS/pytorch/c10/util/thread_name.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/typeid.cpp`](../../../../OSS/pytorch/c10/util/typeid.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/util/typeid.h`](../../../../OSS/pytorch/c10/util/typeid.h) | C/C++ source/header; notable declarations: is_fundamental, C10_API, TypeMetaData, _Uninitialized, _guard_long_unique_dummy |
| [`c10/util/win32-headers.h`](../../../../OSS/pytorch/c10/util/win32-headers.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/xpu/CMakeLists.txt`](../../../../OSS/pytorch/c10/xpu/CMakeLists.txt) | Documentation: Build file for the C10 XPU.; # C10 XPU is a minimal library, but it does depend on SYCL.; ---[ Configure macro file.; ---[ Installation; opening: include(../../cmake/public/xpu.cmake) |
| [`c10/xpu/PeerToPeerAccess.cpp`](../../../../OSS/pytorch/c10/xpu/PeerToPeerAccess.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/xpu/PeerToPeerAccess.h`](../../../../OSS/pytorch/c10/xpu/PeerToPeerAccess.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/xpu/XPUCachingAllocator.cpp`](../../../../OSS/pytorch/c10/xpu/XPUCachingAllocator.cpp) | C/C++ source/header; notable declarations: Block, BlockComparatorSize, BlockComparatorAddress, PrivatePool, BlockPool, ExpandableSegment, SegmentRange, Handle |
| [`c10/xpu/XPUCachingAllocator.h`](../../../../OSS/pytorch/c10/xpu/XPUCachingAllocator.h) | C/C++ source/header; notable declarations: ShareableHandle, XPUAllocator, AllocatorState, CheckpointDelta, AllocatorConfigInfo, SnapshotInfo |
| [`c10/xpu/XPUDeviceProp.h`](../../../../OSS/pytorch/c10/xpu/XPUDeviceProp.h) | C/C++ source/header; notable declarations: C10_XPU_API |
| [`c10/xpu/XPUEvent.h`](../../../../OSS/pytorch/c10/xpu/XPUEvent.h) | C/C++ source/header; notable declarations: XPUEvent |
| [`c10/xpu/XPUException.h`](../../../../OSS/pytorch/c10/xpu/XPUException.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/xpu/XPUFunctions.cpp`](../../../../OSS/pytorch/c10/xpu/XPUFunctions.cpp) | C/C++ source/header; notable declarations: DevicePool |
| [`c10/xpu/XPUFunctions.h`](../../../../OSS/pytorch/c10/xpu/XPUFunctions.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/xpu/XPUGraphsC10Utils.h`](../../../../OSS/pytorch/c10/xpu/XPUGraphsC10Utils.h) | C/C++ source/header; notable declarations: CaptureStatus |
| [`c10/xpu/XPUMacros.h`](../../../../OSS/pytorch/c10/xpu/XPUMacros.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/xpu/XPUStream.cpp`](../../../../OSS/pytorch/c10/xpu/XPUStream.cpp) | C/C++ source/header; notable declarations: StreamIdType |
| [`c10/xpu/XPUStream.h`](../../../../OSS/pytorch/c10/xpu/XPUStream.h) | C/C++ source/header; notable declarations: C10_XPU_API, Unchecked, c10, hash |
| [`c10/xpu/impl/XPUGuardImpl.cpp`](../../../../OSS/pytorch/c10/xpu/impl/XPUGuardImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/xpu/impl/XPUGuardImpl.h`](../../../../OSS/pytorch/c10/xpu/impl/XPUGuardImpl.h) | C/C++ source/header; notable declarations: XPUGuardImpl |
| [`c10/xpu/impl/xpu_cmake_macros.h.in`](../../../../OSS/pytorch/c10/xpu/impl/xpu_cmake_macros.h.in) | Empty or comment-only .in file; retained for build, tooling, or test structure. |
| [`c10/xpu/test/CMakeLists.txt`](../../../../OSS/pytorch/c10/xpu/test/CMakeLists.txt) | Documentation: ---[ Test binaries.; opening: set(C10_XPU_ALL_TEST_FILES impl/XPUAllocatorIPCTest.cpp impl/XPUAllocatorTraceTrackerTest.cpp impl/XPUCachingAllocatorTe… |
| [`c10/xpu/test/impl/XPUAllocatorIPCTest.cpp`](../../../../OSS/pytorch/c10/xpu/test/impl/XPUAllocatorIPCTest.cpp) | C/C++ source/header; notable declarations: XPUAllocatorIPCTest |
| [`c10/xpu/test/impl/XPUAllocatorTraceTrackerTest.cpp`](../../../../OSS/pytorch/c10/xpu/test/impl/XPUAllocatorTraceTrackerTest.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/xpu/test/impl/XPUCachingAllocatorTest.cpp`](../../../../OSS/pytorch/c10/xpu/test/impl/XPUCachingAllocatorTest.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/xpu/test/impl/XPUDeviceTest.cpp`](../../../../OSS/pytorch/c10/xpu/test/impl/XPUDeviceTest.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/xpu/test/impl/XPUEventTest.cpp`](../../../../OSS/pytorch/c10/xpu/test/impl/XPUEventTest.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/xpu/test/impl/XPUGuardTest.cpp`](../../../../OSS/pytorch/c10/xpu/test/impl/XPUGuardTest.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/xpu/test/impl/XPUStreamTest.cpp`](../../../../OSS/pytorch/c10/xpu/test/impl/XPUStreamTest.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/xpu/test/impl/XPUTest.h`](../../../../OSS/pytorch/c10/xpu/test/impl/XPUTest.h) | C/C++ source/header; follow included declarations and callers |

</details>
