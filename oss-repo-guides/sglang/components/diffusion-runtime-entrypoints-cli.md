# Diffusion runtime: entrypoints/cli

**Scope:** python/sglang/multimodal_gen/runtime/entrypoints/cli · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/entrypoints/cli/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/cli/__init__.py#L1-L1) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/runtime/entrypoints/cli/cli_types.py :L11-L30](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/cli/cli_types.py#L11-L30) | .py | defines: CLISubcommand |
| [python/sglang/multimodal_gen/runtime/entrypoints/cli/generate.py :L35-L59](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/cli/generate.py#L35-L59) | .py | defines: _resolve_cli_sampling_params_cls, add_multimodal_gen_generate_args, _apply_output_file_path_override, maybe_dump_performance, generate_cmd, GenerateSubcommand |
| [python/sglang/multimodal_gen/runtime/entrypoints/cli/main.py :L11-L35](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/cli/main.py#L11-L35) | .py | defines: generate_cmd_init, cmd_init, main |
| [python/sglang/multimodal_gen/runtime/entrypoints/cli/serve.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/cli/serve.py#L21-L45) | .py | defines: add_multimodal_gen_serve_args, execute_serve_cmd, ServeSubcommand |
| [python/sglang/multimodal_gen/runtime/entrypoints/cli/utils.py :L13-L37](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/entrypoints/cli/utils.py#L13-L37) | .py | defines: RaiseNotImplementedAction, add_resolved_pipeline_config_cli_args |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
