# SRT root-files

**Scope:** python/sglang/srt · **Tracked files:** 3 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/constants.py :L21-L32](../../../../OSS/sglang/python/sglang/srt/constants.py#L21-L32) | .py | defines: is_health_check_request |
| [python/sglang/srt/environ.py :L12-L36](../../../../OSS/sglang/python/sglang/srt/environ.py#L12-L36) | .py | defines: _default_hip, _default_cache_subdir, _default_on_in_ci, freeze_env_reads, _drop_frozen_reads, EnvField, EnvTuple, EnvStr … |
| [python/sglang/srt/runtime_context.py :L49-L73](../../../../OSS/sglang/python/sglang/srt/runtime_context.py#L49-L73) | .py | doc: Process-wide configuration, parallel state, flags, and resources. defines: _parallel_config_leaves, _parallel_fields, derive_attn_tp_size, derive_attention_ranks, spawn_world_rank, der… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
