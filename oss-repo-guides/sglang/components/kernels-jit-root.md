# JIT kernels: root

**Scope:** python/sglang/kernels/jit · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/.clang-format :L1-L25](../../../../OSS/sglang/python/sglang/kernels/jit/.clang-format#L1-L25) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/jit/__init__.py :L1-L6](../../../../OSS/sglang/python/sglang/kernels/jit/__init__.py#L1-L6) | .py | doc: Internal JIT home under ``sglang.kernels`` (RFC #29630). |
| [python/sglang/kernels/jit/__main__.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/jit/__main__.py#L19-L43) | .py | defines: _clangd_major_version, generate_clangd |
| [python/sglang/kernels/jit/cute_aot_cache.py :L37-L61](../../../../OSS/sglang/python/sglang/kernels/jit/cute_aot_cache.py#L37-L61) | .py | doc: In-memory and persistent caches for CuTe DSL JIT functions. defines: _normalize_disk_key, _compute_source_fingerprint, _resolve_target_arch, _preload_runtime_libraries, _load_object, F… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
