# JIT kernels: utils

**Scope:** python/sglang/kernels/jit/utils · **Tracked files:** 18 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 18 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/utils/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/kernels/jit/utils/__init__.py#L1-L25) | .py | doc: Public interface of sglang.kernels.jit.utils. |
| [python/sglang/kernels/jit/utils/arch.py :L31-L55](../../../../OSS/sglang/python/sglang/kernels/jit/utils/arch.py#L31-L55) | .py | doc: JIT compile target and default compile flags. defines: CompileArch, _jit_cuda_version, _sail_arch_suffix, _cuda_arch_suffix, get_compile_arch, get_family_compile_arch, resolve_compile_… |
| [python/sglang/kernels/jit/utils/common.py :L15-L39](../../../../OSS/sglang/python/sglang/kernels/jit/utils/common.py#L15-L39) | .py | doc: Shared helpers: caching decorator, CI test gating, and runtime detection. defines: should_run_full_tests, get_ci_test_range, device_guard, cache_once, empty_sentinel, is_hip_runtime, i… |
| [python/sglang/kernels/jit/utils/compile/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/kernels/jit/utils/compile/__init__.py#L1-L25) | .py | doc: JIT compilation: source layout, ninja generation, the build cache, load_jit. |
| [python/sglang/kernels/jit/utils/compile/cache.py :L83-L107](../../../../OSS/sglang/python/sglang/kernels/jit/utils/compile/cache.py#L83-L107) | .py | doc: Content-addressed JIT build cache: key derivation, layout, publication. defines: _DepEntry, _package_dir, _anchor_roots, _normalize_path, _resolve_path, _file_digest, clear_digest_cach… |
| [python/sglang/kernels/jit/utils/compile/cpp_args.py :L12-L36](../../../../OSS/sglang/python/sglang/kernels/jit/utils/compile/cpp_args.py#L12-L36) | .py | doc: Rendering Python values as C++ template arguments. defines: CPPArgList, make_cpp_args |
| [python/sglang/kernels/jit/utils/compile/loader.py :L60-L84](../../../../OSS/sglang/python/sglang/kernels/jit/utils/compile/loader.py#L60-L84) | .py | doc: ``load_jit``: resolve a request, reuse a cached build, or make one. defines: load_jit, _find_prebuilt, _filter_hgcc_cuda_flags, _build_lock, _load |
| [python/sglang/kernels/jit/utils/compile/ninja.py :L39-L63](../../../../OSS/sglang/python/sglang/kernels/jit/utils/compile/ninja.py#L39-L63) | .py | doc: Generating and running the ``build.ninja`` for one JIT module. defines: _escape, _arg, _quote_path_flags, generate, build, _log_resource_usage, scan_dependencies, _parse_depfile |
| [python/sglang/kernels/jit/utils/compile/parallel.py :L12-L32](../../../../OSS/sglang/python/sglang/kernels/jit/utils/compile/parallel.py#L12-L32) | .py | doc: ``parallel_compile``: build several JIT modules at once. defines: parallel_compile |
| [python/sglang/kernels/jit/utils/compile/paths.py :L17-L32](../../../../OSS/sglang/python/sglang/kernels/jit/utils/compile/paths.py#L17-L32) | .py | doc: Where the in-tree JIT sources live, and the compile defaults applied to them. defines: _resolve_kernel_path |
| [python/sglang/kernels/jit/utils/compile/sailify.py :L47-L71](../../../../OSS/sglang/python/sglang/kernels/jit/utils/compile/sailify.py#L47-L71) | .py | doc: Convert CUDA sources with sailify before they are handed to hgcc. defines: sailify_version, _ppu_sdk_version, _sailify_root, _mirror_path, _discover_closure, _mirror_digest, convert_cu… |
| [python/sglang/kernels/jit/utils/compile/spec.py :L24-L48](../../../../OSS/sglang/python/sglang/kernels/jit/utils/compile/spec.py#L24-L48) | .py | doc: One fully-resolved JIT build, described in one place. defines: TranslationUnit, BuildSpec, _wrapper_source, _unit_source, resolve_sources |
| [python/sglang/kernels/jit/utils/compile/toolchain.py :L43-L67](../../../../OSS/sglang/python/sglang/kernels/jit/utils/compile/toolchain.py#L43-L67) | .py | doc: The toolchain a JIT build runs on: compilers, tvm-ffi's headers, base flags. defines: cuda_home, cuda_stubs_dir, rocm_home, device_compiler_path, hgcc_path, ppu_sdk_home, host_compiler… |
| [python/sglang/kernels/jit/utils/deps.py :L11-L35](../../../../OSS/sglang/python/sglang/kernels/jit/utils/deps.py#L11-L35) | .py | doc: Header-only dependency registration (flashinfer, cutlass, mathdx, ...). defines: _find_package_root, register_dependency, get_aiter_include_paths, get_flashinfer_include_paths, get_fla… |
| [python/sglang/kernels/jit/utils/helion_runtime.py :L28-L52](../../../../OSS/sglang/python/sglang/kernels/jit/utils/helion_runtime.py#L28-L52) | .py | doc: Runtime helpers for the optional Muse Spark v1.2 Helion kernels. defines: warn_helion_unsupported, base_package_version, helion_supported, token_count_specialization_key, _pdl_launcher… |
| [python/sglang/kernels/jit/utils/hipcc.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/jit/utils/hipcc.py#L20-L44) | .py | doc: hipcc build and HIP module-launch helpers for the hand-written gfx950 kernels. defines: hip_lib, check_hip, HipKernel, hipcc_path, build_gfx950_module, build_hip_module, hip_version |
| [python/sglang/kernels/jit/utils/occupancy.py :L16-L40](../../../../OSS/sglang/python/sglang/kernels/jit/utils/occupancy.py#L16-L40) | .py | doc: Occupancy probes a host-side dispatch needs before it can size a grid. defines: NoSchedulableClustersError, _jit_probe_module, _get_max_active_clusters, get_max_active_clusters |
| [python/sglang/kernels/jit/utils/tlx_runtime.py :L43-L67](../../../../OSS/sglang/python/sglang/kernels/jit/utils/tlx_runtime.py#L43-L67) | .py | doc: Runtime support for the vendored TLX kernels (``sglang.kernels.ops.<group>.tlx_*``) on stock ROCm Triton. defines: UnsupportedOp, InvalidInput, add_missing_triton_knobs, add_missing_hi… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
