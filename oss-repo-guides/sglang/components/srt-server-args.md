# SRT server args

**Scope:** python/sglang/srt/server_args · **Tracked files:** 1 · **Revision:** 0d311f2508d8

Server configuration is parsed, resolved, validated and published to runtime; trace one option to its consumers.

## How the files collaborate

Configuration flows through parse, defaults/model discovery, cross-option validation, derived runtime settings, and child-process publication. Read an argument from its declaration into every consumer and identify when it can fail before any GPU/process side effect; redact secrets at logging boundaries.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 1 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/server_args.py :L78-L102](../../../../OSS/sglang/python/sglang/srt/server_args.py#L78-L102) | .py | doc: Server argument construction, resolution, CLI registration, and network ports. defines: _reasoning_parser_choices, _tool_call_parser_choices, _real_kv_hash_modes, __getattr__, _plain, … |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
