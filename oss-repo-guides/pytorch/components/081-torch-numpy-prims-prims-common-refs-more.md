# Component 081: torch / _numpy, _prims, _prims_common, _refs, more

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 148 · **Common types:** `.py` 142, `.md` 2, `[no extension]` 2, `.apache` 1, `.bsd` 1

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `torch/_numpy`, `torch/_numpy/testing`, `torch/_prims`, `torch/_prims_common`, `torch/_refs`, `torch/_refs/linalg`, `torch/_refs/nn`, `torch/_refs/nn/functional`, `torch/_refs/special`, `torch/_strobelight`, `torch/_subclasses`, `torch/_subclasses/complex_tensor`, `torch/_subclasses/complex_tensor/_ops`, `torch/_vendor`, `torch/_vendor/packaging`, `torch/_vendor/quack`; further path groups are listed below. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Python frontend and subsystem flow:** Begin with the exported Python API or package initializer, then follow imports into the subsystem implementation and down to ATen/c10 or `torch._C` only where the behavior crosses native boundaries. Track state ownership, validation/errors, serialization and compatibility separately from compute. Read subsystem tests and public docs alongside implementation; module-local helpers are not automatically public API.

**Scope-specific walk:** `_numpy`, primitives and reference implementations provide compatibility and decomposed operator semantics. Trace public reference call → primitive composition → ATen fallback/backend and compare dtype/promotion/broadcasting/error behavior; these implementations are especially useful as readable semantic oracles for native kernels.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [080](../components/080-torch-export-functorch-higher-order-ops-lazy-more.md), [082](../components/082-torch-ao-autograd-backends-compiler-more.md), [083](../components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md), [084](../components/084-torch-distributions-export-fft-foreach-more.md), [085](../components/085-torch-masked-monitor-mps-mtia-more.md), [086](../components/086-torch-onnx-optim-package-profiler-more.md), [087](../components/087-torch-testing-utils.md), [088](../components/088-torch-xpu.md), [091](../components/091-torch-csrc-autograd-cpu-cuda-dynamo-more.md), [092](../components/092-torch-csrc-direct-files-acc-api.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 6](../README.md#phase-6). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`torch/_refs/fft.py` — _apply_norm](<../../../../OSS/pytorch/torch/_refs/fft.py#L43>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/_refs/fft.py#L43)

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
| [`torch/_numpy/README.md`](../../../../OSS/pytorch/torch/_numpy/README.md) | Documentation: NumPy &lt;&gt; PyTorch Compat Layer; Structure of the code; Adding a new function; Debugging; opening: This folder contains an implementation of (most of) the NumPy public API using PyTorch tenso… |
| [`torch/_numpy/__init__.py`](../../../../OSS/pytorch/torch/_numpy/__init__.py) | Python module; top-level: all, alltrue, any, sometrue, inf, nan, False_ |
| [`torch/_numpy/_binary_ufuncs_impl.py`](../../../../OSS/pytorch/torch/_numpy/_binary_ufuncs_impl.py) | Python module; top-level: matmul, divmod; Export torch work functions for binary ufuncs, rename/tweak to match numpy. |
| [`torch/_numpy/_casting_dicts.py`](../../../../OSS/pytorch/torch/_numpy/_casting_dicts.py) | Python module; top-level: _can_cast_dict, _result_type_dict |
| [`torch/_numpy/_dtypes.py`](../../../../OSS/pytorch/torch/_numpy/_dtypes.py) | Python module; top-level: _T, generic, number, integer, inexact, signedinteger, unsignedinteger; Define analogs of numpy dtypes supported by pytorch. |
| [`torch/_numpy/_dtypes_impl.py`](../../../../OSS/pytorch/torch/_numpy/_dtypes_impl.py) | Python module; top-level: DefaultDTypes, _default_dtypes, default_dtypes, get_default_dtype_for, can_cast_impl, result_type_impl, python_type_for_torch; Dtypes/scalar type implementations with torch dtypes. |
| [`torch/_numpy/_funcs.py`](../../../../OSS/pytorch/torch/_numpy/_funcs.py) | Python module; top-level: _public_functions, __all__, IndexExpression, index_exp, s_ |
| [`torch/_numpy/_funcs_impl.py`](../../../../OSS/pytorch/torch/_numpy/_funcs_impl.py) | Python module; top-level: copy, copyto, atleast_1d, atleast_2d, atleast_3d, _concat_check, _concat_cast_helper; A thin pytorch / numpy compat layer. |
| [`torch/_numpy/_getlimits.py`](../../../../OSS/pytorch/torch/_numpy/_getlimits.py) | Python module; top-level: finfo, iinfo |
| [`torch/_numpy/_ndarray.py`](../../../../OSS/pytorch/torch/_numpy/_ndarray.py) | Python module; top-level: _P, _R, newaxis, FLAGS, SHORTHAND_TO_FLAGS, Flags, create_method |
| [`torch/_numpy/_normalizations.py`](../../../../OSS/pytorch/torch/_numpy/_normalizations.py) | Python module; top-level: ArrayLike, Scalar, ArrayLikeOrScalar, DTypeLike, AxisLike, NDArray, CastingModes; "Normalize" arguments: convert array_likes to tensors, dtypes to torch dtypes and so on. |
| [`torch/_numpy/_reductions_impl.py`](../../../../OSS/pytorch/torch/_numpy/_reductions_impl.py) | Python module; top-level: _P, _R, _deco_axis_expand, _atleast_float, count_nonzero, argmax, argmin; Implementation of reduction operations, to be wrapped into arrays, dtypes etc in the 'public' layer. |
| [`torch/_numpy/_ufuncs.py`](../../../../OSS/pytorch/torch/_numpy/_ufuncs.py) | Python module; top-level: _ufunc_postprocess, _binary, NEP50_FUNCS, deco_binary_ufunc, matmul, ldexp, divmod |
| [`torch/_numpy/_unary_ufuncs_impl.py`](../../../../OSS/pytorch/torch/_numpy/_unary_ufuncs_impl.py) | Python module; top-level: cbrt, positive, absolute, abs, conj; Export torch work functions for unary ufuncs, rename/tweak to match numpy. |
| [`torch/_numpy/_util.py`](../../../../OSS/pytorch/torch/_numpy/_util.py) | Python module; top-level: is_sequence, AxisError, UFuncTypeError, cast_if_needed, cast_int_to_float, normalize_axis_index, normalize_axis_tuple; Assorted utilities, which do not need anything other than torch a… |
| [`torch/_numpy/fft.py`](../../../../OSS/pytorch/torch/_numpy/fft.py) | Python module; top-level: _P, _R, upcast, fft, ifft, rfft, irfft |
| [`torch/_numpy/linalg.py`](../../../../OSS/pytorch/torch/_numpy/linalg.py) | Python module; top-level: _P, _R, LinAlgError, _atleast_float_1, _atleast_float_2, linalg_errors, matrix_power |
| [`torch/_numpy/random.py`](../../../../OSS/pytorch/torch/_numpy/random.py) | Python module; top-level: _P, _R, __all__, use_numpy_random, deco_stream, seed, random_sample; Wrapper to mimic (parts of) np.random API surface. |
| [`torch/_numpy/testing/__init__.py`](../../../../OSS/pytorch/torch/_numpy/testing/__init__.py) | Python module |
| [`torch/_numpy/testing/utils.py`](../../../../OSS/pytorch/torch/_numpy/testing/utils.py) | Python module; top-level: _P, _R, __all__, verbose, IS_WASM, IS_PYPY, IS_PYSTON; Utility function to facilitate testing. |
| [`torch/_prims/__init__.py`](../../../../OSS/pytorch/torch/_prims/__init__.py) | Python module; top-level: prim, prim_impl, prim_backend_select_impl, prim_autograd_impl, prim_meta_impl, __all__, TensorMeta |
| [`torch/_prims/context.py`](../../../../OSS/pytorch/torch/_prims/context.py) | Python module; top-level: _P, _R, torch_to_refs_map, all_prims, TorchRefsMode |
| [`torch/_prims/debug_prims.py`](../../../../OSS/pytorch/torch/_prims/debug_prims.py) | Python module; top-level: LOAD_TENSOR_READER, load_tensor_reader, register_debug_prims |
| [`torch/_prims/executor.py`](../../../../OSS/pytorch/torch/_prims/executor.py) | Python source: execute, make_traced, foo, _traced |
| [`torch/_prims/rng_prims.py`](../../../../OSS/pytorch/torch/_prims/rng_prims.py) | Python module; top-level: throw_on_non_cuda, register_rng_prim, philox_rand_offset_meta, philox_rand_offset, register_philox_rand, get_device, register_run_and_save_rng_state_op |
| [`torch/_prims_common/__init__.py`](../../../../OSS/pytorch/torch/_prims_common/__init__.py) | Python module; top-level: ShapeType, StrideType, DimsType, DimsSequenceType, NumberTypeType, NumberType, RealNumberType |
| [`torch/_prims_common/wrappers.py`](../../../../OSS/pytorch/torch/_prims_common/wrappers.py) | Python module; top-level: _T, _P, _maybe_convert_to_dtype, _maybe_convert_to_dtype, _maybe_convert_to_dtype, _maybe_convert_to_dtype, _maybe_convert_to_dtype |
| [`torch/_refs/__init__.py`](../../../../OSS/pytorch/torch/_refs/__init__.py) | Python module; top-level: __all__, Tensor, DispatchKey, aten, is_noncontiguous_supported, handle_noncontiguous_outputs, _broadcast_shapes |
| [`torch/_refs/_conversions.py`](../../../../OSS/pytorch/torch/_refs/_conversions.py) | Python module; top-level: __all__, _make_conversion_method, bfloat16, bool, byte, cdouble, cfloat |
| [`torch/_refs/fft.py`](../../../../OSS/pytorch/torch/_refs/fft.py) | Python module; top-level: __all__, NormType, _NORM_VALUES, aten, _apply_norm, _promote_type_fft, _maybe_promote_tensor_fft |
| [`torch/_refs/linalg/__init__.py`](../../../../OSS/pytorch/torch/_refs/linalg/__init__.py) | Python module; top-level: __all__, _check_norm_dtype, cross, diagonal, _check_vector_norm_args, vector_norm, _backshift_permutation |
| [`torch/_refs/nn/__init__.py`](../../../../OSS/pytorch/torch/_refs/nn/__init__.py) | Python module; top-level: __all__ |
| [`torch/_refs/nn/functional/__init__.py`](../../../../OSS/pytorch/torch/_refs/nn/functional/__init__.py) | Python module; top-level: __all__, _T, _P, Tensor, aten, DispatchKey, _dropout_helper |
| [`torch/_refs/special/__init__.py`](../../../../OSS/pytorch/torch/_refs/special/__init__.py) | Python module; top-level: __all__, aten, bessel_j0, bessel_j1, entr, erfcx, expit |
| [`torch/_strobelight/__init__.py`](../../../../OSS/pytorch/torch/_strobelight/__init__.py) | Python module |
| [`torch/_strobelight/cli_function_profiler.py`](../../../../OSS/pytorch/torch/_strobelight/cli_function_profiler.py) | Python module; top-level: logger, console_handler, formatter, _P, _R, StrobelightCLIProfilerError, _pid_namespace_link |
| [`torch/_strobelight/compile_time_profiler.py`](../../../../OSS/pytorch/torch/_strobelight/compile_time_profiler.py) | Python module; top-level: logger, console_handler, formatter, get_fburl, get_strobelight_url, StrobelightCompileTimeProfiler |
| [`torch/_subclasses/__init__.py`](../../../../OSS/pytorch/torch/_subclasses/__init__.py) | Python module; top-level: __all__ |
| [`torch/_subclasses/_fake_tensor_utils.py`](../../../../OSS/pytorch/torch/_subclasses/_fake_tensor_utils.py) | Python module; top-level: _DeconstructedSymNode, _DeconstructedSymType, _InputBackref, _PySymInputStub, _SymIntOutputStub, _CacheKeyState |
| [`torch/_subclasses/complex_tensor/__init__.py`](../../../../OSS/pytorch/torch/_subclasses/complex_tensor/__init__.py) | Python module; top-level: __all__ |
| [`torch/_subclasses/complex_tensor/_core.py`](../../../../OSS/pytorch/torch/_subclasses/complex_tensor/_core.py) | Python module; top-level: ComplexTensor, Complex |
| [`torch/_subclasses/complex_tensor/_ops/__init__.py`](../../../../OSS/pytorch/torch/_subclasses/complex_tensor/_ops/__init__.py) | Python module; top-level: __all__ |
| [`torch/_subclasses/complex_tensor/_ops/aten.py`](../../../../OSS/pytorch/torch/_subclasses/complex_tensor/_ops/aten.py) | Python module; top-level: aten, register_binary_linear, register_binary_linear_inplace, real_impl, imag_impl, is_pinned_impl, SIMPLE_OPS_LIST |
| [`torch/_subclasses/complex_tensor/_ops/common.py`](../../../../OSS/pytorch/torch/_subclasses/complex_tensor/_ops/common.py) | Python module; top-level: aten, _P, _R, OpType, TableType, COMPLEX_OPS_TABLE, BINARY_NONLINEAR_OPS |
| [`torch/_subclasses/complex_tensor/_ops/prims.py`](../../../../OSS/pytorch/torch/_subclasses/complex_tensor/_ops/prims.py) | Python module; top-level: prims, aten, convert_element_type_impl, conj_physical_impl, conj_impl, item_impl, rev_impl |
| [`torch/_subclasses/fake_impls.py`](../../../../OSS/pytorch/torch/_subclasses/fake_impls.py) | Python module; top-level: FakeTensorLike, _P, _R, _T, pytree, __all__, op_implementations_dict |
| [`torch/_subclasses/fake_tensor.py`](../../../../OSS/pytorch/torch/_subclasses/fake_tensor.py) | Python module; top-level: log, hc_log, DimList, pytree, T, _ItemMemo, aten |
| [`torch/_subclasses/fake_utils.py`](../../../../OSS/pytorch/torch/_subclasses/fake_utils.py) | Python module; top-level: aten, outputs_alias_inputs, outputs_are_inputs, output_alias_each_other, _check_alias_info, is_sdpa_error, try_convert_fake_to_real |
| [`torch/_subclasses/functional_tensor.py`](../../../../OSS/pytorch/torch/_subclasses/functional_tensor.py) | Python module; top-level: not_implemented_log, _has_unrecognized_tensor_types, _can_decompose_fast, _assert_functionalize_not_active, _conversion_method_template, FunctionalTensor, FunctionalTensorMode |
| [`torch/_subclasses/meta_utils.py`](../../../../OSS/pytorch/torch/_subclasses/meta_utils.py) | Python module; top-level: _unwrap_python_functional_tensor, _clone_real_storage_from_tensor, DimList, _TensorLikeT, _T, _TensorT, _TensorT_cov |
| [`torch/_subclasses/schema_check_mode.py`](../../../../OSS/pytorch/torch/_subclasses/schema_check_mode.py) | Python module; top-level: Mutation, Aliasing, SchemaArgument, SchemaArgType, SchemaInfo, is_iterable_of_tensors, clone_inputs |
| [`torch/_vendor/README.md`](../../../../OSS/pytorch/torch/_vendor/README.md) | Documentation: Vendored libraries; `packaging`; `quack`; Or, to reuse an existing local clone instead of fetching:; opening: Source: https://github.com/pypa/packaging/ |
| [`torch/_vendor/__init__.py`](../../../../OSS/pytorch/torch/_vendor/__init__.py) | Python module |
| [`torch/_vendor/packaging/LICENSE`](../../../../OSS/pytorch/torch/_vendor/packaging/LICENSE) | extensionless text/data; first record: This software is made available under the terms of *either* of the licenses |
| [`torch/_vendor/packaging/LICENSE.APACHE`](../../../../OSS/pytorch/torch/_vendor/packaging/LICENSE.APACHE) | .apache text/data; first record: Apache License |
| [`torch/_vendor/packaging/LICENSE.BSD`](../../../../OSS/pytorch/torch/_vendor/packaging/LICENSE.BSD) | .bsd text/data; first record: Copyright (c) Donald Stufft and individual contributors. |
| [`torch/_vendor/packaging/__init__.py`](../../../../OSS/pytorch/torch/_vendor/packaging/__init__.py) | Python module; top-level: __title__, __summary__, __uri__, __version__, __author__, __email__, __license__ |
| [`torch/_vendor/packaging/_structures.py`](../../../../OSS/pytorch/torch/_vendor/packaging/_structures.py) | Python module; top-level: InfinityType, Infinity, NegativeInfinityType, NegativeInfinity |
| [`torch/_vendor/packaging/version.py`](../../../../OSS/pytorch/torch/_vendor/packaging/version.py) | Python module; top-level: __all__, LocalType, CmpPrePostDevType, CmpLocalType, CmpKey, VersionComparisonMethod, _Version; .. |
| [`torch/_vendor/quack/LICENSE`](../../../../OSS/pytorch/torch/_vendor/quack/LICENSE) | extensionless text/data; first record: Apache License |
| [`torch/_vendor/quack/__init__.py`](../../../../OSS/pytorch/torch/_vendor/quack/__init__.py) | Python module; top-level: __version__, __upstream_sha__, __getattr__, __all__; Vendored subset of the quack library (https://github.com/Dao-AILab/quack). |
| [`torch/_vendor/quack/activation.py`](../../../../OSS/pytorch/torch/_vendor/quack/activation.py) | Python module; top-level: F32_or_F32x2, sub_packed_f32x2, tanh, dtanh, sigmoid_tanh, sigmoid, dsigmoid_from_output |
| [`torch/_vendor/quack/autotuner.py`](../../../../OSS/pytorch/torch/_vendor/quack/autotuner.py) | Python module; top-level: PACKAGE_NAME, VERSION, get_home_dir, default_cache_dir, FileCacheManager, _base32, _POOL_WEDGE_TIMEOUT_S |
| [`torch/_vendor/quack/bench/__init__.py`](../../../../OSS/pytorch/torch/_vendor/quack/bench/__init__.py) | Python module |
| [`torch/_vendor/quack/bench/bench_utils.py`](../../../../OSS/pytorch/torch/_vendor/quack/bench/bench_utils.py) | Python module; top-level: run_and_print, _run_one, _bench_cuda_graph_l2_rotate, _clone_l2_rotate_inputs, _pick_l2_rotate_count; Shared helpers for triton perf_report-based benchmarks. |
| [`torch/_vendor/quack/blockscaled/__init__.py`](../../../../OSS/pytorch/torch/_vendor/quack/blockscaled/__init__.py) | Python module; Blockscaled (MXFP8 / MXFP4 / MXFP6 / NVFP4) GEMM support. |
| [`torch/_vendor/quack/blockscaled/nvfp4_utils.py`](../../../../OSS/pytorch/torch/_vendor/quack/blockscaled/nvfp4_utils.py) | Python module; top-level: __all__, FP4_VALUES, _BF16_MAG_LO, _BF16_MAG_HI, _s32, _pack_table, _SIGN_MASK; NVFP4 (e2m1 + e4m3 block scales) weight-GEMM utilities for SM90. |
| [`torch/_vendor/quack/blockscaled/operand.py`](../../../../OSS/pytorch/torch/_vendor/quack/blockscaled/operand.py) | Python module; top-level: __all__, BlockScaledFormat, MXFP8_E4M3, MXFP8_E5M2, MXFP4, NVFP4, MXFP6_E2M3; Block-scaled operand container and format descriptors. |
| [`torch/_vendor/quack/blockscaled/quantize.py`](../../../../OSS/pytorch/torch/_vendor/quack/blockscaled/quantize.py) | Python module; top-level: F8E4M3_MAX, F8E4M3_MAX_POW2, F8E5M2_MAX, F8E5M2_MAX_POW2, E8M0_EXPONENT_BIAS, E8M0_EXPONENT_NAN_VAL, F32_EXP_BIAS; Minimal MX / NVFP4 quantization + scale swizzling utilities. |
| [`torch/_vendor/quack/blockscaled/quantize_utils.py`](../../../../OSS/pytorch/torch/_vendor/quack/blockscaled/quantize_utils.py) | Python module; top-level: QUANT_DTYPE_MAX, FLT_MAX, sf_vec_size_for, quantize_sf_slots, quantize_chunk_rowwise, quantize_output_rowwise, quantize_output_colwise; Device-side core for block-scaled output quantiz… |
| [`torch/_vendor/quack/blockscaled/utils.py`](../../../../OSS/pytorch/torch/_vendor/quack/blockscaled/utils.py) | Python module; top-level: TORCH_DTYPE_MAP, FLOAT8_DTYPES, ceil_div, torch_dtype_for_cutlass, _make_fake_tensor_like, _batch_first, _leading_dim_from_stride |
| [`torch/_vendor/quack/cache/__init__.py`](../../../../OSS/pytorch/torch/_vendor/quack/cache/__init__.py) | Python module; top-level: CACHE_ENABLED, CACHE_DIR, _CACHE_DIR_OVERRIDE, cache_dir_override, get_cache_dir, EXTRA_SOURCE_DIRS, __all__; Persistent kernel-cache utilities for QuACK. |
| [`torch/_vendor/quack/cache/_pool_preload.py`](../../../../OSS/pytorch/torch/_vendor/quack/cache/_pool_preload.py) | Python module; Forkserver preload module for the async compile pool. |
| [`torch/_vendor/quack/cache/async_compile.py`](../../../../OSS/pytorch/torch/_vendor/quack/cache/async_compile.py) | Python module; top-level: PoolPayload, _collect_pool_payloads, _flock_held_exclusively, CompilePending, _detect_arch_env, _install_gpu_blind_device_attrs, _pin_dsl_arch; Async kernel compilation: defer-and-retr… |
| [`torch/_vendor/quack/cache/jit.py`](../../../../OSS/pytorch/torch/_vendor/quack/cache/jit.py) | Python module; top-level: EXPORT_FUNC_NAME, LOCK_TIMEOUT, CacheInfo, get_cache_path, _hash_source_dir, _compute_source_fingerprint, _key_to_hash; Persistent ``.o`` cache for CuTe DSL compiled kernels. |
| [`torch/_vendor/quack/compile_utils.py`](../../../../OSS/pytorch/torch/_vendor/quack/compile_utils.py) | Python module; top-level: make_fake_tensor, div_for_dtype, fake_batched, make_fake_stream |
| [`torch/_vendor/quack/copy_utils.py`](../../../../OSS/pytorch/torch/_vendor/quack/copy_utils.py) | Python module; top-level: Sm100MmaPeerBitMask, _TCGEN05_TMEM_OPS, _TCGEN05_TMEM_STORE_OPS, tmem_store_atom_from_load_atom, _tmem_copy_reg_tv_layout, cvt_copy, _pair_leaf_slices |
| [`torch/_vendor/quack/cute_dsl_elf_fix.py`](../../../../OSS/pytorch/torch/_vendor/quack/cute_dsl_elf_fix.py) | Python module; top-level: _PATCHED, _fix_elf_dup_text_flags, patch |
| [`torch/_vendor/quack/cute_dsl_mlir_threading.py`](../../../../OSS/pytorch/torch/_vendor/quack/cute_dsl_mlir_threading.py) | Python module; top-level: _PATCHED, patch; Work around CuTeDSL MLIR context thread-pool leaks. |
| [`torch/_vendor/quack/cute_dsl_utils.py`](../../../../OSS/pytorch/torch/_vendor/quack/cute_dsl_utils.py) | Python module; top-level: StaticTypes, load_cubin_module_data_og, cute_compile_og, _original_convert_single_arg, _patched_convert_single_arg, torch2cute_dtype_map, get_device_multiprocessor_count |
| [`torch/_vendor/quack/dsl/__init__.py`](../../../../OSS/pytorch/torch/_vendor/quack/dsl/__init__.py) | Python module; top-level: __all__, __getattr__; CuTe DSL helpers and integration hooks. |
| [`torch/_vendor/quack/dsl/cute_tensor.py`](../../../../OSS/pytorch/torch/_vendor/quack/dsl/cute_tensor.py) | Python module; top-level: _ORIGINAL_TO_ATTR, _PATCHED_TO_ATTR, _ORIGINAL_CLONE_ATTR, _PATCHED_CLONE_ATTR, _ORIGINAL_CONTIGUOUS_ATTR, _PATCHED_CONTIGUOUS_ATTR, _black_box_b32; Small CuTe tensor convenience helpe… |
| [`torch/_vendor/quack/dsl/cute_tensor_indexing.py`](../../../../OSS/pytorch/torch/_vendor/quack/dsl/cute_tensor_indexing.py) | Python module; top-level: _ORIGINAL_GETITEM_ATTR, _ORIGINAL_SETITEM_ATTR, _PATCHED_ATTR, _PATCHED_SETITEM_ATTR, _is_full_slice, _index_uses_ellipsis, _shape_rank; Small compatibility layer for more Pythonic CuT… |
| [`torch/_vendor/quack/dsl/smem_struct.py`](../../../../OSS/pytorch/torch/_vendor/quack/dsl/smem_struct.py) | Python module; top-level: Reserved, PartitionedStruct, partitioned_struct; Per-field smem-partition annotations for SharedStorage declarations. |
| [`torch/_vendor/quack/dsl/torch_library_op.py`](../../../../OSS/pytorch/torch/_vendor/quack/dsl/torch_library_op.py) | Python module; top-level: __all__, cute_op, _EagerBypassOp; ``cute_op``: ``torch.library.custom_op`` for CuTe DSL kernels. |
| [`torch/_vendor/quack/epilogue/__init__.py`](../../../../OSS/pytorch/torch/_vendor/quack/epilogue/__init__.py) | Python module; top-level: _FRONTEND, __all__, __getattr__; Fused GEMM epilogues. |
| [`torch/_vendor/quack/epilogue/frontend.py`](../../../../OSS/pytorch/torch/_vendor/quack/epilogue/frontend.py) | Python module; top-level: _SM_BASE, _EPI_MODES, _KIND_TO_OP, _infer_kind, _require_shape, _tile_shape, _validate_packed_tensor; FlexAttention-style epilogue authoring: a plain Python function over the accumulat… |
| [`torch/_vendor/quack/epilogue/head_rmsnorm.py`](../../../../OSS/pytorch/torch/_vendor/quack/epilogue/head_rmsnorm.py) | Python module; top-level: HeadRstd; Per-head rstd statistics for composed GEMM epilogues. |
| [`torch/_vendor/quack/epilogue/library.py`](../../../../OSS/pytorch/torch/_vendor/quack/epilogue/library.py) | Python module; top-level: norm_gelu, scaled_residual, linear_epi, make_act_mod, relu_mod, relu_sq_mod, dgelu_mod; Ready-to-use fused-GEMM epilogues, written with the @gemm_epilogue fn contract (quack.epilogue.f… |
| [`torch/_vendor/quack/epilogue/math.py`](../../../../OSS/pytorch/torch/_vendor/quack/epilogue/math.py) | Python module; top-level: __all__, Pair, unpack, pack, F2, F16Lanes, pexp; Value vocabulary for epilogue fns: paired/packed lane types (:class:`Pair`, :class:`F2`, :class:`F16Lanes`) and tuple-polymorphic trans… |
| [`torch/_vendor/quack/epilogue/mixin.py`](../../../../OSS/pytorch/torch/_vendor/quack/epilogue/mixin.py) | Python module; top-level: _make_epi_params, ComposableEpiMixin; ComposableEpiMixin: composes EpiOps into epilogue hook methods. |
| [`torch/_vendor/quack/epilogue/ops.py`](../../../../OSS/pytorch/torch/_vendor/quack/epilogue/ops.py) | Python module; top-level: assume_stride_divisibility, setup_epi_tensor, _callable_config_key, EpiContext, _get_lane_warp_layouts, _mode_flat_stride, _lane_warp_info_n; Composable epilogue operations (EpiOps) fo… |
| [`torch/_vendor/quack/epilogue/quantize_out.py`](../../../../OSS/pytorch/torch/_vendor/quack/epilogue/quantize_out.py) | Python module; top-level: active_row_sfd_reqs, _SfdRowState, _SfdColState, _SfdRowLoopState, _SfdColLoopState, BlockScaleFactorStore, sfd_quantize_subtile; Quantized-output (SFD) epilogue op: blocked scale fact… |
| [`torch/_vendor/quack/epilogue/rotary.py`](../../../../OSS/pytorch/torch/_vendor/quack/epilogue/rotary.py) | Python module; top-level: RotaryCosSinLoad, RotaryCosSinLoadHost, RotaryCosSinTMALoad, rotary_cos_sin_load, rope_table_epi, rope_table_ldg_epi, rope_posfreq_epi; Rotary-position resources and ready-to-use RoPE … |
| [`torch/_vendor/quack/epilogue/visit.py`](../../../../OSS/pytorch/torch/_vendor/quack/epilogue/visit.py) | Python module; top-level: _EpiModMixinBase; Device half of the fn epilogue frontend: the traced per-element visit / prepass loops of minted ``@gemm_epilogue`` kernels. |
| [`torch/_vendor/quack/fast_math.py`](../../../../OSS/pytorch/torch/_vendor/quack/fast_math.py) | Python module; top-level: ceil_log2, FastDivmod |
| [`torch/_vendor/quack/gemm.py`](../../../../OSS/pytorch/torch/_vendor/quack/gemm.py) | Python module; top-level: _compile_gemm, _GemmPlan, _gemm_plan_cache, _staged_split_k_workspace, _split_k_buffers, _reduce_staged_split_k, AllGatherArguments |
| [`torch/_vendor/quack/gemm_base.py`](../../../../OSS/pytorch/torch/_vendor/quack/gemm_base.py) | Python module; top-level: NamedBarrierGemm, reinterpret_packed_fp6, GemmBase, GemmTmaBase |
| [`torch/_vendor/quack/gemm_config.py`](../../../../OSS/pytorch/torch/_vendor/quack/gemm_config.py) | Python module; top-level: SplitKMode, GemmConfig, cta_tile_shape_m, blockscaled_config_ok, config_supports, _get_sm90_configs, _get_sm80_configs |
| [`torch/_vendor/quack/gemm_default_epi.py`](../../../../OSS/pytorch/torch/_vendor/quack/gemm_default_epi.py) | Python module; top-level: apply_linear_epilogue, GemmDefaultEpiMixin, GemmDefaultSm80, GemmDefaultSm90, GemmDefaultSm100, GemmDefaultSm120 |
| [`torch/_vendor/quack/gemm_iface.py`](../../../../OSS/pytorch/torch/_vendor/quack/gemm_iface.py) | Python module; top-level: VariantSpec, Canon, canonicalize, IfacePlan, alloc_outputs, _MT_PRE, _UNSQ; Shared torch-facing interface machinery for epilogue-GEMM variants. |
| [`torch/_vendor/quack/gemm_interface.py`](../../../../OSS/pytorch/torch/_vendor/quack/gemm_interface.py) | Python module; top-level: _empty_k_matmul_into, _silu_tanh, _swiglu_oai_tanh, act_to_pytorch_fn_map, gated_to_pytorch_fn_map, ActActivation, GatedActivation |
| [`torch/_vendor/quack/gemm_runtime/__init__.py`](../../../../OSS/pytorch/torch/_vendor/quack/gemm_runtime/__init__.py) | Python module; Generic epilogue-GEMM runtime: identity (digests, refs, registries), the plan/compile host layer, the ``quack::gemm_epi`` torch op, and autotune. |
| [`torch/_vendor/quack/gemm_runtime/autotune.py`](../../../../OSS/pytorch/torch/_vendor/quack/gemm_runtime/autotune.py) | Python module; top-level: __all__, TunedModGemm, _cdiv, mod_b_kn, _config_space, _gemm_mn, _lead; Generic autotuning for @gemm_epilogue mods. |
| [`torch/_vendor/quack/gemm_runtime/host.py`](../../../../OSS/pytorch/torch/_vendor/quack/gemm_runtime/host.py) | Python module; top-level: FakeArgCtx, _ops_by_name, _has_m_fold_sink, _compile_gemm_epi, GemmEpiPlan, _get_major, build_gemm_epi_plan; Generic host-side plan/compile/launch layer for epilogue GEMM variants. |
| [`torch/_vendor/quack/gemm_runtime/identity.py`](../../../../OSS/pytorch/torch/_vendor/quack/gemm_runtime/identity.py) | Python module; top-level: semantic_value_key, _stdlib_root, _is_extern_function, _force_source_dependency, _dependency_semantic_key, _function_source_digest, function_semantic_key; Identity layer for epilogue a… |
| [`torch/_vendor/quack/gemm_runtime/torch_op.py`](../../../../OSS/pytorch/torch/_vendor/quack/gemm_runtime/torch_op.py) | Python module; top-level: _sf_encode, _sf_decode, _resolve, _gemm_epi, _gemm_epi_fake, _sink_config_from_meta, _alloc_outs_from_meta; The single torch custom op for all epilogue-GEMM objects (HANDOFF Tier 4). |
| [`torch/_vendor/quack/gemm_sm100.py`](../../../../OSS/pytorch/torch/_vendor/quack/gemm_sm100.py) | Python module; top-level: GemmSm100 |
| [`torch/_vendor/quack/gemm_sm120.py`](../../../../OSS/pytorch/torch/_vendor/quack/gemm_sm120.py) | Python module; top-level: _MXF8F6F4_DTYPES, MmaFP8MixedOp, MmaMXF8F6F4OpFull, FP4_SHIFT_BITS, _subbyte_ldmatrix_atom, _fp4_shift_block, _make_sf_copy_block |
| [`torch/_vendor/quack/gemm_sm80.py`](../../../../OSS/pytorch/torch/_vendor/quack/gemm_sm80.py) | Python module; top-level: GemmSm80 |
| [`torch/_vendor/quack/gemm_sm90.py`](../../../../OSS/pytorch/torch/_vendor/quack/gemm_sm90.py) | Python module; top-level: GemmSm90 |
| [`torch/_vendor/quack/gemm_symmetric.py`](../../../../OSS/pytorch/torch/_vendor/quack/gemm_symmetric.py) | Python module; top-level: _symmetric_offdiag_pred, GemmSymmetricMixin, GemmSymmetricSm80, GemmSymmetricSm90, GemmSymmetricSm100, GemmSymmetricSm120, _compile_gemm_symmetric |
| [`torch/_vendor/quack/gemm_tvm_ffi_utils.py`](../../../../OSS/pytorch/torch/_vendor/quack/gemm_tvm_ffi_utils.py) | Python module; top-level: resolve_blockscaled_formats, _validate_tma_unpack_alignment, _validate_tma_unpack_operands, validate_blockscaled_sf, get_major, get_majors, get_dtypes |
| [`torch/_vendor/quack/layout_utils.py`](../../../../OSS/pytorch/torch/_vendor/quack/layout_utils.py) | Python module; top-level: transpose_view, select, concat_to_interleave, expand, permute_gated_Cregs_f32, permute_gated_Cregs_b16, permute_Cregs_b32_for_stsm |
| [`torch/_vendor/quack/nvmmh_heuristic.py`](../../../../OSS/pytorch/torch/_vendor/quack/nvmmh_heuristic.py) | Python module; top-level: logger, _nvmmh_available, _iface, _hw_descriptors, _get_iface, _get_hw, _TORCH_DTYPE_TO_NVMMH_PRECISION; nvMatmulHeuristics-based config selection for GEMM. |
| [`torch/_vendor/quack/operand_transform/__init__.py`](../../../../OSS/pytorch/torch/_vendor/quack/operand_transform/__init__.py) | Python module; top-level: _FRONTEND, _HOST, __all__, __getattr__; Per-operand transforms for GEMM mainloops (RS A-operand produces today; TransformB smem rewrites later). |
| [`torch/_vendor/quack/operand_transform/formats/__init__.py`](../../../../OSS/pytorch/torch/_vendor/quack/operand_transform/formats/__init__.py) | Python module; top-level: _mul4, _pad_n128, DecodeFormat, Nvfp4, Int4, Int4Awq, Int4Sm; Decode formats for TransformAW4: each format is a self-contained bundle of * the register-level decode math (``decode_k16`… |
| [`torch/_vendor/quack/operand_transform/formats/qtip.py`](../../../../OSS/pytorch/torch/_vendor/quack/operand_transform/formats/qtip.py) | Python module; top-level: __all__, QTIP_MUL, QTIP_ADD, QTIP_RMASK, QTIP_FPMASK, _window16, _mad_lo; QTIP (arXiv 2406.11235) trellis-coded 4-bit weights for the SM90 W4A16 RS GEMM, using the lookup-free "3INST" … |
| [`torch/_vendor/quack/operand_transform/frontend.py`](../../../../OSS/pytorch/torch/_vendor/quack/operand_transform/frontend.py) | Python module; top-level: __all__, PackedInput, ResolvedOperands, TransformModBase, ATransformMod, _normalize_args, _digest; ``@a_transform``: author an A-operand transform as a plain Python function, mirroring… |
| [`torch/_vendor/quack/operand_transform/host.py`](../../../../OSS/pytorch/torch/_vendor/quack/operand_transform/host.py) | Python module; top-level: __all__, _named_w4_mod, as_transform_mod, w4_padded_n, _pick_tile_n, _sms_or_default, _wave_eff; Host-side plumbing that makes A-operand transforms first-class in the generic GEMM host… |
| [`torch/_vendor/quack/operand_transform/kinds.py`](../../../../OSS/pytorch/torch/_vendor/quack/operand_transform/kinds.py) | Python module; top-level: __all__, strip_geometry, _StripAux, _StripArg, StripKind, SeedKind, ARG_KINDS; Runtime-operand KINDS for A transforms: a taxonomy over the transform's (M, K) index space — the mainloop… |
| [`torch/_vendor/quack/operand_transform/rng.py`](../../../../OSS/pytorch/torch/_vendor/quack/operand_transform/rng.py) | Python module; top-level: PHILOX_OFFSET_MIX, PRMT_SEL_H0, PRMT_SEL_H1, b16_base_pattern, set_ge_u32_b16x2; Packed-mask helpers for RNG operand transforms (dropout). |
| [`torch/_vendor/quack/operand_transform/transform.py`](../../../../OSS/pytorch/torch/_vendor/quack/operand_transform/transform.py) | Python module; top-level: TransformAOperand, AuxOperandA, TransformA, AuxKTileStrip, TransformAW4, TransformAValue, TransformADropout; A-operand transforms for the register-sourced GEMM mainloops: SM90 RS (WGMM… |
| [`torch/_vendor/quack/pipeline.py`](../../../../OSS/pytorch/torch/_vendor/quack/pipeline.py) | Python module; top-level: _override_create, mbarrier_arrive_release_cluster, mbarrier_acquire_cluster, _make_state, _call_with_elect_one, PipelineStateWAdvance, make_pipeline_state |
| [`torch/_vendor/quack/pipeline_checks.py`](../../../../OSS/pytorch/torch/_vendor/quack/pipeline_checks.py) | Python module; top-level: WARP_SIZE, PipelineArriveCountError, _all_static, async_thread_arrives, tma_producer_arrives, umma_producer_arrives, mcast_peer_ctas; Host-side arrival-count validation for pipeline co… |
| [`torch/_vendor/quack/reduce.py`](../../../../OSS/pytorch/torch/_vendor/quack/reduce.py) | Python module; top-level: _operator_max, _operator_min, _cutlass_min, warp_reduce, block_reduce, cluster_reduce, block_or_cluster_reduce |
| [`torch/_vendor/quack/reduction_base.py`](../../../../OSS/pytorch/torch/_vendor/quack/reduction_base.py) | Python module; top-level: ReductionBase |
| [`torch/_vendor/quack/rms_final_reduce.py`](../../../../OSS/pytorch/torch/_vendor/quack/rms_final_reduce.py) | Python module; top-level: RmsFinalReduce, _compile_rms_final_reduce, _rms_final_reduce_out, rms_final_reduce |
| [`torch/_vendor/quack/rmsnorm.py`](../../../../OSS/pytorch/torch/_vendor/quack/rmsnorm.py) | Python module; top-level: _bucket_T_hint, _ensure_contiguous, RMSNorm, _rmsnorm_fwd, _compile_rmsnorm_fwd, rmsnorm_fwd, rmsnorm_fwd_tuned |
| [`torch/_vendor/quack/rmsnorm_config.py`](../../../../OSS/pytorch/torch/_vendor/quack/rmsnorm_config.py) | Python module; top-level: RmsNormFwdConfig, _for_hopper_fwd, RmsNormBwdConfig, _for_hopper_bwd, _for_blackwell_bwd, _get_sm_count_hopper, _get_sm_count_blackwell; Launch configuration for the RMSNorm forward an… |
| [`torch/_vendor/quack/rounding.py`](../../../../OSS/pytorch/torch/_vendor/quack/rounding.py) | Python module; top-level: _f32_bits, _bits_f32, _asm, RoundingMode, EPILOGUE_SR_SEED_M_STRIDE, EPILOGUE_SR_SEED_N_STRIDE, EPILOGUE_SR_SEED_BATCH_STRIDE; Rounding mode control and stochastic rounding primitives … |
| [`torch/_vendor/quack/sm100_utils.py`](../../../../OSS/pytorch/torch/_vendor/quack/sm100_utils.py) | Python module; top-level: MmaMXF4NVF4Op, make_blockscaled_trivial_tiled_mma, make_smem_layout_cpasync_a, make_smem_layout_atom_tma_gather_a, make_smem_layout_tma_gather_a |
| [`torch/_vendor/quack/sm80_utils.py`](../../../../OSS/pytorch/torch/_vendor/quack/sm80_utils.py) | Python module; top-level: partition_fragment_ABC |
| [`torch/_vendor/quack/sm90_utils.py`](../../../../OSS/pytorch/torch/_vendor/quack/sm90_utils.py) | Python module; top-level: make_smem_layout, make_smem_layout_epi, choose_sm90_wgmma_layout_mn, make_tiled_mma, partition_for_epilogue, gemm, gemm_zero_init |
| [`torch/_vendor/quack/split_k_reduce.py`](../../../../OSS/pytorch/torch/_vendor/quack/split_k_reduce.py) | Python module; top-level: SplitKReduce, _compile_split_k_reduce, _split_k_reduce_out, split_k_reduce |
| [`torch/_vendor/quack/sync/__init__.py`](../../../../OSS/pytorch/torch/_vendor/quack/sync/__init__.py) | Python module; top-level: __all__; Synchronization helpers for CuTe DSL kernels. |
| [`torch/_vendor/quack/sync/barrier.py`](../../../../OSS/pytorch/torch/_vendor/quack/sync/barrier.py) | Python module; top-level: _wait_eq_spin, wait_eq, release_store, release_add, Semaphore, GlobalSemaphore, __all__; Global-memory synchronization helpers for CuTe DSL kernels. |
| [`torch/_vendor/quack/tile_scheduler.py`](../../../../OSS/pytorch/torch/_vendor/quack/tile_scheduler.py) | Python module; top-level: RasterOrderOption, RasterOrder, PersistenceMode, SCHED_SLOT_BYTES, CLC_DRAIN_MAX_CANCELS, cluster_idx_from_block_idx, get_raster_order_from_option |
| [`torch/_vendor/quack/utils.py`](../../../../OSS/pytorch/torch/_vendor/quack/utils.py) | Python module; top-level: elem_pointer, load_scalar_or_pointer, set_block_rank, store_shared_remote, store_shared_remote_x4, fill_oob, make_vector |
| [`torch/_vendor/quack/varlen_utils.py`](../../../../OSS/pytorch/torch/_vendor/quack/varlen_utils.py) | Python module; top-level: VarlenArguments, VarlenManager |
| [`torch/accelerator/__init__.py`](../../../../OSS/pytorch/torch/accelerator/__init__.py) | Python module; top-level: __all__, device_count, is_available, current_accelerator, current_device_index, current_device_idx, get_device_capability; This package introduces support for the current :ref:`acceler… |
| [`torch/accelerator/_utils.py`](../../../../OSS/pytorch/torch/accelerator/_utils.py) | Python module; top-level: _get_device_index, _lazy_call |
| [`torch/accelerator/graphs.py`](../../../../OSS/pytorch/torch/accelerator/graphs.py) | Python module; top-level: Graph, __all__ |
| [`torch/accelerator/memory.py`](../../../../OSS/pytorch/torch/accelerator/memory.py) | Python module; top-level: __all__, empty_cache, empty_host_cache, _flatten_stats, memory_stats, memory_allocated, max_memory_allocated |
| [`torch/accelerator/random.py`](../../../../OSS/pytorch/torch/accelerator/random.py) | Python module; top-level: initial_seed, get_rng_state, get_rng_state_all, __all__ |
| [`torch/amp/__init__.py`](../../../../OSS/pytorch/torch/amp/__init__.py) | Python module; top-level: __all__ |
| [`torch/amp/autocast_mode.py`](../../../../OSS/pytorch/torch/amp/autocast_mode.py) | Python module; top-level: __all__, is_autocast_available, autocast_decorator, autocast, _UnmanagedAutocast, _enter_autocast, _exit_autocast |
| [`torch/amp/grad_scaler.py`](../../../../OSS/pytorch/torch/amp/grad_scaler.py) | Python module; top-level: __all__, _MultiDeviceReplicator, OptState, _refresh_per_optimizer_state, GradScaler |

</details>

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 22 — Automatic Mixed Precision and Numerical Stability](../../../originals/pytorch-systems-and-deployment-curriculum/modules/22-automatic-mixed-precision-and-numerical-stability.md)

### Combined weekly plans
- [Week 06: Data pipelines, minimal training and Python/native boundaries](../../../weeks/week-06.md)
