# Python package: cli

**Scope:** python/sglang/cli · **Tracked files:** 8 · **Revision:** 0d311f2508d8

Console command dispatch; keep heavyweight runtime imports lazy and follow backend selection into launch code.

## How the files collaborate

CLI parsing and command configuration must remain separate from serving execution. Follow command registration and argument normalization into backend selection and launch, then check lazy imports, subprocess lifecycle and user-facing failure messages. Model command presets are data consumed by this path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/cli/__init__.py](../../../../OSS/sglang/python/sglang/cli/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/cli/generate.py :L12-L36](../../../../OSS/sglang/python/sglang/cli/generate.py#L12-L36) | .py | defines: generate |
| [python/sglang/cli/interactive.py :L58-L82](../../../../OSS/sglang/python/sglang/cli/interactive.py#L58-L82) | .py | doc: CLI Guide: `sglang serve MODEL` runs the Cookbook command for the visible GPUs. defines: recipes_for_this_machine, run_guide, command_argv, format_command, edit_flags, _split_command, … |
| [python/sglang/cli/killall.py :L38-L62](../../../../OSS/sglang/python/sglang/cli/killall.py#L38-L62) | .py | doc: Kill SGLang processes on CUDA_VISIBLE_DEVICES GPUs (CI mode only). defines: _log, _flush_box, _run_smi, _get_smi_version, _get_target_gpus, _get_gpu_pids, _get_gpu_memory, _get_dirty_g… |
| [python/sglang/cli/main.py :L7-L31](../../../../OSS/sglang/python/sglang/cli/main.py#L7-L31) | .py | defines: version, main |
| [python/sglang/cli/serve.py :L32-L56](../../../../OSS/sglang/python/sglang/cli/serve.py#L32-L56) | .py | defines: _extract_model_type_override, _normalize_positional_model_path, _print_llm_help, _print_diffusion_help, _run_llm, _detect_diffusion, _run_diffusion, _create_backend_registry … |
| [python/sglang/cli/serve_backends.py :L28-L52](../../../../OSS/sglang/python/sglang/cli/serve_backends.py#L28-L52) | .py | doc: Extension API and discovery for ``sglang serve`` backends. defines: ServeBackendDetection, ServeRequest, ServeBackend, RegisteredServeBackend, ServeBackendRegistry |
| [python/sglang/cli/utils.py :L19-L43](../../../../OSS/sglang/python/sglang/cli/utils.py#L19-L43) | .py | defines: _load_overlay_registry, _is_overlay_diffusion_model, _diffusion_deps_available, _is_diffusion_model_from_registry, is_registered_native_pipeline, _is_diffusers_model_dir, _is_gated… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
