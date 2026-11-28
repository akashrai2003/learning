# 3rdparty: all

**Scope:** 3rdparty · **Tracked files:** 17 · **Revision:** 0d311f2508d8

Third-party and platform integrations must be read with license, version and build boundaries.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 17 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [3rdparty/amd/profiling/PROFILING.md :L1-L25](../../../../OSS/sglang/3rdparty/amd/profiling/PROFILING.md#L1-L25) | .md | Headings: Profiling SGLang Infer System with AMD GPUs; Profiling SGLang Infer System with RPD Profiler; download and install RPD; install rpd module; Copyright (c) 2021 - 2023 Advanced Micr… |
| [3rdparty/amd/profiling/client.sh :L1-L25](../../../../OSS/sglang/3rdparty/amd/profiling/client.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [3rdparty/amd/profiling/install_rpd.sh :L1-L10](../../../../OSS/sglang/3rdparty/amd/profiling/install_rpd.sh#L1-L10) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [3rdparty/amd/profiling/loadTracer.sh :L1-L25](../../../../OSS/sglang/3rdparty/amd/profiling/loadTracer.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [3rdparty/amd/profiling/rpd.patch :L1-L12](../../../../OSS/sglang/3rdparty/amd/profiling/rpd.patch#L1-L12) | .patch | .patch file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [3rdparty/amd/profiling/rpd_profile_server_enable.patch :L1-L25](../../../../OSS/sglang/3rdparty/amd/profiling/rpd_profile_server_enable.patch#L1-L25) | .patch | .patch file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [3rdparty/amd/profiling/rpd_profile_server_enable_wCPU_activities.patch :L1-L25](../../../../OSS/sglang/3rdparty/amd/profiling/rpd_profile_server_enable_wCPU_activities.patch#L1-L25) | .patch | .patch file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [3rdparty/amd/profiling/server.sh :L1-L22](../../../../OSS/sglang/3rdparty/amd/profiling/server.sh#L1-L22) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [3rdparty/amd/profiling/torch_profiler.patch :L1-L25](../../../../OSS/sglang/3rdparty/amd/profiling/torch_profiler.patch#L1-L25) | .patch | .patch file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [3rdparty/amd/tuning/TUNING.md :L1-L25](../../../../OSS/sglang/3rdparty/amd/tuning/TUNING.md#L1-L25) | .md | Headings: Tuning SGLang Infer System with AMD GPUs; 1. Triton Kernels; Key Environment Variables:; 2. Torch Tunable Operations; Key Environment Variables: |
| [3rdparty/amd/tuning/benchmark_moe_rocm.py :L21-L45](../../../../OSS/sglang/3rdparty/amd/tuning/benchmark_moe_rocm.py#L21-L45) | .py | defines: main, prune_configs, union_of_list_of_dicts, run_grid, run_timing |
| [3rdparty/amd/wheel/README.md :L1-L25](../../../../OSS/sglang/3rdparty/amd/wheel/README.md#L1-L25) | .md | Headings: sglang-kernel (prior sgl-kernel); sglang; Operation to build sglang wheel; Installation; v0.5.9 |
| [3rdparty/amd/wheel/sgl-kernel/CMakeLists_rocm.txt :L1-L25](../../../../OSS/sglang/3rdparty/amd/wheel/sgl-kernel/CMakeLists_rocm.txt#L1-L25) | .txt | .txt file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [3rdparty/amd/wheel/sgl-kernel/build_rocm.sh :L1-L25](../../../../OSS/sglang/3rdparty/amd/wheel/sgl-kernel/build_rocm.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [3rdparty/amd/wheel/sgl-kernel/rename_wheels_rocm.sh :L1-L25](../../../../OSS/sglang/3rdparty/amd/wheel/sgl-kernel/rename_wheels_rocm.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [3rdparty/amd/wheel/sgl-kernel/rocm_hipify.py :L1-L25](../../../../OSS/sglang/3rdparty/amd/wheel/sgl-kernel/rocm_hipify.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [3rdparty/amd/wheel/sglang/pyproject.toml :L1-L25](../../../../OSS/sglang/3rdparty/amd/wheel/sglang/pyproject.toml#L1-L25) | .toml | Config sections/keys: build-system, project, project.optional-dependencies, project.urls, project.scripts, tool.setuptools.package-data, tool.setuptools.packages.find, tool.wheel, tool.setu… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
