# SRT compilation

**Scope:** python/sglang/srt/compilation · **Tracked files:** 12 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 12 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/compilation/backend.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/compilation/backend.py#L35-L59) | .py | defines: make_compiler, make_backend, CompilerManager, SplitItem, split_graph, PiecewiseCompileInterpreter, set_model_tag, SGLangBackend |
| [python/sglang/srt/compilation/compilation_config.py :L10-L34](../../../../OSS/sglang/python/sglang/srt/compilation/compilation_config.py#L10-L34) | .py | defines: register_split_op, CompilationConfig |
| [python/sglang/srt/compilation/compilation_counter.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/compilation/compilation_counter.py#L11-L35) | .py | defines: CompilationCounter |
| [python/sglang/srt/compilation/compile.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/compilation/compile.py#L20-L44) | .py | defines: IntermediateTensors, _normalize_dims, _MaybeIntermediateTensors, _mark_dynamic_on_value, _runtime_dynamic_dim_for_argument, _infer_dynamic_arg_dims_from_annotations, _mark_dynamic_… |
| [python/sglang/srt/compilation/compile_phase.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/compilation/compile_phase.py#L26-L50) | .py | doc: torch.compile-internal phase markers used by the tc_piecewise backend. defines: is_in_torch_compile_warmup, enable_torch_compile_warmup, get_pcg_capture_stream, set_pcg_capture_stream |
| [python/sglang/srt/compilation/compiler_interface.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/compilation/compiler_interface.py#L22-L46) | .py | defines: CompilerInterface, get_inductor_factors, AlwaysHitShapeEnv, InductorAdaptor, set_inductor_config, EagerAdapter |
| [python/sglang/srt/compilation/cuda_piecewise_backend.py :L33-L57](../../../../OSS/sglang/python/sglang/srt/compilation/cuda_piecewise_backend.py#L33-L57) | .py | defines: ConcreteSizeEntry, CUDAPiecewiseBackend |
| [python/sglang/srt/compilation/inductor_pass.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/compilation/inductor_pass.py#L23-L47) | .py | defines: PassContext, get_pass_context, pass_context, InductorPass, SGLangInductorPass |
| [python/sglang/srt/compilation/npu_piecewise_backend.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/compilation/npu_piecewise_backend.py#L16-L40) | .py | defines: NPUPiecewiseBackend |
| [python/sglang/srt/compilation/pass_manager.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/compilation/pass_manager.py#L15-L39) | .py | defines: PostGradPassManager |
| [python/sglang/srt/compilation/torch_compile_decoration.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/compilation/torch_compile_decoration.py#L31-L55) | .py | doc: torch.compile decoration helpers used by the decode-Full path under defines: _to_torch, patch_model, set_torch_compile_config |
| [python/sglang/srt/compilation/xpu_piecewise_backend.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/compilation/xpu_piecewise_backend.py#L19-L43) | .py | defines: XPUPiecewiseBackend |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
