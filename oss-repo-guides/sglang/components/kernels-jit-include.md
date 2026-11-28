# JIT kernels: include

**Scope:** python/sglang/kernels/jit/include · **Tracked files:** 46 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 46 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/include/sgl_kernel/activation.cuh :L39-L63](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/activation.cuh#L39-L63) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/include/sgl_kernel/algorithm.cuh :L20-L44](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/algorithm.cuh#L20-L44) | .cuh | Native symbols: MergeSortNetwork |
| [python/sglang/kernels/jit/include/sgl_kernel/atomic.cuh :L22-L46](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/atomic.cuh#L22-L46) | .cuh | Native symbols: Event |
| [python/sglang/kernels/jit/include/sgl_kernel/bits.h :L1-L25](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/bits.h#L1-L25) | .h | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/include/sgl_kernel/cta.cuh :L1-L25](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/cta.cuh#L1-L25) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/include/sgl_kernel/debug/trace.cuh :L70-L94](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/debug/trace.cuh#L70-L94) | .cuh | Native symbols: EventDecl, alignas, ScopeGuard, Kind, Config, SlotHeader, KernelGuard, emit |
| [python/sglang/kernels/jit/include/sgl_kernel/deepseek_v4/compress.cuh :L15-L39](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/deepseek_v4/compress.cuh#L15-L39) | .cuh | Native symbols: alignas, is_valid |
| [python/sglang/kernels/jit/include/sgl_kernel/deepseek_v4/compress_v2.cuh :L18-L42](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/deepseek_v4/compress_v2.cuh#L18-L42) | .cuh | Native symbols: alignas |
| [python/sglang/kernels/jit/include/sgl_kernel/deepseek_v4/fp4_utils.cuh :L1-L25](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/deepseek_v4/fp4_utils.cuh#L1-L25) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/include/sgl_kernel/deepseek_v4/fp8_utils.cuh :L1-L25](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/deepseek_v4/fp8_utils.cuh#L1-L25) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/include/sgl_kernel/deepseek_v4/kv_layout.cuh :L41-L65](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/deepseek_v4/kv_layout.cuh#L41-L65) | .cuh | Native symbols: class, KVLayoutTraits, InterleavedKVLayoutTraits, PagedKV, Row |
| [python/sglang/kernels/jit/include/sgl_kernel/deepseek_v4/kvcacheio.cuh :L25-L49](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/deepseek_v4/kvcacheio.cuh#L25-L49) | .cuh | Native symbols: PointerInfo |
| [python/sglang/kernels/jit/include/sgl_kernel/deepseek_v4/topk_impl.cuh :L78-L102](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/deepseek_v4/topk_impl.cuh#L78-L102) | .cuh | Native symbols: class, MaxSmem, alignas, TopKProblem, TopKConfig, TieHandleSmem, MatchBin, TopKRadixBase |
| [python/sglang/kernels/jit/include/sgl_kernel/distributed/communicator.cuh :L50-L74](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/distributed/communicator.cuh#L50-L74) | .cuh | Native symbols: EpochCounter, alignas, PushWorkSpace, PullWorkSpace, FloatTrait, LamportTrait, Barrier, PushEpoch |
| [python/sglang/kernels/jit/include/sgl_kernel/distributed/ptx.cuh :L1-L25](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/distributed/ptx.cuh#L1-L25) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/include/sgl_kernel/dsa/indexer_rope.cuh :L34-L58](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/dsa/indexer_rope.cuh#L34-L58) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/include/sgl_kernel/dsa/legacy_radix_topk.cuh :L39-L63](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/dsa/legacy_radix_topk.cuh#L39-L63) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/include/sgl_kernel/ffi.h :L28-L52](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/ffi.h#L28-L52) | .h | Native symbols: _dummy_deleter, FromBlobContext, REF, operator |
| [python/sglang/kernels/jit/include/sgl_kernel/gemm/dot_product.cuh :L1-L25](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/gemm/dot_product.cuh#L1-L25) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/include/sgl_kernel/impl/norm.cuh :L69-L93](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/impl/norm.cuh#L69-L93) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/include/sgl_kernel/logging.h :L12-L36](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/logging.h#L12-L36) | .h | Native symbols: class, Logger |
| [python/sglang/kernels/jit/include/sgl_kernel/math.cuh :L85-L109](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/math.cuh#L85-L109) | .cuh | Native symbols: fast_mod_div_u32_t |
| [python/sglang/kernels/jit/include/sgl_kernel/once.h :L34-L58](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/once.h#L34-L58) | .h | Native symbols: GenericHash, DummyMutex, CacheMap, lock, unlock, get_cached |
| [python/sglang/kernels/jit/include/sgl_kernel/ptx/async.cuh :L114-L138](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/ptx/async.cuh#L114-L138) | .cuh | Native symbols: TensorMapParams |
| [python/sglang/kernels/jit/include/sgl_kernel/ptx/barrier.cuh :L1-L25](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/ptx/barrier.cuh#L1-L25) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/include/sgl_kernel/ptx/tcgen05.cuh :L58-L82](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/ptx/tcgen05.cuh#L58-L82) | .cuh | Native symbols: TCGen05Common, TCGen05 |
| [python/sglang/kernels/jit/include/sgl_kernel/ptx/utils.cuh :L1-L20](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/ptx/utils.cuh#L1-L20) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/include/sgl_kernel/quantization/gguf/device_compat.cuh :L1-L17](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/quantization/gguf/device_compat.cuh#L1-L17) | .cuh | Tracked symlink to ../../../../../aot/include/sgl_kernel/quantization/gguf/device_compat.cuh; follows the shared repository instruction directory. |
| [python/sglang/kernels/jit/include/sgl_kernel/quantization/gguf/ggml-common.h :L943-L967](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/quantization/gguf/ggml-common.h#L943-L967) | .h | Tracked symlink to ../../../../../aot/include/sgl_kernel/quantization/gguf/ggml-common.h; follows the shared repository instruction directory. |
| [python/sglang/kernels/jit/include/sgl_kernel/quantization/gguf/moe_vec.cuh :L38-L62](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/quantization/gguf/moe_vec.cuh#L38-L62) | .cuh | Tracked symlink to ../../../../../aot/include/sgl_kernel/quantization/gguf/moe_vec.cuh; follows the shared repository instruction directory. |
| [python/sglang/kernels/jit/include/sgl_kernel/quantization/gguf/quantize_q8_1.cuh :L22-L46](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/quantization/gguf/quantize_q8_1.cuh#L22-L46) | .cuh | Tracked symlink to ../../../../../aot/include/sgl_kernel/quantization/gguf/quantize_q8_1.cuh; follows the shared repository instruction directory. |
| [python/sglang/kernels/jit/include/sgl_kernel/quantization/gguf/vecdotq.cuh :L11-L35](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/quantization/gguf/vecdotq.cuh#L11-L35) | .cuh | Tracked symlink to ../../../../../aot/include/sgl_kernel/quantization/gguf/vecdotq.cuh; follows the shared repository instruction directory. |
| [python/sglang/kernels/jit/include/sgl_kernel/runtime.cuh :L55-L79](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/runtime.cuh#L55-L79) | .cuh | Native symbols: Tag, MaybeDevice, DeviceCacheMap, L1Carveout |
| [python/sglang/kernels/jit/include/sgl_kernel/sampling.cuh :L19-L43](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/sampling.cuh#L19-L43) | .cuh | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/include/sgl_kernel/scalar_type.hpp :L22-L46](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/scalar_type.hpp#L22-L46) | .hpp | Native symbols: ScalarType, NanRepr, _floating_point_max |
| [python/sglang/kernels/jit/include/sgl_kernel/source_location.h :L22-L46](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/source_location.h#L22-L46) | .h | Native symbols: source_location_fallback |
| [python/sglang/kernels/jit/include/sgl_kernel/speculative/eagle.cuh :L35-L59](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/speculative/eagle.cuh#L35-L59) | .cuh | Native symbols: build_tree_efficient, build_tree_efficient_partial_packed, VerifyTreeGreedy |
| [python/sglang/kernels/jit/include/sgl_kernel/speculative/ngram.cuh :L25-L49](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/speculative/ngram.cuh#L25-L49) | .cuh | Native symbols: reconstructIndicesFromTreeMask |
| [python/sglang/kernels/jit/include/sgl_kernel/speculative/sampling.cuh :L35-L59](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/speculative/sampling.cuh#L35-L59) | .cuh | Native symbols: TreeSpeculativeSamplingTargetOnly |
| [python/sglang/kernels/jit/include/sgl_kernel/tensor.h :L53-L77](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/tensor.h#L53-L77) | .h | Native symbols: SizeRef, DTypeRef, DeviceRef, DLDataTypeTrait, DLDeviceTrait, PrintAbleSpan, PrintableDevice, SymbolicSize |
| [python/sglang/kernels/jit/include/sgl_kernel/tile.cuh :L29-L53](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/tile.cuh#L29-L53) | .cuh | Native symbols: Memory |
| [python/sglang/kernels/jit/include/sgl_kernel/type.cuh :L19-L43](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/type.cuh#L19-L43) | .cuh | Native symbols: DTypeTrait, class, ReductionTrait, HasAdd, HasMax, HasMin |
| [python/sglang/kernels/jit/include/sgl_kernel/utils.cuh :L322-L346](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/utils.cuh#L322-L346) | .cuh | Native symbols: DeviceArray, LaunchKernel, KernelConfig, enable_pdl, enable_cluster, enable_cooperative, config, operator |
| [python/sglang/kernels/jit/include/sgl_kernel/utils.h :L56-L80](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/utils.h#L56-L80) | .h | Native symbols: DebugInfo, PanicError, RuntimeCheck, Panic, Error, root_cause |
| [python/sglang/kernels/jit/include/sgl_kernel/vec.cuh :L24-L48](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/vec.cuh#L24-L48) | .cuh | Native symbols: uint_trait, alignas, AlignedVector, LoadStoreBytes, type |
| [python/sglang/kernels/jit/include/sgl_kernel/warp.cuh :L99-L123](../../../../OSS/sglang/python/sglang/kernels/jit/include/sgl_kernel/warp.cuh#L99-L123) | .cuh | Native symbols: Array, CopyTrait, LoadStorePattern, type |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
