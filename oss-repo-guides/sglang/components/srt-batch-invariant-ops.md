# SRT batch invariant ops

**Scope:** python/sglang/srt/batch_invariant_ops · **Tracked files:** 2 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/batch_invariant_ops/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/batch_invariant_ops/__init__.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/batch_invariant_ops/batch_invariant_ops.py :L47-L71](../../../../OSS/sglang/python/sglang/srt/batch_invariant_ops/batch_invariant_ops.py#L47-L71) | .py | defines: _matmul_launch_metadata, _compute_pid, matmul_kernel_persistent, _matmul_persistent_configs, _matmul_persistent_triton, _segmented_matmul_kernel, _segment_reduce_kernel, _segmented… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
