# Python package: root-files

**Scope:** python/sglang · **Tracked files:** 11 · **Revision:** 0d311f2508d8

Installable Python package component; trace public API, runtime imports, packaging and nearest tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/README.md :L1-L24](../../../../OSS/sglang/python/sglang/README.md#L1-L24) | .md | Headings: Code Structure; Folders; Files |
| [python/sglang/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/__init__.py#L1-L25) | .py | doc: SGLang public API. |
| [python/sglang/_lazy_import.py :L8-L28](../../../../OSS/sglang/python/sglang/_lazy_import.py#L8-L28) | .py | doc: ``LazyImport``: a stand-in that imports its target on first use, so defines: LazyImport |
| [python/sglang/_logging_once.py :L12-L26](../../../../OSS/sglang/python/sglang/_logging_once.py#L12-L26) | .py | doc: Add ``warning_once`` and ``info_once`` to ``logging.Logger``. defines: _warning_once, _info_once, install_logging_once |
| [python/sglang/_platform_stubs.py :L21-L45](../../../../OSS/sglang/python/sglang/_platform_stubs.py#L21-L45) | .py | doc: Install compatibility stubs needed by SGLang on Apple Silicon MPS. defines: _StubBase, _MockModule, _cdiv, _next_power_of_2, _triton_key, _Config, _TritonFinder, _make_mock … |
| [python/sglang/check_env.py :L17-L41](../../../../OSS/sglang/python/sglang/check_env.py#L17-L41) | .py | doc: Check environment configurations and dependency versions. defines: is_cuda_v2, BaseEnv, CPUEnv, GPUEnv, HIPEnv, XPUEnv, NPUEnv, MUSAEnv … |
| [python/sglang/compile_deep_gemm.py :L47-L71](../../../../OSS/sglang/python/sglang/compile_deep_gemm.py#L47-L71) | .py | doc: Compile DeepGEMM Kernels for a model with specify server arguments defines: CompileArgs, warm_up_compile, launch_server_internal, launch_server_process_and_send_one_request, compile_se… |
| [python/sglang/launch_server.py :L17-L41](../../../../OSS/sglang/python/sglang/launch_server.py#L17-L41) | .py | doc: Launch the inference server. defines: run_server |
| [python/sglang/profiler.py :L23-L47](../../../../OSS/sglang/python/sglang/profiler.py#L23-L47) | .py | doc: Run live profiling. defines: run_profile |
| [python/sglang/utils.py :L29-L53](../../../../OSS/sglang/python/sglang/utils.py#L29-L53) | .py | doc: Common utilities defines: load_diffusion_overlay_registry_from_env, has_diffusion_overlay_registry_match, execute_once, info_once, is_same_type, read_jsonl, dump_state_text, normalize_… |
| [python/sglang/version.py :L1-L24](../../../../OSS/sglang/python/sglang/version.py#L1-L24) | .py | Python implementation/support module; follow imports and callers. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
