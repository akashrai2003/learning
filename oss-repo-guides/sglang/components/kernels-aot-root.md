# AOT kernels: root

**Scope:** python/sglang/kernels/aot · **Tracked files:** 20 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 20 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/aot/.clang-format :L1-L15](../../../../OSS/sglang/python/sglang/kernels/aot/.clang-format#L1-L15) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/aot/CMakeLists.txt :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/CMakeLists.txt#L1-L25) | .txt | .txt file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/aot/Dockerfile :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/Dockerfile#L1-L25) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/aot/LICENSE :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/LICENSE#L1-L25) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/aot/Makefile :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/Makefile#L1-L25) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/aot/README.md :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/README.md#L1-L25) | .md | Headings: sglang-kernel (prior sgl-kernel); Installation; Latest version; Building from Source; Use Makefile to build from the sgl-kernel source tree |
| [python/sglang/kernels/aot/THIRDPARTYNOTICES.txt :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/THIRDPARTYNOTICES.txt#L1-L25) | .txt | .txt file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/aot/analyze_whl_kernel_sizes.py :L12-L36](../../../../OSS/sglang/python/sglang/kernels/aot/analyze_whl_kernel_sizes.py#L12-L36) | .py | defines: extract_whl, find_binary_files, run_cubloaty, analyze_whl, extract_kernel_prefix, generate_report, main |
| [python/sglang/kernels/aot/build.sh :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/build.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/aot/kernel-runner-setup.sh :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/kernel-runner-setup.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/aot/pyproject.toml :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/pyproject.toml#L1-L25) | .toml | Config sections/keys: build-system, project, project.urls, tool.wheel, tool.scikit-build |
| [python/sglang/kernels/aot/pyproject_cpu.toml :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/pyproject_cpu.toml#L1-L25) | .toml | Config sections/keys: build-system, project, project.urls, tool.wheel, tool.scikit-build |
| [python/sglang/kernels/aot/pyproject_musa.toml :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/pyproject_musa.toml#L1-L25) | .toml | Config sections/keys: build-system, project, project.urls, tool.wheel |
| [python/sglang/kernels/aot/pyproject_rocm.toml :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/pyproject_rocm.toml#L1-L25) | .toml | Config sections/keys: build-system, project, project.urls, tool.wheel |
| [python/sglang/kernels/aot/pyproject_sail.toml :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/pyproject_sail.toml#L1-L25) | .toml | Config sections/keys: build-system, project, project.urls, tool.wheel |
| [python/sglang/kernels/aot/rename_wheels.sh :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/rename_wheels.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/aot/setup_metal.py :L35-L59](../../../../OSS/sglang/python/sglang/kernels/aot/setup_metal.py#L35-L59) | .py | defines: _ensure_toolchain, _ensure_build_requires, _get_version |
| [python/sglang/kernels/aot/setup_musa.py :L35-L59](../../../../OSS/sglang/python/sglang/kernels/aot/setup_musa.py#L35-L59) | .py | defines: _RepoInfo, _get_version, _remote_urls, _CustomBuildExt |
| [python/sglang/kernels/aot/setup_rocm.py :L29-L53](../../../../OSS/sglang/python/sglang/kernels/aot/setup_rocm.py#L29-L53) | .py | defines: _get_version |
| [python/sglang/kernels/aot/setup_sail.py :L43-L67](../../../../OSS/sglang/python/sglang/kernels/aot/setup_sail.py#L43-L67) | .py | defines: _RepoInfo, _get_version, _make_common_ops, _clone_and_checkout, _sailify_stage, _CustomBuildExt |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
